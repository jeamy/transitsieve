"""Writes tests/fixtures/golden-quiet.npz: one quarter of the sample's quiet anchor star (implementation plan T2).

The golden test injects three transits into this real light curve and runs the method on it. The excerpt is the
star's longest quarter of Q2-Q16 (the columns the analysis reads, as stored in the file), with the source file's
manifest key and SHA-256 beside it in golden-quiet.json. Run from the repository root with the cache in ./cache:

    uv run python scripts/make-golden.py
"""

import json
from pathlib import Path

import numpy as np
from astropy.io import fits

from transitsieve.analysis.read import COLUMNS, files_of
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

cache = Path("cache")
store = RecordStore(cache / "records")
quiet = next(int(r.key.split("/")[1]) for r in SealedLedger(cache / "sealed").records("SampleLabel")
             if r.payload["stratum"] == "quiet")
best = None
for f in files_of(store, quiet, "dr25"):
    with fits.open(cache / f["path"], memmap=False) as h:
        q, n = int(h[0].header["QUARTER"]), len(h[1].data)
    if 2 <= q <= 16 and (best is None or n > best[1]):
        best = (f, n, q)
f, n, q = best
with fits.open(cache / f["path"], memmap=False) as h:
    d, hdr = h[1].data, h[1].header
    arrays = {c: np.asarray(d[c], np.float64 if c == "TIME" else np.float32) for c in COLUMNS}
    arrays["SAP_QUALITY"] = np.asarray(d["SAP_QUALITY"], np.int32)
    meta = {"source_key": f["key"], "source_sha256": f["sha256"], "quarter": q, "cadences": n,
            "crowdsap": float(hdr["CROWDSAP"]), "flfrcsap": float(hdr["FLFRCSAP"])}
out = Path("tests/fixtures")
out.mkdir(parents=True, exist_ok=True)
np.savez_compressed(out / "golden-quiet.npz", **arrays)
(out / "golden-quiet.json").write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")
print(json.dumps(meta, sort_keys=True), (out / "golden-quiet.npz").stat().st_size, "bytes")
