"""The spending cap of Phase 5 (docs/phase5-plan-simplified-2026-12-26.md): the owner's 130 USD, of which 20 are kept for
the FORUM review, so all runs of arm B on Phase 5 batches together may book at most `CAP_USD` (110 USD).

As in Phase 3 (`phase3/budget.py`): before a run's first call `admit` adds what every Phase 5 run has booked and what
this run may still spend under its own cap, and for an evaluation batch the allowance of the drift checks still to come. A run that would pass the cap, or whose model access is a subscription's
sign-in, writes a `Phase5BudgetStop` record and never starts. Batches are run one after the other.
"""

from __future__ import annotations

import re
import secrets
import time
from typing import Any

from ..records import RecordStore

CAP_USD = 110.0
DRIFT_RUNS, DRIFT_USD = ("B/p5-drift-1", "B/p5-drift-2", "B/p5-drift-3"), 4.0
PATTERN = re.compile(r"^p5(dev)?-[1-9][0-9]?$")  # p5dev-<n>: the open rehearsal; p5-<n>: the evaluation


class BudgetStop(RuntimeError):
    pass


def is_phase5(dossier_batch: str) -> bool:
    return PATTERN.match(dossier_batch) is not None


def spent(store: RecordStore) -> dict[str, float]:
    """What each arm B run on a Phase 5 batch has booked, by its ledger name (`B/<run>`)."""
    out = {f"B/{r.payload['run']}": 0.0 for r in store.records("ArmBPlan") if is_phase5(r.payload.get("batch", ""))}
    for r in store.records("ArmBCall"):
        if r.payload.get("run") in out:
            out[r.payload["run"]] += float(r.payload["usd"])
    return out


def admit(store: RecordStore, *, batch: str, run: str, reserve_usd: float, subscription: bool,
          clock=time.time) -> dict[str, Any]:
    if not is_phase5(batch):
        raise ValueError(f"{batch!r} is no Phase 5 batch")
    if reserve_usd < 0:
        raise ValueError("a reserve is not negative")
    booked = spent(store)
    total = sum(booked.values())
    if not batch.startswith("p5dev-"):
        reserve_usd += DRIFT_USD * sum(run not in booked for run in DRIFT_RUNS)
    payload = {"batch": batch, "run": run, "cap_usd": CAP_USD, "spent_usd": round(total, 6),
               "reserve_usd": round(reserve_usd, 6), "subscription": subscription, "at": clock()}
    why = None
    if subscription:
        why = "a Phase 5 run of arm B goes through an API key, not a subscription's sign-in"
    elif total + reserve_usd > CAP_USD:
        why = f"{total:.4f} USD booked, this run may add {reserve_usd:.4f}, the cap of Phase 5 is {CAP_USD:.2f} USD"
    key = f"{run}/{int(payload['at'] * 1000)}-{secrets.token_hex(4)}"
    if why:
        store.put("Phase5BudgetStop", key, payload | {"why": why})
        raise BudgetStop(why)
    store.put("Phase5BudgetCheck", key, payload)
    return payload
