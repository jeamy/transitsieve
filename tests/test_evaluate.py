"""The evaluator (implementation plan T6): strict matching, aliases, one-to-one assignment, reference trains,
eligibility without the search, the intervals and the guard of the sealed group."""

import hashlib
import multiprocessing
import subprocess
from pathlib import Path

import numpy as np
import pytest

from transitsieve.evaluate import eligibility, intervals
from transitsieve.evaluate.match import Sig, Train, assign, judge
from transitsieve.evaluate.references import trains_of
from transitsieve.evaluate import run
from transitsieve.evaluate.run import (Refused, build_differs, claim_opening, dr25_reference, guard, loss_stage,
                                         preregistered_evaluator, splits_of)
from transitsieve.records import RecordStore
from transitsieve.records.sealed import SealedLedger

SPAN = (131.5, 1590.9)  # a Kepler span of Q1 to Q17


def sig(period, t0, dur_h=3.0, index=1):
    return Sig(index, period, t0, dur_h / 24, 1, 20.0)


def test_a_period_error_the_loose_check_accepts_fails_at_the_far_end_of_the_span():
    t = Train("inj1 1", "injected", 10.0, 135.0, 3.0 / 24)
    assert judge(sig(10.0, 135.0), t, *SPAN)[0] == "strict"
    off = sig(10.002, 135.0)  # 0.02 % in period, on the first transit: t2-recovery's rule takes it
    assert abs(off.period / t.period - 1) <= 0.005
    assert judge(off, t, *SPAN) is None  # 145 transits later it is 0.29 d off, half the duration is 0.0625 d
    assert judge(sig(10.0, 135.0 + 1.4 / 24), t, *SPAN)[0] == "strict"  # 1.4 h off everywhere, under 1.5 h
    assert judge(sig(10.0, 135.0 + 1.6 / 24), t, *SPAN) is None


def test_half_and_double_period_matches_are_aliases_not_strict():
    t = Train("inj1 1", "injected", 20.0, 140.0, 4.0 / 24)
    assert judge(sig(10.0, 140.0), t, *SPAN)[0] == "alias-half"
    assert judge(sig(40.0, 160.0), t, *SPAN)[0] == "alias-double"
    assert judge(sig(10.0, 145.0), t, *SPAN) is None  # half the period, but between the transits only


def test_assignment_is_one_to_one_and_prefers_strict():
    a = Train("inj1 1", "injected", 20.0, 140.0, 4.0 / 24)
    b = Train("koi K1.01 confirmed", "host", 10.0, 140.0, 4.0 / 24)  # every transit of a is one of b's
    one = sig(10.0, 140.0, index=1)
    out = assign([a, b], [one], *SPAN)
    assert out["koi K1.01 confirmed"] == {"kind": "strict", "signal": 1, "offset_hours": pytest.approx(0, abs=1e-6)}
    assert out["inj1 1"]["kind"] is None  # the one signal serves the real planet it matches strictly
    out = assign([a, b], [one, sig(20.0, 140.0, index=2)], *SPAN)
    assert out["inj1 1"]["signal"] == 2 and out["koi K1.01 confirmed"]["signal"] == 1


def test_reference_trains_label_the_hosts_real_signals_apart_and_group_inj3():
    rows = {"koi": [{"kepoi_name": "K00001.01", "koi_disposition": "CONFIRMED", "koi_period": 5.0,
                     "koi_time0bk": 132.0, "koi_duration": 2.4}],
            "eb": [{"period": 3.0, "bjd0": 54985.0}],
            "inj1": [{"i_period": 30.0, "i_epoch": 140.0, "i_dur": 6.0, "i_depth": 500.0}],
            "inj3": [{"i_period": 50.0, "i_epoch": 150.0, "i_dur": 5.0}, {"i_period": 50.0, "i_epoch": 175.0, "i_dur": 5.0}]}
    dr25 = trains_of(rows, "dr25")
    assert [t.kind for t in dr25] == ["catalogue", "catalogue"]
    assert dr25[1].epoch == pytest.approx(54985.0 - 54833.0)
    inj1 = trains_of(rows, "inj1")
    assert [(t.kind, t.name) for t in inj1] == [("injected", "inj1 1"), ("host", "koi K00001.01 confirmed"),
                                                ("host", "eb 1")]
    inj3 = [t for t in trains_of(rows, "inj3") if t.kind == "injected"]
    assert len(inj3) == 2 and len({t.group for t in inj3}) == 1
    assert trains_of(rows, "inv") == []


