"""The cap of arm B on the Phase 3 evaluation field (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md,
decision 10 of 20 December 2026): 4 USD a batch (each run file's `cap_usd`) and at most `CAP_USD` (40 USD) over a
method's eight evaluation batches and its one replacement, through the installation's API key, not a subscription's
sign-in.

Before the first call of a run on an evaluation batch (`<method>-e1` to `-e8`, `-r1`), `admit` sums what the method's
evaluation runs of arm B have booked (`ArmBCall` records of their ledgers) and adds what this run may still spend; a run
that would pass the cap writes a `Phase3BudgetStop` record and never starts, one that fits writes a
`Phase3BudgetCheck` first.
"""

from __future__ import annotations

import re
import secrets
import time
from typing import Any

from ..records import RecordStore

CAP_USD = 40.0
PATTERN = re.compile(r"^(?P<method>tess-\d+)-(e[1-8]|r1)$")


class BudgetStop(RuntimeError):
    pass


def method_of(dossier_batch: str) -> str | None:
    """The method of a Phase 3 evaluation batch, or None for any other batch."""
    m = PATTERN.match(dossier_batch)
    return m.group("method") if m else None


def spent(store: RecordStore, method: str) -> dict[str, float]:
    """What each arm B run on the method's evaluation batches has booked, by its ledger name (`B/<run>`)."""
    runs = {f"B/{r.payload['run']}" for r in store.records("ArmBPlan")
            if method_of(r.payload.get("batch", "")) == method}
    out = {run: 0.0 for run in sorted(runs)}
    for r in store.records("ArmBCall"):
        if r.payload.get("run") in out:
            out[r.payload["run"]] += float(r.payload["usd"])
    return out


def admit(store: RecordStore, *, batch: str, run: str, reserve_usd: float, subscription: bool,
          clock=time.time) -> dict[str, Any]:
    method = method_of(batch)
    if method is None:
        raise ValueError(f"{batch!r} is no Phase 3 evaluation batch")
    if reserve_usd < 0:
        raise ValueError("a reserve is not negative")
    s = spent(store, method)
    total = sum(s.values())
    payload = {"batch": batch, "run": run, "method": method, "cap_usd": CAP_USD, "spent_usd": round(total, 6),
               "reserve_usd": round(reserve_usd, 6), "after_usd": round(total + reserve_usd, 6),
               "runs": {k: round(v, 6) for k, v in s.items()}, "subscription": subscription, "at": clock()}
    why = None
    if subscription:
        why = "a Phase 3 evaluation run of arm B goes through an API key, not a subscription's sign-in"
    elif total + reserve_usd > CAP_USD:
        why = (f"the cap of {method}'s evaluation batches: {total:.4f} USD booked, this run may add "
               f"{reserve_usd:.4f}, the cap is {CAP_USD:.2f} USD")
    if why:
        store.put("Phase3BudgetStop", f"{run}/{int(payload['at'] * 1000)}-{secrets.token_hex(4)}", payload | {"why": why})
        raise BudgetStop(why)
    store.put("Phase3BudgetCheck", f"{run}/{int(payload['at'] * 1000)}-{secrets.token_hex(4)}", payload)
    return payload
