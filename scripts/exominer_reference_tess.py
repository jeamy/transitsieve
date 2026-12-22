"""ExoMiner++ v1.0.0 beside the shortlists of Phase 3's evaluation batches (preregistration, "Measures of the search": a
second reference, not ground truth). Descriptive: the match was not preregistered.

Run from the repository root: `.venv/bin/python scripts/exominer_reference_tess.py [--cache cache-tess]`.

For every signal in the first 20 of arm A or B on a star's own curve (`tess`; injected curves have no TCE), the ExoMiner++
TCEs of the same star with the same period to 0.5 % (any sector run, sectors 1-67); its score is the highest of them.
Counted: no such TCE, a score below 0.5, at or above 0.5. Aggregates only: no star or pseudonym.
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from transitsieve.phase3.eval_batches import names
from transitsieve.phase3.withheld import shortlist
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

FILES = (("labeled", "target_id", "tce_period", "score"),  # the two files name their columns differently
         ("unk", "TIC ID", "Orbital Period [day]", "ExoMiner Score"))
TEMPLATE, TOLERANCE, FLOOR = "b4421eecc379", 0.005, 0.5


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    cache = ap.parse_args().cache
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    tces: dict[int, list[tuple[float, float]]] = defaultdict(list)
    for f, tic_c, period_c, score_c in FILES:
        with (cache / "catalogs" / f"exominer-1.0.0-{f}.csv").open(newline="") as h:
            for r in csv.DictReader(h):
                try:
                    tces[int(r[tic_c])].append((float(r[period_c]), float(r[score_c])))
                except ValueError:  # a TCE without a period or score
                    continue
    signals = {r.key: r.payload["period"] for r in store.records("Signal") if r.key.startswith("tess/")}
    curve = {r.key: (int(r.payload["kic"]), str(r.payload["variant"])) for r in sealed.records("Pseudonym")}
    rank = {r.key: r.payload["order"] for r in store.records("Ranking")}
    out = {}
    for m in ("tess-0", "tess-4"):
        n: dict[str, Counter] = {"A": Counter(), "B": Counter()}
        for b in names(m):
            for pid, arms in shortlist({a: rank[f"{a}/{m}/{b}/{TEMPLATE}"] for a in "AB"}).items():
                p, i = pid.rsplit("-", 1)
                tic, variant = curve[f"{b}/{p}"]
                if variant != "tess":
                    continue
                period = signals[f"tess/{m}/{tic}/{variant}/{i}"]
                scores = [s for q, s in tces.get(tic, []) if abs(q / period - 1) < TOLERANCE]
                k = "no TCE at this period" if not scores else "score >= 0.5" if max(scores) >= FLOOR else "score < 0.5"
                for a in arms:
                    n[a][k] += 1
        out[m] = {a: dict(sorted(c.items())) for a, c in n.items()}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