def test_a_binary_entry_of_a_kois_eclipses_joins_the_kois_train():
    koi = {"kepoi_name": "K06975.01", "koi_disposition": "FALSE POSITIVE", "koi_period": 53.647084859,
           "koi_time0bk": 152.97204, "koi_duration": 19.95}
    for eb, joined in (({"period": 53.6470815, "bjd0": 54985.97140}, True),  # 8129189's pair
                       ({"period": 107.29417, "bjd0": 54985.97140 + 53.647}, True),  # twice the period
                       ({"period": 53.6470815, "bjd0": 54985.97140 + 26.8}, False)):  # the secondary eclipse
        trains = trains_of({"koi": [koi], "eb": [eb]}, "dr25")
        assert (trains[1].group == trains[0].name) is joined
        s = Sig(1, 53.647084859, 152.97204, 0.8, 1, 30.0)
        out = assign(trains, [s], *SPAN)
        assert out["koi K06975.01 false positive"]["kind"] == "strict"
        assert ("eb 1" in out) is not joined


def _white(depth_ppm=400.0, sigma_ppm=1000.0, period=20.0, epoch=140.0, dur_h=6.0, seed=1):
    rng = np.random.default_rng(seed)
    t = np.arange(SPAN[0], SPAN[1], 0.0204)
    y = 1 + rng.normal(0, sigma_ppm * 1e-6, len(t))
    inside = np.abs((t - epoch + 0.5 * period) % period - 0.5 * period) < 0.5 * dur_h / 24
    y[inside] -= depth_ppm * 1e-6
    return t, y, Train("inj1 1", "injected", period, epoch, dur_h / 24)


def test_expected_snr_follows_white_noise_and_counts_only_observed_events():
    t, y, train = _white()
    e = eligibility.assess(t, t, y, train, 400.0, [train])
    n_in = e["in_transit_cadences"]
    analytic = 400.0 / 1000.0 * np.sqrt(n_in)
    assert e["expected_snr"] == pytest.approx(analytic, rel=0.15)
    assert e["events"] == 73 and e["eligible"]
    # unbiased within its scatter: over 40 seeds 397 +- 37 ppm, the standard error 1000/sqrt(N_in) = 33 ppm
    assert abs(e["measured_depth_ppm"] - 400.0) < 3 * 1000.0 / np.sqrt(n_in)
    keep = (t < 165.0) | (t > 1585.0)  # quality cuts leave two of the transits
    e = eligibility.assess(t[keep], t[keep], y[keep], train, 400.0, [train])
    assert e["events"] == 2 and not e["eligible"]


def test_an_unphysical_reference_is_not_eligible():
    for dur_h, dor, ror, ok in ((29.9, None, None, True), (30.1, None, None, False), (10.0, 1.05, 0.03, True),
                                (10.0, 1.02, 0.03, False), (10.0, 0.69, 0.01, False)):
        t, y, train = _white(depth_ppm=2000.0, period=40.0, dur_h=dur_h)
        e = eligibility.assess(t, t, y, train, 2000.0, [train], dor, ror)
        assert e["events"] >= 3 and e["expected_snr"] >= 10 and e["eligible"] is ok


