"""T9: the Phase 2 draw and decision, on made-up counts and rankings (no sealed data)."""

from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path

import pytest

from transitsieve.phase2.decide import decide, mcnemar_p, outcome, permutation_p
from transitsieve.phase2.draw import BATCHES, SPARE, draw, draw_replacement, run
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

REPO = Path(__file__).resolve().parents[1]


def _power_script():
    spec = importlib.util.spec_from_file_location("power_phase2", REPO / "scripts" / "power_phase2.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_tests_are_the_ones_the_power_analysis_simulated():
    import numpy as np
    ps = _power_script()
    for b in range(0, 15):
        for c in range(0, 15):
            assert mcnemar_p(b, c) == ps.mcnemar_p(b, c)
    rng = np.random.default_rng(1)
    for _ in range(50):
        d = rng.integers(-4, 6, size=8)
        assert permutation_p(list(map(int, d))) == pytest.approx(ps.permutation_p(d.astype(float)))
    assert permutation_p([1] * 8) == 1 / 256 and mcnemar_p(0, 0) == 1.0 and mcnemar_p(5, 0) == 1 / 32


def counts(n_stars=560, seed=3):
    import numpy as np
    rng = np.random.default_rng(seed)
    return {100000 + i: int(k) for i, k in enumerate(rng.choice([1, 1, 2, 2, 3, 5], size=n_stars))}


def test_the_draw_is_by_star_whole_repeatable_and_leaves_the_rest_to_the_spare():
    c = counts()
    one, two = draw(c, 1933679765075077685), draw(dict(reversed(list(c.items()))), 1933679765075077685)
    assert one == two and list(one) == BATCHES + [SPARE]
    seen = [s for stars in one.values() for s in stars]
    assert sorted(seen) == sorted(c) and len(seen) == len(set(seen))
    for name in BATCHES:
        n = sum(c[s] for s in one[name])
        assert n >= 140 and n - c[one[name][-1]] < 140  # stops at the first star that reaches 140
    assert draw(c, 1) != one
    with pytest.raises(ValueError, match="run out"):
        draw({s: 1 for s in range(500)}, 7)


def test_the_draw_is_refused_without_the_recorded_preregistration(tmp_path):
    cache = tmp_path / "cache"
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    pre = tmp_path / "pre.md"
    pre.write_text("the preregistration\n")
    cfg = tmp_path / "sample.toml"
    cfg.write_text("master_seed = 5\n")
    with pytest.raises(PermissionError, match="not recorded"):
        run(cache, pre, sample_config=cfg)
    store.put("Preregistration", "phase2", {"sha256": "0" * 64})
    with pytest.raises(PermissionError, match="not the recorded"):
        run(cache, pre, sample_config=cfg)

    store2 = RecordStore(tmp_path / "c2" / "records")
    sealed2 = SealedLedger(tmp_path / "c2" / "sealed")
    store2.put("Preregistration", "phase2", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    for i, (kic, n) in enumerate(counts(600).items()):
        sealed2.put("SplitAssignment", f"phase1/{kic}", {"split": "sealed" if i % 4 else "development"})
        for j in range(n):
            store2.put("Signal", f"kepler-5/{kic}/dr25/{j}", {"sde": 9.0})
        store2.put("Signal", f"kepler-5/{kic}/inv/0", {"sde": 9.0})  # a control: never counted
    out = run(tmp_path / "c2", pre, sample_config=cfg, min_signals=60)
    assert set(out["batches"]) == set(BATCHES) | {SPARE} and all(out["batches"][b]["signals"] >= 60 for b in BATCHES)
    assert "stars\": [" not in str(store2.get("Phase2Draw", "phase2").payload)  # counts only in public
    assert len(list(sealed2.records("Phase2Batch"))) == 9
    with pytest.raises(PermissionError, match="drawn already"):
        run(tmp_path / "c2", pre, sample_config=cfg, min_signals=60)


def test_the_decision_and_its_gates():
    sig = [f"S{i}" for i in range(40)]
    pos = set(sig[:10]) | {"S25", "S26", "S27"}
    a = sig  # A has positives 0-9 in its top 20; 25-27 outside
    b = sig[:9] + ["S25", "S26", "S27"] + sig[9:25] + sig[28:]  # B lifts 25-27 and keeps 0-8; S9 at rank 13 stays
    assert sorted(b) == sorted(a)
    one = decide([b] * 8, [a] * 8, [pos] * 8)
    assert one["b"] == 24 and one["c"] == 0 and one["d"] == [3] * 8 and one["passed"]
    assert outcome(one, decide([a] * 8, [b] * 8, [pos] * 8)) == "adopt B"
    small = decide([b] * 2 + [a] * 6, [a] * 8, [pos] * 8)
    assert small["net_gain"] == 6 and not small["gates"]["net_gain"] and not small["passed"]
    assert outcome(small, None) == "keep A"
    loss = decide([b] * 7 + [sig[20:] + sig[:20]], [a] * 8, [pos] * 8)
    assert loss["d"] == [3] * 7 + [3 - 10]  # its top 20 holds S25-27, A's the ten S0-9
    assert not loss["gates"]["no_batch_loss"] and not loss["passed"]
    with pytest.raises(ValueError, match="same signals"):
        decide([sig[:-1] + ["X"]], [sig], [pos])


def test_the_replacement_is_one_batch_from_its_own_stream():
    c = counts(120)
    rep = draw_replacement(c, 1933679765075077685)
    n = sum(c[s] for s in rep)
    assert n >= 140 and n - c[rep[-1]] < 140 and len(set(rep)) == len(rep)
    assert rep == draw_replacement(c, 1933679765075077685)
    assert rep != draw(c, 1933679765075077685, names=["p2-r1"])["p2-r1"]  # another stream than the batches'


def test_the_budget_knows_the_drawn_batches():
    from transitsieve.phase2 import budget, draw as d
    assert budget.PHASE2_BATCHES == set(d.BATCHES) | {d.REPLACEMENT}


def test_the_rate_is_frozen_once(tmp_path):
    from transitsieve.phase2 import budget
    from transitsieve.records.store import DigestConflict
    store = RecordStore(tmp_path)
    assert budget.set_rate(store, 1.0412, "2026-12-18") == "written"
    assert budget.set_rate(store, 1.0412, "2026-12-18") == "exists"
    with pytest.raises(DigestConflict):
        budget.set_rate(store, 1.05, "2026-12-19")
    assert budget.cap_usd(store) == pytest.approx(62.472)


def test_the_stars_of_a_drawn_batch_for_its_dossiers(tmp_path):
    from transitsieve.phase2.draw import batch_stars
    with pytest.raises(ValueError):
        batch_stars(tmp_path, "dev-k5")
    with pytest.raises(PermissionError):
        batch_stars(tmp_path, "p2-1")
    SealedLedger(tmp_path / "sealed").put("Phase2Batch", "phase2/p2-1", {"stars": [11, 7], "signals": 3})
    assert batch_stars(tmp_path, "p2-1") == {7, 11}


def _evaluation_world(tmp_path, gain=3):
    """Eight made-up batches of 30 signals on 30 stars each: in each, 6 INJ1 positives, 1 confirmed planet, 2 signals
    on KOI-free field stars (one taken by a binary, one not), the rest nothing. Arm A puts the positives low, arm B
    lifts `gain` of them into its top 20, arm C keeps B's order."""
    from transitsieve.phase2.draw import BATCHES
    store, sealed = RecordStore(tmp_path / "records"), SealedLedger(tmp_path / "sealed")
    sealed.put("EvaluationIndex", "kepler-5/phase1/sealed/3b2e054370fe", {"rows": []})
    letters = "BCDFGHJKLMNPRSTVWXZ"
    kic = 1000
    for j, batch in enumerate(BATCHES):
        order, pos = [], []
        for i in range(30):
            kic += 1
            pid = letters[j] + letters[i % 19] + letters[i // 19] + "BB"
            variant = "dr25" if i in (7, 8, 9) else "inj1"
            stratum = {7: "confirmed", 8: "field", 9: "field"}.get(i, "inj1")
            sealed.put("Pseudonym", f"{batch}/{pid}", {"kic": kic, "variant": variant, "batch": batch})
            store.put("Signal", f"kepler-5/{kic}/{variant}/1", {"sde": 10.0})
            sealed.put("SampleLabel", f"phase1/{kic}", {"stratum": stratum, "row": {}})
            sealed.put("SplitAssignment", f"phase1/{kic}", {"split": "sealed"})
            sealed.put("HostRows", f"phase1/{kic}", {"koi": [{"x": 1}] if i == 7 else []})
            row = None
            if i < 6:
                row = {"kind": "injected", "match": "strict", "train": "inj1 1"}
            elif i == 6:
                row = {"kind": "injected", "match": "alias-half", "train": "inj1 1"}  # not strict: no positive
            elif i == 7:
                row = {"kind": "catalogue", "match": "strict", "train": "koi"}
            elif i == 8:
                row = {"kind": "catalogue", "match": "alias-double", "train": "eb 1"}  # taken by a binary
            if row:
                sealed.put("EvaluationRow", f"kepler-5/phase1/sealed/3b2e054370fe/{kic}/{variant}/{row['train']}",
                           row | {"kic": kic, "variant": variant, "signal": 1})
            order.append(f"{pid}-1")
            if i < 6 or i == 7:
                pos.append(f"{pid}-1")
        a = [s for s in order if s not in pos] + pos  # positives last
        lifted = pos[:gain]
        b = lifted + [s for s in a if s not in lifted]
        for arm, key, o in (("A", f"A/kepler-5/{batch}/0f5b80c54dd3", a), ("B", f"B/kepler-5/{batch}/0f5b80c54dd3", b),
                            ("C", f"C/{batch}", b)):
            store.put("Ranking", key, {"order": o})
    return store, sealed


def test_the_phase2_evaluation_counts_and_decides_without_naming_a_star(tmp_path):
    import json as _json
    from transitsieve.phase2 import evaluate as ev
    store, sealed = _evaluation_world(tmp_path, gain=3)
    res = ev.evaluate(tmp_path, build_check=lambda c: None, replay=lambda c, b: None)
    assert [x["positives"] for x in res["batches"]] == [7] * 8
    assert [x["inj1"] for x in res["batches"]] == [6] * 8 and [x["unclassified"] for x in res["batches"]] == [1] * 8
    bva = res["decisions"]["B_vs_A"]
    assert bva["b"] == 24 and bva["c"] == 0 and bva["passed"] and res["outcome"] == "adopt B"
    assert not res["decisions"]["C_vs_B"]["passed"] and res["decisions"]["C_vs_B"]["net_gain"] == 0
    # the bounds: the unclassified signal of each batch counted as a positive (A puts it in its top 20)
    assert res["unclassified_as_positives"]["B_vs_A"]["batches"][0]["positives"] == 8
    text = _json.dumps(store.get("Phase2Result", f"phase2/{res['commit'][:12]}").payload)
    assert "BB-1" not in text and '"1001"' not in text and "1001" not in text.replace('"', " ").split()
    # again with the same rankings: the same result; with another ranking: refused, the labels are opened once
    assert ev.evaluate(tmp_path, build_check=lambda c: None, replay=lambda c, b: None) == res
    rec = store.get("Ranking", "A/kepler-5/p2-1/0f5b80c54dd3").payload["order"]
    store.put("Ranking", "C/p2-1/dev4", {"order": rec})
    with pytest.raises(ev.Refused, match="opened once"):
        ev.evaluate(tmp_path, build_check=lambda c: None, replay=lambda c, b: None)


def test_the_phase2_evaluation_refuses_an_unfrozen_batch_or_a_changed_build(tmp_path):
    from transitsieve.phase2 import evaluate as ev
    store, sealed = _evaluation_world(tmp_path)
    with pytest.raises(ev.Refused, match="not the last commit"):
        ev.evaluate(tmp_path, build_check=lambda c: "changed: x", replay=lambda c, b: None)
    (tmp_path / "records" / "Ranking.jsonl").write_text(
        "".join(l for l in (tmp_path / "records" / "Ranking.jsonl").read_text().splitlines(True) if "p2-8" not in l))
    with pytest.raises(ev.Refused, match="not all frozen"):
        ev.evaluate(tmp_path, build_check=lambda c: None, replay=lambda c, b: None)
    assert sealed.get("Phase2Opening", "phase2") is None  # refused before the opening
    # a signal whose suffix is no signal of its curve: refused before the opening too
    (tmp_path / "records" / "Ranking.jsonl").unlink()
    store2, _ = _evaluation_world(tmp_path / "w2")
    (tmp_path / "w2" / "records" / "Signal.jsonl").write_text(
        "".join(l for l in (tmp_path / "w2" / "records" / "Signal.jsonl").read_text().splitlines(True)[1:]))
    with pytest.raises(ev.Refused, match="no Signal record"):
        ev.evaluate(tmp_path / "w2", build_check=lambda c: None, replay=lambda c, b: None)
    assert SealedLedger(tmp_path / "w2" / "sealed").get("Phase2Opening", "phase2") is None
