"""Phase 5's draw and evaluation: the natural sample, the batches, what the opening demands, the counts."""

import hashlib
from pathlib import Path

import pytest

from transitsieve.archive import tess_natural as tn
from transitsieve.arms.b import RunConfig
from transitsieve.evaluate.run import Refused
from transitsieve.phase5 import run
from transitsieve.records import RecordStore

ROOT = Path(__file__).parents[1]


def test_the_pool_takes_the_first_year_with_enough_sectors_and_caps_it():
    y1 = {1: {1, 2, 3}, 2: {1, 2}, 3: {1, 2, 3, 4, 5, 6, 7}, 4: {1, 2, 3}}
    y2 = {1: {14, 15, 16}, 2: {14, 15, 20}, 5: {14}}
    assert tn.pool_of([y1, y2], 3, 6, {4}) == {1: (1, 2, 3), 3: (1, 2, 3, 4, 5, 6), 2: (14, 15, 20)}


def test_the_draw_is_random_not_enriched_and_injects_hosts_only():
    cfg = {"master_seed": 7, "name": "x", "stars": 1000, "injected": 0.07}
    sectors = {t: (1, 2, 3) for t in range(4000)}
    eb = set(range(0, 4000, 50))
    hosts = {t for t in sectors if t % 2 and t not in eb}
    got = tn.draw(cfg, sectors, hosts, lambda t: tn.label(t, {1}, {1, 2}, eb, eb | {3}))
    assert got == tn.draw(cfg, sectors, hosts, lambda t: tn.label(t, {1}, {1, 2}, eb, eb | {3}))
    inj = [s for s in got if s.stratum == "inj"]
    assert len(got) == 1000 == len({s.tic for s in got}) and len(inj) == 70 and all(s.tic in hosts for s in inj)
    assert 5 <= sum(s.tic in eb for s in got) <= 40  # 2 % of the pool, as drawn
    assert {s.split for s in got} == {"sealed"}
    with pytest.raises(ValueError, match="needed"):
        tn.draw(cfg | {"stars": 5000}, sectors, hosts, str)
    with pytest.raises(ValueError, match="host"):
        tn.draw(cfg, sectors, {1, 3}, lambda t: "field")


def test_labels_and_the_public_record():
    lab = lambda t: tn.label(t, {1}, {1, 2}, {2, 3}, {1, 2, 3, 4})
    assert [lab(t) for t in (1, 2, 3, 4, 5)] == ["confirmed", "toi", "eb", "candidate", "field"]
    import tomllib
    cfg = tomllib.loads((ROOT / "config/sample-tess-phase5.toml").read_text())
    rec = tn.record_of(cfg, "c", [tn.Star(9, "inj", (1, 2, 3), "sealed"), tn.Star(10, "eb", (14, 15, 16), "sealed")], {})
    assert rec["stars"] == [{"tic": 9, "sectors": [1, 2], "withheld": [3], "tasks": ["inj"]},
                            {"tic": 10, "sectors": [14, 15], "withheld": [16], "tasks": ["tess"]}]
    assert rec["rules"]["sectors"] == [1, 26] and "eb" not in str(rec["stars"])


