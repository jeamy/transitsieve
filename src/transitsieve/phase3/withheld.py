"""The withheld-sector test of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, section 6,
P3.11).

The evaluation field is drawn with `withhold_last` (`archive/tess_field.py`): the last of each star's capped sectors
is named in the public `Sample` record as withheld, is not fetched with the others and is never searched. Once the
rankings of the evaluation batches are frozen, this step:

1. writes a `WithheldOpening` record with the digests of the rankings it reads, before any withheld file is fetched
   (written once; a later run is refused unless the rankings are the same ones);
2. takes the **shortlist**: every signal in the first `TOP` (20) of arm A or arm B in each evaluation batch of a method;
3. fetches the withheld sector of each shortlisted star (keyed `tess/withheld/<tic>/<file>`, apart from the searched
   files under `tess/lc/`); for an injected curve the same sealed injection is put into the withheld file first, so
   the injected signals are a positive control of the test itself;
4. reads it with the method's cuts and preparation, and measures the signal's frozen ephemeris on it (`measure`, the
   same box statistics as the search's records): the predicted events, the depth with its error and the centroid
   shift in and out of transit;
5. records one of four outcomes (`outcome`, fixed here):
   - **insufficient coverage**: no predicted event has at least half of its expected in-transit cadences, or the
     withheld data could not show the searched depth at 3 sigma (searched depth / withheld depth error < 3);
   - **plausible neighbouring source**: the dip is there (withheld depth / error >= 3) and the in-transit centroid
     shift is significant (>= 3 sigma);
   - **reproduced on target**: the dip is there and the centroid does not move significantly;
   - **covered but missing dip**: covered, sensitive enough, and no dip at 3 sigma.
   Single-sector stars (no withheld sector) are "not applicable", not misses. A TESS pixel cutout is not part of the
   test: the report lists the "plausible neighbouring source" signals for one.

Rows naming a star go to the sealed ledger (`WithheldRow`), counts by method, arm, variant and outcome to the public
`WithheldResult`.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

TOP = 20
MIN_COVERAGE = 0.5  # of an event's expected in-transit cadences
DETECT_SIGMA = 3.0
CENTROID_SIGMA = 3.0
OUTCOMES = ("reproduced on target", "plausible neighbouring source", "covered but missing dip",
            "insufficient coverage", "not applicable")


def covered_events(events: list[dict[str, Any]], duration_days: float, cadence_days: float) -> int:
    """Predicted events with at least `MIN_COVERAGE` of their expected in-transit cadences. Pure."""
    expected = duration_days / cadence_days
    return sum(1 for e in events if e["cadences"] >= MIN_COVERAGE * expected)


def outcome(covered: int, searched_depth_ppm: float | None, depth_ppm: float | None, depth_err_ppm: float | None,
            centroid_sigma: float | None) -> str:
    """The rule of section 6, fixed before the evaluation field is opened. Pure."""
    if covered == 0 or depth_err_ppm is None or not depth_err_ppm > 0 or searched_depth_ppm is None:
        return "insufficient coverage"
    if searched_depth_ppm / depth_err_ppm < DETECT_SIGMA:
        return "insufficient coverage"
    if depth_ppm is not None and depth_ppm / depth_err_ppm >= DETECT_SIGMA:
        if centroid_sigma is not None and centroid_sigma >= CENTROID_SIGMA:
            return "plausible neighbouring source"
        return "reproduced on target"
    return "covered but missing dip"


def shortlist(orders: dict[str, list[str]], top: int = TOP) -> dict[str, set[str]]:
    """`{pid: {arm, ...}}` of the signals in an arm's first `top`. Pure."""
    out: dict[str, set[str]] = {}
    for arm, order in orders.items():
        for p in order[:top]:
            out.setdefault(p, set()).add(arm)
    return out


def measure_withheld(cache: Path, method_path: Path, tic: int, files: list[dict[str, Any]], signal: dict[str, Any],
                     star: dict[str, Any] | None) -> dict[str, Any]:
    """The frozen ephemeris measured on the withheld sector's files. A sector without a cadence in a predicted event
    has no covered event, so its outcome is "insufficient coverage" without a measurement."""
    from astropy.timeseries import BoxLeastSquares

    from ..analysis.measure import measure
    from ..analysis.read import read_star
    from ..analysis.run import load_method, prepare_series
    from ..analysis.search import Candidate

    method, _ = load_method(method_path)
    s_cut, _ = read_star(cache, files, method)
    none = {"events": 0, "covered": 0, "depth_ppm": None, "depth_err_ppm": None, "centroid_sigma": None,
            "outcome": outcome(0, signal.get("depth_ppm"), None, None, None)}  # insufficient coverage
    if not len(s_cut.time):
        return none | {"reason": "no cadence passes the cuts"}
    s, flat, *_ = prepare_series(s_cut, method, star, None)
    c = Candidate(float(signal["period"]), float(signal["t0"]), float(signal["duration_hours"]) / 24,
                  0.0, 0.0, float(signal["sde"]), int(signal["pass"]))
    ok = np.isfinite(flat)  # `measure` needs a cadence in transit, by the same mask as its compute_stats
    if not ok.any() or not BoxLeastSquares(s.time[ok], flat[ok], s.flux_err[ok]).transit_mask(
            s.time[ok], c.period, c.duration, c.t0).any():
        return none | {"reason": "no cadence in a predicted event"}
    m = measure(s, flat, c, [], method)
    cadence_days = float(method["read"]["cadence_s"]) / 86400
    cov = covered_events(m["single_events"], c.duration, cadence_days)
    return {"events": m["events"], "covered": cov, "depth_ppm": m["depth_ppm"], "depth_err_ppm": m["depth_err_ppm"],
            "centroid_sigma": (m.get("centroid") or {}).get("significance_sigma"),
            "outcome": outcome(cov, signal.get("depth_ppm"), m["depth_ppm"], m["depth_err_ppm"],
                               (m.get("centroid") or {}).get("significance_sigma"))}


