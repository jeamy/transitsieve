"""The sign-in of the MCP client at FORUM and FILES (implementation plan T8): OAuth 2.1 with PKCE, as a public client.

- **Discovery**: the protected resource's metadata (`/.well-known/oauth-protected-resource<path>`) names the
  authorization server and the canonical resource; the server's metadata (`/.well-known/oauth-authorization-server`)
  names its endpoints.
- **Registration**: dynamic client registration (DCR, open on big) with a loopback redirect, `token_endpoint_auth_method`
  `none`; a loopback redirect matches with any port (RFC 8252), so one registration serves every sign-in.
- **Sign-in**, once, in the person's browser: the authorization URL with an S256 challenge, a state and the resource; a
  loopback listener on 127.0.0.1 takes the one redirect, checks the state and hands over the code; the code is
  exchanged for an access and a refresh token.
- **Refresh**: refresh tokens rotate, so the new one is written to the secret file before the access token is used; a
  refresh token used twice ends the grant on the server.

The secret file (`config/secrets.toml`, mode 600, never committed: `.gitignore`) keeps, per server label, the
endpoint, the client id and the refresh token under `[mcp.<label>]`; other sections (arm B's keys) are kept as they are.
Access tokens live in memory only.
"""

from __future__ import annotations

import base64
import hashlib
import http.server
import json
import os
import secrets
import threading
import time
import tomllib
import urllib.parse
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx

DEFAULT_SECRETS = Path("config/secrets.toml")
CLIENT_NAME = "transitsieve"


class SignInError(Exception):
    pass


# -- the secret file ---------------------------------------------------------------------------------------------

def _toml_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)  # a JSON string is a TOML basic string
    raise TypeError(f"the secret file holds strings and numbers, not {type(v).__name__}")


def _toml(doc: dict, prefix: str = "") -> str:
    plain = {k: v for k, v in doc.items() if not isinstance(v, dict)}
    tables = {k: v for k, v in doc.items() if isinstance(v, dict)}
    out = []
    if plain:
        if prefix:
            out.append(f"[{prefix}]")
        out += [f"{json.dumps(k)} = {_toml_value(v)}" for k, v in sorted(plain.items())]
        out.append("")
    for k, v in sorted(tables.items()):
        out.append(_toml(v, f"{prefix}.{json.dumps(k)}" if prefix else json.dumps(k)))
    return "\n".join(x for x in out if x is not None)


def read_secrets(path: Path) -> dict:
    if not path.exists():
        return {}
    mode = path.stat().st_mode & 0o777
    if mode & 0o077:
        raise SignInError(f"{path} is readable by others (mode {mode:o}): chmod 600 it")
    return tomllib.loads(path.read_text())


