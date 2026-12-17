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
