"""Phase 5's sample: a random draw of 2-minute TESS stars without enrichment by catalogue
(docs/phase5-plan-simplified-2026-12-26.md; config/sample-tess-phase5.toml).

- **Pool.** Every star with light curves in at least `min_sectors` sectors of one of the `years` (the first year that
  has enough), its sectors capped at the first `max_sectors`. Left out: every star of an earlier TESS sample, and every
  star whose TIC row names a KIC number of an earlier Kepler sample; also, as unclassifiable, a star without a TIC row
  and one inside the Kepler field (`KEPLER_FIELD`) whose TIC row has no KIC number.
- **Draw.** `stars` of the pool, uniformly. Then `injected` of that number among the drawn stars that can host an injection
  (`tess_field.host_ok`, no TOI, planet, catalogued binary or ExoMiner++ candidate): so the injected stars are a random
  part of the hosts, not of all stars, which differ in having a TIC radius, mass, T_eff and log g.
- **Records.** As `tess_field.py`: the public `Sample` lists sectors, the withheld sector and the task; stratum, split and
  catalogue rows are sealed. All stars are in the `sealed` split; there is no reserve. The strata are labels here, not
  drawn: `inj`, `confirmed`, `toi`, `eb`, `candidate` (an ExoMiner++ candidate only) and `field` (no entry).

Refused before `Preregistration phase5` is recorded and names the configuration's SHA-256.
"""

from __future__ import annotations

import csv
import hashlib
import json
import tomllib
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from ..records.seeds import stream
from .tess_field import TIC_CHUNK, Star, capped_sectors, host_ok, sample_record

PREREGISTRATION = "phase5"
KEPLER_FIELD = {"ra": (279.0, 303.0), "dec": (35.5, 53.0)}  # a box around the field of view, degrees


def pool_of(by_year: list[dict[int, set[int]]], min_n: int, max_n: int, exclude: set[int]) -> dict[int, tuple[int, ...]]:
    """Star -> its capped sectors, from the first year with enough of them. Pure."""
    out: dict[int, tuple[int, ...]] = {}
    for year in by_year:
        for t, s in capped_sectors(year, min_n, max_n).items():
            if t not in exclude:
                out.setdefault(t, s)
    return out


def kepler_status(row: dict[str, Any] | None, kics: set[int]) -> str:
    """"used" (an earlier Kepler sample's star), "unknown" (no TIC row, or in the Kepler field without a KIC number) or
    "clear". Pure."""
    if row is None:
        return "unknown"
    if row.get("KIC") not in (None, ""):
        return "used" if int(row["KIC"]) in kics else "clear"
    inside = all(lo <= float(row[k]) <= hi for k, (lo, hi) in KEPLER_FIELD.items())
    return "unknown" if inside else "clear"


def label(t: int, confirmed: set[int], known: set[int], eb: set[int], excluded: set[int]) -> str:
    if t in confirmed:
        return "confirmed"
    if t in known:
        return "toi"  # any other TOI, false positives included, and hosts of planets without a CP or KP TOI
    if t in eb:
        return "eb"
    return "candidate" if t in excluded else "field"


def draw(cfg: dict[str, Any], sectors: dict[int, tuple[int, ...]], hosts: set[int], label_of) -> list[Star]:
    """The sample, sorted by TIC. Pure."""
    master, name, n = int(cfg["master_seed"]), cfg["name"], int(cfg["stars"])
    pool = sorted(sectors)
    if len(pool) < n:
        raise ValueError(f"{len(pool)} stars in the pool, {n} needed")
    drawn = [pool[int(i)] for i in stream(master, f"{name}/draw").choice(len(pool), size=n, replace=False)]
    can = sorted(set(drawn) & hosts)
    k = round(n * float(cfg["injected"]))
    if len(can) < k:
        raise ValueError(f"{len(can)} of the drawn stars can host an injection, {k} needed")
    inj = {can[int(i)] for i in stream(master, f"{name}/inject").choice(len(can), size=k, replace=False)}
    return [Star(t, "inj" if t in inj else label_of(t), sectors[t], "sealed") for t in sorted(drawn)]


