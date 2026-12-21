"""A TESS field sample of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, section 5, P3.7).

Decided with the owner on 19 December 2026, the rules in a `tess-field` configuration whose SHA-256 the public
`Sample` record carries:

- **Stars.** Every TIC with a 2-minute light curve in at least `min_sectors` sectors of the field's year (the MAST
  sector scripts `sectors[0]`..`sectors[1]`), read with at most its first `max_sectors` of them by sector number (the
  CVZ cap). The cap is applied here, when the sample is drawn: the public record names each star's sectors, and only
  those files are fetched, so the search, the injection's span and the withheld sector all see the same data.
- **Strata.** `confirmed`: a TOI with TFOPWG disposition CP or KP; `toi`: a TOI with PC and none with CP or KP;
  `eb`: a star of the TESS EB catalogue (Prsa et al. 2022) with no TOI and no confirmed planet; the rest are drawn
  from the free stars (`archive.tess.excluded_hosts`: no TOI, no confirmed planet, no catalogued EB, no ExoMiner++
  candidate): `inj` (an injection host, which also needs its TIC T_eff, log g, radius and mass and lies inside
  Claret's grid, and with `inj_max_radius` a TIC radius below it), `scr` (at least four sectors after the cap), `inv` and `field`. The scarce strata are drawn first,
  each from the stars no earlier stratum took; a stratum listed in `take_all_if_short` takes its whole pool when the
  pool is short, and the shortfall is reported; any other short pool stops the draw.
- **One curve per star.** An injection host is searched only in its injected copy (`inj`), a control star only in
  its control (`inv`, `scr`), every other star in its SPOC curve (`tess`).
- **Reserve and split.** Inside each stratum the reserve first (`fractions.reserve` of its stars), the rest by
  `split` with the largest remainder, from a stream of its own.

Stratum, split and catalogue rows are labels: they go to the sealed ledger (`SampleLabel`, `SplitAssignment`,
`HostRows`, keyed `tess/<sample>/<tic>`). The public record lists each star's sectors and its one task, which the file
paths show anyway, and nothing else.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..records.seeds import stream
from .phase1 import largest_remainder

STRATA = ("confirmed", "toi", "eb", "inj", "scr", "inv", "field")  # the order of the draw: scarce pools first
TASK = {"inj": "inj", "inv": "inv", "scr": "scr"}  # every other stratum: "tess"
CLARET_GRID = {"teff": (2300.0, 12000.0), "logg": (2.5, 6.0)}  # PHOENIX-COND in J/A+A/600/A30 tableab
TIC_CHUNK = 1000  # MAST's TIC service answers at most 1,000 rows a page


@dataclass(frozen=True)
class Star:
    tic: int
    stratum: str
    sectors: tuple[int, ...]
    split: str = ""

    @property
    def task(self) -> str:
        return TASK.get(self.stratum, "tess")


@dataclass
class Pools:
    sectors: dict[int, tuple[int, ...]]  # every star with enough sectors, capped
    members: dict[str, list[int]] = field(default_factory=dict)  # stratum -> sorted TICs eligible for it


def capped_sectors(by_tic: dict[int, set[int]], min_n: int, max_n: int) -> dict[int, tuple[int, ...]]:
    """The first `max_n` sectors of every star with at least `min_n`."""
    return {t: tuple(sorted(s)[:max_n]) for t, s in by_tic.items() if len(s) >= min_n}


def host_ok(row: dict | None, max_radius: float | None = None) -> bool:
    """An injection host needs its TIC T_eff, log g, radius and mass, inside Claret's grid; with `max_radius` (solar
    radii, the configuration's `inj_max_radius`) its radius below that as well."""
    if not row or any(row.get(k) is None for k in ("Teff", "logg", "rad", "mass")):
        return False
    if max_radius is not None and not float(row["rad"]) < max_radius:
        return False
    t, g = float(row["Teff"]), float(row["logg"])
    return CLARET_GRID["teff"][0] <= t <= CLARET_GRID["teff"][1] and CLARET_GRID["logg"][0] <= g <= CLARET_GRID["logg"][1]


