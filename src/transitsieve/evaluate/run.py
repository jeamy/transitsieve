"""`transitsieve evaluate`: strict recovery, eligibility and losses by stage of a method version (implementation plan T6).

Per light curve a worker reads it with the method's cuts, prepares it as the analysis did, matches the method's
`Signal`s to the curve's reference trains (`match.py`, `references.py`) and assesses every injected train's
eligibility without the search (`eligibility.py`). The rows that name a star go to the sealed ledger as
`EvaluationRow` `<method>/<sample>[/<split>]/<evaluator>/<kic>/<variant>/<train>`, the run's keys in
`EvaluationIndex` `<method>/<sample>[/<split>]/<evaluator>`; the public `Evaluation` record of the same key holds
only counts and intervals by cohort and stage. The DR25 pipeline's own recovery for the same injections (the INJ1
table's `Recovered` with `Expected_MES` >= 10, `N_Transit` >= 3, period < 100 d) stands beside the method's.

**The sealed group** is refused: a star whose split (`splits_of`) is not `development`, or `threshold` chosen by
`--split threshold`, is evaluated only with `--open`, and `--open` only for a method version with a `ReviewAssent` record (the code review before freeze, carrying the
method's SHA-256 and the commit) and a preregistration file whose SHA-256 a `Preregistration` record holds.
"""

from __future__ import annotations

import hashlib
import json
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np

from .. import limits
from ..analysis.read import files_of, read_star
from ..analysis.run import CONTROL_VARIANTS, load_method, prepare_series, stellar_row, tasks_of
from ..records import RecordStore
from ..records.sealed import SealedLedger
from . import eligibility, intervals
from .match import Sig, assign
from .references import injection_row, trains_of

COHORTS = ("inj1", "inj2", "inj3")


def evaluator_digest() -> str:
    """The first 12 hex digits of the SHA-256 over this package's sources: records are written once per key, so an
    evaluation is keyed by the method file and the evaluator that judged it."""
    h = hashlib.sha256()
    for f in sorted(Path(__file__).parent.glob("*.py")):
        h.update(f.name.encode() + b"\0" + f.read_bytes())
    return h.hexdigest()[:12]


class Refused(Exception):
    pass


def splits_of(store: RecordStore, sealed: SealedLedger, sample_key: str, kics: list[int]) -> dict[int, str]:
    """Each star's split: the sealed ledger's `<sample>/<kic>` (Phase 1), else the public record of the 40-star test,
    else "unassigned"."""
    public = {r.key: r.payload["split"] for r in store.records("SplitAssignment")}
    private = {r.key: r.payload["split"] for r in sealed.records("SplitAssignment") if r.key.startswith(sample_key + "/")}
    return {k: private.get(f"{sample_key}/{k}", public.get(str(k), "unassigned")) for k in kics}


def guard(store: RecordStore, method_name: str, sha: str, splits: dict[int, str], open_: bool,
          preregistration: Path | None, chosen: str | None = None) -> None:
    """`development` is free; `threshold` only when it was chosen by itself (`--split threshold`: the threshold is
    checked there before freeze, without review assent); everything else is the sealed group."""
    free = {"development"} | ({"threshold"} if chosen == "threshold" else set())
    closed = [k for k, v in splits.items() if v not in free]
    if not closed and not open_:
        return
    if not open_:
        raise Refused(f"{len(closed)} stars outside the development split; the sealed group needs --open")
    assent = store.get("ReviewAssent", method_name)
    if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):
        raise Refused(f"no review assent for {method_name} with this method file")
    if preregistration is None or not preregistration.exists():
        raise Refused("--open needs the preregistration file")
    digest = hashlib.sha256(preregistration.read_bytes()).hexdigest()
    pre = store.get("Preregistration", method_name)
    if pre is None or pre.payload.get("sha256") != digest:
        raise Refused("the preregistration file's SHA-256 is not the one recorded")


def signal_index(store: RecordStore, name: str, sha: str, tasks: list[tuple[int, str]]) -> dict:
    """Snapshot completed curves first. Check each curve's method and contiguous, unique signal numbers."""
    expected = dict.fromkeys(tasks)
    for r in store.records("StarAnalysis"):
        m, k, v = r.key.split("/")
        key = (int(k), v)
        if m == name and key in expected and r.payload["method"] == sha:
            expected[key] = r.payload["signals"]
    missing = sum(count is None for count in expected.values())
    if missing:
        raise ValueError(f"{missing} curves not analysed with this method file")
    index = {key: [] for key in expected}
    for r in store.records("Signal"):
        m, k, v, n = r.key.split("/")
        key = (int(k), v)
        if m == name and key in expected:
            p = r.payload
            if p["method"] != sha:
                raise ValueError("stale signal method")
            index[key].append(Sig(int(n), p["period"], p["t0"], p["duration_hours"] / 24, p["pass"], p["sde"]))
    for key, values in index.items():
        values.sort(key=lambda s: s.index)
        if [s.index for s in values] != list(range(1, expected[key] + 1)):
            raise ValueError(f"missing or duplicate signal for {key}")
    return index


