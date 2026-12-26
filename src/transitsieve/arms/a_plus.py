"""Deterministic diagnostic baseline A+ for Phase 5.

A+ never reads labels or the sealed ledger. It ranks the public PoolScore records by placing
signals with suspicious diagnostics after clean signals, then applies Arm A's frozen order.
"""
from __future__ import annotations
import math
from typing import Any
from .a import pool

RULE = "diagnostically clean first (odd/even, secondary, centroid < 3; crowding and FLFRCSAP >= 0.8), then Arm A order"

def _bad(s: dict[str, Any]) -> bool:
    for key in ("odd_even_sigma", "secondary_sigma", "centroid_sigma"):
        v = s.get(key)
        if isinstance(v, (int, float)) and math.isfinite(v) and v >= 3.0:
            return True
    for key in ("crowdsap", "flfrcsap"):
        v = s.get(key)
        if isinstance(v, (int, float)) and math.isfinite(v) and v < 0.8:
            return True
    return False

def order_key(score: dict[str, Any]) -> tuple:
    sde, snr = score["sde"], score.get("snr")
    if not isinstance(sde, (int, float)) or not math.isfinite(sde):
        raise ValueError(f"{score.get('pid')}: no finite SDE")
    has_snr = isinstance(snr, (int, float)) and math.isfinite(snr)
    return (1 if _bad(score) else 0, -sde, 0 if has_snr else 1, -snr if has_snr else 0.0, score["pid"])

def rank(scores: list[dict[str, Any]]) -> list[str]:
    pids = [s["pid"] for s in scores]
    if len(set(pids)) != len(pids): raise ValueError("a pseudonym twice in the pool")
    return [s["pid"] for s in sorted(scores, key=order_key)]

def ranking(store, method: str, batch: str, template: str) -> dict[str, Any]:
    scores = pool(store, method, batch, template)
    if not scores: raise ValueError(f"no PoolScore of {method}/{batch}/{template}")
    shas = {s["method"] for s in scores}
    if len(shas) != 1: raise ValueError("pool mixes method files")
    from ..records.store import digest
    canon = sorted(({k: s.get(k) for k in ("pid", "sde", "snr", "odd_even_sigma", "secondary_sigma", "centroid_sigma", "crowdsap", "flfrcsap")} for s in scores), key=lambda s:s["pid"])
    return {"arm":"A+", "method":method, "method_sha256":shas.pop(), "batch":batch, "template":template,
            "rule":RULE, "scores_digest":digest(canon), "order":rank(scores)}
