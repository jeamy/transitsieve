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


def test_the_selection_on_a_small_sky(tmp_path, monkeypatch):
    """Exclusions with reserves, Kepler stars, unclassifiable stars, hosts, the capped and withheld sectors, and that the
    operator's line says nothing about the drawn stars."""
    from transitsieve.archive import tess

    monkeypatch.chdir(ROOT)
    (tmp_path / "catalogs").mkdir()
    (tmp_path / "catalogs" / "toi.csv").write_text("tid,tfopwg_disp\n101,CP\n102,FP\n")
    seen = {n: set(range(100, 400)) if n in (13, 2, 5, 7, 1, 9, 4) else set() for n in range(1, 27)}
    for n in (14, 20, 26):
        seen[n] = set(range(400, 600))
    monkeypatch.setattr(tess, "script_tics", lambda n: seen[n])
    monkeypatch.setattr(tess, "known_hosts", lambda c: {101, 102})
    monkeypatch.setattr(tess, "excluded_hosts", lambda c, p: {101, 102, 103, 104})
    monkeypatch.setattr(tess, "vizier_rows", lambda p: [{"TIC": "103"}])
    store = RecordStore(tmp_path / "r")
    store.put("Sample", "tess/old", {"stars": [{"tic": t} for t in range(110, 120)]})  # its reserve is listed as well
    (tmp_path / "kic").write_text("7\n")
    row = {"ra": 10.0, "dec": 10.0, "KIC": None, "Teff": 5000, "logg": 4.5, "rad": 1.0, "mass": 1.0}
    rows = {t: dict(row) for t in range(100, 600)}
    rows[120]["KIC"], rows[121]["KIC"] = "7", "8"
    rows[122] |= {"ra": 290.0, "dec": 45.0}
    del rows[123]
    rows[124]["rad"] = None
    cfg = {"master_seed": 1, "name": "x", "stars": 487, "injected": 0.5, "years": [[1, 13], [14, 26]], "min_sectors": 3,
           "max_sectors": 6, "catalogs": "config/tess-catalogs.toml", "exclude": ["tess/old"],
           "exclude_kic": str(tmp_path / "kic"), "exclude_kic_sha256": hashlib.sha256(b"7\n").hexdigest()}
    drawn, said = tn.select(tmp_path, cfg, store, {n: n for n in range(1, 27)}, lambda ids: rows)  # the whole pool
    got = {s.tic: s for s in drawn}
    assert set(got) == set(range(100, 600)) - set(range(110, 120)) - {120, 122, 123}
    assert got[121].sectors == (1, 2, 4, 5, 7, 9) and got[500].sectors == (14, 20, 26)
    assert [got[t].stratum for t in (101, 102, 103, 104)] == ["confirmed", "toi", "eb", "candidate"]
    assert got[124].stratum == "field"
    assert said["left_out_kepler"] == {"unknown": 2, "used": 1} and "drawn" not in said and "inj" not in str(said)
    store.put("Sample", "tess/forgotten", {"stars": []})
    with pytest.raises(SystemExit, match="neither excluded"):
        tn.select(tmp_path, cfg, store, {n: n for n in range(1, 27)}, lambda ids: rows)


def test_a_star_is_searched_on_exactly_its_searched_sectors(tmp_path, monkeypatch):
    from transitsieve.analysis import run as analysis

    s = RecordStore(tmp_path / "records")
    s.put("Sample", "tess/y", {"stars": [{"tic": 5, "sectors": [1, 2], "withheld": [3], "tasks": ["tess"]}]})
    put = lambda n: s.put("ManifestItem", f"tess/lc/5/{n}", {"product": "tess_spoc_lc", "facts": {"sector": n}, "sha256": "x"})
    monkeypatch.setattr(analysis, "read_star", lambda *a: (_ for _ in ()).throw(RuntimeError("read")))
    go = lambda: analysis.analyse_star(tmp_path, ROOT / "config/method-tess-4.toml", 5, "tess", "tess/y")
    put(1)
    with pytest.raises(ValueError, match="not exactly its searched sectors"):  # one missing
        go()
    put(2)
    with pytest.raises(RuntimeError, match="read"):
        go()
    put(3)
    with pytest.raises(ValueError, match="not exactly its searched sectors"):  # the withheld one beside them
        go()


def test_one_process_sees_what_another_store_wrote(tmp_path):
    """The per-process stores of the analysis: a conflicting record is refused also when it was appended elsewhere."""
    from transitsieve.records import DigestConflict

    a, b = RecordStore(tmp_path), RecordStore(tmp_path)
    a.put("Signal", "k0", {"v": 0})
    b.put("Signal", "k1", {"v": 1})
    assert a.get("Signal", "k1").payload == {"v": 1} and a.put("Signal", "k1", {"v": 1}) == "exists"
    with pytest.raises(DigestConflict):
        a.put("Signal", "k1", {"v": 2})
    assert sum(r.key == "k1" for r in a.records("Signal")) == 1  # so a key never stands twice in the manifest


