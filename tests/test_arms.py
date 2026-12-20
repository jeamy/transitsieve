"""Arm A (T7): the order is total, reads only pseudonymous records and is recorded with its inputs' digest."""

import pytest

from transitsieve.arms import a as arm_a
from transitsieve.records import DigestConflict, RecordStore


def score(pid, sde, snr, method="m" * 64):
    return {"pid": pid, "method": method, "sde": sde, "snr": snr}


def test_sde_first_then_snr_then_pseudonym():
    pool = [score("BBBBB-1", 9.0, 10.0), score("CCCCC-1", 12.0, 5.0), score("DDDDD-1", 9.0, 20.0),
            score("FFFFF-1", 9.0, None), score("GGGGG-1", 9.0, 10.0)]
    assert arm_a.rank(pool) == ["CCCCC-1", "DDDDD-1", "BBBBB-1", "GGGGG-1", "FFFFF-1"]
    assert arm_a.rank(list(reversed(pool))) == arm_a.rank(pool)


def test_refuses_a_pseudonym_twice_and_a_missing_sde():
    with pytest.raises(ValueError, match="twice"):
        arm_a.rank([score("BBBBB-1", 9.0, 1.0), score("BBBBB-1", 8.0, 1.0)])
    with pytest.raises(ValueError, match="no finite SDE"):
        arm_a.rank([score("BBBBB-1", None, 1.0)])


def test_the_ranking_record_replays_and_a_changed_pool_conflicts(tmp_path):
    store = RecordStore(tmp_path / "records")
    for s in (score("BBBBB-1", 9.0, 10.0), score("CCCCC-1", 12.0, 5.0)):
        store.put("PoolScore", f"kepler-5/b1/abcdefabcdef/{s['pid']}", s)
    store.put("PoolScore", "kepler-5/b2/abcdefabcdef/ZZZZZ-1", score("ZZZZZ-1", 99.0, 1.0))  # another batch
    assert arm_a.cmd_rank_a(tmp_path, "kepler-5", "b1", "abcdefabcdef") == 0
    rec = store.get("Ranking", "A/kepler-5/b1/abcdefabcdef").payload
    assert rec["order"] == ["CCCCC-1", "BBBBB-1"] and rec["arm"] == "A" and rec["method_sha256"] == "m" * 64
    assert arm_a.cmd_rank_a(tmp_path, "kepler-5", "b1", "abcdefabcdef") == 0  # the same again: a no-op
    store.put("PoolScore", "kepler-5/b1/abcdefabcdef/DDDDD-1", score("DDDDD-1", 1.0, 1.0))
    with pytest.raises(DigestConflict):
        arm_a.cmd_rank_a(tmp_path, "kepler-5", "b1", "abcdefabcdef")


def test_an_empty_or_mixed_pool_is_refused(tmp_path):
    store = RecordStore(tmp_path)
    with pytest.raises(ValueError, match="no PoolScore"):
        arm_a.ranking(store, "kepler-5", "b1", "abcdefabcdef")
    store.put("PoolScore", "kepler-5/b1/abcdefabcdef/BBBBB-1", score("BBBBB-1", 9.0, 1.0, "a" * 64))
    store.put("PoolScore", "kepler-5/b1/abcdefabcdef/CCCCC-1", score("CCCCC-1", 9.0, 1.0, "b" * 64))
    with pytest.raises(ValueError, match="mixes"):
        arm_a.ranking(store, "kepler-5", "b1", "abcdefabcdef")


def test_a_tess_dossier_set_is_read_under_its_mission_prefix(tmp_path):
    store = RecordStore(tmp_path)
    store.put("PoolScore", "tess/tess-0/t3dev-1/abcdefabcdef/AAAAA-1", score("AAAAA-1", 9.0, 1.0))
    store.put("PoolScore", "tess/tess-0/t3dev-1/abcdefabcdef/BBBBB-1", score("BBBBB-1", 20.0, 1.0))
    store.put("PoolScore", "tess/tess-0/t3dev-2/abcdefabcdef/CCCCC-1", score("CCCCC-1", 99.0, 1.0))
    assert arm_a.ranking(store, "tess-0", "t3dev-1", "abcdefabcdef")["order"] == ["BBBBB-1", "AAAAA-1"]
