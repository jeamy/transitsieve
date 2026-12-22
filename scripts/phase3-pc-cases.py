"""Phase 3: the arms' comparison with the PC TOIs as positives (best case) beside the primary (worst case), and how the
reference positives split between the batches and the spare. Aggregates only. Defined after the labels were opened:
the preregistration names "best and worst case" for PC TOIs without defining them. Here the best case counts every
signal that strictly matches a PC TOI train (on a star of the PC stratum) as a reference positive; the worst case,
the primary, counts none.

Run from the repository root: `.venv/bin/python scripts/phase3-pc-cases.py > reviews/2026-12-22-phase3-results/pc-cases.json`.
"""

import json
from pathlib import Path

from transitsieve.phase2.decide import decide
from transitsieve.phase3.decide import MAX_BATCH_LOSS, MIN_GAIN, TOP
from transitsieve.phase3.eval_batches import names
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

EV, TEMPLATE = "55129b31bbb6", "b4421eecc379"


def main() -> int:
    store, sealed = RecordStore(Path("cache-tess/records")), SealedLedger(Path("cache-tess/sealed"))
    stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
               if r.key.startswith("tess/eval/")}
    curve = {r.key: (int(r.payload["kic"]), str(r.payload["variant"])) for r in sealed.records("Pseudonym")}
    rank = {r.key: r.payload["order"] for r in store.records("Ranking")}
    out = {}
    for m in ("tess-0", "tess-4"):
        kind, inj_all = {}, set()
        for r in sealed.records("EvaluationRow"):
            k = r.key.split("/")
            if len(k) != 8 or k[1] != m or k[2] != "eval" or k[4] != EV or r.payload.get("match") != "strict":
                continue
            p = r.payload
            sig = (int(p["tic"]), str(p["variant"]), int(p["signal"]))
            if p["kind"] == "injected" and p["variant"] == "inj":
                kind[sig] = "inj"
                inj_all.add(sig)
            elif p["kind"] == "catalogue" and stratum.get(sig[0]) == "confirmed":
                kind[sig] = "confirmed"
            elif p["kind"] == "catalogue" and stratum.get(sig[0]) == "toi" and str(p.get("toi_class")) == "pc":
                kind[sig] = "pc"
        a, b, worst, best, in_batches = [], [], [], [], {"inj": 0, "confirmed": 0, "pc": 0}
        for bt in names(m):
            def sig_of(spid):
                p, i = spid.rsplit("-", 1)
                return (*curve[f"{bt}/{p}"], int(i))
            o = rank[f"A/{m}/{bt}/{TEMPLATE}"]
            ks = {s: kind.get(sig_of(s)) for s in o}
            for v in ks.values():
                if v:
                    in_batches[v] += 1
            a.append(o)
            b.append(rank[f"B/{m}/{bt}/{TEMPLATE}"])
            worst.append({s for s, v in ks.items() if v in ("inj", "confirmed")})
            best.append({s for s, v in ks.items() if v})
        res = {}
        for name, pos in (("worst (primary)", worst), ("best (PC as positives)", best)):
            d = decide(b, a, pos, top=TOP, min_gain=MIN_GAIN, max_batch_loss=MAX_BATCH_LOSS)
            res[name] = {k: d[k] for k in ("b", "c", "net_gain", "p_mcnemar", "p_permutation", "passed")} | {
                "A": sum(len(set(x[:TOP]) & p) for x, p in zip(a, pos)),
                "B": sum(len(set(x[:TOP]) & p) for x, p in zip(b, pos))}
        out[m] = {"cases": res, "positives_in_batches": in_batches,
                  "strict_injection_matches_in_field": len(inj_all)}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
