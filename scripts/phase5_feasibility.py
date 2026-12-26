#!/usr/bin/env python3
"""Feasibility simulation for Phase 5, using aggregate pilot rates only.

This is planning code, not an evaluator. It never reads sealed rows. It models the proposed
large fixed draw, natural candidate/null attrition, ranked batches, model calls, Gaia requests,
and rough CPU/download/cost requirements. Replace the aggregate assumptions with open development
measurements before signing a preregistration.

Example:
  uv run python scripts/phase5_feasibility.py --stars 17500 --sims 20000 --seed 20261226
"""
from __future__ import annotations

import argparse, hashlib, json, math, random
from pathlib import Path


def binom(rng: random.Random, n: int, p: float) -> int:
    return sum(rng.random() < p for _ in range(n))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stars", type=int, default=17500)
    ap.add_argument("--sims", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--batch-signals", type=int, default=140)
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--calls-per-batch", type=int, default=8)
    ap.add_argument("--model-usd-per-batch", type=float, default=1.67)
    ap.add_argument("--cpu-seconds-per-star-per-method", type=float, default=6.0)
    ap.add_argument("--download-mb-per-star", type=float, default=6.8)
    ap.add_argument("--candidate-rate", type=float, default=14 / 1574,
                    help="selected natural tess-4 candidates per star, Phase 3 aggregate")
    ap.add_argument("--null-rate", type=float, default=143 / 1574,
                    help="selected natural null signals per star, Phase 3 aggregate")
    ap.add_argument("--candidate-coverage", type=float, default=4 / 14,
                    help="judged candidate fraction, Phase 4 aggregate")
    ap.add_argument("--null-coverage", type=float, default=33 / 143,
                    help="judged null fraction, Phase 4 aggregate")
    ap.add_argument("--signal-rate", type=float, default=840 / 1574,
                    help="all ranked signals per star, Phase 3 aggregate")
    ap.add_argument("--union-factor", type=float, default=1.8,
                    help="distinct union top-20 cases relative to one arm's top 20")
    a = ap.parse_args()
    if min(a.stars, a.sims, a.batch_signals, a.top) <= 0:
        ap.error("stars, sims, batch-signals and top must be positive")
    rng = random.Random(a.seed)
    candidate_judged, null_judged, batches, model_cost, gaia_cases = [], [], [], [], []
    meets = 0
    for _ in range(a.sims):
        selected_candidates = binom(rng, a.stars, a.candidate_rate)
        selected_nulls = binom(rng, a.stars, a.null_rate)
        jc = binom(rng, selected_candidates, a.candidate_coverage)
        jn = binom(rng, selected_nulls, a.null_coverage)
        signals = max(0, round(a.stars * a.signal_rate))
        nb = signals // a.batch_signals
        union = round(nb * a.top * a.union_factor)
        candidate_judged.append(jc); null_judged.append(jn); batches.append(nb)
        gaia_cases.append(union)
        model_cost.append(nb * a.model_usd_per_batch)
        meets += jc >= 40 and jn >= 200
    # Fixed-run resource estimates (not probability distributions).
    stars = a.stars
    signals = round(stars * a.signal_rate)
    nb = signals // a.batch_signals
    union = round(nb * a.top * a.union_factor)
    out = {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": a.seed, "sims": a.sims, "stars": stars,
        "assumptions": {"candidate_rate": a.candidate_rate, "null_rate": a.null_rate,
                        "candidate_coverage": a.candidate_coverage, "null_coverage": a.null_coverage,
                        "signal_rate": a.signal_rate, "union_factor": a.union_factor},
        "targets": {"judged_candidates": 40, "judged_nulls": 200},
        "simulation": {
            "probability_both_targets": round(meets / a.sims, 4),
            "judged_candidates_mean": round(sum(candidate_judged) / a.sims, 2),
            "judged_candidates_p05_p95": [sorted(candidate_judged)[int(a.sims*.05)], sorted(candidate_judged)[int(a.sims*.95)]],
            "judged_nulls_mean": round(sum(null_judged) / a.sims, 2),
            "judged_nulls_p05_p95": [sorted(null_judged)[int(a.sims*.05)], sorted(null_judged)[int(a.sims*.95)]],
            "batches": {"mean": round(sum(batches) / a.sims, 2), "fixed": nb},
            "model_usd": {"mean": round(sum(model_cost) / a.sims, 2), "fixed": round(nb * a.model_usd_per_batch, 2)},
            "gaia_union_cases": {"mean": round(sum(gaia_cases) / a.sims, 2), "fixed": union},
        },
        "fixed_run_resources": {
            "ranked_signals": signals,
            "tess_methods": 2,
            "cpu_hours_two_methods": round(stars * a.cpu_seconds_per_star_per_method * 2 / 3600, 1),
            "download_gb": round(stars * a.download_mb_per_star / 1024, 1),
            "model_calls": nb * a.calls_per_batch,
            "model_usd": round(nb * a.model_usd_per_batch, 2),
            "gaia_cases": union,
            "warning": "aggregate planning assumptions; not a signed budget or power result",
        },
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
