"""Records in a phi-space through the bridge (implementation plan T11; pilot plan, "Storage on a single host").

The bridge (`bridge/bridge.ts`) is a Node companion that holds one `RemoteSpace` connection to a phi-spaces standalone
service and speaks newline-delimited JSON-RPC on its stdin and stdout. `SpaceRecords` keeps the JSON Lines store's
rules on top of it:

- one record is one entry of the record's type, with the fields `key`, `sha256` and `record`, written with
  `unique: ["key"]` and never expiring. `record` is the canonical JSON text of the rest (`schema`, `payload`,
  `provenance`, `written`), not a JSON object: a JavaScript service writes `12.0` back as `12`, which would change a
  payload's digest, so the record travels as the exact bytes its digest was taken over;
- the same key with the same digest again is "exists"; with another digest a `DigestConflict`, decided by the Space
  itself (the unique write), so two writers racing one key cannot both win, across restarts too;
- a record whose entry would pass `SPILL_BYTES` has its largest payload fields replaced, one by one, by
  `{"$archive": <SHA-256 of the field's canonical JSON>, "bytes": n}`; each such field is written once to the
  archive directory as a content-addressed file and read back before the entry is written. `get` and `records` put
  the record together again and check its `sha256`, so what comes out is the record that went in;
- a pointer (the active method of a mission) is one `Pointer` entry per name, replaced in one transaction.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import threading
import time
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from .store import NAME, DigestConflict, Record, canonical, digest

SPILL_BYTES = 48 * 1024
ARCHIVED = "$archive"
POINTER = "Pointer"
REPO = Path(__file__).resolve().parents[3]


class BridgeError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code


def phi_spaces_dir() -> Path:
    return Path(os.environ.get("TRANSITSIEVE_PHI_SPACES", REPO.parent / "phi-spaces"))


class Bridge:
    """One bridge process, one Space. Calls are answered in order; one caller at a time (a lock)."""

    def __init__(self, space: str, *, node: str = "node", bridge_dir: Path | None = None):
        bridge_dir = bridge_dir or REPO / "bridge"
        if not (bridge_dir / "node_modules" / "phi-spaces").exists():
            raise BridgeError("NoPhiSpaces", f"run `npm install --offline` in {bridge_dir} (it links phi-spaces)")
        self.proc = subprocess.Popen([node, "--experimental-strip-types", "--no-warnings", str(bridge_dir / "bridge.ts"),
                                      "serve", "--space", space], cwd=bridge_dir, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
        self._n = 0
        self._lock = threading.Lock()

    def call(self, method: str, **params: Any) -> Any:
        with self._lock:
            self._n += 1
            assert self.proc.stdin and self.proc.stdout
            self.proc.stdin.write(json.dumps({"id": self._n, "method": method, "params": params}) + "\n")
            self.proc.stdin.flush()
            line = self.proc.stdout.readline()
            if not line:
                err = self.proc.stderr.read() if self.proc.stderr else ""
                raise BridgeError("BridgeGone", f"the bridge ended: {err.strip()[-500:]}")
            ans = json.loads(line)
            if ans.get("id") != self._n:
                raise BridgeError("OutOfOrder", f"answer {ans.get('id')} to call {self._n}")
            if "error" in ans:
                raise BridgeError(ans["error"]["code"], ans["error"]["message"])
            return ans["result"]

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        try:
            self.proc.wait(10)
        except subprocess.TimeoutExpired:
            self.proc.kill()

    def __enter__(self) -> "Bridge":
        return self

    def __exit__(self, *exc) -> None:
        self.close()


def provision(store: Path, *, max_space_mib: int = 512, max_doc_mib: int = 640, max_claim_mib: int = 256,
              claim_result_s: int = 600, node: str = "node") -> dict:
    """Sets a store file's limits host-side (bridge.ts, `provision`, says why each); its server must be stopped (the
    store's owner lock refuses otherwise)."""
    out = subprocess.run([node, "--experimental-strip-types", "--no-warnings", str(REPO / "bridge" / "bridge.ts"),
                          "provision", "--store", str(Path(store).resolve()), "--max-space-mib", str(max_space_mib),
                          "--max-doc-mib", str(max_doc_mib), "--max-claim-mib", str(max_claim_mib),
                          "--claim-result-s", str(claim_result_s)], cwd=REPO / "bridge", capture_output=True, text=True)
    if out.returncode:
        raise BridgeError("Provision", out.stderr.strip()[-500:])
    return json.loads(out.stdout.strip().splitlines()[-1])


