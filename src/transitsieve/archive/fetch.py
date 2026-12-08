"""Fetching one file into the cache with its manifest record (implementation plan T1).

A file is streamed to `<name>.part` while its SHA-256 is computed, checked (the length the server announced, then the
product's own check, such as a FITS header), `fsync`ed and renamed; only then is its `ManifestItem` written. A restart
reuses a file only after re-verifying it against its record; a file that no longer matches is fetched again, and if
the archive now sends other bytes the record's `DigestConflict` stops the run instead of mixing two versions.

The record's payload holds what defines the file (address, product, version, path, length, digest, the facts its
check read); the fetch time and the HTTP validators go to its provenance, so a second fetch of the same bytes is a
no-op.
"""

from __future__ import annotations

import hashlib
import os
import threading
import time
from collections.abc import Callable
from contextlib import closing
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from ..records import RecordStore
from ..records.store import _fsync_dir

MANIFEST = "ManifestItem"
USER_AGENT = "transitsieve/0.1 (archive worker)"


class VerifyError(Exception):
    """The bytes are not what the product promises; nothing is renamed or recorded."""


class Unavailable(RuntimeError):
    """The archive did not answer through every retry (a dropped connection, a 5xx, a cut body); nothing is
    recorded, and a later run fetches the file again."""


def backoff(attempt: int) -> float:
    """Seconds before retry `attempt` + 1: 5, 10, 20, ... up to 5 minutes, about 15 minutes over the default
    retries, long enough to wait out a short archive outage."""
    return min(5.0 * 2 ** attempt, 300.0)


Check = Callable[[Path], dict[str, Any]]


def client(**kw) -> httpx.Client:
    # identity: the cache holds the archive's bytes, and Content-Length counts them (TAP compresses unless told not to)
    return httpx.Client(headers={"user-agent": USER_AGENT, "accept-encoding": "identity"}, timeout=httpx.Timeout(60.0, connect=20.0),
                        follow_redirects=True, **kw)


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


@dataclass
class Limits:
    """A run's byte and file budget; what it leaves out is reported, never silently dropped."""
    max_bytes: int | None = None
    max_files: int | None = None
    bytes: int = 0
    files: int = 0
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def admit(self, size: int | None) -> bool:
        with self._lock:
            if self.max_files is not None and self.files >= self.max_files:
                return False
            if self.max_bytes is not None and self.bytes + (size or 0) > self.max_bytes:
                return False
            self.files += 1
            self.bytes += size or 0
            return True

    def add_streamed(self, delta: int) -> bool:
        """Counts decoded bytes when Content-Length did not announce them up front."""
        with self._lock:
            if self.max_bytes is not None and self.bytes + delta > self.max_bytes:
                return False
            self.bytes += delta
            return True

    def release(self, size: int | None) -> None:
        """Gives back an admission whose download failed or was stopped by a limit."""
        with self._lock:
            self.files -= 1
            self.bytes -= size or 0


@dataclass(frozen=True)
class Result:
    key: str
    state: str  # "reused", "fetched", "limited", "unavailable"
    path: Path
    record: dict[str, Any] | None
    error: str | None = None


