"""The TESS archive worker of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, P3.1, P3.2).

**Its own cache root and key namespace (P3.1).** KIC and TIC numbers are both integers, and the Kepler code reads a
record key's second part as a KIC. TESS therefore lives in a cache of its own (`cache-tess/` by default, with its own
records and sealed ledger), and every key it writes starts with `tess/`, so a TESS record can never be read as a
Kepler one, even if the two stores were merged.

**Sources, checked against the archives on 2026-12-18.**

- MAST's per-sector download scripts of the SPOC 2-minute light curves
  (`download_scripts/sector/tesscurl_sector_<n>_lc.sh`, 3.1 MB for sector 1, 3.9 MB for sector 26): one `curl` line
  per light curve, naming `tess<13 digits>-s<sector>-<TIC, 16 digits>-<scid>-s_lc.fits` and its MAST download URL.
  They play the part of Kepler's wget scripts: a star's files are the lines that name its TIC.
- The NASA Exoplanet Archive's TAP service: the `toi` table (8,183 rows on 2026-12-18) and, for the confirmed planets
  with a TIC, `pscomppars`.
- MAST's TIC (`Mast.Catalogs.Filtered.Tic`): radius, mass, T_eff, log g and the TIC version of each star.

Every file goes through `fetch.Fetcher`, as Kepler's do: SHA-256, a product check, the `ManifestItem` record.
"""

from __future__ import annotations

import csv
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx
from astropy.io import fits

from . import sources
from .fetch import Fetcher, Result, Unavailable, VerifyError

NS = "tess"  # the first part of every key TESS writes
SCRIPT = "https://archive.stsci.edu/missions/tess/download_scripts/sector/tesscurl_sector_{n}_lc.sh"
MAST_INVOKE = "https://mast.stsci.edu/api/v0/invoke"
LINE = re.compile(r"-o (tess(\d{13})-s(\d{4})-(\d{16})-(\d{4})-s_lc\.fits) (https://\S+)")
WORKERS = 4

TOI_COLUMNS = ("toi", "tid", "tfopwg_disp", "pl_orbper", "pl_orbpererr1", "pl_tranmid", "pl_tranmiderr1",
               "pl_trandurh", "pl_trandep", "pl_rade", "st_tmag", "st_rad", "toi_created", "rowupdate")
PLANET_COLUMNS = ("pl_name", "tic_id", "pl_orbper", "pl_orbpererr1", "pl_tranmid", "pl_tranmiderr1", "pl_trandur",
                  "disc_facility")
TIC_FIELDS = ("ID", "version", "Teff", "logg", "rad", "mass", "Tmag", "contratio")


def key(*parts: Any) -> str:
    return "/".join([NS, *map(str, parts)])


def toi_query() -> str:
    return f"select {','.join(TOI_COLUMNS)} from toi order by toi"


def planet_query() -> str:
    return f"select {','.join(PLANET_COLUMNS)} from pscomppars where tic_id is not null order by pl_name"


def tic_request(tics: list[int]) -> str:
    return json.dumps({"service": "Mast.Catalogs.Filtered.Tic", "format": "json",
                       "params": {"columns": "*", "filters": [{"paramName": "ID", "values": [str(t) for t in sorted(tics)]}]}},
                      sort_keys=True)


def _csv_check(first: str, min_rows: int):
    def check(path: Path) -> dict[str, Any]:
        rows = list(csv.DictReader(io.StringIO(path.read_text())))
        if not rows or first not in rows[0] or len(rows) < min_rows:
            raise VerifyError(f"{path.name}: {len(rows)} rows without '{first}', expected at least {min_rows}")
        return {"rows": len(rows)}
    return check


def _tic_check(tics: list[int]):
    def check(path: Path) -> dict[str, Any]:
        try:
            answer = json.loads(path.read_text())
        except ValueError as e:
            raise VerifyError(f"{path.name}: not JSON ({e})") from e
        if answer.get("status") != "COMPLETE":
            raise VerifyError(f"{path.name}: status {answer.get('status')}")
        found = sorted(int(r["ID"]) for r in answer.get("data", []))
        if found != sorted(tics):
            raise VerifyError(f"{path.name}: TIC rows {found}, expected {sorted(tics)}")
        return {"rows": len(found), "versions": sorted({str(r.get("version")) for r in answer["data"]})}
    return check


def _script_check(sector: int):
    def check(path: Path) -> dict[str, Any]:
        found = [m for m in LINE.finditer(path.read_text(errors="replace"))]
        if not found:
            raise VerifyError(f"{path.name}: no light-curve line")
        other = {int(m.group(3)) for m in found} - {sector}
        if other:
            raise VerifyError(f"{path.name}: lines of sectors {sorted(other)}, expected only {sector}")
        return {"files": len(found)}
    return check


