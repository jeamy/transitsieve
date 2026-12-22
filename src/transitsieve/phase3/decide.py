"""The Phase 3 decision on AI review for TESS (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, section 7;
the preregistration preregistrations/phase3/): arm B against arm A on a frozen method's evaluation batches
(seven of tess-0, six of tess-4: `eval_batches.BATCHES`, deviation 2).

What it reads, in this order, and refuses on:

1. the rankings `A/<method>/<batch>/<template>` and `B/<method>/<batch>/<template>` of the batches `<method>-e1`
   to `-e<n>`, one of them replaced by `<method>-r1` where the preregistration's replacement rule applied
   (`--replaced`); each pair the same signals;
2. the opening: a `Phase3ArmOpening` record `<method>` in the sealed ledger with the digests of all these rankings,
   written before any label is read; written once, a later run is refused unless the rankings are the same ones;
3. the labels: the evaluation field's `EvaluationRow`s of the method under the evaluator `--evaluator` (the digest the
   preregistration fixes), the batches' pseudonyms.

A **reference positive** is Phase 2's: the strict match of an injected train (`inj`) or of a catalogue train on a
star of the confirmed stratum; an **injection positive** the former alone. **Unclassified** signals (on a `tess`
curve of a field-stratum star, taken by no train, strict or alias) are counted apart, in the first 20 of each arm.

The decision (decision 10 of 20 December 2026): Phase 2's `decide` at 20 on the reference positives, one-sided
alpha 0.05, exact McNemar and the 2^n batch-swap test over the n batches, a net gain of at least `MIN_GAIN` (16), no
batch with B 3 or more below A; and Phase 3's added gate, no batch in which B places 3 or more fewer injection
positives than A. B is adopted for routine TESS use only if all hold; the injection-only test is reported beside it.
Out: aggregates only, the public `Phase3Result <method>`.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from ..phase2.decide import decide
from ..records import RecordStore
from .eval_batches import SAMPLE, names, replacement

MIN_GAIN = 16
MAX_BATCH_LOSS = 3
TOP = 20


def injection_gate(orders_a: list[list[str]], orders_b: list[list[str]], inj: list[set[str]]) -> dict[str, Any]:
    """Per batch, B's injection positives in its first 20 minus A's; the gate holds when none is -3 or below. Pure."""
    d = [len(set(b[:TOP]) & i) - len(set(a[:TOP]) & i) for a, b, i in zip(orders_a, orders_b, inj)]
    return {"d": d, "passed": min(d) > -MAX_BATCH_LOSS}


def outcome(pooled: dict[str, Any], gate: dict[str, Any]) -> str:
    return "adopt B" if pooled["passed"] and gate["passed"] else "keep A"


def run(cache: Path, method: str, evaluator: str, template: str, replaced: str | None = None) -> dict[str, Any]:
    from ..records.sealed import SealedLedger

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    batches = names(method)
    if replaced is not None:
        if replaced not in batches:
            raise ValueError(f"{replaced} is not an evaluation batch of {method}")
        batches = [replacement(method) if b == replaced else b for b in batches]
    orders: dict[str, dict[str, list[str]]] = {}
    for b in batches:
        orders[b] = {}
        for arm in ("A", "B"):
            rec = store.get("Ranking", f"{arm}/{method}/{b}/{template}")
            if rec is None:
                raise PermissionError(f"the ranking {arm}/{method}/{b}/{template} is missing")
            orders[b][arm] = list(rec.payload["order"])
        if sorted(orders[b]["A"]) != sorted(orders[b]["B"]):
            raise ValueError(f"{b}: the two rankings are not the same signals")
    digests = {f"{arm}/{b}": hashlib.sha256(json.dumps(o).encode()).hexdigest()
               for b, arms in orders.items() for arm, o in arms.items()}
    held = sealed.get("Phase3ArmOpening", method)
    if held is None:
        sealed.put("Phase3ArmOpening", method, {"rankings": digests, "evaluator": evaluator, "template": template,
                                                "batches": batches})
    elif held.payload["rankings"] != digests or held.payload["evaluator"] != evaluator:
        raise PermissionError("the labels were opened for other rankings or another evaluator")
    # the labels -------------------------------------------------------------------------------------------------
    name = SAMPLE.split("/", 1)[1]
    strata = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
              if r.key.rsplit("/", 1)[0] == SAMPLE}
    kind: dict[tuple[int, str, int], str] = {}
    taken: set[tuple[int, str, int]] = set()
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 8 or k[0] != "tess" or k[1] != method or k[2] != name or k[4] != evaluator:
            continue
        p = r.payload
        if p.get("signal") is None:
            continue
        sig = (int(p["tic"]), str(p["variant"]), int(p["signal"]))
        if p.get("match") in ("strict", "alias"):
            taken.add(sig)
        if p.get("match") != "strict":
            continue
        if p.get("kind") == "injected" and p.get("variant") == "inj":
            kind[sig] = "inj"
        elif p.get("kind") == "catalogue" and strata.get(int(p["tic"])) == "confirmed":
            kind[sig] = "catalogue"
    if not strata or not any(True for _ in kind):
        raise PermissionError(f"no labels of {SAMPLE} under evaluator {evaluator}")
    orders_a, orders_b, pos, inj, per_batch = [], [], [], [], {}
    for b in batches:
        curve = {r.key.split("/", 1)[1]: (int(r.payload["kic"]), str(r.payload["variant"]))
                 for r in sealed.records("Pseudonym") if r.key.startswith(b + "/")}

        def sig_of(spid: str) -> tuple[int, str, int]:
            pid, n = spid.rsplit("-", 1)
            tic, variant = curve[pid]
            return tic, variant, int(n)

        a, bb = orders[b]["A"], orders[b]["B"]
        p_set = {s for s in a if sig_of(s) in kind}
        i_set = {s for s in p_set if kind[sig_of(s)] == "inj"}
        unclassified = {s for s in a if sig_of(s)[1] == "tess" and strata.get(sig_of(s)[0]) == "field"
                        and sig_of(s) not in taken}
        orders_a.append(a); orders_b.append(bb); pos.append(p_set); inj.append(i_set)
        per_batch[b] = {"signals": len(a), "positives": len(p_set), "injection_positives": len(i_set),
                        "unclassified": len(unclassified),
                        "top20": {arm: {"positives": len(set(o[:TOP]) & p_set), "injections": len(set(o[:TOP]) & i_set),
                                        "unclassified": len(set(o[:TOP]) & unclassified)}
                                  for arm, o in (("A", a), ("B", bb))}}
    pooled = decide(orders_b, orders_a, pos, top=TOP, min_gain=MIN_GAIN, max_batch_loss=MAX_BATCH_LOSS)
    injection_only = decide(orders_b, orders_a, inj, top=TOP, min_gain=MIN_GAIN, max_batch_loss=MAX_BATCH_LOSS)
    gate = injection_gate(orders_a, orders_b, inj)
    public = {"method": method, "evaluator": evaluator, "template": template, "batches": batches,
              "min_gain": MIN_GAIN, "per_batch": per_batch, "pooled": pooled, "injection_gate": gate,
              "injection_only": injection_only, "outcome": outcome(pooled, gate)}
    store.put("Phase3Result", method, public)
    return public
