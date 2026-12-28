#!/usr/bin/env python3
"""Phase 5, step 2: chooses arm A+'s rule on the open tess-4 signals (docs/phase5-plan-simplified-2026-12-26.md).

Fixed before any tess-4 signal was scored:
- the family (`family`): 432 rules of `arms/a_plus.py`, each limit off or at one of two or three values;
- the data: the development split of tess/dev-pilot and the threshold split of tess/dev-threshold, reserves and
  controls left out. The ledger is read whole and filtered here; rows of other samples are dropped unread;
- the mix: a share of injected stars, the others natural: free field stars with catalogued eclipsing binaries and TOIs
  at their share of the unused stock (results/phase5-stock-2026-12-26.json);
- the score: the mean number of strictly matched injections in the first 20, over `--draws` batches of whole stars, at
  least 140 signals each. The highest mean wins; a tie goes to fewer limits, then to the first in the family's order.

Arm B is not read. Also reported: the choice made on one half of the stars and scored on the other, which shows how
much of the winner's score is fitted, and how full the first 20 places are. Aggregates only.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

from transitsieve.arms import a_plus
from transitsieve.blinding.run import diagnostics_of
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

METHOD = "tess-4"
OPEN = {"tess/dev-pilot": "development", "tess/dev-threshold": "threshold"}
STOCK = Path("results/phase5-stock-2026-12-26.json")
OFF = None
REUSED: dict[int, int] = {}  # stars drawn from -> times a pool was used up within a batch


def family() -> list[dict]:
    grid = itertools.product(("sde", "snr"), (OFF, 5.0, 3.0), (OFF, 5.0, 3.0), (OFF, 10.0, 5.0, 3.0), (OFF, 0.7, 0.8),
                             (OFF, 25000.0))
    names = ("odd_even_sigma_max", "secondary_sigma_max", "centroid_sigma_max", "crowdsap_min", "depth_ppm_max")
    return [{"name": "A+", "order": o, "limits": {n: v for n, v in zip(names, lim) if v is not OFF}} for o, *lim in grid]


def load(cache: Path) -> tuple[dict[int, str], dict[int, list[dict]]]:
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    member = {}
    for r in sealed.records("SplitAssignment"):
        sample, tic = r.key.rsplit("/", 1)
        if OPEN.get(sample) == r.payload["split"]:
            member[int(tic)] = sample
    stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
               if member.get(int(r.key.rsplit("/", 1)[1])) == r.key.rsplit("/", 1)[0]}
    analysed = {int(r.key.split("/")[2]) for r in store.records("StarAnalysis") if r.key.startswith(f"tess/{METHOD}/")}
    lost = [t for t, s in stratum.items() if s in ("inj", "field", "eb", "toi") and t not in analysed]
    if len(lost) > 5:  # an injection host without an eligible injection has no analysis
        raise SystemExit(f"{len(lost)} open stars are not analysed with {METHOD}")
    true = set()
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if k[0] == "tess" and k[1] == METHOD and OPEN.get(f"tess/{k[2]}") == k[3]:
            p = r.payload
            if p.get("match") == "strict" and p.get("kind") == "injected" and p.get("variant") == "inj":
                true.add((int(p["tic"]), "inj", int(p["signal"])))
    if not all(any(member[t] == s for t, *_ in true) for s in OPEN):
        raise SystemExit("an open sample has no evaluation rows")
    signals: dict[int, list[dict]] = {t: [] for t in stratum}
    for r in store.records("Signal"):
        k = r.key.split("/")
        if k[0] == "tess" and k[1] == METHOD and int(k[2]) in stratum and k[3] in ("tess", "inj"):
            t, n = int(k[2]), int(k[4])
            pid = hashlib.sha256(f"{t}/{n}".encode()).hexdigest()[:12]
            signals[t].append({"score": {"pid": pid, "sde": r.payload["sde"], "snr": r.payload.get("snr")},
                               "diag": diagnostics_of(pid, r.payload), "true": (t, k[3], n) in true})
    return stratum, signals


def batches(rng, stratum, signals, share, draws, stars, weights):
    """Lists of signal indices per batch. A star comes again within a batch only after its pool is used up."""
    pools = {s: [t for t in stars if stratum[t] == s] for s in ("inj", *weights)}
    names = list(weights)
    probs = np.array([weights[n] for n in names]) / sum(weights.values())
    out = []
    for _ in range(draws):
        order = {s: iter(rng.permutation(p)) for s, p in pools.items()}
        got: list[int] = []
        while len(got) < 140:
            s = "inj" if rng.random() < share else names[int(rng.choice(len(names), p=probs))]
            t = next(order[s], None)
            if t is None:  # the pool is used up (it happens on half the stars): its stars come again
                REUSED[len(stars)] = REUSED.get(len(stars), 0) + 1
                order[s] = iter(rng.permutation(pools[s]))
                t = next(order[s])
            got += signals[int(t)]
        out.append(np.array(got))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ap.add_argument("--share", type=float, default=0.20)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=20261226)
    a = ap.parse_args()
    stratum, by_star = load(a.cache)
    flat, index = [], {}
    for t, sigs in by_star.items():
        index[t] = list(range(len(flat), len(flat) + len(sigs)))
        flat += sigs
    rules = family()
    n = len(flat)
    rank = np.empty((len(rules), n), int)  # a rule's order over all signals: a batch's order is its restriction
    for i, rule in enumerate(rules):
        order = sorted(range(n), key=lambda j: a_plus.order_key(flat[j]["score"], flat[j]["diag"], rule))
        rank[i, order] = np.arange(n)
    true = np.array([s["true"] for s in flat])
    s = json.loads(STOCK.read_text())["stock"]["at least 3 sectors, either year"]
    weights = {"eb": s["catalogued eclipsing binary"], "toi": s["other TOI or planet host"]}
    weights["field"] = s["unused"] - sum(weights.values())

    def score(drawn) -> np.ndarray:
        out = np.empty((len(rules), len(drawn)))
        for j, b in enumerate(drawn):
            top = np.argpartition(rank[:, b], 19, axis=1)[:, :20]
            out[:, j] = true[b][top].sum(axis=1)
        return out

    def best(m) -> int:
        return min(range(len(rules)), key=lambda i: (-round(float(m[i]), 9), len(rules[i]["limits"]), i))

    stars = sorted(stratum)
    rng = np.random.default_rng(a.seed)
    drawn = batches(rng, stratum, index, a.share, a.draws, stars, weights)
    y = score(drawn)
    m = y.mean(axis=1)
    win = best(m)
    halves = []
    for _ in range(10):
        p = [int(t) for t in rng.permutation(stars)]
        for one, two in ((p[::2], p[1::2]), (p[1::2], p[::2])):
            i = best(score(batches(rng, stratum, index, a.share, 200, one, weights)).mean(axis=1))
            other = score(batches(rng, stratum, index, a.share, 200, two, weights)).mean(axis=1)
            halves.append((float(other[i]), float(other[0]), float(other.max())))
    h = np.array(halves).mean(axis=0)
    top = sorted(range(len(rules)), key=lambda i: -m[i])[:10]
    out = {"method": METHOD, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "share_injected": a.share, "draws": a.draws, "seed": a.seed, "rules": len(rules), "natural_mix": weights,
           "stars": {k: sum(v == k for v in stratum.values()) for k in ("inj", *weights)}, "signals": n,
           "true_signals": int(true.sum()),
           "batch": {"signals": float(np.mean([len(b) for b in drawn])), "true": float(np.mean([true[b].sum() for b in drawn]))},
           "arm_a": float(m[0]), "chosen": rules[win], "chosen_top20": float(m[win]),
           "chosen_top20_p05_p95": [float(v) for v in np.percentile(y[win], [5, 95])],
           "batches_with_19_or_20": float((y[win] >= 19).mean()),
           "half_split": {"chosen_on_the_other_half": float(h[0]), "arm_a": float(h[1]), "best_in_hindsight": float(h[2])},
           "pools_used_up": {"all_stars": REUSED.get(len(stars), 0),
                             "half_the_stars": sum(v for k, v in REUSED.items() if k != len(stars))},
           "next_best": [{"rule": rules[i], "top20": float(m[i])} for i in top]}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
