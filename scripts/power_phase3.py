"""Power analysis of the Phase 3 comparison (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, section 7
and P3.9): arm B against arm A on the evaluation field's eight batches, with Phase 2's tests, the net-gain gate set
anew on the TESS development field's density. Phase 2's script (`power_phase2.py`) is left as it was run.

Run it from the repository root: `taskset -c 7 .venv/bin/python scripts/power_phase3.py [--sims N] [--seed S]`.

What it simulates, on the **open** TESS development field only (tess-0, evaluator 8c06c80ab9bb: the pilot's
development split and the threshold split), never on the evaluation field:

- tess-0's signals on the `tess` and `inj` curves, each with its SDE and SNR and a reference label: positive when it is
  the strict match of an injected train (`inj`) or of a catalogue train on a star of the confirmed stratum (Phase 2's
  definition), injection-positive when the former; the stars of the arm B anchors are left out, as in the batches;
- eight batches drawn by star without replacement until each holds `--batch-signals` signals;
- arm A as `arms/a.py` ranks (SDE, then SNR, then a random tie-break), its top 20;
- arm B as arm A changed by two parameters: each positive outside A's top 20 enters B's top 20 with probability
  `gain`, each positive inside leaves it with probability `loss` (Phase 2's model);
- the gated decision: one-sided exact McNemar and the exact 2^8 batch-swap test, both p < 0.05, a net gain of at least
  `min_gain`, no batch with B 3 or more below A; and Phase 3's added gate (section 7): no batch in which B places 3 or
  more fewer injection positives than A. Pooled and injection-only measures are both simulated.

It also reports the development point: the gain and loss the eight development batches measured
(`scripts/arm_b_dev_yield_tess.py`). Aggregates only: no star, signal or pseudonym.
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

METHOD, EVALUATOR = "tess-0", "8c06c80ab9bb"
OPEN = (("dev-pilot", "development"), ("dev-threshold", "threshold"))
ANCHOR_BATCH = "anchors-t0"
TOP, BATCHES = 20, 8


def labelled_signals(cache: Path) -> list[tuple[int, float, float, bool, bool]]:
    """(star, sde, snr, positive, injection-positive) of every non-control tess-0 signal of the open splits."""
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    members = {int(r.key.rsplit("/", 1)[1]) for r in sealed.records("SplitAssignment")
               for sample, split in OPEN if r.key.startswith(f"tess/{sample}/") and r.payload["split"] == split}
    anchors = {int(r.payload["kic"]) for r in sealed.records("Pseudonym") if r.key.startswith(ANCHOR_BATCH + "/")}
    positive: dict[tuple[int, str, int], bool] = {}
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 8 or k[1] != METHOD or (k[2], k[3]) not in OPEN or k[4] != EVALUATOR:
            continue
        p = r.payload
        if p.get("match") != "strict" or p.get("signal") is None:
            continue
        inj = p.get("kind") == "injected" and p.get("variant") == "inj"
        planet = p.get("kind") == "catalogue" and p.get("stratum") == "confirmed"
        if inj or planet:
            positive[(int(p["tic"]), str(p["variant"]), int(p["signal"]))] = inj
    out = []
    for r in store.records("Signal"):
        k = r.key.split("/")
        if len(k) != 5 or k[0] != "tess" or k[1] != METHOD:
            continue
        tic, variant, idx = int(k[2]), k[3], int(k[4])
        if tic not in members or tic in anchors or variant in CONTROL_VARIANTS:
            continue
        sde, snr = r.payload.get("sde"), r.payload.get("snr")
        if not isinstance(sde, (int, float)) or not math.isfinite(sde):
            continue
        snr = snr if isinstance(snr, (int, float)) and math.isfinite(snr) else -math.inf
        key = (tic, variant, idx)
        out.append((tic, float(sde), float(snr), key in positive, positive.get(key, False)))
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
    n = b + c
    if n == 0:
        return 1.0
    return sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n


SIGNS = np.array([[1 if (m >> i) & 1 else -1 for i in range(BATCHES)] for m in range(2 ** BATCHES)])


def permutation_p(d: np.ndarray) -> float:
    return float(np.mean(SIGNS @ d >= d.sum()))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ap.add_argument("--sims", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20261220)
    ap.add_argument("--batch-signals", type=int, default=140)
    ap.add_argument("--min-gain", type=int, action="append", help="default: 8, 16, 24, 32")
    ap.add_argument("--dev", type=Path, default=Path("cache-tess/logs/arm-yield-t3dev-1-8.json"),
                    help="the development batches' yield (arm_b_dev_yield_tess.py) for the development point")
    a = ap.parse_args()
    gates = a.min_gain or [8, 16, 24, 32]

    sig = labelled_signals(a.cache)
    star = np.array([s[0] for s in sig])
    sde = np.array([s[1] for s in sig])
    snr = np.array([s[2] for s in sig])
    pos = np.array([s[3] for s in sig])
    inj = np.array([s[4] for s in sig])
    by_star: dict[int, list[int]] = {}
    for i, k in enumerate(star):
        by_star.setdefault(int(k), []).append(i)

    rng = np.random.default_rng(a.seed)
    gains = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]
    losses = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]
    keys = [(g, l, m) for g in gains for l in losses for m in gates]
    passed = {k: 0 for k in keys}
    passed_inj = {k: 0 for k in keys}
    net = {(g, l): 0.0 for g in gains for l in losses}
    net_inj = {(g, l): 0.0 for g in gains for l in losses}
    a_yield, n_pos = [], []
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
        u = [rng.random(len(bt)) for bt in batches]
        for g in gains:
            for l in losses:
                b = c = bi = ci = 0
                d = np.zeros(BATCHES)
                di = np.zeros(BATCHES)
                for j, (top, rest) in enumerate(zip(tops, rests)):
                    ut, ur = u[j][:TOP], u[j][TOP:]
                    drop = pos[top] & (ut < l)
                    lift = pos[rest] & (ur < g)
                    room = int(drop.sum()) + int((~pos[top]).sum())
                    if lift.sum() > room:  # at most as many enter as places are freed; the first in A's order enter
                        keep = np.flatnonzero(lift)[:room]
                        lift = np.zeros_like(lift)
                        lift[keep] = True
                    lifted, dropped = int(lift.sum()), int(drop.sum())
                    li, dr = int((lift & inj[rest]).sum()), int((drop & inj[top]).sum())
                    b, c, bi, ci = b + lifted, c + dropped, bi + li, ci + dr
                    d[j], di[j] = lifted - dropped, li - dr
                net[(g, l)] += d.sum()
                net_inj[(g, l)] += di.sum()
                p_ok = mcnemar_p(b, c) < 0.05 and permutation_p(d) < 0.05 and d.min() > -3 and di.min() > -3
                i_ok = mcnemar_p(bi, ci) < 0.05 and permutation_p(di) < 0.05 and di.min() > -3
                for m in gates:
                    passed[(g, l, m)] += p_ok and d.sum() >= m
                    passed_inj[(g, l, m)] += i_ok and di.sum() >= m
    dev = None
    if a.dev.exists():
        y = json.loads(a.dev.read_text())
        r, ri = y["b_against_a"], y["b_against_a_inj"]
        a_top = y["sum_top20"]["A"]
        total = sum(b["positives"] for b in y["batches"].values())
        dev = {"batches": len(y["batches"]), "positives": total, "a_top20": a_top, "b_top20": y["sum_top20"]["B"],
               "gain": round(r["b"] / (total - a_top), 3), "loss": round(r["c"] / a_top, 3),
               "net_gain": r["net_gain"], "net_gain_inj": ri["net_gain"]}
    out = {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "method": METHOD, "evaluator": EVALUATOR, "splits": [f"{s}/{p}" for s, p in OPEN], "sims": a.sims,
        "seed": a.seed, "signals": len(sig), "positives": int(pos.sum()), "injection_positives": int(inj.sum()),
        "density": round(float(pos.mean()), 4), "batch_signals": a.batch_signals,
        "per_batch": {"positives_mean": round(float(np.mean(n_pos)), 2),
                      "arm_a_top20_positives_mean": round(float(np.mean(a_yield)), 2)},
        "development_point": dev,
        "power": {f"gain={g} loss={l}": {"net_gain_mean": round(net[(g, l)] / a.sims, 1),
                                         "net_gain_inj_mean": round(net_inj[(g, l)] / a.sims, 1),
                                         **{f"pooled_min{m}": round(passed[(g, l, m)] / a.sims, 3) for m in gates},
                                         **{f"inj_min{m}": round(passed_inj[(g, l, m)] / a.sims, 3) for m in gates}}
                  for g in gains for l in losses},
    }
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
