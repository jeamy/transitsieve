"""The BLS sieve (implementation plan T2; pilot plan, flow step 2).

**Grid.** The frequency step keeps a transit inside its box over the whole span: a step df shifts the last transit by
about df*P*T against the first, so df <= D_min / (OS * P * T), that is df = D_min * f / (OS * T). With the method's
fixed D_min this is a logarithmic grid (decided 2026-12-06 over Ofir's f^(1/3) grid, which saves periods only with
a floor that grows like P^(1/3) and then misses grazing transits). T is the star's own span.

**Durations.** A logarithmic set from D_min up; at each period only those up to the ceiling: 2 * D_circ(P, R*, M*)
from the stellar table (the method's fallback where radius or mass is missing) and a quarter of the period. As the
allowed set only grows with the period, the grid is searched in blocks with one duration set each (astropy's BLS
takes one set per call and needs every duration shorter than every period of the call).

**Sieve.** The peak of the power spectrum is a candidate when its SDE = (peak - mean) / std reaches the threshold;
its transits are masked with a buffer and the search runs again, up to K_max candidates. A peak at the period of a
candidate already found is a repeat of it (a signal the mask did not cover, such as a systematic whose period
wanders): masked as well and kept as that candidate's alias, it fills no K_max slot; the passes end at `max_passes`.
Aliases (P/3, P/2, 2P, 3P) sharing transit epochs are merged into the stronger candidate afterwards.

**Normalized spectrum** (kepler-2, `spectrum_block` set): the raw power rises towards long periods, where few transits
let noise and systematics fit a box, so in kepler-1 peaks at 65 and 92 d outranked a 0.85 d planet. The power is
divided into blocks of `spectrum_block` consecutive periods (equal ratios of period on this grid), each block's median
and MAD (scaled to a standard deviation, at least `spectrum_mad_floor` times the median of the blocks' MADs) are
interpolated between the block centres, and the peak and its SDE are taken from (power - median) / MAD. The raw SDE at
that peak is kept beside it. `repeat_tolerance`, where set, replaces the harmonic tolerance for repeats.
"""

from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass, field
from typing import Any

import numpy as np
from .backends.base import Plan, Spectrum
from .timing import timed

G_AU3_MSUN_D2 = 2.9591220828559e-4  # G in AU^3 / (Msun d^2)
RSUN_AU = 0.00465047


