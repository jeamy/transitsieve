"""The development run of Phase 4 (P4.2) on the **open** development field of Phase 3 (the pilot's development split
and the threshold split, labels open): does the worker find what it should, and how often does it find what it
should not?

Cases, tess-0's signals that match strictly (the evaluator's rows of the open splits):
- `confirmed`, `pc`, `eb`: catalogued events on the stars' own curves; Gaia should see the dip where it is deep enough;
- `inj`: injected transits; Gaia's data hold no injection, so a "supporting dimming" there is a false support;
- `shifted`: each catalogued case again with its epoch moved by half a period; a dip should not be found there.

Each case: the Phase 3 fit with its covariance (`phase3.gaia.refine_signal`) and gate; then, for a case that passes,
the Gaia identity (`gaia_dr4.resolve`), the epoch photometry with the quality rule and renormalised errors, the
neighbours within two TESS pixels, and `judge.judge`. Per-star rows stay local (`<cache>/phase4/dev-rows.jsonl`);
the return value is counts only.
"""

from __future__ import annotations

import json
import math
import random
import statistics
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

from .. import limits
from . import gaia_dr4 as g
from . import judge as j

OPEN = {"dev-pilot": "8c06c80ab9bb", "dev-threshold": "55129b31bbb6"}
METHOD = Path("config/method-tess-0.toml")
SEED, INJ_SAMPLE = 20261222, 120


def cases(cache: Path) -> list[dict[str, Any]]:
    from ..records import RecordStore
    from ..records.sealed import SealedLedger

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    found: dict[tuple, str] = {}
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 8 or k[1] != "tess-0" or OPEN.get(k[2]) != k[4]:
            continue
        p = r.payload
        if p.get("match") != "strict" or p.get("signal") is None:
            continue
        if p["kind"] == "injected" and p["variant"] == "inj":
            kind = "inj"
        elif p["kind"] == "catalogue" and p["variant"] == "tess":
            kind = "eb" if str(p["train"]).startswith("eb") else str(p.get("toi_class"))
            if kind not in ("confirmed", "pc", "eb"):
                continue
        else:
            continue
        found.setdefault((k[2], int(p["tic"]), p["variant"], int(p["signal"])), kind)
    sig = {r.key: r.payload for r in store.records("Signal") if r.key.startswith("tess/tess-0/")}
    out = [{"sample": s, "tic": t, "variant": v, "signal": n, "kind": kind, "sig": sig[f"tess/tess-0/{t}/{v}/{n}"]}
           for (s, t, v, n), kind in sorted(found.items())]
    inj = [c for c in out if c["kind"] == "inj"]
    keep = set(map(id, random.Random(SEED).sample(inj, min(INJ_SAMPLE, len(inj)))))
    return [c for c in out if c["kind"] != "inj" or id(c) in keep]


def _fit(args):
    from ..phase3 import gaia as g3

    cache, c = args
    fit = g3.refine_signal(Path(cache), METHOD, c["tic"], c["variant"], c["sig"])
    return fit, g3.gate(fit)


def tic_rows(cache: Path) -> dict[int, dict]:
    rows = {}
    for p in sorted((cache / "catalogs").glob("tic-*.json")):
        rows |= {int(r["ID"]): r for r in json.loads(p.read_text())["data"]}
    return rows