class Archive:
    """Content-addressed JSON objects: `<root>/<sha[:2]>/<sha>.json`, written once, verified on every read."""

    def __init__(self, root: Path | str, *, private: bool = False):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True, mode=0o700 if private else 0o755)
        if private:
            os.chmod(self.root, 0o700)

    def put(self, value: Any) -> dict:
        data = canonical(value)
        sha = hashlib.sha256(data).hexdigest()
        path = self.root / sha[:2] / f"{sha}.json"
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            tmp = path.with_name(path.name + f".{os.getpid()}.part")
            with open(tmp, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != sha:  # read back before the entry points at it
            raise ValueError(f"the archive object {sha[:12]}… does not match its name")
        return {ARCHIVED: sha, "bytes": len(data)}

    def get(self, ref: dict) -> Any:
        sha = ref[ARCHIVED]
        data = (self.root / sha[:2] / f"{sha}.json").read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(f"the archive object {sha[:12]}… is damaged")
        return json.loads(data)


def _is_ref(v: Any) -> bool:
    return isinstance(v, dict) and set(v) == {ARCHIVED, "bytes"}


def _size(v: Any) -> int:
    return len(json.dumps(v, separators=(",", ":"), ensure_ascii=False))


class SpaceRecords:
    """The records of one Space, with the interface of `RecordStore` (`put`, `get`, `records`, pointers)."""

    def __init__(self, bridge: Bridge, archive: Archive, *, clock=time.time):
        self.bridge, self.archive, self.clock = bridge, archive, clock

    # --- writing ---------------------------------------------------------------------------------------------------
    def put(self, type_: str, key: str, payload: Any, *, schema: int = 1, provenance: dict[str, Any] | None = None) -> str:
        return self.put_record(Record(type_, key, schema, digest(payload), payload, provenance or {}, self.clock()))

    def put_record(self, rec: Record) -> str:
        """Writes a record as it is (an import keeps its `written`); "written", "exists" or a DigestConflict."""
        fields = self._fields(rec)
        try:
            self.bridge.call("write", type=rec.type, fields=fields, unique=["key"])
            return "written"
        except BridgeError as e:
            if e.code != "UniqueConflict":
                raise
        held = self._entry(rec.type, rec.key)
        if held is None:  # taken away between the write and the read: not something records do
            raise DigestConflict(f"{rec.type} {rec.key!r} was refused as a duplicate and is not there")
        if held["sha256"] != rec.sha256:
            raise DigestConflict(f"{rec.type} {rec.key!r} holds {held['sha256'][:12]}…, not {rec.sha256[:12]}…")
        return "exists"

    def put_records(self, recs, *, batch_bytes: int = 80 * 1024, batch_count: int = 64):
        """Many records, written in batches with the Space's `batch`: one commit for each, all of it or none. A
        Space's commit does work over all its entries, so one commit a record makes a large import quadratic
        (2026-12-17: 8 records a second at 25,000 entries). A batch has at most 64 steps and `batch_bytes` of fields:
        a write costs the commit budget (192 KiB) its entry and its event, about twice its fields. When a key of the
        batch is held, the batch is refused whole; then one batch reads every key, a held one is "exists" (or a
        DigestConflict) as with `put_record`, and the rest is written again. Yields each record's outcome in order."""
        batch: list[tuple[Record, dict]] = []
        size = 0
        for rec in recs:
            fields = self._fields(rec)
            n = len(json.dumps(fields, separators=(",", ":"), ensure_ascii=False).encode()) + 256
            if batch and (size + n > batch_bytes or len(batch) >= batch_count):
                yield from self._put_batch(batch)
                batch, size = [], 0
            batch.append((rec, fields))
            size += n
        if batch:
            yield from self._put_batch(batch)

    def _put_batch(self, batch: list[tuple[Record, dict]]) -> list[str]:
        out: dict[int, str] = {}
        todo = list(range(len(batch)))
        for _ in range(3):  # a key held between the read and the write again: read once more
            try:
                self.bridge.call("batch", ops=[{"op": "write", "type": batch[i][0].type, "fields": batch[i][1],
                                                "unique": ["key"]} for i in todo])
                out.update({i: "written" for i in todo})
                return [out[i] for i in range(len(batch))]
            except BridgeError as e:
                if e.code != "UniqueConflict":
                    raise
            held = self.bridge.call("batch", ops=[{"op": "read", "template": {"type": batch[i][0].type,
                                                                            "fields": {"key": batch[i][0].key}}}
                                                  for i in todo])
            rest = []
            for i, got in zip(todo, held):
                rec = batch[i][0]
                entry = got.get("entry") if got else None
                if entry is None:
                    rest.append(i)
                elif entry["fields"]["sha256"] != rec.sha256:
                    raise DigestConflict(f"{rec.type} {rec.key!r} holds {entry['fields']['sha256'][:12]}…, "
                                         f"not {rec.sha256[:12]}…")
                else:
                    out[i] = "exists"
            todo = rest
            if not todo:
                return [out[i] for i in range(len(batch))]
        raise BridgeError("UniqueConflict", "keys of a batch kept appearing between its read and its write")

    def _fields(self, rec: Record) -> dict:
        if not NAME.match(rec.type):
            raise ValueError(f"not a record type: {rec.type!r}")
        if not rec.key or "\n" in rec.key:
            raise ValueError("a key is a non-empty single line")
        if digest(rec.payload) != rec.sha256:
            raise ValueError(f"{rec.type} {rec.key!r}: the payload does not match its sha256")
        body = {"schema": rec.schema, "payload": self._spill(rec), "provenance": rec.provenance, "written": rec.written}
        return {"key": rec.key, "sha256": rec.sha256, "record": canonical(body).decode()}

    def _spill(self, rec: Record) -> Any:
        payload = rec.payload
        if _size(payload) + _size(rec.provenance) + 1024 <= SPILL_BYTES:
            return payload
        if not isinstance(payload, dict):
            raise ValueError(f"{rec.type} {rec.key!r}: {_size(payload)} bytes and not an object to spill")
        out = dict(payload)
        for name in sorted(out, key=lambda k: -_size(out[k])):
            if _size(out) + 1024 <= SPILL_BYTES:
                break
            out[name] = self.archive.put(out[name])
        if _size(out) + 1024 > SPILL_BYTES:
            raise ValueError(f"{rec.type} {rec.key!r}: still {_size(out)} bytes with every large field archived")
        return out

    # --- reading ---------------------------------------------------------------------------------------------------
    def _entry(self, type_: str, key: str) -> dict | None:
        got = self.bridge.call("read", template={"type": type_, "fields": {"key": key}})
        return got["fields"] if got else None

    def _record(self, type_: str, f: dict) -> Record:
        body = json.loads(f["record"])
        payload = body["payload"]
        if isinstance(payload, dict) and any(_is_ref(v) for v in payload.values()):
            payload = {k: self.archive.get(v) if _is_ref(v) else v for k, v in payload.items()}
        rec = Record(type_, f["key"], body["schema"], f["sha256"], payload, body["provenance"], body["written"])
        if digest(payload) != rec.sha256:
            raise ValueError(f"{type_} {rec.key!r}: the record put together does not match its sha256")
        return rec

    def get(self, type_: str, key: str) -> Record | None:
        f = self._entry(type_, key)
        return self._record(type_, f) if f else None

    def records(self, type_: str, *, max_bytes: int | None = None) -> Iterator[Record]:
        """Every record of a type, page by page (the order is the Space's, not the order written). A page is bounded by
        bytes (`max_bytes`, default the frame budget); the Space's `limit` would cap the whole listing, not a page."""
        after = None
        while True:
            extra = {"maxBytes": max_bytes} if max_bytes else {}
            page = self.bridge.call("page", template={"type": type_}, after=after, **extra)
            for e in page["items"]:
                yield self._record(type_, e["fields"])
            after = page["next"]
            if after is None:
                return

    def count(self, type_: str) -> int:
        return int(self.bridge.call("count", template={"type": type_}))

    # --- pointers --------------------------------------------------------------------------------------------------
    def set_pointer(self, name: str, value: Any) -> None:
        """Replaces the pointer `name` in one transaction: the old entry taken, the new one written."""
        txn = self.bridge.call("begin", leaseMs=30_000)
        try:
            old = self.bridge.call("take", template={"type": POINTER, "fields": {"name": name}}, txn=txn)
            # the unique key still counts an entry taken in the same transaction until it commits; the take holds the
            # old pointer against every other writer, so `unique` is needed only for the first pointer of a name
            extra = {} if old else {"unique": ["name"]}
            self.bridge.call("write", type=POINTER, fields={"name": name, "value": value, "written": self.clock()},
                             txn=txn, **extra)
            self.bridge.call("commit", txn=txn)
        except Exception:
            try:
                self.bridge.call("abort", txn=txn)
            except BridgeError:
                pass
            raise

    def pointer(self, name: str) -> Any:
        got = self.bridge.call("read", template={"type": POINTER, "fields": {"name": name}})
        return got["fields"]["value"] if got else None


def import_records(src, dst: SpaceRecords, types: list[str], *, log=print) -> dict[str, dict[str, int]]:
    """Every record of `types` from a JSON Lines store (`RecordStore` or the sealed ledger) into a Space, unchanged:
    same key, schema, digest, provenance and time. Repeating it writes nothing new ("exists"); a key that holds
    another digest stops it (DigestConflict)."""
    out: dict[str, dict[str, int]] = {}
    for t in types:
        n = {"written": 0, "exists": 0}
        for rec in src.records(t):
            n[dst.put_record(rec)] += 1
            if (n["written"] + n["exists"]) % 5000 == 0:
                log(json.dumps({"type": t, **n}))
        out[t] = n
        log(json.dumps({"type": t, **n, "done": True}))
    return out


def verify_import(src, dst: SpaceRecords, types: list[str]) -> dict[str, int]:
    """Each type's records in the Space are exactly the source's: the same keys with the same digests, every record
    put together again and checked. The count of each type; ValueError on the first difference."""
    out = {}
    for t in types:
        want = {r.key: r.sha256 for r in src.records(t)}
        got = {r.key: r.sha256 for r in dst.records(t)}
        if want != got:
            missing, extra = set(want) - set(got), set(got) - set(want)
            changed = [k for k in set(want) & set(got) if want[k] != got[k]]
            raise ValueError(f"{t}: {len(missing)} missing, {len(extra)} extra, {len(changed)} changed")
        out[t] = len(got)
    return out