def test_nothing_is_drawn_before_the_preregistration(tmp_path):
    store, f = RecordStore(tmp_path / "r"), tmp_path / "p.md"
    f.write_text("names abc")
    with pytest.raises(SystemExit, match="not recorded"):
        tn.preregistered(store, "abc", f)
    store.put("Preregistration", "phase5", {"sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
    tn.preregistered(store, "abc", f)
    with pytest.raises(SystemExit, match="does not name"):
        tn.preregistered(store, "xyz", f)
    f.write_text("changed abc")
    with pytest.raises(SystemExit, match="is not the recorded"):
        tn.preregistered(store, "abc", f)


def test_fifty_batches_or_as_many_as_fill_down_to_forty():
    assert len(run.batches_of({t: 1 for t in range(9000)}, 3)) == 50
    out = run.batches_of({t: 1 for t in range(43 * 140 + 20)}, 3)
    assert list(out) == [f"p5-{i}" for i in range(1, 44)] and all(len(s) == 140 for s in out.values())
    assert len({t for s in out.values() for t in s}) == 43 * 140
    with pytest.raises(ValueError, match="do not fill 40"):
        run.batches_of({t: 1 for t in range(5000)}, 3)


def _rank(store, batch, arms, orders=None, rule=None):
    for p in ("X-1", "Y-1", "Z-1"):
        store.put("PoolScore", f"tess/tess-4/{batch}/{run.TEMPLATE}/{p}", {"pid": p})
    for arm in arms:
        store.put("Ranking", f"{arm}/tess-4/{batch}/{run.TEMPLATE}",
                  {"order": (orders or {}).get(arm, ["X-1", "Y-1", "Z-1"])} | ({"rule_sha256": rule} if arm == "A+" else {}))


def test_the_opening_needs_every_ranking_of_the_same_signals_with_the_frozen_rule(tmp_path, monkeypatch):
    monkeypatch.chdir(ROOT)
    rule = hashlib.sha256((ROOT / "config/a-plus-1.toml").read_bytes()).hexdigest()
    s = RecordStore(tmp_path / "1")
    _rank(s, "p5-1", ("A", "A+"), rule=rule)
    with pytest.raises(PermissionError, match="ranking B of p5-1 is missing"):
        run.frozen_rankings(s, ["p5-1"])
    _rank(s, "p5-1", ("B",))
    assert set(run.frozen_rankings(s, ["p5-1"])[1]) == {"A/p5-1", "A+/p5-1", "B/p5-1"}
    s = RecordStore(tmp_path / "2")
    _rank(s, "p5-1", run.ARMS, rule="other")
    with pytest.raises(PermissionError, match="another rule"):
        run.frozen_rankings(s, ["p5-1"])
    s = RecordStore(tmp_path / "3")
    _rank(s, "p5-1", run.ARMS, {"B": ["X-1", "Y-1"]}, rule)
    with pytest.raises(ValueError, match="exactly the batch's signals"):
        run.frozen_rankings(s, ["p5-1"])


def test_the_guard_wants_phase5s_own_assent(tmp_path):
    s = RecordStore(tmp_path)
    s.put("ReviewAssent", "tess-4", {"method": "m", "commit": "c"})  # Phase 3's does not open Phase 5
    with pytest.raises(Refused, match="no review assent phase5/tess-4"):
        run.guard(s, "tess-4", "m", None)
    s.put("ReviewAssent", "phase5/tess-4", {"method": "m", "commit": "c"})
    with pytest.raises(Refused, match="reviewed commit"):
        run.guard(s, "tess-4", "m", None, build=lambda c: "changed")
    with pytest.raises(Refused, match="needs the preregistration"):
        run.guard(s, "tess-4", "m", None, build=lambda c: None)


def test_what_counts_as_true_and_the_described_counts():
    row = lambda tic, v, n, kind, match: {"tic": tic, "variant": v, "signal": n, "kind": kind, "match": match}
    strata = {1: "inj", 2: "confirmed", 3: "eb", 4: "field"}
    kind = run.kinds_of([row(1, "inj", 1, "injected", "strict"), row(1, "inj", 2, "host", "strict"),
                         row(2, "tess", 1, "catalogue", "strict"), row(2, "tess", 2, "catalogue", "alias-half"),
                         row(3, "tess", 1, "catalogue", "strict"), row(4, "tess", None, "catalogue", None)], strata)
    assert kind == {(1, "inj", 1): "injected", (2, "tess", 1): "confirmed planet"}
    pids = [f"P{i}" for i in range(40)]
    where = {p: (4, "tess", i) for i, p in enumerate(pids)} | {"P0": (1, "inj", 1), "P1": (2, "tess", 1), "P39": (3, "tess", 1)}
    out = run.summarize({"b": {"A": pids[::-1], "A+": pids[::-1], "B": pids}}, {"b": where}, kind, strata)
    assert out["primary"]["d"] == [2] and out["true"] == 2 and out["true_injected"] == 1
    assert out["top20"]["B"] == {"confirmed planet": 1, "injected": 1, "no catalogue entry": 18}
    assert out["top20"]["A"] == {"no catalogue entry": 19, "other signal, eb star": 1}


def test_a_run_file_serves_its_own_batches(monkeypatch):
    monkeypatch.chdir(ROOT)
    one, two = Path("config/arm-b-p5-01-25.toml"), Path("config/arm-b-p5-26-50.toml")
    a, b = RunConfig.load(one, "p5-25"), RunConfig.load(two, "p5-26")
    assert (a.room, b.room) == ("transitsieve-phase5-batches-01-25", "transitsieve-phase5-batches-26-50")
    assert a.master_seed == b.master_seed and a.run == a.dossier_batch == "p5-25"
    for f, x in ((one, "p5-26"), (two, "p5-25")):
        with pytest.raises(ValueError, match="serves the batches"):
            RunConfig.load(f, x)


def test_a_growing_manifest_is_read_on(tmp_path):
    from transitsieve.analysis.read import files_of

    s = RecordStore(tmp_path)
    put = lambda k, p: s.put("ManifestItem", k, {"product": p, "path": k})
    assert files_of(s, 1, "tess") == []
    put("tess/lc/1/b", "tess_spoc_lc"); put("tess/lc/11/a", "tess_spoc_lc")
    assert [f["key"] for f in files_of(s, 1, "tess")] == ["tess/lc/1/b"]
    put("tess/lc/1/a", "tess_spoc_lc"); put("tess/inj/1/a", "tess_inj_lc")
    assert [f["key"] for f in files_of(s, 1, "tess")] == ["tess/lc/1/a", "tess/lc/1/b"]
    assert [f["key"] for f in files_of(s, 1, "inj")] == ["tess/inj/1/a"]