def test_the_dr25_reference_is_given_unfiltered_on_physical_references_and_on_the_same_trains():
    good = {"Expected_MES": 20, "N_Transit": 10, "i_period": 30.0, "i_dur": 6.0, "i_dor": 40.0, "i_ror": 0.02,
            "Recovered": 1}
    long = good | {"i_dur": 73.5, "i_dor": 2.8, "Recovered": 0}
    inside = good | {"i_dor": 0.7, "Recovered": 0}
    rows = [{"kind": "injected", "variant": "inj1", "eligible": True, "nasa_recovered": 1}]
    d = dr25_reference({1: {"inj1": [good]}, 2: {"inj1": [long]}, 3: {"inj1": [inside]}},
                       [(1, "inj1"), (2, "inj1"), (3, "inj1"), (1, "dr25")], rows)
    assert (d["unfiltered"]["eligible"], d["unfiltered"]["recovered"]) == (3, 1)
    assert (d["physical"]["eligible"], d["physical"]["recovered"]) == (1, 1)
    assert (d["same_trains"]["eligible"], d["same_trains"]["recovered"]) == (1, 1)


def test_red_noise_lowers_the_expected_snr():
    t, y, train = _white(sigma_ppm=300.0)
    white = eligibility.assess(t, t, y, train, 400.0, [train])["expected_snr"]
    red = y + 300e-6 * np.sin(2 * np.pi * t / 0.7)  # a correlated signal on the transit's timescale
    assert eligibility.assess(t, t, red, train, 400.0, [train])["expected_snr"] < 0.8 * white


def test_losses_are_named_by_stage():
    assert loss_stage("alias-half", {}, 500.0) == "alias"
    assert loss_stage(None, {"measured_depth_ppm": 100.0}, 500.0) == "preprocessing"
    assert loss_stage(None, {"measured_depth_ppm": 450.0}, 500.0) == "search"


def test_intervals_match_published_values():
    assert intervals.clopper_pearson(0, 10) == pytest.approx((0.0, 0.30850), abs=1e-4)
    assert intervals.clopper_pearson(10, 10) == pytest.approx((0.69150, 1.0), abs=1e-4)
    assert intervals.clopper_pearson(5, 10) == pytest.approx((0.18709, 0.81291), abs=1e-4)
    assert intervals.wilson(5, 10) == pytest.approx((0.23659, 0.76341), abs=1e-4)
    with pytest.raises(ValueError):
        intervals.wilson(3, 2)


