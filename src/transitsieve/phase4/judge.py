"""The judgment of one candidate against its Gaia DR4 visits (pilot plan, Phase 4, "Judgment"). Pure functions; the
constants are proposals for the development run (P4.2) and are frozen by the Phase 4 preregistration before any sealed
candidate is judged.

1. **Visit quality** (DR4 data model of the epoch photometry): a G flux, at least `MIN_CCD` AF CCD observations in
   the transit average (`g_n_obs`), no multiple-source image parameters (`transit_proc_flags & 0xF` in 1, 2, 3), and a
   renormalised relative error at most `MAX_ERR_RATIO` times the star's median one (a partial transit has a large
   error; the rule never looks at the flux itself).
2. **Timing per visit.** From the fit's covariance of epoch and period, the uncertainty of the transit nearest the
   visit. A visit is *timed* when it is at most `TOLERANCE` durations; only timed visits count. *In transit*: the
   visit lies inside the flat bottom even when the transit is `K` uncertainties early or late. *Out of transit*: it
   lies at least `OUT_MARGIN` durations outside the transit by the same allowance.
3. **Depth.** The baseline is the median flux out of transit. The errors are scaled up when the robust scatter out of
   transit exceeds them. The in-transit depth is the weighted mean of the in-transit visits' dimming.
4. **Outcome**, with `expected` the TESS depth (a lower bound for a dip on the target, which Gaia's smaller resolution
   element dilutes less):
   - *no usable coverage*: no timed visit in transit, or the expected depth below `SENS_MIN` errors of the estimate;
   - *supporting dimming*: the dimming at least `DETECT` errors;
   - *tension*: the expected depth at least `DETECT` errors above the measured one;
   - *ambiguous*: neither.
   A tension where a Gaia neighbour's share of the light within `NEIGHBOUR_ARCSEC` is at least the expected depth
   becomes *ambiguous source*.

What the outcomes mean: *supporting dimming* is a nominal flag, dimmer at the predicted times by 3 errors, not a
calibrated probability. The errors know the scatter out of transit only, so variability in phase with the signal or a
single deviating visit can raise it. *Tension* assumes the TESS depth in Gaia's band and the cone for neighbours; it does
not rule out a transit.
"""

from __future__ import annotations

import math
import statistics
from typing import Any

MIN_CCD = 5
MAX_ERR_RATIO = 5.0
TOLERANCE = 0.5  # durations: the Phase 3 gate's limit, per visit here
K = 2.0  # timing uncertainties allowed on either side
INGRESS = 0.15  # of the duration, as the Phase 3 fit
OUT_MARGIN = 0.5  # durations beyond the transit
SENS_MIN = 3.0
DETECT = 3.0
NEIGHBOUR_ARCSEC = 42.0  # two TESS pixels
OUTCOMES = ("supporting dimming", "tension", "ambiguous", "ambiguous source", "no usable coverage")


def sigma_at(fit: dict[str, Any], t: float) -> tuple[int, float]:
    """The cycle nearest `t` and the uncertainty of its midpoint (days), from the fit's covariance. Pure."""
    n = round((t - fit["t0"]) / fit["period"])
    c = fit["cov"]
    return n, math.sqrt(max(c[0][0] + n * n * c[1][1] + 2 * n * c[0][1], 0.0))


def visit_ok(row: dict[str, str], rel_err: float, median_rel_err: float) -> bool:
    try:
        flux, n_obs, proc = float(row["g_flux"]), int(row["g_n_obs"]), int(row["transit_proc_flags"] or 0)
    except (KeyError, TypeError, ValueError):
        return False
    return (math.isfinite(flux) and flux > 0 and n_obs >= MIN_CCD and (proc & 0xF) not in (1, 2, 3)
            and math.isfinite(rel_err) and 0 < rel_err <= MAX_ERR_RATIO * median_rel_err)


def classify(fit: dict[str, Any], t: float) -> str:
    """"in", "out", "edge" (near or across the transit edge) or "untimed". Pure."""
    n, s = sigma_at(fit, t)
    D = fit["duration"]
    if s > TOLERANCE * D:
        return "untimed"
    dt = abs(t - (fit["t0"] + n * fit["period"]))
    if dt + K * s <= 0.5 * D * (1 - 2 * INGRESS):
        return "in"
    if dt - K * s >= 0.5 * D + OUT_MARGIN * D:
        return "out"
    return "edge"


def judge(fit: dict[str, Any], visits: list[dict[str, Any]], expected: float,
          neighbour_fractions: list[float] | None = None) -> dict[str, Any]:
    """`visits`: {"t" (BTJD), "flux", "err"} after the quality rule; `expected`: the depth (relative) to test;
    `neighbour_fractions`: each Gaia neighbour's share of the G light of all sources within `NEIGHBOUR_ARCSEC` of the
    star, the star included (a cone, not the TESS aperture). Pure."""
    kinds = [classify(fit, v["t"]) for v in visits]
    count = {k: kinds.count(k) for k in ("in", "out", "edge", "untimed")}
    out: dict[str, Any] = {"visits": len(visits), **count, "expected": expected}
    base = [v for v, k in zip(visits, kinds) if k == "out"]
    if len(base) < 5:
        return out | {"outcome": "no usable coverage", "why": "fewer than 5 timed visits out of transit"}
    level = statistics.median(v["flux"] for v in base)
    rel = [v["flux"] / level - 1 for v in base]
    errs = [v["err"] / level for v in base]
    mad = 1.4826 * statistics.median(abs(x - statistics.median(rel)) for x in rel)
    scale = max(1.0, mad / statistics.median(errs))
    inside = [v for v, k in zip(visits, kinds) if k == "in"]
    out |= {"baseline_scatter": mad, "error_scale": scale}
    if not inside:
        return out | {"outcome": "no usable coverage", "why": "no timed visit in transit"}
    w = [1 / (scale * v["err"] / level) ** 2 for v in inside]
    dim = [1 - v["flux"] / level for v in inside]
    m = sum(a * b for a, b in zip(w, dim)) / sum(w)
    e = 1 / math.sqrt(sum(w))
    out |= {"depth": m, "depth_err": e, "sensitivity": expected / e if e > 0 else 0.0}
    if expected / e < SENS_MIN:
        return out | {"outcome": "no usable coverage", "why": "not sensitive enough"}
    if m / e >= DETECT:
        return out | {"outcome": "supporting dimming"}
    if (expected - m) / e >= DETECT:
        if any(f >= expected for f in (neighbour_fractions or [])):
            return out | {"outcome": "ambiguous source", "why": "a neighbour could carry the depth"}
        return out | {"outcome": "tension"}
    return out | {"outcome": "ambiguous", "why": "neither dimming nor its absence is clear"}
