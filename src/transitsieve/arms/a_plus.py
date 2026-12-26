"""Arm A+: arm A's order with suspicious signals moved behind the others (docs/phase5-plan-simplified-2026-12-26.md).

A signal is suspicious when one of the search's own diagnostics crosses a limit of the rule file: the odd and even
depths differ, there is a secondary eclipse, the centroid moves in transit, much of the aperture's light is foreign,
or the dip is too deep for a planet. Within the clean and within the suspicious signals the order is by the rule's
`order` (`sde`: arm A's; `snr`: SNR, then SDE), then by pseudonym, so it is total.

Its input is the public `PoolScore` and `PoolDiagnostics` records of a dossier set; no label, no sealed ledger
(`tests/test_import_graph.py`). A signal without a `PoolDiagnostics` record stops the ranking: it would silently rank
as arm A does. A diagnostic the search could not measure (None) does not make a signal suspicious; the ranking counts
them. The `Ranking` record `A+/<method>/<batch>/<template>` holds the digests of the rule file and of the input.
"""

from __future__ import annotations

import hashlib
import math
import tomllib
from pathlib import Path
from typing import Any

from ..records import RecordStore
from ..records.store import digest
from . import a as arm_a

TYPE = "Ranking"
# limit in the rule file -> (field of PoolDiagnostics, whether a value is suspicious)
LIMITS = {
    "odd_even_sigma_max": ("odd_even_sigma", lambda v, x: v >= x),
    "secondary_sigma_max": ("secondary_sigma", lambda v, x: v >= x),
    "centroid_sigma_max": ("centroid_sigma", lambda v, x: v >= x),
    "crowdsap_min": ("crowdsap", lambda v, x: v < x),
    "depth_ppm_max": ("depth_ppm", lambda v, x: v >= x),
}
FIELDS = tuple(f for f, _ in LIMITS.values())
ORDERS = ("sde", "snr")


def check_rule(doc: dict[str, Any]) -> dict[str, Any]:
    """The rule of a rule file, refused when a name is unknown or a limit no number. A limit left out is off."""
    unknown = set(doc) - {"name", "order", "limits"}
    limits = doc.get("limits", {})
    unknown |= set(limits) - set(LIMITS)
    if unknown:
        raise ValueError(f"unknown in the A+ rule: {sorted(unknown)}")
    if doc.get("order") not in ORDERS:
        raise ValueError(f"the A+ rule's order is one of {ORDERS}")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in limits.values()):
        raise ValueError("a limit of the A+ rule is no finite number")
    return {"name": str(doc["name"]), "order": doc["order"], "limits": dict(limits)}


def load_rule(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    return check_rule(tomllib.loads(raw.decode())), hashlib.sha256(raw).hexdigest()


def _number(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def suspicious(diag: dict[str, Any], rule: dict[str, Any]) -> bool:
    for name, limit in rule["limits"].items():
        f, crosses = LIMITS[name]
        if _number(diag[f]) and crosses(diag[f], limit):
            return True
    return False


def order_key(score: dict[str, Any], diag: dict[str, Any], rule: dict[str, Any]) -> tuple:
    key = arm_a.order_key(score)  # (-sde, no snr, -snr, pid); refuses a signal without a finite SDE
    if rule["order"] == "snr":
        key = (key[1], key[2], key[0], key[3])
    return (suspicious(diag, rule), *key)


def rank(scores: list[dict[str, Any]], diags: dict[str, dict[str, Any]], rule: dict[str, Any]) -> list[str]:
    """The pseudonyms in arm A+'s order. Refuses a pseudonym twice and a signal without its diagnostics."""
    pids = [s["pid"] for s in scores]
    if len(set(pids)) != len(pids):
        raise ValueError("a pseudonym twice in the pool")
    missing = [p for p in pids if p not in diags or any(f not in diags[p] for f in FIELDS)]
    if missing:
        raise ValueError(f"{len(missing)} of {len(pids)} signals have no complete PoolDiagnostics record")
    return [s["pid"] for s in sorted(scores, key=lambda s: order_key(s, diags[s["pid"]], rule))]


def ranking(store: RecordStore, method: str, batch: str, template: str, rule: dict[str, Any],
            rule_sha: str) -> dict[str, Any]:
    base = arm_a.ranking(store, method, batch, template)  # the pool's checks: not empty, one method file
    scores = arm_a.pool(store, method, batch, template)
    prefix = f"{method}/{batch}/{template}/"
    diags = {r.payload["pid"]: r.payload for r in store.records("PoolDiagnostics")
             if r.key.removeprefix("tess/").startswith(prefix)}
    if any(d["method"] != base["method_sha256"] for d in diags.values()):
        raise ValueError(f"the diagnostics of {method}/{batch}/{template} are of another method file")
    order = rank(scores, diags, rule)
    used = [LIMITS[n][0] for n in rule["limits"]]
    canon = [{"pid": p, **{f: diags[p][f] for f in FIELDS}} for p in sorted(order)]
    return {"arm": "A+", "method": method, "method_sha256": base["method_sha256"], "batch": batch,
            "template": template, "rule": rule, "rule_sha256": rule_sha, "scores_digest": base["scores_digest"],
            "diagnostics_digest": digest(canon),
            "suspicious": sum(suspicious(diags[p], rule) for p in order),
            "unmeasured": {f: sum(not _number(diags[p][f]) for p in order) for f in used}, "order": order}


def cmd_rank_a_plus(cache: Path, method: str, batch: str, template: str, config: Path) -> int:
    store = RecordStore(cache / "records")
    payload = ranking(store, method, batch, template, *load_rule(config))
    status = store.put(TYPE, f"A+/{method}/{batch}/{template}", payload)
    print(f'{{"ranking": "A+/{method}/{batch}/{template}", "candidates": {len(payload["order"])}, '
          f'"suspicious": {payload["suspicious"]}, "record": "{status}"}}')
    return 0
