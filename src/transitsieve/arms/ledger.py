"""Arm B's spending ledger (implementation plan T7; pilot plan, "Spending ledger", tier 1).

One `ArmBCall` record per provider call, written right after the reply: provider, model, the provider's token counts,
the number of pictures, the price from the frozen price table and the tag `arm-b`, so a reconciliation against the
provider's usage export (tier 2) can pick arm B's calls out of a bill FORUM shares. A call that fails after it was
sent is booked too, at its worst case, since the provider may have billed it.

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
from .providers import Image, Part, Reply, Text

TAG = "arm-b"
TYPE = "ArmBCall"


class CapReached(Exception):
    pass


@dataclass(frozen=True)
class Price:
    """One model's frozen prices: USD per million tokens in and out, the bound of one picture's input tokens."""
    provider: str
    model: str
    usd_per_mtok_in: float
    usd_per_mtok_out: float
    image_tokens_max: int
    source: str
    as_of: str

    def cost(self, tokens_in: int, tokens_out: int) -> float:
        return tokens_in * self.usd_per_mtok_in / 1e6 + tokens_out * self.usd_per_mtok_out / 1e6

    def as_record(self) -> dict[str, Any]:
        return dict(self.__dict__)


def read_prices(path: Path, provider: str, model: str) -> Price:
    """The price of `provider`/`model` from a price table: `[[price]]` entries, each with its source and date."""
    doc = tomllib.loads(path.read_text(encoding="utf-8"))
    for p in doc.get("price", []):
        if p.get("provider") == provider and p.get("model") == model:
            missing = [k for k in ("usd_per_mtok_in", "usd_per_mtok_out", "image_tokens_max", "source", "as_of")
                       if k not in p]
            if missing:
                raise ValueError(f"{path}: the price of {provider}/{model} lacks {missing}")
            price = Price(provider, model, float(p["usd_per_mtok_in"]), float(p["usd_per_mtok_out"]),
                          int(p["image_tokens_max"]), str(p["source"]), str(p["as_of"]))
            if min(price.usd_per_mtok_in, price.usd_per_mtok_out) <= 0 or price.image_tokens_max <= 0:
                raise ValueError(f"{path}: the price of {provider}/{model} is not positive")
            return price
    raise ValueError(f"{path}: no price for {provider}/{model}")


def tokens_in_bound(system: str, parts: list[Part], price: Price) -> int:
    chars = len(system) + sum(len(p.text) for p in parts if isinstance(p, Text))
    return math.ceil(chars / 3) + price.image_tokens_max * sum(isinstance(p, Image) for p in parts) + 64


class Ledger:
    def __init__(self, store: RecordStore, run: str, price: Price, cap_usd: float):
        if cap_usd <= 0:
            raise ValueError("a cap is a positive amount")
        self.store, self.run, self.price, self.cap_usd = store, run, price, cap_usd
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

    def book(self, what: str, parts: list[Part], reply: Reply | None, worst: float, error: str = "") -> dict:
        n = len(self.calls)
        images = sum(isinstance(p, Image) for p in parts)
        if reply is not None:
            usd = self.price.cost(reply.tokens_in, reply.tokens_out)
            entry = {"tokens_in": reply.tokens_in, "tokens_out": reply.tokens_out, "request_id": reply.request_id,
                     "stop": reply.stop, "usage": reply.usage}
        else:  # sent, no reply: perhaps billed, booked at the worst case
            usd, entry = worst, {"tokens_in": None, "tokens_out": None, "request_id": "", "stop": "", "usage": {}}
        payload = {"tag": TAG, "run": self.run, "n": n, "what": what, "provider": self.price.provider,
                   "model": self.price.model, "images": images, "usd": round(usd, 6), "worst_usd": round(worst, 6),
                   "estimated": reply is None, "error": error, "price": self.price.as_record(), **entry}
        self.store.put(TYPE, f"{self.run}/{n:05d}", payload)
        self.calls.append(payload)
        return payload
