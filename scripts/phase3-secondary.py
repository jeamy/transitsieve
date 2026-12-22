"""Further sums of Phase 3 for the paper's appendix: aggregates only, no star, pseudonym or signal.

Run from the repository root: `.venv/bin/python scripts/phase3-secondary.py > reviews/2026-12-22-phase3-results/secondary.json`.

- `centroid`: of the withheld test's signals, by arm and curve, how many reproduced dips have no measurable centroid shift;
  and, each signal once, the control of the centroid rule: strictly matched injections with a dip of 3 sigma or more and a
  measurable shift, and how many of them the rule called a neighbouring source.
- `short`: the injections shorter than 1 h among all and the eligible, and those recovered strictly.
- `gaia`: the gate's outcomes by arm and curve, and the reasons of the singular fits.
"""

import json
from collections import Counter
from pathlib import Path

from transitsieve.records.sealed import SealedLedger

EV = "55129b31bbb6"


def main() -> int:
    sealed = SealedLedger(Path("cache-tess/sealed"))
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
        missing, control, distinct = Counter(), Counter(), Counter()
        for r in sealed.records("WithheldRow"):
            if not r.key.startswith(f"tess/eval/{m}/"):
                continue
            p = r.payload
            distinct[f"{p['variant']}/{p['outcome']}"] += 1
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
                  "short": dict(short), "gaia": {"by_arm": dict(sorted(gaia.items())), "singular": dict(why)}}
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
