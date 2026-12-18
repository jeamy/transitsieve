"""The analysis worker (implementation plan T2): the golden test on a real quiet star with three injected transits,
the grid's phase condition, harmonic merging, and odd/even and secondary eclipse on a synthetic binary."""

import json
import os
from pathlib import Path

import numpy as np
import pytest

from transitsieve.analysis import search
from transitsieve.analysis.measure import measure
from transitsieve.analysis.read import COLUMNS, Series, keep_mask
from transitsieve.analysis.run import analyse_series, load_method

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"
METHOD, METHOD_SHA = load_method(ROOT / "config" / "method-kepler-1.toml")
# every method version keeps its golden output: a change for a new version must not alter an old one's records
GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4", "kepler-5"]
SUN = {"radius": 1.0, "mass": 1.0}
# period (d), depth (ppm), duration (h), epoch offset (d): each with at least three transits in the quarter
# depths well above this faint star's noise in one quarter (472 ppm a point): a 600 ppm transit at 8.53 d has SDE 3
INJECTED = [(3.7130, 1200.0, 2.5, 0.83), (8.5310, 1500.0, 3.5, 2.41), (21.1700, 1500.0, 5.0, 6.07)]


def series(arrays: dict, quarter: int, meta: dict) -> Series:
    keep, _, _ = keep_mask(arrays["SAP_QUALITY"], arrays["TIME"], arrays["PDCSAP_FLUX"], METHOD["read"]["quality_bitmask"])
    a = {c: np.asarray(arrays[c], float)[keep] for c in COLUMNS}
    return Series(a["TIME"], a["PDCSAP_FLUX"], a["PDCSAP_FLUX_ERR"], a["SAP_FLUX"], a["MOM_CENTR1"], a["MOM_CENTR1_ERR"],
                  a["MOM_CENTR2"], a["MOM_CENTR2_ERR"], np.full(int(keep.sum()), quarter, np.int16),
                  {quarter: {"crowdsap": meta["crowdsap"], "flfrcsap": meta["flfrcsap"]}}, [])


def trapezoid(t, period, t0, depth, duration, ingress=0.15):
    """A transit with linear ingress and egress (a fraction of the duration each), relative flux."""
    x = np.abs((t - t0 + 0.5 * period) % period - 0.5 * period)
    half, ramp = 0.5 * duration, ingress * duration
    dip = np.clip((half - x) / ramp, 0, 1)
    return 1 - depth * dip


def golden_series():
    arrays = dict(np.load(FIX / "golden-quiet.npz"))
    meta = json.loads((FIX / "golden-quiet.json").read_text())
    s = series(arrays, meta["quarter"], meta)
    start = s.time.min()
    for p, depth, dur, off in INJECTED:
        s.flux = s.flux * trapezoid(s.time, p, start + off, depth * 1e-6, dur / 24)
    return s, start


@pytest.fixture(scope="module", params=GOLDEN_METHODS)
def golden(request):
    method, _ = load_method(ROOT / "config" / f"method-{request.param}.toml")
    s, start = golden_series()
    return analyse_series(s, method, SUN), start, method


def test_golden_finds_the_three_injected_transits(golden):
    out, start, method = golden
    found = out["signals"]
    for p, depth, dur, off in INJECTED:
        match = [f for f in found if abs(f["period"] / p - 1) < 1e-3]
        assert match, f"{p} d not found among {[round(f['period'], 4) for f in found]}"
        f = match[0]
        assert abs(f["depth_ppm"] / depth - 1) < 0.3, (p, f["depth_ppm"])
        assert 0.5 < f["duration_hours"] / dur < 1.6, (p, f["duration_hours"])
        phase = (f["t0"] - (start + off) + 0.5 * p) % p - 0.5 * p
        assert abs(phase) < 0.5 * dur / 24, (p, phase)
        assert f["events"] >= 3 and f["sde"] >= method["search"]["sde_threshold"]
    assert out["passes"] <= method["search"]["k_max"]


