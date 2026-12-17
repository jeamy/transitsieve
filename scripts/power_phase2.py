"""Power analysis of the Phase 2 comparison (pilot plan, Phase 2, "Eight batches and the statistics"; implementation
plan T9).

Run it from the repository root: `taskset -c 7 .venv/bin/python scripts/power_phase2.py [--sims N] [--seed S]`.

What it simulates, on the **open** splits only (threshold and development of `phase1`, kepler-5, evaluator
3b2e054370fe), never on the sealed or reserve split:

- the signals kepler-5 found (`Signal`), each with its SDE and SNR and a reference label: positive when it is the strict
  match of an INJ1 train or of a catalogue train on a star of the confirmed stratum (the pilot plan's "adjudicated
  reference positives": INJ1 plus confirmed planets);
- eight batches drawn by star without replacement until each holds `--batch-signals` signals (the sealed split's
  mean, 1,171 signals on 554 stars over eight batches);
- arm A exactly as `arms/a.py` ranks (SDE, then SNR, then a random tie-break for the pseudonym), its top 20;
- arm B as arm A changed by two parameters: each positive outside A's top 20 enters B's top 20 with probability
  `gain`, each positive inside leaves it with probability `loss`; the places are filled and freed from A's negatives
  in A's order;
- the gated decision of the pilot plan: an exact one-sided McNemar test and the exact 2^8 batch-swap permutation test,
  both p < 0.05, a net gain of at least `--min-gain` positives over the eight batches, and no batch in which B places
  3 or more fewer.

It prints aggregates only: the counts it rests on, the assumed density, and the power for each `gain` and `loss`. No
star, signal or pseudonym leaves it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from transitsieve.analysis.run import CONTROL_VARIANTS
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

METHOD, EVALUATOR, SAMPLE = "kepler-5", "3b2e054370fe", "phase1"
OPEN = ("threshold", "development")
TOP, BATCHES = 20, 8


def labelled_signals(cache: Path) -> list[tuple[int, float, float, bool]]:
    """(star, sde, snr, positive) of every non-control signal of kepler-5 on the open splits."""
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    split = {int(r.key.split("/")[1]): r.payload["split"] for r in sealed.records("SplitAssignment")
             if r.key.startswith(SAMPLE + "/")}
    stratum = {int(r.key.split("/")[1]): r.payload.get("stratum") for r in sealed.records("SampleLabel")
               if r.key.startswith(SAMPLE + "/")}
    positive: set[tuple[int, str, int]] = set()
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 7 or k[0] != METHOD or k[1] != SAMPLE or k[2] not in OPEN or k[3] != EVALUATOR:
            continue
        p = r.payload
        if p.get("match") != "strict" or p.get("signal") is None:
            continue
        inj1 = p.get("kind") == "injected" and p.get("variant") == "inj1"
        planet = p.get("kind") == "catalogue" and stratum.get(int(p["kic"])) == "confirmed"
        if inj1 or planet:
            positive.add((int(p["kic"]), str(p["variant"]), int(p["signal"])))
    out = []
    for r in store.records("Signal"):
        k = r.key.split("/")
        if len(k) != 4 or k[0] != METHOD:
            continue
        kic, variant, idx = int(k[1]), k[2], int(k[3])
        if split.get(kic) not in OPEN or variant in CONTROL_VARIANTS:
            continue
        sde, snr = r.payload.get("sde"), r.payload.get("snr")
        if not isinstance(sde, (int, float)) or not math.isfinite(sde):
            continue
        snr = snr if isinstance(snr, (int, float)) and math.isfinite(snr) else -math.inf
        out.append((kic, float(sde), float(snr), (kic, variant, idx) in positive))
    return out


def draw_batches(rng: np.random.Generator, by_star: dict[int, list[int]], per_batch: int) -> list[list[int]]:
    stars = list(by_star)
    rng.shuffle(stars)
    batches, cur, it = [], [], iter(stars)
    while len(batches) < BATCHES:
        cur += by_star[next(it)]
        if len(cur) >= per_batch:
            batches.append(cur)
            cur = []
    return batches


def mcnemar_p(b: int, c: int) -> float:
    """One-sided exact McNemar: P(X >= b) for X ~ Binomial(b + c, 1/2)."""
    n = b + c
    if n == 0:
        return 1.0
    return sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n


def permutation_p(d: np.ndarray) -> float:
    """Exact one-sided batch-swap test: the share of the 2^8 sign flips whose sum reaches the observed one."""
    signs = np.array([[1 if (m >> i) & 1 else -1 for i in range(BATCHES)] for m in range(2 ** BATCHES)])
    return float(np.mean(signs @ d >= d.sum()))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache"))
    ap.add_argument("--sims", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20261217)
    ap.add_argument("--batch-signals", type=int, default=146)
    ap.add_argument("--min-gain", type=int, default=8)
    a = ap.parse_args()

    sig = labelled_signals(a.cache)
    star = np.array([s[0] for s in sig])
    sde = np.array([s[1] for s in sig])
    snr = np.array([s[2] for s in sig])
    pos = np.array([s[3] for s in sig])
    by_star: dict[int, list[int]] = {}
    for i, k in enumerate(star):
        by_star.setdefault(int(k), []).append(i)

    rng = np.random.default_rng(a.seed)
    gains = [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]
    losses = [0.0, 0.05, 0.1]
    passed = {(g, l): 0 for g in gains for l in losses}
    net = {(g, l): 0.0 for g in gains for l in losses}
    a_yield, n_pos, outside = [], [], []
    for _ in range(a.sims):
        batches = draw_batches(rng, by_star, a.batch_signals)
        tops, rests = [], []
        for bt in batches:
            idx = np.array(bt)
            tie = rng.random(len(idx))
            order = idx[np.lexsort((tie, -snr[idx], -sde[idx]))]
            tops.append(order[:TOP])
            rests.append(order[TOP:])
            a_yield.append(int(pos[order[:TOP]].sum()))
            n_pos.append(int(pos[idx].sum()))
            outside.append(int(pos[order[TOP:]].sum()))
        u = [rng.random(len(bt)) for bt in batches]  # one draw per signal, shared by every gain and loss
        for g in gains:
            for l in losses:
                b = c = 0
                d = np.zeros(BATCHES)
                for j, (top, rest) in enumerate(zip(tops, rests)):
                    ut, ur = u[j][:TOP], u[j][TOP:]
                    dropped = int((pos[top] & (ut < l)).sum())
                    lifted = int((pos[rest] & (ur < g)).sum())
                    # B's top 20: A's top without the dropped positives, the lifted ones in, A's negatives out from the
                    # bottom; at most as many enter as places are freed (dropped positives and A's negatives)
                    lifted = min(lifted, dropped + int((~pos[top]).sum()))
                    b += lifted
                    c += dropped
                    d[j] = lifted - dropped
                ok = (mcnemar_p(b, c) < 0.05 and permutation_p(d) < 0.05 and d.sum() >= a.min_gain
                      and d.min() > -3)
                passed[(g, l)] += ok
                net[(g, l)] += d.sum()
    out = {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "method": METHOD, "evaluator": EVALUATOR, "splits": list(OPEN), "sims": a.sims, "seed": a.seed,
        "signals": len(sig), "positives": int(pos.sum()), "density": round(float(pos.mean()), 4),
        "batch_signals": a.batch_signals, "min_gain": a.min_gain,
        "per_batch": {"positives_mean": round(float(np.mean(n_pos)), 2),
                      "arm_a_top20_positives_mean": round(float(np.mean(a_yield)), 2),
                      "positives_outside_a_top20_mean": round(float(np.mean(outside)), 2)},
        "power": {f"gain={g} loss={l}": {"power": round(passed[(g, l)] / a.sims, 3),
                                         "net_gain_mean": round(net[(g, l)] / a.sims, 1)}
                  for g in gains for l in losses},
    }
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