def script_lines(path: Path, tics: set[int]) -> dict[int, list[tuple[int, str, str]]]:
    """(sector, file name, URL) of each wanted TIC, from one sector's script."""
    out: dict[int, list[tuple[int, str, str]]] = {t: [] for t in tics}
    for m in LINE.finditer(path.read_text(errors="replace")):
        tic = int(m.group(4))
        if tic in out:
            out[tic].append((int(m.group(3)), m.group(1), m.group(6)))
    return out


_CHECKSUM = {0: "fails", 1: "ok", 2: "absent"}


def check_lc(tic: int, sector: int):
    """A SPOC light curve: the primary header's checksum, TICID and SECTOR as the script line says, the table read to
    its end; the release, the pipeline version, camera, CCD and the cadence are recorded."""
    def check(path: Path) -> dict[str, Any]:
        try:
            with fits.open(path, checksum=False, memmap=False) as hdul:
                h = hdul[0].header
                table = hdul[1]
                _ = table.data
                sums = {hdu.name: _CHECKSUM[hdu.verify_checksum()] for hdu in hdul}
                facts = {"sector": h.get("SECTOR"), "data_rel": h.get("DATA_REL"), "procver": h.get("PROCVER"),
                         "camera": h.get("CAMERA"), "ccd": h.get("CCD"), "ticver": h.get("TICVER"),
                         "timedel_s": round(float(table.header.get("TIMEDEL", 0)) * 86400, 3),
                         "rows": int(table.header.get("NAXIS2", 0)), "checksum": sums}
                found = h.get("TICID")
        except (OSError, ValueError, IndexError, EOFError, TypeError) as e:
            raise VerifyError(f"{path.name}: not a readable light curve ({e})") from e
        if sums.get("PRIMARY") == "fails":
            raise VerifyError(f"{path.name}: the primary header's checksum fails")
        if found != tic:
            raise VerifyError(f"{path.name}: TICID {found}, expected {tic}")
        if facts["sector"] != sector:
            raise VerifyError(f"{path.name}: SECTOR {facts['sector']}, expected {sector}")
        return facts
    return check


@dataclass(frozen=True)
class Item:
    key: str
    url: str
    rel: str
    tic: int
    sector: int


def fetch_catalogs(f: Fetcher, tics: list[int]) -> list[Result]:
    tap = lambda q: str(httpx.URL(sources.TAP, params={"query": q, "format": "csv"}))
    return [
        f.fetch(key("catalog", "toi"), tap(toi_query()), "catalogs/toi.csv", product="NASA Exoplanet Archive TAP",
                version="toi", check=_csv_check("toi", 1000), request=toi_query()),
        f.fetch(key("catalog", "planets"), tap(planet_query()), "catalogs/planets.csv",
                product="NASA Exoplanet Archive TAP", version="pscomppars", check=_csv_check("pl_name", 100),
                request=planet_query()),
        f.fetch(key("catalog", "tic", "smoke"), MAST_INVOKE, "catalogs/tic-smoke.json", product="MAST TIC",
                version="Mast.Catalogs.Filtered.Tic", check=_tic_check(tics), data={"request": tic_request(tics)},
                request=tic_request(tics)),
    ]


def fetch_scripts(f: Fetcher, sectors: list[int]) -> list[Result]:
    return [f.fetch(key("script", s), SCRIPT.format(n=s), f"scripts/sector-{s:04d}.sh",
                    product="MAST SPOC 2-min download script", version=f"sector {s}", check=_script_check(s))
            for s in sectors]


def plan(scripts: list[Result], tics: set[int]) -> list[Item]:
    items: list[Item] = []
    for r in scripts:
        if r.state not in ("fetched", "reused"):
            raise VerifyError(f"{r.key}: not available ({r.state})")
        for tic, found in script_lines(r.path, tics).items():
            items += [Item(key("lc", tic, name), url, f"lc/{tic}/{name}", tic, sector) for sector, name, url in found]
    return sorted(items, key=lambda it: (it.tic, it.sector))


def fetch(f: Fetcher, items: list[Item], *, workers: int = WORKERS) -> list[Result]:
    def one(it: Item) -> Result:
        try:
            return f.fetch(it.key, it.url, it.rel, product="tess_spoc_lc", version=f"sector {it.sector}",
                           check=check_lc(it.tic, it.sector))
        except Unavailable as e:
            return Result(it.key, "unavailable", f.cache / it.rel, None, str(e))

    with ThreadPoolExecutor(max_workers=min(workers, WORKERS)) as pool:
        return list(pool.map(one, items))


