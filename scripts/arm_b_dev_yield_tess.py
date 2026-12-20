"""Review yield of arms A and B on the Phase 3 development batches (phi-spaces
docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, P3.8): the reference positives each ranking puts into its top
10, 20, 30 and 40, per batch and summed, and Phase 2's decision (`phase2.decide.decide`, B against A at 20) read as a
development diagnostic: no decision of Phase 3 is taken on it.

Run from the repository root: `taskset -c 7 .venv/bin/python scripts/arm_b_dev_yield_tess.py` (default: the batches
t3dev-1 to t3dev-8 that have both rankings).

A reference positive (Phase 2's definition) is a signal that strictly matches the injected train of an `inj` curve or a
catalogue train on a star of the confirmed stratum, by tess-0's sealed `EvaluationRow`s of one evaluator for both
samples (`--evaluator`, default 8c06c80ab9bb). INJ-only counts stand beside. The script refuses a batch with a star
outside its development sample's split, and prints aggregates only: no star, signal or pseudonym.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from transitsieve.phase2.decide import decide
from transitsieve.phase3.dev_batches import BATCHES, METHOD, source_of
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

TEMPLATE = "b4421eecc379"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ap.add_argument("--evaluator", default="8c06c80ab9bb")
    ap.add_argument("--batch", action="append", help="default: every t3dev batch with both rankings")
    a = ap.parse_args()
    store, sealed = RecordStore(a.cache / "records"), SealedLedger(a.cache / "sealed")
    batches = a.batch or [b for b in BATCHES if store.get("Ranking", f"B/{METHOD}/{b}/{TEMPLATE}") is not None]
    if not batches:
        raise SystemExit("no batch has an arm B ranking yet")
    split = {r.key: r.payload["split"] for r in sealed.records("SplitAssignment")}
    positive: dict[tuple[str, int, str, int], str] = {}  # (sample, tic, variant, signal) -> "inj" | "catalogue"
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 8 or k[0] != "tess" or k[1] != METHOD or k[4] != a.evaluator:
            continue
        p = r.payload
        if p.get("match") != "strict" or p.get("signal") is None:
            continue
        if p.get("kind") == "injected" and p.get("variant") == "inj":
            kind = "inj"
        elif p.get("kind") == "catalogue" and p.get("stratum") == "confirmed":
            kind = "catalogue"
        else:
            continue
        positive[(f"tess/{k[2]}", int(p["tic"]), str(p["variant"]), int(p["signal"]))] = kind
    out: dict = {"evaluator": a.evaluator, "batches": {}}
    orders_a, orders_b, pos_sets, inj_sets = [], [], [], []
    for batch in batches:
        sample, sp, _ = source_of(batch)
        if not any(k.startswith(sample + "/") for k in positive):
            raise SystemExit(f"no evaluation rows of {sample} under evaluator {a.evaluator}")
        curve = {r.key.split("/", 1)[1]: (int(r.payload["kic"]), str(r.payload["variant"]))
                 for r in sealed.records("Pseudonym") if r.key.startswith(batch + "/")}
        if any(split.get(f"{sample}/{t}") != sp for t, _ in curve.values()):
            raise SystemExit(f"{batch} holds a star outside {sample}'s {sp} split: refused")

        def kind_of(spid: str) -> str | None:
            pid, n = spid.rsplit("-", 1)
            tic, variant = curve[pid]
            return positive.get((sample, tic, variant, int(n)))

        order_b = store.get("Ranking", f"B/{METHOD}/{batch}/{TEMPLATE}").payload["order"]
        pool = set(order_b)
        order_a = [p for p in store.get("Ranking", f"A/{METHOD}/{batch}/{TEMPLATE}").payload["order"] if p in pool]
        pos = {p for p in order_b if kind_of(p)}
        inj = {p for p in pos if kind_of(p) == "inj"}
        out["batches"][batch] = {
            "pool": len(order_b), "positives": len(pos), "inj_positives": len(inj),
            "top": {arm: {f"top{n}": len(set(o[:n]) & pos) for n in (10, 20, 30, 40)} | {"inj_top20": len(set(o[:20]) & inj)}
                    for arm, o in (("A", order_a), ("B", order_b))}}
        orders_a.append(order_a); orders_b.append(order_b); pos_sets.append(pos); inj_sets.append(inj)
    out["density"] = sum(map(len, pos_sets)) / sum(map(len, orders_b))
    out["sum_top20"] = {"A": sum(b["top"]["A"]["top20"] for b in out["batches"].values()),
                        "B": sum(b["top"]["B"]["top20"] for b in out["batches"].values())}
    out["b_against_a"] = decide(orders_b, orders_a, pos_sets)
    out["b_against_a_inj"] = decide(orders_b, orders_a, inj_sets)
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
