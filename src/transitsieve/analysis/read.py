"""Reading one star's light curves from the cache, with its quality cuts recorded (implementation plan T2).

A variant is the ordinary DR25 curve (`dr25`) or an injected one (`inj1`, `inj2`, `inj3`); its files are the
star's verified `ManifestItem`s. Kept per cadence: time (BKJD), the primary flux and its error, SAP flux, the
moment-derived centroids and their errors, the quarter. Kept per quarter: CROWDSAP and FLFRCSAP. Cut and counted:
the quarters outside the method's range, every quality bit of the bitmask, cadences with no time or flux.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from astropy.io import fits

from ..records import RecordStore

PRODUCT = {"dr25": "kplr_llc", "inj1": "kplr_inj1_llc", "inj2": "kplr_inj2_llc", "inj3": "kplr_inj3_llc"}
COLUMNS = ("TIME", "PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "SAP_FLUX", "MOM_CENTR1", "MOM_CENTR1_ERR", "MOM_CENTR2",
           "MOM_CENTR2_ERR")


@dataclass
class Series:
    time: np.ndarray
    flux: np.ndarray
    flux_err: np.ndarray
    sap: np.ndarray
    c1: np.ndarray
    c1_err: np.ndarray
    c2: np.ndarray
    c2_err: np.ndarray
    quarter: np.ndarray
    per_quarter: dict[int, dict[str, float]] = field(default_factory=dict)
    files: list[dict[str, Any]] = field(default_factory=list)  # key and SHA-256 of every file read

    def select(self, keep: np.ndarray) -> "Series":
        arrays = {k: getattr(self, k)[keep] for k in ("time", "flux", "flux_err", "sap", "c1", "c1_err", "c2", "c2_err", "quarter")}
        return Series(**arrays, per_quarter=self.per_quarter, files=self.files)


def keep_mask(quality: np.ndarray, time: np.ndarray, flux: np.ndarray, bitmask: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(keep, flagged, missing): a cadence is kept when no bit of the mask is set and it has a time and a flux."""
    flagged = (np.asarray(quality, np.int64) & bitmask) != 0
    missing = ~np.isfinite(time) | ~np.isfinite(flux)
    return ~flagged & ~missing, flagged, missing


def files_of(store: RecordStore, kic: int, variant: str) -> list[dict[str, Any]]:
    prefix = f"lc/{kic}/" if variant == "dr25" else f"{variant}/{kic}/"
    return sorted((r.payload | {"key": r.key} for r in store.records("ManifestItem")
                   if r.key.startswith(prefix) and r.payload["product"] == PRODUCT[variant]), key=lambda p: p["key"])


def read_star(cache: Path, files: list[dict[str, Any]], method: dict[str, Any]) -> tuple[Series, dict[str, Any]]:
    """The star's cadences that pass the cuts, and the cuts as a JSON-ready record."""
    qlo, qhi = method["read"]["quarters"]
    mask = int(method["read"]["quality_bitmask"])
    flux_col = method["read"]["flux"]
    cols = {c: [] for c in COLUMNS}
    quarters, per_q = [], {}
    cuts: dict[str, Any] = {"quarters_dropped": [], "cadences_read": 0, "by_bit": {}, "no_time_or_flux": 0,
                            "kept": 0, "files": len(files)}
    by_bit = np.zeros(32, dtype=np.int64)
    for f in files:
        with fits.open(cache / f["path"], memmap=False) as h:
            q = int(h[0].header["QUARTER"])
            d, hdr = h[1].data, h[1].header
            n = len(d)
            cuts["cadences_read"] += n
            if not qlo <= q <= qhi:
                cuts["quarters_dropped"].append(q)
                continue
            quality = np.asarray(d["SAP_QUALITY"], dtype=np.int64)
            for b in range(32):
                if mask >> b & 1:
                    by_bit[b] += int(((quality >> b) & 1).astype(bool).sum())  # a cadence counts under each bit
            t, y = np.asarray(d["TIME"], float), np.asarray(d[flux_col], float)
            keep, flagged, missing = keep_mask(quality, t, y, mask)
            cuts["no_time_or_flux"] += int((missing & ~flagged).sum())
            for c in COLUMNS:
                cols[c].append(np.asarray(d[c if c != "PDCSAP_FLUX" else flux_col], float)[keep])
            quarters.append(np.full(int(keep.sum()), q, dtype=np.int16))
            per_q[q] = {"crowdsap": float(hdr.get("CROWDSAP", np.nan)), "flfrcsap": float(hdr.get("FLFRCSAP", np.nan))}
    cuts["by_bit"] = {str(1 << b): int(by_bit[b]) for b in range(32) if mask >> b & 1}
    cuts["quarters_dropped"] = sorted(cuts["quarters_dropped"])
    cuts["quarters_used"] = sorted(per_q)
    cat = {c: np.concatenate(v) if v else np.zeros(0) for c, v in cols.items()}
    order = np.argsort(cat["TIME"], kind="stable")
    s = Series(cat["TIME"][order], cat["PDCSAP_FLUX"][order], cat["PDCSAP_FLUX_ERR"][order], cat["SAP_FLUX"][order],
               cat["MOM_CENTR1"][order], cat["MOM_CENTR1_ERR"][order], cat["MOM_CENTR2"][order],
               cat["MOM_CENTR2_ERR"][order],
               (np.concatenate(quarters) if quarters else np.zeros(0, np.int16))[order], per_q,
               [{"key": f["key"], "sha256": f["sha256"]} for f in files])
    cuts["kept"] = int(len(s.time))
    # the per-quarter header values are floats from FITS; NaN is not JSON
    for v in per_q.values():
        for k, x in v.items():
            if not np.isfinite(x):
                v[k] = None
    return s, cuts
