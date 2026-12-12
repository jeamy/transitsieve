"""Combine short-period CUDA and long-period Astropy results before normalization."""
from dataclasses import dataclass
import numpy as np
from . import astropy_cpu
from .base import Plan, Spectrum


@dataclass(frozen=True)
class Banded:
    max_cuda_days: float
    memory_limit_mib: int = 4608
    period_batch_size: int = 2048

    def spectrum(self, t, y, dy, p, objective, oversample):
        from .. import cuda
        cut = int(np.searchsorted(p.periods, self.max_cuda_days, side="right"))
        parts = []
        for start, stop, gpu in ((0, cut, True), (cut, len(p.periods), False)):
            if start == stop:
                continue
            blocks = [(max(a, start) - start, min(b, stop) - start, k)
                      for a, b, k in p.blocks if a < stop and b > start]
            sub = Plan(p.periods[start:stop], p.durations, blocks, p.d_max)
            if gpu:
                parts.append(cuda.spectrum(t, y, dy, sub, objective, oversample,
                                           memory_limit_mib=self.memory_limit_mib, batch_size=self.period_batch_size))
            else:
                parts.append(astropy_cpu.spectrum(t, y, dy, sub, objective, oversample))
        return Spectrum(*(np.concatenate([getattr(part, field) for part in parts]) for field in Spectrum.__annotations__))
