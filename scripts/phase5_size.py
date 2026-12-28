#!/usr/bin/env python3
"""How many batches 30,000 stars fill. Signals per star by stratum come from tess-4 on Phase 3's evaluation field, whose
stars had a sector withheld and whose labels were opened on 22 December 2026. Each simulation resamples those stars
(so the rates' own uncertainty counts), draws Phase 5's composition and packs whole stars into batches of at least 140.
Prints sums only. Seed 20261227."""
import json
from collections import Counter
from pathlib import Path

import numpy as np

from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

C, SIMS, SEED, STARS, INJ = Path("cache-tess"), 2000, 20261227, 30_000, 2_100
store, sealed = RecordStore(C / "records"), SealedLedger(C / "sealed")
split = {r.key: r.payload["split"] for r in sealed.records("SplitAssignment") if r.key.startswith("tess/eval/")}
stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
           if split.get(r.key) == "sealed"}
count = Counter(int(r.key.split("/")[2]) for r in store.records("Signal")
                if r.key.startswith("tess/tess-4/") and r.key.split("/")[3] in ("tess", "inj"))
per = {s: np.array([count[t] for t, x in stratum.items() if x == s]) for s in ("field", "eb", "toi", "confirmed", "inj")}
stock = json.loads(Path("results/phase5-stock-2026-12-26.json").read_text())["stock"]["at least 3 sectors, either year"]
nat = {"eb": stock["catalogued eclipsing binary"], "toi": stock["other TOI or planet host"], "confirmed": stock["confirmed planet"]}
nat["field"] = stock["unused"] - sum(nat.values())
p = np.array(list(nat.values())) / sum(nat.values())
strict = sum(1 for r in sealed.records("EvaluationRow") if r.key.startswith("tess/tess-4/eval/sealed/")
             and r.payload.get("kind") == "injected" and r.payload["match"] == "strict")
rng = np.random.default_rng(SEED)
batches, signals = [], []
for _ in range(SIMS):
    rate = {s: rng.choice(v, len(v)) for s, v in per.items()}
    n = dict(zip(nat, rng.multinomial(STARS - INJ, p))) | {"inj": INJ}
    x = np.concatenate([rng.choice(rate[s], k) for s, k in n.items()])
    rng.shuffle(x)
    b = cur = 0
    for k in x[x > 0]:
        cur += k
        if cur >= 140:
            b, cur = b + 1, 0
    batches.append(b)
    signals.append(int(x.sum()))
mean = {s: float(v.mean()) for s, v in per.items()}
exp = {s: (STARS - INJ) * q * mean[s] for s, q in zip(nat, p)} | {"inj": INJ * mean["inj"]}
tot = sum(exp.values())
print(json.dumps({"sims": SIMS, "seed": SEED, "curves": {s: len(v) for s, v in per.items()}, "signals_per_star": mean,
                  "expected_signals": tot, "injected_star_signals_per_140": 140 * exp["inj"] / tot,
                  "true_signals_per_140": 140 * exp["inj"] / tot * strict / int(per["inj"].sum()),
                  "planet_hosts_in_natural_stars": (STARS - INJ) * nat["confirmed"] / sum(nat.values()),
                  "batches_p05_p50_p95": [float(v) for v in np.percentile(batches, [5, 50, 95])],
                  "chance_of_50": float(np.mean(np.array(batches) >= 50)),
                  "chance_of_40": float(np.mean(np.array(batches) >= 40))}, indent=1))
