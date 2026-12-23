import math

import pytest

from transitsieve.phase4 import gaia_dr4 as g
from transitsieve.phase4 import judge as j

FIT = {"t0": 100.0, "period": 3.0, "duration": 0.2, "cov": [[1e-6, 0.0], [0.0, 1e-10]]}


def visits(depth, phases, n_out=40, err=0.001):
    out = []
    for i in range(n_out):  # spread over phases far from the transit
        out.append({"t": 100.0 + 0.6 + 1.8 * (i / n_out) + 3.0 * (i % 7), "flux": 1.0 + (0.0005 if i % 2 else -0.0005), "err": err})
    for p in phases:
        out.append({"t": 100.0 + p, "flux": 1.0 - depth, "err": err})
    return out


def test_time_conversion_shifts_by_the_tcb_rate():
    # mid-2017: TCB runs 1.550519768e-8 * (JD - 2443144.5) * 86400 s, about 19.8 s, ahead of TDB
    t = g.gaia_to_btjd(2700.0)
    lag_s = 1.550519768e-8 * (2700.0 + 2455197.5 - 2443144.5) * 86400
    assert 19.5 < lag_s < 20.0
    assert t == pytest.approx(2700.0 + 2455197.5 - 2457000.0 - lag_s / 86400, abs=1e-3 / 86400)


def test_additional_error_takes_the_bin_and_the_edges():
    tab = [(7.0, 7.5, 3.0), (7.5, 8.0, 2.0)]
    assert g.additional_error(tab, 7.6) == 2.0 and g.additional_error(tab, 3.0) == 3.0 and g.additional_error(tab, 30) == 2.0


def test_a_visit_in_transit_is_found_and_the_dip_supports():
    r = j.judge(FIT, visits(0.01, [0.0, 3.01]), expected=0.01)
    assert r["in"] == 2 and r["outcome"] == "supporting dimming"


def test_no_dip_where_one_is_expected_is_tension_and_a_bright_neighbour_makes_it_ambiguous():
    r = j.judge(FIT, visits(0.0, [0.0, 3.0]), expected=0.01)
    assert r["outcome"] == "tension"
    assert j.judge(FIT, visits(0.0, [0.0, 3.0]), expected=0.01, neighbour_fractions=[0.05])["outcome"] == "ambiguous source"


def test_no_visit_in_transit_or_too_little_sensitivity_is_no_coverage():
    assert j.judge(FIT, visits(0.01, []), expected=0.01)["outcome"] == "no usable coverage"
    assert j.judge(FIT, visits(0.0, [0.0]), expected=0.0005)["outcome"] == "no usable coverage"


def test_an_uncertain_ephemeris_leaves_visits_untimed():
    loose = FIT | {"cov": [[1e-6, 0.0], [0.0, 1e-4]]}  # 0.01 d a cycle: untimed after a few cycles
    assert j.classify(loose, 100.0 + 3.0 * 50) == "untimed" and j.classify(FIT, 100.0 + 3.0 * 50) == "in"


def test_the_quality_rule_reads_flags_and_errors_never_the_flux():
    row = {"g_flux": "1e6", "g_n_obs": "9", "transit_proc_flags": "8756"}
    assert j.visit_ok(row, 0.001, 0.001)
    assert not j.visit_ok(row | {"transit_proc_flags": str(8756 & ~0xF | 1)}, 0.001, 0.001)
    assert not j.visit_ok(row | {"g_n_obs": "4"}, 0.001, 0.001)
    assert not j.visit_ok(row, 0.02, 0.001)
    assert not j.visit_ok(row | {"g_flux": ""}, 0.001, 0.001)


def test_server_errors_are_retried_and_client_errors_are_not(tmp_path):
    import httpx
    import pytest

    def archive(codes):
        seen = iter(codes)
        http = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(next(seen), text="a\n1\n")))
        return g.Archive(tmp_path / str(len(codes)), http, pause_s=0, waits_s=(0, 0))

    assert archive([503, 503, 200]).adql("q") == [{"a": "1"}]
    a = archive([401, 200])
    with pytest.raises(httpx.HTTPStatusError):
        a.adql("q")
    assert a.calls == 0 and a.adql("q") == [{"a": "1"}]
    with pytest.raises(httpx.HTTPStatusError):
        archive([503, 503, 503, 200]).adql("q")


def test_an_error_document_under_status_200_is_not_an_empty_answer(tmp_path):
    import httpx
    import pytest

    http = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200, text="<VOTABLE/>")))
    a = g.Archive(tmp_path, http, pause_s=0, waits_s=())
    with pytest.raises(ValueError):
        a.adql("q")
    with pytest.raises(ValueError):
        a.epoch_photometry(1)
    assert not list(tmp_path.rglob("*.bin"))
