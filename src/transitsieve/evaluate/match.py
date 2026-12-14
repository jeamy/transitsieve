"""Matching signals to reference event trains (implementation plan T6; pilot plan, Phase 1).

A **strict recovery**: every midpoint of the reference train inside the observed span (first to last kept cadence) is
predicted by the signal within half the reference duration. A small period error grows linearly with the epoch number,
so a signal that the loose operator check (`scripts/t2-recovery.py`: 0.5 % in period, one duration in epoch) accepts
can fail here at the far end of the span; that is intended.

**Aliases** are reported apart, never as strict: a signal at half the period whose midpoints cover every reference
midpoint (and fall in between as well), or at twice the period whose every midpoint lands on a reference midpoint.

**Assignment** is global and one-to-one: over all train groups of a light curve at once, it maximizes the number of
strict matches, then the number of alias matches, then minimizes the total offset (`assign`, an exact search over
signal bitmasks; ties broken by stable group and signal keys). A signal serves at most one group. The functions here
are pure: periods and times in days, on the light curves' clock.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np

RATIOS = {1.0: "strict", 0.5: "alias-half", 2.0: "alias-double"}
RATIO_TOLERANCE = 0.02  # which kind of match to test; the midpoint condition decides


@dataclass(frozen=True)
class Train:
    name: str  # e.g. "inj1", "koi K01261.01", "eb"
    kind: str  # "injected" or "host" (a real KOI or binary on an injection host) or "catalogue"
    period: float
    epoch: float
    duration: float | None  # days; None where the catalogue has none (the binary table)
    group: str = ""  # rows of one train (INJ3's primary and secondary) share a group


@dataclass(frozen=True)
class Sig:
    index: int  # the signal's number in its light curve
    period: float
    t0: float
    duration: float  # days
    pass_: int
    sde: float


def midpoints(period: float, epoch: float, first: float, last: float) -> np.ndarray:
    n0 = int(np.ceil((first - epoch) / period))
    n1 = int(np.floor((last - epoch) / period))
    return epoch + period * np.arange(n0, n1 + 1)


def worst_offset(points: np.ndarray, period: float, t0: float) -> float:
    """The largest distance of `points` from the nearest midpoint of a train (period, t0)."""
    if len(points) == 0:
        return float("inf")
    off = (points - t0 + 0.5 * period) % period - 0.5 * period
    return float(np.abs(off).max())


def judge(sig: Sig, train: Train, first: float, last: float) -> tuple[str, float] | None:
    """The kind of match ("strict", "alias-half", "alias-double") and the worst midpoint offset in days, or None.
    The tolerance is half the reference duration, the signal's own where the catalogue gives none."""
    half = 0.5 * (train.duration if train.duration else sig.duration)
    ref = midpoints(train.period, train.epoch, first, last)
    if len(ref) == 0:
        return None
    for ratio, kind in RATIOS.items():
        if abs(sig.period / (train.period * ratio) - 1) > RATIO_TOLERANCE:
            continue
        if ratio <= 1.0:  # every reference midpoint predicted by the signal
            w = worst_offset(ref, sig.period, sig.t0)
        else:  # every signal midpoint on a reference midpoint
            own = midpoints(sig.period, sig.t0, first, last)
            w = worst_offset(own, train.period, train.epoch)
        if w <= half:
            return kind, w
    return None


def assign(trains: list[Train], sigs: list[Sig], first: float, last: float) -> dict[str, dict[str, Any]]:
    """Optimize across groups, using one bit per available signal. Ties use stable group and signal keys."""
    groups = sorted({t.group or t.name for t in trains})
    bits = {index: 1 << pos for pos, index in enumerate(sorted(s.index for s in sigs))}
    if len(bits) != len(sigs):
        raise ValueError("duplicate signal index")
    edges = {g: {} for g in groups}
    for train in trains:
        group = edges[train.group or train.name]
        for sig in sigs:
            result = judge(sig, train, first, last)
            if result is None:
                continue
            kind, offset = result
            edge = (kind != "strict", offset, kind)
            if sig.index not in group or edge < group[sig.index]:
                group[sig.index] = edge
    # Value ordered lexicographically: negative match counts, total offset, assignment.
    states = {0: (0, 0, 0.0, ())}
    for group in groups:
        next_states = dict(states)
        for mask, (strict, alias, cost, pairs) in states.items():
            for index, (is_alias, offset, kind) in edges[group].items():
                bit = bits[index]
                if mask & bit:
                    continue
                value = (strict - int(not is_alias), alias - int(is_alias), cost + offset,
                         pairs + ((group, index, kind, offset),))
                used = mask | bit
                if used not in next_states or value < next_states[used]:
                    next_states[used] = value
        states = next_states
    out = {g: {"kind": None} for g in groups}
    for group, index, kind, offset in min(states.values())[3]:
        out[group] = {"kind": kind, "signal": index, "offset_hours": 24 * offset}
    return out