def test_the_sealed_group_is_refused_without_review_assent_and_preregistration(tmp_path):
    store = RecordStore(tmp_path / "records")
    sealed = SealedLedger(tmp_path / "sealed")
    store.put("SplitAssignment", "1", {"split": "development"})  # the 40-star test's public record
    for k, v in ((2, "sealed"), (3, "threshold"), (4, "reserve")):
        sealed.put("SplitAssignment", f"phase1/{k}", {"split": v})
    splits = splits_of(store, sealed, "phase1", [1, 2, 3, 4, 5])
    assert splits == {1: "development", 2: "sealed", 3: "threshold", 4: "reserve", 5: "unassigned"}
    guard(store, "kepler-9", "a" * 64, {1: "development"}, False, None)  # development only: no guard
    guard(store, "kepler-9", "a" * 64, {3: "threshold"}, False, None, "threshold")  # chosen by itself: no assent
    for chosen, part in ((None, {3: "threshold"}), ("threshold", {3: "threshold", 2: "sealed"}),
                         ("reserve", {4: "reserve"}), (None, {5: "unassigned"})):
        with pytest.raises(Refused, match="needs --open"):
            guard(store, "kepler-9", "a" * 64, part, False, None, chosen)
    with pytest.raises(Refused, match="no review assent"):
        guard(store, "kepler-9", "a" * 64, {2: "sealed"}, True, None)
    store.put("ReviewAssent", "kepler-9", {"method": "b" * 64, "commit": "abc"})
    with pytest.raises(Refused, match="no review assent"):  # assent for another method file
        guard(store, "kepler-9", "a" * 64, {2: "sealed"}, True, None)
    store2 = RecordStore(tmp_path / "records2")
    store2.put("ReviewAssent", "kepler-9", {"method": "a" * 64, "commit": "abc"})
    same = {"build": lambda commit: None, "evaluator": "0123456789ab"}
    pre = tmp_path / "pre.md"
    pre.write_text(PREREG.format(ev="0123456789ab"))
    with pytest.raises(Refused, match="preregistration"):
        guard(store2, "kepler-9", "a" * 64, {2: "sealed"}, True, pre, **same)
    store2.put("Preregistration", "kepler-9", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    assert guard(store2, "kepler-9", "a" * 64, {2: "sealed", 1: "development"}, True, pre, **same) == ["sealed"]
    pre.write_text(PREREG.format(ev="0123456789ab") + "changed\n")
    with pytest.raises(Refused, match="preregistration"):
        guard(store2, "kepler-9", "a" * 64, {2: "sealed"}, True, pre, **same)


PREREG = "# Preregistration\n\n| | |\n|---|---|\n| Evaluator digest | `{ev}` (SHA-256 over evaluate/*.py) |\n"


def _opened(tmp_path, ev_in_file="0123456789ab"):
    store = RecordStore(tmp_path / "records")
    store.put("ReviewAssent", "kepler-9", {"method": "a" * 64, "commit": "abc"})
    pre = tmp_path / "pre.md"
    pre.write_text(PREREG.format(ev=ev_in_file))
    store.put("Preregistration", "kepler-9", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    return store, pre


def test_the_assent_binds_the_running_build(tmp_path):
    """Review item 1: an assent for another commit does not open the sealed group."""
    store, pre = _opened(tmp_path)
    seen = []
    with pytest.raises(Refused, match="not the reviewed commit: changed since abc"):
        guard(store, "kepler-9", "a" * 64, {2: "sealed"}, True, pre, evaluator="0123456789ab",
              build=lambda commit: seen.append(commit) or f"changed since {commit}: src/transitsieve/x.py")
    assert seen == ["abc"]
    store.put("ReviewAssent", "kepler-8", {"method": "a" * 64, "commit": ""})
    with pytest.raises(Refused, match="no review assent"):  # an assent without a commit
        guard(store, "kepler-8", "a" * 64, {2: "sealed"}, True, pre, evaluator="0123456789ab", build=lambda c: None)


def test_the_preregistration_fixes_the_evaluator(tmp_path):
    """Review item 2: a changed evaluator cannot open the split under a valid preregistration."""
    store, pre = _opened(tmp_path)
    with pytest.raises(Refused, match="fixes evaluator 0123456789ab, this evaluator is fedcba987654"):
        guard(store, "kepler-9", "a" * 64, {2: "sealed"}, True, pre, build=lambda c: None, evaluator="fedcba987654")
    store2, pre2 = _opened(tmp_path / "none", ev_in_file="not-a-digest")
    with pytest.raises(Refused, match="fixes evaluator none"):
        guard(store2, "kepler-9", "a" * 64, {2: "sealed"}, True, pre2, build=lambda c: None, evaluator="0123456789ab")
    assert preregistered_evaluator((Path(__file__).parents[1] / "preregistrations/phase1/2026-12-14.md")
                                   .read_text()) is not None


def test_a_sealed_split_is_opened_once(tmp_path):
    """Review item 3: the claim is keyed by the cohort alone; a second attempt, by any method, is refused."""
    sealed = SealedLedger(tmp_path / "sealed")
    claim_opening(sealed, "phase1", ["sealed"], {"method": "a" * 64, "evaluator": "0123456789ab", "commit": "abc"})
    with pytest.raises(Refused, match="opened already"):
        claim_opening(sealed, "phase1", ["sealed"], {"method": "a" * 64, "evaluator": "0123456789ab", "commit": "abc"})
    with pytest.raises(Refused, match="opened already"):  # another method version, another evaluator
        claim_opening(sealed, "phase1", ["sealed"], {"method": "b" * 64, "evaluator": "fedcba987654", "commit": "def"})
    claim_opening(sealed, "phase1", ["reserve"], {"method": "a" * 64})  # another cohort is its own claim
    claim_opening(sealed, "sample-40", ["sealed"], {"method": "a" * 64})
    held = sealed.get("SealedOpening", "phase1/sealed").payload
    assert (held["method"], held["commit"], held["split"]) == ("a" * 64, "abc", "sealed")


def _claim(root: str, q) -> None:
    try:
        claim_opening(SealedLedger(root), "phase1", ["sealed"], {"method": "a" * 64})
        q.put("won")
    except Refused:
        q.put("refused")


def test_concurrent_openings_let_exactly_one_through(tmp_path):
    ctx = multiprocessing.get_context("spawn")
    q = ctx.Queue()
    SealedLedger(tmp_path / "sealed")
    procs = [ctx.Process(target=_claim, args=(str(tmp_path / "sealed"), q)) for _ in range(6)]
    for p in procs:
        p.start()
    for p in procs:
        p.join(60)
    results = sorted(q.get(timeout=5) for _ in procs)
    assert results == ["refused"] * 5 + ["won"]


def _git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def test_build_differs_compares_the_checkout_with_the_commit(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    (repo / "src/transitsieve").mkdir(parents=True)
    (repo / "config").mkdir()
    (repo / "src/transitsieve/a.py").write_text("x = 1\n")
    (repo / "config/method-kepler-9.toml").write_text("name = 'kepler-9'\n")
    (repo / "README.md").write_text("readme\n")
    _git(repo, "init", "-q")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "reviewed")
    reviewed = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    monkeypatch.setattr(run, "REPO", repo)
    m = "config/method-kepler-9.toml"
    assert build_differs(reviewed, m) is None
    assert "not in this checkout" in build_differs("0" * 40, m)
    (repo / "README.md").write_text("a later readme\n")  # a document only: the build is the same
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "docs")
    assert build_differs(reviewed, m) is None
    (repo / "config/method-kepler-9.toml").write_text("name = 'kepler-9'\nchanged = 1\n")
    assert "config/method-kepler-9.toml" in build_differs(reviewed, m)
    _git(repo, "checkout", "-q", "--", "config")
    (repo / "src/transitsieve/a.py").write_text("x = 2\n")  # uncommitted
    assert "src/transitsieve/a.py" in build_differs(reviewed, m)
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "code")  # committed later
    assert "src/transitsieve/a.py" in build_differs(reviewed, m)
    _git(repo, "reset", "-q", "--hard", "HEAD~1")
    (repo / "src/transitsieve/new.py").write_text("y = 1\n")  # untracked code
    assert "untracked code" in build_differs(reviewed, m)


