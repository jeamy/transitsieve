"""Arm B's provider clients (implementation plan T7): one small client per provider over `httpx`, no SDK.

Each sends one request of text and JPEGs and returns the text of the answer and the token counts the provider
reports. Nothing here retries, prices or caps: the ledger (`ledger.py`) books each call and checks the cap before it,
and arm B (`b.py`) decides what a failed or unparseable answer means.

The request shapes are the providers' documented REST forms:

- Anthropic: `POST /v1/messages` (`x-api-key`, `anthropic-version: 2023-06-01`), images as base64 `image` blocks;
  the reply's `usage.input_tokens`/`output_tokens` (cache reads and writes counted into the input, they are billed);
- OpenAI: `POST /v1/responses` (bearer key), images as `input_image` data URLs; `usage.input_tokens`/`output_tokens`;
- Google: `POST /v1beta/models/<model>:generateContent` (`x-goog-api-key`), images as `inline_data`;
  `usageMetadata.promptTokenCount`, and `candidatesTokenCount` plus `thoughtsTokenCount` as the output (both billed).

The tests hold the clients to answers written by hand in these shapes until a first real call replaces them.
"""

from __future__ import annotations

import base64
from dataclasses import dataclass, field
from typing import Any, Protocol

import httpx

PROVIDERS = ("anthropic", "openai", "google")


@dataclass(frozen=True)
class Image:
    jpeg: bytes
    label: str = ""  # what the text before it calls the picture, for the record only


@dataclass(frozen=True)
class Text:
    text: str


Part = Image | Text


@dataclass
class Reply:
    text: str
    tokens_in: int
    tokens_out: int
    request_id: str = ""
    stop: str = ""  # the provider's stop reason (a truncated answer is "max_tokens", "length", "MAX_TOKENS")
    usage: dict[str, Any] = field(default_factory=dict)  # the provider's own usage object, kept as it came


class ProviderError(Exception):
    """The provider refused or failed the request (an HTTP error, a blocked answer, a reply without text)."""

    def __init__(self, message: str, status: int | None = None):
        super().__init__(message)
        self.status = status


class Client(Protocol):
    provider: str

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int) -> Reply: ...


def _b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _check(r: httpx.Response, provider: str) -> dict[str, Any]:
    if r.status_code >= 400:
        raise ProviderError(f"{provider}: HTTP {r.status_code}: {r.text[:400]}", r.status_code)
    try:
        return r.json()
    except ValueError as e:
        raise ProviderError(f"{provider}: the reply is not JSON: {r.text[:200]!r}") from e


class _Base:
    provider = ""
    url = ""

    def __init__(self, key: str, *, http: httpx.Client | None = None, timeout: float = 300.0, url: str | None = None):
        if not key:
            raise ValueError(f"{self.provider}: no key")
        self._key = key
        self._http = http or httpx.Client(timeout=timeout)
        if url:
            self.url = url


class Anthropic(_Base):
    provider = "anthropic"
    url = "https://api.anthropic.com"

    def body(self, model: str, system: str, parts: list[Part], max_tokens: int) -> dict[str, Any]:
        content = [{"type": "text", "text": p.text} if isinstance(p, Text) else
                   {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": _b64(p.jpeg)}}
                   for p in parts]
        return {"model": model, "max_tokens": max_tokens, "system": system,
                "messages": [{"role": "user", "content": content}]}

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int) -> Reply:
        r = self._http.post(f"{self.url}/v1/messages", json=self.body(model, system, parts, max_tokens),
                            headers={"x-api-key": self._key, "anthropic-version": "2023-06-01"})
        return self.parse(_check(r, self.provider), r.headers.get("request-id", ""))

    @staticmethod
    def parse(j: dict[str, Any], request_id: str = "") -> Reply:
        u = j.get("usage") or {}
        text = "".join(b.get("text", "") for b in j.get("content") or [] if b.get("type") == "text")
        if not text:
            raise ProviderError(f"anthropic: no text in the reply (stop {j.get('stop_reason')!r})")
        tin = int(u.get("input_tokens", 0)) + int(u.get("cache_creation_input_tokens") or 0) + \
            int(u.get("cache_read_input_tokens") or 0)
        return Reply(text, tin, int(u.get("output_tokens", 0)), request_id or j.get("id", ""),
                     j.get("stop_reason") or "", u)


