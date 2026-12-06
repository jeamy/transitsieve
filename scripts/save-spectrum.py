"""Saves one star's first-pass BLS spectrum under a method, for trying spectrum statistics offline (kepler-2 work).

    uv run python scripts/save-spectrum.py <kic> <variant> [method toml]   ->  cache/spectra/<method>-<kic>-<variant>.npz
"""

import sys
from pathlib import Path

import numpy as np

from transitsieve.analysis import prep, search
from transitsieve.analysis.read import files_of, read_star
from transitsieve.analysis.run import load_method, stellar_row
from transitsieve.records import RecordStore

kic, variant = int(sys.argv[1]), sys.argv[2]
method, _ = load_method(Path(sys.argv[3] if len(sys.argv) > 3 else "config/method-kepler-1.toml"))
cache = Path("cache")
s, _ = read_star(cache, files_of(RecordStore(cache / "records"), kic, variant), method)
star = stellar_row(cache, kic)
s = prep.normalize(s)
s, _ = prep.clip_upward(s, method["preprocess"]["clip_sigma_upper"], method["preprocess"]["clip_iterations"])
p = search.plan(method, float(s.time.max() - s.time.min()), star)
flat, _, _ = prep.detrend(s, method, p.d_max)
keep = np.isfinite(flat)
spec = search.spectrum(s.time[keep], flat[keep], s.flux_err[keep], p, method["search"]["objective"])
out = cache / "spectra" / f"{method['name']}-{kic}-{variant}.npz"
np.savez_compressed(out, periods=p.periods, power=spec.power, duration=spec.duration, t0=spec.transit_time,
                    depth=spec.depth, time=s.time, flat=flat, quarter=s.quarter, flux_err=s.flux_err)
print(out)
