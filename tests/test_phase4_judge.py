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

    assert archive([503, 503, 200]).adql("q", ("a",)) == [{"a": "1"}]
    a = archive([401, 200])
    with pytest.raises(httpx.HTTPStatusError):
        a.adql("q", ("a",))
    assert a.calls == 0 and a.adql("q", ("a",)) == [{"a": "1"}]
    assert archive([429, 429, 200, 200]).adql("q", ("a",)) == [{"a": "1"}]
    with pytest.raises(httpx.HTTPStatusError):
        archive([503, 503, 503, 200, 200]).adql("q", ("a",))


def test_an_error_document_under_status_200_is_not_an_empty_answer(tmp_path):
    import httpx
    import pytest

    for text in ("<VOTABLE/>", "ERROR: the service is busy, try again"):
        http = httpx.Client(transport=httpx.MockTransport(lambda _, t=text: httpx.Response(200, text=t)))
        a = g.Archive(tmp_path, http, pause_s=0, waits_s=())
        with pytest.raises(ValueError):
            g.resolve(a, 1)
        with pytest.raises(ValueError):
            g.known(a, 1)
        with pytest.raises(ValueError):
            a.epoch_photometry(1)
        with pytest.raises(ValueError):
            a.renorm_table()
    empty = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200, text="")))
    with pytest.raises(ValueError):
        g.Archive(tmp_path, empty, pause_s=0, waits_s=()).adql("q", ("a",))
    assert not list(tmp_path.rglob("*.bin"))


@pytest.mark.parametrize("text", ["<VOTABLE/>", "ERROR: the service is busy, try again", ""])
def test_an_error_body_already_in_the_cache_closes_no_case(tmp_path, text):
    from transitsieve.phase4.dev import gaia_case

    class Cached(g.Archive):  # every answer comes from the cache, whatever is asked
        def _cached(self, kind, key, fetch):
            return text.encode()

    a = Cached(tmp_path, None)
    for ask in (lambda: g.resolve(a, 1), lambda: g.source(a, 1), lambda: g.neighbours(a, 1, 1, 42), lambda: g.known(a, 1),
                lambda: gaia_case(a, [], {"GAIA": "2"}, FIT, 0.01)):
        with pytest.raises(ValueError):
            ask()
    if text:
        with pytest.raises(ValueError):
            a.epoch_photometry(1)
    else:  # the data server's answer for an id without epoch photometry
        assert a.epoch_photometry(1) == []


def test_a_real_cache_file_with_an_error_body_is_refused(tmp_path):
    a = g.Archive(tmp_path, None, pause_s=0, waits_s=())
    a._cached("tap", "q", lambda: b"ERROR: busy")
    with pytest.raises(ValueError):
        a.adql("q", ("source_id",))


class Photometry:
    """An archive with one star of G 12 and the given epoch photometry rows."""

    def __init__(self, rows, gmag="12.0"):
        self.rows, self.gmag = rows, gmag

    def adql(self, query, columns):
        if "neighbourhood" in query:
            return [{"dr3_source_id": "3", "source_id": "4"}]
        return [{"source_id": "4", "ra": "1", "dec": "1", "phot_g_mean_mag": self.gmag}]

    def epoch_photometry(self, source_id):
        return self.rows


def row(t, flux=1000.0, err=1.0):
    return {"g_obs_time": str(t), "g_flux": str(flux), "g_flux_error": str(err), "g_n_obs": "9", "transit_proc_flags": "0"}


def test_unusable_measurements_are_dropped_and_never_raise():
    from transitsieve.phase4.dev import gaia_case

    bad = [row("nan"), row("inf"), row(2000, "nan"), row(2000, 0), row(2000, -5), row(2000, 1000, "nan"),
           row(2000, 1000, 0), row(2000, 1000, -1), row(2000, 1000, "inf"), row(2000, "")]
    for rows in [[b] for b in bad] + [bad, []]:
        r = gaia_case(Photometry(rows), [(3.0, 21.0, 0.0)], {"GAIA": "2"}, FIT, 0.01)
        assert (r["outcome"], r["why"]) == ("no usable coverage", "no epoch photometry")
    good = [row(2000 + i * 0.37) for i in range(20)]
    a, b = (gaia_case(Photometry(x), [(3.0, 21.0, 0.0)], {"GAIA": "2"}, FIT, 0.01) for x in (good, good + bad))
    for e in (-1, 0):
        assert gaia_case(Photometry(good + [row(2100, 1000, e)]), [(3.0, 21.0, 0.5)], {"GAIA": "2"}, FIT, 0.01)["kept_visits"] == 20
    assert a["kept_visits"] == b["kept_visits"] == 20 and a["outcome"] == b["outcome"]
    c, d = (gaia_case(Photometry(x), [(3.0, 21.0, 0.5)], {"GAIA": "2"}, FIT, 0.01) for x in (good, good + bad))
    assert c["kept_visits"] == 20 and (c.pop("raw_visits"), d.pop("raw_visits")) == (20, 20 + len(bad))
    assert c == d  # with a positive added error as well: all but the count of raw rows
    for gmag in ("", "nan"):
        assert gaia_case(Photometry(good, gmag=gmag), [], {"GAIA": "2"}, FIT, 0.01)["why"] == "no G magnitude"
    assert not j.visit_ok(row(2000), 0.0, 0.001)


def test_timing_with_covariance_on_both_sides_and_at_the_class_limits():
    cov = [[1e-4, 1e-5], [1e-5, 5e-6]]
    fit = {"t0": 100.0, "period": 3.0, "duration": 0.2, "cov": cov}
    for n in (-5, 5, 60):
        assert j.sigma_at(fit, 100.0 + 3.0 * n) == (n, pytest.approx(math.hypot(0.01 + n * 0.001, n * 0.002)))
    assert j.classify(fit, 280.0) == "untimed"
    s = j.sigma_at(fit, 115.0)[1]
    for limit, inner, outer in ((0.07 - 2 * s, "in", "edge"), (0.2 + 2 * s, "edge", "out")):
        assert j.classify(fit, 115.0 + limit - 1e-9) == inner and j.classify(fit, 115.0 + limit + 1e-9) == outer
