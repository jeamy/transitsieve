"""The append-only JSON Lines store: one file per record type, every record with its key, digest and provenance.

Until the bridge to phi-spaces (T11) the records live here; the bridge imports these lines unchanged, so a record is
plain JSON with a canonical payload digest. Rules (implementation plan T4):

- a write takes an exclusive `flock` on the type's file, checks the key against what is on disk *now*, appends the
  whole line with one `os.write` on an `O_APPEND` descriptor and `fsync`s it, so parallel processes never interleave
  lines and two processes racing one key cannot both win;
- the same key with the same payload digest again is a no-op; with another digest it is an error (`DigestConflict`);
- a last line without its newline is a write cut by a crash: readers ignore it, the next writer cuts it off under the
  lock and notes the cut in `_repairs.jsonl`;
- an active pointer (the method version in use, say) is replaced atomically: a temporary file, `os.replace`, the
  directory `fsync`ed, all under the pointers' lock.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import math
import os
import re
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

NAME = re.compile(r"^[A-Z][A-Za-z0-9]{0,63}$")  # a record type: a file name, never a path


class DigestConflict(Exception):
    """A key written again with another payload: a record is never changed, a new fact needs a new key."""


def canonical(payload: Any) -> bytes:
    """The payload's canonical bytes: sorted keys, no spaces, UTF-8, no NaN or infinity (they are not JSON)."""
    _check_finite(payload)
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


def digest(payload: Any) -> str:
    return hashlib.sha256(canonical(payload)).hexdigest()


def _check_finite(value: Any, path: str = "$") -> None:
    # json.dumps(allow_nan=False) refuses NaN too, but names no place; a measurement's NaN should say where it is
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{path} is {value}: record a missing value as null and say why")
    if isinstance(value, dict):
        for k, v in value.items():
            if not isinstance(k, str):
                raise TypeError(f"{path} has a key that is not a string: {k!r}")
            _check_finite(v, f"{path}.{k}")
    elif isinstance(value, (list, tuple)):
        for i, v in enumerate(value):
            _check_finite(v, f"{path}[{i}]")


@dataclass(frozen=True)
class Record:
    type: str
    key: str
    schema: int
    sha256: str
    payload: Any
    provenance: dict[str, Any]
    written: float

    def line(self) -> bytes:
        body = {"type": self.type, "key": self.key, "schema": self.schema, "sha256": self.sha256,
                "payload": self.payload, "provenance": self.provenance, "written": self.written}
        return canonical(body) + b"\n"

    @staticmethod
    def parse(line: bytes) -> "Record":
        d = json.loads(line)
        return Record(d["type"], d["key"], d["schema"], d["sha256"], d["payload"], d["provenance"], d["written"])


def _fsync_dir(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


class _TypeFile:
    """One type's file as this process has read it: the complete lines up to `offset`, the digest of each key."""

    def __init__(self, path: Path):
        self.path = path
        self.offset = 0
        self.digests: dict[str, str] = {}

    def catch_up(self, fd: int) -> int:
        """Reads the complete lines written since `offset` (others' writes); returns where complete lines end."""
        size = os.fstat(fd).st_size
        if size < self.offset:
            raise RuntimeError(f"{self.path} shrank below what was read: a record store is never cut but by a repair")
        os.lseek(fd, self.offset, os.SEEK_SET)
        tail = b""
        while chunk := os.read(fd, 1 << 20):
            tail += chunk
        end = tail.rfind(b"\n") + 1  # a last line without its newline is not a record
        for line in tail[:end].splitlines():
            r = Record.parse(line)
            self.digests.setdefault(r.key, r.sha256)
        self.offset += end
        return self.offset


class RecordStore:
    """The records under one directory. Safe across processes (flock) and across the threads of one instance."""

    def __init__(self, root: Path | str, *, clock=time.time):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.clock = clock
        self._files: dict[str, _TypeFile] = {}
        self._mutex = threading.Lock()  # what this instance has read of each file is shared by its threads

    def _file(self, type_: str) -> _TypeFile:
        if not NAME.match(type_):
            raise ValueError(f"not a record type: {type_!r}")
        if type_ not in self._files:
            self._files[type_] = _TypeFile(self.root / f"{type_}.jsonl")
        return self._files[type_]

    @contextmanager
    def _locked(self, path: Path) -> Iterator[int]:
        created = not path.exists()
        fd = os.open(path, os.O_RDWR | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            if created:
                _fsync_dir(path.parent)
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield fd
        finally:
            os.close(fd)  # closing releases the lock

    def put(self, type_: str, key: str, payload: Any, *, schema: int = 1, provenance: dict[str, Any] | None = None) -> str:
        """Writes the record; "written", or "exists" when the key holds the same payload. DigestConflict otherwise."""
        if not key or "\n" in key:
            raise ValueError("a key is a non-empty single line")
        sha = digest(payload)
        f = self._file(type_)
        with self._mutex, self._locked(f.path) as fd:
            end = f.catch_up(fd)
            if os.fstat(fd).st_size > end:
                self._repair(fd, f.path, end)
            held = f.digests.get(key)
            if held == sha:
                return "exists"
            if held is not None:
                raise DigestConflict(f"{type_} {key!r} holds {held[:12]}…, not {sha[:12]}…")
            rec = Record(type_, key, schema, sha, payload, provenance or {}, self.clock())
            line = rec.line()
            if os.write(fd, line) != len(line):
                raise OSError(f"a short write to {f.path}")
            os.fsync(fd)
            f.digests[key] = sha
            f.offset += len(line)
            return "written"

    def _repair(self, fd: int, path: Path, end: int) -> None:
        cut = os.fstat(fd).st_size - end
        os.ftruncate(fd, end)
        os.fsync(fd)
        note = canonical({"file": path.name, "at": end, "bytes": cut, "time": self.clock()}) + b"\n"
        rfd = os.open(self.root / "_repairs.jsonl", os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            os.write(rfd, note)
            os.fsync(rfd)
        finally:
            os.close(rfd)

    def records(self, type_: str) -> Iterator[Record]:
        """Every complete record of a type, in the order written."""
        path = self._file(type_).path
        if not path.exists():
            return
        with open(path, "rb") as fh:
            for line in fh:
                if line.endswith(b"\n"):
                    yield Record.parse(line)

    def get(self, type_: str, key: str) -> Record | None:
        for r in self.records(type_):
            if r.key == key:
                return r
        return None

    def verify(self, type_: str) -> int:
        """Recomputes every payload's digest; the number of records. ValueError on the first that does not match."""
        n = 0
        for r in self.records(type_):
            if digest(r.payload) != r.sha256:
                raise ValueError(f"{type_} {r.key!r}: the payload does not match its digest")
            n += 1
        return n

    # active pointers

    def set_pointer(self, name: str, value: Any) -> None:
        if not NAME.match(name):
            raise ValueError(f"not a pointer name: {name!r}")
        d = self.root / "pointers"
        d.mkdir(exist_ok=True)
        with self._locked(d / ".lock"):
            tmp = d / f".{name}.tmp"
            with open(tmp, "wb") as fh:
                fh.write(canonical({"value": value, "set": self.clock()}))
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp, d / f"{name}.json")
            _fsync_dir(d)

    def pointer(self, name: str) -> Any:
        path = self.root / "pointers" / f"{name}.json"
        return json.loads(path.read_bytes())["value"] if path.exists() else None
