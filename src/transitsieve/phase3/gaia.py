"""The Gaia gate of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, section 1 item 4 and
P3.12): which shortlisted candidates have an ephemeris precise enough at the Gaia DR4 epoch to go on to Phase 4.

**The epoch.** Gaia DR4 rests on the observations of 25 July 2014 to 20 January 2020, 66 months (ESA, "Gaia DR4
content", https://www.cosmos.esa.int/web/gaia/dr4, read 20 December 2026). The gate uses the middle of that span,
2017-04-22.5, as BTJD `T_GAIA` = 866.0 (JD 2457866.0; the span's dates are calendar days, so the difference between
UTC and TDB, about a minute, is far inside the tolerance and is not corrected).

**The refinement** (the optimization plan's G8.2, local and per signal): around the search's solution, a trapezoid
(flat bottom, linear ingress and egress of `INGRESS` of the duration each) is fitted by least squares
(`scipy.optimize.least_squares`) to the prepared, detrended flux of the searched sectors within `WINDOW` durations of
each predicted midpoint, in four parameters: the epoch near the middle of the data (`n_ref`), the period, the
duration and the depth. The covariance is `(J^T J)^-1` scaled by the reduced chi-square where that exceeds 1. A fit is
**singular** when the matrix is not invertible, a variance is not positive, or the period moves by more than half a
duration over the span; the search's grid solution is kept beside it.

**The gate.** The midpoint at the Gaia epoch, `n = round((T_GAIA - T0) / P)` cycles away, has the uncertainty
`sigma_pred^2 = s_T0^2 + n^2 s_P^2 + 2 n cov(T0, P)`. A candidate passes when `sigma_pred <= 0.5 D` (section 1);
otherwise it is recorded as "ephemeris too uncertain at Gaia epoch", and a singular fit as "fit singular".
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

T_GAIA = 866.0  # BTJD of the middle of Gaia DR4's span, 2014-07-25 to 2020-01-20
INGRESS = 0.15  # of the duration, each side
WINDOW = 1.5  # durations around each predicted midpoint
TOLERANCE = 0.5  # of the duration
OUTCOMES = ("passes", "ephemeris too uncertain at Gaia epoch", "fit singular")


def trapezoid(t: np.ndarray, t0: float, period: float, duration: float, depth: float) -> np.ndarray:
    """Relative flux of a trapezoid transit train (1 out of transit). Pure."""
    phase = np.abs((t - t0 + 0.5 * period) % period - 0.5 * period)
    tau = INGRESS * duration
    half = 0.5 * duration
    shape = np.clip((half - phase) / tau, 0.0, 1.0)
    return 1.0 - depth * shape


def refine(t: np.ndarray, y: np.ndarray, dy: np.ndarray, period: float, t0: float, duration: float,
           depth: float) -> dict[str, Any]:
    """The local least-squares fit and its covariance; epoch at the cycle nearest the middle of the data."""
    from scipy.optimize import least_squares

    n_ref = int(np.round((0.5 * (t.min() + t.max()) - t0) / period))
    t_ref = t0 + n_ref * period
    near = np.abs((t - t_ref + 0.5 * period) % period - 0.5 * period) < WINDOW * duration
    ok = near & np.isfinite(y) & np.isfinite(dy) & (dy > 0)
    tt, yy, ee = t[ok], y[ok], dy[ok]
    out: dict[str, Any] = {"grid": {"t0": t0, "period": period, "duration": duration, "depth": depth},
                           "n_ref": n_ref, "points": int(ok.sum())}
    if ok.sum() < 10:
        return out | {"singular": True, "why": "too few points near the transits"}
    x0 = np.array([t_ref, period, duration, max(depth, 1e-6)])

    def resid(p):
        return (yy - trapezoid(tt, p[0], p[1], p[2], p[3])) / ee

    lo = [t_ref - 0.5 * duration, period * (1 - 1e-3), 0.3 * duration, 0.0]
    hi = [t_ref + 0.5 * duration, period * (1 + 1e-3), 3.0 * duration, 1.0]
    fit = least_squares(resid, x0, bounds=(lo, hi), x_scale=[duration * 0.1, period * 1e-5, duration * 0.1,
                                                              max(depth, 1e-6)])
    chi2 = float(np.sum(fit.fun ** 2))
    dof = max(len(yy) - 4, 1)
    red = chi2 / dof
    J = fit.jac
    try:
        cov = np.linalg.inv(J.T @ J) * max(red, 1.0)
    except np.linalg.LinAlgError:
        return out | {"singular": True, "why": "the normal matrix is not invertible"}
    var = np.diag(cov)
    T0, P, D, d = (float(v) for v in fit.x)
    span = float(tt.max() - tt.min())
    singular = (not np.all(np.isfinite(cov)) or np.any(var <= 0)
                or abs(P - period) * span / period > 0.5 * duration)
    return out | {"singular": bool(singular), "t0": T0, "period": P, "duration": D, "depth": d,
                  "cov": cov.tolist(), "chi2_reduced": red,
                  **({"why": "a variance not positive or the period moved too far"} if singular else {})}


def sigma_pred(fit: dict[str, Any], t: float) -> float:
    """The midpoint's uncertainty at time `t` (days). Pure."""
    n = np.round((t - fit["t0"]) / fit["period"])
    c = np.asarray(fit["cov"])
    return float(np.sqrt(max(c[0, 0] + n * n * c[1, 1] + 2 * n * c[0, 1], 0.0)))


