"""T3: the inverted and scrambled controls (KSCI-19114-002, 2.3 and 2.4) and the local injections."""

from pathlib import Path

import numpy as np
import pytest

from test_analysis import METHOD, SUN, golden_series, series, trapezoid  # noqa: F401  (the golden fixture's helpers)
from transitsieve.analysis.read import Series
from transitsieve.analysis.run import analyse_series, load_method
from transitsieve.controls import inject, transforms
from transitsieve.controls.run import order_of

ROOT = Path(__file__).resolve().parents[1]
METHOD2, _ = load_method(ROOT / "config" / "method-kepler-2.toml")
CADENCE = inject.LONG_CADENCE_DAYS


def kepler_like(quarters=range(1, 18)) -> Series:
    """Quarters of Kepler's lengths (Q1 33 d, Q17 32 d, the rest 90 d) with a day's gap between them; flux = quarter."""
    times, qs = [], []
    t = 120.0
    for q in range(1, 18):
        n = int((33 if q == 1 else 32 if q == 17 else 90) / CADENCE)
        if q in quarters:
            times.append(t + np.arange(n) * CADENCE * (1 + 1e-5 * q))  # each quarter a spacing of its own
            qs.append(np.full(n, q, np.int16))
        t += n * CADENCE + 1.0
    time, quarter = np.concatenate(times), np.concatenate(qs)
    f = quarter.astype(float)
    z = np.zeros_like(f)
    return Series(time, f, z + 1e-4, f, z, z, z, z, quarter, {q: {"crowdsap": 1.0, "flfrcsap": 1.0} for q in quarters}, [])


@pytest.mark.parametrize("order", sorted(transforms.ORDERS))
def test_each_scrambling_order_lays_the_quarters_out_in_its_sequence(order):
    s = kepler_like()
    out = transforms.scramble(s, order)
    seen = [int(q) for i, q in enumerate(out.quarter) if i == 0 or q != out.quarter[i - 1]]
    assert seen == list(transforms.ORDERS[order])  # each quarter one block, in the order's sequence
    assert np.all(np.diff(out.time) > 0)  # no overlap
    for q in range(1, 18):  # every quarter keeps its own cadence spacing and its flux
        a, b = s.quarter == q, out.quarter == q
        assert np.allclose(np.diff(out.time[b]), np.diff(s.time[a]), rtol=0, atol=1e-9)
        assert np.all(out.flux[b] == q)
    span, new = s.time[-1] - s.time[0], out.time[-1] - out.time[0]
    assert abs(new - span) < 1e-6  # the same blocks and the same gaps: the same span
    assert out.time[0] == s.time[0]


def test_a_quarter_the_star_lacks_drops_out_of_the_order_and_the_positions():
    s = kepler_like(quarters=[q for q in range(1, 18) if q not in (6, 13)])
    out = transforms.scramble(s, "scr1")
    seen = [int(q) for i, q in enumerate(out.quarter) if i == 0 or q != out.quarter[i - 1]]
    assert seen == [q for q in transforms.ORDERS["scr1"] if q not in (6, 13)]
    assert np.all(np.diff(out.time) > 0)


def test_q0_or_another_quarter_outside_the_order_is_refused():
    s = kepler_like()
    s.quarter[:10] = 0
    with pytest.raises(ValueError):
        transforms.scramble(s, "scr2")


def test_inversion_turns_a_dip_into_a_bump_and_back():
    flat = np.ones(100)
    flat[40:45] = 0.999
    inv = transforms.invert(flat)
    assert np.allclose(inv[40:45], 1.001) and np.allclose(inv[:40], 1.0)
    assert np.allclose(transforms.invert(inv), flat)


def test_the_scrambling_order_is_drawn_from_the_stars_own_stream():
    a = order_of(7157039045051542680, 7826620)
    assert a == order_of(7157039045051542680, 7826620) and a[0] in transforms.ORDERS
    assert a[1] == "scramble/7826620"
    picks = {order_of(7157039045051542680, k)[0] for k in range(1000, 1060)}
    assert picks == set(transforms.ORDERS)  # all three orders occur


def test_the_injected_transit_has_its_depth_and_duration():
    inj = inject.Injection(period=10.0, t0=5.0, ror=0.05, b=0.2, a_rs=20.0)
    t = np.arange(0, 20, 0.0005)
    f = inject.relative_flux(t, inj, supersample=1)
    mean = 1 - inj.u1 / 3 - inj.u2 / 6
    centre = 1 - f[np.argmin(abs(t - 5.0))]
    mu = np.sqrt(1 - 0.2 ** 2)
    assert abs(centre / (0.05 ** 2 * (1 - inj.u1 * (1 - mu) - inj.u2 * (1 - mu) ** 2) / mean) - 1) < 1e-6
    low = t[f < 1]
    first = low[low < 10]
    assert abs((first.max() - first.min()) / inj.duration_days() - 1) < 0.01
    assert np.all(f[(t > 7) & (t < 13)] == 1.0)  # out of transit (and at the far side of the orbit) nothing


def test_a_local_injection_is_found_by_the_analysis_at_its_period():
    s, start = golden_series()
    # the golden curve already carries its three transits; the fourth is the local injection
    inj = inject.Injection(period=4.9, t0=start + 1.3, ror=0.045, b=0.3, a_rs=inject.a_over_rs(4.9, 1.0, 1.0))
    s.flux = s.flux * inject.relative_flux(s.time, inj)
    out = analyse_series(s, METHOD2, SUN)
    hit = [f for f in out["signals"] if abs(f["period"] / 4.9 - 1) < 1e-3]
    assert hit, [round(f["period"], 4) for f in out["signals"]]
    phase = (hit[0]["t0"] - inj.t0 + 2.45) % 4.9 - 2.45
    assert abs(phase) < 0.5 * inj.duration_days()


def test_the_inverted_golden_curve_shows_none_of_its_transits():
    s, _ = golden_series()
    out = analyse_series(s, METHOD2, SUN, control="inv")
    for p in (3.7130, 8.5310, 21.1700):
        assert not [f for f in out["signals"] if abs(f["period"] / p - 1) < 1e-3], p