def test_global_assignment_preserves_both_strict_recoveries():
    trains = [Train("A", "catalogue", 10., 1., 0.2), Train("B", "catalogue", 10., 1.09, 0.2)]
    signals = [sig(10., 1., index=1), sig(10., 0.94, index=2)]
    for ts, ss in [(trains, signals), (trains[::-1], signals[::-1])]:
        result = assign(ts, ss, 0., 100.)
        assert [(result[g]["signal"], result[g]["kind"]) for g in "AB"] == [(2, "strict"), (1, "strict")]


def test_assignment_matches_exhaustive_small_graphs(monkeypatch):
    from itertools import product
    from transitsieve.evaluate import match
    rng = np.random.default_rng(42)
    trains = [Train(str(i), "catalogue", 10., 1., None) for i in range(4)]
    signals = [sig(10., 1., index=i) for i in range(1, 5)]
    for _ in range(35):
        edges = {(t.name, s.index): (str(rng.choice(["strict", "alias-half"])), int(rng.integers(3)))
                 for t in trains for s in signals if rng.random() < 0.6}
        monkeypatch.setattr(match, "judge", lambda s, t, *_: edges.get((t.name, s.index)))
        options = []
        for indices in product(range(5), repeat=4):
            pairs = [(str(i), j) for i, j in enumerate(indices) if j]
            if len(set(j for _, j in pairs)) != len(pairs) or any(p not in edges for p in pairs):
                continue
            strict = sum(edges[p][0] == "strict" for p in pairs)
            options.append((-strict, strict - len(pairs), sum(edges[p][1] for p in pairs), pairs))
        got = assign(trains[::-1], signals[::-1], 0., 100.)
        assert sorted((g, r["signal"]) for g, r in got.items() if r["kind"]) == min(options)[-1]