def test_golden_output_is_frozen(golden):
    """The numbers themselves, to 6 significant digits; TRANSITSIEVE_WRITE_GOLDEN=1 writes them anew after a
    deliberate change of the method (a new method version)."""
    out, _, method = golden
    got = {"method": method["name"], "signals": [{k: float(f"{f[k]:.6g}") for k in ("period", "t0", "duration_hours", "depth_ppm", "sde")}
                                                 for f in out["signals"]], "passes": out["passes"], "periods": out["grid"]["periods"]}
    path = FIX / f"golden-expected-{method['name']}.json"
    if os.environ.get("TRANSITSIEVE_WRITE_GOLDEN") == "1":
        path.write_text(json.dumps(got, indent=2, sort_keys=True) + "\n")
    assert got == json.loads(path.read_text())


def test_the_grid_keeps_every_transit_in_its_box_and_every_duration_under_its_ceiling():
    span = 1459.0
    p = search.plan(METHOD, span, SUN)
    f = 1 / p.periods
    df = np.abs(np.diff(f))
    d_min = METHOD["grid"]["duration_min_hours"] / 24
    # df <= D_min / (OS * P * T) at the step's start (the larger frequency, the shorter period)
    limit = d_min * np.maximum(f[:-1], f[1:]) / (METHOD["grid"]["oversampling"] * span)
    assert np.all(df <= limit * (1 + 1e-9))
    assert p.periods.min() >= 0.5 and p.periods.max() <= 100.0 + 1e-9
    ceil = search.ceiling_days(p.periods, METHOD, SUN)
    for a, b, k in p.blocks:
        assert p.durations[k - 1] <= ceil[a] * (1 + 1e-9) or k == 1
        assert p.durations[k - 1] < p.periods[a]
    assert p.d_max * 24 > 15  # 2 * D_circ at 100 d for the Sun: no 15 h cap
    no_star = search.plan(METHOD, span, None)
    assert abs(no_star.d_max * 24 - 15) < 1e-9


def test_aliases_sharing_epochs_are_merged_into_the_stronger_signal():
    C = search.Candidate
    strong = C(10.0, 5.0, 0.2, 1e-3, 100, 30.0, 1)
    half = C(5.0, 5.0 + 0.01, 0.2, 5e-4, 50, 12.0, 2)          # P/2 on the same transits
    double = C(20.0, 15.0 - 0.02, 0.2, 5e-4, 40, 9.0, 3)       # 2P, its epoch on a transit of P
    other = C(7.3, 1.0, 0.1, 3e-4, 20, 8.0, 4)                  # unrelated
    shifted = C(20.0, 10.0 + 5.0, 0.2, 5e-4, 40, 8.5, 5)        # 2P but half a period off: not an alias of P ... see below
    out = search.merge_aliases([strong, half, double, other], METHOD)
    assert [c.period for c in out] == [10.0, 7.3]
    assert sorted(a["ratio"] for a in out[0].aliases) == [0.5, 2.0]
    off = C(20.0, 10.0, 0.2, 5e-4, 40, 9.0, 3)                  # 2P whose transits fall between P's: not merged
    off.t0 = 5.0 + 5.0 + 2.5                                     # 2.5 d from any transit of P
    assert len(search.merge_aliases([strong, off], METHOD)) == 2
    del shifted


def eb_series(seed=1):
    """A detached binary: P = 4 d, primary 5000 ppm, secondary 3000 ppm at phase 0.5, both 4 h, white noise."""
    rng = np.random.default_rng(seed)
    t = np.arange(0.0, 180.0, 0.0204336)
    flux = trapezoid(t, 4.0, 1.0, 5e-3, 4 / 24) * trapezoid(t, 4.0, 3.0, 3e-3, 4 / 24) + rng.normal(0, 2e-4, len(t))
    n = len(t)
    c = np.zeros(n)
    return Series(t, flux, np.full(n, 2e-4), flux, c + rng.normal(0, 1e-3, n), np.full(n, 1e-3), c + rng.normal(0, 1e-3, n),
                  np.full(n, 1e-3), np.full(n, 5, np.int16), {5: {"crowdsap": 1.0, "flfrcsap": 0.9}}, [])