def evaluate_curve(cache: Path, method_path: Path, kic: int, variant: str, rows: dict[str, Any],
                   sigs: list[Sig]) -> list[dict[str, Any]]:
    method, _ = load_method(method_path)
    store = RecordStore(cache / "records")
    s_cut, _ = read_star(cache, files_of(store, kic, variant), method)
    t_cut = np.sort(s_cut.time)
    s, flat, _, _, _, _ = prepare_series(s_cut, method, stellar_row(cache, kic), None)
    trains = trains_of(rows, variant)
    first, last = float(s.time.min()), float(s.time.max())
    matched = assign(trains, sigs, first, last)
    out, seen = [], set()
    for t in trains:
        g = t.group or t.name
        if g in seen:
            continue
        seen.add(g)
        m = matched[g]
        row: dict[str, Any] = {"kic": kic, "variant": variant, "train": g, "kind": t.kind, "period": t.period,
                               "match": m["kind"], "signal": m.get("signal"), "offset_hours": m.get("offset_hours")}
        if t.kind == "injected":
            inj = injection_row(rows, t, variant) or {}
            e = eligibility.assess(t_cut, s.time, flat, t, inj.get("i_depth"), trains, inj.get("i_dor"), inj.get("i_ror"))
            row |= e | {"depth_ppm": inj.get("i_depth"), "nasa_expected_mes": inj.get("Expected_MES"),
                        "nasa_n_transit": inj.get("N_Transit"), "nasa_recovered": inj.get("Recovered")}
            if m["kind"] != "strict":
                row["loss"] = loss_stage(m["kind"], e, inj.get("i_depth"))
        out.append(row)
    used = {r["signal"] for r in out if r["signal"] is not None}
    out.append({"kic": kic, "variant": variant, "train": None, "unmatched_signals": [x.index for x in sigs
                                                                                    if x.index not in used],
                "signals": len(sigs)})
    return out


def loss_stage(kind: str | None, e: dict[str, Any], depth: float | None) -> str:
    if kind in ("alias-half", "alias-double"):
        return "alias"
    md = e.get("measured_depth_ppm")
    if depth and (md is None or md < 0.5 * depth):
        return "preprocessing"
    return "search"


def _recovery(rule: str, picked: list[dict[str, Any]]) -> dict[str, Any]:
    k = sum(1 for r in picked if r.get("Recovered") == 1)
    out = {"rule": rule, "eligible": len(picked), "recovered": k}
    if picked:
        out |= {"fraction": k / len(picked), "clopper_pearson": intervals.clopper_pearson(k, len(picked)),
                "wilson": intervals.wilson(k, len(picked))}
    return out


def dr25_reference(rows_by_kic: dict[int, dict[str, Any]], tasks: list[tuple[int, str]],
                   rows: list[dict[str, Any]]) -> dict[str, Any]:
    """The DR25 pipeline's own recovery of the sample's INJ1 trains, three ways: its usual rule, the same rule on the
    physical references (`eligibility.physical`), and on exactly the trains this evaluation found eligible."""
    inj1 = [r for k, v in tasks if v == "inj1" for r in rows_by_kic.get(k, {}).get("inj1") or []]
    usual = [r for r in inj1
             if (r.get("Expected_MES") or 0) >= 10 and (r.get("N_Transit") or 0) >= 3 and r["i_period"] < 100]
    cut = [r for r in usual if eligibility.physical(r.get("i_dur"), r.get("i_dor"), r.get("i_ror")) is None]
    ours = [{"Recovered": r.get("nasa_recovered")} for r in rows
            if r.get("kind") == "injected" and r["variant"] == "inj1" and r["eligible"]]
    rule = "Expected_MES >= 10, N_Transit >= 3, period < 100 d"
    return {"unfiltered": _recovery(rule, usual),
            "physical": _recovery(rule + f", duration <= {eligibility.MAX_DURATION_HOURS:g} h, a/R* > 1 + Rp/R*", cut),
            "same_trains": _recovery("the INJ1 trains eligible here", ours)}


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for c in COHORTS:
        mine = [r for r in rows if r.get("kind") == "injected" and r["variant"] == c]
        el = [r for r in mine if r["eligible"]]
        k = sum(r["match"] == "strict" for r in el)
        block = {"trains": len(mine), "eligible": len(el), "strict": k,
                 "alias": sum(r["match"] in ("alias-half", "alias-double") for r in el),
                 "losses": {s: sum(r.get("loss") == s for r in el) for s in ("preprocessing", "search", "alias")},
                 "ineligible_strict": sum(r["match"] == "strict" for r in mine if not r["eligible"]),
                 "ineligible": len(mine) - len(el)}
        if el:
            block |= {"fraction": k / len(el), "clopper_pearson": intervals.clopper_pearson(k, len(el)),
                      "wilson": intervals.wilson(k, len(el))}
        out[c] = block
    for kind in ("catalogue", "host"):
        mine = [r for r in rows if r.get("kind") == kind]
        out[kind] = {"trains": len(mine), "strict": sum(r["match"] == "strict" for r in mine),
                     "alias": sum(r["match"] in ("alias-half", "alias-double") for r in mine)}
    tails = [r for r in rows if r.get("train") is None]
    out["signals"] = {"total": sum(r["signals"] for r in tails),
                      "unmatched": sum(len(r["unmatched_signals"]) for r in tails), "curves": len(tails)}
    return out