def cmd_smoke(cache: Path, config: Path) -> int:
    """`transitsieve fetch tess-smoke`: the catalogues, the sector scripts and every 2-minute light curve of the smoke
    systems, into the TESS cache; prints one JSON line a file and a summary per system."""
    import tomllib

    from ..env import environment
    from ..records import RecordStore
    from .fetch import client

    cfg = tomllib.loads(config.read_text())
    if cfg.get("kind") != "tess-smoke":
        raise SystemExit(f"{config}: not a tess-smoke file")
    tics = [int(s["tic"]) for s in cfg["system"]]
    first, last = cfg["sectors"]
    store = RecordStore(cache / "records")
    env = environment()
    store.put("Environment", env["lock"]["sha256"] if env["lock"] else "unlocked", env)
    say = lambda **kw: print(json.dumps(kw, sort_keys=True), flush=True)
    with client() as http:
        f = Fetcher(cache, store, http)
        for r in fetch_catalogs(f, tics) + (scripts := fetch_scripts(f, list(range(first, last + 1)))):
            say(key=r.key, state=r.state, bytes=r.record and r.record["bytes"], facts=r.record and r.record["facts"])
        items = plan(scripts, set(tics))
        store.put("Sample", key("smoke"), {"kind": "tess-smoke", "stars": [{"tic": t, "tasks": ["tess"]} for t in tics]},
                  provenance={"config": str(config)})
        store.put("FetchPlan", key("smoke"), {"files": len(items), "stars": len({it.tic for it in items}),
                                             "per_star": {str(t): sum(it.tic == t for it in items) for t in tics}})
        results = fetch(f, items)
    for r in results:
        say(key=r.key, state=r.state, bytes=r.record and r.record["bytes"], error=r.error)
    for s in cfg["system"]:
        mine = [it for it in items if it.tic == int(s["tic"])]
        say(toi=s["toi"], tic=s["tic"], sectors=sorted({it.sector for it in mine}), files=len(mine))
    return 1 if any(r.state != "fetched" and r.state != "reused" for r in results) else 0


def script_tics(path: Path) -> set[int]:
    """Every TIC of one sector's script."""
    return {int(m.group(4)) for m in LINE.finditer(path.read_text(errors="replace"))}


def known_hosts(cache: Path) -> set[int]:
    """TICs of every TOI (any disposition, false positives included) and of every confirmed planet's host."""
    out = set()
    with open(cache / "catalogs" / "toi.csv", newline="") as f:
        out |= {int(r["tid"]) for r in csv.DictReader(f) if r["tid"]}
    with open(cache / "catalogs" / "planets.csv", newline="") as f:
        out |= {int(r["tic_id"].split()[-1]) for r in csv.DictReader(f) if r["tic_id"].strip()}
    return out


def fixture_tics(scripts: list[Path], exclude: set[int], count: int, name: str) -> list[int]:
    """The P3.4 fixture rule: the TICs in every one of the scripts, minus `exclude`, ordered by SHA-256 of
    `<name>/<tic>` (a fixed draw that looks at nothing about the star), the first `count`."""
    import hashlib

    common = set.intersection(*(script_tics(p) for p in scripts)) - exclude
    rank = lambda t: hashlib.sha256(f"{name}/{t}".encode()).hexdigest()
    return sorted(sorted(common, key=rank)[:count])


def cmd_inject_fixture(cache: Path, config: Path) -> int:
    """`transitsieve fetch tess-inject-fixture`: the P3.4 fixture's hosts (`fixture_tics`), their TIC rows and
    2-minute light curves, and the sample `tess/<name>` with the tasks `tess` and `inj`. A fixture, not a cohort:
    the EB catalogue and ExoMiner++ are not yet pinned, so the hosts are free of TOIs and confirmed planets only."""
    import tomllib

    from ..records import RecordStore
    from .fetch import client

    cfg = tomllib.loads(config.read_text())
    if cfg.get("kind") != "tess-inject-fixture":
        raise SystemExit(f"{config}: not a tess-inject-fixture file")
    first, last = cfg["sectors"]
    name = cfg["name"]
    store = RecordStore(cache / "records")
    say = lambda **kw: print(json.dumps(kw, sort_keys=True), flush=True)
    with client() as http:
        f = Fetcher(cache, store, http)
        scripts = fetch_scripts(f, list(range(first, last + 1)))
        if any(r.state not in ("fetched", "reused") for r in scripts):
            raise SystemExit("a sector script is not available")
        tics = fixture_tics([r.path for r in scripts], known_hosts(cache), int(cfg["count"]), name)
        cat = f.fetch(key("catalog", "tic", name), MAST_INVOKE, f"catalogs/tic-{name}.json", product="MAST TIC",
                      version="Mast.Catalogs.Filtered.Tic", check=_tic_check(tics), data={"request": tic_request(tics)},
                      request=tic_request(tics))
        say(key=cat.key, state=cat.state)
        items = plan(scripts, set(tics))
        store.put("Sample", key(name), {"kind": "tess-inject-fixture", "rule": cfg["rule"], "stars":
                                        [{"tic": t, "tasks": ["tess", "inj"]} for t in tics]},
                  provenance={"config": str(config)})
        results = fetch(f, items)
    for r in results:
        say(key=r.key, state=r.state, error=r.error)
    say(stars=len(tics), files=len(items), failed=sum(r.state not in ("fetched", "reused") for r in results))
    return 1 if any(r.state not in ("fetched", "reused") for r in results) else 0
