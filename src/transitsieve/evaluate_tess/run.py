"""`transitsieve evaluate` for a TESS method (Phase 3 plan): strict recovery of the injected trains, the match of the
TOIs and Prša binaries, the signals of the ordinary curves by stratum and the signals of the controls.

The Kepler evaluator (`evaluate/`) is not touched: the Phase 1 preregistration fixes its digest. This one imports its
matching (`match.assign`), eligibility and intervals unchanged and is keyed by its own digest, over both packages.

Per `tess` or `inj` curve a worker reads it with the method's cuts, prepares it as the analysis did and matches the
method's `Signal`s to the curve's reference trains (`references.py`). The injected train and every TOI with a duration
and a depth are judged for eligibility without the search (`evaluate.eligibility`: 3 observed events, expected SNR
>= 10). An `inj` curve's injection is read from the sealed ledger and checked against the public `InjectItem`'s
commitment first. Controls (`inv`, `scr`) have no references: their signals are counted.

The rows that name a star go to the sealed ledger as `EvaluationRow` `tess/<method>/<sample>/<split>/<evaluator>/
<tic>/<variant>/<train>`, with the star's stratum; the run's keys in `EvaluationIndex` of the same prefix; the public
`Evaluation` holds counts, by cohort, by TOI class and by stratum, and intervals only.

Only the development field's splits are evaluated, development and threshold, one per run (`--split`): the
evaluation field's sealed group has no opening yet (its preregistration comes before Phase 3's evaluation, as for
Kepler).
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
from ..analysis.run import CONTROL_VARIANTS, load_method, prepare_series, record_key, split_key, stellar_row, tasks_of
from ..controls.tess_inject import digest
from ..evaluate import eligibility, intervals
from ..evaluate.match import Sig, assign
from ..evaluate.run import loss_stage, splits_of
from ..records import RecordStore
from ..records.sealed import SealedLedger
from . import references

TOI_CLASSES = ("confirmed", "pc", "other")
OPEN_SPLITS = ("development", "threshold")
SEALED_SPLITS = ("sealed", "reserve")  # the evaluation field's: opened once each, after the preregistration
PREREGISTRATION = "phase3"  # the key of the `Preregistration` record of Phase 3's file


def guard(store: RecordStore, method_name: str, sha: str, preregistration: Path | None, *,
          build=None, evaluator: str | None = None) -> str:
    """What opening a sealed TESS split needs, in this order (as the Kepler evaluator's `guard`):
    - a `ReviewAssent` for this method file whose `commit` is the running build;
    - the preregistration file, whose SHA-256 the `Preregistration phase3` record holds;
    - the method file's SHA-256 named in that file (it froze this method), and the evaluator digest it fixes equal to
      this evaluator's.
    Returns the preregistration's SHA-256."""
    from ..evaluate.run import Refused, build_differs, preregistered_evaluator

    assent = store.get("ReviewAssent", method_name)
    if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):
        raise Refused(f"no review assent for {method_name} with this method file")
    differs = (build or build_differs)(str(assent.payload["commit"]))
    if differs:
        raise Refused(f"the running build is not the reviewed commit: {differs}")
    if preregistration is None or not preregistration.exists():
        raise Refused("opening a sealed split needs the preregistration file")
    data = preregistration.read_bytes()
    pre_sha = hashlib.sha256(data).hexdigest()
    pre = store.get("Preregistration", PREREGISTRATION)
    if pre is None or pre.payload.get("sha256") != pre_sha:
        raise Refused("the preregistration file's SHA-256 is not the one recorded")
    text = data.decode("utf-8", "replace")
    if sha not in text:
        raise Refused(f"the preregistration does not freeze {method_name} (its SHA-256 is not in it)")
    fixed = preregistered_evaluator(text)
    ours = evaluator if evaluator is not None else evaluator_digest()
    if fixed != ours:
        raise Refused(f"the preregistration fixes evaluator {fixed or 'none'}, this evaluator is {ours}")
    return pre_sha


def claim_opening(sealed: SealedLedger, sample_key: str, split: str, method_name: str, info: dict[str, Any]) -> None:
    """The single opening of a sealed split for one frozen method, before any label is read: keyed
    `<sample>/<split>/<method>`, written once (a nonce in the payload, so a second attempt meets a DigestConflict).
    Only methods the preregistration froze pass `guard`, so no later version gets a look."""
    import secrets

    from ..evaluate.run import Refused
    from ..records import DigestConflict

    payload = info | {"sample": sample_key, "split": split, "method_name": method_name,
                      "nonce": secrets.token_hex(16), "ts": time.time()}
    try:
        sealed.put("SealedOpening", f"{sample_key}/{split}/{method_name}", payload)
    except DigestConflict:
        raise Refused(f"the {split} split of {sample_key} was opened for {method_name} already; it is opened once") \
            from None


