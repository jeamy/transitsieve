"""Records what a method version cost on a sample, once every star of it is analysed (implementation plan T2).

Sums the CPU seconds of the method's `StarAnalysis` records (their provenance) and writes one `MethodCost` record
under `<method>/<sample>`: per variant and over all, the count, the sum, the median and the maximum, and the search's
share; the wall time and workers of the run are given on the command line from the analyse log's last line. The
`MethodVersion` record itself stays as written (its payload is the method; a second payload would conflict).

    uv run python scripts/method-cost.py kepler-1 sample-40 --wall-s 10398.5 --workers 15
"""

import argparse
import platform
import statistics
from collections import defaultdict
from pathlib import Path

from transitsieve.records import RecordStore

ap = argparse.ArgumentParser()
ap.add_argument("method")
ap.add_argument("sample")
ap.add_argument("--wall-s", type=float, required=True)
ap.add_argument("--workers", type=int, required=True)
ap.add_argument("--cache", type=Path, default=Path("cache"))
a = ap.parse_args()
store = RecordStore(a.cache / "records")
tasks = {(s["kic"], v) for s in store.get("Sample", a.sample).payload["stars"]
         for v in ["dr25"] + [p for p in s["products"] if p.startswith("inj")]}
by = defaultdict(list)
for r in store.records("StarAnalysis"):
    m, kic, variant = r.key.split("/")
    if m == a.method and (int(kic), variant) in tasks:
        by[variant].append((r.provenance["cpu_s"], r.provenance["search_cpu_s"], r.payload["points"]))
missing = len(tasks) - sum(len(v) for v in by.values())
if missing:
    raise SystemExit(f"{missing} of {len(tasks)} tasks have no StarAnalysis under {a.method}")


def summary(rows):
    cpu = [c for c, _, _ in rows]
    return {"tasks": len(rows), "cpu_s": round(sum(cpu), 1), "median_s": round(statistics.median(cpu), 1),
            "max_s": round(max(cpu), 1), "search_share": round(sum(s for _, s, _ in rows) / sum(cpu), 3),
            "median_points": int(statistics.median(p for _, _, p in rows))}


payload = {"method": a.method, "sample": a.sample, "all": summary([x for v in by.values() for x in v]),
           "by_variant": {v: summary(rows) for v, rows in sorted(by.items())},
           "run": {"wall_s": a.wall_s, "workers": a.workers, "host": platform.node(), "cores_per_task": 1}}
print(store.put("MethodCost", f"{a.method}/{a.sample}", payload), payload)
