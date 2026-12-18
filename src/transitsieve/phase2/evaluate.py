"""The Phase 2 evaluation: the eight batches' frozen rankings against the sealed split's labels (preregistrations/phase2/,
"Reference positives and the measure" and "The decision").

What it reads, in this order, and refuses on:

1. the build: no uncommitted change to the code (`build_check`: `evaluate.run.BUILD_PATHS` against HEAD), so the
   result is tied to one commit; untracked Python files that nothing tracked imports are named with their digests;
2. the rankings: arm A `A/kepler-5/<batch>/0f5b80c54dd3`, arm B `B/kepler-5/<batch>/0f5b80c54dd3`, arm C the newest of
   `C/<batch>/dev4`, `C/<batch>/dev2`, `C/<batch>` (the deviations of `phase2/log.md`), for all eight batches; each
   batch's arm C ranking is rebuilt by `batch.run.replay` from what the batch froze;
3. what can be checked without a label (`preflight`): every signal resolves through the sealed pseudonyms to a public
   `Signal` record, every star is of the sealed split, the sealed evaluation exists;
4. the opening: a `Phase2Opening` record `phase2` in the sealed ledger with the digests of the 24 rankings and the
   commit, written before any label is read. Written once; a later run is refused unless the rankings are the same ones
   (the evaluation again, for reproducibility, not a second look at changed rankings);
5. the labels: the sealed split's `EvaluationRow`s of kepler-5 under evaluator `3b2e054370fe` (opened for the Phase 1
   exit), the strata (`SampleLabel`), the host rows (`HostRows`), and each batch's pseudonyms (`Pseudonym p2-<n>/*`).

A **reference positive** is a signal that is the strict match of an INJ1 train or of a catalogue train on a star of
the confirmed stratum: the definition `scripts/power_phase2.py` simulated with. **INJ1-only** counts stand beside.
An **unclassified** signal is one no reference train took (no evaluation row names it, strict or by alias), on the
ordinary (`dr25`) curve of a field-stratum star with no KOI: left out of the decision, reported with the bounds that count these first as positives (`upper`) and then as
not (`lower`, the decision's own count).

The decision is `decide.py`'s fixed sequence: B against A, then C against B only if B passed (C against B and against A
are reported in any case, as diagnostics when B fails). Out: aggregates only, by batch and in all (counts, p-values,
gates, the outcome); no star, pseudonym or signal. The public record `Phase2Result phase2/<commit>`: the evaluation is
deterministic, so a run again with the same rankings at a later commit gives the same counts under a key of its own;
`Phase2Opening` keeps the commit of the first run.
"""

from __future__ import annotations

import hashlib
import json
import secrets
import time
from pathlib import Path
from typing import Any

from ..records import RecordStore
from ..records.sealed import SealedLedger
from ..records.store import DigestConflict
from . import decide as dec
from .draw import BATCHES

METHOD, SAMPLE, SPLIT, EVALUATOR, TEMPLATE = "kepler-5", "phase1", "sealed", "3b2e054370fe", "0f5b80c54dd3"
ARMS = ("A", "B", "C")


class Refused(Exception):
    pass


def ranking_keys(store: RecordStore, batch: str) -> dict[str, str]:
    keys = {"A": f"A/{METHOD}/{batch}/{TEMPLATE}", "B": f"B/{METHOD}/{batch}/{TEMPLATE}"}
    keys["C"] = next((k for k in (f"C/{batch}/dev4", f"C/{batch}/dev2", f"C/{batch}") if store.get("Ranking", k)),
                     f"C/{batch}")
    return keys


def rankings(store: RecordStore, batches: list[str]) -> tuple[dict[str, dict[str, list[str]]], dict[str, str]]:
    """{batch: {arm: order}} and {ranking key: its record's digest}."""
    orders, digests = {}, {}
    for b in batches:
        orders[b] = {}
        for arm, key in ranking_keys(store, b).items():
            rec = store.get("Ranking", key)
            if rec is None:
                raise Refused(f"no Ranking {key}: the batches are not all frozen")
            orders[b][arm] = list(rec.payload["order"])
            digests[key] = rec.sha256
        if not (sorted(orders[b]["A"]) == sorted(orders[b]["B"]) == sorted(orders[b]["C"])):
            raise Refused(f"{b}: the three arms do not rank the same signals")
    return orders, digests


def claim(sealed: SealedLedger, digests: dict[str, str], commit: str) -> dict[str, Any]:
    """The single opening of the Phase 2 labels, before any is read. Again with the same rankings: the held record."""
    held = sealed.get("Phase2Opening", "phase2")
    if held is not None:
        if held.payload["rankings"] != digests:
            raise Refused("the Phase 2 labels were opened for other rankings; they are opened once")
        return held.payload
    payload = {"rankings": digests, "commit": commit, "nonce": secrets.token_hex(16), "ts": time.time()}
    try:
        sealed.put("Phase2Opening", "phase2", payload)
    except DigestConflict:
        raise Refused("the Phase 2 labels were opened at the same time by another run") from None
    return payload


