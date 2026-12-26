"""Phase 5's one confirmatory test: arm B against arm A+, true signals in the first 20 of each batch.

The exact one-sided batch sign-flip test, the test of `phase2/decide.py`, computed from the distribution of the sum
instead of listing the 2^n swaps. The 95 % interval of the mean gain is a percentile bootstrap over whole batches with
a fixed seed.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Any

import numpy as np

TOP, ALPHA, WORTHWHILE = 20, 0.05, 1.0
BOOT, SEED = 20_000, 5


def sign_flip_p(d: list[int]) -> Fraction:
    """The share of the 2^n sign assignments of `d` whose sum is at least the observed one. Exact. Pure."""
    ways = {0: 1}
    for x in d:
        nxt: dict[int, int] = {}
        for s, n in ways.items():
            for y in (s + x, s - x):  # both, for 0 as well
                nxt[y] = nxt.get(y, 0) + n
        ways = nxt
    return Fraction(sum(n for s, n in ways.items() if s >= sum(d)), 2 ** len(d))


def conclusion(significant: bool, mean: float, upper: float) -> str:
    if significant:
        return "worthwhile gain" if mean >= WORTHWHILE else "small gain"
    return "no worthwhile gain" if upper < WORTHWHILE else "undecided"


def decide(challenger: list[list[str]], incumbent: list[list[str]], positives: list[set[str]]) -> dict[str, Any]:
    """`challenger[j]` and `incumbent[j]` rank the same signals of batch j; `positives[j]` are its true ones. Pure."""
    if not challenger or not len(challenger) == len(incumbent) == len(positives):
        raise ValueError("the arms and the labels do not cover the same batches")
    d, yields = [], []
    for c, i, pos in zip(challenger, incumbent, positives):
        if len(set(c)) != len(c) or len(set(i)) != len(i) or set(c) != set(i) or not pos <= set(c):
            raise ValueError("the arms do not rank the same signals once each")
        if len(c) < TOP:
            raise ValueError(f"a batch holds fewer than {TOP} signals")
        yc, yi = len(set(c[:TOP]) & pos), len(set(i[:TOP]) & pos)
        yields.append([yc, yi])
        d.append(yc - yi)
    p = sign_flip_p(d)
    x = np.asarray(d, float)
    means = x[np.random.default_rng(SEED).integers(0, len(x), (BOOT, len(x)))].mean(axis=1)
    low, high = (float(v) for v in np.percentile(means, [2.5, 97.5]))
    significant = p < Fraction(5, 100)
    return {"top": TOP, "alpha": ALPHA, "batches": len(d), "yields": yields, "d": d, "net_gain": sum(d),
            "mean_gain": float(x.mean()), "ci95": [low, high], "p": float(p), "significant": significant,
            "conclusion": conclusion(significant, float(x.mean()), high)}
