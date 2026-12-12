"""The machine's limits for local runs (the user's rule, 2026-12-06): at most half of the cores, at most 80 % of the
processor.

`cores()` is the set of cores a run may use: the first half of those the process may run on. `pin()` binds the
calling process to them (children inherit it). `Throttle` holds the worker processes to `CPU_SHARE` of the time by
stopping them for the rest of each `period_s` (SIGSTOP/SIGCONT from the parent), so no core they use runs above it;
with half the cores, the machine as a whole stays at or under 40 %. Workers also run at nice 10.
"""

from __future__ import annotations

import os
import signal
import threading
from collections.abc import Callable, Iterable

# The rule holds for this machine. Another machine whose owner lifts it (the user for 192.168.1.174, 2026-12-12)
# sets TRANSITSIEVE_UNLIMITED=1 in its environment: every core, and of each core's time the share
# TRANSITSIEVE_CPU_SHARE gives (default the whole; 0.9 on 174 since 2026-12-12). Without the first the second is
# ignored. Never set either here.
UNLIMITED = os.environ.get("TRANSITSIEVE_UNLIMITED") == "1"
CORE_SHARE = 1.0 if UNLIMITED else 0.5  # of the cores the process may use
CPU_SHARE = float(os.environ.get("TRANSITSIEVE_CPU_SHARE", "1.0")) if UNLIMITED else 0.8  # of each core's time
if not 0 < CPU_SHARE <= 1:
    raise ValueError(f"TRANSITSIEVE_CPU_SHARE in (0, 1], not {CPU_SHARE}")
NICE = 10


def cores() -> list[int]:
    allowed = sorted(os.sched_getaffinity(0))
    return allowed[: max(1, int(len(allowed) * CORE_SHARE))]


def max_workers() -> int:
    return len(cores())


def pin() -> list[int]:
    use = cores()
    os.sched_setaffinity(0, use)
    return use


def worker_init() -> None:
    """For a worker process: one thread for numeric libraries, a lower priority."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    current = os.nice(0)
    if current < NICE:  # to NICE, not by it: a worker of a parent that called this already is at NICE
        os.nice(NICE - current)


class Throttle:
    """Stops the processes `pids()` names for (1 - share) of every period; run as a context manager."""

    def __init__(self, pids: Callable[[], Iterable[int]], share: float = CPU_SHARE, period_s: float = 0.1):
        if not 0 < share <= 1:
            raise ValueError("share in (0, 1]")
        self.pids, self.share, self.period = pids, share, period_s
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)

    def _signal(self, sig: int) -> None:
        for pid in list(self.pids()):
            try:
                os.kill(pid, sig)
            except ProcessLookupError:
                pass

    def _run(self) -> None:
        while not self._stop.is_set():
            if self._stop.wait(self.period * self.share):
                break
            self._signal(signal.SIGSTOP)
            self._stop.wait(self.period * (1 - self.share))
            self._signal(signal.SIGCONT)
        self._signal(signal.SIGCONT)

    def __enter__(self) -> "Throttle":
        if self.share < 1:
            self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        self._stop.set()
        if self._thread.is_alive():
            self._thread.join()
        self._signal(signal.SIGCONT)