def labels(sealed: SealedLedger) -> dict[str, set]:
    """From the sealed split's evaluation: the (kic, variant, signal) sets `positive`, `inj1` and `taken` (any train's
    match, strict or by alias), the stars `koi_free_field` (field stratum, no KOI) and `sealed` (the split's stars)."""
    stratum = {int(r.key.split("/")[1]): r.payload.get("stratum") for r in sealed.records("SampleLabel")
               if r.key.startswith(SAMPLE + "/")}
    split = {int(r.key.split("/")[1]): r.payload["split"] for r in sealed.records("SplitAssignment")
             if r.key.startswith(SAMPLE + "/")}
    kois = {int(r.key.split("/")[1]): len(r.payload.get("koi") or []) for r in sealed.records("HostRows")
            if r.key.startswith(SAMPLE + "/")}
    if sealed.get("EvaluationIndex", f"{METHOD}/{SAMPLE}/{SPLIT}/{EVALUATOR}") is None:
        raise Refused(f"no evaluation of the {SPLIT} split by evaluator {EVALUATOR}")
    positive, inj1, taken = set(), set(), set()
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 7 or k[0] != METHOD or k[1] != SAMPLE or k[2] != SPLIT or k[3] != EVALUATOR:
            continue
        p = r.payload
        if p.get("signal") is None:
            continue
        kic, variant = int(p["kic"]), str(p["variant"])
        key = (kic, variant, int(p["signal"]))
        taken.add(key)
        if p.get("match") != "strict":
            continue
        if p.get("kind") == "injected" and variant == "inj1":
            positive.add(key)
            inj1.add(key)
        elif p.get("kind") == "catalogue" and stratum.get(kic) == "confirmed":
            positive.add(key)
    return {"positive": positive, "inj1": inj1, "taken": taken,
            "koi_free_field": {k for k, s in stratum.items() if s == "field" and kois.get(k) == 0},
            "sealed": {k for k, s in split.items() if s == SPLIT}}


def unclassified(where: tuple[int, str, int], lab: dict[str, set]) -> bool:
    """A signal on the ordinary curve of a KOI-free field star that no reference train took."""
    kic, variant, _ = where
    return variant == "dr25" and kic in lab["koi_free_field"] and where not in lab["taken"]


def resolve(sealed: SealedLedger, batch: str, order: list[str]) -> dict[str, tuple[int, str, int]]:
    """Each signal pseudonym of the batch (`<curve>-<n>`) to its (kic, variant, n), from the sealed map."""
    curve = {}
    for r in sealed.records("Pseudonym"):
        b, pid = r.key.split("/", 1)
        if b == batch:
            curve[pid] = (int(r.payload["kic"]), str(r.payload["variant"]))
    out = {}
    for spid in order:
        pid, n = spid.rsplit("-", 1)
        if pid not in curve:
            raise Refused(f"{batch}: a signal of the ranking has no pseudonym in the sealed map")
        out[spid] = (*curve[pid], int(n))
    return out


def preflight(store: RecordStore, sealed: SealedLedger, orders: dict[str, dict[str, list[str]]]
              ) -> dict[str, dict[str, tuple[int, str, int]]]:
    """What can be checked without a label, before the opening: every signal of every batch resolves through the
    batch's pseudonyms to a (kic, variant, n) whose public `Signal` record `kepler-5/<kic>/<variant>/<n>` exists (so the
    pseudonym's suffix is the evaluator's signal index), every star is of the sealed split, and the sealed split's
    evaluation by this evaluator exists."""
    if sealed.get("EvaluationIndex", f"{METHOD}/{SAMPLE}/{SPLIT}/{EVALUATOR}") is None:
        raise Refused(f"no evaluation of the {SPLIT} split by evaluator {EVALUATOR}")
    split = {int(r.key.split("/")[1]): r.payload["split"] for r in sealed.records("SplitAssignment")
             if r.key.startswith(SAMPLE + "/")}
    signals = {r.key for r in store.records("Signal") if r.key.startswith(METHOD + "/")}
    out = {}
    for b, arms in orders.items():
        where = resolve(sealed, b, arms["A"])
        stars = {x[0] for x in where.values()}
        if any(split.get(k) != SPLIT for k in stars):
            raise Refused(f"{b}: {sum(split.get(k) != SPLIT for k in stars)} stars not of the {SPLIT} split")
        lost = sum(f"{METHOD}/{k}/{v}/{n}" not in signals for k, v, n in where.values())
        if lost:
            raise Refused(f"{b}: {lost} signals of the ranking have no Signal record of {METHOD}")
        out[b] = where
    return out


