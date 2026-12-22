"""The evaluation batches of Phase 3 (phi-spaces docs/transitsieve-phase3-tess-plan-2026-12-18.en.md, P3.10): the
dossier batches of a frozen method's signals on the evaluation field's sealed split, on which arms A and B are compared:
seven of tess-0, six of tess-4 (`BATCHES`; the preregistration's eight do not fill at 140 signals, deviation 2 of
preregistrations/phase3/deviations.md, decided on the signal counts before the draw and before any label was read).

The rule is the development batches' (`dev_batches.py`), itself Phase 2's: by star, from a named stream of the
evaluation field's master seed (`config/sample-tess-eval.toml`), at least `MIN_SIGNALS` and at most `MAX_SIGNALS`
signals a batch, a star's signals in one batch, what is left the spare. Each frozen method has its own batches,
named `<method>-e1` to `<method>-e<n>` (a pseudonym is keyed by its batch, so the names differ between methods), drawn
from the stream `phase3/eval/<method>`. A failed batch is replaced once from the reserve split, `<method>-r1`, by the
same rule from the stream `phase3/eval-spare/<method>`, once the reserve has been fetched and analysed with the
method.

Only the evaluator runs it: it reads the sealed split. It is refused while the Phase 3 preregistration is not recorded
(`Preregistration phase3`, its file's SHA-256 as it is on disk) and when the method's draw is recorded already. The
stars go to the sealed ledger (`Phase3EvalBatch phase3/<batch>`), counts only to the public `Phase3EvalDraw
phase3/<method>`.
"""

from __future__ import annotations

import hashlib
import tomllib
from pathlib import Path
from typing import Any

from ..analysis.run import load_method, tasks_of
from ..blinding.run import signals_of
from ..records import RecordStore
from ..records.seeds import stream_entropy
from .dev_batches import MAX_SIGNALS, MIN_SIGNALS, counts_of, draw_sample

SAMPLE = "tess/eval"
SEED_FILE = Path("config/sample-tess-eval.toml")
SPLIT, RESERVE = "sealed", "reserve"
BATCHES = {"tess-0": 7, "tess-4": 6}  # deviation 2, 22 December 2026; no other method has evaluation batches


def names(method: str) -> list[str]:
    if method not in BATCHES:
        raise ValueError(f"{method} is no frozen method of Phase 3: it has no evaluation batches")
    return [f"{method}-e{i}" for i in range(1, BATCHES[method] + 1)]


def replacement(method: str) -> str:
    return f"{method}-r1"


def _preregistered(store: RecordStore, preregistration: Path) -> str:
    pre = store.get("Preregistration", "phase3")
    sha = hashlib.sha256(preregistration.read_bytes()).hexdigest()
    if pre is None:
        raise PermissionError("the Phase 3 preregistration is not recorded: no evaluation batch is drawn before it")
    if pre.payload.get("sha256") != sha:
        raise PermissionError(f"{preregistration} is not the recorded preregistration")
    return sha


def _counts(cache: Path, store: RecordStore, method: str, split: str) -> dict[int, int]:
    from ..records.sealed import SealedLedger

    members = {int(r.key.rsplit("/", 1)[1]) for r in SealedLedger(cache / "sealed").records("SplitAssignment")
               if r.key.startswith(SAMPLE + "/") and r.payload["split"] == split}
    if not members:
        raise PermissionError(f"no star of {SAMPLE} in the split {split}")
    return counts_of(signals_of(store, method), tasks_of(store, members, False, SAMPLE), members, set())


