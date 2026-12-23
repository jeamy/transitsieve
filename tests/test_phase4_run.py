import hashlib
import json
import sys

import httpx
import pytest

from transitsieve.phase4 import run as p4
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

ROW = {"tic": 1, "variant": "tess", "signal": 0, "arms": ["B"], "outcome": "passes", "fit": {}}


def gate_rows(*changes):
    return [(f"tess/eval/tess-0/tess-0-e1/P{i}-0", ROW | {"tic": i} | c) for i, c in enumerate(changes)]


def test_select_takes_arm_bs_own_curves_and_every_injected_curve_that_passed():
    rows = gate_rows({}, {"arms": ["A"]}, {"arms": ["A", "B"]}, {"variant": "inj", "arms": ["A"]},
                     {"outcome": "fit singular"}, {"variant": "inv"})
    assert [p["tic"] for _, p in p4.select(rows)] == [0, 2, 3]


def test_group_separates_the_null_from_other_signals_on_injected_curves():
    inj, eb = {"kind": "injected", "train": "t"}, {"kind": "catalogue", "train": "eb-1"}
    assert p4.group("inj", [inj]) == "null" and p4.group("inj", []) == "injected curve, another signal"
    assert p4.group("tess", []) == "candidate, not catalogued"
    assert p4.group("tess", [eb]) == "candidate, catalogued eclipsing binary"
    assert p4.group("tess", [{"train": "toi", "toi_class": "confirmed"}]) == "candidate, TOI confirmed"


@pytest.fixture
def field(tmp_path, monkeypatch):
    """Two cases (one own curve, one injected) in a cache of their own; `gaia_case` replaced."""
    sha = "f" * 64
    monkeypatch.setattr("transitsieve.analysis.run.load_method", lambda _: ({"name": "tess-0"}, sha))
    monkeypatch.setattr(p4, "tic_rows", lambda _: {})
    monkeypatch.setattr(p4.g.Archive, "renorm_table", lambda self: [])
    store, sealed = RecordStore(tmp_path / "records"), SealedLedger(tmp_path / "sealed")
    store.put("GaiaGateResult", "tess/eval/tess-0", {"method": sha})
    for k, p in gate_rows({}, {"variant": "inj"}):
        sealed.put("GaiaGateRow", k, p)
        store.put("Signal", f"tess/tess-0/{p['tic']}/{p['variant']}/0", {"depth_ppm": 1000 + p["tic"]})
    sealed.put("EvaluationRow", "tess/tess-0/eval/sealed/ev/1/inj/t",
               {"tic": 1, "variant": "inj", "signal": 0, "match": "strict", "kind": "injected", "train": "t"})
    pre = tmp_path / "pre.md"
    pre.write_text(f"tess-0, `config/method-tess-0.toml`, SHA-256 `{sha}`")
    return tmp_path, store, sealed, pre


def record(store, pre, **kw):
    store.put("Preregistration", "phase4", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest(), "assent": "c"} | kw)


def go(cache, pre, build=lambda _: None):
    return p4.run(cache, cache / "m.toml", pre, "ev", http=object(), build=build)


def test_nothing_is_asked_before_the_preregistration_and_the_reviewed_build(field, monkeypatch):
    cache, store, sealed, pre = field
    monkeypatch.setattr(p4, "gaia_case", lambda *a: pytest.fail("the archive was asked"))
    with pytest.raises(PermissionError, match="not recorded"):
        go(cache, pre)
    record(store, pre)
    with pytest.raises(PermissionError, match="not the reviewed"):
        go(cache, pre, build=lambda _: "changed")
    pre.write_text("another text")
    with pytest.raises(PermissionError, match="not the recorded"):
        go(cache, pre)
    assert sealed.get("Phase4Opening", "tess/eval/tess-0") is None


def test_a_failed_request_gives_no_result_and_a_rerun_completes_it(field, monkeypatch, capsys):
    cache, store, sealed, pre = field
    record(store, pre)
    down, asked = [True], []

    def case(archive, renorm, row, fit, depth):
        assert archive.root == cache / "sealed" / "gaia"
        asked.append(depth)
        if depth > 0.001 and down[0]:
            raise httpx.ConnectError("source 4242")
        return {"outcome": "supporting dimming", "depth": 0.01, "depth_err": 0.001, "in": 1}

    monkeypatch.setattr(p4, "gaia_case", case)
    with pytest.raises(SystemExit):
        go(cache, pre)
    assert "4242" not in capsys.readouterr().err and store.get("Phase4Result", "tess/eval/tess-0") is None
    down[0] = False
    out = go(cache, pre)
    assert out["groups"]["null"]["supporting"] == 1
    assert out["groups"]["candidate, not catalogued"]["supporting_from_one_visit"] == 1
    assert "tic" not in json.dumps(out)
    assert go(cache, pre) == out
    assert sorted(asked) == [0.001, 0.001001, 0.001001]  # the finished case is asked once, the failed one again
    assert len(list(sealed.records("Phase4Opening"))) == 1


