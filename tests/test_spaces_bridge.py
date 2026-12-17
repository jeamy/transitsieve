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


def test_a_cache_goes_into_its_two_spaces_and_a_fresh_worker_recovers_the_method(tmp_path):
    from transitsieve.records import space_import as si
    from transitsieve.records.sealed import SealedLedger

    cache = tmp_path / "cache"
    pub = RecordStore(cache / "records")
    pub.put("MethodVersion", "kepler-5", {"name": "kepler-5", "sha256": "ab", "config": {"sde": 7.0}})
    pub.put("ReviewAssent", "kepler-5", {"commit": "c", "method": {"name": "kepler-5"}})
    for i in range(3):
        pub.put("Signal", f"kepler-5/{100 + i}/dr25/1", {"sde": 12.0, "single_events": list(range(9000))})
    pub.put("Signal", "kepler-4/100/dr25/1", {"sde": 9.0})
    pub.put("ManifestItem", "m/1", {"path": "x"})
    pub.put("SplitAssignment", "100", {"split": "public"})
    SealedLedger(cache / "sealed").put("SplitAssignment", "phase1/100", {"split": "sealed"})

    for _ in range(2):  # repeatable
        for role in si.ROLES:
            with si.Open(si.layout(cache, role)) as recs:
                si.import_all(cache, role, recs, log=lambda m: None)
    assert oct((cache / "spaces" / "evaluator").stat().st_mode & 0o777) == "0o700"
    with si.Open(si.layout(cache, "evaluator")) as recs:  # a fresh start
        assert si.verify_all(cache, "evaluator", recs) == {"SealedSplitAssignment": 1, "ManifestItem": 1,
                                                           "SplitAssignment": 1}
        assert recs.count("Signal") == 0
    with si.Open(si.layout(cache, "learning")) as recs:
        assert si.verify_all(cache, "learning", recs)["Signal"] == 4
        assert recs.count("SealedSplitAssignment") == 0
        assert si.recover(recs) == {"method": "kepler-5", "method_sha256": "ab", "cases": 3, "stars": 3}

    pub.put("Mystery", "k", {})
    with pytest.raises(ValueError, match="assigned to no Space"):
        si.sources(cache, "learning")


def test_many_records_are_written_and_held_keys_are_exists(space):
    from transitsieve.records.store import Record, digest

    _, _, recs = space
    def rec(i, v=None):
        p = {"i": i, "v": v if v is not None else i * 1.0}
        return Record("PoolScore", f"p/{i}", 1, digest(p), p, {}, 1.0)

    assert list(recs.put_records(rec(i) for i in range(0, 300))) == ["written"] * 300
    out = list(recs.put_records(rec(i) for i in range(250, 400)))
    assert out == ["exists"] * 50 + ["written"] * 100
    assert recs.count("PoolScore") == 400 and recs.get("PoolScore", "p/7").payload == {"i": 7, "v": 7.0}
    with pytest.raises(DigestConflict):
        list(recs.put_records([rec(5, v=-1.0)]))