def _decisions(orders: dict[str, dict[str, list[str]]], sets: list[set[str]]) -> dict[str, Any]:
    by = {arm: [orders[b][arm] for b in orders] for arm in ARMS}
    return {"B_vs_A": dec.decide(by["B"], by["A"], sets), "C_vs_B": dec.decide(by["C"], by["B"], sets),
            "C_vs_A": dec.decide(by["C"], by["A"], sets)}


def build_check(head: str) -> str | None:
    """Why the code is not HEAD's, or None: no uncommitted change to `evaluate.run.BUILD_PATHS`. Untracked Python files
    under `src/transitsieve` are allowed when nothing tracked imports them (the owner's work in progress); they are
    named, with their digests, in the result."""
    from ..evaluate.run import BUILD_PATHS, _git
    changed = _git("diff", "--name-only", head, "--", *BUILD_PATHS).stdout.split()
    if changed:
        return f"uncommitted changes: {', '.join(changed[:5])}"
    for f in untracked():
        mod = Path(f).stem
        used = _git("grep", "-l", "-E", rf"(from \.+{mod} import|import .*\b{mod}\b|\.{mod} import)", "--",
                    "src/transitsieve").stdout.split()
        if used:
            return f"untracked {f} is imported by {', '.join(used[:3])}"
    return None


def untracked() -> list[str]:
    from ..evaluate.run import _git
    return sorted(p for p in _git("ls-files", "--others", "--exclude-standard", "--", "src/transitsieve").stdout.split()
                  if p.endswith(".py"))


def evaluate(cache: Path, *, build_check=build_check, replay=None) -> dict[str, Any]:
    from ..batch.run import replay as replay_batch
    from ..evaluate.run import REPO, _git

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    head = _git("rev-parse", "HEAD").stdout.strip()
    differs = build_check(head)
    if differs:
        raise Refused(f"the build is not the last commit: {differs}")
    aside = {f: sha256_file(REPO / f) for f in untracked()}
    batches = list(BATCHES)
    orders, digests = rankings(store, batches)
    for b in batches:  # arm C rebuilt from what each batch froze
        (replay or replay_batch)(cache, b)
    where = preflight(store, sealed, orders)  # every structural check before the opening: no label read yet
    opening = claim(sealed, digests, head)
    lab = labels(sealed)
    pos, inj1, upper, per = [], [], [], []
    for b in batches:
        w = where[b]
        p = {s for s, x in w.items() if x in lab["positive"]}
        i = {s for s, x in w.items() if x in lab["inj1"]}
        u = {s for s, x in w.items() if unclassified(x, lab)}
        pos.append(p), inj1.append(i), upper.append(p | u)
        per.append({"batch": b, "signals": len(w), "positives": len(p), "inj1": len(i), "unclassified": len(u)})
    main = _decisions(orders, pos)
    result = {
        "method": METHOD, "evaluator": EVALUATOR, "sample": SAMPLE, "split": SPLIT, "commit": head,
        "untracked_not_imported": aside,
        "rankings": digests, "opening_ts": opening["ts"], "batches": per,
        "decisions": main,
        "outcome": dec.outcome(main["B_vs_A"], main["C_vs_B"] if main["B_vs_A"]["passed"] else None),
        "inj1_only": _decisions(orders, inj1),
        "unclassified_as_positives": _decisions(orders, upper),
    }
    store.put("Phase2Result", f"phase2/{head[:12]}", result)  # a run again at a later commit: a record of its own
    return result


def summary(result: dict[str, Any]) -> dict[str, Any]:
    """The few numbers a reader needs first."""
    def short(d):
        return {"challenger_top20": sum(x["challenger"] for x in d["batches"]),
                "incumbent_top20": sum(x["incumbent"] for x in d["batches"]), "b": d["b"], "c": d["c"],
                "net_gain": d["net_gain"], "d": d["d"], "p_mcnemar": round(d["p_mcnemar"], 4),
                "p_permutation": round(d["p_permutation"], 4), "gates": d["gates"], "passed": d["passed"]}
    return {"outcome": result["outcome"], "positives": sum(x["positives"] for x in result["batches"]),
            "signals": sum(x["signals"] for x in result["batches"]),
            **{k: short(v) for k, v in result["decisions"].items()}}


def cmd_evaluate(cache: Path) -> int:
    try:
        res = evaluate(cache)
    except Refused as e:
        print(json.dumps({"refused": str(e)}))
        return 2
    print(json.dumps(summary(res), indent=1))
    return 0


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()
