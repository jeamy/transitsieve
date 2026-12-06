"""Guarded removal of periodic stellar variability before the search (method kepler-2 on; implementation plan T2).

kepler-1 lost two INJ1 trains on stars whose rotation or pulsation (0.97 d, 1.59 d) filled every candidate slot: the
detrending window (at least 2 d) leaves variability shorter than it. Removed here, one component at a time: the
strongest Lomb-Scargle peak between `periods_days` (the upper end at most `window_fraction` of the detrending window:
near the window the filter's own leakage leaves red-noise peaks of ~20 ppm in quiet stars), fitted per quarter
by a constant and `harmonics` sinusoids at that frequency (the spacecraft rolls and spots evolve, so amplitudes and
phases may differ from quarter to quarter). The guard: the component goes only when that model beats the best box at
its period and at twice it (an eclipsing binary's Lomb-Scargle peak sits at half its period), each fit's chi-square
gain charged two per parameter; a transit or a detached binary is fitted better by its box, which ends the removal,
so what the search is for stays in the series. At most `max_components`, and only while the peak's amplitude is
`min_snr` times its error. Every removed component is reported (period, amplitude, both gains) for the records.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from astropy.timeseries import BoxLeastSquares, LombScargle


def harmonic_model(t: np.ndarray, y: np.ndarray, w: np.ndarray, quarter: np.ndarray, freq: float, n: int) -> tuple[np.ndarray, int]:
    """The per-quarter least-squares fit of a constant and n harmonics of freq; the model and its parameter count."""
    model = np.zeros_like(y)
    params = 0
    for q in np.unique(quarter):
        k = quarter == q
        cols = [np.ones(k.sum())]
        for h in range(1, n + 1):
            ph = 2 * np.pi * h * freq * t[k]
            cols += [np.cos(ph), np.sin(ph)]
        a = np.column_stack(cols)
        sw = np.sqrt(w[k])
        coef, *_ = np.linalg.lstsq(a * sw[:, None], y[k] * sw, rcond=None)
        model[k] = a @ coef
        params += 2 * n  # the constant is the baseline both models have
    return model, params


def box_gain(t: np.ndarray, y: np.ndarray, dy: np.ndarray, period: float, durations: np.ndarray) -> float:
    """The chi-square gain of the best box near the period (+-0.2 %, 21 trials) with the allowed durations."""
    bls = BoxLeastSquares(t, y, dy)
    periods = period * np.linspace(0.998, 1.002, 21)
    durs = durations[durations < 0.5 * period]
    if not len(durs):
        return 0.0
    r = bls.power(periods, durs, objective="likelihood")
    return 2.0 * float(np.max(r.power))  # astropy's likelihood power is half the chi-square gain


def remove(t: np.ndarray, y: np.ndarray, dy: np.ndarray, quarter: np.ndarray, durations: np.ndarray,
           window_days: float, cfg: dict[str, Any]) -> tuple[np.ndarray, list[dict[str, Any]]]:
    """The series with the accepted components subtracted, and every component tried (the last one is the one refused,
    with the reason)."""
    lo, hi = cfg["periods_days"]
    hi = min(hi, cfg["window_fraction"] * window_days)
    n = cfg["harmonics"]
    ok = np.isfinite(y)
    t, dy, quarter = t[ok], dy[ok], quarter[ok]
    resid = y[ok] - np.median(y[ok])
    w = 1.0 / dy ** 2
    out: list[dict[str, Any]] = []
    for _ in range(cfg["max_components"]):
        ls = LombScargle(t, resid, dy)
        freq, power = ls.autopower(minimum_frequency=1 / hi, maximum_frequency=1 / lo, samples_per_peak=5)
        i = int(np.argmax(power))
        f = float(freq[i])
        amp = float(np.sqrt(np.sum(ls.model_parameters(f)[1:] ** 2)))
        amp_err = float(np.sqrt(2.0 / np.sum(w)))
        entry = {"period": 1 / f, "amplitude_ppm": amp * 1e6, "snr": amp / amp_err}
        if entry["snr"] < cfg["min_snr"]:
            out.append(entry | {"removed": False, "reason": "snr"})
            break
        model, k = harmonic_model(t, resid, w, quarter, f, n)
        sine = float(np.sum(w * resid ** 2) - np.sum(w * (resid - model) ** 2)) - 2 * k
        box = max(box_gain(t, resid, dy, p, durations) for p in (1 / f, 2 / f)) - 2 * 3
        entry |= {"sine_gain": sine, "box_gain": box}
        if sine <= box:
            out.append(entry | {"removed": False, "reason": "box"})
            break
        resid = resid - model
        out.append(entry | {"removed": True})
    full = np.full_like(y, np.nan)
    full[ok] = resid + 1.0
    return full, out
