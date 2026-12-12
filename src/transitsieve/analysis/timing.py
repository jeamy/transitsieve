"""Per-curve measurements, outside scientific digests."""
from contextlib import contextmanager
from contextvars import ContextVar
from time import perf_counter, process_time

_current = ContextVar("analysis_timings", default=None)


@contextmanager
def collect():
    records = []
    token = _current.set(records)
    try:
        yield records
    finally:
        _current.reset(token)


def record(stage, **values):
    records = _current.get()
    if records is not None:
        records.append({"stage": stage, **values})


@contextmanager
def timed(stage, **values):
    wall, cpu = perf_counter(), process_time()
    try:
        yield
    finally:
        record(stage, wall_s=perf_counter() - wall, cpu_s=process_time() - cpu, **values)
