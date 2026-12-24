"""How far the depth in units of its error scatters by the estimator of Phase 4 alone (`judge.judge`).

    .venv/bin/python scripts/phase4-depth-error-sim.py

Gaussian noise without any transit, with the visit numbers of the null cases that have a measured depth (read from the
sealed ledger, so this runs only where that ledger is; it prints sums only). `noise` is the real scatter in units of the
stated error: at 1 the errors are right, above it the judge scales them up. Made after the count, not preregistered.
"""

import random
import statistics
from pathlib import Path

from transitsieve.phase4.judge import judge
from transitsieve.records.sealed import SealedLedger

FIT = {"t0": 0.0, "period": 10.0, "duration": 1.0, "cov": [[0, 0], [0, 0]]}
ERR, N = 0.002, 20000

sealed = SealedLedger(Path("cache-tess/sealed"))
variant = {r.key: r.payload["variant"] for r in sealed.records("GaiaGateRow")}
rng = random.Random(3)
for method in ("tess-0", "tess-4"):
    visits = [(r.payload["out"], r.payload["in"]) for r in sealed.records("Phase4Row")
              if r.key.startswith(f"tess/eval/{method}/") and variant[r.key] == "inj" and "depth" in r.payload]
    for noise in (1, 2, 4):
        z = []
        for _ in range(N):
            n_out, n_in = rng.choice(visits)
            flux = lambda: 1 + rng.gauss(0, noise * ERR)  # noqa: E731
            r = judge(FIT, [{"t": 10 * k + 5, "flux": flux(), "err": ERR} for k in range(n_out)]
                      + [{"t": 10 * k, "flux": flux(), "err": ERR} for k in range(n_in)], 0.01)
            z.append(r["depth"] / r["depth_err"])
        print(f"{method}: {len(visits)} cases on injected curves, noise {noise}: scatter {statistics.stdev(z):.3f}")
