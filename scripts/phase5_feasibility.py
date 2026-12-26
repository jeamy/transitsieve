#!/usr/bin/env python3
"""SUPERSEDED: its candidate and null rates per stratum were set by hand, not measured. Do not cite its results.

Feasibility simulation for Phase 5, using aggregate pilot rates only.

This is planning code, not an evaluator. It never reads sealed rows. It models the proposed
large fixed draw, natural candidate/null attrition, ranked batches, model calls, Gaia requests,
and rough CPU/download/cost requirements. Replace the aggregate assumptions with open development
measurements before signing a preregistration.

Example:
  uv run python scripts/phase5_feasibility.py --stars 17500 --sims 20000 --seed 20261226
"""
from __future__ import annotations

import argparse, hashlib, json, math
from pathlib import Path

import numpy as np

# Only the fractions are measured (open samples); the rates were set by hand. Replace with measured Phase-5 open-split estimates before signing.
STRATA = {
    "field": {"fraction": 666 / 1929, "candidate_rate": 0.010, "null_rate": 0.180},
    "eb": {"fraction": 222 / 1929, "candidate_rate": 0.005, "null_rate": 0.220},
    "confirmed": {"fraction": 51 / 1929, "candidate_rate": 0.080, "null_rate": 0.030},
    "toi": {"fraction": 102 / 1929, "candidate_rate": 0.050, "null_rate": 0.050},
    "inj": {"fraction": 666 / 1929, "candidate_rate": 0.0, "null_rate": 0.0},
    "inv": {"fraction": 110 / 1929, "candidate_rate": 0.0, "null_rate": 0.0},
    "scr": {"fraction": 112 / 1929, "candidate_rate": 0.0, "null_rate": 0.0},
}


def binom(rng: np.random.Generator, n: int, p: float) -> int:
    return int(rng.binomial(n, p))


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
    ap.add_argument("--strata-model", action="store_true", help="use the provisional open-data stratum model")
    ap.add_argument("--withheld-reproduction", type=float, default=0.70)
    ap.add_argument("--withheld-false-reproduction", type=float, default=0.05)
    ap.add_argument("--gaia-request-seconds", type=float, default=0.15)
    ap.add_argument("--gate-sims", type=int, default=10000)
    ap.add_argument("--b-vs-a-gain", type=float, default=4.5)
    ap.add_argument("--b-vs-ap-gain", type=float, default=2.0)
    ap.add_argument("--batch-gain-sd", type=float, default=3.0)
    ap.add_argument("--retry-rate", type=float, default=0.05)
    ap.add_argument("--provider-price-multiplier", type=float, default=1.0)
    a = ap.parse_args()
    if min(a.stars, a.sims, a.batch_signals, a.top) <= 0:
        ap.error("stars, sims, batch-signals and top must be positive")
    rng = np.random.default_rng(a.seed)
    candidate_judged, null_judged, batches, model_cost, gaia_cases = [], [], [], [], []
    reproduced, false_reproduced = [], []
    meets = 0
    for _ in range(a.sims):
        if a.strata_model:
            remaining, selected_candidates, selected_nulls = a.stars, 0, 0
            for i, spec in enumerate(STRATA.values()):
                n = remaining if i == len(STRATA) - 1 else binom(rng, remaining, spec["fraction"] / sum(s["fraction"] for s in list(STRATA.values())[i:]))
                remaining -= n
                selected_candidates += binom(rng, n, spec["candidate_rate"])
                selected_nulls += binom(rng, n, spec["null_rate"])
            # Natural strata omitted from the table (reserve) are intentionally not assigned signals.
            jc = binom(rng, selected_candidates, a.candidate_coverage)
            jn = binom(rng, selected_nulls, a.null_coverage)
        else:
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
        reproduced.append(binom(rng, selected_candidates, a.withheld_reproduction))
        false_reproduced.append(binom(rng, selected_nulls, a.withheld_false_reproduction))
        meets += jc >= 40 and jn >= 200
    # Fixed-run resource estimates (not probability distributions).
    stars = a.stars
    signals = round(stars * a.signal_rate)
    nb = signals // a.batch_signals
    union = round(nb * a.top * a.union_factor)
    def gate_power(mean_gain: float) -> float:
        passed = 0
        # Normal approximation to the one-sided paired-batch sign-flip gate. This is a
        # planning estimate; the signed run must use the exact frozen permutation rule.
        for _ in range(a.gate_sims):
            d = np.rint(rng.normal(mean_gain, a.batch_gain_sd, nb)).astype(int)
            total = int(d.sum())
            z = total / (a.batch_gain_sd * math.sqrt(nb)) if a.batch_gain_sd else 0.0
            p = 0.5 * math.erfc(z / math.sqrt(2))
            passed += p < 0.05 and total >= 8 and int(d.min()) > -3
        return round(passed / a.gate_sims, 4)

    gate_ba = gate_power(a.b_vs_a_gain)
    gate_bap = gate_power(a.b_vs_ap_gain)
    retry_calls = nb * a.calls_per_batch * (1 + a.retry_rate)
    out = {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": a.seed, "sims": a.sims, "stars": stars,
        "assumptions": {"candidate_rate": a.candidate_rate, "null_rate": a.null_rate,
                        "candidate_coverage": a.candidate_coverage, "null_coverage": a.null_coverage,
                        "signal_rate": a.signal_rate, "union_factor": a.union_factor,
                        "strata_model": a.strata_model, "strata": STRATA if a.strata_model else None,
                        "withheld_reproduction": a.withheld_reproduction,
                        "withheld_false_reproduction": a.withheld_false_reproduction},
        "targets": {"judged_candidates": 40, "judged_nulls": 200},
        "gate_power_approximation": {
            "b_vs_a": gate_ba, "b_vs_a_plus": gate_bap,
            "b_vs_a_gain_per_batch": a.b_vs_a_gain,
            "b_vs_a_plus_gain_per_batch": a.b_vs_ap_gain,
            "batch_gain_sd": a.batch_gain_sd,
            "note": "normal planning approximation; final analysis uses exact frozen batch permutation"
        },
        "provider_scenarios": {
            "retry_rate": a.retry_rate,
            "price_multiplier": a.provider_price_multiplier,
            "calls_without_retries": nb * a.calls_per_batch,
            "expected_calls_with_retries": round(retry_calls, 1),
            "expected_usd_with_retries": round(retry_calls / a.calls_per_batch * a.model_usd_per_batch * a.provider_price_multiplier, 2),
            "abort_if_model_changes": True,
        },
        "simulation": {
            "probability_both_targets": round(meets / a.sims, 4),
            "judged_candidates_mean": round(sum(candidate_judged) / a.sims, 2),
            "judged_candidates_p05_p95": [sorted(candidate_judged)[int(a.sims*.05)], sorted(candidate_judged)[int(a.sims*.95)]],
            "judged_nulls_mean": round(sum(null_judged) / a.sims, 2),
            "judged_nulls_p05_p95": [sorted(null_judged)[int(a.sims*.05)], sorted(null_judged)[int(a.sims*.95)]],
            "withheld": {"reproduced_mean": round(sum(reproduced) / a.sims, 2),
                          "false_reproduced_mean": round(sum(false_reproduced) / a.sims, 2)},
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
            "gaia_request_hours": round(union * a.gaia_request_seconds / 3600, 2),
            "a_plus_cpu_hours": round(stars * 0.02 / 3600, 2),
            "warning": "aggregate planning assumptions; not a signed budget or power result",
        },
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
