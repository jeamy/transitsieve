"""The inverted and scrambled controls, as NASA made them for DR25 (KSCI-19114-002, sections 2.3 and 2.4; T3).

**Inversion** ("after each light curve was detrended and normalized to a baseline flux of 0.0, it was multiplied by
-1"): applied immediately after detrending (after upward clipping so a flare clipped as an outlier does not come back
as a dip, and before `variability.remove` so its one-sided box guard protects box-shaped dips in the inverted series
just as in ordinary curves). On flux normalized around 1 that is 1 - (flux - 1) = 2 - flux; `invert_series` mirrors
the normalized `PDCSAP` and `SAP` series as well so raw and detrended plot panels agree in sign.

**Scrambling** ("after each light curve was normalized, the timestamps on selected blocks of cadences were swapped
according to the specified scrambling order", whole quarters kept together): after the per-quarter normalization the
quarters are laid out in the order's sequence. The k-th quarter of the order takes the k-th position of the star's own
quarters in time; each block keeps its own cadence spacing (its times relative to its first cadence) and starts after
the block before it plus the gap that separated the star's own quarters at that position, so the whole span stays
about the same and no two blocks overlap. A quarter the star lacks drops out of the order and of the positions alike.
The quarter label stays with its data (the per-quarter crowding and the centroids follow it).

**TESS (Phase 3):** the same with sectors for quarters (`Series.quarter` holds the sector). A star's order is a
permutation of its own sectors that leaves none in place, drawn from its stream (`tess_order`), because TESS stars
have different sectors and no fixed list of orders fits them all.
"""

from __future__ import annotations

import numpy as np

from ..analysis.read import Series

ORDERS: dict[str, tuple[int, ...]] = {
    "scr1": (13, 14, 15, 16, 9, 10, 11, 12, 5, 6, 7, 8, 1, 2, 3, 4, 17),
    "scr2": (1, 2, 3, 4, 13, 14, 15, 16, 9, 10, 11, 12, 5, 6, 7, 8, 17),
    "scr3": (16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 17),
}
VARIANTS = ("inv", *ORDERS)


def invert(flat: np.ndarray) -> np.ndarray:
    return 2.0 - flat


def invert_series(s: Series) -> Series:
    """Mirrors normalized flux and SAP flux around 1 so raw panels match the inverted detrended series."""
    return Series(s.time, invert(s.flux), s.flux_err, invert(s.sap), s.c1, s.c1_err, s.c2, s.c2_err,
                  s.quarter, s.per_quarter, s.files)


def tess_order(rng: np.random.Generator, sectors: list[int]) -> tuple[int, ...]:
    """A permutation of the star's sectors with no sector in its own position (at least two sectors)."""
    own = sorted(sectors)
    if len(own) < 2:
        raise ValueError("a scrambled control needs at least two sectors")
    while True:
        seq = tuple(own[int(i)] for i in rng.permutation(len(own)))
        if all(a != b for a, b in zip(seq, own)):
            return seq


def scramble(s: Series, order: str | tuple[int, ...]) -> Series:
    """The series with its quarters moved to the order's positions, sorted by the new times. `order` names a Kepler
    order or is the sequence itself (TESS)."""
    seq = ORDERS[order] if isinstance(order, str) else tuple(order)
    if len(s.time) == 0:
        return s.select(np.zeros(0, dtype=np.intp))
    present = sorted(int(q) for q in np.unique(s.quarter))
    sources = [q for q in seq if q in present]
    if sorted(sources) != present:
        raise ValueError(f"quarters {sorted(set(present) - set(seq))} are not in {order}")
    start = {q: float(s.time[s.quarter == q].min()) for q in present}
    end = {q: float(s.time[s.quarter == q].max()) for q in present}
    time = np.empty_like(s.time)
    at = start[present[0]]
    for k, (slot, src) in enumerate(zip(present, sources)):
        if k:
            at += start[slot] - end[present[k - 1]]  # the gap before this position in the star's own sequence
        mine = s.quarter == src
        time[mine] = s.time[mine] - start[src] + at
        at += end[src] - start[src]
    order_ix = np.argsort(time, kind="stable")
    moved = Series(time, s.flux, s.flux_err, s.sap, s.c1, s.c1_err, s.c2, s.c2_err, s.quarter, s.per_quarter, s.files)
    return moved.select(order_ix)
