"""T3: the inverted and scrambled controls (KSCI-19114-002, 2.3 and 2.4) and the local injections."""

from pathlib import Path

import numpy as np
import pytest

from test_analysis import METHOD, SUN, golden_series, series, trapezoid  # noqa: F401  (the golden fixture's helpers)
from transitsieve.analysis.read import Series
from transitsieve.analysis.run import analyse_series, analyse_star, load_method, prepare_series, tasks_of
from transitsieve.controls import inject, transforms
from transitsieve.controls.run import cmd_controls, controls_of, order_of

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


def test_invert_runs_before_variability_removal_and_mirrors_raw_series():
    import copy

    rng = np.random.default_rng(7)
    t = 100.0 + np.arange(1500) * CADENCE
    bump = 2.0 - trapezoid(t, period=0.8, t0=100.3, depth=3000e-6, duration=2.0 / 24)
    y = bump + rng.normal(0.0, 1e-4, len(t))
    z = np.zeros_like(t)
    s = Series(t, y, z + 1e-4, y.copy(), z, z, z, z, np.ones(len(t), np.int16),
               {1: {"crowdsap": 1.0, "flfrcsap": 1.0}}, [])
    m = copy.deepcopy(METHOD2)
    m["preprocess"]["clip_sigma_upper"] = 50.0  # keep the upward box through clipping so inversion turns it into a dip
    s_prep, flat, trend, det, _, _ = prepare_series(s, m, SUN, control="inv")
    assert det["variability"][0]["removed"] is False
    assert det["variability"][0]["reason"] == "box"
    in_dip = np.abs((t - 100.3 + 0.4) % 0.8 - 0.4) < (0.5 / 24)
    assert float(np.nanmedian(flat[in_dip])) < 0.998
    assert float(np.nanmedian(s_prep.flux[in_dip])) < 0.998
    assert float(np.nanmedian(s_prep.sap[in_dip])) < 0.998
    assert np.allclose(np.nanmedian(trend), 1.0, atol=1e-3)


def test_scramble_handles_empty_series():
    empty = kepler_like().select(np.zeros(0, dtype=np.intp))
    out = transforms.scramble(empty, "scr1")
    assert len(out.time) == 0 and len(out.flux) == 0


def test_injection_record_tracks_supersample_cadence_and_grazing_bounds():
    inj = inject.Injection(period=4.0, t0=1.0, ror=0.03, b=0.2, a_rs=12.0, supersample=5, cadence_days=2.0 / 1440)
    rec = inj.as_record()
    assert rec["supersample"] == 5 and abs(rec["cadence_days"] - 2.0 / 1440) < 1e-12
    f = inject.relative_flux(np.array([1.0, 2.0]), inj)
    assert f[0] < 1.0 and f[1] == 1.0
    miss = inject.Injection(period=4.0, t0=1.0, ror=0.03, b=1.2, a_rs=12.0)
    assert miss.duration_days() == 0.0
    with pytest.raises(ValueError, match="invalid geometry"):
        inject.relative_flux(np.array([1.0]), inject.Injection(period=4.0, t0=1.0, ror=0.03, b=5.0, a_rs=5.0))


def test_cmd_controls_and_analyse_star_control_variants(tmp_path):
    from astropy.io import fits
    from transitsieve.archive import sources
    from transitsieve.archive.fetch import sha256_of
    from transitsieve.records import RecordStore

    cache = tmp_path / "cache"
    (cache / "lc" / "42").mkdir(parents=True)
    (cache / "catalogs").mkdir(parents=True)
    (cache / "catalogs" / f"{sources.STELLAR_TABLE}.csv").write_text(
        "kepid,radius,mass,st_quarters,ntce\n42,1.0,1.0,11111111111111111,0\n", encoding="utf-8"
    )
    store = RecordStore(cache / "records")
    rng = np.random.default_rng(42)
    for q, t0 in ((1, 100.0), (2, 105.0)):
        n = 150
        t = t0 + np.arange(n) * CADENCE
        y = 1.0 + rng.normal(0.0, 1e-4, n)
        z = np.zeros(n)
        h = fits.Header({"TELESCOP": "Kepler", "KEPLERID": 42, "QUARTER": q, "DATA_REL": 25})
        cols = [
            fits.Column("TIME", "D", array=t),
            fits.Column("PDCSAP_FLUX", "E", array=y),
            fits.Column("PDCSAP_FLUX_ERR", "E", array=np.full(n, 1e-4)),
            fits.Column("SAP_FLUX", "E", array=y),
            fits.Column("MOM_CENTR1", "D", array=z),
            fits.Column("MOM_CENTR1_ERR", "E", array=z + 1e-4),
            fits.Column("MOM_CENTR2", "D", array=z),
            fits.Column("MOM_CENTR2_ERR", "E", array=z + 1e-4),
            fits.Column("SAP_QUALITY", "J", array=np.zeros(n, np.int32)),
        ]
        tb = fits.BinTableHDU.from_columns(cols, name="LIGHTCURVE")
        tb.header["CROWDSAP"] = 0.99
        tb.header["FLFRCSAP"] = 0.95
        rel = f"lc/42/q{q}.fits"
        fits.HDUList([fits.PrimaryHDU(header=h), tb]).writeto(cache / rel)
        store.put("ManifestItem", rel, {"path": rel, "product": "kplr_llc", "bytes": (cache / rel).stat().st_size,
                                        "sha256": sha256_of(cache / rel)})

    store.put("Sample", "tiny", {"stars": [{"kic": 42, "products": ["dr25-llc"]}]})
    cfg = tmp_path / "sample.toml"
    cfg.write_text("master_seed = 99\n", encoding="utf-8")
    assert cmd_controls(cache, cfg, sample_key="tiny") == 0
    assert cmd_controls(cache, cfg, sample_key="tiny") == 0  # idempotent
    scr, _, _ = order_of(99, 42)
    items = controls_of(store, "tiny")
    assert set(items) == {(42, "inv"), (42, scr)}
    assert tasks_of(store, None, controls=True, sample_key="tiny") == sorted(items)

    method_path = tmp_path / "method-tiny.toml"
    raw = (ROOT / "config" / "method-kepler-2.toml").read_text(encoding="utf-8")
    raw = raw.replace('name = "kepler-2"', 'name = "tiny-m"')
    raw = raw.replace("period_min_days = 0.5", "period_min_days = 1.2")
    raw = raw.replace("period_max_days = 100.0", "period_max_days = 2.0")
    method_path.write_text(raw, encoding="utf-8")

    for variant in ("inv", scr):
        res = analyse_star(cache, method_path, 42, variant, sample_key="tiny")
        assert res["key"] == f"tiny-m/42/{variant}"
        rec = RecordStore(cache / "records").get("StarAnalysis", f"tiny-m/42/{variant}")
        assert rec is not None and rec.payload["control"] == variant

    # Adding an extra DR25 file after `controls` triggers the source-digest guard
    extra = "lc/42/q3.fits"
    (cache / extra).write_bytes((cache / "lc/42/q1.fits").read_bytes())
    store.put("ManifestItem", extra, {"path": extra, "product": "kplr_llc", "bytes": (cache / extra).stat().st_size,
                                      "sha256": "0" * 64})
    with pytest.raises(ValueError, match="differ from those its inv control lists"):
        analyse_star(cache, method_path, 42, "inv", sample_key="tiny")
