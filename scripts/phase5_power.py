#!/usr/bin/env python3
"""The power table of the Phase 5 preregistration. Differences per batch: normal with the given mean and spread, rounded
to whole numbers (numpy rint), tested by `phase5.decide.sign_flip_p`. The cells give the share of simulations with p < 0.05
(the event "significant"), and beside it with a mean of at least 1 as well ("worthwhile gain"). Seed 20261227."""
import json
from fractions import Fraction

import numpy as np

from transitsieve.phase5.decide import WORTHWHILE, sign_flip_p

SIMS, SEED = 4000, 20261227
rng = np.random.default_rng(SEED)
cells = []
for sd in (2.0, 2.5, 3.0):
    for gain in (0.0, 1.0):
        for n in (50, 40):
            sig = worth = 0
            for _ in range(SIMS):
                d = np.rint(rng.normal(gain, sd, n)).astype(int).tolist()
                s = sign_flip_p(d) < Fraction(5, 100)
                sig += s
                worth += s and sum(d) / n >= WORTHWHILE
            cells.append({"spread": sd, "gain": gain, "batches": n, "significant": round(sig / SIMS, 3),
                          "worthwhile": round(worth / SIMS, 3)})
print(json.dumps({"sims": SIMS, "seed": SEED, "cells": cells}, indent=1))