def run(cache: Path, method_path: Path, sample_key: str, batches: list[str], template: str,
        arms_of: tuple[str, ...] = ("A", "B"), reclassify=None) -> dict[str, Any]:
    """The test on the frozen rankings of `batches` (arm A and arm B of the method); returns the public counts.
    Phase 5 (`phase5/withheld.py`) names its three arms and a `reclassify(row)` that returns a measured row's outcome."""
    from ..analysis.run import load_method, stellar_row
    from ..archive import tess
    from ..archive.fetch import Fetcher, client
    from ..controls.inject import Injection
    from ..controls.tess_inject import injected_bytes
    from ..records import RecordStore
    from ..records.sealed import SealedLedger

    method, sha = load_method(method_path)
    name = method["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    rankings: dict[str, dict[str, list[str]]] = {}
    for b in batches:
        rankings[b] = {}
        for arm in arms_of:
            rec = store.get("Ranking", f"{arm}/{name}/{b}/{template}")
            if rec is None:
                raise PermissionError(f"the ranking {arm}/{name}/{b}/{template} is not frozen: no withheld sector opens")
            rankings[b][arm] = list(rec.payload["order"])
    digests = {f"{arm}/{b}": hashlib.sha256(json.dumps(o).encode()).hexdigest()
               for b, arms in rankings.items() for arm, o in arms.items()}
    key = f"{sample_key}/{name}"
    held = sealed.get("WithheldOpening", key)
    if held is None:
        sealed.put("WithheldOpening", key, {"method": sha, "template": template, "rankings": digests})
    elif held.payload["rankings"] != digests:
        raise PermissionError("the withheld sectors were opened for other rankings")
    sample = store.get("Sample", sample_key)
    withheld = {int(s["tic"]): s.get("withheld", []) for s in sample.payload["stars"]}
    counts: Counter = Counter()
    todo = []
    for b, arms in rankings.items():
        for pid, in_arms in shortlist(arms).items():
            p = sealed.get("Pseudonym", f"{b}/{pid.rsplit('-', 1)[0]}")
            tic, variant = int(p.payload["kic"]), str(p.payload["variant"])
            n = int(pid.rsplit("-", 1)[1])
            todo.append((b, pid, sorted(in_arms), tic, variant, n))
    first, last = sample.payload["rules"]["sectors"]
    with client() as http:
        f = Fetcher(cache, store, http)
        scripts = tess.fetch_scripts(f, list(range(first, last + 1)))
        want = {t for *_, t, _, _ in todo if withheld.get(t)}
        items = {(it.tic, it.sector): it for it in tess.plan(scripts, want) if it.sector in withheld.get(it.tic, [])}
        for b, pid, in_arms, tic, variant, n in todo:
            sig = store.get("Signal", f"tess/{name}/{tic}/{variant}/{n}").payload
            row: dict[str, Any] = {"tic": tic, "variant": variant, "signal": n, "batch": b, "arms": in_arms}
            if not withheld.get(tic):
                row["outcome"] = "not applicable"
            else:
                files = []
                for sector in withheld[tic]:
                    it = items.get((tic, sector))
                    if it is None:
                        continue
                    k = tess.key("withheld", tic, it.rel.rsplit("/", 1)[1])
                    r = f.fetch(k, it.url, f"withheld/{tic}/{it.rel.rsplit('/', 1)[1]}", product="tess_spoc_lc",
                                version=f"sector {sector}", check=tess.check_lc(tic, sector))
                    if r.state not in ("fetched", "reused"):
                        continue
                    path = r.path
                    if variant == "inj":  # the same sealed injection in the withheld sector: the test's own control
                        inj = sealed.get("Injection", f"{sample_key}/{tic}/inj").payload["record"]
                        model = Injection(**{k2: v for k2, v in inj.items() if k2 != "model"})
                        path = cache / "withheld" / "inj" / str(tic) / r.path.name
                        path.parent.mkdir(parents=True, exist_ok=True)
                        path.write_bytes(injected_bytes(r.path, model))
                    files.append({"key": k, "path": str(path.relative_to(cache)),
                                  "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
                if not files:
                    row["outcome"] = "insufficient coverage"
                    row["reason"] = "withheld sector not available"
                else:
                    row |= measure_withheld(cache, method_path, tic, files, sig, stellar_row(cache, tic, "tess"))
                    if reclassify is not None:
                        row["outcome"] = reclassify(row)
            sealed.put("WithheldRow", f"{key}/{b}/{pid}", row)
            for arm in in_arms:
                counts[(arm, variant, row["outcome"])] += 1
    public = {"method": sha, "sample": sample_key, "template": template, "batches": batches, "top": TOP,
              "rule": {"min_coverage": MIN_COVERAGE, "detect_sigma": DETECT_SIGMA, "centroid_sigma": CENTROID_SIGMA},
              "counts": {f"{a}/{v}/{o}": n for (a, v, o), n in sorted(counts.items())}}
    store.put("WithheldResult", key, public)
    return public