def d_circ_days(period: np.ndarray, radius: float, mass: float) -> np.ndarray:
    """The central transit duration of a circular orbit: P/pi * arcsin(R*/a)."""
    a = (G_AU3_MSUN_D2 * mass * np.asarray(period) ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
    return np.asarray(period) / np.pi * np.arcsin(np.minimum(1.0, radius * RSUN_AU / a))


def ceiling_days(period: np.ndarray, method: dict[str, Any], star: dict[str, Any] | None) -> np.ndarray:
    g = method["grid"]
    period = np.asarray(period, float)
    if star and star.get("radius") and star.get("mass"):
        cap = g["duration_cap_dcirc"] * d_circ_days(period, star["radius"], star["mass"])
    else:
        cap = np.full_like(period, g["duration_max_hours_fallback"] / 24)
    return np.minimum(cap, g["duration_max_duty"] * period)


def durations_days(method: dict[str, Any], d_max: float) -> np.ndarray:
    g = method["grid"]
    lo = g["duration_min_hours"] / 24
    n = max(1, int(np.ceil(np.log2(d_max / lo) * g["durations_per_octave"]))) + 1
    return np.geomspace(lo, max(d_max, lo), n)


def period_grid(method: dict[str, Any], span: float) -> np.ndarray:
    g = method["grid"]
    d_min = g["duration_min_hours"] / 24
    ratio = 1 - d_min / (g["oversampling"] * span)
    f_max, f_min = 1 / g["period_min_days"], 1 / g["period_max_days"]
    n = int(np.floor(np.log(f_min / f_max) / np.log(ratio))) + 1
    f = f_max * ratio ** np.arange(n)
    return np.sort(1 / f)


def plan(method: dict[str, Any], span: float, star: dict[str, Any] | None) -> Plan:
    periods = period_grid(method, span)
    ceil = ceiling_days(periods, method, star)
    lo = method["grid"]["duration_min_hours"] / 24
    d_max = float(max(ceil.max(), lo))
    durs = durations_days(method, d_max)
    allowed = np.searchsorted(durs, ceil, side="right")
    allowed = np.maximum(allowed, 1)  # the floor is always searched
    allowed = np.maximum.accumulate(allowed)  # monotonic, so blocks are contiguous
    blocks, start = [], 0
    for i in range(1, len(periods) + 1):
        if i == len(periods) or allowed[i] != allowed[start]:
            blocks.append((start, i, int(allowed[start])))
            start = i
    return Plan(periods, durs, blocks, d_max)


def spectrum(t: np.ndarray, y: np.ndarray, dy: np.ndarray | None, p: Plan, objective: str,
             oversample: int = 10, *, backend: str = "cpu") -> Spectrum:
    """`oversample`: astropy's phase bins per shortest duration of a call (its default 10; `grid.bls_oversample`)."""
    from .backends import astropy_cpu

    if backend == "cpu":
        adapter = astropy_cpu
    elif backend == "cuda":
        from . import cuda as adapter
    elif hasattr(backend, "spectrum"):
        adapter = backend
    else:
        raise ValueError(f"unknown search backend: {backend}")
    result = adapter.spectrum(t, y, dy, p, objective, oversample)
    if any(v.shape != p.periods.shape for v in vars(result).values()):
        raise ValueError("incomplete BLS spectrum")
    return result


def normalized(power: np.ndarray, block: int, floor: float) -> np.ndarray:
    """(power - local median) / local MAD, both from blocks of `block` periods, interpolated between block centres."""
    n = len(power)
    edges = np.linspace(0, n, max(1, n // block) + 1).astype(int)
    centres, med, mad = [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        x = power[a:b]
        m = float(np.median(x))
        centres.append(0.5 * (a + b - 1))
        med.append(m)
        mad.append(1.4826 * float(np.median(np.abs(x - m))))
    mad_a = np.asarray(mad)
    mad_a = np.maximum(mad_a, floor * float(np.median(mad_a)))
    idx = np.arange(n)
    return (power - np.interp(idx, centres, med)) / np.interp(idx, centres, mad_a)


def sde(power: np.ndarray, i: int) -> float:
    spread = power.std()
    return float((power[i] - power.mean()) / spread) if spread > 0 else 0.0


def in_transit(t: np.ndarray, period: float, t0: float, half_width: float) -> np.ndarray:
    phase = (t - t0 + 0.5 * period) % period - 0.5 * period
    return np.abs(phase) < half_width


@dataclass
class Candidate:
    period: float
    t0: float
    duration: float
    depth: float
    power: float
    sde: float
    pass_: int
    aliases: list[dict[str, Any]] = field(default_factory=list)
    sde_raw: float | None = None  # kepler-2: the SDE of the raw spectrum at the normalized spectrum's peak


def sieve(t: np.ndarray, y: np.ndarray, dy: np.ndarray | None, p: Plan, method: dict[str, Any], *,
          backend: str = "cpu", trace: dict | None = None) -> tuple[list[Candidate], int]:
    """The candidates and the number of BLS passes run."""
    s = method["search"]
    keep = np.isfinite(y)
    found: list[Candidate] = []
    passes = 0
    reason = "candidate_cap"
    if trace is not None:
        trace.update(peaks=[], threshold=s["sde_threshold"])
    while len(found) < s["k_max"] and passes < s.get("max_passes", s["k_max"]):
        if not keep.any():  # the masks took every cadence (KIC 10286253: a binary at 2.24 d, 4 passes of 6 to 12 h)
            reason = "empty_mask"
            break
        passes += 1
        with timed("spectrum", pass_number=passes, periods=len(p.periods)):
            spec = spectrum(t[keep], y[keep], None if dy is None else dy[keep], p, s["objective"],
                        method["grid"].get("bls_oversample", 10), backend=backend)
        raw = None
        if "spectrum_block" in s:
            with timed("normalization"), np.errstate(divide="ignore", invalid="ignore"):
                z = normalized(spec.power, s["spectrum_block"], s["spectrum_mad_floor"])
            if not np.isfinite(z).all():
                # the masks left blocks of constant power, so a MAD of zero (4050047 scr3 under kepler-3: a 0.51 d
                # signal and its repeats); the same stop as masks that took every cadence, which a NaN level reached
                # before, so no record changes
                reason = "invalid_spectrum"
                break
            i = int(np.argmax(z))
            level, raw = sde(z, i), sde(spec.power, i)
        else:
            i = int(np.argmax(spec.power))
            level = sde(spec.power, i)
        if not np.isfinite(level) or level < s["sde_threshold"]:
            reason = "below_threshold" if np.isfinite(level) else "invalid_spectrum"
            if trace is not None and np.isfinite(level):
                trace["stop_sde"] = level
            break
        c = Candidate(float(p.periods[i]), float(spec.transit_time[i]), float(spec.duration[i]), float(spec.depth[i]),
                      float(spec.power[i]), level, passes, sde_raw=raw)
        with timed("masking"):
            keep &= ~in_transit(t, c.period, c.t0, c.duration * (0.5 + s["mask_buffer"]))
        tol = s.get("repeat_tolerance", s["harmonic_tolerance"])
        same = next((f for f in found if abs(c.period / f.period - 1) <= tol), None)
        repeat = same is not None and "max_passes" in s
        if trace is not None:
            trace["peaks"].append({"candidate": asdict(c), "index": i, "repeat": same.pass_ if repeat else None,
                                   "count": len(found) + int(not repeat),
                                   "mask": hashlib.sha256(np.packbits(keep).tobytes()).hexdigest()})
        if repeat:
            alias = {"period": c.period, "t0": c.t0, "ratio": 1.0, "sde": c.sde, "pass": c.pass_, "repeat": True}
            if raw is not None:
                alias["sde_raw"] = raw
            same.aliases.append(alias)
            continue
        found.append(c)
    if trace is not None:
        if reason == "candidate_cap" and len(found) < s["k_max"]:
            reason = "pass_cap"
        trace.update(stop=reason, passes=passes)
    return merge_aliases(found, method), passes


def merge_aliases(found: list[Candidate], method: dict[str, Any]) -> list[Candidate]:
    """A weaker candidate whose period is a harmonic of a stronger one's and whose transits fall on its transits
    (within `harmonic_epoch_tolerance` durations) is folded into the stronger as an alias."""
    s = method["search"]
    order = sorted(found, key=lambda c: -c.sde)
    kept: list[Candidate] = []
    for c in order:
        host = None
        for k in kept:
            ratio = c.period / k.period
            for h in s["harmonics"]:
                if abs(ratio / h - 1) <= s["harmonic_tolerance"]:
                    short = min(c.period, k.period)
                    off = (c.t0 - k.t0 + 0.5 * short) % short - 0.5 * short
                    if abs(off) <= s["harmonic_epoch_tolerance"] * max(c.duration, k.duration):
                        host = (k, h)
                        break
            if host:
                break
        if host:
            host[0].aliases.append({"period": c.period, "t0": c.t0, "ratio": host[1], "sde": c.sde, "pass": c.pass_})
        else:
            kept.append(c)
    return sorted(kept, key=lambda c: c.pass_)
