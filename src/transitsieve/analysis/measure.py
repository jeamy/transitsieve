"""The measurements of one signal (implementation plan T2; pilot plan, flow step 2).

From astropy's `compute_stats` on the detrended series with the star's other signals masked: depth and its error,
the odd and even depths and their difference in sigma (two-sided), the depth half a period later (a secondary
eclipse) and its significance, the transit times with their cadence counts and per-event log-likelihoods (the
single events), the event count. A signal whose every transit lies in a later signal's mask (KIC 6761307 under
kepler-2) is measured with only the earlier signals masked, as the sieve saw it, and marked `masked_by_later`. From
the files: the crowding (median CROWDSAP and FLFRCSAP over the quarters used)
and the centroid shift: per event the flux-weighted centroid in transit against the baseline around it, averaged
per quarter (the spacecraft turns each quarter, so the pixel axes differ), combined into a mean offset in
arcseconds and a chi-square significance. Never sky or detector coordinates: only differences.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from astropy.timeseries import BoxLeastSquares
from scipy import stats as sstats

from .read import Series
from .search import Candidate, in_transit


def _pair(v) -> tuple[float, float]:
    return float(v[0]), float(v[1])


def _finite(x: float) -> float | None:
    return float(x) if np.isfinite(x) else None


def _ppm(x: float) -> float | None:
    """A depth or its error in ppm; null where astropy has no cadences for it (an infinite error, a NaN depth)."""
    return _finite(x * 1e6)


def _sigma(value: float, err: float) -> float | None:
    return _finite(value / err) if np.isfinite(value) and np.isfinite(err) and err > 0 else None


def measure(s: Series, flat: np.ndarray, c: Candidate, others: list[Candidate], method: dict[str, Any]) -> dict[str, Any]:
    def kept(masked: list[Candidate]) -> np.ndarray:
        keep = np.isfinite(flat)
        for o in masked:
            keep &= ~in_transit(s.time, o.period, o.t0, o.duration * (0.5 + method["search"]["mask_buffer"]))
        return keep

    keep = kept(others)
    overlap = not np.any(keep & in_transit(s.time, c.period, c.t0, 0.5 * c.duration))
    if overlap:  # every transit lies in a later signal's mask: measure on what the sieve saw when it found this one
        keep = kept([o for o in others if o.pass_ < c.pass_])
    t, y, dy = s.time[keep], flat[keep], s.flux_err[keep]
    bls = BoxLeastSquares(t, y, dy)
    st = bls.compute_stats(c.period, c.duration, c.t0)
    depth, depth_err = _pair(st["depth"])
    odd, odd_err = _pair(st["depth_odd"])
    even, even_err = _pair(st["depth_even"])
    sec, sec_err = _pair(st["depth_phased"])
    counts = np.asarray(st["per_transit_count"])
    events = [{"t": float(tt), "cadences": int(n), "log_likelihood": _finite(ll)}
              for tt, n, ll in zip(st["transit_times"], counts, st["per_transit_log_likelihood"]) if n > 0]
    odd_even = _sigma(abs(odd - even), float(np.hypot(odd_err, even_err)))
    q_used = sorted(np.unique(s.quarter[keep]).tolist())
    crowd = [s.per_quarter[q]["crowdsap"] for q in q_used if s.per_quarter[q]["crowdsap"] is not None]
    flfr = [s.per_quarter[q]["flfrcsap"] for q in q_used if s.per_quarter[q]["flfrcsap"] is not None]
    out = {
        "period": c.period, "t0": c.t0, "duration_hours": c.duration * 24, "sde": c.sde, "power": c.power,
        "pass": c.pass_, "aliases": c.aliases,
        "depth_ppm": _ppm(depth), "depth_err_ppm": _ppm(depth_err), "snr": _sigma(depth, depth_err),
        "events": len(events), "single_events": events,
        "odd_ppm": _ppm(odd), "odd_err_ppm": _ppm(odd_err), "even_ppm": _ppm(even), "even_err_ppm": _ppm(even_err),
        "odd_even_sigma": odd_even,
        "secondary_ppm": _ppm(sec), "secondary_err_ppm": _ppm(sec_err), "secondary_sigma": _sigma(sec, sec_err),
        "crowdsap": _finite(float(np.median(crowd))) if crowd else None,
        "flfrcsap": _finite(float(np.median(flfr))) if flfr else None,
        "centroid": centroid_shift(s, keep, c, method),
    }
    if overlap:  # only where it happens, so records of signals without it keep their digest
        out["masked_by_later"] = True
    if c.sde_raw is not None:  # kepler-2 on; absent in kepler-1's records
        out["sde_raw"] = c.sde_raw
    return out


def centroid_shift(s: Series, keep: np.ndarray, c: Candidate, method: dict[str, Any]) -> dict[str, Any]:
    """In-transit minus nearby out-of-transit centroid, per event, averaged per quarter; pixels to arcseconds."""
    t = s.time
    inside = in_transit(t, c.period, c.t0, 0.5 * c.duration) & keep
    near = in_transit(t, c.period, c.t0, 3.0 * c.duration) & ~in_transit(t, c.period, c.t0, c.duration) & keep
    good = np.isfinite(s.c1) & np.isfinite(s.c2)
    epoch = np.round((t - c.t0) / c.period).astype(np.int64)
    per_q: dict[int, list[tuple[float, float]]] = {}
    for e in np.unique(epoch[inside & good]):
        a = inside & good & (epoch == e)
        b = near & good & (epoch == e)
        if a.sum() < 2 or b.sum() < 4:
            continue
        q = int(np.bincount(s.quarter[a].astype(np.int64)).argmax())
        per_q.setdefault(q, []).append((s.c1[a].mean() - s.c1[b].mean(), s.c2[a].mean() - s.c2[b].mean()))
    if not per_q:
        return {"quarters": 0, "offset_arcsec": None, "significance_sigma": None}
    chi2, dof, mags = 0.0, 0, []
    for shifts in per_q.values():
        arr = np.asarray(shifts)
        n = len(arr)
        mean = arr.mean(axis=0)
        err = arr.std(axis=0, ddof=1) / np.sqrt(n) if n > 1 else np.full(2, np.nan)
        mags.append(float(np.hypot(*mean)))
        if np.all(np.isfinite(err)) and np.all(err > 0):
            chi2 += float(((mean / err) ** 2).sum())
            dof += 2
    sig = None
    if dof:
        p = sstats.chi2.sf(chi2, dof)
        sig = float(sstats.norm.isf(max(p, 1e-300) / 2)) if p < 1 else 0.0
    return {"quarters": len(per_q), "offset_arcsec": float(np.mean(mags)) * method["measure"]["pixel_arcsec"],
            "significance_sigma": sig}