def run(cache: Path, method_path: Path, preregistration: Path) -> dict[str, Any]:
    """Draws and records the method's batches (`names`); returns the public counts."""
    from ..records.sealed import SealedLedger

    method = load_method(method_path)[0]["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    sha = _preregistered(store, preregistration)
    if store.get("Phase3EvalDraw", f"phase3/{method}") is not None:
        raise PermissionError(f"the evaluation batches of {method} are drawn already; a failed batch is replaced once")
    master = int(tomllib.loads(SEED_FILE.read_text())["master_seed"])
    stream_name = f"phase3/eval/{method}"
    counts = _counts(cache, store, method, SPLIT)
    out = _draw(counts, master, names(method), stream_name)
    entropy = str(stream_entropy(master, stream_name))
    for name in names(method):
        sealed.put("Phase3EvalBatch", f"phase3/{name}", {"stars": out[name], "signals": sum(counts[s] for s in out[name]),
                                                         "sample": SAMPLE, "split": SPLIT, "method": method,
                                                         "stream": stream_name, "entropy": entropy})
    public = {"preregistration_sha256": sha, "method": method, "stream": stream_name, "entropy": entropy,
              "min_signals": MIN_SIGNALS, "max_signals": MAX_SIGNALS, "signals": sum(counts.values()),
              "stars_with_signals": len(counts),
              "batches": {n: {"stars": len(out[n]), "signals": sum(counts[s] for s in out[n])} for n in names(method)},
              "spare": {"stars": len(out["spare"]), "signals": sum(counts[s] for s in out["spare"])}}
    store.put("Phase3EvalDraw", f"phase3/{method}", public)
    return public


def _draw(counts: dict[int, int], master: int, batch_names: list[str], stream_name: str) -> dict[str, list[int]]:
    from ..phase2.draw import SPARE, draw

    out = draw(counts, master, min_signals=MIN_SIGNALS, names=batch_names, stream_name=stream_name)
    for name in batch_names:
        n = sum(counts[s] for s in out[name])
        if n > MAX_SIGNALS:
            raise ValueError(f"{name} holds {n} signals, more than {MAX_SIGNALS}")
    return {n: out[n] for n in batch_names} | {"spare": out[SPARE]}


def run_replacement(cache: Path, method_path: Path, preregistration: Path) -> dict[str, Any]:
    """The one replacement batch from the reserve split, after it is fetched and analysed with the method."""
    from ..records.sealed import SealedLedger

    method = load_method(method_path)[0]["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    _preregistered(store, preregistration)
    name = replacement(method)
    if store.get("Phase3EvalDraw", f"phase3/{name}") is not None:
        raise PermissionError(f"{name} is drawn already")
    master = int(tomllib.loads(SEED_FILE.read_text())["master_seed"])
    stream_name = f"phase3/eval-spare/{method}"
    counts = _counts(cache, store, method, RESERVE)
    stars = _draw(counts, master, [name], stream_name)[name]
    n = sum(counts[s] for s in stars)
    sealed.put("Phase3EvalBatch", f"phase3/{name}", {"stars": stars, "signals": n, "sample": SAMPLE, "split": RESERVE,
                                                     "method": method, "stream": stream_name,
                                                     "entropy": str(stream_entropy(master, stream_name))})
    public = {"method": method, "stream": stream_name, "stars": len(stars), "signals": n}
    store.put("Phase3EvalDraw", f"phase3/{name}", public)
    return public


def batch_stars(cache: Path, batch: str) -> set[int]:
    from ..records.sealed import SealedLedger

    rec = SealedLedger(cache / "sealed").get("Phase3EvalBatch", f"phase3/{batch}")
    if rec is None:
        raise PermissionError(f"{batch} is not drawn")
    return {int(s) for s in rec.payload["stars"]}


def dossiers(cache: Path, method_path: Path, batch: str, workers: int | None = None) -> int:
    from ..blinding.run import cmd_dossiers

    rec_method = load_method(method_path)[0]["name"]
    if not batch.startswith(rec_method + "-"):
        raise ValueError(f"{batch} is not a batch of {rec_method}")
    return cmd_dossiers(cache, method_path, SEED_FILE, workers, batch_stars(cache, batch), batch=batch,
                        sample_key=SAMPLE)
