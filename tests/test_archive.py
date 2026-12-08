import json

import httpx
import pytest

from fake_archive import QUARTERS, FakeArchive
from transitsieve.archive import catalogs, lightcurves, sample
from transitsieve.archive.fetch import Fetcher, Limits, VerifyError, backoff, sha256_of
from transitsieve.records import DigestConflict, RecordStore

FULL = "1" * 18


def world(**kw) -> FakeArchive:
    koi = [{"kepid": 11, "kepoi_name": "K00001.01", "koi_disposition": "CONFIRMED", "koi_period": 3.5,
            "koi_model_snr": 40.0}]
    stellar = [{"kepid": k, "st_quarters": FULL, "nkoi": 0, "ntce": 0} for k in (11, 12, 13, 14)]
    inj = {1: [{"KIC_ID": 13, "Sky_Group": 1, "i_period": 10.5, "i_epoch": 5.0, "N_Transit": 9.8, "i_depth": 500,
                "i_dur": 3.0, "EB_injection": 0, "Offset_from_source": 0, "Expected_MES": 12.5}],
           2: [{"KIC_ID": 14, "Sky_Group": 1, "i_period": 20.0, "i_epoch": 6.0, "N_Transit": 5.0, "i_depth": 300,
                "i_dur": 4.0, "EB_injection": 0, "Offset_from_source": 1, "Expected_MES": 9.0}],
           3: [{"KIC_ID": 12, "Sky_Group": 2, "i_period": 2.0, "i_epoch": 1.0, "N_Transit": 50.0, "i_depth": 9000,
                "i_dur": 2.0, "EB_injection": 1, "Offset_from_source": 0, "Expected_MES": 80.0}]}
    eb = [{"KIC": 12, "period": 2.47, "morph": 0.3}]
    return FakeArchive(koi=koi, stellar=stellar, inj=inj, eb=eb, stars={11: [1, 2, 3], 12: [1, 2], 13: [1, 2, 3, 4]},
                       injected={1: {13: [1, 2, 3, 4]}, 2: {14: [1]}, 3: {12: [2]}}, **kw)


@pytest.fixture
def setup(tmp_path, monkeypatch):
    monkeypatch.setattr(catalogs, "MIN_ROWS", {"koi": 1, "stellar": 1})
    fake = world()
    http = httpx.Client(transport=fake.transport())
    store = RecordStore(tmp_path / "records")
    yield fake, http, store, tmp_path
    http.close()


def fetcher(store, cache, http, **kw):
    return Fetcher(cache, store, http, sleep=lambda s: None, **kw)


def test_catalogs_are_fetched_checked_recorded_and_then_reused(setup):
    fake, http, store, cache = setup
    got = catalogs.fetch_catalogs(fetcher(store, cache, http), scripts=True)
    assert [r.state for r in got] == ["fetched"] * 9
    rec = {r.key: r.record for r in got}
    assert rec["catalog/inj1-plti"]["facts"] == {"runtype": "INJ1", "rows": 1}
    assert rec["catalog/villanova-eb"]["facts"]["revision"].startswith("Aug. 8, 2019")
    assert rec["catalog/villanova-eb"]["request"] == "format=file_csv"  # the CSRF token stays out of the record
    assert "select kepid" in rec["catalog/koi"]["request"]
    n = len(fake.requests)
    again = catalogs.fetch_catalogs(fetcher(store, cache, http), scripts=True)
    assert [r.state for r in again] == ["reused"] * 9 and len(fake.requests) == n
    assert catalogs.read_plti(catalogs.catalog_path(cache, "inj1"))[0]["Expected_MES"] == 12.5
    assert catalogs.read_villanova(catalogs.catalog_path(cache, "eb")) == [{"KIC": 12, "period": 2.47, "morph": 0.3}]
    assert catalogs.read_tap_csv(catalogs.catalog_path(cache, "koi"))[0]["koi_period"] == 3.5


def test_a_compressed_answer_is_stored_decoded(setup):
    fake, http, store, cache = setup
    fake.compress_tap = True
    r = fetcher(store, cache, http).fetch("catalog/koi", "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid+from+Q1_Q17_DR25_KOI",
                                          "catalogs/koi.csv", product="koi", version="DR25", check=catalogs._csv_check("kepid", 1))
    assert r.path.read_bytes().startswith(b"kepid,") and r.record["bytes"] == r.path.stat().st_size


def stars():
    return [{"kic": 11, "products": ["dr25-llc"]}, {"kic": 12, "products": ["dr25-llc"]},
            {"kic": 13, "products": ["dr25-llc", "inj1"]}]


