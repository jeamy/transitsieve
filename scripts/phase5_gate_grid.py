#!/usr/bin/env python3
"""Open-planning grid for the paired-batch gate; no sealed data are read.

It quantifies how batch count, per-batch gain variation and the practical loss floor affect
power. The normal model is only a design aid; the signed Phase 5 analysis must use the exact
frozen batch permutation on observed integer yields.
"""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sims", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--gain", type=float, nargs="+", default=[2, 4, 6, 7])
    ap.add_argument("--batches", type=int, nargs="+", default=[60, 107, 150, 200])
    ap.add_argument("--sd", type=float, default=3.0)
    ap.add_argument("--loss-floor", type=int, nargs="+", default=[-3, -4, -5])
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    rows = []
    for n in a.batches:
        for g in a.gain:
            for floor in a.loss_floor:
                d = np.rint(rng.normal(g, a.sd, (a.sims, n))).astype(int)
                total = d.sum(axis=1)
                z = total / (a.sd * math.sqrt(n))
                p = 0.5 * np.vectorize(math.erfc)(z / math.sqrt(2))
                passed = (p < .05) & (total >= 8) & (d.min(axis=1) > floor)
                rows.append({"batches": n, "gain": g, "sd": a.sd, "loss_floor": floor,
                             "power": round(float(passed.mean()), 4)})
    out = {"script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "seed": a.seed, "sims": a.sims, "rows": rows,
           "note": "normal planning approximation; not a signed power result"}
    print(json.dumps(out, indent=2))

if __name__ == "__main__": raise SystemExit(main())