def test_a_binary_at_half_its_period_shows_unequal_odd_and_even_depths():
    s = eb_series()
    m = measure(s, s.flux, search.Candidate(2.0, 1.0, 4 / 24, 4e-3, 0, 20, 1), [], METHOD)
    assert m["odd_even_sigma"] > 10  # primary and secondary alternate as odd and even
    assert abs(m["odd_ppm"] - m["even_ppm"]) > 1500


def test_a_binary_at_its_period_shows_a_secondary_eclipse_and_equal_odd_and_even():
    s = eb_series()
    m = measure(s, s.flux, search.Candidate(4.0, 1.0, 4 / 24, 5e-3, 0, 20, 1), [], METHOD)
    assert m["secondary_sigma"] > 10 and abs(m["secondary_ppm"] - 3000) < 600
    # both are primaries: equal to 5% (at the alias they differ by 40%; at this SNR the depth error is ~15 ppm, so the odd and even cadence sampling
    # alone gives a few sigma; the sigma is reported, the dossier shows both depths)
    assert abs(m["odd_ppm"] - m["even_ppm"]) < 0.05 * m["depth_ppm"]
    assert m["centroid"]["significance_sigma"] is not None and m["centroid"]["significance_sigma"] < 4


def test_the_passes_end_when_the_masks_took_every_cadence(monkeypatch):
    """KIC 10286253 in the first 40-star run: four long candidates at 2.24 d masked the whole series."""
    p = search.plan(METHOD, 1459.0, SUN)
    calls = []

    def fake(t, y, dy, plan, objective, oversample=10, *, backend="cpu"):
        calls.append(len(t))
        n = len(plan.periods)
        power = np.ones(n)
        power[np.argmin(abs(plan.periods - 2.0))] = 1e3
        return search.Spectrum(power, np.full(n, 1.0), np.full(n, 0.0), np.full(n, 1e-3))  # a mask of 2 d at 2 d

    monkeypatch.setattr(search, "spectrum", fake)
    t = np.linspace(0, 1459, 2000)
    found, passes = search.sieve(t, np.ones_like(t), None, p, METHOD)
    assert calls == [2000] and passes == 1 and len(found) == 1


def test_a_secondary_without_cadences_is_null_not_infinite():
    """KIC 10921183 inj2 in the first 40-star run: no cadence at phase 0.5, so astropy's error is infinite."""
    s = eb_series()
    near = np.abs((s.time - 1.0 + 2.0) % 4.0 - 2.0) < 0.5  # only the cadences around the primaries
    s = s.select(near)
    m = measure(s, s.flux, search.Candidate(4.0, 1.0, 4 / 24, 5e-3, 0, 20, 1), [], METHOD)
    assert m["secondary_err_ppm"] is None and m["secondary_sigma"] is None
    assert m["depth_ppm"] is not None and 4000 < m["depth_ppm"] < 5000  # a box over the trapezoid: ~0.85 of 5000
    json.dumps(m, allow_nan=False)


def test_a_signal_inside_a_later_signals_mask_is_measured_as_the_sieve_saw_it():
    """KIC 6761307 under kepler-2: a later, wider signal at half the period covers every transit of an earlier one."""
    s = eb_series()
    first = search.Candidate(4.0, 1.0, 4 / 24, 5e-3, 0, 20, 1)
    later = search.Candidate(2.0, 1.0, 8 / 24, 2e-3, 0, 9, 2)
    m = measure(s, s.flux, first, [later], METHOD)
    assert m["masked_by_later"] is True and m["events"] > 0 and 4000 < m["depth_ppm"] < 5000
    assert "masked_by_later" not in measure(s, s.flux, later, [first], METHOD)


