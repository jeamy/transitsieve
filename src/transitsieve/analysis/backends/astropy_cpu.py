import numpy as np
from astropy.timeseries import BoxLeastSquares
from .base import Plan, Spectrum


def spectrum(t, y, dy, p: Plan, objective: str, oversample: int) -> Spectrum:
    bls = BoxLeastSquares(t, y, dy)
    parts = []
    for a, b, k in p.blocks:
        durs = p.durations[:k]
        durs = durs[durs < p.periods[a]]  # astropy: every duration shorter than every period of the call
        r = bls.power(p.periods[a:b], durs, objective=objective, oversample=oversample)
        parts.append((np.asarray(r.power), np.asarray(r.duration), np.asarray(r.transit_time), np.asarray(r.depth)))
    return Spectrum(*(np.concatenate([x[i] for x in parts]) for i in range(4)))