class OpenAI(_Base):
    provider = "openai"
    url = "https://api.openai.com"

    def body(self, model: str, system: str, parts: list[Part], max_tokens: int) -> dict[str, Any]:
        content = [{"type": "input_text", "text": p.text} if isinstance(p, Text) else
                   {"type": "input_image", "image_url": f"data:image/jpeg;base64,{_b64(p.jpeg)}"} for p in parts]
        return {"model": model, "instructions": system, "max_output_tokens": max_tokens, "store": False,
                "input": [{"role": "user", "content": content}]}

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int) -> Reply:
        r = self._http.post(f"{self.url}/v1/responses", json=self.body(model, system, parts, max_tokens),
                            headers={"authorization": f"Bearer {self._key}"})
        return self.parse(_check(r, self.provider), r.headers.get("x-request-id", ""))

    @staticmethod
    def parse(j: dict[str, Any], request_id: str = "") -> Reply:
        u = j.get("usage") or {}
        text = "".join(c.get("text", "") for item in j.get("output") or [] if item.get("type") == "message"
                       for c in item.get("content") or [] if c.get("type") == "output_text")
        stop = (j.get("incomplete_details") or {}).get("reason") or j.get("status") or ""
        if not text:
            raise ProviderError(f"openai: no text in the reply (status {j.get('status')!r}, {stop!r})")
        return Reply(text, int(u.get("input_tokens", 0)), int(u.get("output_tokens", 0)),
                     request_id or j.get("id", ""), stop, u)


class Google(_Base):
    provider = "google"
    url = "https://generativelanguage.googleapis.com"

    def body(self, model: str, system: str, parts: list[Part], max_tokens: int) -> dict[str, Any]:
        ps = [{"text": p.text} if isinstance(p, Text) else
              {"inline_data": {"mime_type": "image/jpeg", "data": _b64(p.jpeg)}} for p in parts]
        return {"systemInstruction": {"parts": [{"text": system}]}, "contents": [{"role": "user", "parts": ps}],
                "generationConfig": {"maxOutputTokens": max_tokens}}

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int) -> Reply:
        r = self._http.post(f"{self.url}/v1beta/models/{model}:generateContent",
                            json=self.body(model, system, parts, max_tokens), headers={"x-goog-api-key": self._key})
        return self.parse(_check(r, self.provider))

    @staticmethod
    def parse(j: dict[str, Any], request_id: str = "") -> Reply:
        u = j.get("usageMetadata") or {}
        cands = j.get("candidates") or []
        if not cands:
            raise ProviderError(f"google: no candidate (prompt feedback {j.get('promptFeedback')!r})")
        text = "".join(p.get("text", "") for p in (cands[0].get("content") or {}).get("parts") or []
                       if not p.get("thought"))
        stop = cands[0].get("finishReason") or ""
        if not text:
            raise ProviderError(f"google: no text in the reply (finish {stop!r})")
        out = int(u.get("candidatesTokenCount", 0)) + int(u.get("thoughtsTokenCount") or 0)
        return Reply(text, int(u.get("promptTokenCount", 0)), out, request_id or j.get("responseId", ""), stop, u)


def client(provider: str, key: str, **kw: Any) -> Client:
    try:
        return {"anthropic": Anthropic, "openai": OpenAI, "google": Google}[provider](key, **kw)
    except KeyError:
        raise ValueError(f"unknown provider {provider!r}, not one of {PROVIDERS}") from None