def preregistered(store: Any, config_sha: str, preregistration: Path | None) -> None:
    if preregistration is None:
        raise SystemExit("--preregistration names the recorded Phase 5 preregistration")
    raw = preregistration.read_bytes()
    pre = store.get("Preregistration", PREREGISTRATION)
    if pre is None:
        raise SystemExit("the Phase 5 preregistration is not recorded: no star is drawn before it")
    if pre.payload.get("sha256") != hashlib.sha256(raw).hexdigest():
        raise SystemExit(f"{preregistration} is not the recorded preregistration")
    if config_sha not in raw.decode():
        raise SystemExit(f"the preregistration does not name this configuration's SHA-256 {config_sha}")


def excluded_kic(cfg: dict[str, Any]) -> set[int]:
    raw = Path(cfg["exclude_kic"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != cfg["exclude_kic_sha256"]:
        raise SystemExit(f"{cfg['exclude_kic']} is not the list the configuration pins")
    return {int(x) for x in raw.split()}


def select(cache: Path, cfg: dict[str, Any], store: Any, scripts: dict[int, Path], tic_rows_of) -> tuple[list[Star], dict]:
    """The draw from the pinned files; `tic_rows_of(ids)` returns the stars' TIC rows. Beside it what is said of it: the
    pool and the exclusions, never the composition of the drawn stars, which stays sealed until the rankings are frozen."""
    from . import tess

    exclude: set[int] = set()
    for k in cfg["exclude"]:
        rec = store.get("Sample", k)
        if rec is None:
            raise SystemExit(f"the sample {k} to exclude is not recorded")
        exclude |= {int(s["tic"]) for s in rec.payload["stars"]}
    others = {r.key for r in store.records("Sample")} - set(cfg["exclude"]) - {tess.key(cfg["name"])}
    if others:
        raise SystemExit(f"samples neither excluded nor this one: {sorted(others)}")
    by_year = []
    for first, last in cfg["years"]:
        by: dict[int, set[int]] = defaultdict(set)
        for n in range(first, last + 1):
            for t in tess.script_tics(scripts[n]):
                by[t].add(n)
        by_year.append(by)
    sectors = pool_of(by_year, int(cfg["min_sectors"]), int(cfg["max_sectors"]), exclude)
    rows = tic_rows_of(sorted(sectors))
    kics = excluded_kic(cfg)
    status = {t: kepler_status(rows.get(t), kics) for t in sectors}
    sectors = {t: s for t, s in sectors.items() if status[t] == "clear"}
    cats = Path(cfg["catalogs"])
    known, excluded = tess.known_hosts(cache), tess.excluded_hosts(cache, cats)
    with open(cache / "catalogs" / "toi.csv", newline="") as fh:
        confirmed = {int(r["tid"]) for r in csv.DictReader(fh) if r["tid"] and r["tfopwg_disp"] in ("CP", "KP")}
    eb_rel = tess.catalog_files(tomllib.loads(cats.read_text()))[-1][2]
    eb = {int(r["TIC"]) for r in tess.vizier_rows(cache / eb_rel) if r.get("TIC")}
    hosts = {t for t in sectors if t not in excluded and host_ok(rows.get(t))}
    drawn = draw(cfg, sectors, hosts, lambda t: label(t, confirmed, known, eb, excluded))
    return drawn, {"pool": len(sectors), "hosts_in_pool": len(hosts),
                   "left_out_kepler": dict(sorted(Counter(s for s in status.values() if s != "clear").items())),
                   "pool_sha256": hashlib.sha256("\n".join(map(str, sorted(sectors))).encode()).hexdigest()}


def record_of(cfg: dict[str, Any], config_sha: str, drawn: list[Star], catalogs: dict[str, str]) -> dict[str, Any]:
    """The public record in `tess_field`'s form; `rules.sectors` spans every year, as the withheld test reads it."""
    years = cfg["years"]
    flat = cfg | {"sectors": [min(y[0] for y in years), max(y[1] for y in years)], "fractions": {}, "split": {"sealed": 1.0}}
    rec = sample_record(flat, config_sha, drawn, catalogs)
    rec["kind"] = "tess-natural"
    rec["streams"] = f"{cfg['name']}/draw and {cfg['name']}/inject of the config's master seed"
    rec["rules"] |= {"years": years, "injected": cfg["injected"]}
    return rec


def cmd_natural(cache: Path, config: Path, max_gb: float | None = None, draw_only: bool = False,
                preregistration: Path | None = None) -> int:
    """`transitsieve fetch tess-natural`: the TIC rows, the draw (written once), then the searched sectors' files."""
    from ..records import RecordStore
    from ..records.sealed import SealedLedger
    from . import tess
    from .fetch import Fetcher, Limits, client

    raw = config.read_bytes()
    cfg = tomllib.loads(raw.decode())
    if cfg.get("kind") != "tess-natural":
        raise SystemExit(f"{config}: not a tess-natural file")
    if cfg.get("withhold_last") is not True:
        raise SystemExit(f"{config}: this sample withholds each star's last sector (withhold_last = true)")
    config_sha, name = hashlib.sha256(raw).hexdigest(), cfg["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    say = lambda **kw: print(json.dumps(kw, sort_keys=True), flush=True)
    preregistered(store, config_sha, preregistration)
    with client() as http:
        f = Fetcher(cache, store, http)
        numbers = [n for a, b in cfg["years"] for n in range(a, b + 1)]
        scripts = tess.fetch_scripts(f, numbers)
        if any(r.state not in ("fetched", "reused") for r in scripts):
            raise SystemExit("a sector script is not available")

        def tic_rows_of(ids: list[int]) -> dict[int, dict]:
            rows: dict[int, dict] = {}
            for i in range(0, len(ids), TIC_CHUNK):
                chunk, n = ids[i:i + TIC_CHUNK], i // TIC_CHUNK
                req = tess.tic_request(chunk)
                r = f.fetch(tess.key("catalog", "tic", name, n), tess.MAST_INVOKE, f"catalogs/tic-{name}-{n:03d}.json",
                            product="MAST TIC", version="Mast.Catalogs.Filtered.Tic", check=tess._tic_check(chunk),
                            data={"request": req}, request=req)
                if r.state not in ("fetched", "reused"):
                    raise SystemExit(f"TIC chunk {n}: {r.state}")
                rows |= {int(x["ID"]): x for x in json.loads(r.path.read_text())["data"]}
            return rows

        drawn, counts = select(cache, cfg, store, dict(zip(numbers, (r.path for r in scripts))), tic_rows_of)
        say(**counts)
        cats = tomllib.loads(Path(cfg["catalogs"]).read_text())
        pins = [tess.key("catalog", "toi"), tess.key("catalog", "planets")] + [x[0] for x in tess.catalog_files(cats)]
        record = record_of(cfg, config_sha, drawn, {k: f.held(k)["sha256"] for k in pins})
        held = store.get("Sample", tess.key(name))
        if held is not None and held.payload != record:
            raise SystemExit(f"the sample {name} is recorded and this draw differs from it")
        # sealed labels first, the public record last: a stopped run repeats the same writes
        toi, ebs = defaultdict(list), defaultdict(list)
        with open(cache / "catalogs" / "toi.csv", newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("tid"):
                    toi[int(r["tid"])].append(r)
        for r in tess.vizier_rows(cache / tess.catalog_files(cats)[-1][2]):
            if r.get("TIC"):
                ebs[int(r["TIC"])].append(r)
        if held is None:
            for s in drawn:
                at = f"{tess.key(name)}/{s.tic}"
                sealed.put("SplitAssignment", at, {"split": s.split})
                sealed.put("SampleLabel", at, {"stratum": s.stratum})
                sealed.put("HostRows", at, {"toi": toi.get(s.tic, []), "eb": ebs.get(s.tic, [])})
            store.put("Sample", tess.key(name), record, provenance={"config": str(config)})
        want = {s.tic: set(s.sectors[:-1]) for s in drawn}
        items = [it for it in tess.plan(scripts, set(want)) if it.sector in want[it.tic]]
        say(sample=name, stars=len(drawn), files=len(items))
        if draw_only:
            return 0
        f = Fetcher(cache, store, http, limits=Limits(max_bytes=int(max_gb * 1e9) if max_gb is not None else None))
        results = tess.fetch(f, items)
    failed = [r for r in results if r.state not in ("fetched", "reused")]
    for r in failed:
        say(key=r.key, state=r.state, error=r.error)
    say(files=len(results), bytes=sum((r.record or {}).get("bytes", 0) for r in results), failed=len(failed))
    return 1 if failed else 0
