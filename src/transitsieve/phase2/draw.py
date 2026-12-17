"""The draw of the Phase 2 batches (preregistrations/phase2/, "The batches", "Drawing").

The eight batches and the spare are drawn by star, without replacement, from the master seed's named stream
`phase2/batches` (`config/sample-phase1.toml`): the stars of the split in a shuffled order, taken one after the other
into the current batch until it holds at least `min_signals` signals, then the next batch. A star's signals stay in
one batch. The spare `p2-spare` takes the stars left after the eighth batch, however many signals they hold: the
sealed split's 1,171 signals give eight batches of at least 140 and leave a spare of about 40, not a ninth batch,
and they are not used. A failed batch is replaced from the reserve split instead (decision 5 of the
preregistration): `draw_replacement` draws one batch `p2-r1` by the same rule from the stream `phase2/spare`, once
the reserve has been fetched and analysed with the frozen kepler-5.

Only the evaluator may run it: it reads the sealed split. The draw is written to the sealed ledger (`Phase2Batch`,
one record a batch, with its stars) and, as counts only, to the public records (`Phase2Draw`). It is refused while
the Phase 2 preregistration is not recorded (`Preregistration` `phase2`, its file's SHA-256 as it is on disk), and
when a draw is recorded already.
"""

from __future__ import annotations

import hashlib
import math
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from ..analysis.run import CONTROL_VARIANTS
from ..records import RecordStore
from ..records.seeds import stream, stream_entropy

STREAM = "phase2/batches"
REPLACEMENT_STREAM = "phase2/spare"
REPLACEMENT = "p2-r1"
BATCHES = [f"p2-{i}" for i in range(1, 9)]
SPARE = "p2-spare"
SAMPLE, METHOD, SPLIT = "phase1", "kepler-5", "sealed"


def draw(signals_by_star: Mapping[int, int], master_seed: int, *, min_signals: int = 140,
         names: list[str] = BATCHES, stream_name: str = STREAM) -> dict[str, list[int]]:
    """Stars into batches: `{name: [star, ...], ..., SPARE: [...]}`, each in the order drawn. Pure: the same counts
    and seed give the same draw. Raises when the stars do not fill every batch."""
    stars = sorted(signals_by_star)  # a fixed order before the shuffle, so the draw does not depend on dict order
    if any(signals_by_star[s] < 1 for s in stars):
        raise ValueError("a star with no signal has no place in a batch")
    rng = stream(master_seed, stream_name)
    order = [stars[i] for i in rng.permutation(len(stars))]
    out: dict[str, list[int]] = {}
    it = iter(order)
    for name in names:
        cur, n = [], 0
        while n < min_signals:
            star = next(it, None)
            if star is None:
                raise ValueError(f"the stars run out in batch {name}: {n} signals of {min_signals}")
            cur.append(star)
            n += signals_by_star[star]
        out[name] = cur
    out[SPARE] = list(it)
    return out


def draw_replacement(signals_by_star: Mapping[int, int], master_seed: int, *, min_signals: int = 140) -> list[int]:
    """The one replacement batch from the reserve split's counts: the stars of `p2-r1`, in the order drawn."""
    return draw(signals_by_star, master_seed, min_signals=min_signals, names=[REPLACEMENT],
                stream_name=REPLACEMENT_STREAM)[REPLACEMENT]


def sealed_signal_counts(store: RecordStore, sealed) -> dict[int, int]:
    """The non-control signals of kepler-5 on each star of the sealed split (stars without one are not listed)."""
    split = {int(r.key.split("/")[1]) for r in sealed.records("SplitAssignment")
             if r.key.startswith(SAMPLE + "/") and r.payload.get("split") == SPLIT}
    out: dict[int, int] = {}
    for r in store.records("Signal"):
        k = r.key.split("/")
        if len(k) != 4 or k[0] != METHOD or k[2] in CONTROL_VARIANTS:
            continue
        kic = int(k[1])
        sde = r.payload.get("sde")
        if kic in split and isinstance(sde, (int, float)) and math.isfinite(sde):
            out[kic] = out.get(kic, 0) + 1
    return out


def run(cache: Path, preregistration: Path, *, sample_config: Path = Path("config/sample-phase1.toml"),
        min_signals: int = 140) -> dict[str, Any]:
    """Draws and records the batches; returns the public counts."""
    from ..records.sealed import SealedLedger  # the evaluator's step: only it reads the sealed split

    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    pre = store.get("Preregistration", "phase2")
    sha = hashlib.sha256(preregistration.read_bytes()).hexdigest()
    if pre is None:
        raise PermissionError("the Phase 2 preregistration is not recorded: no batch is drawn before it")
    if pre.payload.get("sha256") != sha:
        raise PermissionError(f"{preregistration} is not the recorded preregistration ({sha[:12]}… on disk, "
                              f"{str(pre.payload.get('sha256'))[:12]}… recorded)")
    if store.get("Phase2Draw", "phase2") is not None:
        raise PermissionError("the Phase 2 batches are drawn already; a failed batch is redrawn into the spare")
    cfg = tomllib.loads(sample_config.read_text())
    master = int(cfg["master_seed"])
    counts = sealed_signal_counts(store, sealed)
    batches = draw(counts, master, min_signals=min_signals)
    entropy = stream_entropy(master, STREAM)
    for name, stars in batches.items():
        sealed.put("Phase2Batch", f"phase2/{name}", {"stars": stars, "signals": sum(counts[s] for s in stars),
                                                     "stream": STREAM, "entropy": str(entropy)})
    public = {"preregistration_sha256": sha, "stream": STREAM, "entropy": str(entropy), "min_signals": min_signals,
              "batches": {name: {"stars": len(stars), "signals": sum(counts[s] for s in stars)}
                          for name, stars in batches.items()}}
    store.put("Phase2Draw", "phase2", public)
    return public


def batch_stars(cache: Path, name: str) -> set[int]:
    """The stars of a drawn Phase 2 batch, read from the sealed ledger for the dossier writer (`dossiers --phase2`),
    which keys their pseudonyms by the batch's name. Nothing of it is printed."""
    from ..records.sealed import SealedLedger

    if name not in BATCHES + [REPLACEMENT]:
        raise ValueError(f"no Phase 2 batch: {name!r}")
    rec = SealedLedger(cache / "sealed").get("Phase2Batch", f"phase2/{name}")
    if rec is None:
        raise PermissionError(f"{name} is not drawn")
    return {int(k) for k in rec.payload["stars"]}