def pools(sectors: dict[int, tuple[int, ...]], toi: list[dict], eb: set[int], known: set[int], excluded: set[int],
          tic_rows: dict[int, dict], inj_max_radius: float | None = None, withheld: int = 0) -> Pools:
    disp: dict[int, set[str]] = defaultdict(set)
    for r in toi:
        if r.get("tid"):
            disp[int(r["tid"])].add(r.get("tfopwg_disp") or "")
    stars = set(sectors)
    confirmed = {t for t, d in disp.items() if d & {"CP", "KP"}}
    free = stars - excluded
    out = Pools(sectors)
    out.members = {
        "confirmed": sorted(stars & confirmed),
        "toi": sorted(stars & {t for t, d in disp.items() if "PC" in d} - confirmed),
        "eb": sorted(stars & (eb - known)),
        "inj": sorted(t for t in free if host_ok(tic_rows.get(t), inj_max_radius)),
        "scr": sorted(t for t in free if len(sectors[t]) - withheld >= 4),  # four searched sectors
        "inv": sorted(free),
        "field": sorted(free),
    }
    return out


def stratum_sizes(n: int, fractions: dict[str, float]) -> dict[str, int]:
    if abs(sum(fractions[s] for s in STRATA) + fractions["reserve"] - 1) > 1e-9:
        raise ValueError("the fractions do not sum to 1")
    return dict(zip(STRATA, largest_remainder(n, [fractions[s] for s in STRATA])))


def draw(cfg: dict[str, Any], p: Pools, exclude: set[int] = frozenset()) -> tuple[list[Star], dict[str, int]]:
    """The sample and the shortfall of every stratum that took its whole, short pool."""
    master, name = int(cfg["master_seed"]), cfg["name"]
    sizes = stratum_sizes(int(cfg["stars"]), cfg["fractions"])
    short_ok = set(cfg.get("take_all_if_short", []))
    taken: set[int] = set(exclude)
    chosen: list[Star] = []
    short: dict[str, int] = {}
    for s in STRATA:
        pool = [t for t in p.members[s] if t not in taken]
        k = sizes[s]
        if len(pool) < k:
            if s not in short_ok:
                raise ValueError(f"{s}: {len(pool)} eligible stars, {k} needed")
            short[s] = k - len(pool)
            k = len(pool)
        rng = stream(master, f"{name}/draw/{s}")
        for i in sorted(rng.choice(len(pool), size=k, replace=False)) if k else []:
            t = pool[int(i)]
            taken.add(t)
            chosen.append(Star(t, s, p.sectors[t]))
    splits = list(cfg["split"])
    weights = [cfg["split"][x] for x in splits]
    reserve = float(cfg["fractions"]["reserve"])
    done: list[Star] = []
    for s in STRATA:
        members = sorted((c for c in chosen if c.stratum == s), key=lambda c: c.tic)
        order = [members[int(i)] for i in stream(master, f"{name}/split/{s}").permutation(len(members))]
        n_res = int(round(len(members) * reserve))
        labels = ["reserve"] * n_res
        for x, k in zip(splits, largest_remainder(len(members) - n_res, weights)):
            labels += [x] * k
        done += [Star(c.tic, c.stratum, c.sectors, lab) for c, lab in zip(order, labels)]
    return sorted(done, key=lambda c: c.tic), short


def sample_record(cfg: dict[str, Any], config_sha: str, drawn: list[Star], catalogs: dict[str, str]) -> dict[str, Any]:
    """The public record: how it was drawn and what to fetch and search per star; no stratum, no split."""
    name = cfg["name"]
    return {
        "kind": "tess-field", "sample": name, "config": config_sha, "catalogs": catalogs,
        "streams": f"{name}/draw/<stratum> and {name}/split/<stratum> of the config's master seed",
        "rules": {k: cfg[k] for k in ("sectors", "min_sectors", "max_sectors", "stars", "fractions", "split",
                                      "inj_max_radius", "withhold_last") if k in cfg},
        "stars": [searched(s, bool(cfg.get("withhold_last"))) | {"tasks": [s.task]} for s in drawn],
    }


