"""Phase 5's evaluation (docs/phase5-plan-simplified-2026-12-26.md; the preregistration preregistrations/phase5/).

`draw_batches` -> `dossiers` -> `rank-a`, `rank-a-plus`, `rank-b` per batch -> `open_and_decide` -> `phase5/withheld.py`.

- **Batches.** Phase 2's rule: stars in a shuffled order from the stream `phase5/batches` of the sample's master seed, into
  batches of at least 140 and at most 198 signals, a star's signals in one batch. `MAX_BATCHES` (50) are made; if the
  signals fill fewer, as many as fill, but no draw below `MIN_BATCHES` (40). Decided on counts, before any ranking.
- **Opening.** Refused until A, A+ and B have ranked every drawn batch, over the same signals, A+ with the
  preregistered rule. The digests of all rankings are written to the sealed `Phase5Opening` first, then the labels are
  joined by the TESS evaluator, unchanged but for its guard (`guard` here: Phase 5's preregistration and assent).
- **True signal.** A strict match of an injected train on an `inj` curve, or of a catalogue train on a star with a
  confirmed planet. The decision is `decide.decide(B, A+)`; everything else is described.
"""

from __future__ import annotations

import hashlib
import json
import tomllib
from collections import Counter
from pathlib import Path
from typing import Any

from ..records import RecordStore
from ..records.seeds import stream_entropy
from .decide import TOP, decide

SAMPLE, SPLIT = "tess/phase5", "sealed"
SEED_FILE = Path("config/sample-tess-phase5.toml")
METHOD, METHOD_FILE = "tess-4", Path("config/method-tess-4.toml")
A_PLUS_FILE = Path("config/a-plus-1.toml")
TEMPLATE = "b4421eecc379"
STREAM = "phase5/batches"
MIN_SIGNALS, MAX_SIGNALS = 140, 198
MIN_BATCHES, MAX_BATCHES = 40, 50
ARMS = ("A", "A+", "B")
MODEL = "anthropic/claude-opus-5-5"
PREREGISTRATION, ASSENT = "phase5", "phase5/tess-4"


def preregistered(store: RecordStore, preregistration: Path) -> str:
    data = preregistration.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    pre = store.get("Preregistration", PREREGISTRATION)
    if pre is None:
        raise PermissionError("the Phase 5 preregistration is not recorded")
    if pre.payload.get("sha256") != sha:
        raise PermissionError(f"{preregistration} is not the recorded preregistration")
    for f in (SEED_FILE, METHOD_FILE, A_PLUS_FILE):
        if hashlib.sha256(f.read_bytes()).hexdigest() not in data.decode():
            raise PermissionError(f"the preregistration does not name the SHA-256 of {f}")
    return sha


def batches_of(counts: dict[int, int], master: int) -> dict[str, list[int]]:
    """`{p5-1: stars, ...}`: as many batches as fill, from `MIN_BATCHES` to `MAX_BATCHES`. Pure."""
    from ..phase2.draw import draw

    for n in range(MAX_BATCHES, MIN_BATCHES - 1, -1):
        names = [f"p5-{i}" for i in range(1, n + 1)]
        try:
            out = draw(counts, master, min_signals=MIN_SIGNALS, names=names, stream_name=STREAM)
        except ValueError as e:
            if "run out" not in str(e):
                raise
            continue
        big = [b for b in names if sum(counts[s] for s in out[b]) > MAX_SIGNALS]
        if big:
            raise ValueError(f"{len(big)} batches hold more than {MAX_SIGNALS} signals")
        return {b: out[b] for b in names}
    raise ValueError(f"{sum(counts.values())} signals do not fill {MIN_BATCHES} batches")


def draw_batches(cache: Path, preregistration: Path) -> dict[str, Any]:
    from ..analysis.run import done_of, load_method, tasks_of
    from ..blinding.run import signals_of
    from ..records.sealed import SealedLedger

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    pre = preregistered(store, preregistration)
    if store.get("Phase5Draw", "phase5") is not None:
        raise PermissionError("the batches are drawn already")
    tasks = tasks_of(store, None, False, SAMPLE)
    missing = len(set(tasks) - done_of(store, METHOD, load_method(METHOD_FILE)[1]))
    if missing:
        raise PermissionError(f"{missing} curves are not analysed yet")
    sigs = signals_of(store, METHOD)
    counts = {t: len(sigs[(t, v)]) for t, v in tasks if sigs.get((t, v))}
    master = int(tomllib.loads(SEED_FILE.read_text())["master_seed"])
    out = batches_of(counts, master)
    entropy = str(stream_entropy(master, STREAM))
    for name, stars in out.items():
        sealed.put("Phase5Batch", f"phase5/{name}", {"stars": stars, "signals": sum(counts[s] for s in stars)})
    public = {"preregistration_sha256": pre, "stream": STREAM, "entropy": entropy, "curves": len(tasks),
              "signals": sum(counts.values()), "stars_with_signals": len(counts),
              "batches": {n: {"stars": len(s), "signals": sum(counts[t] for t in s)} for n, s in out.items()}}
    store.put("Phase5Draw", "phase5", public)
    return public