def evaluator_digest() -> str:
    """The first 12 hex digits of the SHA-256 over this package's and the Kepler evaluator's sources."""
    h = hashlib.sha256()
    for d in ("evaluate", "evaluate_tess"):
        for f in sorted((Path(__file__).parents[1] / d).glob("*.py")):
            h.update(f"{d}/{f.name}".encode() + b"\0" + f.read_bytes())
    return h.hexdigest()[:12]


def signal_index(store: RecordStore, name: str, sha: str, tasks: list[tuple[int, str]]) -> dict:
    """Each curve's signals, checked: analysed with this method file, numbered 1..n without gaps."""
    expected = dict.fromkeys(tasks)
    for r in store.records("StarAnalysis"):
        if not r.key.startswith("tess/"):
            continue
        m, k, v = split_key(r.key)
        key = (int(k), v)
        if m == name and key in expected and r.payload["method"] == sha:
            expected[key] = r.payload["signals"]
    missing = sum(count is None for count in expected.values())
    if missing:
        raise ValueError(f"{missing} curves not analysed with this method file")
    index = {key: [] for key in expected}
    for r in store.records("Signal"):
        if not r.key.startswith("tess/"):
            continue
        m, k, v, n = split_key(r.key)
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


def evaluate_curve(cache: Path, method_path: Path, tic: int, variant: str, rows: dict[str, Any],
                   inj: dict[str, Any] | None, sigs: list[Sig]) -> list[dict[str, Any]]:
    method, _ = load_method(method_path)
    store = RecordStore(cache / "records")
    s_cut, _ = read_star(cache, files_of(store, tic, variant), method)
    t_cut = np.sort(s_cut.time)
    s, flat, *_ = prepare_series(s_cut, method, stellar_row(cache, tic, variant), None)
    trains = references.trains_of(rows, variant, inj)
    matched = assign(trains, sigs, float(s.time.min()), float(s.time.max()))
    out, seen = [], set()
    for t in trains:
        g = t.group or t.name
        if g in seen:
            continue
        seen.add(g)
        m = matched[g]
        row: dict[str, Any] = {"tic": tic, "variant": variant, "train": g, "kind": t.kind, "period": t.period,
                               "match": m["kind"], "signal": m.get("signal"), "offset_hours": m.get("offset_hours")}
        if t.kind == "injected":
            e = eligibility.assess(t_cut, s.time, flat, t, inj.get("i_depth"), trains, inj.get("i_dor"),
                                   inj.get("i_ror"))
            row |= e | {"depth_ppm": inj.get("i_depth")}
            if m["kind"] != "strict":
                row["loss"] = loss_stage(m["kind"], e, inj.get("i_depth"))
        elif t.name.startswith("toi "):
            depth = references.toi_depth(rows, t)
            row |= {"toi_class": t.name.split()[2], "depth_ppm": depth}
            row |= eligibility.assess(t_cut, s.time, flat, t, depth, trains)
        else:
            row |= {"toi_class": None, "eligible": None}
        out.append(row)
    used = {r["signal"] for r in out if r["signal"] is not None}
    out.append({"tic": tic, "variant": variant, "train": None, "signals": len(sigs),
                "unmatched_signals": [x.index for x in sigs if x.index not in used],
                "untrained": references.untrained(rows)})
    return out


def _fraction(k: int, n: int) -> dict[str, Any]:
    if not n:
        return {}
    return {"fraction": k / n, "clopper_pearson": intervals.clopper_pearson(k, n), "wilson": intervals.wilson(k, n)}


