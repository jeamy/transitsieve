"""What arm B sends a model and gets back (implementation plan T7): text and pictures in, text and token counts out.

`forum_model.py` is the model in use (FORUM's model process over MCP); the tests use fakes of the same shape.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass(frozen=True)
class Image:
    jpeg: bytes
    label: str = ""  # the signal the picture shows (its pseudonym): the prompt names it beside the picture's place


@dataclass(frozen=True)
class Text:
    text: str


Part = Image | Text


@dataclass
class Reply:
    text: str
    tokens_in: int  # input, cache reads and cache writes: all billed as input
    tokens_out: int
    request_id: str = ""
    stop: str = ""
    usage: dict[str, Any] = field(default_factory=dict)
    forum_usd: float | None = None  # FORUM's cost of the call, as pi-ai's catalog prices it
    model: str = ""  # the model FORUM says answered (Phase 5 records it)


class ProviderError(Exception):
    """A call that gave no answer. `sent`: it may have reached the provider, so it may have been billed."""

    def __init__(self, message: str, sent: bool):
        super().__init__(message)
        self.sent = sent


class Model(Protocol):
    def describe(self, provider: str, model: str) -> dict[str, Any]:
        """`available`, `images`, `pictures` (the most a call takes), `usdPerM` (the blended list price, 0.8 input +
        0.2 output), `subscription`, `maxTokens`."""
        ...

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int, *, provider: str,
             call_id: str) -> Reply:
        """One call. The same `call_id` again returns the call it started, which is paid once."""
        ...
