"""`transitsieve inject`: blind flux-level transit injections into TESS 2-minute light curves (Phase 3 plan, P3.4).

The search is blind (`tests/test_import_graph.py`: no analysis module reaches the sealed ledger), so the injection
is made here, before the analysis, and the analysis reads only its result: for every host of the sample a copy of each
SPOC light curve with `PDCSAP_FLUX` multiplied by the transit model (`inject.relative_flux`, supersampled over the
file's own cadence, TIMEDEL). The copies are written under `inj/<tic>/` of the TESS cache, with the headers as they
were and no checksum keywords (a checksum's comment carries the time of writing; without it the same draw gives
the same bytes), and listed as `ManifestItem` `tess/inj/<tic>/<file>` of product `tess_inj_lc`; the analysis, the
dossiers and the evaluator read them as the variant `inj`, as they read Kepler's INJ1 files.

The parameters are drawn from a seed of their own, `secrets.randbits(63)` once per sample, not from the sample's
master seed, which is public in `config/`. Seed and parameters are written only to the sealed ledger:
`InjectionSeed` `<sample>` and `Injection` `<sample>/<tic>/inj`, the latter with the fields the evaluator reads of a
reference train (`i_period`, `i_epoch` on the curve's own BTJD clock, `i_dur` in hours, `i_depth` in ppm as the
model's depth at mid-transit, `i_dor`, `i_ror`) and a nonce. The public records carry no parameter: `InjectItem`
`<sample>/<tic>/inj` lists the source and injected files by SHA-256, the configuration's SHA-256 and the commitment
(the SHA-256 of the sealed payload, nonce included); `InjectDraw` `<sample>` the count and the seed's commitment. The
seed is published when the field is unsealed, so the draw can be checked against both commitments.

Hosts are free of TOIs (any disposition) and confirmed planets (`archive.tess.known_hosts`); a cohort's hosts are
also free of catalogued EBs and ExoMiner++ candidates (`archive.tess.excluded_hosts`), so a cohort needs those
catalogues pinned (`transitsieve fetch tess-catalogs`). The limb darkening is a fixed pair (`u1`, `u2`, the fixtures)
or, with `limb_darkening_table = "claret2017"`, Claret's (2017) quadratic TESS pair at the grid point nearest to the
host's TIC T_eff and log g (`archive.tess.claret_pair`), recorded with the grid point in the sealed payload. This is
flux-level injection: it tests neither pixel-level effects nor off-target localisation.
"""

from __future__ import annotations

import hashlib
import json
import secrets
import tomllib
from pathlib import Path
from typing import Any

import numpy as np
from astropy.io import fits

from ..analysis.read import files_of
from ..archive.tess import key as tkey
from ..archive.tess import CLARET_REL, claret_pair, excluded_hosts, known_hosts
from ..records import RecordStore, digest
from ..records.sealed import SealedLedger
from ..records.seeds import stream
from .inject import Injection, a_over_rs, relative_flux

PRODUCT = "tess_inj_lc"
FIXTURE = "tess-inject-fixture"


