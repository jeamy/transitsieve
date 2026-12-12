"""Optional native CUDA BLS library, loaded only for --backend cuda."""
import ctypes
import sys
from functools import cache
from pathlib import Path

import numpy as np

from .backends.base import Plan, Spectrum
from .timing import record


@cache
def library() -> ctypes.CDLL:
    path = Path(sys.prefix) / "lib/transitsieve/bls.so"
    try:
        lib = ctypes.CDLL(str(path))
    except OSError as exc:
        raise RuntimeError(f"CUDA backend unavailable: {exc}; build it as described in README.md") from exc
    doubles = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
    integers = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
    integer, scalar = ctypes.c_int, ctypes.c_double
    if not hasattr(lib, "bls_v2"):
        raise RuntimeError("rebuild the CUDA backend with scripts/build-cuda.sh")
    lib.bls_v2.argtypes = [doubles, doubles, doubles, integer, doubles, integer, integers, integer,
                        integer, scalar, scalar, scalar, integer, doubles, integer, integer, doubles]
    lib.bls_v2.restype = ctypes.c_char_p
    lib.bls_check.argtypes = []
    lib.bls_check.restype = ctypes.c_char_p
    error = lib.bls_check()
    if error:
        raise RuntimeError(f"CUDA BLS unavailable: {error.decode()}")
    return lib


def check_device() -> None:
    library()


def spectrum(t: np.ndarray, y: np.ndarray, dy: np.ndarray | None, plan: Plan,
             objective: str, oversample: int, *, memory_limit_mib=4608, batch_size=2048) -> Spectrum:
    if objective not in ("likelihood", "snr") or oversample < 1:
        raise ValueError("invalid BLS objective or oversample")
    lib = library()
    if t.ndim != 1 or t.shape != y.shape or (dy is not None and dy.shape != t.shape):
        raise ValueError("CUDA BLS requires one-dimensional arrays of equal length")
    if len(t) == 0 or len(t) >= np.iinfo(np.int32).max - 32 or not np.isfinite(t).all():
        raise ValueError("CUDA BLS requires a nonempty finite time series within the 32-bit index range")
    t = np.asarray(t, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    epoch = np.min(t)
    times = np.ascontiguousarray(t - epoch, dtype=np.float64)
    weights = np.ones_like(times) if dy is None else 1 / np.ascontiguousarray(dy, dtype=np.float64)**2
    flux = np.ascontiguousarray((y - np.median(y)) * weights)
    # The reference C routine sums in cadence order, including for the totals.
    total_y = np.cumsum(flux)[-1]
    total_w = np.cumsum(weights)[-1]
    fits = np.empty((len(plan.periods), 4))
    for start, stop, count in plan.blocks:
        periods = np.ascontiguousarray(plan.periods[start:stop], dtype=np.float64)
        durations = plan.durations[:count]
        durations = durations[durations < periods[0]]
        if not len(durations) or not np.isfinite(durations).all() or durations.min() <= 0:
            raise ValueError("CUDA BLS requires positive finite transit durations shorter than the trial period")
        step = durations.min() / oversample
        if (not np.isfinite(periods).all() or periods.min() <= 0
                or periods.max() / step + oversample + 65 >= np.iinfo(np.int32).max):
            raise ValueError("CUDA BLS phase grid exceeds its supported size")
        widths = np.floor(durations / step + 0.5).astype(np.int32)
        stats = np.zeros(3)
        error = lib.bls_v2(times, flux, weights, len(times), periods, len(periods), widths, len(widths),
                        oversample, step, total_y, total_w, objective == "likelihood", fits[start:stop], memory_limit_mib, batch_size, stats)
        if error:
            raise RuntimeError(f"CUDA BLS: {error.decode()}")
        record("cuda", kernel_s=stats[0], allocation_retries=int(stats[1]), device_bytes=int(stats[2]),
               periods=len(periods), min_days=periods[0], max_days=periods[-1])
    power, duration, phase, depth = fits.T
    return Spectrum(power, duration, phase + epoch, depth)
