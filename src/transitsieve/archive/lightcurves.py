"""The light curves of a sample: counted first, then fetched at most four at a time (implementation plan T1).

Per star the DR25 long-cadence files from MAST (its directory listing names them, one per quarter) and, where the
sample asks, the injected curves of INJ1/2/3 from the lines of NASA's wget scripts. Every file passes `check_fits`:
the primary header's FITS checksum, `KEPLERID`, `QUARTER`, `DATA_REL` 25 for DR25 files, and the light-curve table
read to its end (a cut file fails there). The extensions' checksums are recorded, not required: in the DR25 files
from MAST the LIGHTCURVE and APERTURE headers carry a CHECKSUM but no DATASUM, and astropy reports both as failed in
all 665 such files of the 40-star test (2026-12-06), while the 279 injected files from NASA pass in every HDU; the
file's integrity rests on its length and SHA-256. `plan` lists every file and records the counts before anything is
downloaded; `fetch` records what a byte or file limit left out.
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from astropy.io import fits

from ..records import RecordStore
from . import sources
from .catalogs import script_lines, wget_path
from .fetch import Fetcher, Result, Unavailable, VerifyError

LLC = re.compile(r'href="(kplr(\d{9})-(\d{13})_llc\.fits)"')
WORKERS = 4  # NASA asks for at most four parallel downloads


@dataclass(frozen=True)
class Item:
    key: str
    url: str
    rel: str
    product: str
    kic: int
    release: int | None  # DATA_REL the header must carry (25 for the DR25 files and the injected ones alike)


_CHECKSUM = {0: "fails", 1: "ok", 2: "absent"}  # HDU.verify_checksum()


def check_fits(kic: int, release: int | None):
    def check(path: Path) -> dict[str, Any]:
        # each header's checksum asked of astropy directly: its warnings would cross the four download threads
        # (warnings.catch_warnings is process-wide), and a fact must not depend on what another thread read
        try:
            with fits.open(path, checksum=False, memmap=False) as hdul:
                h = hdul[0].header
                table = hdul[1]
                _ = table.data  # read to the end: a cut file fails here
                sums = {hdu.name: _CHECKSUM[hdu.verify_checksum()] for hdu in hdul}
                facts = {"quarter": h.get("QUARTER"), "data_rel": h.get("DATA_REL"),
                         "rows": int(table.header.get("NAXIS2", 0)), "checksum": sums}
                found = h.get("KEPLERID")
        except (OSError, ValueError, IndexError, EOFError) as e:
            raise VerifyError(f"{path.name}: not a readable light curve ({e})") from e
        if sums.get("PRIMARY") == "fails":
            raise VerifyError(f"{path.name}: the primary header's checksum fails")
        if found != kic:
            raise VerifyError(f"{path.name}: KEPLERID {found}, expected {kic}")
        if facts["quarter"] is None:
            raise VerifyError(f"{path.name}: no QUARTER")
        if release is not None and facts["data_rel"] != release:
            raise VerifyError(f"{path.name}: DATA_REL {facts['data_rel']}, expected {release}")
        return facts
    return check


def _listing_check(kic: int):
    def check(path: Path) -> dict[str, Any]:
        names = sorted({m.group(1) for m in LLC.finditer(path.read_text(errors="replace")) if int(m.group(2)) == kic})
        if not names:
            raise VerifyError(f"the listing of {kic} names no long-cadence file")
        return {"llc": len(names)}
    return check


def plan(f: Fetcher, cache: Path, stars: list[dict[str, Any]]) -> list[Item]:
    """Every file of the sample's stars, from the MAST listings (fetched and recorded) and the wget scripts."""
    items: list[Item] = []
    runs = {int(p[3:]) for s in stars for p in s["products"] if p.startswith("inj")}
    lines = {run: script_lines(wget_path(cache, run), {s["kic"] for s in stars if f"inj{run}" in s["products"]})
             for run in sorted(runs)}
    for s in stars:
        kic = s["kic"]
        if "dr25-llc" in s["products"]:
            listing = f.fetch(f"listing/{kic}", sources.lc_dir(kic), f"lc/{kic}/listing.html",
                              product="MAST directory listing", version="DR25", check=_listing_check(kic))
            if listing.state not in ("fetched", "reused"):
                raise VerifyError(f"listing/{kic}: not available ({listing.state})")
            names = sorted({m.group(1) for m in LLC.finditer(listing.path.read_text(errors="replace"))
                            if int(m.group(2)) == kic})
            items += [Item(f"lc/{kic}/{n}", sources.lc_dir(kic) + n, f"lc/{kic}/{n}", "kplr_llc", kic, 25)
                      for n in names]
        for run in sorted(runs):
            if f"inj{run}" in s["products"]:
                found = lines[run][kic]
                if not found:
                    raise VerifyError(f"the INJ{run} script has no line for {kic}")
                items += [Item(f"inj{run}/{kic}/{name}", url, f"inj{run}/{kic}/{name}", f"kplr_inj{run}_llc", kic, 25)
                          for _, name, url in found]
    return items


def fetch(f: Fetcher, items: list[Item], *, workers: int = WORKERS) -> list[Result]:
    """A file the archive does not answer through every retry is left out as `unavailable` and the others go on;
    a file that answers with the wrong bytes (`VerifyError`, `DigestConflict`) still stops the run."""
    def one(it: Item) -> Result:
        try:
            return f.fetch(it.key, it.url, it.rel, product=it.product, version="DR25",
                           check=check_fits(it.kic, it.release))
        except Unavailable as e:
            return Result(it.key, "unavailable", f.cache / it.rel, None, str(e))

    with ThreadPoolExecutor(max_workers=min(workers, WORKERS)) as pool:
        return list(pool.map(one, items))


def record_plan(store: RecordStore, run: str, items: list[Item]) -> None:
    per: dict[str, int] = {}
    for it in items:
        per[it.product] = per.get(it.product, 0) + 1
    store.put("FetchPlan", run, {"files": len(items), "stars": len({it.kic for it in items}), "per_product": per,
                                 "keys_sha256": _keys_digest(items)})


def record_truncation(store: RecordStore, run: str, results: list[Result]) -> dict[str, Any] | None:
    left = sorted(r.key for r in results if r.state == "limited")
    if not left:
        return None
    payload = {"left_out": left, "count": len(left)}
    store.put("Truncation", run, payload)
    return payload


def record_unavailable(store: RecordStore, run: str, results: list[Result]) -> dict[str, Any] | None:
    failed = sorted((r for r in results if r.state == "unavailable"), key=lambda r: r.key)
    if not failed:
        return None
    payload = {"unavailable": [r.key for r in failed], "count": len(failed), "errors": {r.key: r.error for r in failed}}
    store.put("FetchFailure", run, payload)
    return payload


def _keys_digest(items: list[Item]) -> str:
    import hashlib
    return hashlib.sha256("\n".join(sorted(it.key for it in items)).encode()).hexdigest()
