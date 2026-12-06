"""The archive worker's commands: `transitsieve fetch catalogs|sample|lc|verify` (implementation plan T1).

Under `--cache` (persistent, never /tmp): `catalogs/`, `lc/<kic>/`, `inj<run>/<kic>/`, the public records in
`records/`, the sealed ledger in `sealed/` (mode 700).
"""

from __future__ import annotations

import hashlib
import json
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path

from ..env import environment
from ..records import RecordStore
from ..records.sealed import SealedLedger
from . import catalogs, lightcurves, sample
from .fetch import Fetcher, Limits, client, sha256_of

SAMPLE_KEY = "sample-40"


def _store(cache: Path) -> RecordStore:
    return RecordStore(cache / "records")


def _say(**kw) -> None:
    print(json.dumps(kw, sort_keys=True), flush=True)


def cmd_catalogs(cache: Path, scripts: bool) -> int:
    store = _store(cache)
    store.put("Environment", environment()["lock"]["sha256"] if environment()["lock"] else "unlocked", environment())
    with client() as http:
        for r in catalogs.fetch_catalogs(Fetcher(cache, store, http), scripts=scripts):
            _say(key=r.key, state=r.state, bytes=r.record and r.record["bytes"], facts=r.record and r.record["facts"])
    return 0


def cmd_sample(cache: Path, config: Path) -> int:
    master = tomllib.loads(config.read_text())["master_seed"]
    read = lambda n: catalogs.read_tap_csv(catalogs.catalog_path(cache, n))
    drawn = sample.draw(master=master, koi=read("koi"), stellar=read("stellar"),
                        inj1=catalogs.read_plti(catalogs.catalog_path(cache, "inj1")),
                        inj2=catalogs.read_plti(catalogs.catalog_path(cache, "inj2")),
                        inj3=catalogs.read_plti(catalogs.catalog_path(cache, "inj3")),
                        eb=catalogs.read_villanova(catalogs.catalog_path(cache, "eb")))
    store, sealed = _store(cache), SealedLedger(cache / "sealed")
    record = sample.sample_record(master, drawn)
    record["catalogs"] = {k: store.get("ManifestItem", f"catalog/{k}").payload["sha256"]
                          for k in ("koi", "stellar", "inj1-plti", "inj2-plti", "inj3-plti", "villanova-eb")}
    state = store.put("Sample", SAMPLE_KEY, record, provenance={"config": str(config)})
    for d in drawn:
        store.put("SplitAssignment", str(d.kic), {"split": "development", "by": SAMPLE_KEY})
        sealed.put("SampleLabel", f"{SAMPLE_KEY}/{d.kic}", {"stratum": d.stratum, "row": d.row})
    counts: dict[str, int] = {}
    for d in drawn:
        counts[d.stratum] = counts.get(d.stratum, 0) + 1
    hosts = sample.host_rows([d.kic for d in drawn], koi=read("koi"), eb=catalogs.read_villanova(catalogs.catalog_path(cache, "eb")),
                             **{f"inj{n}": catalogs.read_plti(catalogs.catalog_path(cache, f"inj{n}")) for n in (1, 2, 3)})
    for kic, rows in hosts.items():
        sealed.put("HostRows", f"{SAMPLE_KEY}/{kic}", rows)
    _say(sample=SAMPLE_KEY, state=state, real_on_injection_host=sum(r["real_on_host"] for r in hosts.values()), stars=len(drawn), files_per_product={p: sum(p in d.products for d in drawn)
                                                                               for p in ("dr25-llc", "inj1", "inj2", "inj3")})
    print(f"strata (sealed, shown here once for the operator): {json.dumps(counts, sort_keys=True)}", file=sys.stderr)
    return 0


def cmd_lc(cache: Path, max_gb: float | None, max_files: int | None) -> int:
    if (max_gb is not None and max_gb < 0) or (max_files is not None and max_files < 0):
        raise SystemExit("--max-gb and --max-files must be non-negative")
    store = _store(cache)
    rec = store.get("Sample", SAMPLE_KEY)
    if rec is None:
        raise SystemExit("no sample: run `transitsieve fetch sample` first")
    run = f"{SAMPLE_KEY}/{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')}"
    limits = Limits(max_bytes=int(max_gb * 1e9) if max_gb is not None else None, max_files=max_files)
    with client() as http:
        items = lightcurves.plan(Fetcher(cache, store, http), cache, rec.payload["stars"])
        lightcurves.record_plan(store, SAMPLE_KEY, items)
        _say(planned=len(items), stars=len({i.kic for i in items}))
        f = Fetcher(cache, store, http, limits=limits)
        results = lightcurves.fetch(f, items)
    states: dict[str, int] = {}
    for r in results:
        states[r.state] = states.get(r.state, 0) + 1
    cut = lightcurves.record_truncation(store, run, results)
    _say(run=run, states=states, fetched_bytes=limits.bytes, truncated=cut and cut["count"])
    return 0


def _product_name(p: str) -> str:
    return "kplr_llc" if p == "dr25-llc" else f"kplr_{p}_llc"


def cmd_verify(cache: Path) -> int:
    """Every manifest item against its file, every planned light curve present, and every T1 record verified."""
    store, bad = _store(cache), []
    manifest = list(store.records("ManifestItem"))
    by_key = {r.key: r for r in manifest}
    for r in manifest:
        p = cache / r.payload["path"]
        if not p.exists() or p.stat().st_size != r.payload["bytes"] or sha256_of(p) != r.payload["sha256"]:
            bad.append(r.key)
    for s in store.records("Sample"):
        for k, sha in s.payload.get("catalogs", {}).items():
            m = by_key.get(f"catalog/{k}")
            if m is None or m.payload["sha256"] != sha:
                bad.append(f"catalog/{k}")
    missing = 0
    for plan_rec in store.records("FetchPlan"):
        sample_rec = store.get("Sample", plan_rec.key)
        allowed = ({(st["kic"], _product_name(p)) for st in sample_rec.payload["stars"] for p in st["products"]}
                   if sample_rec else None)
        products = set(plan_rec.payload["per_product"])
        present = sorted(
            r.key for r in manifest
            if r.payload.get("product") in products
            and (allowed is None or (int(r.key.split("/")[1]), r.payload["product"]) in allowed)
        )
        keys_sha = hashlib.sha256("\n".join(present).encode()).hexdigest()
        if len(present) < plan_rec.payload["files"]:
            missing += plan_rec.payload["files"] - len(present)
        elif keys_sha != plan_rec.payload["keys_sha256"]:
            bad.append(f"FetchPlan/{plan_rec.key}")
    for t in ("Environment", "ManifestItem", "Sample", "SplitAssignment", "FetchPlan", "Truncation"):
        store.verify(t)
    if (cache / "sealed").exists():
        sealed = SealedLedger(cache / "sealed")
        for t in ("SampleLabel", "HostRows"):
            sealed.verify(t)
    _say(items=len(manifest), bad=len(bad), missing=missing, first_bad=bad[:5])
    return 1 if (bad or missing) else 0
