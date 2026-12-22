"""The reachability probe of Phase 4 (pilot plan, "Phase 4 — Ask a specific question of Gaia DR4"): before any
candidate is queried, the DR4 TAP service and its epoch photometry are tried on one public transiting host, and the
schema the analysis will be built against is recorded.

    uv run python scripts/gaia_dr4_probe.py [--out phase4/probe/2026-12-22.json]

What it does, with public data only (no star of transitsieve's samples):
1. lists the TAP service's tables and records the DR4 tables and columns Phase 4 needs: `gaiadr4.gaia_source`,
   `gaiadr4.dr3_neighbourhood`, `gaiadr4.gaia_exoplanet_candidates`, `gaiadr4.vari_planetary_transit`, and
   `gaiadr3.dr2_neighbourhood` (the TIC carries Gaia DR2 ids);
2. finds HD 209458 in `gaiadr4.gaia_source` by a cone around its position;
3. fetches its DR4 epoch photometry from the data server (`RETRIEVAL_TYPE=EPOCH_PHOTOMETRY`, CSV) and records the
   columns and the time span;
4. takes HD 209458 b's ephemeris from the NASA Exoplanet Archive (`pscomppars`), converts the Gaia times
   (BJD_TCB - 2455197.5) to BJD_TDB, and lists the visits that fall into a transit, against the robust scatter out
   of transit.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import statistics
from datetime import datetime, timezone
from pathlib import Path

from transitsieve.archive.fetch import client

TAP = "https://gea.esac.esa.int/tap-server/tap"
DATA = "https://gea.esac.esa.int/data-server/data"
EXO = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
HOST, RA, DEC = "HD 209458", 330.79489, 18.88432
NEED = {"gaiadr4.gaia_source": ["source_id", "ra", "dec", "ref_epoch", "pmra", "pmdec", "phot_g_mean_mag", "phot_g_n_obs"],
        "gaiadr4.dr3_neighbourhood": ["source_id", "dr3_source_id", "angular_distance", "probable_match"],
        "gaiadr3.dr2_neighbourhood": ["dr2_source_id", "dr3_source_id", "angular_distance"],
        "gaiadr4.gaia_exoplanet_candidates": ["source_id", "gaia_candidate_id", "known_system"],
        "gaiadr4.vari_planetary_transit": ["source_id"]}
GAIA_T0 = 2455197.5  # Gaia's time: BJD in TCB minus this (DR4 documentation, epoch photometry)
L_B = 1.550519768e-8  # TCB - TDB rate (IAU 2006 Resolution B3)
T_TDB0 = 2443144.5003725  # JD (TCB and TDB) at which they coincide by definition


def tcb_to_tdb(jd_tcb: float) -> float:
    return jd_tcb - L_B * (jd_tcb - T_TDB0)


def adql(c, q: str, url: str = TAP + "/sync") -> list[dict]:
    r = c.post(url, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q})
    r.raise_for_status()
    return list(csv.DictReader(io.StringIO(r.text)))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("phase4/probe/2026-12-22.json"))
    a = ap.parse_args()
    out: dict = {"when": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tap": TAP, "data": DATA}
    with client() as c:
        c.timeout = __import__("httpx").Timeout(180.0, connect=20.0)
        r = c.get(TAP + "/tables")
        r.raise_for_status()
        x = r.text
        out["tables_sha256"] = hashlib.sha256(r.content).hexdigest()
        out["dr4_tables"] = len(set(re.findall(r"<name>(gaiadr4\.[^<]+)</name>", x)))
        cols = {}
        for t, want in NEED.items():
            i = x.find(f"<name>{t}</name>")
            seg = x[i:x.find("</table>", i)] if i >= 0 else ""
            have = re.findall(r"<column[^>]*>\s*<name>([^<]+)</name>", seg)
            cols[t] = {"present": i >= 0, "columns": len(have), "missing": [w for w in want if w not in have]}
        out["schema"] = cols
        src = adql(c, f"SELECT source_id, ra, dec, ref_epoch, phot_g_mean_mag, phot_g_n_obs, DISTANCE(POINT(ra,dec), "
                      f"POINT({RA},{DEC})) AS d FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec), "
                      f"CIRCLE({RA},{DEC},0.005)) ORDER BY d")
        out["cone"] = src
        sid = src[0]["source_id"]
        r = c.get(DATA, params={"ID": f"Gaia DR4 {sid}", "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY", "FORMAT": "csv",
                                "RELEASE": "Gaia DR4"})
        r.raise_for_status()
        rows = list(csv.DictReader(io.StringIO(r.text)))
        out["epoch_photometry"] = {"source_id": sid, "rows": len(rows), "columns": list(rows[0].keys()),
                                   "sha256": hashlib.sha256(r.content).hexdigest()}
        pl = adql(c, "SELECT pl_name, pl_orbper, pl_tranmid, pl_trandur, pl_trandep, pl_tranmid_reflink "
                     "FROM pscomppars WHERE pl_name = 'HD 209458 b'", EXO)[0]
    P, T0, D = float(pl["pl_orbper"]), float(pl["pl_tranmid"]), float(pl["pl_trandur"]) / 24
    out["ephemeris"] = pl
    g = [r for r in rows if r["g_obs_time"] and r["g_flux"]]
    t = [float(r["g_obs_time"]) for r in g]
    out["epoch_photometry"]["g_time_span"] = [min(t), max(t)]
    med = statistics.median(float(r["g_flux"]) for r in g)
    vis = []
    for r in g:
        tt = tcb_to_tdb(float(r["g_obs_time"]) + GAIA_T0)
        h = (((tt - T0) / P + 0.5) % 1 - 0.5) * P * 24
        vis.append({"phase_h": round(h, 3), "rel": float(r["g_flux"]) / med - 1, "err": float(r["g_flux_error"]) / med,
                    "g_n_obs": int(r["g_n_obs"])})
    outside = [v["rel"] for v in vis if abs(v["phase_h"]) > D * 24]
    mad = 1.4826 * statistics.median(abs(x) for x in outside)
    inside = [v for v in vis if abs(v["phase_h"]) < 0.5 * D * 24]
    out["fold"] = {"visits": len(vis), "outside": len(outside), "robust_scatter": mad,
                   "in_transit": [v | {"sigma": v["rel"] / mad} for v in inside],
                   "outside_beyond_5_sigma": [v for v in vis if abs(v["phase_h"]) > D * 24 and abs(v["rel"]) > 5 * mad]}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"dr4_tables": out["dr4_tables"], "schema_missing": {k: v["missing"] for k, v in cols.items()},
                      "visits": len(vis), "robust_scatter": round(mad, 5),
                      "in_transit": [(v["phase_h"], round(v["rel"], 4), round(v["rel"] / mad, 1)) for v in inside],
                      "ephemeris": [P, T0, D * 24, pl["pl_tranmid_reflink"][:80]]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
