"""Arm B: one inexpensive model ranks the pool in seeded groups, then merges the top (implementation plan T7; pilot
plan, Phase 2, "The three arms" and "Arm B").

- **Pool**: the dossiers of the batch, or a sample of `pool_sample` (at most 198) drawn by the seed stream
  `arm-b/<run>/pool`, since a FORUM task holds at most 200 pictures and the two anchors take two of them.
- **Groups**: the pool, shuffled by the seed stream `arm-b/<run>/groups` of the master seed, cut into groups of
  `group_size` (20); each group is sent with the two anchors in one call, every signal as its plot sheet (and its
  dossier text where the run file says so), the 22 in an order the stream `arm-b/<run>/order/<group>` draws.
- **The answer** of a group is JSON: every signal once with a priority score from 0 to 100 and its rank in the group;
  the rank kept is the order of the scores (the model's rank breaks a tie of scores), since models give clear scores
  but ranks with gaps and doubles.
  An answer that does not parse, leaves a signal out or names one twice is asked again once (both calls booked); a
  second failure stops the run, which a later start resumes from the groups already answered.
- **Calibration**: the anchors are two fixed cases shared by every group, `high` (a clear planet transit) and `low`
  (a clear false positive). A candidate's calibrated score is `(score - low) / (high - low)` with the anchors' scores
  in its own group, so groups that use the scale differently become comparable. A group whose high anchor does not
  score above its low anchor is treated as an answer that does not parse.
- **Merge**: the `merge_size` (30 to 40) best by calibrated score (then rank in the group, then pseudonym) are sent
  again in one call, and the model returns their order; ranks 1 to `merge_size`, and so the band 11 to 30, come from
  that one ordering, the rest follow by calibrated score.

The model is called through FORUM's model process over MCP (`forum_model.py`), as the person signed in with
`transitsieve forum sign-in forum`: an administrator's calls take the installation's access chosen on FORUM's
providers page, anyone else's their own key. A subscription's sign-in is allowed; FORUM's page says what it means at
the choice, and the estimate and the run say it again before the first call (its calls are not billed per token, the
ledger books them at the price table and no usage export reconciles them); a run on a Phase 2 batch refuses it
(decision 2 of the preregistration: the installation's API key) and is held to the comparison's cap over arms B and C
before its first call (`phase2/budget.py`). The plan records the access, so a resume on another kind of access stops. Every call has an id derived from the run, the group and the attempt: a resume asks
FORUM for an answer it already holds under the same id, which is paid and booked once.

Every answer is kept as an `ArmBGroup`/`ArmBMerge` record; the order is the `Ranking` record
`B/<method>/<batch>/<template>`. Arm B never reads the sealed ledger (`tests/test_import_graph.py`).
"""

from __future__ import annotations

import hashlib
import datetime as dt
import json
import math
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from ..phase2 import budget as phase2
from ..phase3 import budget as phase3
from ..phase5 import budget as phase5
from ..records import RecordStore
from ..records.seeds import stream, stream_entropy
from ..records.store import digest
from .forum_model import PROMPT_CHARS, TASK_PICTURES, ForumModel, flatten, forum_worst_usd
from .ledger import CapReached, Ledger, Price, blended, read_prices
from .model import Image, Model, Part, ProviderError, Text

TYPE = "Ranking"
RULE = ("seeded groups with two anchors, the rank in a group by the model's score, then its own rank, then pseudonym; scores calibrated (score - low) / (high - low) in each group, the top "
        "merge_size ordered by one merge call, the rest by calibrated score, then rank in the group, then pseudonym")
PID = re.compile(r"^[A-Z]{5}-\d{1,2}$")


class ArmBError(Exception):
    pass


