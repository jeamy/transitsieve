#!/usr/bin/env python3
"""Phase 5, step 4: does the first-20 count saturate, and at which share of injected stars does it not?

Reads the rehearsal's rankings (p5dev-1, p5dev-2) and open labels, no model call. A lower share is imitated by leaving
out injected stars at random; the shortlist shrinks with the batch (20 of 140 signals), and the counts are scaled back
to 20 places. An approximation: arm B ranked the full batches, only two batches exist, and arm A+ was chosen on these stars.
Aggregates only.
"""
import json
from pathlib import Path

import numpy as np

from transitsieve.phase5.dev import METHOD, SOURCES, TEMPLATE
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

CACHE, DRAWS = Path("cache-tess"), 2000


def main() -> None:
    store, sealed = RecordStore(CACHE / "records"), SealedLedger(CACHE / "sealed")
    rng = np.random.default_rng(20261226)
    data = []
    for name, (sample, split, _) in SOURCES.items():
        prefix = f"tess/{METHOD}/{sample.removeprefix('tess/')}/{split}/"
        true = {(int(r.payload["tic"]), int(r.payload["signal"])) for r in sealed.records("EvaluationRow")
                if r.key.startswith(prefix) and r.payload.get("match") == "strict" and r.payload["kind"] == "injected"}
        curve = {r.key.split("/", 1)[1]: (int(r.payload["kic"]), r.payload["variant"])
                 for r in sealed.records("Pseudonym") if r.key.startswith(name + "/")}
        ranks = {a: store.get("Ranking", f"{a}/{METHOD}/{name}/{TEMPLATE}").payload["order"] for a in ("A", "A+", "B")}
        star = {p: curve[p.rsplit("-", 1)[0]] for p in ranks["A"]}
        n = store.get("Phase5DevDraw", "phase5/dev").payload["batches"][name]
        data.append((ranks, star, {p for p in star if (star[p][0], int(p.rsplit("-", 1)[1])) in true}, n))
    out = {"true_in_the_first_k": {f"batch {i + 1}": {a: {k: len(set(o[:k]) & t) for k in (10, 20, 30, 40)}
                                                     for a, o in r.items()} | {"true": len(t)}
                                   for i, (r, _, t, _) in enumerate(data)}, "by_share": {}}
    for share in (0.20, 0.15, 0.10, 0.07, 0.05):
        rows = []
        for ranks, star, true, n in data:
            hosts = sorted({s for s, v in star.values() if v == "inj"})
            natural = n["stars"] - n["injected_stars"]
            keep = min(1.0, share / (1 - share) * natural / n["injected_stars"])
            for _ in range(DRAWS):
                kept = {h for h in hosts if rng.random() < keep}
                left = {a: [p for p in o if star[p][1] != "inj" or star[p][0] in kept] for a, o in ranks.items()}
                size = len(left["A"])
                k = round(20 * size / 140)
                t = sum(p in true for p in left["A"])
                hit = {a: sum(p in true for p in o[:k]) for a, o in left.items()}
                rows.append([140 / size * t, *[20 / k * hit[a] for a in ("A", "A+", "B")],
                             hit["B"] == k, hit["B"] == t, hit["B"] - hit["A+"]])
        m = np.array(rows, float).mean(axis=0)
        out["by_share"][share] = {"true_per_batch": m[0], "A": m[1], "A+": m[2], "B": m[3],
                                  "B_fills_every_place": m[4], "B_finds_every_true_signal": m[5]}
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