def test_the_general_evaluator_refuses_the_phase5_sample(monkeypatch, capsys, tmp_path):
    from transitsieve import cli
    from transitsieve.evaluate_tess import run as tess_run

    monkeypatch.setattr(tess_run, "SealedLedger", lambda *a, **k: pytest.fail("the sealed ledger was opened"))

    for extra in ([], ["--open", "--split", "sealed"]):
        assert cli.main(["evaluate", "--cache", str(tmp_path), "--method", str(ROOT / "config/method-tess-4.toml"),
                         "--sample", "tess/phase5", *extra]) == 2
    assert "phase5 decide" in capsys.readouterr().err

    for split, open_ in (("development", False), ("threshold", False), ("sealed", True), ("reserve", True)):
        with pytest.raises(SystemExit, match="phase5 decide"):
            tess_run.cmd_evaluate(tmp_path, ROOT / "config/method-tess-4.toml", None, sample_key=run.SAMPLE,
                                  split=split, open_=open_)


def test_the_phase5_evaluator_demands_assent_rankings_and_their_opening(tmp_path, monkeypatch):
    from transitsieve.evaluate import run as base
    from transitsieve.evaluate_tess import run as tess_run
    from transitsieve.records.sealed import SealedLedger

    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(base, "build_differs", lambda commit: None if commit == "reviewed" else "wrong build")
    store = RecordStore(tmp_path / "records")
    pre = ROOT / "preregistrations/phase5/2026-12-27.md"
    go = lambda: tess_run.evaluate_phase5(tmp_path, pre, None)
    store.put("ReviewAssent", run.METHOD, {"method": hashlib.sha256(run.METHOD_FILE.read_bytes()).hexdigest(),
                                          "commit": "reviewed"})
    with pytest.raises(SystemExit, match="no review assent phase5/tess-4"):
        go()
    store.put("ReviewAssent", run.ASSENT, store.get("ReviewAssent", run.METHOD).payload)
    with pytest.raises(SystemExit, match="preregistration is not recorded"):
        go()
    store.put("Preregistration", run.PREREGISTRATION, {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    store.put("Phase5Draw", "phase5", {"batches": {"p5-1": {}}})
    _rank(store, "p5-1", ("A", "A+"), rule=hashlib.sha256(run.A_PLUS_FILE.read_bytes()).hexdigest())
    with pytest.raises(SystemExit, match="ranking B of p5-1 is missing"):
        go()
    _rank(store, "p5-1", ("B",))
    monkeypatch.setattr(tess_run, "tasks_of", lambda *a: pytest.fail("reached the sample before its opening"))
    with pytest.raises(SystemExit, match="no Phase5Opening"):
        go()
    _, digests = run.frozen_rankings(store, ["p5-1"])
    opening = {"rankings": digests, "evaluator": tess_run.evaluator_digest()}
    sealed = SealedLedger(tmp_path / "sealed")
    monkeypatch.setattr(tess_run, "SealedLedger", lambda *a: type("WrongOpening", (), {
        "get": lambda self, *a: type("Record", (), {"payload": opening | {"rankings": {}}})()
    })())
    with pytest.raises(SystemExit, match="no Phase5Opening"):
        go()
    monkeypatch.setattr(tess_run, "SealedLedger", SealedLedger)
    sealed.put("Phase5Opening", "phase5", opening)
    monkeypatch.setattr(tess_run, "tasks_of", lambda *a: [])
    with pytest.raises(SystemExit, match="no task of tess/phase5"):
        go()


def test_another_model_ends_the_comparison(tmp_path, monkeypatch):
    monkeypatch.chdir(ROOT)
    s = RecordStore(tmp_path)
    _rank(s, "p5-1", run.ARMS, rule=hashlib.sha256((ROOT / "config/a-plus-1.toml").read_bytes()).hexdigest())
    s.put("ArmBCall", "B/p5-1/a", {"run": "B/p5-1", "estimated": False, "model_answered": run.MODEL})
    s.put("ArmBCall", "B/p5-1/b", {"run": "B/p5-1", "estimated": True})  # no answer came
    s.put("ArmBCall", "B/p5dev-1/a", {"run": "B/p5dev-1", "estimated": False, "model_answered": "x"})
    run.frozen_rankings(s, ["p5-1"])
    s.put("ArmBCall", "B/p5-1/c", {"run": "B/p5-1", "estimated": False, "model_answered": "anthropic/other"})
    with pytest.raises(PermissionError, match="no primary result"):
        run.frozen_rankings(s, ["p5-1"])


def test_the_withheld_run_wants_a_withheld_sector_of_every_star(tmp_path):
    from transitsieve.phase5 import withheld

    s = RecordStore(tmp_path / "records")
    s.put("Sample", "tess/a", {"rules": {"sectors": [1, 13]}, "stars": [{"tic": 1, "withheld": [3]}, {"tic": 2, "withheld": [20]}]})
    s.put("Sample", "tess/b", {"rules": {"sectors": [1, 26]}, "stars": [{"tic": 1, "withheld": [3]}, {"tic": 2}]})
    for k in ("tess/a", "tess/b"):
        with pytest.raises(PermissionError, match="nothing opens"):
            withheld.run(tmp_path, Path("m"), k, ["p5-1"], "t")


def test_the_first_and_last_batch_of_the_run_files(monkeypatch):
    monkeypatch.chdir(ROOT)
    for f, good, bad in (("config/arm-b-p5-01-25.toml", (1, 25), (26, 50)), ("config/arm-b-p5-26-50.toml", (26, 43, 50), (25, 51))):
        assert [RunConfig.load(Path(f), f"p5-{n}").cap_usd for n in good] == [4.0] * len(good)
        for n in bad:
            with pytest.raises(ValueError, match="serves the batches"):
                RunConfig.load(Path(f), f"p5-{n}")
