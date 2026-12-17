"""Review yield of the arms on a development sample (implementation plan T7/T9): how many reference positives each
ranking puts into its top 10, 20 and 30, on a dossier batch of the **development** split, whose labels are open.

Run from the repository root: `taskset -c 7 .venv/bin/python scripts/arm_b_dev_yield.py --batch dev-k5 --run dev-k5-1
--run dev-k5-1-sonnet --run dev-k5-1-opus`.

A reference positive is the strict match of an INJ1 train or of a catalogue train on a star of the confirmed stratum
(as in `scripts/power_phase2.py`). The script refuses a batch with a star outside the development split, and prints
aggregates only: no star, signal or pseudonym.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

METHOD, EVALUATOR, SAMPLE, TEMPLATE = "kepler-5", "3b2e054370fe", "phase1", "0f5b80c54dd3"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache"))
    ap.add_argument("--batch", default="dev-k5")
    ap.add_argument("--run", action="append", default=[])
    a = ap.parse_args()
    store, sealed = RecordStore(a.cache / "records"), SealedLedger(a.cache / "sealed")
    split = {int(r.key.split("/")[1]): r.payload["split"] for r in sealed.records("SplitAssignment")
             if r.key.startswith(SAMPLE + "/")}
    stratum = {int(r.key.split("/")[1]): r.payload.get("stratum") for r in sealed.records("SampleLabel")
               if r.key.startswith(SAMPLE + "/")}
    curve = {r.key.split("/", 1)[1]: (int(r.payload["kic"]), str(r.payload["variant"]))
             for r in sealed.records("Pseudonym") if r.key.startswith(a.batch + "/")}
    if any(split.get(k) != "development" for k, _ in curve.values()):
        raise SystemExit("the batch holds a star outside the development split: refused")
    positive = set()
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) != 7 or k[:4] != [METHOD, SAMPLE, "development", EVALUATOR]:
            continue
        p = r.payload
        if p.get("match") == "strict" and p.get("signal") is not None and (
                (p.get("kind") == "injected" and p.get("variant") == "inj1")
                or (p.get("kind") == "catalogue" and stratum.get(int(p["kic"])) == "confirmed")):
            positive.add((int(p["kic"]), str(p["variant"]), int(p["signal"])))

    def is_pos(spid: str) -> bool:
        pid, n = spid.rsplit("-", 1)
        kic, variant = curve[pid]
        return (kic, variant, int(n)) in positive

    base = f"B/{METHOD}/{a.batch}/{TEMPLATE}"
    rankings = {"arm A": None}
    for run in a.run:
        key = base if run == a.run[0] else f"{base}/{run}"
        rankings[run] = store.get("Ranking", key).payload["order"]
    pool = rankings[a.run[0]]
    order_a = [p for p in store.get("Ranking", f"A/{METHOD}/{a.batch}/{TEMPLATE}").payload["order"] if p in set(pool)]
    rankings["arm A"] = order_a
    out = {"batch": a.batch, "pool": len(pool), "positives_in_pool": sum(map(is_pos, pool)), "top": {}}
    for name, order in rankings.items():
        assert set(order) == set(pool), name
        out["top"][name] = {f"top{n}": sum(map(is_pos, order[:n])) for n in (10, 20, 30, 40)}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
