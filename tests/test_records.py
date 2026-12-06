import json
import multiprocessing as mp
import os
import stat

import pytest

from transitsieve.records import DigestConflict, RecordStore, digest
from transitsieve.records.journal import Journal
from transitsieve.records.sealed import SealedLedger
from transitsieve.records.seeds import stream, stream_entropy


def test_same_key_same_payload_is_a_no_op_and_another_payload_a_conflict(tmp_path):
    s = RecordStore(tmp_path)
    assert s.put("Signal", "k1", {"period": 3.5, "depth": 1e-3}) == "written"
    assert s.put("Signal", "k1", {"depth": 1e-3, "period": 3.5}) == "exists"  # the same payload, keys in another order
    with pytest.raises(DigestConflict):
        s.put("Signal", "k1", {"period": 3.6, "depth": 1e-3})
    assert [r.key for r in s.records("Signal")] == ["k1"]
    assert s.verify("Signal") == 1
    # another instance (another process) sees the same
    assert RecordStore(tmp_path).put("Signal", "k1", {"period": 3.5, "depth": 1e-3}) == "exists"


def test_payloads_are_canonical_and_refuse_nan(tmp_path):
    s = RecordStore(tmp_path)
    assert digest({"a": 1, "b": "ü"}) == digest({"b": "ü", "a": 1})
    with pytest.raises(ValueError, match=r"\$\.m\[1\] is nan"):
        s.put("Signal", "k", {"m": [1.0, float("nan")]})
    with pytest.raises(ValueError):
        s.put("../x", "k", {})
    with pytest.raises(ValueError):
        s.put("Signal", "a\nb", {})


def test_a_torn_last_line_is_ignored_then_cut_and_noted(tmp_path):
    s = RecordStore(tmp_path)
    s.put("ManifestItem", "a", {"bytes": 1})
    path = tmp_path / "ManifestItem.jsonl"
    whole = path.read_bytes()
    with open(path, "ab") as fh:
        fh.write(b'{"type":"ManifestItem","key":"b","sch')  # a crash in the middle of a write
    t = RecordStore(tmp_path)
    assert [r.key for r in t.records("ManifestItem")] == ["a"]
    assert t.put("ManifestItem", "b", {"bytes": 2}) == "written"
    assert path.read_bytes().startswith(whole)
    assert [r.key for r in t.records("ManifestItem")] == ["a", "b"]
    note = json.loads((tmp_path / "_repairs.jsonl").read_text())
    assert note["file"] == "ManifestItem.jsonl" and note["at"] == len(whole) and note["bytes"] > 0


def _writer(root, n, i, results):
    s = RecordStore(root)
    for k in range(n):
        s.put("ManifestItem", f"w{i}-{k}", {"writer": i, "k": k, "pad": "x" * (100 * (k % 50))})
    try:
        results.put((i, s.put("ManifestItem", "contested", {"writer": i})))
    except DigestConflict:
        results.put((i, "conflict"))


def test_processes_never_interleave_lines_and_one_wins_a_contested_key(tmp_path):
    ctx = mp.get_context("spawn")  # each process opens the file itself: flock belongs to the open file
    results = ctx.Queue()
    procs = [ctx.Process(target=_writer, args=(str(tmp_path), 200, i, results)) for i in range(6)]
    for p in procs:
        p.start()
    for p in procs:
        p.join(60)
        assert p.exitcode == 0
    outcomes = sorted(results.get(timeout=5)[1] for _ in procs)
    assert outcomes == ["conflict"] * 5 + ["written"]
    lines = (tmp_path / "ManifestItem.jsonl").read_bytes().split(b"\n")
    assert lines[-1] == b""
    keys = [json.loads(l)["key"] for l in lines[:-1]]
    assert len(keys) == len(set(keys)) == 6 * 200 + 1
    assert RecordStore(tmp_path).verify("ManifestItem") == 6 * 200 + 1


def test_pointers_are_replaced_whole(tmp_path):
    s = RecordStore(tmp_path)
    assert s.pointer("ActiveMethod") is None
    s.set_pointer("ActiveMethod", {"version": "m1", "sha256": "a" * 64})
    s.set_pointer("ActiveMethod", {"version": "m2", "sha256": "b" * 64})
    assert RecordStore(tmp_path).pointer("ActiveMethod")["version"] == "m2"
    assert not [p for p in (tmp_path / "pointers").iterdir() if p.name.endswith(".tmp")]


STEPS = ["populate", "create", "verify", "pictures", "start", "collect", "close"]


@pytest.mark.parametrize("cut", range(2 * len(STEPS) + 1))
def test_a_journal_cut_after_any_write_resumes_where_it_stopped(tmp_path, cut):
    j = Journal(RecordStore(tmp_path), "batch-3", STEPS)
    writes = 0
    for step in STEPS:
        if writes == cut:
            break
        j.intend(step, {"step": step})
        writes += 1
        if writes == cut:
            break
        j.record(step, {"ok": step})
        writes += 1
    # a new process reads the journal
    r = Journal(RecordStore(tmp_path), "batch-3", STEPS).resume()
    if cut == 2 * len(STEPS):
        assert (r.step, r.state) == (None, "done")
    else:
        assert r.step == STEPS[cut // 2]
        assert r.state == ("uncertain" if cut % 2 else "fresh")
        if cut % 2:
            assert r.intent == {"step": r.step}


def test_a_journal_goes_in_order_and_an_uncertain_step_keeps_its_intent(tmp_path):
    j = Journal(RecordStore(tmp_path), "b1", STEPS)
    with pytest.raises(ValueError, match="open step"):
        j.intend("create", {})
    with pytest.raises(ValueError, match="no intent"):
        j.record("populate", {})
    j.intend("populate", {"files": 20})
    assert j.intend("populate", {"files": 20}) == "exists"  # the restart repeats its intent
    with pytest.raises(DigestConflict):
        j.intend("populate", {"files": 21})
    j.record("populate", {"written": 20})
    assert j.outcome("populate") == {"written": 20}
    assert Journal(RecordStore(tmp_path), "b2", STEPS).resume().step == "populate"  # batches apart


def test_the_sealed_ledger_is_mode_700(tmp_path):
    led = SealedLedger(tmp_path / "sealed")
    assert stat.S_IMODE((tmp_path / "sealed").stat().st_mode) == 0o700
    led.put("Label", "star-1", {"kind": "planet"})
    os.chmod(tmp_path / "sealed", 0o755)
    with pytest.raises(PermissionError):
        SealedLedger(tmp_path / "sealed")


def test_seed_streams_are_named_and_independent():
    a1, a2 = stream(7, "sample").integers(0, 1 << 30, 5), stream(7, "sample").integers(0, 1 << 30, 5)
    assert (a1 == a2).all()
    assert not (a1 == stream(7, "split").integers(0, 1 << 30, 5)).all()
    assert stream_entropy(7, "sample") == int("".join(
        __import__("hashlib").sha256(b"7\nsample").hexdigest()), 16)