def planned(setup):
    fake, http, store, cache = setup
    catalogs.fetch_catalogs(fetcher(store, cache, http), scripts=True)
    f = fetcher(store, cache, http)
    return f, lightcurves.plan(f, cache, stars())


def test_the_plan_counts_every_file_before_fetching_and_each_passes_its_header_check(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    assert len(items) == 3 + 2 + 4 + 4
    assert not any(".fits" in u for u in fake.requests)  # counted, nothing fetched yet
    lightcurves.record_plan(store, "s", items)
    assert store.get("FetchPlan", "s").payload["per_product"] == {"kplr_llc": 9, "kplr_inj1_llc": 4}
    results = lightcurves.fetch(f, items)
    assert {r.state for r in results} == {"fetched"}
    facts = {r.key: r.record["facts"] for r in results}
    assert facts[f"lc/13/kplr000000013-{QUARTERS[4]}_llc.fits"] == {"quarter": 4, "data_rel": 25, "rows": 50,
                                                                    "checksum": {"PRIMARY": "ok", "LIGHTCURVE": "ok"}}
    assert facts[f"inj1/13/kplr000000013-{QUARTERS[2]}_INJECTED-inj1_llc.fits.gz"]["quarter"] == 2
    assert not list(cache.rglob("*.part"))


def test_at_most_four_downloads_run_at_once(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    fake.delay = 0.05
    lightcurves.fetch(f, items, workers=16)
    assert 1 < fake.peak <= 4


def test_a_download_cut_in_the_middle_is_fetched_again_and_recorded_whole(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    fake.cut.add(items[0].url)
    r = lightcurves.fetch(f, items[:1])[0]
    assert r.state == "fetched" and sha256_of(r.path) == r.record["sha256"]
    assert fake.requests.count(items[0].url) == 2


def test_a_wrong_release_is_refused_and_leaves_nothing(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    fake.wrong_release.add(items[0].url)
    with pytest.raises(VerifyError, match="DATA_REL 24"):
        lightcurves.fetch(f, items[:1])
    assert not (cache / items[0].rel).exists() and store.get("ManifestItem", items[0].key) is None
    assert not list(cache.rglob("*.part"))


def test_a_restart_reverifies_reuses_and_repairs(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    lightcurves.fetch(f, items)
    # killed states: a stray .part, a file without its record (killed between rename and record), a damaged file
    (cache / (items[1].rel + ".part")).write_bytes(b"half")
    lines = (cache / "records" / "ManifestItem.jsonl").read_bytes().splitlines(keepends=True)
    (cache / "records" / "ManifestItem.jsonl").write_bytes(b"".join(l for l in lines if items[2].key.encode() not in l))
    damaged = cache / items[3].rel
    damaged.write_bytes(damaged.read_bytes()[:-100])
    n = len(fake.requests)
    again = lightcurves.fetch(fetcher(RecordStore(cache / "records"), cache, http), items)
    states = {r.key: r.state for r in again}
    assert states[items[2].key] == "fetched" and states[items[3].key] == "fetched"
    assert sum(s == "reused" for s in states.values()) == len(items) - 2
    assert len(fake.requests) == n + 2
    assert sha256_of(damaged) == RecordStore(cache / "records").get("ManifestItem", items[3].key).payload["sha256"]


def test_an_archive_that_now_sends_other_bytes_stops_the_run(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    lightcurves.fetch(f, items[:1])
    (cache / items[0].rel).write_bytes(b"x")
    from fake_archive import lc_bytes
    fake.changed[items[0].url] = lc_bytes(11, 1, rows=51)
    with pytest.raises(DigestConflict):
        lightcurves.fetch(fetcher(RecordStore(cache / "records"), cache, http), items[:1])


def test_a_dropped_connection_is_retried_with_growing_pauses(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    waits = []
    f.sleep = waits.append
    fake.down[items[0].url] = 3
    r = lightcurves.fetch(f, items[:1])[0]
    assert r.state == "fetched" and fake.requests.count(items[0].url) == 4
    assert waits == [5.0, 10.0, 20.0]
    assert [backoff(a) for a in range(8)] == [5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 300.0, 300.0]


def test_a_file_the_archive_never_answers_is_left_out_and_the_run_goes_on(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    fake.down[items[1].url] = 100
    results = lightcurves.fetch(f, items)
    states = {r.key: r.state for r in results}
    assert states.pop(items[1].key) == "unavailable" and set(states.values()) == {"fetched"}
    assert fake.requests.count(items[1].url) == f.retries + 1
    assert not (cache / items[1].rel).exists() and store.get("ManifestItem", items[1].key) is None
    assert not list(cache.rglob("*.part"))
    got = lightcurves.record_unavailable(store, "run-1", results)
    assert got["unavailable"] == [items[1].key] and "Server disconnected" in got["errors"][items[1].key]
    assert lightcurves.record_unavailable(store, "run-2", [r for r in results if r.state != "unavailable"]) is None
    fake.down.clear()  # the next run fetches it and reuses the rest
    again = lightcurves.fetch(fetcher(RecordStore(cache / "records"), cache, http), items)
    assert {r.key: r.state for r in again}[items[1].key] == "fetched"
    assert sum(r.state == "reused" for r in again) == len(items) - 1


def test_a_file_limit_fetches_that_many_and_records_the_rest(setup):
    fake, http, store, cache = setup
    f, items = planned(setup)
    f.limits = Limits(max_files=5)
    results = lightcurves.fetch(f, items)
    assert sum(r.state == "fetched" for r in results) == 5
    cut = lightcurves.record_truncation(store, "run-1", results)
    assert cut["count"] == len(items) - 5
    assert store.get("Truncation", "run-1").payload["left_out"] == sorted(r.key for r in results if r.state == "limited")


# the 40-star sample

def catalog_rows():
    stellar, koi, inj1, inj2, inj3, eb = [], [], [], [], [], []
    k = 100
    for i in range(400):
        stellar.append({"kepid": k + i, "st_quarters": FULL if i % 10 else "0" * 4 + "1" * 8, "nkoi": 0,
                        "ntce": 0 if i % 3 == 0 else 1})
    for i in range(10):
        koi.append({"kepid": 100 + i, "koi_disposition": "CONFIRMED" if i < 6 else "FALSE POSITIVE",
                    "koi_period": 5.0 + i, "koi_model_snr": 30.0})
    for i in range(5):
        eb.append({"KIC": 120 + i, "period": 1.5 + i, "morph": 0.4})
    for i in range(80):
        inj1.append({"KIC_ID": 130 + i, "i_period": 2.0 + i, "N_Transit": 4.0, "EB_injection": 0,
                     "Offset_from_source": 0, "Expected_MES": [3.0, 8.0, 15.0, 40.0][i % 4]})
    for i in range(10):
        inj2.append({"KIC_ID": 220 + i, "i_period": 7.0, "N_Transit": 4.0, "EB_injection": 0, "Offset_from_source": 1,
                     "Expected_MES": 9.0})
        inj3.append({"KIC_ID": 240 + i, "i_period": 3.0, "N_Transit": 9.0, "EB_injection": 1, "Offset_from_source": 0,
                     "Expected_MES": 50.0})
    return dict(koi=koi, stellar=stellar, inj1=inj1, inj2=inj2, inj3=inj3, eb=eb)


def test_the_sample_is_forty_distinct_stars_drawn_by_its_seed():
    rows = catalog_rows()
    a, b = sample.draw(master=5, **rows), sample.draw(master=5, **rows)
    assert [(d.kic, d.stratum) for d in a] == [(d.kic, d.stratum) for d in b]
    assert [d.kic for d in sample.draw(master=6, **rows)] != [d.kic for d in a]
    assert len(a) == len({d.kic for d in a}) == 40
    strata = {}
    for d in a:
        strata[d.stratum] = strata.get(d.stratum, 0) + 1
    assert strata == {"planet": 1, "eb": 1, "inj1-anchor": 1, "quiet": 1, "inj1": 10, "confirmed": 2, "inj2": 2,
                      "inj3": 4, "field": 18}
    quarters = {s["kepid"]: s["st_quarters"] for s in rows["stellar"]}
    assert all(quarters[d.kic].count("1") >= sample.MIN_QUARTERS for d in a)
    anchor = next(d for d in a if d.stratum == "inj1-anchor")
    assert anchor.row["Expected_MES"] >= 10 and anchor.products == ["dr25-llc", "inj1"]
    koi_or_eb = {r["kepid"] for r in rows["koi"]} | {r["KIC"] for r in rows["eb"]}
    assert all(d.kic not in koi_or_eb for d in a if d.stratum in ("field", "quiet"))


def test_the_public_sample_record_carries_no_stratum():
    drawn = sample.draw(master=5, **catalog_rows())
    record = sample.sample_record(5, drawn)
    text = json.dumps(record["stars"])  # the rules name the strata's sizes; per star nothing says which it is in
    assert set(record["stars"][0]) == {"kic", "products"}
    for word in ("planet", "inj1-anchor", "quiet", "field", "confirmed", "Expected_MES", "stratum"):
        assert word not in text
    assert record["split"] == "development"


def test_a_damaged_primary_header_is_refused_and_a_damaged_extension_header_recorded(tmp_path):
    from fake_archive import lc_bytes
    good = lc_bytes(7, 3)
    ext = good.replace(b"PDCSAP_FLUX", b"PDCSAP_FLUY", 1)  # in the LIGHTCURVE header, its checksum not updated
    prim = good.replace(b"'Kepler  '", b"'Keplex  '", 1)
    check = lightcurves.check_fits(7, 25)
    (tmp_path / "ext.fits").write_bytes(ext)
    assert check(tmp_path / "ext.fits")["checksum"] == {"PRIMARY": "ok", "LIGHTCURVE": "fails"}
    (tmp_path / "prim.fits").write_bytes(prim)
    with pytest.raises(VerifyError, match="primary header"):
        check(tmp_path / "prim.fits")


def test_checks_in_parallel_threads_report_only_their_own_file(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from fake_archive import lc_bytes
    paths = []
    for i in range(40):
        b = lc_bytes(7, 3, rows=2000)
        if i % 2:
            b = b.replace(b"PDCSAP_FLUX", b"PDCSAP_FLUY", 1)
        paths.append(tmp_path / f"{i}.fits")
        paths[-1].write_bytes(b)
    check = lightcurves.check_fits(7, 25)
    with ThreadPoolExecutor(8) as pool:
        got = list(pool.map(lambda p: check(p)["checksum"]["LIGHTCURVE"], paths * 3))
    assert got == ["ok" if i % 2 == 0 else "fails" for i in range(40)] * 3


def test_host_rows_keep_every_row_and_mark_real_signals_on_injection_hosts():
    koi = [{"kepid": 5, "koi_period": 3.0}, {"kepid": 5, "koi_period": 9.0}, {"kepid": 6, "koi_period": 4.0}]
    inj3 = [{"KIC_ID": 6, "i_period": 2.0, "i_epoch": 1.0}, {"KIC_ID": 6, "i_period": 2.0, "i_epoch": 2.0}]
    rows = sample.host_rows([5, 6, 7], koi=koi, inj1=[{"KIC_ID": 7, "i_period": 1.0}], inj2=[], inj3=inj3, eb=[])
    assert len(rows[5]["koi"]) == 2 and not rows[5]["real_on_host"]  # a KOI host without an injection
    assert len(rows[6]["inj3"]) == 2 and rows[6]["real_on_host"]  # both eclipses, and a real KOI on the host
    assert not rows[7]["real_on_host"]


def test_st_quarters_keeps_leading_zeros_and_villanova_sentinels_become_none(tmp_path):
    csv_path = tmp_path / "stellar.csv"
    csv_path.write_text("kepid,st_quarters,ntce\n7367501,00011111111111111,0\n7367502,null,\n", encoding="utf-8")
    got = catalogs.read_tap_csv(csv_path)
    assert got[0] == {"kepid": 7367501, "st_quarters": "00011111111111111", "ntce": 0}
    assert isinstance(got[0]["st_quarters"], str) and len(got[0]["st_quarters"]) == 17
    assert got[1] == {"kepid": 7367502, "st_quarters": None, "ntce": None}

    eb_path = tmp_path / "eb.csv"
    eb_path.write_text(
        "##\n## Kepler Eclipsing Binary Catalog\n#KIC,period,bjd0,morph,Teff,SC,\n"
        "7881722,0.953,-1.0000,-1.00,-1.0000,False,\n"
        "4928119,44.64,55000.1,0.00,5800.0,True,\n",
        encoding="utf-8",
    )
    ebs = catalogs.read_villanova(eb_path)
    assert ebs[0] == {"KIC": 7881722, "period": 0.953, "bjd0": None, "morph": None, "Teff": None, "SC": "False"}
    assert ebs[1] == {"KIC": 4928119, "period": 44.64, "bjd0": 55000.1, "morph": 0.0, "Teff": 5800.0, "SC": "True"}


def test_sample_filters_reject_missing_values_and_accept_zero_morph():
    rows = catalog_rows()
    rows["eb"] = [
        {"KIC": 120, "period": 2.0, "morph": None},
        {"KIC": 121, "period": 3.0, "morph": -1.0},
        {"KIC": 122, "period": 4.0, "morph": 0.0},
    ]
    koi_or_eb = {r["kepid"] for r in rows["koi"]} | {r["KIC"] for r in rows["eb"]}
    quiet_kic = None
    for s in rows["stellar"]:
        if s["kepid"] not in koi_or_eb and s["st_quarters"] == FULL:
            if quiet_kic is None:
                quiet_kic = s["kepid"]
                s["ntce"] = 0
            else:
                s["ntce"] = None
    rows["inj1"].append({"KIC_ID": 215, "i_period": 5.0, "N_Transit": 4.0, "EB_injection": 0,
                         "Offset_from_source": 0, "Expected_MES": None})
    rows["stellar"].append({"kepid": 215, "st_quarters": FULL, "nkoi": 0, "ntce": 1})

    drawn = sample.draw(master=5, **rows)
    by_stratum = {d.stratum: d for d in drawn if d.stratum in ("eb", "quiet")}
    assert by_stratum["eb"].kic == 122 and by_stratum["eb"].row["morph"] == 0.0
    assert by_stratum["quiet"].kic == quiet_kic and by_stratum["quiet"].row["ntce"] == 0
    assert all(d.row.get("Expected_MES") is not None for d in drawn if d.stratum.startswith("inj1"))


def test_streamed_download_enforces_max_bytes_and_releases_admission(setup):
    fake, http, store, cache = setup
    fake.compress_tap = True
    limits = Limits(max_bytes=10)
    f = fetcher(store, cache, http, limits=limits)
    r = f.fetch("catalog/koi", "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid+from+Q1_Q17_DR25_KOI",
                "catalogs/koi.csv", product="koi", version="DR25", check=catalogs._csv_check("kepid", 1))
    assert r.state == "limited"
    assert limits.files == 0 and limits.bytes == 0
    assert not r.path.exists() and not list(cache.rglob("*.part"))
    assert store.get("ManifestItem", "catalog/koi") is None


def test_cmd_lc_limits_preserve_listings_and_cmd_verify_checks_completeness(setup, monkeypatch):
    from transitsieve.archive import run as archive_run
    from transitsieve.records.sealed import SealedLedger

    fake, _, store, cache = setup
    monkeypatch.setattr(archive_run, "client", lambda: httpx.Client(transport=fake.transport()))
    with archive_run.client() as c:
        catalogs.fetch_catalogs(fetcher(store, cache, c), scripts=True)
    store.put("Sample", archive_run.SAMPLE_KEY, {"stars": stars(), "catalogs": {
        k: store.get("ManifestItem", f"catalog/{k}").payload["sha256"]
        for k in ("koi", "stellar", "inj1-plti", "inj2-plti", "inj3-plti", "villanova-eb")
    }})
    sealed = SealedLedger(cache / "sealed")
    for st in stars():
        sealed.put("SampleLabel", f"{archive_run.SAMPLE_KEY}/{st['kic']}", {"stratum": "field", "row": {}})
        sealed.put("HostRows", f"{archive_run.SAMPLE_KEY}/{st['kic']}", {"real_on_host": False})

    with pytest.raises(SystemExit):
        archive_run.cmd_lc(cache, max_gb=-1.0, max_files=None)
    with pytest.raises(SystemExit):
        archive_run.cmd_lc(cache, max_gb=None, max_files=-1)

    # Fresh cache (no MAST listings cached yet) with --max-gb 0: listings still load, 0 FITS files fetched
    assert archive_run.cmd_lc(cache, max_gb=0.0, max_files=None) == 0
    assert store.get("FetchPlan", archive_run.SAMPLE_KEY).payload["files"] == 13
    assert all(store.get("ManifestItem", f"listing/{st['kic']}") is not None for st in stars())
    assert archive_run.cmd_verify(cache) == 1  # all 13 planned light curves still missing

    # --max-files 4 fetches 4 FITS light curves (listings do not consume the budget), verify still reports incomplete
    assert archive_run.cmd_lc(cache, max_gb=None, max_files=4) == 0
    lc_items = [r for r in store.records("ManifestItem") if r.key.startswith(("lc/", "inj1/"))]
    assert len(lc_items) == 4
    assert archive_run.cmd_verify(cache) == 1

    # Unrestricted resume fetches the remaining 9 files; verify now passes
    assert archive_run.cmd_lc(cache, max_gb=None, max_files=None) == 0
    assert archive_run.cmd_verify(cache) == 0
