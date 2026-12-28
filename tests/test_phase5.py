"""Phase 5: arm A+, the exact paired test and the withheld-sector correction."""

import itertools
import random
from pathlib import Path

import pytest

from transitsieve.arms import a as arm_a
from transitsieve.arms import a_plus
from transitsieve.blinding.run import diagnostics_of
from transitsieve.phase5 import decide, withheld
from transitsieve.records import DigestConflict, RecordStore

RULE = {"name": "t", "order": "sde", "limits": {"odd_even_sigma_max": 5.0, "crowdsap_min": 0.7, "depth_ppm_max": 30000}}
KEY = "tess/tess-4/b1/abcdefabcdef/"


def score(pid, sde, snr=10.0):
    return {"pid": pid, "method": "m" * 64, "sde": sde, "snr": snr}


def diag(pid, **kw):
    return {"pid": pid, "method": "m" * 64, "odd_even_sigma": 1.0, "secondary_sigma": 1.0, "centroid_sigma": 1.0,
            "crowdsap": 0.9, "depth_ppm": 500.0} | kw


def test_suspicious_signals_follow_the_clean_ones():
    scores = [score("A-1", 30), score("B-1", 25), score("C-1", 20), score("D-1", 15), score("E-1", 12)]
    d = {x["pid"]: x for x in (diag("A-1", odd_even_sigma=5.0), diag("B-1", crowdsap=0.69), diag("C-1"),
                               diag("D-1", secondary_sigma=99.0), diag("E-1", depth_ppm=30000))}
    # a limit that the rule leaves out (the secondary) does not count
    assert a_plus.rank(scores, d, RULE) == ["C-1", "D-1", "A-1", "B-1", "E-1"]
    assert a_plus.rank(scores[::-1], d, RULE) == a_plus.rank(scores, d, RULE)


def test_without_limits_it_is_arm_a_and_snr_can_lead():
    scores = [score("A-1", 9, 1), score("B-1", 9, 5), score("C-1", 12, 2), score("D-1", 9, None)]
    d = {s["pid"]: diag(s["pid"]) for s in scores}
    assert a_plus.rank(scores, d, RULE | {"limits": {}}) == arm_a.rank(scores)
    assert a_plus.rank(scores, d, RULE | {"order": "snr"}) == ["B-1", "C-1", "A-1", "D-1"]


def test_missing_records_stop_it_and_unmeasured_values_are_counted(tmp_path):
    store = RecordStore(tmp_path)
    for pid in ("A-1", "B-1"):
        store.put("PoolScore", KEY + pid, score(pid, 10))
    store.put("PoolDiagnostics", KEY + "A-1", diag("A-1", odd_even_sigma=None))
    with pytest.raises(ValueError, match="1 of 2 signals have no complete"):
        a_plus.ranking(store, "tess-4", "b1", "abcdefabcdef", RULE, "r")
    store.put("PoolDiagnostics", KEY + "B-1", diag("B-1", odd_even_sigma=7.0))
    got = a_plus.ranking(store, "tess-4", "b1", "abcdefabcdef", RULE, "r")
    assert got["order"] == ["A-1", "B-1"] and got["suspicious"] == 1
    assert got["unmeasured"] == {"odd_even_sigma": 1, "crowdsap": 0, "depth_ppm": 0}


def test_the_command_records_the_rule_and_a_changed_rule_conflicts(tmp_path):
    store = RecordStore(tmp_path / "records")
    store.put("PoolScore", KEY + "A-1", score("A-1", 10))
    store.put("PoolDiagnostics", KEY + "A-1", diag("A-1"))
    f = tmp_path / "r.toml"
    f.write_text('name = "x"\norder = "sde"\n[limits]\ncrowdsap_min = 0.7\n')
    args = (tmp_path, "tess-4", "b1", "abcdefabcdef", f)
    assert a_plus.cmd_rank_a_plus(*args) == 0 == a_plus.cmd_rank_a_plus(*args)
    f.write_text('name = "x"\norder = "sde"\n[limits]\ncrowdsap_min = 0.8\n')
    with pytest.raises(DigestConflict):
        a_plus.cmd_rank_a_plus(*args)


@pytest.mark.parametrize("bad", [{"name": "x", "order": "depth"}, {"name": "x", "order": "sde", "limits": {"sde": 1}},
                                 {"name": "x", "order": "sde", "limits": {"crowdsap_min": "0.7"}}])
def test_a_wrong_rule_is_refused(bad):
    with pytest.raises(ValueError):
        a_plus.check_rule(bad)


def test_the_pool_score_keeps_its_fields():
    """An older dossier set renders again without a DigestConflict only if PoolScore holds these four fields."""
    src = (Path(__file__).parents[1] / "src/transitsieve/blinding/run.py").read_text()
    assert 'store.put("PoolScore", key, {"pid": spid, "method": sha, "sde": sig["sde"], "snr": sig.get("snr")})' in src
    sig = {"method": "m", "odd_even_sigma": 1.0, "secondary_sigma": None, "centroid": {"significance_sigma": 2.0},
           "crowdsap": 0.9, "depth_ppm": 5.0}
    assert set(a_plus.FIELDS) <= set(diagnostics_of("A-1", sig))


