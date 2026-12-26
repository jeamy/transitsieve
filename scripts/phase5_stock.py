#!/usr/bin/env python3
"""Phase 5, step 3: how many unused 2-minute stars are there? Reads the pinned MAST sector scripts and catalogues and
the public `Sample` records (every star of every earlier TESS sample, reserves included); nothing sealed, no download.

A star counts in a year with at least `--min-sectors` sectors. Prints counts and the digest of the exclusion list only.
Kepler's stars are named by KIC, so an overlap with them is resolved at the draw, not here.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from transitsieve.archive import tess
from transitsieve.records import RecordStore

CATALOGS = Path("config/tess-catalogs.toml")
YEARS = {1: (1, 13), 2: (14, 26)}


def used_stars(store: RecordStore) -> tuple[set[int], dict[str, int]]:
    used, by = set(), {}
    for r in store.records("Sample"):
        s = {int(x["tic"]) for x in r.payload["stars"] if "tic" in x}
        by[r.key] = len(s)
        used |= s
    return used, by


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ap.add_argument("--min-sectors", type=int, nargs="+", default=[2, 3, 4])
    a = ap.parse_args()
    used, by = used_stars(RecordStore(a.cache / "records"))
    known = tess.known_hosts(a.cache)
    with open(a.cache / "catalogs" / "toi.csv", newline="") as f:
        rows = [(int(r["tid"]), r["tfopwg_disp"]) for r in csv.DictReader(f) if r["tid"]]
    confirmed = {t for t, d in rows if d in ("CP", "KP")}
    excluded = tess.excluded_hosts(a.cache, CATALOGS)
    import tomllib
    eb_file = tess.catalog_files(tomllib.loads(CATALOGS.read_text()))[-1][2]
    eb = {int(r["TIC"]) for r in tess.vizier_rows(a.cache / eb_file) if r.get("TIC")}
    out = {"samples_excluded": by, "excluded_stars": len(used),
           "exclusion_sha256": hashlib.sha256("\n".join(map(str, sorted(used))).encode()).hexdigest(), "stock": {}}
    sectors = {y: defaultdict(int) for y in YEARS}
    for y, (lo, hi) in YEARS.items():
        for s in range(lo, hi + 1):
            for t in tess.script_tics(a.cache / "scripts" / f"sector-{s:04d}.sh"):
                sectors[y][t] += 1
    for n in a.min_sectors:
        ok = {y: {t for t, c in sectors[y].items() if c >= n} for y in YEARS}
        for name, stars in (("year 1", ok[1]), ("year 2", ok[2]), ("either year", ok[1] | ok[2])):
            free = stars - used
            out["stock"][f"at least {n} sectors, {name}"] = {
                "eligible": len(stars), "unused": len(free), "confirmed planet": len(free & confirmed),
                "other TOI or planet host": len(free & known - confirmed), "catalogued eclipsing binary": len(free & eb - known),
                "ExoMiner++ candidate only": len(free & excluded - known - eb), "no entry": len(free - excluded)}
    out["sector_counts"] = {f"year {y}": dict(sorted(Counter(v.values()).items())) for y, v in sectors.items()}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
