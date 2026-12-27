"""Arm B's spending ledger (implementation plan T7; pilot plan, "Spending ledger", tier 1).

One `ArmBCall` record per model call, keyed by the call's id and written right after the reply: provider, model, the
token counts FORUM's model process reports, the number of pictures, the price frozen at the run's first start and the
tag `arm-b`, so a reconciliation against the provider's usage export (tier 2) can pick arm B's calls out of a bill
FORUM shares. Beside the booked amount each record keeps FORUM's own cost of the call (pi-ai's catalog price). A call
that fails after it was sent is booked too, at its worst case, since the provider may have billed it. The same call id
is booked once: a resume that fetches an answer FORUM already holds books nothing again.

The price is a price table (`[[price]]` entries with their source and date) the run file names, frozen into the run's
plan; at the first start it is held to FORUM's blended list price of the model. On a subscription's sign-in the calls
are not billed per token: the ledger then books what they would cost at that price (slot accounting), marked
`subscription`, and the cap holds against that.

The cap is checked before each call against the call's worst case: the input bounded from above (the characters of
the text over three, plus each picture at the price table's bound per picture) and `max_tokens` out. A run stops when
the spent amount plus the next call's worst case would pass the cap; the cap is never passed by a call's answer.
"""

from __future__ import annotations

import math
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ..records import RecordStore
from .model import Image, Part, Reply, Text

TAG = "arm-b"
TYPE = "ArmBCall"
UNUSABLE = "ArmBUnusable"


class CapReached(Exception):
    pass


@dataclass(frozen=True)
class Price:
    """One model's frozen prices: USD per million tokens in and out, the bound of one picture's input tokens, and the
    prompt cache's rates (a write and a read per million tokens; missing in a plan frozen before 2026-12-17: priced as
    input, as the ledger did then)."""
    provider: str
    model: str
    usd_per_mtok_in: float
    usd_per_mtok_out: float
    image_tokens_max: int
    source: str
    as_of: str
    usd_per_mtok_cache_write: float | None = None
    usd_per_mtok_cache_read: float | None = None

    def cost(self, tokens_in: int, tokens_out: int) -> float:
        """The worst case of `tokens_in` and `tokens_out`: input at the dearer of input and a cache write."""
        rate_in = max(self.usd_per_mtok_in, self.usd_per_mtok_cache_write or 0.0)
        return tokens_in * rate_in / 1e6 + tokens_out * self.usd_per_mtok_out / 1e6

    def cost_of(self, usage: dict[str, Any], tokens_in: int, tokens_out: int) -> float:
        """What a reply cost: its usage split into plain input, cache writes and cache reads where the provider gave
        them, else every input token at the input price."""
        if not usage or not any(k in usage for k in ("cacheWrite", "cacheRead")):
            return tokens_in * self.usd_per_mtok_in / 1e6 + tokens_out * self.usd_per_mtok_out / 1e6
        write = self.usd_per_mtok_cache_write if self.usd_per_mtok_cache_write is not None else self.usd_per_mtok_in
        read = self.usd_per_mtok_cache_read if self.usd_per_mtok_cache_read is not None else self.usd_per_mtok_in
        plain = int(usage.get("input", 0))
        return (plain * self.usd_per_mtok_in + int(usage.get("cacheWrite", 0)) * write
                + int(usage.get("cacheRead", 0)) * read + tokens_out * self.usd_per_mtok_out) / 1e6

    def as_record(self) -> dict[str, Any]:
        return dict(self.__dict__)

    @staticmethod
    def from_record(d: dict[str, Any]) -> "Price":
        return Price(**d)


def blended(price: Price) -> float:
    """FORUM's blended list price per million tokens: 0.8 input + 0.2 output."""
    return 0.8 * price.usd_per_mtok_in + 0.2 * price.usd_per_mtok_out


