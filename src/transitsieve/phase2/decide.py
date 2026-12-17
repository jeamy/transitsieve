"""The decision of one arm against another over the eight batches (preregistrations/phase2/, "The decision").

The challenger passes against the incumbent when all of these hold:

- the exact one-sided McNemar test on the pooled discordant reference positives gives p < `alpha`: `b` the positives in
  the challenger's top 20 and not in the incumbent's, `c` the reverse, p = P(X >= b) for X ~ Binomial(b + c, 1/2);
- the exact batch-swap permutation test on the per-batch differences d = b_j - c_j gives p < `alpha`: the share of the
  2^8 sign assignments whose sum reaches the observed one;
- the net gain, the sum of d, is at least `min_gain`;
- no batch has d <= -`max_batch_loss`.

It sees reference positives only: a signal that is not one (a reference negative, or an unclassified signal on a
KOI-free field star, which the preregistration leaves out of the McNemar denominator) changes nothing here. The two
functions are the ones `scripts/power_phase2.py` simulated with; `tests/test_phase2.py` holds them equal.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from itertools import product
from typing import Any

TOP = 20


def mcnemar_p(b: int, c: int) -> float:
    """One-sided exact McNemar: P(X >= b) for X ~ Binomial(b + c, 1/2); 1 when there is no discordant positive."""
    n = b + c
    if n == 0:
        return 1.0
    return sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n


def permutation_p(d: Sequence[int]) -> float:
    """Exact one-sided batch-swap test: the share of the 2^n sign flips of `d` whose sum reaches the observed sum."""
    observed = sum(d)
    hits = sum(1 for signs in product((1, -1), repeat=len(d)) if sum(s * x for s, x in zip(signs, d)) >= observed)
    return hits / 2 ** len(d)


def decide(challenger: Sequence[Sequence[str]], incumbent: Sequence[Sequence[str]], positives: Sequence[set[str]], *,
           top: int = TOP, alpha: float = 0.05, min_gain: int = 8, max_batch_loss: int = 3) -> dict[str, Any]:
    """`challenger[j]` and `incumbent[j]` are batch j's rankings (pseudonyms, best first, each the whole batch),
    `positives[j]` its reference positives. Returns the counts, the two p-values, each gate and `passed`."""
    if not (len(challenger) == len(incumbent) == len(positives)) or not challenger:
        raise ValueError("one ranking of each arm and one set of positives for every batch")
    per_batch = []
    for j, (ch, inc, pos) in enumerate(zip(challenger, incumbent, positives)):
        if sorted(ch) != sorted(inc) or len(set(ch)) != len(ch):
            raise ValueError(f"batch {j}: the two rankings are not the same signals, each once")
        if not pos <= set(ch):
            raise ValueError(f"batch {j}: a reference positive is not in the batch")
        ch_top, inc_top = set(ch[:top]) & pos, set(inc[:top]) & pos
        per_batch.append({"positives": len(pos), "challenger": len(ch_top), "incumbent": len(inc_top),
                          "b": len(ch_top - inc_top), "c": len(inc_top - ch_top)})
    b = sum(x["b"] for x in per_batch)
    c = sum(x["c"] for x in per_batch)
    d = [x["b"] - x["c"] for x in per_batch]
    p_mc, p_perm = mcnemar_p(b, c), permutation_p(d)
    gates = {"mcnemar": p_mc < alpha, "permutation": p_perm < alpha, "net_gain": sum(d) >= min_gain,
             "no_batch_loss": min(d) > -max_batch_loss}
    return {"top": top, "alpha": alpha, "min_gain": min_gain, "max_batch_loss": max_batch_loss, "batches": per_batch,
            "b": b, "c": c, "d": d, "net_gain": sum(d), "p_mcnemar": p_mc, "p_permutation": p_perm, "gates": gates,
            "passed": all(gates.values())}


def outcome(b_vs_a: dict[str, Any], c_vs_b: dict[str, Any] | None) -> str:
    """The fixed sequence: B against A first; C against B only if B passed (C's scoring otherwise is diagnostic)."""
    if not b_vs_a["passed"]:
        return "keep A"
    if c_vs_b is None:
        raise ValueError("B passed: C against B is the next test")
    return "adopt C" if c_vs_b["passed"] else "adopt B"
