"""Further sums of Phase 3 for the paper's appendix: aggregates only, no star, pseudonym or signal.

Run from the repository root: `.venv/bin/python scripts/phase3-secondary.py > reviews/2026-12-22-phase3-results/secondary.json`.

- `centroid`: of the withheld test's signals, by arm and curve, how many reproduced dips have no measurable centroid shift;
  and, each signal once, the control of the centroid rule: strictly matched injections with a dip of 3 sigma or more and a
  measurable shift, and how many of them the rule called a neighbouring source.
- `short`: the injections shorter than 1 h among all and the eligible, and those recovered strictly.
- `gaia`: the gate's outcomes by arm and curve, and the reasons of the singular fits.
- `withheld_own`: the withheld test's outcomes on the stars' own curves by arm and stratum;
  `unmeasurable`: the reproduced dips without a measurable centroid shift by events in the withheld sector and period.
- `catalogue_positives`: the strict catalogue matches on stars of the confirmed stratum by the matched event's class.
"""

import json
from collections import Counter
from pathlib import Path

from transitsieve.records.sealed import SealedLedger

EV = "55129b31bbb6"


def main() -> int:
    from transitsieve.records import RecordStore

    sealed = SealedLedger(Path("cache-tess/sealed"))
    period = {r.key: r.payload["period"] for r in RecordStore(Path("cache-tess/records")).records("Signal")
              if r.key.startswith("tess/")}
    stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
               if r.key.startswith("tess/eval/")}
    out: dict = {}
    dur = {r.payload["tic"]: float(r.payload["i_dur"]) for r in sealed.records("Injection")
           if r.key.startswith("tess/eval/")}
    for m in ("tess-0", "tess-4"):
        matched, short = set(), Counter()
        for r in sealed.records("EvaluationRow"):
            k = r.key.split("/")
            if len(k) != 8 or k[1] != m or k[2] != "eval" or k[4] != EV or r.payload.get("kind") != "injected":
                continue
            p = r.payload
            if p["match"] == "strict":
                matched.add((p["tic"], p["signal"]))
            if dur[p["tic"]] < 1.0:
                short["injected"] += 1
                short["eligible"] += bool(p["eligible"])
                short["eligible_strict"] += bool(p["eligible"]) and p["match"] == "strict"
        missing, control, distinct, own, unmeasurable, cat = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
        for r in sealed.records("EvaluationRow"):
            k = r.key.split("/")
            if (len(k) == 8 and k[1] == m and k[2] == "eval" and k[4] == EV and r.payload.get("match") == "strict"
                    and r.payload.get("kind") == "catalogue" and stratum.get(int(r.payload["tic"])) == "confirmed"):
                cat[str(r.payload.get("toi_class") or "binary entry")] += 1
        for r in sealed.records("WithheldRow"):
            if not r.key.startswith(f"tess/eval/{m}/"):
                continue
            p = r.payload
            distinct[f"{p['variant']}/{p['outcome']}"] += 1
            if p["variant"] == "tess":
                for a in p["arms"]:
                    own[f"{a}/{stratum[p['tic']]}/{p['outcome']}"] += 1
            if p["outcome"] == "reproduced on target" and p.get("centroid_sigma") is None:
                per = period[f"tess/{m}/{p['tic']}/{p['variant']}/{p['signal']}"]
                unmeasurable["events in the sector: " + ("at most 1" if p["events"] <= 1 else "2 or more")] += 1
                unmeasurable["period: " + ("over 13.5 d" if per > 13.5 else "13.5 d or less")] += 1
            none = p.get("centroid_sigma") is None
            for a in p["arms"]:
                missing[f"{a}/{p['variant']}/{p['outcome']}/{'not measurable' if none else 'measured'}"] += 1
            if p["variant"] == "inj" and p["outcome"] in ("reproduced on target", "plausible neighbouring source"):
                hit = (p["tic"], p["signal"]) in matched
                control["matched" if hit else "unmatched"] += 1
                if hit:
                    control["matched, shift measurable"] += not none
                    control["matched, shift measurable, called neighbouring"] += p["outcome"].startswith("plaus")
        gaia, why = Counter(), Counter()
        for r in sealed.records("GaiaGateRow"):
            if r.key.startswith(f"tess/eval/{m}/"):
                for a in r.payload["arms"]:
                    gaia[f"{a}/{r.payload['variant']}/{r.payload['outcome']}"] += 1
                if r.payload["outcome"] == "fit singular":
                    why[str((r.payload.get("fit") or {}).get("why"))] += 1
        out[m] = {"centroid": {"by_arm": dict(sorted(missing.items())), "control": dict(control),
                               "distinct": dict(sorted(distinct.items()))},
                  "withheld_own": dict(sorted(own.items())), "unmeasurable": dict(sorted(unmeasurable.items())),
                  "catalogue_positives": dict(cat),
                  "short": dict(short), "gaia": {"by_arm": dict(sorted(gaia.items())), "singular": dict(why)}}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
