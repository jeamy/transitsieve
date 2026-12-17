"""The comparison's cap across arms B and C (preregistrations/phase2/, "Budget", decision 4; review R-B2).

Arm B's ledger holds one run under its own cap, and FORUM holds one arm C run under its budget. Neither sees the
comparison's cap of EUR 60 over all Phase 2 runs of both arms. This module does: before every paid Phase 2 run,
`admit` adds up what the comparison has spent or committed, adds what the new run may cost at most, and compares
the sum with the cap converted at the frozen ECB reference rate. A run that would cross the cap is refused with a
`Phase2BudgetStop` record and never started; a run that fits writes a `Phase2BudgetCheck` record first.

A run is part of the comparison by its dossier batch: one of `p2-1` to `p2-8` or the replacement `p2-r1`. So the
check cannot be skipped by a flag, and runs on development batches never count.

What counts:

- arm B: every `ArmBCall` of a run whose `ArmBPlan` names a Phase 2 batch, at its booked `usd` (a call sent without
  a reply at its worst case, as the ledger books it);
- arm C: per batch journal whose frozen config names a Phase 2 batch, the run's `costUsd` from the `report` step
  once it ended, and the run's whole `budget_usd` while it is started or its start is uncertain;
- the new run: arm B its run's cap less what that run has spent already (a resume), arm C its `budget_usd`.

The rate is a `Phase2Rate` record (`eur-usd`): USD per EUR, the ECB reference rate of the day batch 1 starts,
written once by `transitsieve phase2 rate`. Without it every paid Phase 2 run is refused.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

from ..records import RecordStore

CAP_EUR = 60.0
# draw.py's BATCHES and REPLACEMENT, spelt out so arm B need not import the draw (tests/test_phase2.py holds them equal)
PHASE2_BATCHES = frozenset([f"p2-{i}" for i in range(1, 9)] + ["p2-r1"])
RATE_TYPE, RATE_KEY = "Phase2Rate", "eur-usd"
CHECK, STOP = "Phase2BudgetCheck", "Phase2BudgetStop"


class BudgetStop(Exception):
    """The run would cross the comparison's cap, or the cap cannot be computed (no frozen rate)."""


def is_phase2(dossier_batch: str) -> bool:
    return dossier_batch in PHASE2_BATCHES


def set_rate(store: RecordStore, usd_per_eur: float, date: str) -> str:
    """Freezes the rate once; a second call with another rate stops on a DigestConflict."""
    if not 0.5 < usd_per_eur < 2.0:
        raise ValueError(f"an implausible EUR-USD rate: {usd_per_eur}")
    return store.put(RATE_TYPE, RATE_KEY, {"usd_per_eur": usd_per_eur, "date": date,
                                           "source": "ECB euro foreign exchange reference rate, USD"})


def cap_usd(store: RecordStore) -> float:
    rec = store.get(RATE_TYPE, RATE_KEY)
    if rec is None:
        raise BudgetStop("no frozen EUR-USD rate: run `transitsieve phase2 rate` with the ECB reference rate of "
                         "the day batch 1 starts")
    return round(CAP_EUR * float(rec.payload["usd_per_eur"]), 6)


def arm_b(store: RecordStore) -> dict[str, float]:
    """What each Phase 2 run of arm B has spent, by its ledger name (`B/<run>`)."""
    runs = {f"B/{r.payload['run']}" for r in store.records("ArmBPlan") if is_phase2(r.payload.get("batch", ""))}
    out = {run: 0.0 for run in sorted(runs)}
    for r in store.records("ArmBCall"):
        if r.payload.get("run") in out:
            out[r.payload["run"]] += float(r.payload["usd"])
    return out


def arm_c(store: RecordStore) -> dict[str, float]:
    """What each Phase 2 batch of arm C has spent or holds committed, by its batch key."""
    steps = {r.key: r.payload for r in store.records("JournalStep")}
    out: dict[str, float] = {}
    for key, payload in steps.items():
        if not key.endswith("/freeze/intent"):
            continue
        cfg = payload.get("config", {})
        if not is_phase2(cfg.get("dossier_batch", "")):
            continue
        batch = cfg["batch"]
        report = steps.get(f"{batch}/report/outcome")
        if report is not None:
            usage = (report.get("run") or {}).get("usage") or {}
            cost = usage.get("costUsd")
            # an ended run without a reported cost counts at its whole budget: never less than it may have spent
            out[batch] = float(cost) if cost is not None else float(cfg["budget_usd"])
        elif f"{batch}/run/intent" in steps:
            out[batch] = float(cfg["budget_usd"])
        else:
            out[batch] = 0.0
    return out


@dataclass
class Spent:
    arm_b: dict[str, float]
    arm_c: dict[str, float]

    @property
    def total(self) -> float:
        return sum(self.arm_b.values()) + sum(self.arm_c.values())


def spent(store: RecordStore) -> Spent:
    return Spent(arm_b(store), arm_c(store))


def admit(store: RecordStore, *, arm: str, batch: str, run: str, reserve_usd: float,
          clock=time.time) -> dict[str, Any]:
    """Admits a paid run of `arm` ("B" or "C") on Phase 2 batch `batch`, whose cost is at most `reserve_usd` beyond
    what the comparison has booked already (`run`'s own spending included there). Writes the check, or the stop and
    raises `BudgetStop`."""
    if arm not in ("B", "C"):
        raise ValueError(f"arm B or C, not {arm!r}")
    if not is_phase2(batch):
        raise ValueError(f"{batch!r} is no Phase 2 batch")
    if reserve_usd < 0:
        raise ValueError("a reserve is not negative")
    s = spent(store)
    own = s.arm_b.get(run, 0.0) if arm == "B" else s.arm_c.get(run, 0.0)
    try:
        cap = cap_usd(store)
    except BudgetStop as e:
        _write(store, STOP, arm, batch, {"run": run, "why": str(e), "at": clock()})
        raise
    payload = {"arm": arm, "batch": batch, "run": run, "cap_eur": CAP_EUR, "cap_usd": cap,
               "spent_usd": round(s.total, 6), "own_usd": round(own, 6), "reserve_usd": round(reserve_usd, 6),
               "after_usd": round(s.total + reserve_usd, 6),
               "arm_b": {k: round(v, 6) for k, v in s.arm_b.items()},
               "arm_c": {k: round(v, 6) for k, v in s.arm_c.items()}, "at": clock()}
    if s.total + reserve_usd > cap:
        why = (f"the comparison's cap: {s.total:.4f} USD spent or committed, this run may add {reserve_usd:.4f}, "
               f"the cap is {cap:.2f} USD (EUR {CAP_EUR:.0f})")
        _write(store, STOP, arm, batch, payload | {"why": why})
        raise BudgetStop(why)
    _write(store, CHECK, arm, batch, payload)
    return payload


def _write(store: RecordStore, type_: str, arm: str, batch: str, payload: dict) -> str:
    n = sum(1 for r in store.records(type_) if r.key.startswith(f"{arm}/{batch}/"))
    key = f"{arm}/{batch}/{n}"
    store.put(type_, key, payload)
    return key
