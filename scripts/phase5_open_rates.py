#!/usr/bin/env python3
"""Summarise only open TESS development/threshold data for Phase 5 planning.

Correction (26 December 2026): the script reads the whole ledger and filters it, and its star counts include the 194
reserve stars of the two open samples (995 + 934 against 895 + 840 without them). The output is an engineering calibration input, not a
scientific result: the open field is enriched and is not the Phase 5 natural population.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

OPEN = {"dev-pilot", "dev-threshold"}

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    sealed = SealedLedger(a.cache / "sealed")
    store = RecordStore(a.cache / "records")
    labels, split = {}, {}
    for r in sealed.records("SampleLabel"):
        k = r.key.split("/")
        if len(k) == 3 and k[1] in OPEN:
            labels[int(k[2])] = r.payload.get("stratum")
            split[int(k[2])] = k[1]
    result = {"source": "open development and threshold splits only", "stars": len(labels),
              "by_split": dict(Counter(split.values())), "by_stratum": dict(Counter(labels.values())),
              "methods": {}}
    for method in ("tess-0", "tess-4"):
        signal_count = Counter(); stars = defaultdict(set); rows = Counter()
        for r in store.records("Signal"):
            k = r.key.split("/")
            if len(k) != 5 or k[0] != "tess" or k[1] != method: continue
            tic = int(k[2])
            if tic not in labels: continue
            signal_count[split[tic]] += 1; stars[split[tic]].add(tic)
        for r in sealed.records("EvaluationRow"):
            k = r.key.split("/")
            if len(k) != 8 or k[1] != method or k[2] not in OPEN: continue
            p = r.payload
            if p.get("match") == "strict":
                rows[f'{k[2]}:{p.get("stratum")}:{p.get("kind")}'] += 1
        result["methods"][method] = {
            "signals_by_split": dict(signal_count),
            "stars_with_signals_by_split": {k: len(v) for k, v in stars.items()},
            "signals_per_star_by_split": {k: round(signal_count[k] / len(stars[k]), 4) for k in stars},
            "strict_matches_by_split_stratum_kind": dict(rows),
        }
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    text = json.dumps(result, indent=2) + "\n"
    if a.out: a.out.write_text(text)
    else: print(text, end="")
    return 0

if __name__ == "__main__": raise SystemExit(main())