SUBSCRIPTION_NOTICE = (
    "Note: FORUM reaches {model} through a subscription's sign-in. Arm B's calls are then not billed per token: the "
    "ledger books them at the run's price table (slot accounting) and no usage export of the provider can reconcile "
    "them; the subscription's limits apply, and its terms may not allow automated use. For a run whose cost the "
    "provider's bill shows, an administrator enters an API key for the provider on FORUM's providers page.")
NOT_AVAILABLE = (
    "FORUM offers no {model} to this sign-in: an administrator's calls take the installation's models (FORUM's "
    "providers page), anyone else's their own key (FORUM's settings, My model access)")
POOL_MAX = TASK_PICTURES - 2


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
    cap_usd: float
    room: str  # the FORUM room whose task holds arm B's pictures
    prices: Path  # the price table (`[[price]]`, with its source and date)
    anchor_high: Path  # a dossier file (`<dir>/<pid>.md`); its sheet is `<pid>.jpg` beside it
    anchor_low: Path
    group_size: int = 20
    merge_size: int = 40
    max_tokens: int = 4000
    dossier_text: bool = False
    pool_sample: int = POOL_MAX
    task: str = ""  # the task's name in the room; unset: "arm B <run>"
    # the run whose seed streams draw the pool, the groups and the order shown (unset: this run), so runs of other
    # models can see exactly what another run saw; such a run's ranking is keyed with its own name
    seed_run: str = ""

    @property
    def seeds(self) -> str:
        return self.seed_run or self.run

    @property
    def ranking_key(self) -> str:
        base = f"B/{self.method}/{self.dossier_batch}/{self.template}"
        return base if not self.seed_run or self.seed_run == self.run else f"{base}/{self.run}"

    @property
    def task_name(self) -> str:
        return self.task or f"arm B {self.run}"

    @staticmethod
    def load(path: Path, batch: str | None = None) -> "RunConfig":
        """A run file; one with `{batch}` in it (config/arm-b-p2.toml) serves every batch and needs `batch`."""
        text = path.read_text(encoding="utf-8")
        if ("{batch}" in text) != (batch is not None):
            raise ValueError(f"{path.name}: a run file with {{batch}} needs --batch, and only such a file takes it")
        if batch is not None:
            if not (phase2.is_phase2(batch) or phase3.method_of(batch) or phase5.is_phase5(batch)):  # only batches a cap's check holds for
                raise ValueError(f"{path.name} serves the Phase 2 batches only (p2-1 to p2-8, p2-r1), or Phase 3's "
                                 f"evaluation batches (<method>-e1 to -e8, -r1), or Phase 5's, not {batch!r}")
            text = text.replace("{batch}", batch)
        doc = tomllib.loads(text)
        if "serves" in doc and (batch is None or not doc["serves"][0] <= int(batch.rsplit("-", 1)[1]) <= doc["serves"][1]):
            raise ValueError(f"{path.name} serves the batches {doc['serves'][0]} to {doc['serves'][1]}, not {batch}")
        here = path.parent
        seed_file = here / doc["seed_config"]
        master = tomllib.loads(seed_file.read_text(encoding="utf-8"))["master_seed"]
        if batch is not None and phase3.method_of(batch) not in (None, doc["method"]):
            raise ValueError(f"{path.name} runs {doc['method']}, not the batches of {phase3.method_of(batch)}")
        cfg = RunConfig(run=doc["run"], method=doc["method"], dossier_batch=doc["dossier_batch"],
                        template=doc["template"], master_seed=int(master), provider=doc["provider"],
                        model=doc["model"], cap_usd=float(doc["cap_usd"]), room=doc["room"],
                        prices=here / doc["prices"], task=str(doc.get("task", "")),
                        pool_sample=int(doc.get("pool_sample", POOL_MAX)), seed_run=str(doc.get("seed_run", "")),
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
        if not 1 <= self.pool_sample <= POOL_MAX:
            raise ValueError(f"pool_sample is 1 to {POOL_MAX} (a FORUM task holds {TASK_PICTURES} pictures, two are the anchors)")
        if self.dossier_text:
            raise ValueError("dossier_text: FORUM takes at most 40,000 characters a call, fewer than 40 dossiers")


def read_signal(md: Path, with_text: bool) -> Signal:
    pid = md.stem
    jpg = md.with_suffix(".jpg")
    if not PID.match(pid) or not jpg.exists():
        raise ArmBError(f"{md}: not a dossier with its sheet beside it")
    return Signal(pid, jpg.read_bytes(), md.read_text(encoding="utf-8") if with_text else "")


def sample_of(pids: list[str], master: int, run: str, size: int) -> list[str]:
    """The pool of the run: every dossier, or `size` of them drawn by the seed stream `arm-b/<run>/pool`."""
    order = sorted(pids)
    if len(order) <= size:
        return order
    perm = stream(master, f"arm-b/{run}/pool").permutation(len(order))
    return sorted(order[i] for i in perm[:size])


def call_id(run: str, what: str, k: int) -> str:
    """FORUM's id of a call (8 to 64 letters, digits, - and _): the run, the group or merge, the attempt."""
    return "tsb-" + hashlib.sha256(f"{run}\0{what}\0{k}".encode()).hexdigest()[:40]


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
    """`pid -> (score, rank)`; ValueError naming the first fault. The rank in the group follows the scores (then the
    model's own rank, then the pseudonym): a model's ranks need not be 1 to n each once, only whole numbers from 1 up,
    since they break ties only (models give clear scores and careless ranks; Sonnet 5.5 ranked an anchor 23 of 22)."""
    try:
        rows = _json(text)["signals"]
    except (ValueError, KeyError, TypeError) as e:
        raise ValueError(f"not the JSON asked for: {e}") from None
    got: dict[str, tuple[float, int]] = {}
    for r in rows if isinstance(rows, list) else []:
        if not isinstance(r, dict):
            raise ValueError("a row is not an object")
        pid, score, rank = r.get("signal"), r.get("score"), r.get("rank")
        if pid not in pids:
            raise ValueError(f"a signal not in the group: {pid!r}")
        if pid in got:
            raise ValueError(f"{pid} twice")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score) \
                or not 0 <= score <= 100:
            raise ValueError(f"{pid}: the score {score!r} is not a number from 0 to 100")
        if isinstance(rank, bool) or not isinstance(rank, int) or rank < 1:
            raise ValueError(f"{pid}: the rank {rank!r} is not a whole number from 1 up")
        got[pid] = (float(score), rank)
    if set(got) != set(pids):
        raise ValueError(f"signals left out: {sorted(set(pids) - set(got))}")
    order = sorted(got, key=lambda p: (-got[p][0], got[p][1], p))
    return {p: (got[p][0], order.index(p) + 1) for p in pids}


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
    def __init__(self, cfg: RunConfig, cache: Path, model: Model, *, store: RecordStore | None = None,
                 log=print, today: str | None = None):
        self.cfg, self.cache, self.model, self.log = cfg, cache, model, log
        self.store = store or RecordStore(cache / "records")
        self.dir = cache / "dossiers" / cfg.method / cfg.dossier_batch / cfg.template
        label = f"{cfg.provider}/{cfg.model}"
        d = model.describe(cfg.provider, cfg.model)
        self.described = d
        self.available = bool(d.get("available"))
        if self.available:
            if not d.get("images"):
                raise ArmBError(f"{label} takes no pictures")
            need = max(cfg.group_size + 2, cfg.merge_size)
            if int(d.get("pictures", 0)) < need:
                raise ArmBError(f"FORUM takes {d.get('pictures')} pictures a call, fewer than {need}")
            if int(d.get("maxTokens", 0)) < cfg.max_tokens:
                raise ArmBError(f"FORUM takes at most {d.get('maxTokens')} answer tokens a call, max_tokens is {cfg.max_tokens}")
            if not d.get("usdPerM"):
                raise ArmBError(f"FORUM has no list price of {label}, so it cannot hold the calls to the daily cap")
        self.access = {"type": "forum", "subscription": bool(d.get("subscription"))}
        held = self.store.get("ArmBPlan", f"B/{cfg.run}")
        if held is not None:  # the price frozen at the first start
            price = Price.from_record(held.payload["price"])
        else:
            price = read_prices(cfg.prices, cfg.provider, cfg.model)
            if self.available and abs(blended(price) - float(d["usdPerM"])) > 0.0006:
                raise ArmBError(f"the price table blends to {blended(price):.4f} USD per million tokens for {label}, "
                                f"FORUM's list price is {d['usdPerM']}: a stale table or another model")
        self.ledger = Ledger(self.store, f"B/{cfg.run}", price, cfg.cap_usd, subscription=self.access["subscription"])

    def notice(self) -> str | None:
        """What the person must know before the first call: a subscription's sign-in, or a model FORUM does not offer."""
        label = f"{self.cfg.provider}/{self.cfg.model}"
        if not self.available:
            return NOT_AVAILABLE.format(model=label)
        if self.access["subscription"]:
            return SUBSCRIPTION_NOTICE.format(model=label)
        return None

    # the inputs ---------------------------------------------------------------------------------------------------
    def dossiers(self) -> list[str]:
        pids = sorted(p.stem for p in self.dir.glob("*.md") if PID.match(p.stem))
        if not pids:
            raise ArmBError(f"no dossiers in {self.dir}")
        return pids

    def pool(self) -> list[str]:
        return sample_of(self.dossiers(), self.cfg.master_seed, self.cfg.seeds, self.cfg.pool_sample)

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
        cfg, every = self.cfg, self.dossiers()
        pool = sample_of(every, cfg.master_seed, cfg.seeds, cfg.pool_sample)
        hi, lo = self.anchors()
        if {hi.pid, lo.pid} & set(every):
            raise ArmBError("an anchor is among the batch's dossiers")
        name = f"arm-b/{cfg.seeds}/groups"
        payload = {"run": cfg.run, "method": cfg.method, "batch": cfg.dossier_batch, "template": cfg.template,
                   "provider": cfg.provider, "model": cfg.model, "dossier_text": cfg.dossier_text,
                   "group_size": cfg.group_size, "merge_size": cfg.merge_size, "max_tokens": cfg.max_tokens,
                   "price": self.ledger.price.as_record(), "access": self.access, "room": cfg.room,
                   "task": cfg.task_name, "dossiers": len(every), "dossiers_digest": digest(every),
                   "pool_sample": cfg.pool_sample, "pool_stream": f"arm-b/{cfg.seeds}/pool",
                   "seed_stream": name, "seed_entropy": str(stream_entropy(cfg.master_seed, name)),
                   "anchors": {"high": hi.pid, "low": lo.pid,
                               "sha256": {s.pid: hashlib.sha256(s.jpeg).hexdigest() for s in (hi, lo)}},
                   "pool_digest": digest(pool), "groups": groups_of(pool, cfg.master_seed, cfg.seeds, cfg.group_size)}
        self.store.put("ArmBPlan", f"B/{cfg.run}", payload)
        return payload

    # one call, asked again once ---------------------------------------------------------------------------------------
    def _ask(self, what: str, parts: list[Part], parse):
        why = ""
        base = self.ledger.spoilt(what)  # a resume asks anew after calls that gave nothing usable
        for attempt in (0, 1):
            cid = call_id(self.cfg.run, what, base + attempt)
            had = self.ledger.held(cid)
            worst = had["worst_usd"] if had else self.ledger.admit(SYSTEM, parts, self.cfg.max_tokens)
            try:
                reply = self.model.send(self.cfg.model, SYSTEM, parts, self.cfg.max_tokens,
                                        provider=self.cfg.provider, call_id=cid)
            except ProviderError as e:
                if not e.sent:  # it never started: nothing to book, nothing to ask again
                    raise ArmBError(f"{what}: {e}") from e
                self.ledger.book(what, parts, None, worst, str(e), call_id=cid)  # perhaps billed: its worst case
                why = str(e)
                continue
            booked = self.ledger.book(what, parts, reply, worst, call_id=cid)
            label = f"{self.cfg.provider}/{self.cfg.model}"
            if phase5.is_phase5(self.cfg.dossier_batch) and reply.model != label:
                raise ArmBError(f"{what}: FORUM reports the model {reply.model or 'without a name'}, not {label}: Phase 5 stops")
            try:
                return parse(reply.text), reply, booked
            except ValueError as e:
                why = str(e)
                self.ledger.unusable(cid, why)
                self.log(f"arm B: {what}, attempt {attempt + 1}: {why}")
        raise ArmBError(f"{what}: no usable answer after two attempts: {why}")

    # the run ----------------------------------------------------------------------------------------------------------
    def run(self) -> dict[str, Any]:
        cfg = self.cfg
        if not self.available:
            raise ArmBError(self.notice() or "the model is not available")
        if phase2.is_phase2(cfg.dossier_batch) and self.store.get(TYPE, cfg.ranking_key) is None:
            if self.access["subscription"]:  # decision 2: the installation's API key, billed per token
                raise ArmBError("a Phase 2 run of arm B goes through an API key, not a subscription's sign-in")
            # the comparison's cap over arms B and C (phase2/budget.py): this run may still spend up to its own cap
            phase2.admit(self.store, arm="B", batch=cfg.dossier_batch, run=f"B/{cfg.run}",
                         reserve_usd=max(0.0, cfg.cap_usd - self.ledger.spent))
        if phase3.method_of(cfg.dossier_batch) and self.store.get(TYPE, cfg.ranking_key) is None:
            # Phase 3's evaluation batches: the API key and the cap over the method's batches (phase3/budget.py)
            phase3.admit(self.store, batch=cfg.dossier_batch, run=f"B/{cfg.run}",
                         reserve_usd=max(0.0, cfg.cap_usd - self.ledger.spent),
                         subscription=bool(self.access["subscription"]))
        if phase5.is_phase5(cfg.dossier_batch) and self.store.get(TYPE, cfg.ranking_key) is None:
            phase5.admit(self.store, batch=cfg.dossier_batch, run=f"B/{cfg.run}",
                         reserve_usd=max(0.0, cfg.cap_usd - self.ledger.spent),
                         subscription=bool(self.access["subscription"]))
        plan = self.plan()
        hi, lo = self.anchors()
        calibrated: dict[str, float] = {}
        in_group: dict[str, int] = {}
        for g, members in enumerate(plan["groups"]):
            key = f"B/{cfg.run}/group/{g:04d}"
            rec = self.store.get("ArmBGroup", key)
            if rec is None:
                order = shown_order(members, [hi.pid, lo.pid], cfg.master_seed, cfg.seeds, g)
                sigs = {hi.pid: hi, lo.pid: lo} | {p: self.signal(p) for p in members}
                shown = [sigs[p] for p in order]

                def parse(text: str, order=order) -> tuple[dict, dict]:
                    scores = parse_group(text, order)
                    return scores, calibrate(scores, hi.pid, lo.pid)

                (scores, _), reply, booked = self._ask(f"group {g}", group_prompt(shown, hi.pid, lo.pid), parse)
                self.store.put("ArmBGroup", key, {
                    "run": cfg.run, "group": g, "shown": order, "call": booked["call_id"], "text": reply.text,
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
            self.store.put("ArmBMerge", key, {"run": cfg.run, "shown": sorted(top), "call": booked["call_id"],
                                              "text": reply.text, "order": merged})
            rec = self.store.get("ArmBMerge", key)
        merged = rec.payload["order"]
        order = merged + [p for p in first if p not in set(merged)]
        payload = {"arm": "B", "run": cfg.run, "method": cfg.method, "batch": cfg.dossier_batch,
                   "template": cfg.template, "provider": cfg.provider, "model": cfg.model, "rule": RULE,
                   "pool": len(first), "dossiers": plan["dossiers"],
                   "plan_digest": digest(plan),
                   "scores_digest": digest({p: round(v, 9) for p, v in sorted(calibrated.items())}),
                   "spent_usd": round(self.ledger.spent, 6), "calls": len(self.ledger.calls), "order": order}
        status = self.store.put(TYPE, cfg.ranking_key, payload)
        return {"ranking": cfg.ranking_key, "candidates": len(order),
                "calls": len(self.ledger.calls), "spent_usd": round(self.ledger.spent, 4), "record": status}

    def estimate(self) -> dict[str, Any]:
        """The worst case of a run from scratch, before any call: what the cap must allow, and what FORUM books
        against the connection's daily cap (each call's worst case in whole cents, at least one)."""
        cfg, pool = self.cfg, self.pool()
        hi, lo = self.anchors()
        groups = groups_of(pool, cfg.master_seed, cfg.seeds, cfg.group_size)
        usd_per_m = float(self.described.get("usdPerM") or blended(self.ledger.price))
        worst = forum = 0.0
        prompts = [group_prompt([hi, lo] + [Signal(p, b"") for p in members], hi.pid, lo.pid) for members in groups]
        prompts.append(merge_prompt([Signal(p, b"") for p in pool[:cfg.merge_size]]))
        for parts in prompts:
            worst += self.ledger.worst(SYSTEM, parts, cfg.max_tokens)
            text, images = flatten(parts)
            if len(text) > PROMPT_CHARS:
                raise ArmBError(f"a prompt of {len(text)} characters, more than FORUM's {PROMPT_CHARS}")
            forum += forum_worst_usd(usd_per_m, len(SYSTEM) + len(text), len(images), cfg.max_tokens)
        p = self.ledger.price
        return {"model": f"{cfg.provider}/{cfg.model}", "access": self.access, "available": self.available,
                "price": {"usd_per_mtok_in": p.usd_per_mtok_in, "usd_per_mtok_out": p.usd_per_mtok_out,
                          "source": p.source, "as_of": p.as_of, "forum_usd_per_m": self.described.get("usdPerM")},
                "dossiers": len(self.dossiers()), "pool": len(pool), "groups": len(groups), "calls": len(groups) + 1,
                "images": len(pool) + 2 * len(groups) + min(cfg.merge_size, len(pool)),
                "worst_usd_without_retries": round(worst, 2), "cap_usd": cfg.cap_usd,
                "forum_daily_cap_usd_without_retries": round(forum, 2)}


def cmd_rank_b(cache: Path, config: Path, secrets: Path, *, estimate_only: bool, batch: str | None = None) -> int:
    from ..forum.mcp import McpClient
    from ..forum.oauth import OAuthTokens

    cfg = RunConfig.load(config, batch)
    tokens = OAuthTokens("forum", secrets_path=secrets)
    arm = ArmB(cfg, cache, ForumModel(McpClient(tokens.endpoint, tokens), cfg.room, cfg.task_name,
                                      log=lambda e: print(json.dumps(e), file=sys.stderr)),
               log=lambda m: print(m, file=sys.stderr))
    note = arm.notice()
    if note:
        print(note, file=sys.stderr)
    if estimate_only:
        print(json.dumps(arm.estimate()))
        return 0
    try:
        print(json.dumps(arm.run()))
    except CapReached as e:
        print(json.dumps({"stopped": str(e), "spent_usd": round(arm.ledger.spent, 4)}))
        return 2
    except phase2.BudgetStop as e:
        print(json.dumps({"stopped": str(e), "spent_usd": round(arm.ledger.spent, 4)}))
        return 2
    return 0
