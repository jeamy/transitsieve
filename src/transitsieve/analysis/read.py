"""Reading one star's light curves from the cache, with its quality cuts recorded (implementation plan T2).

A variant is the ordinary DR25 curve (`dr25`) or an injected one (`inj1`, `inj2`, `inj3`); its files are the
star's verified `ManifestItem`s. Kept per cadence: time (BKJD), the primary flux and its error, SAP flux, the
moment-derived centroids and their errors, the quarter. Kept per quarter: CROWDSAP and FLFRCSAP. Cut and counted:
the quarters outside the method's range, every quality bit of the bitmask, cadences with no time or flux.

TESS (Phase 3, variant `tess`): the same with the method's `[read]` naming the segment (`segment = "sector"`, the
range in `sectors`), the quality column (`QUALITY`) and the cadence (`cadence_s`, checked against each file's
TIMEDEL); `Series.quarter` then holds the sector. Without those keys a Kepler method reads exactly as before.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from astropy.io import fits

from ..records import RecordStore
from ..records.store import Record

PRODUCT = {"dr25": "kplr_llc", "inj1": "kplr_inj1_llc", "inj2": "kplr_inj2_llc", "inj3": "kplr_inj3_llc",
           "tess": "tess_spoc_lc", "inj": "tess_inj_lc"}  # Phase 3: inj is a TESS curve with an injection (P3.4)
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


class _Manifest:
    """The light-curve items of one `ManifestItem.jsonl` by `<prefix>/<star>`, as far as this process has read the
    file. The store only ever appends, so a later call reads what was added since. Without it every star would parse the
    whole manifest (Phase 5: some 100,000 items)."""

    def __init__(self) -> None:
        self.offset, self.by_star = 0, {}

    def catch_up(self, path: Path) -> None:
        if not path.exists():
            return
        if path.stat().st_size < self.offset:  # not the file that was read
            self.__init__()
        with open(path, "rb") as fh:
            fh.seek(self.offset)
            for line in fh:
                if not line.endswith(b"\n"):
                    break
                self.offset += len(line)
                r = Record.parse(line)
                self.by_star.setdefault(r.key.rpartition("/")[0], []).append((r.key, r.payload))


_MANIFESTS: dict[Path, _Manifest] = {}


def files_of(store: RecordStore, kic: int, variant: str) -> list[dict[str, Any]]:
    prefix = {"dr25": f"lc/{kic}", "tess": f"tess/lc/{kic}", "inj": f"tess/inj/{kic}"}.get(variant, f"{variant}/{kic}")
    path = (store.root / "ManifestItem.jsonl").resolve()
    m = _MANIFESTS.setdefault(path, _Manifest())
    m.catch_up(path)
    return sorted((p | {"key": k} for k, p in m.by_star.get(prefix, []) if p["product"] == PRODUCT[variant]),
                  key=lambda p: p["key"])


def read_star(cache: Path, files: list[dict[str, Any]], method: dict[str, Any]) -> tuple[Series, dict[str, Any]]:
    """The star's cadences that pass the cuts, and the cuts as a JSON-ready record."""
    r = method["read"]
    seg = r.get("segment", "quarter")  # Kepler: quarter; TESS: sector
    qlo, qhi = r[seg + "s"]
    mask = int(r["quality_bitmask"])
    flux_col = r["flux"]
    quality_col = r.get("quality_column", "SAP_QUALITY")
    cadence_s = r.get("cadence_s")
    cols = {c: [] for c in COLUMNS}
    quarters, per_q = [], {}
    cuts: dict[str, Any] = {f"{seg}s_dropped": [], "cadences_read": 0, "by_bit": {}, "no_time_or_flux": 0,
                            "kept": 0, "files": len(files)}
    by_bit = np.zeros(32, dtype=np.int64)
    for f in files:
        with fits.open(cache / f["path"], memmap=False) as h:
            q = int(h[0].header[seg.upper()])
            d, hdr = h[1].data, h[1].header
            if cadence_s is not None and abs(float(hdr["TIMEDEL"]) * 86400 - cadence_s) > 1e-3:
                raise ValueError(f"{f['key']}: cadence {float(hdr['TIMEDEL']) * 86400} s, the method reads {cadence_s} s")
            n = len(d)
            cuts["cadences_read"] += n
            if not qlo <= q <= qhi:
                cuts[f"{seg}s_dropped"].append(q)
                continue
            quality = np.asarray(d[quality_col], dtype=np.int64)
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
    cuts[f"{seg}s_dropped"] = sorted(cuts[f"{seg}s_dropped"])
    cuts[f"{seg}s_used"] = sorted(per_q)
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
