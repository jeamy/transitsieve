"""The development batches of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, P3.8): eight
dossier batches of tess-0's signals on the TESS development field, on which arms A and B are run and their review
yield is measured against the open labels. Nothing here touches the evaluation field.

The rule is Phase 2's draw (`phase2.draw.draw`, unchanged): the stars in a shuffled order from a named stream of the
sample's master seed, taken one after the other into the current batch until it holds at least 140 signals; a star's
signals stay in one batch. A batch stays inside one sample, since its pseudonyms and arm B's groups come from that
sample's master seed: `t3dev-1` to `t3dev-5` from the pilot's development split (`tess/dev-pilot`, its ~770 signals
give five), `t3dev-6` to `t3dev-8` from the threshold split (`tess/dev-threshold`). What is left after a sample's
last batch is its spare and is not used.

The stars of the arm B anchors (the dossier batch `anchors-t0`) are left out before the draw, by star: `rank-b`
compares pseudonyms only, and a star gets new pseudonyms in another batch. Only non-control curves count (`tess` and
`inj`), with tess-0's signals.

The draw is written once, before any dossier: the stars to the sealed ledger (`Phase3DevBatch phase3/<batch>`),
counts only to the public records (`Phase3DevDraw phase3/dev`). The dossiers of a batch are rendered from the sealed
record (`dossiers` as a function), so no star number passes through a command line.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any
import tomllib

from ..analysis.run import tasks_of
from ..blinding.run import signals_of
from ..phase2.draw import SPARE, draw
from ..records import RecordStore
from ..records.seeds import stream_entropy

STREAM = "phase3/dev-batches"
METHOD = "tess-0"
METHOD_FILE = Path("config/method-tess-0.toml")
ANCHOR_BATCH = "anchors-t0"
MIN_SIGNALS, MAX_SIGNALS = 140, 198  # Phase 2's rule; a FORUM task holds 198 signals beside the two anchors
# sample key, split, its seed file, its batches
SOURCES = (
    ("tess/dev-pilot", "development", Path("config/sample-tess-dev-pilot.toml"), [f"t3dev-{i}" for i in range(1, 6)]),
    ("tess/dev-threshold", "threshold", Path("config/sample-tess-dev-threshold.toml"),
     [f"t3dev-{i}" for i in range(6, 9)]),
)
BATCHES = [b for *_, names in SOURCES for b in names]


def source_of(batch: str) -> tuple[str, str, Path]:
    for sample, split, seed_file, names in SOURCES:
        if batch in names:
            return sample, split, seed_file
    raise ValueError(f"no Phase 3 development batch: {batch!r}")


def counts_of(signals: Mapping[tuple[int, str], list], tasks: list[tuple[int, str]], members: set[int],
              excluded: set[int]) -> dict[int, int]:
    """Signals a star over its non-control curves, for the split's stars that are not excluded. Pure."""
    out: dict[int, int] = {}
    for star, variant in tasks:
        if star in members and star not in excluded and (star, variant) in signals:
            out[star] = out.get(star, 0) + len(signals[(star, variant)])
    return out


def draw_sample(counts: Mapping[int, int], master: int, names: list[str]) -> dict[str, list[int]]:
    """Phase 2's draw on one sample, the batches checked against the ceiling. Pure."""
    out = draw(counts, master, min_signals=MIN_SIGNALS, names=names, stream_name=STREAM)
    for name in names:
        n = sum(counts[s] for s in out[name])
        if n > MAX_SIGNALS:
            raise ValueError(f"{name} holds {n} signals, more than {MAX_SIGNALS}")
    return out


def run(cache: Path) -> dict[str, Any]:
    """Draws and records the eight batches; returns the public counts."""
    from ..records.sealed import SealedLedger  # the labels' side: the split and the anchors' stars

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    if store.get("Phase3DevDraw", "phase3/dev") is not None:
        raise PermissionError("the Phase 3 development batches are drawn already")
    anchors = {int(r.payload["kic"]) for r in sealed.records("Pseudonym") if r.key.startswith(ANCHOR_BATCH + "/")}
    if len(anchors) != 2:
        raise PermissionError(f"the anchors' dossier batch {ANCHOR_BATCH} names {len(anchors)} stars, not 2")
    signals = signals_of(store, METHOD)
    public: dict[str, Any] = {"stream": STREAM, "method": METHOD, "min_signals": MIN_SIGNALS,
                              "max_signals": MAX_SIGNALS, "anchor_batch": ANCHOR_BATCH, "samples": {}}
    drawn: dict[str, tuple[list[int], int, str]] = {}
    for sample, split, seed_file, names in SOURCES:
        members = {int(r.key.rsplit("/", 1)[1]) for r in sealed.records("SplitAssignment")
                   if r.key.startswith(sample + "/") and r.payload["split"] == split}
        if not members:
            raise PermissionError(f"no star of {sample} in the split {split}")
        counts = counts_of(signals, tasks_of(store, members, False, sample), members, anchors)
        master = int(tomllib.loads(seed_file.read_text())["master_seed"])
        out = draw_sample(counts, master, names)
        entropy = str(stream_entropy(master, STREAM))
        for name in names:
            drawn[name] = (out[name], sum(counts[s] for s in out[name]), entropy)
        public["samples"][sample] = {
            "split": split, "seed_config": str(seed_file), "entropy": entropy,
            "stars_with_signals": len(counts), "signals": sum(counts.values()),
            "anchor_stars_left_out": len(anchors & members),
            "spare": {"stars": len(out[SPARE]), "signals": sum(counts[s] for s in out[SPARE])}}
    for name, (stars, n, entropy) in drawn.items():
        sample, split, _ = source_of(name)
        sealed.put("Phase3DevBatch", f"phase3/{name}", {"stars": stars, "signals": n, "sample": sample,
                                                        "split": split, "stream": STREAM, "entropy": entropy})
    public["batches"] = {name: {"sample": source_of(name)[0], "stars": len(s), "signals": n}
                         for name, (s, n, _) in drawn.items()}
    store.put("Phase3DevDraw", "phase3/dev", public)
    return public


def batch_stars(cache: Path, batch: str) -> set[int]:
    """The stars of a drawn batch from the sealed ledger, for its dossiers. Nothing of it is printed."""
    from ..records.sealed import SealedLedger

    source_of(batch)
    rec = SealedLedger(cache / "sealed").get("Phase3DevBatch", f"phase3/{batch}")
    if rec is None:
        raise PermissionError(f"{batch} is not drawn")
    return {int(s) for s in rec.payload["stars"]}


def dossiers(cache: Path, batch: str, workers: int | None = None) -> int:
    """The batch's dossiers and sheets with tess-0, pseudonyms keyed by the batch's name."""
    from ..blinding.run import cmd_dossiers

    sample, _, seed_file = source_of(batch)
    return cmd_dossiers(cache, METHOD_FILE, seed_file, workers, batch_stars(cache, batch), batch=batch,
                        sample_key=sample)