def summarize(rows: list[dict[str, Any]], strata: dict[int, str], index: dict, controls: list[tuple[int, str]]) -> dict:
    out: dict[str, Any] = {}
    mine = [r for r in rows if r.get("kind") == "injected"]
    el = [r for r in mine if r["eligible"]]
    k = sum(r["match"] == "strict" for r in el)
    out["inj"] = {"trains": len(mine), "eligible": len(el), "strict": k,
                  "alias": sum(r["match"] in ("alias-half", "alias-double") for r in el),
                  "losses": {s: sum(r.get("loss") == s for r in el) for s in ("preprocessing", "search", "alias")},
                  "ineligible_strict": sum(r["match"] == "strict" for r in mine if not r["eligible"]),
                  "ineligible": len(mine) - len(el)} | _fraction(k, len(el))
    toi = {}
    for c in TOI_CLASSES:
        t = [r for r in rows if r.get("kind") == "catalogue" and r.get("toi_class") == c]
        te = [r for r in t if r.get("eligible")]
        ks = sum(r["match"] == "strict" for r in te)
        toi[c] = {"trains": len(t), "strict": sum(r["match"] == "strict" for r in t),
                  "alias": sum(r["match"] in ("alias-half", "alias-double") for r in t),
                  "eligible": len(te), "strict_eligible": ks} | _fraction(ks, len(te))
    out["toi"] = toi
    eb = [r for r in rows if r.get("kind") == "catalogue" and r["train"].startswith("eb ")]
    out["eb"] = {"trains": len(eb), "strict": sum(r["match"] == "strict" for r in eb),
                 "alias": sum(r["match"] in ("alias-half", "alias-double") for r in eb)}
    host = [r for r in rows if r.get("kind") == "host"]
    out["host"] = {"trains": len(host), "strict": sum(r["match"] == "strict" for r in host)}
    tails = [r for r in rows if r.get("train") is None]
    by: dict[str, dict[str, int]] = {}
    for r in tails:
        s = "inj" if r["variant"] == "inj" else strata.get(r["tic"], "unlabelled")
        b = by.setdefault(s, {"curves": 0, "signals": 0, "unmatched": 0, "with_unmatched": 0, "untrained": 0})
        b["curves"] += 1
        b["signals"] += r["signals"]
        b["unmatched"] += len(r["unmatched_signals"])
        b["with_unmatched"] += bool(r["unmatched_signals"])
        b["untrained"] += r["untrained"]
    out["curves_by_stratum"] = dict(sorted(by.items()))
    ctl = {}
    for v in sorted({v for _, v in controls}):
        keys = [t for t in controls if t[1] == v]
        w = sum(bool(index[t]) for t in keys)
        ctl[v] = {"curves": len(keys), "with_a_signal": w, "signals": sum(len(index[t]) for t in keys)} | _fraction(w, len(keys))
    out["controls"] = ctl
    return out


def cmd_evaluate(cache: Path, method_path: Path, workers: int | None, *, sample_key: str,
                 split: str | None = None, open_: bool = False, preregistration: Path | None = None) -> int:
    from ..phase5.run import SAMPLE as PHASE5

    if sample_key == PHASE5:
        raise SystemExit(f"refused: {PHASE5} is evaluated by `phase5 decide` alone")
    return _evaluate(cache, method_path, workers, sample_key=sample_key, split=split, open_=open_,
                     preregistration=preregistration)


def evaluate_phase5(cache: Path, preregistration: Path, workers: int | None) -> int:
    """The Phase 5 path, which requires the recorded opening for the current frozen rankings."""
    from ..phase5.run import METHOD_FILE, SAMPLE, SPLIT

    return _evaluate(cache, METHOD_FILE, workers, sample_key=SAMPLE, split=SPLIT, open_=True,
                     preregistration=preregistration)


