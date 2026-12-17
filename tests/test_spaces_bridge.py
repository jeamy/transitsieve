"""T11: records in a phi-space through the bridge, against a real phi-spaces standalone service on a SQLite store.

Skipped when node, the phi-spaces checkout or the bridge's link to it is missing (`npm install --offline` in bridge/).
"""

from __future__ import annotations

import json
import shutil
import subprocess
import time
from pathlib import Path

import pytest

from transitsieve.records import DigestConflict, RecordStore
from transitsieve.records.spaces import (ARCHIVED, Archive, Bridge, SpaceRecords, import_records, phi_spaces_dir,
                                         provision, verify_import)

REPO = Path(__file__).resolve().parents[1]
STANDALONE = phi_spaces_dir() / "spaces" / "src" / "standalone.ts"
pytestmark = pytest.mark.skipif(
    shutil.which("node") is None or not STANDALONE.exists() or not (REPO / "bridge" / "node_modules" / "phi-spaces").exists(),
    reason="needs node, the phi-spaces checkout and bridge/node_modules")


class Server:
    def __init__(self, store: Path, sock: Path):
        self.store, self.sock = store, sock

    def start(self) -> "Server":
        self.sock.unlink(missing_ok=True)
        self.proc = subprocess.Popen(["node", "--experimental-strip-types", "--no-warnings", str(STANDALONE), "--store",
                                      str(self.store), "--listen", f"unix:{self.sock}"],
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        assert self.proc.stdout
        line = self.proc.stdout.readline()
        assert "ready" in line, line
        return self

    def stop(self) -> None:
        self.proc.terminate()
        self.proc.wait(15)


@pytest.fixture
def space(tmp_path):
    srv = Server(tmp_path / "learning.sqlite", tmp_path / "s.sock")
    provision(srv.store, max_space_mib=64, max_doc_mib=96)
    srv.start()
    bridge = Bridge(f"unix:{srv.sock}")
    yield srv, bridge, SpaceRecords(bridge, Archive(tmp_path / "archive", private=True))
    bridge.close()
    srv.stop()


def test_a_record_is_written_once_and_never_changed(space):
    _, _, recs = space
    assert recs.put("MethodVersion", "kepler-5", {"name": "kepler-5", "sde": 9.5}) == "written"
    assert recs.put("MethodVersion", "kepler-5", {"sde": 9.5, "name": "kepler-5"}) == "exists"
    with pytest.raises(DigestConflict):
        recs.put("MethodVersion", "kepler-5", {"name": "kepler-5", "sde": 10})
    got = recs.get("MethodVersion", "kepler-5")
    assert got.payload == {"name": "kepler-5", "sde": 9.5} and recs.get("MethodVersion", "kepler-6") is None


def test_a_large_field_goes_to_the_archive_and_comes_back_checked(space, tmp_path):
    _, bridge, recs = space
    events = [{"t": i * 0.5, "depth": 100.0 + i, "snr": i / 7} for i in range(3000)]  # about 150 kB
    payload = {"period": 3.5, "sde": 12.0, "single_events": events}
    assert recs.put("Signal", "kepler-5/1/inj1/0", payload) == "written"
    entry = bridge.call("read", template={"type": "Signal", "fields": {"key": "kepler-5/1/inj1/0"}})["fields"]
    stored = json.loads(entry["record"])["payload"]
    ref = stored["single_events"]
    assert set(ref) == {ARCHIVED, "bytes"} and stored["period"] == 3.5 and len(entry["record"]) < 48 * 1024
    assert (tmp_path / "archive").stat().st_mode & 0o777 == 0o700
    assert recs.get("Signal", "kepler-5/1/inj1/0").payload == payload
    obj = tmp_path / "archive" / ref[ARCHIVED][:2] / f"{ref[ARCHIVED]}.json"
    obj.write_bytes(obj.read_bytes().replace(b"100.0", b"100.5", 1))
    with pytest.raises(ValueError, match="damaged"):
        recs.get("Signal", "kepler-5/1/inj1/0")


def test_records_are_read_page_by_page_and_a_pointer_is_replaced(space):
    _, _, recs = space
    for i in range(130):
        recs.put("Dossier", f"d/{i}", {"i": i})
    assert sorted(r.payload["i"] for r in recs.records("Dossier", max_bytes=4096)) == list(range(130))
    assert recs.count("Dossier") == 130 and recs.pointer("active/kepler") is None
    recs.set_pointer("active/kepler", "kepler-4")
    recs.set_pointer("active/kepler", "kepler-5")
    assert recs.pointer("active/kepler") == "kepler-5" and recs.count("Pointer") == 1


def test_an_import_is_unchanged_repeatable_and_survives_a_restart(space, tmp_path):
    srv, bridge, recs = space
    src = RecordStore(tmp_path / "jsonl")
    for i in range(40):
        src.put("StarAnalysis", f"kepler-5/{i}/inj1", {"star": i, "trace": list(range(4000 if i == 7 else 3))},
                provenance={"by": "test"})
    src.put("MethodVersion", "kepler-5", {"name": "kepler-5"})
    types = ["StarAnalysis", "MethodVersion"]
    assert import_records(src, recs, types, log=lambda _: None) == {
        "StarAnalysis": {"written": 40, "exists": 0}, "MethodVersion": {"written": 1, "exists": 0}}
    assert import_records(src, recs, types, log=lambda _: None)["StarAnalysis"] == {"written": 0, "exists": 40}
    recs.set_pointer("active/kepler", "kepler-5")
    bridge.close()
    srv.stop()
    srv.start()  # the restart acceptance in small: a new service on the same file, a new bridge, no cache
    fresh = SpaceRecords(Bridge(f"unix:{srv.sock}"), Archive(tmp_path / "archive", private=True))
    try:
        assert verify_import(src, fresh, types) == {"StarAnalysis": 40, "MethodVersion": 1}
        active = fresh.pointer("active/kepler")
        assert fresh.get("MethodVersion", active).payload == {"name": "kepler-5"}
        got = fresh.get("StarAnalysis", "kepler-5/7/inj1")
        want = src.get("StarAnalysis", "kepler-5/7/inj1")
        assert (got.payload, got.written, got.provenance) == (want.payload, want.written, want.provenance)
    finally:
        fresh.bridge.close()


def test_provisioning_raises_the_limits_of_a_stopped_store(tmp_path):
    got = provision(tmp_path / "e.sqlite", max_space_mib=300, max_doc_mib=400)
    assert (got["maxSpaceBytes"], got["maxDocBytes"]) == (300 * 2**20, 400 * 2**20)
    srv = Server(tmp_path / "e.sqlite", tmp_path / "e.sock").start()
    try:
        with pytest.raises(Exception, match="Provision"):
            provision(tmp_path / "e.sqlite")  # the running server holds the store's owner lock
    finally:
        srv.stop()
