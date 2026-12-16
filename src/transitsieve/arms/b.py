"""Arm B: one inexpensive model ranks the pool in seeded groups, then merges the top (implementation plan T7; pilot
plan, Phase 2, "The three arms" and "Arm B").

- **Groups**: the pool, shuffled by the seed stream `arm-b/<run>/groups` of the master seed, cut into groups of
  `group_size` (20); each group is sent with the two anchors in one call, every signal as its plot sheet (and its
  dossier text where the run file says so), the 22 in an order the stream `arm-b/<run>/order/<group>` draws.
- **The answer** of a group is JSON: every signal once with a priority score from 0 to 100 and its rank in the group.
  An answer that does not parse, leaves a signal out or names one twice is asked again once (both calls booked); a
  second failure stops the run, which a later start resumes from the groups already answered.
- **Calibration**: the anchors are two fixed cases shared by every group, `high` (a clear planet transit) and `low`
  (a clear false positive). A candidate's calibrated score is `(score - low) / (high - low)` with the anchors' scores
  in its own group, so groups that use the scale differently become comparable. A group whose high anchor does not
  score above its low anchor is treated as an answer that does not parse.
- **Merge**: the `merge_size` (30 to 40) best by calibrated score (then rank in the group, then pseudonym) are sent
  again in one call, and the model returns their order; ranks 1 to `merge_size`, and so the band 11 to 30, come from
  that one ordering, the rest follow by calibrated score.

Every answer is kept as an `ArmBGroup`/`ArmBMerge` record; the order is the `Ranking` record
`B/<method>/<batch>/<template>`. Arm B never reads the sealed ledger (`tests/test_import_graph.py`).
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ..records import RecordStore
from ..records.seeds import stream, stream_entropy
from ..records.store import digest
from .ledger import CapReached, Ledger, read_prices
from .providers import Client, Image, Part, ProviderError, Text, client

TYPE = "Ranking"
RULE = ("seeded groups with two anchors, scores calibrated (score - low) / (high - low) in each group, the top "
        "merge_size ordered by one merge call, the rest by calibrated score, then rank in the group, then pseudonym")
PID = re.compile(r"^[A-Z]{5}-\d{1,2}$")


class ArmBError(Exception):
    pass


@dataclass
class Signal:
    pid: str
    jpeg: bytes
    text: str = ""


@dataclass(frozen=True)
class RunConfig:
    run: str
    method: str
    dossier_batch: str
    template: str
    master_seed: int
    provider: str
    model: str
    prices: Path
    cap_usd: float
    anchor_high: Path  # a dossier file (`<dir>/<pid>.md`); its sheet is `<pid>.jpg` beside it
    anchor_low: Path
    group_size: int = 20
    merge_size: int = 40
    max_tokens: int = 4000
    dossier_text: bool = False

    @staticmethod
    def load(path: Path) -> "RunConfig":
        doc = tomllib.loads(path.read_text(encoding="utf-8"))
        here = path.parent
        seed_file = here / doc["seed_config"]
        master = tomllib.loads(seed_file.read_text(encoding="utf-8"))["master_seed"]
        cfg = RunConfig(run=doc["run"], method=doc["method"], dossier_batch=doc["dossier_batch"],
                        template=doc["template"], master_seed=int(master), provider=doc["provider"],
                        model=doc["model"], prices=here / doc["prices"], cap_usd=float(doc["cap_usd"]),
                        anchor_high=Path(doc["anchors"]["high"]), anchor_low=Path(doc["anchors"]["low"]),
                        group_size=int(doc.get("group_size", 20)), merge_size=int(doc.get("merge_size", 40)),
                        max_tokens=int(doc.get("max_tokens", 4000)), dossier_text=bool(doc.get("dossier_text", False)))
        cfg.check()
        return cfg

    def check(self) -> None:
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", self.run):
            raise ValueError(f"a run name is lower case letters, digits and hyphens: {self.run!r}")
        if not 2 <= self.group_size <= 40:
            raise ValueError("group_size is 2 to 40")
        if not 30 <= self.merge_size <= 40:
            raise ValueError("merge_size is 30 to 40 (the merge covers the band 11 to 30)")


def read_signal(md: Path, with_text: bool) -> Signal:
    pid = md.stem
    jpg = md.with_suffix(".jpg")
    if not PID.match(pid) or not jpg.exists():
        raise ArmBError(f"{md}: not a dossier with its sheet beside it")
    return Signal(pid, jpg.read_bytes(), md.read_text(encoding="utf-8") if with_text else "")


def groups_of(pool: list[str], master: int, run: str, size: int) -> list[list[str]]:
    """The pool cut into seeded groups; the last ones one smaller rather than a remnant group."""
    order = sorted(pool)
    perm = stream(master, f"arm-b/{run}/groups").permutation(len(order))
    shuffled = [order[i] for i in perm]
    n = max(1, math.ceil(len(shuffled) / size))
    base, extra = divmod(len(shuffled), n)
    out, at = [], 0
    for g in range(n):
        k = base + (1 if g < extra else 0)
        out.append(shuffled[at:at + k])
        at += k
    return out


def shown_order(members: list[str], anchors: list[str], master: int, run: str, g: int) -> list[str]:
    both = sorted(members) + sorted(anchors)
    return [both[i] for i in stream(master, f"arm-b/{run}/order/{g}").permutation(len(both))]


SYSTEM = (
    "You rank candidate transit signals of a search for planets. Each signal has a plot sheet of its light curve and "
    "measurements. Judge how likely each is a real transit of a planet across its star, against an eclipsing binary, "
    "a blend with another star, stellar variability or instrumental systematics. Do not name or guess a star, a "
    "catalogue, a survey or a mission. Answer with JSON only, no other text.")


def group_prompt(shown: list[Signal], high: str, low: str) -> list[Part]:
    parts: list[Part] = [Text(
        f"The {len(shown)} signals below include two reference cases: {high} is a clear planet transit and {low} is a "
        "clear false positive. Give every signal, the references included, a priority score from 0 to 100 (higher: "
        "more likely a real planet transit and so more deserving of follow-up) and its rank among these signals (1 the "
        "most likely, no two alike).")]
    for s in shown:
        parts.append(Text(f"Signal {s.pid}:" + (f"\n\n{s.text}" if s.text else "")))
        parts.append(Image(s.jpeg, s.pid))
    parts.append(Text('Answer with this JSON and nothing else: {"signals": [{"signal": "<ID>", "score": <0-100>, '
                      '"rank": <1-' + str(len(shown)) + '>}, ...]} with every signal above exactly once.'))
    return parts


def merge_prompt(shown: list[Signal]) -> list[Part]:
    parts: list[Part] = [Text(
        f"These {len(shown)} signals are the strongest of a larger pool. Order all of them from the most to the least "
        "likely to be a real planet transit, as the order in which they deserve follow-up.")]
    for s in shown:
        parts.append(Text(f"Signal {s.pid}:" + (f"\n\n{s.text}" if s.text else "")))
        parts.append(Image(s.jpeg, s.pid))
    parts.append(Text('Answer with this JSON and nothing else: {"order": ["<ID>", ...]} with every signal above '
                      'exactly once, the most likely first.'))
    return parts


def _json(text: str) -> Any:
    t = text.strip()
    m = re.fullmatch(r"```(?:json)?\s*\n(.*)\n```", t, re.S)
    if m:
        t = m.group(1)
    return json.loads(t)


def parse_group(text: str, pids: list[str]) -> dict[str, tuple[float, int]]:
    """`pid -> (score, rank)`; ValueError naming the first fault."""
    try:
        rows = _json(text)["signals"]
    except (ValueError, KeyError, TypeError) as e:
        raise ValueError(f"not the JSON asked for: {e}") from None
    out: dict[str, tuple[float, int]] = {}
    for r in rows if isinstance(rows, list) else []:
        if not isinstance(r, dict):
            raise ValueError("a row is not an object")
        pid, score, rank = r.get("signal"), r.get("score"), r.get("rank")
        if pid not in pids:
            raise ValueError(f"a signal not in the group: {pid!r}")
        if pid in out:
            raise ValueError(f"{pid} twice")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score) \
                or not 0 <= score <= 100:
            raise ValueError(f"{pid}: the score {score!r} is not a number from 0 to 100")
        if isinstance(rank, bool) or not isinstance(rank, int):
            raise ValueError(f"{pid}: the rank {rank!r} is not a whole number")
        out[pid] = (float(score), rank)
    if set(out) != set(pids):
        raise ValueError(f"signals left out: {sorted(set(pids) - set(out))}")
    if sorted(r for _, r in out.values()) != list(range(1, len(pids) + 1)):
        raise ValueError(f"the ranks are not 1 to {len(pids)}, each once")
    return out


def parse_merge(text: str, pids: list[str]) -> list[str]:
    try:
        order = _json(text)["order"]
    except (ValueError, KeyError, TypeError) as e:
        raise ValueError(f"not the JSON asked for: {e}") from None
    if not isinstance(order, list) or sorted(map(str, order)) != sorted(pids) or len(order) != len(pids):
        raise ValueError("the order does not hold every signal exactly once")
    return [str(p) for p in order]


def calibrate(scores: dict[str, tuple[float, int]], high: str, low: str) -> dict[str, float]:
    hi, lo = scores[high][0], scores[low][0]
    if hi <= lo:
        raise ValueError(f"the high anchor scored {hi:g}, not above the low anchor's {lo:g}")
    return {p: (s - lo) / (hi - lo) for p, (s, _) in scores.items() if p not in (high, low)}


class ArmB:
    def __init__(self, cfg: RunConfig, cache: Path, model: Client, *, store: RecordStore | None = None,
                 log=print):
        self.cfg, self.cache, self.model, self.log = cfg, cache, model, log
        self.store = store or RecordStore(cache / "records")
        self.dir = cache / "dossiers" / cfg.method / cfg.dossier_batch / cfg.template
        price = read_prices(cfg.prices, cfg.provider, cfg.model)
        self.ledger = Ledger(self.store, f"B/{cfg.run}", price, cfg.cap_usd)

    # the inputs ---------------------------------------------------------------------------------------------------
    def pool(self) -> list[str]:
        pids = sorted(p.stem for p in self.dir.glob("*.md") if PID.match(p.stem))
        if not pids:
            raise ArmBError(f"no dossiers in {self.dir}")
        return pids

    def signal(self, pid: str) -> Signal:
        return read_signal(self.dir / f"{pid}.md", self.cfg.dossier_text)

    def anchors(self) -> tuple[Signal, Signal]:
        hi, lo = (read_signal(p, self.cfg.dossier_text) for p in (self.cfg.anchor_high, self.cfg.anchor_low))
        if hi.pid == lo.pid:
            raise ArmBError("the two anchors are one signal")
        return hi, lo

    def plan(self) -> dict[str, Any]:
        """The groups, fixed in an `ArmBPlan` record on the first start: a later start with another pool, seed or
        anchors stops on a DigestConflict instead of mixing two plans."""
        cfg, pool = self.cfg, self.pool()
        hi, lo = self.anchors()
        if {hi.pid, lo.pid} & set(pool):
            raise ArmBError("an anchor is in the pool")
        name = f"arm-b/{cfg.run}/groups"
        payload = {"run": cfg.run, "method": cfg.method, "batch": cfg.dossier_batch, "template": cfg.template,
                   "provider": cfg.provider, "model": cfg.model, "dossier_text": cfg.dossier_text,
                   "group_size": cfg.group_size, "merge_size": cfg.merge_size, "max_tokens": cfg.max_tokens,
                   "seed_stream": name, "seed_entropy": str(stream_entropy(cfg.master_seed, name)),
                   "anchors": {"high": hi.pid, "low": lo.pid,
                               "sha256": {s.pid: hashlib.sha256(s.jpeg).hexdigest() for s in (hi, lo)}},
                   "pool_digest": digest(pool), "groups": groups_of(pool, cfg.master_seed, cfg.run, cfg.group_size)}
        self.store.put("ArmBPlan", f"B/{cfg.run}", payload)
        return payload

    # one call, asked again once ---------------------------------------------------------------------------------------
    def _ask(self, what: str, parts: list[Part], parse):
        why = ""
        for attempt in (1, 2):
            worst = self.ledger.admit(SYSTEM, parts, self.cfg.max_tokens)
            try:
                reply = self.model.send(self.cfg.model, SYSTEM, parts, self.cfg.max_tokens)
            except ProviderError as e:
                if e.status is not None and e.status < 500 and e.status != 429:
                    self.ledger.book(what, parts, None, 0.0, str(e))  # refused before it ran: not billed
                    raise ArmBError(f"{what}: {e}") from e
                self.ledger.book(what, parts, None, worst, str(e))
                why = str(e)
                continue
            booked = self.ledger.book(what, parts, reply, worst)
            try:
                return parse(reply.text), reply, booked
            except ValueError as e:
                why = f"{e} (stop {reply.stop!r})"
                self.log(f"arm B: {what}, attempt {attempt}: {why}")
        raise ArmBError(f"{what}: no usable answer after two attempts: {why}")

    # the run ----------------------------------------------------------------------------------------------------------
    def run(self) -> dict[str, Any]:
        cfg, plan = self.cfg, self.plan()
        hi, lo = self.anchors()
        calibrated: dict[str, float] = {}
        in_group: dict[str, int] = {}
        for g, members in enumerate(plan["groups"]):
            key = f"B/{cfg.run}/group/{g:04d}"
            rec = self.store.get("ArmBGroup", key)
            if rec is None:
                order = shown_order(members, [hi.pid, lo.pid], cfg.master_seed, cfg.run, g)
                sigs = {hi.pid: hi, lo.pid: lo} | {p: self.signal(p) for p in members}
                shown = [sigs[p] for p in order]

                def parse(text: str, order=order) -> tuple[dict, dict]:
                    scores = parse_group(text, order)
                    return scores, calibrate(scores, hi.pid, lo.pid)

                (scores, _), reply, booked = self._ask(f"group {g}", group_prompt(shown, hi.pid, lo.pid), parse)
                self.store.put("ArmBGroup", key, {
                    "run": cfg.run, "group": g, "shown": order, "call": booked["n"], "text": reply.text,
                    "scores": {p: {"score": s, "rank": r} for p, (s, r) in sorted(scores.items())}})
                rec = self.store.get("ArmBGroup", key)
                self.log(f"arm B: group {g + 1} of {len(plan['groups'])}, {self.ledger.spent:.4f} USD spent")
            scores = {p: (v["score"], v["rank"]) for p, v in rec.payload["scores"].items()}
            calibrated |= calibrate(scores, hi.pid, lo.pid)
            in_group |= {p: scores[p][1] for p in members}
        first = sorted(calibrated, key=lambda p: (-calibrated[p], in_group[p], p))
        top = first[:min(cfg.merge_size, len(first))]
        key = f"B/{cfg.run}/merge"
        rec = self.store.get("ArmBMerge", key)
        if rec is None:
            shown = [self.signal(p) for p in sorted(top)]
            merged, reply, booked = self._ask("merge", merge_prompt(shown), lambda t: parse_merge(t, sorted(top)))
            self.store.put("ArmBMerge", key, {"run": cfg.run, "shown": sorted(top), "call": booked["n"],
                                              "text": reply.text, "order": merged})
            rec = self.store.get("ArmBMerge", key)
        merged = rec.payload["order"]
        order = merged + [p for p in first if p not in set(merged)]
        payload = {"arm": "B", "run": cfg.run, "method": cfg.method, "batch": cfg.dossier_batch,
                   "template": cfg.template, "provider": cfg.provider, "model": cfg.model, "rule": RULE,
                   "plan_digest": digest(plan),
                   "scores_digest": digest({p: round(v, 9) for p, v in sorted(calibrated.items())}),
                   "spent_usd": round(self.ledger.spent, 6), "calls": len(self.ledger.calls), "order": order}
        status = self.store.put(TYPE, f"B/{cfg.method}/{cfg.dossier_batch}/{cfg.template}", payload)
        return {"ranking": f"B/{cfg.method}/{cfg.dossier_batch}/{cfg.template}", "candidates": len(order),
                "calls": len(self.ledger.calls), "spent_usd": round(self.ledger.spent, 4), "record": status}

    def estimate(self) -> dict[str, Any]:
        """The worst case of a run from scratch, before any call: what the cap must allow."""
        cfg, pool = self.cfg, self.pool()
        hi, lo = self.anchors()
        groups = groups_of(pool, cfg.master_seed, cfg.run, cfg.group_size)
        worst = 0.0
        for members in groups:
            shown = [hi, lo] + [Signal(p, b"", self.signal(p).text if cfg.dossier_text else "") for p in members]
            worst += self.ledger.worst(SYSTEM, group_prompt(shown, hi.pid, lo.pid), cfg.max_tokens)
        merge = [Signal(p, b"", "x" * (1500 if cfg.dossier_text else 0)) for p in pool[:cfg.merge_size]]
        worst += self.ledger.worst(SYSTEM, merge_prompt(merge), cfg.max_tokens)
        return {"pool": len(pool), "groups": len(groups), "calls": len(groups) + 1,
                "images": len(pool) + 2 * len(groups) + min(cfg.merge_size, len(pool)),
                "worst_usd_without_retries": round(worst, 2), "cap_usd": cfg.cap_usd}


def metered_key(secrets: dict, provider: str) -> str:
    """Arm B's key from the secret file's `["arm-b"]` section; refuses one not declared metered (a subscription
    login cannot be taken over, pilot plan, Phase 2)."""
    sec = secrets.get("arm-b") or {}
    if sec.get("provider") != provider:
        raise ArmBError(f'the secret file has no ["arm-b"] key for {provider} (provider = "{provider}")')
    if sec.get("metered") is not True:
        raise ArmBError('arm B needs a metered key: set metered = true in ["arm-b"] only for a pay-per-use API key')
    if not sec.get("key"):
        raise ArmBError('["arm-b"] has no key')
    return str(sec["key"])


def cmd_rank_b(cache: Path, config: Path, secrets_path: Path, *, estimate_only: bool) -> int:
    from ..forum.oauth import read_secrets

    cfg = RunConfig.load(config)
    if estimate_only:
        arm = ArmB(cfg, cache, model=None)  # type: ignore[arg-type]
        print(json.dumps(arm.estimate()))
        return 0
    key = metered_key(read_secrets(secrets_path), cfg.provider)
    arm = ArmB(cfg, cache, client(cfg.provider, key))
    try:
        print(json.dumps(arm.run()))
    except CapReached as e:
        print(json.dumps({"stopped": str(e), "spent_usd": round(arm.ledger.spent, 4)}))
        return 2
    return 0