def names(store: RecordStore) -> list[str]:
    rec = store.get("Phase5Draw", "phase5")
    if rec is None:
        raise PermissionError("the batches are not drawn")
    return sorted(rec.payload["batches"], key=lambda b: int(b.split("-")[1]))


def dossiers(cache: Path, batch: str, workers: int | None = None) -> int:
    from ..blinding.run import cmd_dossiers
    from ..records.sealed import SealedLedger

    rec = SealedLedger(cache / "sealed").get("Phase5Batch", f"phase5/{batch}")
    if rec is None:
        raise PermissionError(f"{batch} is not drawn")
    return cmd_dossiers(cache, METHOD_FILE, SEED_FILE, workers, {int(s) for s in rec.payload["stars"]}, batch=batch,
                        sample_key=SAMPLE)


def frozen_rankings(store: RecordStore, batches: list[str]) -> tuple[dict[str, dict[str, list[str]]], dict[str, str]]:
    """Every arm's order of every batch and the digests, or an error. A+ must carry the preregistered rule."""
    held = {r.key: r.payload for r in store.records("Ranking")}
    rule = hashlib.sha256(A_PLUS_FILE.read_bytes()).hexdigest()
    pool: dict[str, set[str]] = {b: set() for b in batches}
    for r in store.records("PoolScore"):
        k = r.key.split("/")
        if len(k) == 5 and k[1] == METHOD and k[2] in pool and k[3] == TEMPLATE:
            pool[k[2]].add(k[4])
    orders: dict[str, dict[str, list[str]]] = {}
    for b in batches:
        orders[b] = {}
        for arm in ARMS:
            p = held.get(f"{arm}/{METHOD}/{b}/{TEMPLATE}")
            if p is None:
                raise PermissionError(f"the ranking {arm} of {b} is missing: no label is read")
            if arm == "A+" and p["rule_sha256"] != rule:
                raise PermissionError(f"{b}: arm A+ ranked with another rule")
            orders[b][arm] = list(p["order"])
        if any(sorted(o) != sorted(pool[b]) for o in orders[b].values()):
            raise ValueError(f"{b}: an arm did not rank exactly the batch's signals")
    runs = {f"B/{b}" for b in batches}
    other = {str(r.payload.get("model_answered")) for r in store.records("ArmBCall")
             if r.payload["run"] in runs and not r.payload["estimated"]} - {MODEL}
    if other:
        raise PermissionError(f"arm B was answered by {sorted(other)}, not by {MODEL} alone: no primary result")
    digests = {f"{arm}/{b}": hashlib.sha256(json.dumps(o).encode()).hexdigest()
               for b, arms in orders.items() for arm, o in arms.items()}
    return orders, digests


def guard(store: RecordStore, method_name: str, sha: str, preregistration: Path | None, *, build=None) -> str:
    """The evaluator's guard with Phase 5's records: the assent `phase5/tess-4` for this method file and the running
    build, the recorded preregistration, and its method and evaluator digests."""
    from ..evaluate.run import Refused, build_differs, preregistered_evaluator
    from ..evaluate_tess.run import evaluator_digest

    assent = store.get("ReviewAssent", ASSENT)
    if method_name != METHOD or assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):
        raise Refused(f"no review assent {ASSENT} for this method file")
    differs = (build or build_differs)(str(assent.payload["commit"]))
    if differs:
        raise Refused(f"the running build is not the reviewed commit: {differs}")
    if preregistration is None:
        raise Refused("opening the sealed split needs the preregistration file")
    try:
        pre = preregistered(store, preregistration)
    except PermissionError as e:
        raise Refused(str(e)) from e
    fixed = preregistered_evaluator(preregistration.read_text())
    if fixed != evaluator_digest():
        raise Refused(f"the preregistration fixes evaluator {fixed or 'none'}, this evaluator is {evaluator_digest()}")
    return pre