def test_the_sign_flip_test_equals_the_full_list():
    rng = random.Random(1)
    for _ in range(200):
        d = [rng.randint(-4, 5) for _ in range(rng.randint(1, 9))]
        full = [sum(s * x for s, x in zip(signs, d)) >= sum(d) for signs in itertools.product((1, -1), repeat=len(d))]
        assert decide.sign_flip_p(d) == decide.Fraction(sum(full), len(full))
    assert decide.sign_flip_p([1] * 50) == decide.Fraction(1, 2**50)
    assert decide.sign_flip_p([0] * 50) == 1


def test_the_four_conclusions_and_unequal_pools():
    assert decide.conclusion(True, 1.0, 2) == "worthwhile gain" and decide.conclusion(True, 0.7, 2) == "small gain"
    assert decide.conclusion(False, 0.1, 0.9) == "no worthwhile gain" and decide.conclusion(False, 0.5, 1.0) == "undecided"
    pool = [f"s{i}" for i in range(30)]
    pos = {f"s{i}" for i in range(15, 30)}
    got = decide.decide([pool[::-1]] * 6, [pool] * 6, [pos] * 6)
    assert got["d"] == [10] * 6 and got["p"] == 1 / 64 and got["conclusion"] == "worthwhile gain"
    with pytest.raises(ValueError, match="same signals"):
        decide.decide([pool[:-1]], [pool], [set()])


def test_a_dip_without_a_centroid_error_is_not_on_target():
    row = {"outcome": "reproduced on target", "centroid_sigma": None}
    assert withheld.outcome(row) == "centroid unavailable"
    assert withheld.outcome(row | {"centroid_sigma": 0.5}) == "reproduced on target"
    assert withheld.outcome({"outcome": "insufficient coverage", "centroid_sigma": None}) == "insufficient coverage"


def test_the_frozen_rule_is_the_one_that_was_chosen():
    import hashlib
    import json

    root = Path(__file__).parents[1]
    rule, sha = a_plus.load_rule(root / "config/a-plus-1.toml")
    chosen = json.loads((root / "results/phase5-a-plus-choice-2026-12-26.json").read_text())["chosen"]
    assert (rule["order"], rule["limits"]) == (chosen["order"], chosen["limits"])
    plan = (root / "docs/phase5-plan-simplified-2026-12-26.md").read_text()
    assert sha == hashlib.sha256((root / "config/a-plus-1.toml").read_bytes()).hexdigest() and sha in plan


def test_the_cap_counts_every_phase5_run_and_refuses_a_subscription(tmp_path):
    from transitsieve.phase5 import budget

    store = RecordStore(tmp_path)
    for i, (run, batch, usd) in enumerate((("p5-1", "p5-1", 60.0), ("p5dev-1-again", "p5dev-1", 47.0),
                                           ("t3dev-1", "t3dev-1", 500.0))):
        store.put("ArmBPlan", f"B/{run}", {"run": run, "batch": batch})
        store.put("ArmBCall", f"B/{run}/c{i}", {"run": f"B/{run}", "usd": usd})
    for i in (1, 2, 3):  # the drift checks are done: nothing is held back for them
        store.put("ArmBPlan", f"B/p5-drift-{i}", {"run": f"p5-drift-{i}", "batch": "p5dev-2"})
    assert budget.admit(store, batch="p5-2", run="B/p5-2", reserve_usd=3.0, subscription=False)["spent_usd"] == 107.0
    with pytest.raises(budget.BudgetStop, match="cap of Phase 5"):
        budget.admit(store, batch="p5-3", run="B/p5-3", reserve_usd=3.1, subscription=False)
    with pytest.raises(budget.BudgetStop, match="API key"):
        budget.admit(store, batch="p5-3", run="B/p5-3", reserve_usd=0.0, subscription=True)
    fresh = RecordStore(tmp_path / "fresh")
    assert budget.admit(fresh, batch="p5-1", run="B/p5-1", reserve_usd=4.0, subscription=False)["reserve_usd"] == 16.0
    assert budget.admit(fresh, batch="p5dev-2", run="B/p5-drift-1", reserve_usd=4.0, subscription=False)["reserve_usd"] == 4.0
    assert budget.is_phase5("p5dev-2") and not budget.is_phase5("p5-0") and not budget.is_phase5("tess-4-e1")


def test_a_rehearsal_batch_holds_whole_stars_once_and_enough_signals():
    import numpy as np

    from transitsieve.phase5 import dev

    pools = {"inj": list(range(300)), "field": list(range(1000, 1600)), "eb": list(range(2000, 2050)),
             "toi": list(range(3000, 3050))}
    signals = {t: t % 2 for p in pools.values() for t in p}
    stars = dev.draw_batch(np.random.default_rng(1), pools, signals)
    assert stars == dev.draw_batch(np.random.default_rng(1), pools, signals) and len(set(stars)) == len(stars)
    assert sum(signals[t] for t in stars) == 140 and any(signals[t] == 0 for t in stars)
    with pytest.raises(ValueError, match="run out"):
        dev.draw_batch(np.random.default_rng(1), pools | {"field": [1000]}, signals)
