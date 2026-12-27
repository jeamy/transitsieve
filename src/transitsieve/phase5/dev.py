"""Phase 5, step 4: the rehearsal on open stars (docs/phase5-plan-simplified-2026-12-26.md).

Two tess-4 batches in the planned mix, 20 % injected stars and the rest as in the unused stock: `p5dev-1` from the
pilot's development split, `p5dev-2` from the threshold split. A third does not fill: the open samples hold too few free
field stars. A batch stays in one sample, whose master seed keys its pseudonyms and arm B's groups. The stars of arm
B's anchors are left out. Arm A+ was chosen on these stars, so the rehearsal favours A+ if anything; it shows that the
chain runs, its cost and roughly the spread, not whether B is better.

`draw` writes the stars to the sealed ledger (`Phase5DevBatch`) and counts to the public `Phase5DevDraw`, once.
`report` joins the open labels and prints aggregates.
"""

from __future__ import annotations

import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import numpy as np

from ..analysis.run import tasks_of
from ..blinding.run import signals_of
from ..records import RecordStore
from ..records.seeds import stream

METHOD, METHOD_FILE = "tess-4", Path("config/method-tess-4.toml")
TEMPLATE = "b4421eecc379"
STREAM = "phase5/rehearsal"
ANCHOR_BATCH = "anchors-t0"
SHARE = 0.20
MIX = {"field": 35927, "eb": 435, "toi": 317}  # the unused stock, results/phase5-stock-2026-12-26.json
MIN_SIGNALS, MAX_SIGNALS = 140, 198
SOURCES = {"p5dev-1": ("tess/dev-pilot", "development", Path("config/sample-tess-dev-pilot.toml")),
           "p5dev-2": ("tess/dev-threshold", "threshold", Path("config/sample-tess-dev-threshold.toml"))}


def draw_batch(rng: np.random.Generator, pools: Mapping[str, list[int]], signals: Mapping[int, int]) -> list[int]:
    """Stars one after the other, each from the injected pool with probability `SHARE`, else from a natural pool by its
    weight, until the batch holds `MIN_SIGNALS`. A star without a signal is drawn like any other. Pure."""
    left = {s: [p[i] for i in rng.permutation(len(p))] for s, p in ((s, sorted(p)) for s, p in sorted(pools.items()))}
    names = sorted(MIX)
    weights = np.array([MIX[s] for s in names]) / sum(MIX.values())
    out: list[int] = []
    n = 0
    while n < MIN_SIGNALS:
        s = "inj" if rng.random() < SHARE else names[int(rng.choice(len(names), p=weights))]
        if not left[s]:
            raise ValueError(f"the open {s} stars run out at {n} signals")
        out.append(left[s].pop())
        n += signals.get(out[-1], 0)
    if n > MAX_SIGNALS:
        raise ValueError(f"the batch holds {n} signals, more than {MAX_SIGNALS}")
    return out


def draw(cache: Path) -> dict[str, Any]:
    from ..records.sealed import SealedLedger

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    if store.get("Phase5DevDraw", "phase5/dev") is not None:
        raise PermissionError("the rehearsal's batches are drawn already")
    anchors = {int(r.payload["kic"]) for r in sealed.records("Pseudonym") if r.key.startswith(ANCHOR_BATCH + "/")}
    if len(anchors) != 2:
        raise PermissionError("the two anchors are not in the ledger")
    sigs = signals_of(store, METHOD)
    drawn, public = {}, {"stream": STREAM, "method": METHOD, "share_injected": SHARE, "mix": MIX, "batches": {}}
    for name, (sample, split, seed_file) in SOURCES.items():
        members = {int(r.key.rsplit("/", 1)[1]) for r in sealed.records("SplitAssignment")
                   if r.key.startswith(sample + "/") and r.payload["split"] == split} - anchors
        stratum = {int(r.key.rsplit("/", 1)[1]): r.payload["stratum"] for r in sealed.records("SampleLabel")
                   if r.key.startswith(sample + "/")}
        tasks = dict(tasks_of(store, members, False, sample))
        pools = {s: [t for t in members if stratum[t] == s and t in tasks] for s in ("inj", *MIX)}
        counts = {t: len(sigs.get((t, v), [])) for t, v in tasks.items()}
        master = int(tomllib.loads(seed_file.read_text())["master_seed"])
        stars = draw_batch(stream(master, f"{STREAM}/{name}"), pools, counts)
        drawn[name] = {"stars": stars, "sample": sample, "split": split, "signals": sum(counts[t] for t in stars)}
        public["batches"][name] = {"sample": sample, "stars": len(stars), "signals": drawn[name]["signals"],
                                   "injected_stars": sum(stratum[t] == "inj" for t in stars)}
    for name, rec in drawn.items():
        sealed.put("Phase5DevBatch", f"phase5/{name}", rec)
    store.put("Phase5DevDraw", "phase5/dev", public)
    return public


