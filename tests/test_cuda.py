"""Opt-in numerical and end-to-end checks on a physical GPU."""
import os

import numpy as np
import pytest

from test_analysis import ROOT, SUN, golden_series
from transitsieve.analysis import search
from transitsieve.analysis.run import analyse_series, load_method

pytestmark = pytest.mark.skipif(os.environ.get("TRANSITSIEVE_TEST_CUDA") != "1", reason="requires built CUDA backend")


@pytest.mark.parametrize("objective,weighted", [("likelihood", True), ("snr", False)])
def test_spectrum(objective, weighted):
    rng = np.random.default_rng(42)
    t = np.sort(rng.uniform(1000, 1300, 5000))
    y = rng.normal(size=t.size)
    dy = rng.uniform(0.1, 2, t.size) if weighted else None
    periods = np.geomspace(0.5, 85, 1500)
    p = search.Plan(periods, np.array([0.04, 0.1, 0.2]), [(0, 400, 2), (400, len(periods), 3)], 0.2)
    ref = search.spectrum(t, y, dy, p, objective)
    got = search.spectrum(t, y, dy, p, objective, backend="cuda")
    for field in vars(ref):
        np.testing.assert_allclose(getattr(got, field), getattr(ref, field), rtol=2e-13, atol=1e-14)


def test_ties_keep_first_duration_and_phase():
    t = np.linspace(300., 310., 512)
    p = search.Plan(np.array([1., 2.]), np.array([0.05, 0.1]), [(0, 2, 2)], 0.1)
    ref = search.spectrum(t, np.ones_like(t), None, p, "likelihood")
    got = search.spectrum(t, np.ones_like(t), None, p, "likelihood", backend="cuda")
    for field in vars(ref):
        np.testing.assert_array_equal(getattr(got, field), getattr(ref, field))


@pytest.mark.parametrize("version", ["kepler-5", "kepler-6"])
def test_masked_passes_on_kepler_fixture(version):
    """The whole analysis on the golden curve, CUDA against Astropy: kepler-5 is the frozen version of Phase 1."""
    method, _ = load_method(ROOT / f"config/method-{version}.toml")
    curve, _ = golden_series()
    ref = analyse_series(curve, method, SUN)
    got = analyse_series(curve, method, SUN, backend="cuda")
    assert got["passes"] == ref["passes"]
    assert got["signals"] == ref["signals"]
