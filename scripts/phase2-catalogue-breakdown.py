"""The catalogue reference positives of Phase 2 by the disposition of the matched catalogue entry: totals only.

    uv run python scripts/phase2-catalogue-breakdown.py [--cache cache] [--out phase2/result/phase2-catalogue-breakdown.json]

Exploratory and after the fact: not part of the preregistration, and it changes no count of the result. A catalogue
reference positive is the strict match of a catalogue train on a star of the confirmed stratum, whatever the entry
is (`evaluate/references.py`: every KOI of the star and its eclipsing-binary entry). This says what the matched
entries are. It reads the sealed ledger once more (the evaluation rows' `train` names, the strata, the batches'
pseudonyms), only for the 24 rankings the Phase 2 evaluation was bound to (`Phase2Opening`; refused otherwise), and
writes sums over the eight batches: no star, pseudonym, signal or batch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from transitsieve.phase2 import evaluate as ev
from transitsieve.phase2.draw import BATCHES
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

KINDS = ("confirmed", "candidate", "false positive", "eclipsing binary entry")


def kind_of(train: str) -> str:
    """`koi <name> <disposition>` or `eb <n>` (`references.host_trains`)."""
    if train.startswith("eb "):
        return "eclipsing binary entry"
    d = train.split(" ", 2)[2]
    if d not in KINDS:
        raise ValueError("a disposition this script does not know")
    return d


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache"))
    ap.add_argument("--out", type=Path, default=Path("phase2/result/phase2-catalogue-breakdown.json"))
    a = ap.parse_args()
    store, sealed = RecordStore(a.cache / "records"), SealedLedger(a.cache / "sealed")
    orders, digests = ev.rankings(store, list(BATCHES))
    held = sealed.get("Phase2Opening", "phase2")
    if held is None or held.payload["rankings"] != digests:
        raise SystemExit("refused: these are not the rankings the Phase 2 evaluation was bound to")
    where = ev.preflight(store, sealed, orders)
    lab = ev.labels(sealed)
    stratum = {int(r.key.split("/")[1]): r.payload.get("stratum") for r in sealed.records("SampleLabel")
               if r.key.startswith(ev.SAMPLE + "/")}
    train = {}
    for r in sealed.records("EvaluationRow"):
        k, p = r.key.split("/"), r.payload
        if (len(k) == 7 and k[:4] == [ev.METHOD, ev.SAMPLE, ev.SPLIT, ev.EVALUATOR] and p.get("signal") is not None
                and p.get("match") == "strict" and p.get("kind") == "catalogue"
                and stratum.get(int(p["kic"])) == "confirmed"):
            train[(int(p["kic"]), str(p["variant"]), int(p["signal"]))] = kind_of(str(p["train"]))
    total, top = Counter(), {arm: Counter() for arm in ev.ARMS}
    for b in BATCHES:
        cat = {s: train[x] for s, x in where[b].items() if x in lab["positive"] and x not in lab["inj1"]}
        total.update(cat.values())
        for arm in ev.ARMS:
            top[arm].update(cat[s] for s in orders[b][arm][:20] if s in cat)
    res = store.get("Phase2Result", f"phase2/{held.payload['commit'][:12]}")
    out = {
        "what": "Phase 2 catalogue reference positives by the disposition of the matched catalogue entry; exploratory, "
                "after the fact, sums over the eight batches",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "result": f"Phase2Result {res.key}" if res else None, "result_sha256": res.sha256 if res else None,
        "disposition": "koi_disposition of the KOI table as downloaded for the sample; an eclipsing-binary entry that "
                       "is one of the star's KOIs counts under that KOI",
        "catalogue_positives": {k: total.get(k, 0) for k in KINDS}, "catalogue_positives_total": sum(total.values()),
        "in_top20": {arm: {**{k: top[arm].get(k, 0) for k in KINDS}, "total": sum(top[arm].values())} for arm in ev.ARMS},
    }
    a.out.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