def searched(s: Star, withhold_last: bool) -> dict[str, Any]:
    """A star's sectors in the public record: with `withhold_last` (the evaluation field, plan section 6) the last of
    its capped sectors is named apart as withheld: it is not fetched with the others and not searched, and is opened
    by the withheld-sector test only after the ranking is frozen."""
    if not withhold_last:
        return {"tic": s.tic, "sectors": list(s.sectors)}
    return {"tic": s.tic, "sectors": list(s.sectors[:-1]), "withheld": [s.sectors[-1]]}


def summary(drawn: list[Star]) -> dict[str, dict[str, int]]:
    """Counts by stratum and split: for the operator's terminal, not for a public record."""
    out: dict[str, dict[str, int]] = {}
    for s in drawn:
        out.setdefault(s.stratum, {}).setdefault(s.split, 0)
        out[s.stratum][s.split] += 1
    return out


def host_rows(tic: int, toi: list[dict], eb_rows: list[dict]) -> dict[str, Any]:
    return {"toi": [r for r in toi if r.get("tid") and int(r["tid"]) == tic],
            "eb": [r for r in eb_rows if r.get("TIC") and int(r["TIC"]) == tic]}


def preregistered(store: Any, cfg: dict[str, Any], config_sha: str, preregistration: Path | None) -> None:
    """The evaluation field (a config with `withhold_last`) is drawn only after the Phase 3 preregistration is recorded
    and pins this configuration: the record `Preregistration phase3` holds the given file's SHA-256, and the file names
    the configuration's SHA-256. Development samples are not held to it."""
    if not cfg.get("withhold_last"):
        return
    if preregistration is None:
        raise SystemExit(f"{cfg['name']} is an evaluation field: --preregistration names the recorded preregistration")
    pre = store.get("Preregistration", "phase3")
    if pre is None:
        raise SystemExit("the Phase 3 preregistration is not recorded: the evaluation field is not drawn before it")
    raw = preregistration.read_bytes()
    if pre.payload.get("sha256") != hashlib.sha256(raw).hexdigest():
        raise SystemExit(f"{preregistration} is not the recorded preregistration")
    if config_sha not in raw.decode():
        raise SystemExit(f"the preregistration does not name this configuration's SHA-256 {config_sha}")