def gate(fit: dict[str, Any], t_gaia: float = T_GAIA) -> dict[str, Any]:
    if fit.get("singular"):
        return {"outcome": "fit singular"}
    s = sigma_pred(fit, t_gaia)
    return {"outcome": "passes" if s <= TOLERANCE * fit["duration"] else OUTCOMES[1],
            "sigma_pred_hours": s * 24, "duration_hours": fit["duration"] * 24,
            "cycles": int(np.round((t_gaia - fit["t0"]) / fit["period"]))}


def refine_signal(cache: Path, method_path: Path, tic: int, variant: str, signal: dict[str, Any]) -> dict[str, Any]:
    """The fit on the curve the search saw (its searched sectors, prepared as the analysis prepared them)."""
    from ..analysis.read import files_of, read_star
    from ..analysis.run import load_method, prepare_series, stellar_row
    from ..records import RecordStore

    method, _ = load_method(method_path)
    s_cut, _ = read_star(cache, files_of(RecordStore(cache / "records"), tic, variant), method)
    s, flat, *_ = prepare_series(s_cut, method, stellar_row(cache, tic, variant), None)
    return refine(s.time, flat, s.flux_err, float(signal["period"]), float(signal["t0"]),
                  float(signal["duration_hours"]) / 24, float(signal.get("depth_ppm") or 0) / 1e6)


def run(cache: Path, method_path: Path, sample_key: str, batches: list[str], template: str) -> dict[str, Any]:
    """The gate over the shortlist (the first 20 of arm A or B) of the frozen rankings; sealed rows, public counts."""
    from collections import Counter

    from ..analysis.run import load_method
    from ..records import RecordStore
    from ..records.sealed import SealedLedger
    from .withheld import shortlist

    method, sha = load_method(method_path)
    name = method["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    counts: Counter = Counter()
    for b in batches:
        orders = {}
        for arm in ("A", "B"):
            rec = store.get("Ranking", f"{arm}/{name}/{b}/{template}")
            if rec is None:
                raise PermissionError(f"the ranking {arm}/{name}/{b}/{template} is not frozen")
            orders[arm] = list(rec.payload["order"])
        for pid, arms in shortlist(orders).items():
            p = sealed.get("Pseudonym", f"{b}/{pid.rsplit('-', 1)[0]}").payload
            tic, variant, n = int(p["kic"]), str(p["variant"]), int(pid.rsplit("-", 1)[1])
            sig = store.get("Signal", f"tess/{name}/{tic}/{variant}/{n}").payload
            fit = refine_signal(cache, method_path, tic, variant, sig)
            g = gate(fit)
            sealed.put("GaiaGateRow", f"{sample_key}/{name}/{b}/{pid}",
                       {"tic": tic, "variant": variant, "signal": n, "arms": sorted(arms), "fit": fit} | g)
            for arm in arms:
                counts[(arm, variant, g["outcome"])] += 1
    public = {"method": sha, "sample": sample_key, "batches": batches, "t_gaia_btjd": T_GAIA,
              "tolerance_durations": TOLERANCE, "ingress": INGRESS, "window": WINDOW,
              "counts": {f"{a}/{v}/{o}": k for (a, v, o), k in sorted(counts.items())}}
    store.put("GaiaGateResult", f"{sample_key}/{name}", public)
    return public