def test_a_repeat_at_a_found_period_is_masked_and_kept_as_its_alias(monkeypatch):
    """kepler-1: a systematic whose period wanders is found again at nearly its period; that pass fills no K_max slot."""
    p = search.plan(METHOD, 1459.0, SUN)
    peaks = iter([13.0313, 13.0381, 0.8499, None])  # the third pass finds the planet, the fourth nothing

    def fake(t, y, dy, plan, objective, oversample=10, *, backend="cpu"):
        target = next(peaks)
        power = np.ones(len(plan.periods))
        if target is not None:
            power[np.argmin(abs(plan.periods - target))] = 1e3
        n = len(plan.periods)
        return search.Spectrum(power, np.full(n, 0.1), np.full(n, 1.0), np.full(n, 1e-4))

    monkeypatch.setattr(search, "spectrum", fake)
    t = np.linspace(0, 1459, 2000)
    found, passes = search.sieve(t, np.ones_like(t), None, p, METHOD)
    assert [round(c.period, 2) for c in found] == [13.03, 0.85] and passes == 4
    assert found[0].aliases[0]["repeat"] and found[0].aliases[0]["ratio"] == 1.0


def test_the_normalized_spectrum_ranks_a_peak_above_a_rising_trend():
    """kepler-2: raw power rising towards long periods outranked the planet anchor; normalized, the peak wins."""
    rng = np.random.default_rng(3)
    n = 200_000
    power = np.linspace(1.0, 10.0, n) * (1 + 0.1 * rng.standard_normal(n))  # noise grows with the trend
    power[50_000] += 3.0  # small against the trend's end, large against its neighbourhood
    assert int(np.argmax(power)) != 50_000
    z = search.normalized(power, 10_000, 0.5)
    assert int(np.argmax(z)) == 50_000 and search.sde(z, 50_000) > 7  # 3 against a local spread of ~0.33


