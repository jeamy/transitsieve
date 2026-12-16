"""Arm B's model calls through pi-ai (implementation plan T7), the library FORUM's model process uses as well, so arm
B and arm C reach their models through the same layer.

`pi-bridge/bridge.mjs` (Node, `@earendil-works/pi-ai` pinned in `pi-bridge/package.json`) runs as one child process
for a run and answers JSON lines: `describe` (the catalog entry of a model: whether it takes pictures, its prices per
million tokens, its picture limit per request, and how this machine's credentials reach its provider: an API key or a
sign-in, and whether that sign-in is a subscription) and `complete` (text and JPEGs in, text, the token counts and
pi-ai's cost out).

The credentials are in transitsieve's own file (`config/pi-credentials.json`, mode 600, outside git), filled by the
person with `transitsieve pi-login`: never the pi CLI's auth.json, never FORUM's store, no key from the environment.
"""

from __future__ import annotations

import base64
import json
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
BRIDGE = ROOT / "pi-bridge" / "bridge.mjs"
DEFAULT_CREDENTIALS = Path("config/pi-credentials.json")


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
    tokens_in: int  # input, cache reads and cache writes: all billed as input
    tokens_out: int
    request_id: str = ""
    stop: str = ""  # pi-ai's stop reason ("length": the answer was cut at max_tokens)
    usage: dict[str, Any] = field(default_factory=dict)
    pi_usd: float | None = None  # pi-ai's cost of the call: the provider's when `pi_usd_billed`, else its catalog's
    pi_usd_billed: bool = False


class ProviderError(Exception):
    """A call that gave no answer. `sent`: it may have reached the provider, so it may have been billed."""

    def __init__(self, message: str, sent: bool):
        super().__init__(message)
        self.sent = sent


def bridge_ready() -> str | None:
    """None when the bridge can run, else what is missing."""
    if shutil.which("node") is None:
        return "node is not on PATH"
    if not (BRIDGE.parent / "node_modules" / "@earendil-works" / "pi-ai").exists():
        return f"pi-ai is not installed: npm ci --prefix {BRIDGE.parent}"
    return None


class PiBridge:
    """One `bridge.mjs serve` child, one request at a time."""

    def __init__(self, credentials: Path = DEFAULT_CREDENTIALS, *, timeout_ms: int = 600_000):
        missing = bridge_ready()
        if missing:
            raise ProviderError(missing, sent=False)
        self.timeout_ms = timeout_ms
        self._n = 0
        self._p = subprocess.Popen(["node", str(BRIDGE), "serve", "--credentials", str(credentials)],
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def _call(self, req: dict[str, Any]) -> dict[str, Any]:
        self._n += 1
        req = {"id": self._n, **req}
        assert self._p.stdin and self._p.stdout
        try:
            self._p.stdin.write(json.dumps(req) + "\n")
            self._p.stdin.flush()
            line = self._p.stdout.readline()
        except (BrokenPipeError, OSError) as e:
            raise ProviderError(f"the pi bridge ended: {e}", sent=req["op"] == "complete") from e
        if not line:
            raise ProviderError(f"the pi bridge ended (exit {self._p.poll()})", sent=req["op"] == "complete")
        ans = json.loads(line)
        if ans.get("id") != req["id"]:
            raise ProviderError(f"the pi bridge answered request {ans.get('id')}, not {req['id']}", sent=True)
        return ans

    def describe(self, provider: str, model: str) -> dict[str, Any]:
        ans = self._call({"op": "describe", "provider": provider, "model": model})
        if "error" in ans:
            raise ProviderError(ans["error"], sent=False)
        return ans

    def send(self, model: str, system: str, parts: list[Part], max_tokens: int, *, provider: str) -> Reply:
        wire = [{"text": p.text} if isinstance(p, Text) else {"jpeg_b64": base64.b64encode(p.jpeg).decode("ascii")}
                for p in parts]
        ans = self._call({"op": "complete", "provider": provider, "model": model, "system": system, "parts": wire,
                          "max_tokens": max_tokens, "timeout_ms": self.timeout_ms})
        if "error" in ans:
            raise ProviderError(f"{provider}/{model}: {ans['error']}", sent=bool(ans.get("sent", True)))
        u = ans.get("usage") or {}
        tin = int(u.get("input", 0)) + int(u.get("cacheRead", 0)) + int(u.get("cacheWrite", 0))
        cost = ans.get("cost") or {}
        if not ans.get("text"):
            raise ProviderError(f"{provider}/{model}: no text in the answer (stop {ans.get('stop')!r})", sent=True)
        return Reply(ans["text"], tin, int(u.get("output", 0)), ans.get("responseId", ""), ans.get("stop", ""), u,
                     float(cost["total"]) if "total" in cost else None, bool(cost.get("fromProvider")))

    def close(self) -> None:
        if self._p.poll() is None:
            assert self._p.stdin
            self._p.stdin.close()
            try:
                self._p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self._p.kill()


def login(provider: str, kind: str, credentials: Path = DEFAULT_CREDENTIALS) -> int:
    """The sign-in in the person's own terminal: an API key (`api_key`) or a sign-in (`oauth`, a subscription where the
    provider's sign-in is one). transitsieve never sees what is typed; the bridge writes the credential file."""
    missing = bridge_ready()
    if missing:
        print(missing)
        return 2
    return subprocess.call(["node", str(BRIDGE), "login", "--credentials", str(credentials), provider, kind])


def logout(provider: str, credentials: Path = DEFAULT_CREDENTIALS) -> int:
    return subprocess.call(["node", str(BRIDGE), "logout", "--credentials", str(credentials), provider])
