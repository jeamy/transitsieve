"""Local transit injections into ordinary DR25 flux, the fallback for INJ1 (pilot plan; implementation plan T3).

Used only when NASA's pixel-level INJ1 curves cannot be had for a star (the 40-star test fetched them, so this cohort is
not made there); scored apart from INJ1, since a flux-level injection tests neither the pixels nor off-target
localization. The model is a circular orbit with quadratic limb darkening in the small-planet approximation (Mandel
& Agol 2002, section 5: the occulted area times the stellar intensity under the planet, which at the limb is taken
at the middle of the occulted chord), averaged over the long cadence's 29.4 minutes by supersampling. The flux is
multiplied before preprocessing. The parameters are drawn from a named seed stream per star and belong in the sealed
ledger; this module neither reads nor writes it.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np

from ..analysis.search import G_AU3_MSUN_D2, RSUN_AU

LONG_CADENCE_DAYS = 29.4243885 / 1440
U1, U2 = 0.40, 0.26  # quadratic limb darkening for a Sun-like star in the Kepler band (approximate, fixed)


@dataclass
class Injection:
    period: float  # days
    t0: float  # BKJD of a mid-transit
    ror: float  # planet over star radius
    b: float  # impact parameter
    a_rs: float  # semi-major axis over star radius
    u1: float = U1
    u2: float = U2

    def as_record(self) -> dict:
        return asdict(self) | {"model": "small-planet quadratic, circular", "supersample": 7}

    def duration_days(self) -> float:
        """First to fourth contact."""
        x = np.sqrt(max((1 + self.ror) ** 2 - self.b ** 2, 0.0)) / (self.a_rs * np.sqrt(1 - (self.b / self.a_rs) ** 2))
        return float(self.period / np.pi * np.arcsin(min(1.0, x)))


def _overlap(z: np.ndarray, p: float) -> np.ndarray:
    """The area of a disk of radius p at distance z from the centre of the unit disk that lies on it, over pi p^2."""
    z = np.asarray(z, float)
    out = np.zeros_like(z)
    inside = z <= 1 - p
    out[inside] = 1.0
    part = (z > 1 - p) & (z < 1 + p)
    zz = z[part]
    k0 = np.arccos(np.clip((p ** 2 + zz ** 2 - 1) / (2 * p * zz), -1, 1))
    k1 = np.arccos(np.clip((1 - p ** 2 + zz ** 2) / (2 * zz), -1, 1))
    area = p ** 2 * k0 + k1 - 0.5 * np.sqrt(np.clip(4 * zz ** 2 - (1 + zz ** 2 - p ** 2) ** 2, 0, None))
    out[part] = area / (np.pi * p ** 2)
    return out


def _intensity(r: np.ndarray, u1: float, u2: float) -> np.ndarray:
    mu = np.sqrt(np.clip(1 - r ** 2, 0, None))
    return 1 - u1 * (1 - mu) - u2 * (1 - mu) ** 2


def relative_flux(t: np.ndarray, inj: Injection, supersample: int = 7) -> np.ndarray:
    offsets = (np.arange(supersample) + 0.5) / supersample - 0.5
    tt = (np.asarray(t, float)[:, None] + offsets[None, :] * LONG_CADENCE_DAYS).ravel()
    theta = 2 * np.pi * (tt - inj.t0) / inj.period
    cos_i = inj.b / inj.a_rs
    z = inj.a_rs * np.sqrt(np.sin(theta) ** 2 + (cos_i * np.cos(theta)) ** 2)
    front = np.cos(theta) > 0
    p = inj.ror
    r = np.where(z <= 1 - p, z, np.clip((z - p + 1) / 2, 0, 1))
    mean = 1 - inj.u1 / 3 - inj.u2 / 6
    drop = p ** 2 * _overlap(z, p) * _intensity(r, inj.u1, inj.u2) / mean
    flux = 1 - np.where(front, drop, 0.0)
    return flux.reshape(len(t), supersample).mean(axis=1)


def a_over_rs(period: float, radius: float, mass: float) -> float:
    a = (G_AU3_MSUN_D2 * mass * period ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
    return float(a / (radius * RSUN_AU))


def draw(rng: np.random.Generator, t_start: float, star: dict | None, *, period=(0.5, 100.0), ror=(0.005, 0.1),
         b_max: float = 0.9) -> Injection:
    """Period and radius ratio log-uniform, impact parameter uniform, the first epoch uniform in the first period;
    a/R* from the star's radius and mass (the Sun's where the table has none)."""
    radius = (star or {}).get("radius") or 1.0
    mass = (star or {}).get("mass") or 1.0
    P = float(np.exp(rng.uniform(np.log(period[0]), np.log(period[1]))))
    k = float(np.exp(rng.uniform(np.log(ror[0]), np.log(ror[1]))))
    b = float(rng.uniform(0, b_max))
    t0 = float(t_start + rng.uniform(0, P))
    return Injection(P, t0, k, b, max(a_over_rs(P, radius, mass), 1.5))