def test_variability_is_removed_and_a_transit_stays():
    """kepler-2: a 0.9 d sinusoid whose amplitude and phase change per quarter goes; a 10 d box transit stays."""
    from transitsieve.analysis import variability
    method2, _ = load_method(ROOT / "config" / "method-kepler-2.toml")
    rng = np.random.default_rng(4)
    t = np.arange(0.0, 360.0, 0.0204336)
    quarter = (t // 90).astype(np.int16) + 1
    amp = np.array([0, 300, 200, 350, 250])[quarter] * 1e-6
    phase = np.array([0, 0.1, 1.3, 2.2, 0.7])[quarter]
    y = (1 + amp * np.sin(2 * np.pi * t / 0.9 + phase)) * trapezoid(t, 10.0, 3.0, 1e-3, 3 / 24) + rng.normal(0, 1e-4, len(t))
    dy = np.full(len(t), 1e-4)
    p = search.plan(method2, 360.0, SUN)
    out, comps = variability.remove(t, y, dy, quarter, p.durations, 3.0, method2["variability"])
    assert comps[0]["removed"] and abs(comps[0]["period"] / 0.9 - 1) < 1e-3
    assert not comps[-1]["removed"]
    inside = np.abs((t - 3.0 + 5.0) % 10.0 - 5.0) < 1 / 24
    depth = np.median(out[~inside]) - np.median(out[inside])
    assert abs(depth / 1e-3 - 1) < 0.1  # the transit kept its depth
    assert np.std(out[~inside]) < 2e-4  # and the sinusoid is gone (it was 2e-4 rms)


def test_threshold_trace_replay_handles_monotone_nonmonotone_repeats_and_equality(monkeypatch, tmp_path):
    """G2 threshold replay: one low-threshold trace reconstructs higher-threshold outcomes identically."""
    from copy import deepcopy
    from transitsieve.analysis import trace as trace_mod

    method_base, _ = load_method(ROOT / "config" / "method-kepler-1.toml")
    p = search.plan(method_base, 360.0, SUN)
    t = np.linspace(0, 360, 2000)
    y = np.ones_like(t)

    def make_method(th: float) -> dict:
        m = deepcopy(method_base)
        m["search"]["sde_threshold"] = th
        m["search"]["max_passes"] = 10
        return m

    for seq in (
        [(3.1, 17.3), (5.7, 11.2), (8.9, 9.7), (13.4, 9.2), (21.1, 8.8)],
        [(3.1, 17.3), (3.1005, 11.2), (8.9, 9.2), (13.4, 15.0)],  # repeat + non-monotone late peak
    ):
        def run_with(th: float, tr: dict | None = None):
            it = iter(seq)

            def fake(ta, ya, dya, plan, objective, oversample=10, *, backend="cpu"):
                n = len(plan.periods)
                try:
                    per, target_sde = next(it)
                except StopIteration:
                    return search.Spectrum(np.ones(n), np.full(n, 0.05), np.full(n, 1.0), np.full(n, 1e-4))
                # For array [0, ..., 0, x] of size n, sde at argmax is sqrt(n - 1); blend noise to hit target_sde.
                rng = np.random.default_rng(int(per * 1000))
                power = rng.normal(0.0, 1.0, n)
                idx = int(np.argmin(np.abs(plan.periods - per)))
                power[idx] = 0.0
                mean, std = power.mean(), power.std()
                # Solve (x - ((n-1)*mean + x)/n) / sqrt(((n-1)*std^2 + (n-1)/n*(x - mean)^2)/n) == target_sde
                u = target_sde * np.sqrt(n / (n - 1 - target_sde ** 2))
                power[idx] = mean + u * std * np.sqrt(n / (n - 1))
                return search.Spectrum(power, np.full(n, 0.05), np.full(n, 1.0), np.full(n, 1e-4))

            monkeypatch.setattr(search, "spectrum", fake)
            return search.sieve(t, y, None, p, make_method(th), trace=tr)

        root = tmp_path / f"tr-{len(seq)}"
        low = make_method(8.5)
        tid = trace_mod.identity([{"key": "k", "sha256": "h"}], None, SUN, low)
        got_low, passes_low, rep_low = trace_mod.run(root, tid, low, lambda tr: run_with(8.5, tr))
        assert not rep_low
        for th in (8.8, 9.0, 9.2, 9.5, 9.7, 10.0, 11.2, 18.0):  # includes exact equality on 8.8, 9.2, 9.7, 11.2
            hi = make_method(th)
            assert trace_mod.identity([{"key": "k", "sha256": "h"}], None, SUN, hi) == tid
            got, passes, replayed = trace_mod.run(root, tid, hi, lambda tr: pytest.fail("should replay from trace"))
            ref, ref_passes = run_with(th)
            assert replayed and passes == ref_passes and got == ref

    # Any non-threshold parameter difference produces a distinct identity and forbids reuse.
    altered = make_method(9.5)
    altered["search"]["mask_buffer"] = 0.75
    assert trace_mod.identity([{"key": "k", "sha256": "h"}], None, SUN, altered) != tid


def test_threshold_trace_replays_kepler_4_and_5_from_kepler_6_on_golden_fixture(tmp_path):
    from transitsieve.analysis import trace as trace_mod

    m6, _ = load_method(ROOT / "config" / "method-kepler-6.toml")
    m5, _ = load_method(ROOT / "config" / "method-kepler-5.toml")
    m4, _ = load_method(ROOT / "config" / "method-kepler-4.toml")
    files = [{"key": "golden", "sha256": "0" * 64}]
    tid6 = trace_mod.identity(files, None, SUN, m6)
    assert trace_mod.identity(files, None, SUN, m5) == tid6
    assert trace_mod.identity(files, None, SUN, m4) == tid6

    s6, _ = golden_series()
    out6 = analyse_series(s6, m6, SUN, trace_root=tmp_path, trace_id=tid6)
    assert out6["trace_replayed"] is False

    for m in (m5, m4):
        s_rep, _ = golden_series()
        s_ref, _ = golden_series()
        rep = analyse_series(s_rep, m, SUN, trace_root=tmp_path, trace_id=tid6)
        ref = analyse_series(s_ref, m, SUN)
        assert rep["trace_replayed"] is True
        for k in ("signals", "passes", "clipped", "detrend", "grid", "points", "span_days"):
            assert rep[k] == ref[k]
