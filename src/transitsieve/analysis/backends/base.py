"""Spectrum contract: one FP64 result per trial period, in grid order; times and durations in days."""
from dataclasses import dataclass
from typing import Protocol, Any
import numpy as np


@dataclass
class Plan:
    periods: np.ndarray
    durations: np.ndarray
    blocks: list[tuple[int, int, int]]  # (start, stop, number of durations allowed)
    d_max: float

    def describe(self) -> dict[str, Any]:
        return {"periods": int(len(self.periods)), "durations": [round(float(d) * 24, 4) for d in self.durations],
                "blocks": len(self.blocks), "d_max_hours": round(self.d_max * 24, 4)}


@dataclass
class Spectrum:
    power: np.ndarray
    duration: np.ndarray
    transit_time: np.ndarray
    depth: np.ndarray


class SpectrumBackend(Protocol):
    def spectrum(self, t: np.ndarray, y: np.ndarray, dy: np.ndarray | None, p: Plan,
                 objective: str, oversample: int) -> Spectrum: ...