def _evaluate(cache: Path, method_path: Path, workers: int | None, *, sample_key: str,
              split: str | None, open_: bool, preregistration: Path | None) -> int:
    from ..evaluate.run import Refused
    from ..phase5 import run as phase5

    method, sha = load_method(method_path)
    if method.get("mission") != "TESS":
        raise SystemExit(f"{method_path}: not a TESS method")
    if not sample_key.startswith("tess/"):
        raise SystemExit(f"{sample_key}: not a TESS sample")
    if split not in OPEN_SPLITS + SEALED_SPLITS:
        raise SystemExit("refused: name the split (--split development, threshold, sealed or reserve)")
    if (split in SEALED_SPLITS) != bool(open_):
        raise SystemExit(f"refused: the {split} split " + ("is opened only with --open" if split in SEALED_SPLITS
                                                            else "is open; --open is for a sealed split"))
    name = method["name"]
    store = RecordStore(cache / "records")
    if sample_key == phase5.SAMPLE:
        if split != phase5.SPLIT:
            raise SystemExit(f"refused: {sample_key} has only the {phase5.SPLIT} split")
        try:
            phase5.guard(store, name, sha, preregistration)
            _, rankings = phase5.frozen_rankings(store, phase5.names(store))
        except (Refused, PermissionError) as exc:
            raise SystemExit(f"refused: {exc}") from exc
        sealed = SealedLedger(cache / "sealed")
        opening = sealed.get("Phase5Opening", phase5.PREREGISTRATION)
        if opening is None or opening.payload != {"rankings": rankings, "evaluator": evaluator_digest()}:
            raise SystemExit("refused: no Phase5Opening for these frozen rankings and evaluator")
    else:
        sealed = SealedLedger(cache / "sealed")
        if split in SEALED_SPLITS:
            try:
                pre_sha = guard(store, name, sha, preregistration)
            except Refused as exc:
                raise SystemExit(f"refused: {exc}") from exc
    tasks = tasks_of(store, None, False, sample_key)
    splits = splits_of(store, sealed, sample_key, sorted({k for k, _ in tasks}))
    tasks = [t for t in tasks if splits[t[0]] == split]
    if not tasks:
        raise SystemExit(f"no task of {sample_key} in the split {split}")
    controls = sorted({t for t in tasks if t[1] in CONTROL_VARIANTS})
    curves = [t for t in tasks if t[1] not in CONTROL_VARIANTS]
    try:
        index = signal_index(store, name, sha, curves + controls)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    if split in SEALED_SPLITS and sample_key != phase5.SAMPLE:  # Phase 5 claimed its opening above
        try:
            claim_opening(sealed, sample_key, split, name, {"method": sha, "evaluator": evaluator_digest(),
                                                            "preregistration": pre_sha})
        except Refused as exc:
            raise SystemExit(f"refused: {exc}") from exc
    stars = {k for k, _ in tasks}
    rows_by_tic = {int(r.key.rsplit("/", 1)[1]): r.payload for r in sealed.records("HostRows")
                   if r.key.rsplit("/", 1)[0] == sample_key and int(r.key.rsplit("/", 1)[1]) in stars}
    strata = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
              if r.key.rsplit("/", 1)[0] == sample_key}
    injections: dict[int, dict[str, Any]] = {}
    for n, (tic, v) in enumerate(t for t in curves if t[1] == "inj"):
        item = store.get("InjectItem", f"{sample_key}/{tic}/inj")
        row = sealed.get("Injection", f"{sample_key}/{tic}/inj")
        if item is None or row is None or item.payload["commitment"] != digest(row.payload):
            raise SystemExit(f"injection {n + 1}: the sealed payload does not match its public commitment")
        injections[tic] = row.payload
    label = f"{sample_key.split('/', 1)[1]}/{split}"
    cap = limits.max_workers()
    workers = cap if workers is None else min(workers, cap)
    used = limits.pin()
    limits.worker_init()
    t0 = time.time()
    ev = evaluator_digest()
    print(json.dumps({"curves": len(curves), "controls": len(controls), "workers": workers, "cores": used,
                      "cpu_share": limits.CPU_SHARE, "evaluator": ev}), flush=True)
    rows: list[dict[str, Any]] = []
    failed = 0
    with ProcessPoolExecutor(max_workers=workers, initializer=limits.worker_init) as pool:
        futs = {pool.submit(evaluate_curve, cache, method_path, k, v, rows_by_tic.get(k, {}), injections.get(k),
                            index[k, v]): (k, v) for k, v in curves}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                try:
                    rows += f.result()
                except Exception as e:  # the development split is not sealed
                    failed += 1
                    print(json.dumps({"error": repr(e)}), flush=True)
    if failed:
        print(json.dumps({"failed": failed}), flush=True)
        return 1
    prefix = f"tess/{name}/{label}/{ev}"
    keys = []
    for r in rows:
        if r.get("train") is not None:
            keys.append(f"{prefix}/{r['tic']}/{r['variant']}/{r['train']}")
            sealed.put("EvaluationRow", keys[-1], r | {"stratum": strata.get(r["tic"])})
    sealed.put("EvaluationIndex", prefix, {"method": sha, "rows": sorted(keys)})
    summary = summarize(rows, strata, index, controls) | {
        "method": sha, "evaluator": ev, "sample": sample_key, "split": split,
        "eligibility": {"min_events": eligibility.MIN_EVENTS, "min_expected_snr": eligibility.MIN_SNR,
                        "max_duration_hours": eligibility.MAX_DURATION_HOURS}}
    store.put("Evaluation", prefix, summary)
    print(json.dumps(summary | {"wall_s": round(time.time() - t0, 1)}), flush=True)
    return 0
