"""Compares cheaper search grids with kepler-2's on the known trains that a coarser grid could lose (T2, the grid's cost).

For each test curve, every configuration prepares the series as `analyse` does (the configuration's own plan),
masks the kepler-2 signals found before the train's pass, computes one normalized BLS spectrum and reports:
the pass's peak (period, SDE), the best SDE within 0.5 % of the train's period or its 1/3, 1/2, 2 or 3 multiple, the
best SDE outside those windows (the margin is the difference), and the spectrum's CPU seconds. The `base`
configuration is kepler-2 itself, so its peak must equal the `Signal` record of that pass.

The trains are taken from kepler-2's own `Signal` records (operator knowledge picks which ones; no sealed record is
read). Workers within the machine's limits (`limits.py`). Run from the repository root:

    uv run python scripts/grid-compare.py > cache/logs/grid-compare.txt
"""

import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

from transitsieve import limits
from transitsieve.analysis import search
from transitsieve.analysis.read import files_of, read_star
from transitsieve.analysis.run import load_method, prepare_series, stellar_row
from transitsieve.records import RecordStore

CACHE = Path("cache")
BASE = Path("config/method-kepler-2.toml")
# (kic, variant, pass of the train under kepler-2): the planet anchor (0.85 d, 97 ppm), the weak INJ1 trains, the
# INJ1 anchor, one INJ3 train and the 15 d planet of 8678594 that needs its 66.7 d neighbour masked first
CURVES = [(7826620, "dr25", 1), (9099011, "inj1", 1), (8017049, "inj1", 1), (11619940, "inj1", 1),
          (9098726, "inj1", 1), (10014201, "inj1", 1), (6366126, "inj3", 1), (8678594, "dr25", 2)]
# name: (grid.oversampling, astropy's oversample)
CONFIGS = {"base": (3.0, 10), "os2": (2.0, 10), "os2-b5": (2.0, 5), "os2-b3": (2.0, 3), "os1.5-b5": (1.5, 5)}
HARMONICS = (1 / 3, 0.5, 1.0, 2.0, 3.0)


def configured(name: str) -> dict:
    method, _ = load_method(BASE)
    os_, bls_os = CONFIGS[name]
    if name == "base":
        return method
    grid = method["grid"] | {"oversampling": os_, "bls_oversample": bls_os}
    # the normalization block keeps its span in period: 10,000 periods at oversampling 3
    s = method["search"] | {"spectrum_block": int(round(method["search"]["spectrum_block"] * os_ / 3.0))}
    return method | {"grid": grid, "search": s}


def signals(kic: int, variant: str) -> list[dict]:
    store = RecordStore(CACHE / "records")
    out = [r.payload for r in store.records("Signal") if r.key.startswith(f"kepler-2/{kic}/{variant}/")]
    return sorted(out, key=lambda x: x["pass"])


def one(kic: int, variant: str, pass_: int, name: str) -> dict:
    method = configured(name)
    store = RecordStore(CACHE / "records")
    s, _ = read_star(CACHE, files_of(store, kic, variant), method)
    s, flat, _, _, p, _ = prepare_series(s, method, stellar_row(CACHE, kic), None)
    sigs = signals(kic, variant)
    train = next(x for x in sigs if x["pass"] == pass_)
    keep = np.isfinite(flat)
    for x in sigs:
        if x["pass"] < pass_:
            keep &= ~search.in_transit(s.time, x["period"], x["t0"],
                                       x["duration_hours"] / 24 * (0.5 + method["search"]["mask_buffer"]))
    t0 = time.process_time()
    spec = search.spectrum(s.time[keep], flat[keep], s.flux_err[keep], p, method["search"]["objective"],
                           method["grid"].get("bls_oversample", 10))
    cpu = time.process_time() - t0
    z = search.normalized(spec.power, method["search"]["spectrum_block"], method["search"]["spectrum_mad_floor"])
    sde = (z - z.mean()) / z.std()
    i = int(np.argmax(z))
    near = np.zeros(len(z), bool)
    for h in HARMONICS:
        near |= np.abs(p.periods / (train["period"] * h) - 1) <= 0.005
    j = int(np.flatnonzero(near)[np.argmax(z[near])])
    out_best = float(sde[~near].max())
    return {"kic": kic, "variant": variant, "pass": pass_, "config": name, "periods": len(p.periods),
            "peak_period": float(p.periods[i]), "peak_sde": float(sde[i]),
            "train_period": float(p.periods[j]), "train_ratio": float(p.periods[j] / train["period"]),
            "train_sde": float(sde[j]), "outside_sde": out_best, "margin": float(sde[j]) - out_best,
            "train_is_peak": bool(near[i]), "record_period": train["period"], "record_sde": train["sde"],
            "cpu_s": round(cpu, 1)}


def main() -> int:
    jobs = [(k, v, ps, c) for k, v, ps in CURVES for c in CONFIGS]
    cap = limits.max_workers()
    used = limits.pin()
    limits.worker_init()
    print(json.dumps({"jobs": len(jobs), "workers": cap, "cores": used, "cpu_share": limits.CPU_SHARE,
                      "configs": CONFIGS}), flush=True)
    failed = 0
    with ProcessPoolExecutor(max_workers=cap, initializer=limits.worker_init) as pool:
        futs = {pool.submit(one, *j): j for j in jobs}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                try:
                    print(json.dumps(f.result()), flush=True)
                except Exception as e:
                    failed += 1
                    print(json.dumps({"job": futs[f], "error": repr(e)}), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