def write_secrets(path: Path, doc: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(_toml(doc))
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def _section(doc: dict, label: str) -> dict:
    return doc.setdefault("mcp", {}).setdefault(label, {})


# -- discovery and registration ----------------------------------------------------------------------------------

def discover(endpoint: str, http: httpx.Client) -> dict:
    u = urllib.parse.urlsplit(endpoint)
    origin = f"{u.scheme}://{u.netloc}"
    pr = http.get(f"{origin}/.well-known/oauth-protected-resource{u.path}")
    if pr.status_code != 200:
        raise SignInError(f"no protected resource metadata at {origin} ({pr.status_code})")
    prm = pr.json()
    issuer = (prm.get("authorization_servers") or [origin])[0]
    asr = http.get(f"{issuer.rstrip('/')}/.well-known/oauth-authorization-server")
    if asr.status_code != 200:
        raise SignInError(f"no authorization server metadata at {issuer} ({asr.status_code})")
    meta = asr.json()
    if "S256" not in meta.get("code_challenge_methods_supported", ["S256"]):
        raise SignInError("the authorization server does not take S256")
    return {"resource": prm.get("resource", endpoint), "issuer": meta.get("issuer", issuer),
            "authorization_endpoint": meta["authorization_endpoint"], "token_endpoint": meta["token_endpoint"],
            "registration_endpoint": meta.get("registration_endpoint"),
            "scopes": prm.get("scopes_supported") or meta.get("scopes_supported") or []}


def register(meta: dict, http: httpx.Client, redirect_uri: str) -> str:
    if not meta.get("registration_endpoint"):
        raise SignInError("the server offers no dynamic client registration")
    r = http.post(meta["registration_endpoint"], json={
        "client_name": CLIENT_NAME, "redirect_uris": [redirect_uri], "grant_types": ["authorization_code", "refresh_token"],
        "response_types": ["code"], "token_endpoint_auth_method": "none"})
    if r.status_code not in (200, 201):
        raise SignInError(f"registration refused: {r.status_code} {r.text[:200]}")
    return r.json()["client_id"]


# -- the loopback redirect ---------------------------------------------------------------------------------------

class _Receiver(http.server.HTTPServer):
    result: dict | None = None


class _Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        u = urllib.parse.urlsplit(self.path)
        if u.path != "/callback":
            self.send_error(404)
            return
        self.server.result = dict(urllib.parse.parse_qsl(u.query))  # type: ignore[attr-defined]
        body = b"transitsieve: signed in, this window can be closed.\n"
        self.send_response(200)
        self.send_header("content-type", "text/plain; charset=utf-8")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def pkce() -> tuple[str, str]:
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=").decode()
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    return verifier, challenge


def sign_in(label: str, endpoint: str, scopes: list[str], *, secrets_path: Path = DEFAULT_SECRETS,
            http: httpx.Client | None = None, open_browser: Callable[[str], Any] | None = None,
            timeout: float = 600.0) -> "OAuthTokens":
    """The sign-in in the browser; the refresh token goes to the secret file. Returns the tokens."""
    http = http or httpx.Client(timeout=30, headers={"user-agent": "transitsieve/0.1"})
    if open_browser is None:
        import webbrowser
        open_browser = webbrowser.open
    meta = discover(endpoint, http)
    server = _Receiver(("127.0.0.1", 0), _Handler)
    port = server.server_address[1]
    redirect = f"http://127.0.0.1:{port}/callback"
    doc = read_secrets(secrets_path)
    sec = _section(doc, label)
    client_id = sec.get("client_id") if sec.get("issuer") == meta["issuer"] else None
    if not client_id:
        client_id = register(meta, http, "http://127.0.0.1/callback")
    verifier, challenge = pkce()
    state = secrets.token_urlsafe(24)
    q = {"response_type": "code", "client_id": client_id, "redirect_uri": redirect, "scope": " ".join(scopes),
         "state": state, "code_challenge": challenge, "code_challenge_method": "S256", "resource": meta["resource"]}
    url = f"{meta['authorization_endpoint']}?{urllib.parse.urlencode(q)}"
    thread = threading.Thread(target=lambda: _serve_until(server, timeout), daemon=True)
    thread.start()
    open_browser(url)
    thread.join(timeout + 5)
    server.server_close()
    got = server.result
    if not got:
        raise SignInError("no redirect came back to the loopback listener in time")
    if got.get("state") != state:
        raise SignInError("the redirect's state is not this sign-in's")
    if "error" in got:
        raise SignInError(f"the sign-in was refused: {got.get('error')} {got.get('error_description', '')}")
    if got.get("iss") and got["iss"] != meta["issuer"]:
        raise SignInError("the redirect names another issuer")
    r = http.post(meta["token_endpoint"], data={"grant_type": "authorization_code", "code": got["code"],
                                                "redirect_uri": redirect, "client_id": client_id,
                                                "code_verifier": verifier, "resource": meta["resource"]})
    if r.status_code != 200:
        raise SignInError(f"the code was refused: {r.status_code} {r.text[:200]}")
    tok = r.json()
    sec.update({"endpoint": endpoint, "issuer": meta["issuer"], "resource": meta["resource"],
                "token_endpoint": meta["token_endpoint"], "client_id": client_id,
                "refresh_token": tok.get("refresh_token", ""), "scope": tok.get("scope", " ".join(scopes))})
    write_secrets(secrets_path, doc)
    t = OAuthTokens(label, secrets_path=secrets_path, http=http)
    t._set(tok)
    return t


def _serve_until(server: _Receiver, timeout: float) -> None:
    end = time.monotonic() + timeout
    server.timeout = 1.0
    while server.result is None and time.monotonic() < end:
        server.handle_request()


# -- tokens in use -------------------------------------------------------------------------------------------------

class OAuthTokens:
    """The `Tokens` of `mcp.McpClient`: an access token from the refresh token in the secret file."""

    def __init__(self, label: str, *, secrets_path: Path = DEFAULT_SECRETS, http: httpx.Client | None = None,
                 clock: Callable[[], float] = time.time):
        self.label, self.path, self.clock = label, secrets_path, clock
        self.http = http or httpx.Client(timeout=30, headers={"user-agent": "transitsieve/0.1"})
        self._access: str | None = None
        self._expires = 0.0
        self._lock = threading.Lock()

    @property
    def endpoint(self) -> str:
        return _section(read_secrets(self.path), self.label)["endpoint"]

    def _set(self, tok: dict) -> None:
        self._access = tok["access_token"]
        self._expires = self.clock() + float(tok.get("expires_in", 900)) - 60

    def access_token(self, *, fresh: bool = False) -> str:
        with self._lock:
            if self._access and not fresh and self.clock() < self._expires:
                return self._access
            doc = read_secrets(self.path)
            sec = _section(doc, self.label)
            if not sec.get("refresh_token"):
                raise SignInError(f"no refresh token for {self.label}: run `transitsieve forum sign-in {self.label}`")
            r = self.http.post(sec["token_endpoint"], data={"grant_type": "refresh_token",
                                                            "refresh_token": sec["refresh_token"],
                                                            "client_id": sec["client_id"], "resource": sec["resource"]})
            if r.status_code != 200:
                raise SignInError(f"the refresh was refused ({r.status_code}): sign in again")
            tok = r.json()
            if tok.get("refresh_token"):  # rotated: written before the access token is used
                sec["refresh_token"] = tok["refresh_token"]
                write_secrets(self.path, doc)
            self._set(tok)
            return self._access
