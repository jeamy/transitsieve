"""What fills the first 20 places of arms A and B on Phase 3's evaluation batches: sums only, for the paper.

Run from the repository root after the evaluation: `.venv/bin/python scripts/phase3-top20-composition.py > <out.json>`.

Reads the frozen rankings and, from the sealed ledger, the pseudonyms, the strata and the evaluator's rows; writes no
star, pseudonym or signal. Descriptive, not preregistered, except that the unclassified signals are the ones
`phase3/decide.py` counts. Classes of a signal, the first that fits:

- injected: the strict match of the injected train (an injection positive);
- confirmed: the strict match of a catalogue train on a star of the confirmed stratum (the other reference positives);
- candidate: any other signal on a star of the PC TOI stratum; binary: on a star of the eclipsing-binary stratum;
- field: on a field star (unclassified); other: what is left, on injected curves and on confirmed hosts.

`unclassified_as_positives` counts every unclassified signal as a positive in both arms and tests again. `overlap`: stars
that are in batches of both methods.
"""

import json
from collections import Counter
from pathlib import Path

from transitsieve.phase2.decide import decide
from transitsieve.phase3.decide import MAX_BATCH_LOSS, MIN_GAIN, TOP
from transitsieve.phase3.eval_batches import names
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

CACHE, TEMPLATE, EVALUATOR = Path("cache-tess"), "b4421eecc379", "55129b31bbb6"
CLASSES = ("injected", "confirmed", "candidate", "binary", "field", "other")


def main() -> int:
    store, sealed = RecordStore(CACHE / "records"), SealedLedger(CACHE / "sealed")
    stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
               if r.key.startswith("tess/eval/")}
    curve = {r.key: (int(r.payload["kic"]), str(r.payload["variant"])) for r in sealed.records("Pseudonym")}
    rank = {r.key: r.payload["order"] for r in store.records("Ranking")}
    strict = {}
    for r in sealed.records("EvaluationRow"):
        k = r.key.split("/")
        if len(k) == 8 and k[2] == "eval" and k[4] == EVALUATOR and r.payload.get("match") == "strict":
            strict[(k[1], int(k[5]), k[6], r.payload["signal"])] = r.payload["kind"]
    out: dict = {"evaluator": EVALUATOR, "top": TOP, "methods": {}}
    stars: dict[str, set[int]] = {}
    for m in ("tess-0", "tess-4"):
        stars[m] = set()

        def cls(b: str, pid: str) -> str:
            p, i = pid.rsplit("-", 1)
            tic, variant = curve[f"{b}/{p}"]
            stars[m].add(tic)
            kind = strict.get((m, tic, variant, int(i)))
            if variant == "inj":
                return "injected" if kind == "injected" else "other"
            if stratum[tic] == "confirmed":
                return "confirmed" if kind == "catalogue" else "other"
            return {"toi": "candidate", "eb": "binary", "field": "field"}[stratum[tic]]

        comp = {"A": Counter(), "B": Counter(), "all": Counter()}
        orders, pos = {"A": [], "B": []}, []
        for b in names(m):
            c = {p: cls(b, p) for p in rank[f"A/{m}/{b}/{TEMPLATE}"]}
            comp["all"].update(c.values())
            for arm in "AB":
                o = rank[f"{arm}/{m}/{b}/{TEMPLATE}"]
                comp[arm].update(c[p] for p in o[:TOP])
                orders[arm].append(o)
            pos.append({p for p, v in c.items() if v in ("injected", "confirmed", "field")})
        d = decide(orders["B"], orders["A"], pos, top=TOP, min_gain=MIN_GAIN, max_batch_loss=MAX_BATCH_LOSS)
        out["methods"][m] = {
            "composition": {a: {k: n[k] for k in CLASSES} for a, n in comp.items()}, "stars": len(stars[m]),
            "unclassified_as_positives": {k: d[k] for k in ("b", "c", "d", "net_gain", "p_mcnemar", "p_permutation",
                                                            "passed")}}
    out["overlap"] = len(stars["tess-0"] & stars["tess-4"])
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
