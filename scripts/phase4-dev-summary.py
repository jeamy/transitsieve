"""Counts of the Phase 4 development run (P4.2, open development field) from its local per-star rows; no star ids.

    .venv/bin/python scripts/phase4-dev-summary.py cache-tess/phase4/dev-rows.jsonl <code commit> > phase4/dev/<date>.json
"""

import json
import statistics
import sys
from collections import Counter

from transitsieve.phase4 import judge as j

rows = [json.loads(x) for x in open(sys.argv[1])]
judged = {"supporting dimming", "tension", "ambiguous", "ambiguous source"}
eb = {(r["sample"], r["tic"], r["variant"], r["signal"]) for r in rows if r["kind"] == "eb"}


def label(r):
    if r["kind"] != "shifted":
        return r["kind"]
    return "shifted, eclipsing binary" if (r["sample"], r["tic"], r["variant"], r["signal"]) in eb else "shifted, planet or candidate"


out = {}
for k in sorted({label(r) for r in rows}):
    rs = [r for r in rows if label(r) == k]
    z = [r["depth"] / r["depth_err"] for r in rs if "depth" in r]
    sup = [r for r in rs if r["outcome"] == "supporting dimming"]
    out[k] = {
        "cases": len(rs),
        "outcomes": dict(Counter(r["outcome"] for r in rs)),
        "judged": sum(r["outcome"] in judged for r in rs),
        "why_no_coverage": dict(Counter(r["why"] for r in rs if r["outcome"] == "no usable coverage")),
        "why_unresolved": dict(Counter(r["why"] for r in rs if r["outcome"] == "unresolved")),
        "supports_from_one_visit": sum(r["in"] == 1 for r in sup),
        "supports_median_depth_over_expected": round(statistics.median(r["depth"] / r["expected"] for r in sup), 2) if sup else None,
        "supports_min_error_scale": round(min(r["error_scale"] for r in sup), 1) if sup else None,
        "measured": len(z),
        "z_abs_at_least_3": sum(abs(x) >= 3 for x in z),
        "z_stdev": round(statistics.stdev(z), 2) if len(z) > 2 else None,
    }
print(json.dumps({"code_commit": sys.argv[2], "rows": len(rows), "by_kind": out,
                  "constants": {k: getattr(j, k) for k in ("MIN_CCD", "MAX_ERR_RATIO", "TOLERANCE", "K", "INGRESS",
                                                           "OUT_MARGIN", "SENS_MIN", "DETECT", "NEIGHBOUR_ARCSEC")}}, indent=1))
