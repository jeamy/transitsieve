"""The MCP client's sign-in (T8) against a fake authorization server: discovery, DCR, PKCE with the loopback
redirect, the code exchange, rotating refresh tokens written before use, and the client's retry after a 401."""

import base64
import hashlib
import json
import stat
import urllib.parse

import httpx
import pytest

from transitsieve.forum import oauth
from transitsieve.forum.mcp import McpClient

ORIGIN = "https://forum.test"


class FakeAS:
    def __init__(self):
        self.codes, self.refresh, self.clients, self.n = {}, {}, {}, 0
        self.access = set()

    def __call__(self, req: httpx.Request) -> httpx.Response:
        p = req.url.path
        if p == "/.well-known/oauth-protected-resource/api/mcp":
            return httpx.Response(200, json={"resource": f"{ORIGIN}/api/mcp", "authorization_servers": [ORIGIN],
                                             "scopes_supported": ["forum:read", "forum:write", "forum:run"]})
        if p == "/.well-known/oauth-authorization-server":
            return httpx.Response(200, json={"issuer": ORIGIN, "authorization_endpoint": f"{ORIGIN}/oauth/authorize",
                                             "token_endpoint": f"{ORIGIN}/oauth/token",
                                             "registration_endpoint": f"{ORIGIN}/oauth/register",
                                             "code_challenge_methods_supported": ["S256"]})
        if p == "/oauth/register":
            body = json.loads(req.content)
            assert body["token_endpoint_auth_method"] == "none"
            cid = f"dcr_{len(self.clients)}"
            self.clients[cid] = body
            return httpx.Response(201, json={"client_id": cid})
        if p == "/oauth/token":
            f = dict(urllib.parse.parse_qsl(req.content.decode()))
            assert f["resource"] == f"{ORIGIN}/api/mcp"
            if f["grant_type"] == "authorization_code":
                c = self.codes.pop(f["code"], None)
                ch = base64.urlsafe_b64encode(hashlib.sha256(f["code_verifier"].encode()).digest()).rstrip(b"=").decode()
                if not c or c["challenge"] != ch or c["redirect"] != f["redirect_uri"]:
                    return httpx.Response(400, json={"error": "invalid_grant"})
            elif f["grant_type"] == "refresh_token":
                if self.refresh.pop(f["refresh_token"], None) is None:
                    return httpx.Response(400, json={"error": "invalid_grant"})
            self.n += 1
            at, rt = f"at{self.n}", f"rt{self.n}"
            self.access.add(at)
            self.refresh[rt] = True
            return httpx.Response(200, json={"access_token": at, "refresh_token": rt, "expires_in": 900,
                                             "token_type": "Bearer"})
        if p == "/api/mcp":
            tok = req.headers["authorization"].removeprefix("Bearer ")
            if tok not in self.access:
                return httpx.Response(401, headers={"www-authenticate": "Bearer"})
            body = json.loads(req.content)
            return httpx.Response(200, json={"jsonrpc": "2.0", "id": body["id"], "result": {
                "structuredContent": {"token": tok}, "content": []}})
        return httpx.Response(404)


def browser(fake: FakeAS, approve=True):
    """The person's browser: signs in, consents, and follows the redirect to the loopback listener."""
    def open_(url: str):
        q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        assert q["code_challenge_method"] == "S256" and q["redirect_uri"].startswith("http://127.0.0.1:")
        back = {"state": q["state"], "iss": ORIGIN}
        if approve:
            code = f"code-{q['state'][:6]}"
            fake.codes[code] = {"challenge": q["code_challenge"], "redirect": q["redirect_uri"]}
            back["code"] = code
        else:
            back["error"] = "access_denied"
        httpx.get(f"{q['redirect_uri']}?{urllib.parse.urlencode(back)}", timeout=5)
    return open_


def test_sign_in_refresh_rotation_and_the_401_retry(tmp_path):
    fake = FakeAS()
    http = httpx.Client(transport=httpx.MockTransport(fake))
    path = tmp_path / "config" / "secrets.toml"
    path.parent.mkdir()
    path.write_text('[armb]\nkey = "sk-test"\n')
    path.chmod(0o600)
    t = oauth.sign_in("forum", f"{ORIGIN}/api/mcp", ["forum:read", "forum:write"], secrets_path=path, http=http,
                      open_browser=browser(fake), timeout=10)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    doc = oauth.read_secrets(path)
    assert doc["armb"]["key"] == "sk-test"  # other sections stay
    assert doc["mcp"]["forum"]["refresh_token"] == "rt1" and doc["mcp"]["forum"]["client_id"] == "dcr_0"
    assert t.access_token() == "at1"
    # a fresh process: the refresh token from the file, rotated and written back before use
    t2 = oauth.OAuthTokens("forum", secrets_path=path, http=http)
    assert t2.access_token() == "at2" and oauth.read_secrets(path)["mcp"]["forum"]["refresh_token"] == "rt2"
    # the server forgets the access token: the client gets a fresh one once and repeats the call
    fake.access.discard("at2")
    c = McpClient(f"{ORIGIN}/api/mcp", t2, client=http)
    assert c.call("forum_rooms", {}) == {"token": "at3"}
    # a second sign-in reuses the registration
    oauth.sign_in("forum", f"{ORIGIN}/api/mcp", ["forum:read"], secrets_path=path, http=http,
                  open_browser=browser(fake), timeout=10)
    assert len(fake.clients) == 1


def test_a_refused_sign_in_and_an_open_secret_file(tmp_path):
    fake = FakeAS()
    http = httpx.Client(transport=httpx.MockTransport(fake))
    path = tmp_path / "secrets.toml"
    with pytest.raises(oauth.SignInError, match="refused"):
        oauth.sign_in("forum", f"{ORIGIN}/api/mcp", ["forum:read"], secrets_path=path, http=http,
                      open_browser=browser(fake, approve=False), timeout=10)
    path.write_text("")
    path.chmod(0o644)
    with pytest.raises(oauth.SignInError, match="readable by others"):
        oauth.read_secrets(path)