def cmd_evaluate(cache: Path, method_path: Path, workers: int | None, *, sample_key: str = "sample-40",
                 open_: bool = False, preregistration: Path | None = None, split: str | None = None) -> int:
    method, sha = load_method(method_path)
    name = method["name"]
    store = RecordStore(cache / "records")
    sealed = SealedLedger(cache / "sealed")
    tasks = tasks_of(store, None, False, sample_key)
    try:
        controls = tasks_of(store, None, True, sample_key)
    except SystemExit:  # a sample without controls
        controls = []
    splits = splits_of(store, sealed, sample_key, sorted({k for k, _ in tasks + controls}))
    if split:
        tasks = [t for t in tasks if splits[t[0]] == split]
        controls = [t for t in controls if splits[t[0]] == split]
        if not tasks:
            raise SystemExit(f"no task of {sample_key} in the split {split}")
    controls = sorted(set(controls))
    curves = [t for t in tasks if t[1] not in CONTROL_VARIANTS]
    try:
        guard(store, name, sha, {k: splits[k] for k, _ in tasks + controls}, open_, preregistration, split)
    except Refused as e:
        raise SystemExit(f"refused: {e}")
    try:
        index = signal_index(store, name, sha, curves + controls)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    selected_keys = {f"{sample_key}/{k}" for k, _ in curves}
    rows_by_kic = {int(r.key.split("/")[1]): r.payload for r in sealed.records("HostRows")
                   if r.key in selected_keys}
    label = sample_key if split is None else f"{sample_key}/{split}"
    cap = limits.max_workers()
    workers = cap if workers is None else min(workers, cap)
    used = limits.pin()
    limits.worker_init()
    t0 = time.time()
    print(json.dumps({"curves": len(curves), "controls": len(controls), "workers": workers, "cores": used,
                      "cpu_share": limits.CPU_SHARE}), flush=True)
    rows: list[dict[str, Any]] = []
    failed = 0
    with ProcessPoolExecutor(max_workers=workers, initializer=limits.worker_init) as pool:
        futs = {pool.submit(evaluate_curve, cache, method_path, k, v, rows_by_kic.get(k, {}), index[k, v]): (k, v) for k, v in curves}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                try:
                    rows += f.result()
                except Exception as e:  # the star stays out of the public log
                    failed += 1
                    print(json.dumps({"error": repr(e)}), flush=True)
    if failed:
        print(json.dumps({"failed": failed}), flush=True)
        return 1
    ev = evaluator_digest()
    keys = []
    for r in rows:
        if r.get("train") is not None:
            keys.append(f"{name}/{label}/{ev}/{r['kic']}/{r['variant']}/{r['train']}")
            sealed.put("EvaluationRow", keys[-1], r)
    # the index names every row of this evaluation, so a reader needs no listing of the ledger
    sealed.put("EvaluationIndex", f"{name}/{label}/{ev}", {"method": sha, "rows": sorted(keys)})
    summary = summarize(rows) | {"dr25_pipeline": dr25_reference(rows_by_kic, curves, rows),
                                 "controls": {"controls": len(controls), "with_a_signal": sum(bool(index[t]) for t in controls),
                                              "signals": sum(len(index[t]) for t in controls)}, "method": sha,
                                 "evaluator": ev, "split": split,
                                 "eligibility": {"min_events": eligibility.MIN_EVENTS,
                                                 "min_expected_snr": eligibility.MIN_SNR,
                                                 "max_duration_hours": eligibility.MAX_DURATION_HOURS,
                                                 "reference_cut": "a/R* > 1 + Rp/R*"}}
    store.put("Evaluation", f"{name}/{label}/{ev}", summary)
    print(json.dumps(summary | {"wall_s": round(time.time() - t0, 1)}), flush=True)
    return 0
