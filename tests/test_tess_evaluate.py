"""The TESS evaluator (Phase 3): reference trains on the BTJD clock, the injected train, the summary by cohort, TOI
class and stratum, and the Kepler evaluator's preregistered digest left as it was."""

import math

from transitsieve.evaluate.match import Sig, assign
from transitsieve.evaluate.run import evaluator_digest as kepler_digest
from transitsieve.evaluate_tess import references
from transitsieve.evaluate_tess.run import evaluator_digest, summarize

ROWS = {"toi": [{"toi": "101.01", "tid": "7", "tfopwg_disp": "KP", "pl_orbper": "3.0", "pl_tranmid": "2458326.5",
                 "pl_trandurh": "2.4", "pl_trandep": "5000"},
                {"toi": "101.02", "tid": "7", "tfopwg_disp": "PC", "pl_orbper": "", "pl_tranmid": "2458330.1",
                 "pl_trandurh": "3.0", "pl_trandep": "800"}],
        "eb": [{"TIC": "7", "Per": "6.0", "BJD0": "1326.5"}]}


def test_kepler_evaluator_digest_is_the_preregistered_one():
    # preregistrations/phase1/2026-12-14.md fixes it; the TESS evaluator lives beside it, not in it
    assert kepler_digest() == "3b2e054370fe"
    assert evaluator_digest() != kepler_digest()


def test_toi_on_btjd_and_single_transit_untrained():
    trains = references.trains_of(ROWS, "tess")
    toi = [t for t in trains if t.name.startswith("toi")]
    assert [t.name for t in toi] == ["toi 101.01 confirmed"]
    assert math.isclose(toi[0].epoch, 1326.5) and math.isclose(toi[0].duration, 0.1)
    assert references.untrained(ROWS) == 1
    assert references.toi_depth(ROWS, toi[0]) == 5000


def test_binary_at_twice_the_period_joins_the_toi():
    eb = [t for t in references.trains_of(ROWS, "tess") if t.name.startswith("eb")]
    assert eb[0].group == "toi 101.01 confirmed" and eb[0].duration is None


def test_inj_curve_has_the_injected_train_and_host_trains():
    inj = {"i_period": 5.0, "i_epoch": 1330.0, "i_dur": 3.0, "i_depth": 900}
    trains = references.trains_of(ROWS, "inj", inj)
    assert trains[0].kind == "injected" and trains[0].duration == 3.0 / 24
    assert {t.kind for t in trains[1:]} == {"host"}
    assert references.trains_of(ROWS, "scr") == []


def test_strict_match_on_btjd():
    t = references.trains_of(ROWS, "tess")[0]
    s = Sig(1, 3.0, 1326.5 + 30.0, 0.1, 1, 20.0)
    assert assign([t], [s], 1325.0, 1352.0)[t.name]["kind"] == "strict"


def test_toi_class():
    assert [references.toi_class(d) for d in ("CP", "kp", "PC", "APC", "FP", None)] == \
        ["confirmed", "confirmed", "pc", "other", "other", "other"]


def test_summary_counts_by_cohort_class_and_stratum():
    rows = [{"tic": 1, "variant": "inj", "train": "inj", "kind": "injected", "match": "strict", "eligible": True},
            {"tic": 2, "variant": "inj", "train": "inj", "kind": "injected", "match": None, "eligible": True,
             "loss": "search"},
            {"tic": 1, "variant": "inj", "train": None, "signals": 2, "unmatched_signals": [2], "untrained": 0},
            {"tic": 2, "variant": "inj", "train": None, "signals": 0, "unmatched_signals": [], "untrained": 0},
            {"tic": 3, "variant": "tess", "train": "toi 1.01 pc", "kind": "catalogue", "toi_class": "pc",
             "match": "strict", "eligible": True},
            {"tic": 3, "variant": "tess", "train": None, "signals": 1, "unmatched_signals": [], "untrained": 0},
            {"tic": 4, "variant": "tess", "train": None, "signals": 3, "unmatched_signals": [1, 2, 3], "untrained": 0}]
    strata = {1: "inj", 2: "inj", 3: "toi", 4: "field"}
    index = {(5, "inv"): [], (6, "scr"): [Sig(1, 1.0, 0.0, 0.1, 1, 9.0)]}
    out = summarize(rows, strata, index, [(5, "inv"), (6, "scr")])
    assert out["inj"]["eligible"] == 2 and out["inj"]["strict"] == 1 and out["inj"]["losses"]["search"] == 1
    assert out["toi"]["pc"]["strict_eligible"] == 1 and out["toi"]["confirmed"]["trains"] == 0
    assert out["curves_by_stratum"]["field"] == {"curves": 1, "signals": 3, "unmatched": 3, "with_unmatched": 1,
                                                 "untrained": 0}
    assert out["curves_by_stratum"]["inj"]["signals"] == 2
    assert out["controls"]["scr"]["with_a_signal"] == 1 and out["controls"]["inv"]["with_a_signal"] == 0


def test_only_the_development_fields_splits_are_evaluated(tmp_path):
    import pytest

    from transitsieve.evaluate_tess.run import cmd_evaluate

    method = tmp_path / "m.toml"
    method.write_text('name = "tess-x"\nmission = "TESS"\n')
    for split in (None, "sealed", "reserve"):
        with pytest.raises(SystemExit, match="refused"):
            cmd_evaluate(tmp_path, method, 1, sample_key="tess/x", split=split)


def test_a_sealed_split_opens_only_for_a_preregistered_reviewed_method_and_once(tmp_path):
    import hashlib

    import pytest

    from transitsieve.evaluate.run import Refused
    from transitsieve.evaluate_tess import run as r
    from transitsieve.records import RecordStore
    from transitsieve.records.sealed import SealedLedger

    store = RecordStore(tmp_path / "records")
    sha = "a" * 64
    ok = lambda commit: None  # noqa: E731 - the running build is the reviewed one
    with pytest.raises(Refused, match="review assent"):
        r.guard(store, "tess-0", sha, None, build=ok)
    store.put("ReviewAssent", "tess-0", {"method": sha, "commit": "abc"})
    with pytest.raises(Refused, match="preregistration file"):
        r.guard(store, "tess-0", sha, None, build=ok)
    pre = tmp_path / "pre.md"
    pre.write_text(f"| Evaluator digest | `0123456789ab` |\ntess-0 `{sha}`\n")
    store.put("Preregistration", "phase3", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    store.put("ReviewAssent", "tess-9", {"method": "b" * 64, "commit": "abc"})
    with pytest.raises(Refused, match="does not freeze"):
        r.guard(store, "tess-9", "b" * 64, pre, build=ok, evaluator="0123456789ab")
    with pytest.raises(Refused, match="fixes evaluator"):
        r.guard(store, "tess-0", sha, pre, build=ok, evaluator="ba9876543210")
    assert r.guard(store, "tess-0", sha, pre, build=ok, evaluator="0123456789ab")
    sealed = SealedLedger(tmp_path / "sealed")
    r.claim_opening(sealed, "tess/eval", "sealed", "tess-0", {})
    with pytest.raises(Refused, match="opened once"):
        r.claim_opening(sealed, "tess/eval", "sealed", "tess-0", {})
    r.claim_opening(sealed, "tess/eval", "sealed", "tess-2", {})  # the other frozen method has its own opening
