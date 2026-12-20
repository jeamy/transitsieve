"""Arm A: the frozen numerical score (implementation plan T7; pilot plan, Phase 2, "The three arms").

Arm A ranks a batch's candidate pool by the signal detection efficiency of the method's search (the `sde` of a
`Signal`, the SDE of the locally normalized spectrum under kepler-5), then by the signal-to-noise of the fitted depth
(`snr`, depth over its error from the BLS statistics: the matched depth, the in-transit sampling and the measured
noise), then by pseudonym, so the order is total and the same on every run. A signal without an SNR ranks after every
signal with one at the same SDE.

Its input is the public `PoolScore` records the dossier stage writes under the pseudonyms (`blinding/run.py`): the arms
never read the sealed ledger (`tests/test_import_graph.py`). The ranking is the `Ranking` record
`A/<method>/<batch>/<template>`, with the digest of the scores it was computed from, so a replay that reads the same
records gives the same order or a DigestConflict.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from ..records import RecordStore
from ..records.store import digest

RULE = "sde descending, then snr descending (none last), then pseudonym ascending"
TYPE = "Ranking"


def order_key(score: dict[str, Any]) -> tuple:
    sde, snr = score["sde"], score.get("snr")
    if not isinstance(sde, (int, float)) or not math.isfinite(sde):
        raise ValueError(f"{score.get('pid')}: no finite SDE")
    has_snr = isinstance(snr, (int, float)) and math.isfinite(snr)
    return (-sde, 0 if has_snr else 1, -snr if has_snr else 0.0, score["pid"])


def rank(scores: list[dict[str, Any]]) -> list[str]:
    """The pseudonyms in arm A's order. Refuses a pseudonym twice."""
    pids = [s["pid"] for s in scores]
    if len(set(pids)) != len(pids):
        raise ValueError("a pseudonym twice in the pool")
    return [s["pid"] for s in sorted(scores, key=order_key)]


def pool(store: RecordStore, method: str, batch: str, template: str) -> list[dict[str, Any]]:
    """The `PoolScore` payloads of one dossier set, `template` the first 12 hex digits of its template digest."""
    prefix = f"{method}/{batch}/{template}/"
    # a TESS dossier set's records carry the mission prefix (`tess/<method>/...`, Phase 3), Kepler's none
    return [r.payload for r in store.records("PoolScore") if r.key.removeprefix("tess/").startswith(prefix)]


def ranking(store: RecordStore, method: str, batch: str, template: str) -> dict[str, Any]:
    scores = pool(store, method, batch, template)
    if not scores:
        raise ValueError(f"no PoolScore of {method}/{batch}/{template}: run `transitsieve dossiers` for it")
    shas = {s["method"] for s in scores}
    if len(shas) != 1:
        raise ValueError(f"the pool of {method}/{batch}/{template} mixes method files")
    canon = sorted(({"pid": s["pid"], "sde": s["sde"], "snr": s.get("snr")} for s in scores), key=lambda s: s["pid"])
    return {"arm": "A", "method": method, "method_sha256": shas.pop(), "batch": batch, "template": template,
            "rule": RULE, "scores_digest": digest(canon), "order": rank(scores)}


def cmd_rank_a(cache: Path, method: str, batch: str, template: str) -> int:
    store = RecordStore(cache / "records")
    payload = ranking(store, method, batch, template)
    status = store.put(TYPE, f"A/{method}/{batch}/{template}", payload)
    print(f'{{"ranking": "A/{method}/{batch}/{template}", "candidates": {len(payload["order"])}, "record": "{status}"}}')
    return 0