def gaia_case(archive: g.Archive, renorm, row: dict, fit: dict, depth: float) -> dict[str, Any]:
    if not row or not row.get("GAIA"):
        return {"outcome": "unresolved", "why": "no Gaia DR2 id in the TIC row"}
    ident = g.resolve(archive, int(row["GAIA"]))
    if ident["dr4"] is None:
        return {"outcome": "unresolved", "why": ident["why"]}
    src = g.source(archive, ident["dr4"])
    gmag = float(src.get("phot_g_mean_mag") or "nan")
    if not math.isfinite(gmag):
        return {"outcome": "no usable coverage", "why": "no G magnitude", "dr4": ident["dr4"]}
    rows = archive.epoch_photometry(ident["dr4"])
    add = g.additional_error(renorm, gmag)
    vis = []
    for r in rows:
        try:
            f, e, t = float(r["g_flux"]), float(r["g_flux_error"]), float(r["g_obs_time"])
        except (TypeError, ValueError):
            continue
        # the measured error is tested before the added one is combined with it: the sum would hide a zero or negative one
        if all(map(math.isfinite, (t, f, e, add))) and f > 0 and e > 0:
            vis.append((r, f, math.hypot(e, add), t))
    if not vis:
        return {"outcome": "no usable coverage", "why": "no epoch photometry", "gmag": gmag, "dr4": ident["dr4"]}
    med = statistics.median(e / f for _, f, e, _ in vis)
    good = [{"t": g.gaia_to_btjd(t), "flux": f, "err": e} for r, f, e, t in vis if j.visit_ok(r, e / f, med)]
    nb = g.neighbours(archive, float(src["ra"]), float(src["dec"]), j.NEIGHBOUR_ARCSEC)
    fl = [10 ** (-0.4 * float(n["phot_g_mean_mag"])) for n in nb if n["phot_g_mean_mag"]]
    me = 10 ** (-0.4 * gmag)
    total = sum(fl) or me
    fractions = [10 ** (-0.4 * float(n["phot_g_mean_mag"])) / total for n in nb
                 if n["phot_g_mean_mag"] and int(n["source_id"]) != ident["dr4"]]
    res = j.judge(fit, good, depth, fractions)
    return res | {"dr4": ident["dr4"], "gmag": gmag, "raw_visits": len(rows), "kept_visits": len(good), "neighbours": len(fractions),
                  "known": {k: len(v) for k, v in g.known(archive, ident["dr4"]).items()}}


def run(cache: Path, workers: int | None = None) -> dict[str, Any]:
    from ..archive.fetch import client

    cs = cases(cache)
    cap = limits.max_workers()
    w = cap if workers is None else min(workers, cap)
    limits.pin()
    with ProcessPoolExecutor(max_workers=w, initializer=limits.worker_init) as pool:
        fits = list(pool.map(_fit, [(str(cache), c) for c in cs], chunksize=4))
    rows = tic_rows(cache)
    out_rows, counts = [], Counter()
    with client() as http:
        import httpx

        http.timeout = httpx.Timeout(180.0, connect=20.0)
        archive = g.Archive(cache, http)
        renorm = archive.renorm_table()
        for c, (fit, gate) in zip(cs, fits):
            depth = float(c["sig"].get("depth_ppm") or 0) / 1e6
            for shifted in ((False, True) if c["kind"] in ("confirmed", "pc", "eb") else (False,)):
                kind = "shifted" if shifted else c["kind"]
                if gate["outcome"] != "passes":
                    res = {"outcome": gate["outcome"]}
                else:
                    f = dict(fit) | ({"t0": fit["t0"] + fit["period"] / 2} if shifted else {})
                    try:
                        res = gaia_case(archive, renorm, rows.get(c["tic"]), f, depth)
                    except Exception as e:  # recorded, counted, never dropped
                        res = {"outcome": "error", "why": repr(e)[:200]}
                counts[(kind, res["outcome"])] += 1
                out_rows.append({k: c[k] for k in ("sample", "tic", "variant", "signal")} | {"kind": kind} | res)
    p = cache / "phase4" / "dev-rows.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(r) + "\n" for r in out_rows))
    by = {}
    for (k, o), n in sorted(counts.items()):
        by.setdefault(k, {})[o] = n
    return {"cases": len(cs), "archive_calls": archive.calls, "counts": by,
            "constants": {k: getattr(j, k) for k in ("MIN_CCD", "MAX_ERR_RATIO", "TOLERANCE", "K", "INGRESS",
                                                     "OUT_MARGIN", "SENS_MIN", "DETECT", "NEIGHBOUR_ARCSEC")}}
