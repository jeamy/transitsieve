"""Preprocessing and detrending (implementation plan T2; pilot plan, flow step 2).

Each quarter is divided by its median, so the quarters join at 1. Outliers are clipped upward only, against a running
median, so flares go and transits stay. The detrender then runs on the joined series, split where the time jumps by
more than `gap_days`: wotan's biweight or median filter with a window of at least `window_factor` times the star's
longest searched duration (never under `window_min_days`), or a Savitzky-Golay filter over the same span in cadences.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from scipy.ndimage import median_filter
from scipy.signal import savgol_filter
from wotan import flatten

from .read import Series

CADENCE_DAYS = 0.0204335982  # Kepler long cadence (TIMEDEL)


def normalize(s: Series) -> Series:
    flux, err, sap = s.flux.copy(), s.flux_err.copy(), s.sap.copy()
    for q in np.unique(s.quarter):
        m = s.quarter == q
        med = np.nanmedian(flux[m])
        flux[m] /= med
        err[m] /= med
        sap[m] /= np.nanmedian(sap[m])
    return Series(s.time, flux, err, sap, s.c1, s.c1_err, s.c2, s.c2_err, s.quarter, s.per_quarter, s.files)


def clip_upward(s: Series, sigma: float, iterations: int, window_cadences: int = 25) -> tuple[Series, int]:
    """Drops points more than `sigma` robust deviations above a running median; the number dropped."""
    keep = np.ones(len(s.time), bool)
    for _ in range(iterations):
        y = s.flux[keep]
        base = median_filter(y, size=window_cadences, mode="nearest")
        resid = y - base
        mad = 1.4826 * np.median(np.abs(resid - np.median(resid)))
        high = resid > sigma * mad
        if not high.any():
            break
        idx = np.flatnonzero(keep)
        keep[idx[high]] = False
    return s.select(keep), int((~keep).sum())


def segments(time: np.ndarray, gap_days: float) -> list[slice]:
    cuts = np.flatnonzero(np.diff(time) > gap_days) + 1
    edges = np.concatenate([[0], cuts, [len(time)]])
    return [slice(a, b) for a, b in zip(edges[:-1], edges[1:]) if b > a]


def window_days(method: dict[str, Any], d_max_days: float) -> float:
    d = method["detrend"]
    return max(d["window_min_days"], d["window_factor"] * d_max_days)


def detrend(s: Series, method: dict[str, Any], d_max_days: float) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """The detrended flux (1 = baseline) and the trend; NaN where a segment was too short for the window."""
    d = method["detrend"]
    w = window_days(method, d_max_days)
    flat = np.full(len(s.time), np.nan)
    trend = np.full(len(s.time), np.nan)
    for seg in segments(s.time, method["preprocess"]["gap_days"]):
        t, y = s.time[seg], s.flux[seg]
        if d["method"] in ("biweight", "median"):
            f, tr = flatten(t, y, method=d["method"], window_length=w, edge_cutoff=d["edge_cutoff_days"],
                            break_tolerance=method["preprocess"]["gap_days"], return_trend=True)
        elif d["method"] == "savgol":
            n = int(round(w / (method["read"].get("cadence_s", CADENCE_DAYS * 86400) / 86400))) | 1
            if len(y) <= n:
                continue
            tr = savgol_filter(y, n, d["savgol_polyorder"], mode="interp")
            f = y / tr
        else:
            raise ValueError(f"unknown detrender {d['method']!r}")
        flat[seg], trend[seg] = f, tr
    return flat, trend, {"method": d["method"], "window_days": w}