def load_config(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    cfg = tomllib.loads(raw.decode())
    if cfg.get("kind") != "tess-inject":
        raise SystemExit(f"{path}: not a tess-inject file")
    for k in ("period", "ror", "b_max", "supersample"):
        if k not in cfg:
            raise SystemExit(f"{path}: `{k}` is required")
    table = cfg.get("limb_darkening_table")
    if table not in (None, "claret2017"):
        raise SystemExit(f"{path}: unknown limb_darkening_table {table!r}")
    if table is None and not ("u1" in cfg and "u2" in cfg):
        raise SystemExit(f"{path}: `u1` and `u2`, or limb_darkening_table, are required (the TESS limb darkening has "
                         "no default)")
    if table is not None and ("u1" in cfg or "u2" in cfg):
        raise SystemExit(f"{path}: give either u1/u2 or limb_darkening_table")
    return cfg, hashlib.sha256(raw).hexdigest()


def period_range(cfg: dict[str, Any], span: float | None) -> tuple[float, float]:
    """The configured period range; with `period_span_fraction` the upper end is at most that fraction of the span of
    the host's data (1/3: three transits fit, decided 19 December 2026). A span too short leaves the lower end."""
    lo, hi = (float(v) for v in cfg["period"])
    frac = cfg.get("period_span_fraction")
    if frac is not None:
        if span is None:
            raise ValueError("period_span_fraction needs the host's span")
        hi = max(lo, min(hi, float(frac) * span))
    return lo, hi


def draw_tess(rng: np.random.Generator, t_start: float, star: dict | None, cfg: dict[str, Any],
              cadence_days: float, span: float | None = None) -> Injection:
    """`inject.draw`'s distributions with the configuration's ranges, limb darkening and supersampling."""
    radius = (star or {}).get("radius") or 1.0
    mass = (star or {}).get("mass") or 1.0
    lo, hi = period_range(cfg, span)
    P = float(np.exp(rng.uniform(np.log(lo), np.log(hi))))
    k = float(np.exp(rng.uniform(np.log(cfg["ror"][0]), np.log(cfg["ror"][1]))))
    b = float(rng.uniform(0, cfg["b_max"]))
    t0 = float(t_start + rng.uniform(0, P))
    u1, u2 = (star or {}).get("ld") or (cfg["u1"], cfg["u2"])
    return Injection(P, t0, k, b, max(a_over_rs(P, radius, mass), 1.5), u1=float(u1), u2=float(u2),
                     supersample=int(cfg["supersample"]), cadence_days=cadence_days)


def reference_row(inj: Injection) -> dict[str, float]:
    depth = 1.0 - float(relative_flux(np.array([inj.t0]), inj, supersample=1)[0])
    return {"i_period": inj.period, "i_epoch": inj.t0, "i_dur": inj.duration_days() * 24, "i_depth": depth * 1e6,
            "i_dor": inj.a_rs, "i_ror": inj.ror, "i_b": inj.b}


def injected_bytes(src: Path, inj: Injection) -> bytes:
    """The file with `PDCSAP_FLUX` multiplied by the model at each cadence's TIME (cadences without a time keep
    their flux), every header as it was but the checksum keywords."""
    import io

    with fits.open(src, memmap=False) as h:
        h = fits.HDUList([hdu.copy() for hdu in h])
    lc = h[1]
    t = np.asarray(lc.data["TIME"], float)
    model = np.ones(len(t))
    ok = np.isfinite(t)
    model[ok] = relative_flux(t[ok], inj)
    col = lc.data["PDCSAP_FLUX"]
    col[:] = (np.asarray(col, float) * model).astype(col.dtype)
    for hdu in h:
        for k in ("CHECKSUM", "DATASUM"):
            hdu.header.remove(k, ignore_missing=True)
    buf = io.BytesIO()
    h.writeto(buf, checksum=False)
    return buf.getvalue()


def _tic_rows(cache: Path) -> dict[int, dict]:
    rows = {}
    for p in sorted((cache / "catalogs").glob("tic-*.json")):
        rows |= {int(r["ID"]): r for r in json.loads(p.read_text())["data"]}
    return rows


def _write(path: Path, data: bytes) -> None:
    import os

    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def cmd_inject(cache: Path, config: Path, sample_key: str, only: set[int] | None = None,
               catalogs: Path = Path("config/tess-catalogs.toml")) -> int:
    """`only`: the hosts of one split (the CLI reads it from the sealed ledger); a field's reserve is never fetched."""
    cfg, cfg_sha = load_config(config)
    store = RecordStore(cache / "records")
    sealed = SealedLedger(cache / "sealed")
    rec = store.get("Sample", sample_key)
    if rec is None:
        raise SystemExit(f"no sample {sample_key}")
    pinned = all(any((cache / "catalogs").glob(g)) for g in ("tess-eb*", "exominer*", "claret2017*"))
    if rec.payload.get("kind") != FIXTURE and not pinned:
        raise SystemExit("a cohort's hosts need the EB catalogue and ExoMiner++ pinned; only a fixture is accepted")
    hosts = [s["tic"] for s in rec.payload["stars"] if "inj" in s.get("tasks", []) and (only is None or s["tic"] in only)]
    if rec.payload.get("kind") == FIXTURE:
        known = known_hosts(cache) & set(hosts)
    else:  # a cohort: also no catalogued EB and no ExoMiner++ candidate (plan P3.4)
        known = excluded_hosts(cache, catalogs) & set(hosts)
    if known:
        raise SystemExit(f"{len(known)} hosts have a TOI, a confirmed planet, a catalogued EB or an ExoMiner++ candidate")
    held = sealed.get("InjectionSeed", sample_key)
    if held is None:
        sealed.put("InjectionSeed", sample_key, {"seed": secrets.randbits(63), "nonce": secrets.token_hex(16)})
        held = sealed.get("InjectionSeed", sample_key)
    seed, seed_nonce = int(held.payload["seed"]), held.payload["nonce"]
    tic_rows = _tic_rows(cache)
    # A host that already carries another sample's injection keeps it: the injected files of a star share one
    # namespace (tess/inj/<tic>/). It is skipped, counted in InjectDraw, and its curve is not searched.
    other = {int(r.payload["tic"]) for r in store.records("InjectItem") if not r.key.startswith(sample_key + "/")}
    taken = [t for t in hosts if t in other]
    hosts = [t for t in hosts if t not in other]
    written = 0
    for tic in hosts:
        files = files_of(store, tic, "tess")
        if not files:
            raise SystemExit(f"no light curves of host {hosts.index(tic) + 1}")
        cadences = {f["facts"]["timedel_s"] for f in files}
        if len(cadences) != 1:
            raise SystemExit(f"host {hosts.index(tic) + 1}: files of several cadences")
        cadence_days = cadences.pop() / 86400
        sectors = {f["facts"]["sector"] for f in files}
        if len(sectors) < int(cfg.get("min_sectors", 1)):
            raise SystemExit(f"host {hosts.index(tic) + 1}: {len(sectors)} sectors, the configuration needs "
                             f"{cfg['min_sectors']}")
        t_start, t_end = np.inf, -np.inf
        for f in files:
            with fits.open(cache / f["path"], memmap=False) as h:
                t = np.asarray(h[1].data["TIME"], float)
                t_start, t_end = min(t_start, float(np.nanmin(t))), max(t_end, float(np.nanmax(t)))
        row = tic_rows.get(tic) or {}
        ld = None
        if cfg.get("limb_darkening_table") == "claret2017":
            if row.get("Teff") is None or row.get("logg") is None:
                raise SystemExit(f"host {hosts.index(tic) + 1}: no T_eff or log g in its TIC row")
            a, b, grid = claret_pair(cache / CLARET_REL, cfg["claret_model"], cfg["claret_type"], float(row["Teff"]),
                                     float(row["logg"]))
            ld = (a, b)
        inj = draw_tess(stream(seed, f"inject/{tic}"), t_start, {"radius": row.get("rad"), "mass": row.get("mass"),
                                                                 "ld": ld}, cfg, cadence_days, span=t_end - t_start)
        out_files = []
        for f in files:
            name = Path(f["path"]).name
            data = injected_bytes(cache / f["path"], inj)
            rel = f"inj/{tic}/{name}"
            _write(cache / rel, data)
            sha = hashlib.sha256(data).hexdigest()
            store.put("ManifestItem", tkey("inj", tic, name),
                      {"path": rel, "sha256": sha, "bytes": len(data), "product": PRODUCT, "version": "flux-level",
                       "url": None, "facts": {"sector": f["facts"]["sector"], "timedel_s": f["facts"]["timedel_s"],
                                              "source_sha256": f["sha256"]}})
            out_files.append({"key": tkey("inj", tic, name), "sha256": sha, "source": f["key"],
                              "source_sha256": f["sha256"]})
        payload = {"tic": tic, **reference_row(inj), "record": inj.as_record(), "stream": f"inject/{tic}",
                   "config_sha256": cfg_sha, "files": out_files, "nonce": secrets.token_hex(16)}
        if ld is not None:
            payload["limb_darkening"] = {"table": "claret2017", "grid": grid}
        old = sealed.get("Injection", f"{sample_key}/{tic}/inj")
        if old is not None:  # a rerun: the same seed draws the same values; keep the first payload and its nonce
            same = {k: v for k, v in old.payload.items() if k != "nonce"} == {k: v for k, v in payload.items()
                                                                               if k != "nonce"}
            if not same:
                raise SystemExit(f"host {hosts.index(tic) + 1}: a rerun drew other values than the sealed ones")
            payload = old.payload
        else:
            sealed.put("Injection", f"{sample_key}/{tic}/inj", payload)
        store.put("InjectItem", f"{sample_key}/{tic}/inj",
                  {"tic": tic, "variant": "inj", "config_sha256": cfg_sha, "commitment": digest(payload),
                   "source": [{"key": f["key"], "sha256": f["sha256"]} for f in files],
                   "injected": [{"key": o["key"], "sha256": o["sha256"]} for o in out_files]})
        written += 1
    draw = {"hosts": written, "config_sha256": cfg_sha,
            "seed_commitment": hashlib.sha256(f"{seed}\n{seed_nonce}".encode()).hexdigest()}
    if taken:  # only then, so the fixtures' records stay as they were
        draw["skipped_injected_by_another_sample"] = sorted(taken)
    store.put("InjectDraw", sample_key, draw)
    print(json.dumps({"sample": sample_key, "hosts": written, "skipped": len(taken), "config_sha256": cfg_sha[:12]}),
          flush=True)
    return 0


def cmd_inject_check(cache: Path, method_path: Path, sample_key: str) -> int:
    """`transitsieve inject --check`: the fixture's recovery, by host number in the sample's order, with no
    parameter shown: observed events, expected SNR, eligibility (`evaluate.eligibility`), the match of the injected
    train among the `inj` curve's signals (`evaluate.match`), and the signal counts of the curve without and with
    the injection. The values themselves stay in the sealed ledger."""
    from ..analysis.read import read_star
    from ..analysis.run import load_method, prepare_series, record_key, stellar_row
    from ..evaluate import eligibility
    from ..evaluate.match import Sig, Train, assign

    method, sha = load_method(method_path)
    store = RecordStore(cache / "records")
    sealed = SealedLedger(cache / "sealed")
    rec = store.get("Sample", sample_key)
    hosts = [s["tic"] for s in rec.payload["stars"] if "inj" in s.get("tasks", [])
             and store.get("InjectItem", f"{sample_key}/{s['tic']}/inj") is not None]  # a field's reserve has none
    say = lambda **kw: print(json.dumps(kw, sort_keys=True), flush=True)
    tally = {"hosts": len(hosts), "eligible": 0, "strict_eligible": 0, "strict_ineligible": 0}
    for n, tic in enumerate(hosts, 1):
        row = sealed.get("Injection", f"{sample_key}/{tic}/inj").payload
        item = store.get("InjectItem", f"{sample_key}/{tic}/inj").payload
        if item["commitment"] != digest(row):
            raise SystemExit(f"host {n}: the sealed payload does not match its public commitment")
        s_cut, _ = read_star(cache, files_of(store, tic, "inj"), method)
        t_cut = np.sort(s_cut.time)
        s, flat, *_ = prepare_series(s_cut, method, stellar_row(cache, tic, "inj"), None)
        train = Train("inj", "injected", row["i_period"], row["i_epoch"], row["i_dur"] / 24, "inj")
        e = eligibility.assess(t_cut, s.time, flat, train, row["i_depth"], [train], row["i_dor"], row["i_ror"])
        counts = {}
        sigs = []
        for v in ("tess", "inj"):
            a = store.get("StarAnalysis", record_key(method, tic, v))
            if a is None or a.payload["method"] != sha:
                raise SystemExit(f"host {n}: {v} not analysed with this method file")
            counts[v] = a.payload["signals"]
        for i in range(1, counts["inj"] + 1):
            p = store.get("Signal", f"{record_key(method, tic, 'inj')}/{i}").payload
            sigs.append(Sig(i, p["period"], p["t0"], p["duration_hours"] / 24, p["pass"], p["sde"]))
        m = assign([train], sigs, float(s.time.min()), float(s.time.max()))["inj"]
        tally["eligible"] += e["eligible"]
        if m["kind"] == "strict":
            tally["strict_eligible" if e["eligible"] else "strict_ineligible"] += 1
        say(host=n, events=e["events"], expected_snr=None if e["expected_snr"] is None else round(e["expected_snr"], 1),
            eligible=e["eligible"], reason=e.get("reason"), match=m["kind"], signals_without=counts["tess"],
            signals_with=counts["inj"])
    say(**tally)
    return 0