def cmd_field(cache: Path, config: Path, max_gb: float | None = None, draw_only: bool = False,
              preregistration: Path | None = None) -> int:
    """`transitsieve fetch tess-field`: the sector scripts, the TIC rows of every star with enough sectors (chunks of
    1,000, each pinned), the draw (write-once), then the light curves of the drawn stars' sectors, the reserve not.
    An evaluation field is refused until the preregistration pins its configuration (`preregistered`)."""
    from ..records import RecordStore
    from ..records.sealed import SealedLedger
    from . import tess
    from .fetch import Fetcher, Limits, client

    raw = config.read_bytes()
    cfg = tomllib.loads(raw.decode())
    if cfg.get("kind") != "tess-field":
        raise SystemExit(f"{config}: not a tess-field file")
    config_sha = hashlib.sha256(raw).hexdigest()
    name = cfg["name"]
    first, last = cfg["sectors"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    say = lambda **kw: print(json.dumps(kw, sort_keys=True), flush=True)
    preregistered(store, cfg, config_sha, preregistration)
    held = store.get("Sample", tess.key(name))
    if held is not None and held.payload.get("config") != config_sha:
        raise SystemExit(f"the sample {name} was drawn with another configuration; a draw is written once")
    with client() as http:
        f = Fetcher(cache, store, http)
        scripts = tess.fetch_scripts(f, list(range(first, last + 1)))
        if any(r.state not in ("fetched", "reused") for r in scripts):
            raise SystemExit("a sector script is not available")
        by_tic: dict[int, set[int]] = defaultdict(set)
        for r in scripts:
            for t in tess.script_tics(r.path):
                by_tic[t].add(int(r.key.split("/")[-1]))
        sectors = capped_sectors(by_tic, int(cfg["min_sectors"]), int(cfg["max_sectors"]))
        ids = sorted(sectors)
        tic_rows: dict[int, dict] = {}
        for i in range(0, len(ids), TIC_CHUNK):
            chunk = ids[i:i + TIC_CHUNK]
            n = i // TIC_CHUNK
            r = f.fetch(tess.key("catalog", "tic", name, n), tess.MAST_INVOKE, f"catalogs/tic-{name}-{n:03d}.json",
                        product="MAST TIC", version="Mast.Catalogs.Filtered.Tic", check=tess._tic_check(chunk),
                        data={"request": tess.tic_request(chunk)}, request=tess.tic_request(chunk))
            if r.state not in ("fetched", "reused"):
                raise SystemExit(f"TIC chunk {n}: {r.state}")
            tic_rows |= {int(x["ID"]): x for x in json.loads(r.path.read_text())["data"]}
        say(stars_with_sectors=len(ids), tic_chunks=(len(ids) + TIC_CHUNK - 1) // TIC_CHUNK)

        with open(cache / "catalogs" / "toi.csv", newline="") as fh:
            toi = list(csv.DictReader(fh))
        cats = tomllib.loads(Path(cfg["catalogs"]).read_text())
        eb_rel = tess.catalog_files(cats)[-1][2]
        eb_rows = tess.vizier_rows(cache / eb_rel)
        p = pools(sectors, toi, {int(r["TIC"]) for r in eb_rows if r.get("TIC")}, tess.known_hosts(cache),
                  tess.excluded_hosts(cache, Path(cfg["catalogs"])), tic_rows, cfg.get("inj_max_radius"),
                  1 if cfg.get("withhold_last") else 0)
        exclude: set[int] = set()
        for k in cfg.get("exclude", []):
            rec = store.get("Sample", k)
            if rec is None:
                raise SystemExit(f"the sample {k} to exclude is not recorded")
            exclude |= {int(s["tic"]) for s in rec.payload["stars"]}
        drawn, short = draw(cfg, p, exclude)
        say(pools={s: len(v) for s, v in p.members.items()}, shortfall=short)
        catalogs = {k: store.get("ManifestItem", k).payload["sha256"] for k in
                    [tess.key("catalog", "toi"), tess.key("catalog", "planets"), tess.catalog_files(cats)[-1][0]]
                    + [x[0] for x in tess.catalog_files(cats)[:-1]]}
        record = sample_record(cfg, config_sha, drawn, catalogs)
        if held is None:
            store.put("Sample", tess.key(name), record, provenance={"config": str(config)})
            for s in drawn:  # keyed `<sample key>/<tic>`, the sample key with its `tess/`
                at = f"{tess.key(name)}/{s.tic}"
                sealed.put("SplitAssignment", at, {"split": s.split})
                sealed.put("SampleLabel", at, {"stratum": s.stratum})
                sealed.put("HostRows", at, host_rows(s.tic, toi, eb_rows))
            print(f"strata and splits (sealed, shown here once for the operator): {json.dumps(summary(drawn), sort_keys=True)}",
                  file=sys.stderr)
        elif held.payload != record:
            raise SystemExit(f"the sample {name} is recorded and this draw differs from it")
        keep = [s for s in drawn if s.split != "reserve"]
        want = {s.tic: set(s.sectors[:-1] if cfg.get("withhold_last") else s.sectors) for s in keep}
        items = [it for it in tess.plan(scripts, set(want)) if it.sector in want[it.tic]]
        say(sample=name, stars=len(drawn), fetched_stars=len(keep), reserve=len(drawn) - len(keep), files=len(items))
        if draw_only:
            return 0
        f = Fetcher(cache, store, http, limits=Limits(max_bytes=int(max_gb * 1e9) if max_gb is not None else None))
        results = tess.fetch(f, items)
    failed = [r for r in results if r.state not in ("fetched", "reused")]
    for r in failed:
        say(key=r.key, state=r.state, error=r.error)
    say(files=len(results), bytes=sum((r.record or {}).get("bytes", 0) for r in results), failed=len(failed))
    return 1 if failed else 0