class Fetcher:
    def __init__(self, cache: Path, store: RecordStore, http: httpx.Client, *, limits: Limits | None = None,
                 retries: int = 8, sleep: Callable[[float], None] = time.sleep):
        self.cache, self.store, self.http = Path(cache), store, http
        self.limits = limits or Limits()
        self.retries, self.sleep = retries, sleep
        self._held = {r.key: r.payload for r in store.records(MANIFEST)}
        self._lock = threading.Lock()

    def held(self, key: str) -> dict[str, Any] | None:
        with self._lock:
            return self._held.get(key)

    def fetch(self, key: str, url: str, rel: str, *, product: str, version: str, check: Check | None = None,
              data: dict[str, str] | None = None, request: str | None = None,
              prepare: Callable[[httpx.Client], dict[str, str]] | None = None) -> Result:
        """`rel` is the path under the cache. `data` posts a form; `prepare` returns form fields that change per
        request (a CSRF token) and stay out of the record, which names the request by `request`."""
        path = self.cache / rel
        held = self.held(key)
        if held is not None and path.exists():
            try:
                facts = self._verify(path, held["bytes"], check)
                if sha256_of(path) == held["sha256"] and facts == held.get("facts", {}):
                    return Result(key, "reused", path, held)
            except VerifyError:
                pass  # damaged in the cache: fetched again below, and must match its record
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")
        got = None
        for attempt in range(max(0, self.retries) + 1):
            admitted: list[int | None] = []
            try:
                got = self._download(url, part, data, prepare, admitted)
                break
            except (httpx.TransportError, _Retry) as e:
                part.unlink(missing_ok=True)
                for size in admitted:
                    self.limits.release(size)
                if attempt >= max(0, self.retries):
                    raise Unavailable(f"{url}: {e}") from e
                self.sleep(backoff(attempt))
        if got is None:
            return Result(key, "limited", path, None)
        size, sha, headers = got
        try:
            facts = self._verify(part, size, check)
        except VerifyError:
            part.unlink(missing_ok=True)
            self.limits.release(size)
            raise
        os.replace(part, path)
        _fsync_dir(path.parent)
        payload = {"url": url, "product": product, "version": version, "path": rel, "bytes": size, "sha256": sha,
                   "facts": facts, **({"request": request} if request else {})}
        provenance = {"fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      **{k: headers[k] for k in ("etag", "last-modified") if k in headers}}
        self.store.put(MANIFEST, key, payload, provenance=provenance)
        with self._lock:
            self._held[key] = payload
        return Result(key, "fetched", path, payload)

    def _download(self, url, part: Path, data, prepare, admitted: list[int | None]):
        form = {**(data or {}), **(prepare(self.http) if prepare else {})}
        req = self.http.build_request("POST" if form else "GET", url, data=form or None)
        with closing(self.http.send(req, stream=True)) as r:
            if r.status_code == 429 or r.status_code >= 500:
                raise _Retry(f"HTTP {r.status_code}")
            if r.status_code != 200:
                raise VerifyError(f"{url}: HTTP {r.status_code}")
            # the file's bytes: as sent when the server honours `identity` (then Content-Length counts them), decoded
            # when it compresses anyway (then Content-Length counts the compressed bytes and is not checked)
            encoded = r.headers.get("content-encoding", "identity").lower() != "identity"
            announced = r.headers.get("content-length")
            announced = int(announced) if announced and not encoded else None
            if not self.limits.admit(announced):
                return None
            admitted.append(announced if announced is not None else 0)
            h, n, limited = hashlib.sha256(), 0, False
            with open(part, "wb") as fh:
                for chunk in (r.iter_bytes(1 << 20) if encoded else r.iter_raw(1 << 20)):
                    if announced is None:
                        if not self.limits.add_streamed(len(chunk)):
                            limited = True
                            break
                        admitted[0] = (admitted[0] or 0) + len(chunk)
                    fh.write(chunk)
                    h.update(chunk)
                    n += len(chunk)
                if not limited:
                    fh.flush()
                    os.fsync(fh.fileno())
            if limited:
                part.unlink(missing_ok=True)
                self.limits.release(admitted.pop())
                return None
            if announced is not None and n != announced:
                raise _Retry(f"{n} bytes of {announced}")
            return n, h.hexdigest(), {k.lower(): v for k, v in r.headers.items()}

    @staticmethod
    def _verify(path: Path, size: int, check: Check | None) -> dict[str, Any]:
        if path.stat().st_size != size:
            raise VerifyError(f"{path.name}: {path.stat().st_size} bytes, expected {size}")
        return check(path) if check else {}


class _Retry(Exception):
    pass
