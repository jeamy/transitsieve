"""Eligibility of a reference train, independent of the search (pilot plan, Phase 1; implementation plan T6).

Eligible for the acceptance target: at least three observed events and an expected combined signal-to-noise of at
least 10, from the injected depth, the sampling and the measured noise, and a reference duration of at most 15 h.
No `Signal` record is read here.

- **A physical reference** (decided with the user, 2026-12-08): a duration of at most 30 h, and where the table gives
  `i_dor` (a/R*), `i_dor > 1 + i_ror` (the planet's orbit clears the star). Properties of the reference, not of the
  method: some injections are unphysical (`i_dor` 0.24 and 0.69, durations of 266 and 396 h in the 40-star sample),
  no transit search targets them, and DR25 recovered none. `physical` applies the same cut to the DR25 pipeline's
  reference (`run.dr25_reference`), so the two recoveries compare the same population.
- **Observed event**: a reference midpoint in the span with at least half of its expected in-transit cadences among
  the cadences that passed the quality cuts (data availability; clipping and variability removal are the method's
  own steps, so what they take is a loss of the preprocessing stage, not an ineligible train).
- **Noise at the transit's timescale**: the method's detrended series with every reference transit masked (a buffer
  of one duration each side), averaged in consecutive windows of one duration; sigma_D is the scaled MAD of the
  window means, so red noise counts (the point-to-point scatter over sqrt(n) would overstate the SNR).
- **Expected SNR** = depth / sigma_D * sqrt(N_in / n_D): N_in the kept in-transit cadences, n_D the cadences per
  duration. The depth is the table's (`i_depth`, the injected model's depth).
- **Measured depth** at the reference ephemeris in the detrended series, for the losses by stage: what the
  preprocessing left of the transit, before any search.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from .match import Train, midpoints

MIN_EVENTS = 3
MIN_SNR = 10.0
MAX_DURATION_HOURS = 30.0


def physical(duration_hours: float | None, dor: float | None, ror: float | None) -> str | None:
    """None for a physical reference, else the reason it is not."""
    if duration_hours is not None and duration_hours > MAX_DURATION_HOURS:
        return f"duration {duration_hours:.1f} h over {MAX_DURATION_HOURS:g} h"
    if dor is not None and not dor > 1.0 + (ror or 0.0):
        return f"a/R* {dor:g} not above 1 + Rp/R* {1.0 + (ror or 0.0):g}"
    return None


def _phase_offset(t: np.ndarray, period: float, epoch: float) -> np.ndarray:
    return np.abs((t - epoch + 0.5 * period) % period - 0.5 * period)


def observed_events(t_cut: np.ndarray, train: Train, duration: float, cadence: float) -> int:
    ref = midpoints(train.period, train.epoch, float(t_cut.min()), float(t_cut.max()))
    if len(ref) == 0:
        return 0
    expected = max(1.0, duration / cadence)
    idx = np.searchsorted(t_cut, ref - 0.5 * duration), np.searchsorted(t_cut, ref + 0.5 * duration)
    counts = idx[1] - idx[0]
    return int((counts >= 0.5 * expected).sum())


def noise_at_duration(t: np.ndarray, flat: np.ndarray, trains: list[tuple[float, float, float]], duration: float,
                      cadence: float) -> float:
    keep = np.isfinite(flat)
    for period, epoch, dur in trains:
        keep &= _phase_offset(t, period, epoch) >= 0.5 * dur + dur
    tk, yk = t[keep], flat[keep]
    if len(tk) < 10:
        return float("nan")
    bins = np.floor((tk - tk.min()) / duration).astype(np.int64)
    uniq, start, count = np.unique(bins, return_index=True, return_counts=True)
    sums = np.add.reduceat(yk, start)
    full = count >= 0.5 * duration / cadence
    means = sums[full] / count[full]
    if len(means) < 10:
        return float("nan")
    return float(1.4826 * np.median(np.abs(means - np.median(means))))


def assess(t_cut: np.ndarray, t: np.ndarray, flat: np.ndarray, train: Train, depth_ppm: float | None,
           all_trains: list[Train], dor: float | None = None, ror: float | None = None) -> dict[str, Any]:
    """`t_cut`: times after the quality cuts (sorted); `t`, `flat`: the method's prepared series; `dor`, `ror`: the
    injection's a/R* and Rp/R* where the table gives them."""
    cadence = float(np.median(np.diff(t_cut)))
    duration = train.duration
    out: dict[str, Any] = {"events": None, "expected_snr": None, "measured_depth_ppm": None, "eligible": False}
    if not duration:
        return out | {"reason": "no reference duration"}
    out["events"] = observed_events(t_cut, train, duration, cadence)
    masks = [(x.period, x.epoch, x.duration or duration) for x in all_trains]
    sigma = noise_at_duration(t, flat, masks, duration, cadence)
    inside = (_phase_offset(t, train.period, train.epoch) < 0.5 * duration) & np.isfinite(flat)
    n_in = int(inside.sum())
    near = (_phase_offset(t, train.period, train.epoch) < 1.5 * duration) & ~inside & np.isfinite(flat)
    if n_in and near.any():
        out["measured_depth_ppm"] = float((np.median(flat[near]) - flat[inside].mean()) * 1e6)
    if depth_ppm and np.isfinite(sigma) and sigma > 0 and n_in:
        out["expected_snr"] = float(depth_ppm * 1e-6 / sigma * np.sqrt(n_in / (duration / cadence)))
    out["sigma_duration_ppm"] = None if not np.isfinite(sigma) else sigma * 1e6
    out["in_transit_cadences"] = n_in
    unphysical = physical(duration * 24, dor, ror)
    out["eligible"] = bool(out["events"] >= MIN_EVENTS and (out["expected_snr"] or 0) >= MIN_SNR and not unphysical)
    if unphysical:
        out["reason"] = unphysical
    return out
