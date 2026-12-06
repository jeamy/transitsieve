"""The T2 check of a method version on the 40 stars: which known trains did the sieve find (implementation plan T2).

Reads the sealed ledger, so it is an operator's script, never part of a dossier or of the agents' view. For every
analysed star and variant, the trains the catalogues know of on it (`dr25`: its KOIs and its EB entry; `injN`: the
rows of that injection table) are matched against the variant's `Signal`s: same period within 0.5 % (or at 1/2 or 2
times it, reported as such) and an epoch within one transit duration. Run from the repository root:

    uv run python scripts/t2-recovery.py [method name, default kepler-1]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

name = sys.argv[1] if len(sys.argv) > 1 else "kepler-1"
cache = Path("cache")
store = RecordStore(cache / "records")
sealed = SealedLedger(cache / "sealed")
labels = {int(r.key.split("/")[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")}
hosts = {int(r.key.split("/")[1]): r.payload for r in sealed.records("HostRows")}
signals = defaultdict(list)
for r in store.records("Signal"):
    m, kic, variant, _ = r.key.split("/")
    if m == name:
        signals[(int(kic), variant)].append(r.payload)
done = {tuple(r.key.split("/")[1:]): r for r in store.records("StarAnalysis") if r.key.startswith(name + "/")}


def trains(kic: int, variant: str) -> list[dict]:
    h = hosts.get(kic, {})
    out = []
    if variant == "dr25":
        out += [{"what": f"KOI {k['kepoi_name']} {k['koi_disposition']}", "period": k["koi_period"], "epoch": k["koi_time0bk"],
                 "dur_h": k["koi_duration"], "depth": k["koi_depth"]} for k in h.get("koi", [])]
        out += [{"what": "EB", "period": e.get("period"), "epoch": e.get("bjd0") and e["bjd0"] - 54833.0,  # Villanova: BJD - 2400000
                 "dur_h": None, "depth": None} for e in h.get("eb", [])]
    else:
        for row in h.get(variant, []):
            out.append({"what": f"{variant} MES {row.get('Expected_MES')}", "period": row["i_period"], "epoch": row["i_epoch"],
                        "dur_h": row.get("i_dur"), "depth": row.get("i_depth"), "dr25_recovered": row.get("Recovered")})
    return out


def one_train(ts: list[dict]) -> list[list[dict]]:
    """INJ3 has two rows a star (the primary and the secondary eclipse, one period): one train, found by either."""
    by: dict = defaultdict(list)
    for t in ts:
        by[(t["what"].split()[0], t["period"]) if t["what"].startswith("inj3") else id(t)].append(t)
    return list(by.values())


def match(t: dict, sigs: list[dict]) -> str | None:
    for s in sigs:
        for ratio in (1.0, 0.5, 2.0):
            if t["period"] and abs(s["period"] / (t["period"] * ratio) - 1) <= 0.005:
                if t["epoch"] is None:
                    return f"#{s['pass']} at {ratio}P (no epoch)"
                short = min(s["period"], t["period"])
                off = (s["t0"] - t["epoch"] + 0.5 * short) % short - 0.5 * short
                width = max(s["duration_hours"], t["dur_h"] or 0) / 24
                if abs(off) <= width:
                    return f"#{s['pass']} at {ratio}P, {s['depth_ppm']:.0f} ppm" if s["depth_ppm"] else f"#{s['pass']} at {ratio}P"
    return None


rows, found, total = [], 0, 0
for (kic, variant), rec in sorted(done.items(), key=lambda x: (labels.get(int(x[0][0]), ""), x[0])):
    kic = int(kic)
    sigs = signals[(kic, variant)]
    for group in one_train(trains(kic, variant)):
        total += 1
        hit = next((h for h in (match(t, sigs) for t in group) if h), None)
        found += hit is not None
        t = group[0]
        rows.append({"kic": kic, "stratum": labels.get(kic), "variant": variant, "train": t["what"],
                     "period": t["period"], "depth": t["depth"], "dr25_recovered": [g.get("dr25_recovered") for g in group],
                     "found": hit})
for r in rows:
    print(json.dumps(r))
print(json.dumps({"method": name, "analysed": len(done), "trains": total, "found": found,
                  "signals": sum(len(v) for v in signals.values())}))
