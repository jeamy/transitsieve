"""How far the depth in units of its error scatters by the estimator of Phase 4 alone (`judge.judge`).

    .venv/bin/python scripts/phase4-depth-error-sim.py

Gaussian noise without any transit, with the visit numbers of the null cases that have a measured depth (read from the
sealed ledger, so this runs only where that ledger is; it prints sums only). `noise` is the real scatter in units of the
stated error: at 1 the errors are right, above it the judge scales them up. It shows what the
estimator can do, not how much of the observed scatter comes from it. Made after the count, not preregistered.
"""

import random
import statistics
from pathlib import Path

from transitsieve.phase4.judge import judge
from transitsieve.records.sealed import SealedLedger

FIT = {"t0": 0.0, "period": 10.0, "duration": 1.0, "cov": [[0, 0], [0, 0]]}
ERR, N = 0.002, 20000
EVALUATOR = "55129b31bbb6"  # as in the preregistration

sealed = SealedLedger(Path("cache-tess/sealed"))
gate = {r.key: r.payload for r in sealed.records("GaiaGateRow")}
matched = set()  # the signals on injected curves that match the injected train, strictly or as an alias: the null cases
for r in sealed.records("EvaluationRow"):
    k, p = r.key.split("/"), r.payload
    if len(k) == 8 and k[2] == "eval" and k[4] == EVALUATOR and p.get("match") and p["variant"] == "inj" and p["kind"] == "injected":
        matched.add((k[1], int(p["tic"]), int(p["signal"])))


def is_null(key: str, method: str) -> bool:
    g = gate[key]
    return g["variant"] == "inj" and (method, int(g["tic"]), int(g["signal"])) in matched


rng = random.Random(3)
for method in ("tess-0", "tess-4"):
    visits = [(r.payload["out"], r.payload["in"]) for r in sealed.records("Phase4Row")
              if r.key.startswith(f"tess/eval/{method}/") and is_null(r.key, method) and "depth" in r.payload]
    for noise in (1, 2, 4):
        z = []
        for _ in range(N):
            n_out, n_in = rng.choice(visits)
            flux = lambda: 1 + rng.gauss(0, noise * ERR)  # noqa: E731
            r = judge(FIT, [{"t": 10 * k + 5, "flux": flux(), "err": ERR} for k in range(n_out)]
                      + [{"t": 10 * k, "flux": flux(), "err": ERR} for k in range(n_in)], 0.01)
            z.append(r["depth"] / r["depth_err"])
        print(f"{method}: {len(visits)} null cases, noise {noise}: scatter {statistics.stdev(z):.3f}")