def dossiers(cache: Path, batch: str, workers: int | None = None) -> int:
    from ..blinding.run import cmd_dossiers
    from ..records.sealed import SealedLedger

    sample, _, seed_file = SOURCES[batch]
    rec = SealedLedger(cache / "sealed").get("Phase5DevBatch", f"phase5/{batch}")
    if rec is None:
        raise PermissionError(f"{batch} is not drawn")
    return cmd_dossiers(cache, METHOD_FILE, seed_file, workers, {int(s) for s in rec.payload["stars"]}, batch=batch,
                        sample_key=sample)


def report(cache: Path) -> dict[str, Any]:
    """The three arms on the rehearsal's batches; a repeated run of arm B beside its first. Open labels, sums only."""
    from ..records.sealed import SealedLedger
    from .decide import TOP

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    out: dict[str, Any] = {}
    for name, (sample, split, _) in SOURCES.items():
        kinds: dict[tuple[int, str, int], str] = {}
        for r in sealed.records("EvaluationRow"):
            p = r.payload
            if r.key.startswith(f"tess/{METHOD}/{sample.removeprefix('tess/')}/{split}/") and p.get("signal") is not None \
                    and p.get("match") in ("strict", "alias"):
                key = (int(p["tic"]), str(p["variant"]), int(p["signal"]))
                if p["match"] == "strict" and p["kind"] == "injected":
                    kinds[key] = "injected, strict"
                else:
                    kinds.setdefault(key, f"{p['kind']}, {p['match']}")
        curve = {r.key.split("/", 1)[1]: (int(r.payload["kic"]), str(r.payload["variant"]))
                 for r in sealed.records("Pseudonym") if r.key.startswith(name + "/")}

        def kind(pid: str) -> str:
            c, n = pid.rsplit("-", 1)
            return kinds.get((*curve[c], int(n)), f"unmatched, {'injected' if curve[c][1] == 'inj' else 'natural'} curve")

        orders = {r.key.split("/")[0] + ("" if r.key.count("/") == 3 else " again"): r.payload["order"]
                  for r in store.records("Ranking") if f"/{METHOD}/{name}/{TEMPLATE}" in r.key}
        if not {"A", "A+", "B"} <= set(orders) or len({tuple(sorted(o)) for o in orders.values()}) != 1:
            raise ValueError(f"{name}: a ranking is missing or the arms do not rank the same signals")
        rows = {}
        for arm, order in sorted(orders.items()):
            top = [kind(p) for p in order[:TOP]]
            rows[arm] = {k: top.count(k) for k in sorted(set(top))}
        out[name] = {"signals": len(orders["A"]), "true": sum(kind(p) == "injected, strict" for p in orders["A"]),
                     "top20_true": {arm: r.get("injected, strict", 0) for arm, r in rows.items()}, "top20": rows}
        if "B again" in orders:
            out[name]["b_top20_shared_by_both_runs"] = len(set(orders["B"][:TOP]) & set(orders["B again"][:TOP]))
    return out