def test_a_changed_case_list_is_refused_before_a_request(field, monkeypatch):
    from transitsieve.records.store import DigestConflict

    cache, store, sealed, pre = field
    record(store, pre)
    monkeypatch.setattr(p4, "gaia_case", lambda *a: (_ for _ in ()).throw(httpx.ConnectError("x")))
    with pytest.raises(SystemExit):
        go(cache, pre)
    sealed.put("GaiaGateRow", "tess/eval/tess-0/tess-0-e1/P9-0", ROW | {"tic": 1, "variant": "inj"})
    monkeypatch.setattr(p4, "gaia_case", lambda *a: pytest.fail("the archive was asked"))
    with pytest.raises(DigestConflict):
        go(cache, pre)
    assert not list(sealed.records("Phase4Row"))


@pytest.mark.parametrize("answer", [httpx.Response(404), httpx.Response(200, text="ERROR: busy")])
def test_no_log_line_names_a_source_and_an_error_text_closes_no_case(field, monkeypatch, caplog, capsys, answer):
    cache, store, sealed, pre = field
    record(store, pre)
    monkeypatch.setattr(p4, "tic_rows", lambda _: {0: {"GAIA": "424242"}, 1: {"GAIA": "424242"}})
    caplog.set_level("DEBUG")
    asked = []
    http = httpx.Client(transport=httpx.MockTransport(lambda r: asked.append(r) or answer))
    with pytest.raises(SystemExit):
        p4.run(cache, cache / "m.toml", pre, "ev", http=http, build=lambda _: None)
    assert asked and "424242" not in caplog.text + capsys.readouterr().err and "gea.esac" not in caplog.text
    assert not list(sealed.records("Phase4Row")) and store.get("Phase4Result", "tess/eval/tess-0") is None


def test_quiet_holds_for_a_logger_made_inside(caplog):
    import logging

    seen = []

    class Direct(logging.Handler):
        def emit(self, record):
            seen.append(record.getMessage())

    caplog.set_level("DEBUG")
    with p4.quiet():
        child = logging.getLogger("httpcore.made_later")
        child.setLevel(logging.DEBUG)
        child.addHandler(Direct())
        child.debug("source 1")
        child.critical("source 1")
        for level in (logging.CRITICAL + 1, 1000, sys.maxsize):
            child.log(level, "source 1")
    assert not seen and "source 1" not in caplog.text
    child.debug("after")
    assert seen == ["after"] and "after" in caplog.text
    child.handlers.clear()


@pytest.mark.parametrize("before", [0, 20, 60])
def test_quiet_restores_the_threshold_it_found_after_an_exception_too(before):
    import logging

    held = logging.root.manager.disable
    try:
        logging.disable(before)
        with p4.quiet():
            assert logging.root.manager.disable == sys.maxsize
        assert logging.root.manager.disable == before
        with pytest.raises(RuntimeError), p4.quiet():
            raise RuntimeError("the archive failed")
        assert logging.root.manager.disable == before
    finally:
        logging.disable(held)


def test_the_two_gaia_tables_and_the_comparison():
    sup = {"outcome": "supporting dimming", "in": 2, "known": {"gaia_exoplanet_candidates": 1, "vari_planetary_transit": 0}}
    amb = {"outcome": "ambiguous", "in": 1, "known": {}}
    t = p4.tally([("candidate, not catalogued", sup)] * 2 + [("candidate, not catalogued", amb)] * 2 + [("null", amb)] * 20)
    assert t["candidate, not catalogued"]["in_gaia_tables"] == {"gaia_exoplanet_candidates": 2, "vari_planetary_transit": 0}
    c = p4.compare(t)
    assert c["null_ci95"] == [0.0, 0.1684] and c["support_usable"]
    assert c["fisher_one_sided_p"] == pytest.approx(6 / 276)  # the review's figure for 2 of 4 against 0 of 20
    assert not p4.compare(p4.tally([("null", sup)] * 3 + [("null", amb)] * 17))["support_usable"]
    assert p4.compare({})["support_usable"] is None