def kinds_of(rows: list[dict[str, Any]], strata: dict[int, str]) -> dict[tuple[int, str, int], str]:
    """`{signal: "injected" | "confirmed planet"}` of the true signals. Pure."""
    kind = {}
    for p in rows:
        if p.get("signal") is None or p.get("match") != "strict":
            continue
        sig = (int(p["tic"]), str(p["variant"]), int(p["signal"]))
        if p["kind"] == "injected" and p["variant"] == "inj":
            kind[sig] = "injected"
        elif p["kind"] == "catalogue" and strata.get(sig[0]) == "confirmed":
            kind[sig] = "confirmed planet"
    return kind


def summarize(orders: dict[str, dict[str, list[str]]], where: dict[str, dict[str, tuple[int, str, int]]],
              kind: dict, strata: dict[int, str]) -> dict[str, Any]:
    """The decision and the described counts. Pure."""
    def label(sig: tuple[int, str, int]) -> str:
        if sig in kind:
            return kind[sig]
        if sig[1] == "inj":
            return "other signal, injected star"
        s = strata[sig[0]]
        return "no catalogue entry" if s == "field" else f"other signal, {s} star"

    batches = list(orders)
    true = [{p for p in orders[b]["A"] if where[b][p] in kind} for b in batches]
    only = lambda k: [{p for p in t if kind[where[b][p]] == k} for b, t in zip(batches, true)]
    by = {arm: [orders[b][arm] for b in batches] for arm in ARMS}
    top = {arm: Counter(label(where[b][p]) for b in batches for p in orders[b][arm][:TOP]) for arm in ARMS}
    inj = only("injected")
    return {"primary": decide(by["B"], by["A+"], true),
            "described": {"B_against_A": decide(by["B"], by["A"], true), "A+_against_A": decide(by["A+"], by["A"], true),
                          "B_against_A+_injected_only": decide(by["B"], by["A+"], inj)},
            "signals": sum(len(o) for o in by["A"]), "true": sum(map(len, true)), "true_injected": sum(map(len, inj)),
            "top20": {arm: dict(sorted(c.items())) for arm, c in top.items()},
            "batches_full_of_true": {arm: sum(len(set(o[:TOP]) & t) == TOP for o, t in zip(by[arm], true)) for arm in ARMS}}


def open_and_decide(cache: Path, preregistration: Path, workers: int | None = None) -> dict[str, Any]:
    from ..evaluate.run import Refused
    from ..evaluate_tess import run as tess_run
    from ..records.sealed import SealedLedger

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    preregistered(store, preregistration)
    batches = names(store)
    orders, digests = frozen_rankings(store, batches)
    ev = tess_run.evaluator_digest()
    try:
        guard(store, METHOD, hashlib.sha256(METHOD_FILE.read_bytes()).hexdigest(), preregistration)
    except Refused as e:
        raise PermissionError(str(e)) from e
    held = sealed.get("Phase5Opening", "phase5")
    if held is None:
        sealed.put("Phase5Opening", "phase5", {"rankings": digests, "evaluator": ev})
    elif held.payload != {"rankings": digests, "evaluator": ev}:
        raise PermissionError("the labels were opened for other rankings or another evaluator")
    prefix = f"tess/{METHOD}/{SAMPLE.removeprefix('tess/')}/{SPLIT}/{ev}"
    if sealed.get("EvaluationIndex", prefix) is None:
        # Only the guard and the claim are Phase 5's; the matching and its digest stay as reviewed in Phase 3. The claim
        # is `Phase5Opening` above: it binds the opening to these rankings, and a stopped evaluation can go on.
        theirs = tess_run.guard, tess_run.claim_opening
        tess_run.guard, tess_run.claim_opening = guard, lambda *a, **k: None
        try:
            if tess_run.cmd_evaluate(cache, METHOD_FILE, workers, sample_key=SAMPLE, split=SPLIT, open_=True,
                                     preregistration=preregistration):
                raise RuntimeError("the evaluation of some curves failed")
        finally:
            tess_run.guard, tess_run.claim_opening = theirs
    strata = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
              if r.key.rsplit("/", 1)[0] == SAMPLE}
    kind = kinds_of([r.payload for r in sealed.records("EvaluationRow") if r.key.startswith(prefix + "/")], strata)
    curve = {r.key: (int(r.payload["kic"]), str(r.payload["variant"])) for r in sealed.records("Pseudonym")
             if r.key.startswith("p5-")}
    where = {b: {p: (*curve[f"{b}/{p.rsplit('-', 1)[0]}"], int(p.rsplit("-", 1)[1])) for p in orders[b]["A"]}
             for b in batches}
    public = {"evaluator": ev, "batches": len(batches)} | summarize(orders, where, kind, strata)
    store.put("Phase5Result", "phase5", public)
    return public
