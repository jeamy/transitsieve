import numpy as np

from transitsieve.phase3 import gaia as g


def _curve(period=3.7, t0=1700.3, dur=0.1, depth=2e-3, noise=5e-4, span=(1683.0, 1820.0), seed=1):
    rng = np.random.default_rng(seed)
    t = np.arange(*span, 2 / 1440)
    y = g.trapezoid(t, t0, period, dur, depth) + rng.normal(0, noise, len(t))
    return t, y, np.full(len(t), noise)


def test_the_fit_recovers_the_ephemeris_and_its_uncertainty_is_honest():
    t, y, dy = _curve()
    fit = g.refine(t, y, dy, 3.7 * (1 + 2e-5), 1700.3 + 0.004, 0.1, 2e-3)
    assert not fit["singular"]
    c = np.asarray(fit["cov"])
    assert abs(fit["period"] - 3.7) < 5 * np.sqrt(c[1, 1])
    t_mid = 1700.3 + fit["n_ref"] * 3.7
    assert abs(fit["t0"] - t_mid) < 5 * np.sqrt(c[0, 0])


def test_the_gate_widens_with_the_cycles_to_the_gaia_epoch():
    t, y, dy = _curve()
    fit = g.refine(t, y, dy, 3.7, 1700.3, 0.1, 2e-3)
    near, far = g.sigma_pred(fit, 1750.0), g.sigma_pred(fit, g.T_GAIA)
    assert far > 10 * near
    shallow = g.refine(*_curve(depth=3e-4, noise=2e-3), 3.7, 1700.3, 0.1, 3e-4)
    assert g.gate(fit)["outcome"] == "passes"
    assert g.gate(shallow)["outcome"] in ("ephemeris too uncertain at Gaia epoch", "fit singular")


def test_too_few_points_is_singular():
    t = np.linspace(0, 1, 5)
    assert g.gate(g.refine(t, np.ones(5), np.full(5, 1e-3), 3.0, 0.5, 0.1, 1e-3))["outcome"] == "fit singular"
