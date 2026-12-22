import pytest

from transitsieve.phase3 import dev_batches as d


def test_counts_leave_out_anchor_stars_and_other_splits():
    signals = {(1, "tess"): [0, 1], (1, "inj"): [0], (2, "tess"): [0], (3, "tess"): [0, 1, 2], (4, "tess"): [0]}
    tasks = [(1, "tess"), (1, "inj"), (2, "tess"), (3, "tess"), (4, "tess"), (5, "tess")]
    assert d.counts_of(signals, tasks, members={1, 2, 3, 5}, excluded={3}) == {1: 3, 2: 1}


def test_batches_are_seeded_disjoint_and_capped():
    counts = {s: 1 + s % 4 for s in range(1, 400)}
    a = d.draw_sample(counts, 12345, ["x-1", "x-2"])
    assert a == d.draw_sample(counts, 12345, ["x-1", "x-2"])
    assert not set(a["x-1"]) & set(a["x-2"])
    for name in ("x-1", "x-2"):
        assert d.MIN_SIGNALS <= sum(counts[s] for s in a[name]) <= d.MAX_SIGNALS


def test_a_batch_over_the_ceiling_is_refused():
    with pytest.raises(ValueError, match="more than"):
        d.draw_sample({1: 139, 2: 100}, 1, ["x-1"])


def test_batches_belong_to_one_sample_each():
    assert d.source_of("t3dev-1")[0] == "tess/dev-pilot"
    assert d.source_of("t3dev-8")[0] == "tess/dev-threshold"
    assert len(d.BATCHES) == 8
    with pytest.raises(ValueError):
        d.source_of("p2-1")


def test_evaluation_batches_are_named_by_method_and_need_the_preregistration(tmp_path):
    from transitsieve.phase3 import eval_batches as e
    from transitsieve.records import RecordStore

    # deviation 2: seven batches of tess-0, six of tess-4, none of any other method
    assert e.names("tess-0") == [f"tess-0-e{i}" for i in range(1, 8)]
    assert e.names("tess-4") == [f"tess-4-e{i}" for i in range(1, 7)]
    with pytest.raises(ValueError, match="no frozen method"):
        e.names("tess-2")
    assert e.replacement("tess-0") == "tess-0-r1"
    pre = tmp_path / "pre.md"
    pre.write_text("x")
    store = RecordStore(tmp_path / "records")
    with pytest.raises(PermissionError, match="not recorded"):
        e._preregistered(store, pre)
    import hashlib
    store.put("Preregistration", "phase3", {"sha256": hashlib.sha256(b"y").hexdigest()})
    with pytest.raises(PermissionError, match="not the recorded"):
        e._preregistered(store, pre)


def test_the_evaluation_draw_fills_the_methods_own_number_of_batches():
    from transitsieve.phase3 import eval_batches as e

    counts = {s: 1 + s % 3 for s in range(520)}  # 1,039 signals: seven batches of 140 fill, eight do not
    out = e._draw(counts, 7, e.names("tess-0"), "phase3/eval/tess-0")
    assert list(out) == [*e.names("tess-0"), "spare"]
    assert all(140 <= sum(counts[s] for s in out[n]) <= 198 for n in e.names("tess-0"))
    assert sorted(s for stars in out.values() for s in stars) == sorted(counts)
    with pytest.raises(ValueError, match="run out"):
        e._draw(counts, 7, [f"x{i}" for i in range(8)], "phase3/eval/tess-0")
