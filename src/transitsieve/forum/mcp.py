"""The MCP client for FORUM and FILES (implementation plan T8): tools called over one HTTPS endpoint each.

Both servers speak the stateless MCP layer of phi-spaces (`docs/mcp-contract.en.md` there): one `POST` endpoint, one
JSON-RPC object per answer, no session. The client uses the 2026-07-28 generation, so every request carries its
version in `_meta` and the headers `MCP-Protocol-Version`, `Mcp-Method` and, for `tools/call`, `Mcp-Name`.

A tool's answer is its `structuredContent` (the data as an object); a tool error (`isError`) is `ToolError` with the
server's text, which is final for that call. A reply that never arrived (a timeout, a broken connection, a 5xx from a
proxy) is `LostReply`: the call may or may not have happened, so the caller reconciles before it acts again, as the
pilot plan's steps ask. The bearer token comes from a supplier (`oauth.py` in use, a constant in the tests); a 401
asks it once for a fresh token and repeats the call, which is safe because the server refused the first one.
"""

from __future__ import annotations

import itertools
import json
import time
from collections.abc import Callable
from typing import Any, Protocol

import httpx

PROTOCOL = "2026-07-28"
CLIENT = {"name": "transitsieve", "version": "0.1.0"}


class ToolError(Exception):
    """The server refused the call (a tool error or a JSON-RPC error): it did not happen."""


class LostReply(Exception):
    """No usable answer: the call may or may not have happened."""


class Tokens(Protocol):
    def access_token(self, *, fresh: bool = False) -> str: ...


class StaticTokens:
    def __init__(self, token: str):
        self.token = token

    def access_token(self, *, fresh: bool = False) -> str:
        return self.token


class McpClient:
    def __init__(self, endpoint: str, tokens: Tokens, *, client: httpx.Client | None = None, timeout: float = 120.0,
                 max_wait: float = 60.0, sleep: Callable[[float], None] = time.sleep):
        self.endpoint, self.tokens = endpoint, tokens
        self.http = client or httpx.Client(timeout=timeout, headers={"user-agent": "transitsieve/0.1"})
        self.max_wait, self.sleep = max_wait, sleep
        self._ids = itertools.count(1)

    def _post(self, method: str, params: dict[str, Any], name: str | None, token: str) -> httpx.Response:
        body = {"jsonrpc": "2.0", "id": next(self._ids), "method": method,
                "params": {**params, "_meta": {"io.modelcontextprotocol/protocolVersion": PROTOCOL,
                                               "io.modelcontextprotocol/clientCapabilities": {},
                                               "io.modelcontextprotocol/clientInfo": CLIENT}}}
        headers = {"authorization": f"Bearer {token}", "content-type": "application/json",
                   "accept": "application/json", "mcp-protocol-version": PROTOCOL, "mcp-method": method}
        if name is not None:
            headers["mcp-name"] = name
        try:
            return self.http.post(self.endpoint, content=json.dumps(body), headers=headers)
        except (httpx.TimeoutException, httpx.NetworkError, httpx.RemoteProtocolError) as e:
            raise LostReply(f"{method} {name or ''}: {e!r}") from e

    def request(self, method: str, params: dict[str, Any] | None = None, *, name: str | None = None) -> Any:
        params = params or {}
        fresh = False
        waited = 0.0
        while True:
            r = self._post(method, params, name, self.tokens.access_token(fresh=fresh))
            if r.status_code == 401 and not fresh:
                fresh = True  # refused before it ran: a fresh token, once
                continue
            if r.status_code == 429:
                wait = float(r.headers.get("retry-after", "5"))
                if waited + wait > self.max_wait:
                    raise ToolError(f"{method} {name or ''}: rate limited for {wait} s")
                self.sleep(wait)
                waited += wait
                continue
            if r.status_code >= 500:
                raise LostReply(f"{method} {name or ''}: HTTP {r.status_code}")
            try:
                msg = r.json()
            except ValueError as e:
                if r.status_code >= 400:
                    raise ToolError(f"{method} {name or ''}: HTTP {r.status_code}") from e
                raise LostReply(f"{method} {name or ''}: no JSON in the answer") from e
            if "error" in msg:
                err = msg["error"]
                raise ToolError(f"{method} {name or ''}: {err.get('code')} {err.get('message')}")
            if r.status_code >= 400:
                raise ToolError(f"{method} {name or ''}: HTTP {r.status_code}")
            return msg.get("result")

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        result = self.request("tools/call", {"name": name, "arguments": arguments}, name=name)
        if not isinstance(result, dict):
            raise LostReply(f"{name}: an answer without a result")
        if result.get("isError"):
            text = " ".join(p.get("text", "") for p in result.get("content", []) if p.get("type") == "text")
            raise ToolError(f"{name}: {text.strip()}")
        data = result.get("structuredContent")
        if not isinstance(data, dict):
            raise LostReply(f"{name}: an answer without structured content")
        return data

    def tools(self) -> list[str]:
        return [t["name"] for t in (self.request("tools/list") or {}).get("tools", [])]

    def pages(self, name: str, arguments: dict[str, Any], *, items: str, cursor_in: str = "cursor",
              cursor_out: str = "next", limit: int = 1000) -> tuple[dict[str, Any], list[Any]]:
        """Every page of a paged tool: the first page's data and the items of all pages."""
        first = self.call(name, arguments)
        out = list(first.get(items, []))
        data, n = first, 0
        while data.get(cursor_out):
            n += 1
            if n > limit:
                raise ToolError(f"{name}: more than {limit} pages")
            data = self.call(name, {**arguments, cursor_in: data[cursor_out]})
            out += data.get(items, [])
        return first, out