def read_prices(path: Path, provider: str, model: str) -> Price:
    """The price of `provider`/`model` from a price table: `[[price]]` entries, each with its source and date."""
    doc = tomllib.loads(path.read_text(encoding="utf-8"))
    for p in doc.get("price", []):
        if p.get("provider") == provider and p.get("model") == model:
            missing = [k for k in ("usd_per_mtok_in", "usd_per_mtok_out", "image_tokens_max", "source", "as_of")
                       if k not in p]
            if missing:
                raise ValueError(f"{path}: the price of {provider}/{model} lacks {missing}")
            cache = {k: float(p[k]) for k in ("usd_per_mtok_cache_write", "usd_per_mtok_cache_read") if k in p}
            price = Price(provider, model, float(p["usd_per_mtok_in"]), float(p["usd_per_mtok_out"]),
                          int(p["image_tokens_max"]), str(p["source"]), str(p["as_of"]), **cache)
            if min(price.usd_per_mtok_in, price.usd_per_mtok_out, *cache.values()) <= 0 or price.image_tokens_max <= 0:
                raise ValueError(f"{path}: the price of {provider}/{model} is not positive")
            return price
    raise ValueError(f"{path}: no price for {provider}/{model}")


def tokens_in_bound(system: str, parts: list[Part], price: Price) -> int:
    chars = len(system) + sum(len(p.text) for p in parts if isinstance(p, Text))
    return math.ceil(chars / 3) + price.image_tokens_max * sum(isinstance(p, Image) for p in parts) + 64


class Ledger:
    def __init__(self, store: RecordStore, run: str, price: Price, cap_usd: float, *, subscription: bool = False):
        if cap_usd <= 0:
            raise ValueError("a cap is a positive amount")
        self.store, self.run, self.price, self.cap_usd = store, run, price, cap_usd
        self.subscription = subscription
        self.calls = [r.payload for r in store.records(TYPE) if r.key.startswith(f"{run}/")]

    @property
    def spent(self) -> float:
        return sum(c["usd"] for c in self.calls)

    def worst(self, system: str, parts: list[Part], max_tokens: int) -> float:
        return self.price.cost(tokens_in_bound(system, parts, self.price), max_tokens)

    def admit(self, system: str, parts: list[Part], max_tokens: int) -> float:
        worst = self.worst(system, parts, max_tokens)
        if self.spent + worst > self.cap_usd:
            raise CapReached(f"arm B's cap: {self.spent:.4f} spent, the next call may cost {worst:.4f}, "
                             f"the cap is {self.cap_usd:.2f} USD")
        return worst

    def held(self, call_id: str) -> dict | None:
        return next((c for c in self.calls if c.get("call_id") == call_id), None)

    def spoilt(self, what: str) -> int:
        """The calls for `what` that gave nothing usable: sent without an answer, or an answer that did not parse."""
        bad = {r.key for r in self.store.records(UNUSABLE) if r.key.startswith(f"{self.run}/")}
        return sum(1 for c in self.calls if c["what"] == what and
                   (c["estimated"] or f"{self.run}/{c.get('call_id')}" in bad))

    def unusable(self, call_id: str, why: str) -> None:
        self.store.put(UNUSABLE, f"{self.run}/{call_id}", {"run": self.run, "call_id": call_id, "why": why})

    def book(self, what: str, parts: list[Part], reply: Reply | None, worst: float, error: str = "", *,
             call_id: str) -> dict:
        had = self.held(call_id)
        if had is not None:  # the same call fetched again: booked once
            return had
        n = len(self.calls)
        images = sum(isinstance(p, Image) for p in parts)
        if reply is not None:
            usd = self.price.cost_of(reply.usage or {}, reply.tokens_in, reply.tokens_out)
            entry = {"tokens_in": reply.tokens_in, "tokens_out": reply.tokens_out, "request_id": reply.request_id,
                     "stop": reply.stop, "usage": reply.usage, "forum_usd": reply.forum_usd}
            if reply.model:
                entry["model_answered"] = reply.model
        else:  # sent, no reply: perhaps billed, booked at the worst case
            usd, entry = worst, {"tokens_in": None, "tokens_out": None, "request_id": "", "stop": "", "usage": {},
                                 "forum_usd": None}
        payload = {"tag": TAG, "run": self.run, "n": n, "call_id": call_id, "what": what,
                   "provider": self.price.provider, "model": self.price.model, "images": images,
                   "usd": round(usd, 6), "worst_usd": round(worst, 6), "estimated": reply is None,
                   "subscription": self.subscription, "error": error, "price": self.price.as_record(), **entry}
        self.store.put(TYPE, f"{self.run}/{call_id}", payload)
        self.calls.append(payload)
        return payload
