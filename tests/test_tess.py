"""Phase 3, P3.1 and P3.2: the TESS archive worker on a fake MAST and NASA Exoplanet Archive (httpx.MockTransport)."""

import io
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import httpx
import numpy as np
import pytest
from astropy.io import fits

from fake_archive import _Stream
from transitsieve.archive import tess
from transitsieve.archive.fetch import Fetcher, VerifyError
from transitsieve.records import RecordStore

TIC_A, TIC_B = 150428135, 52368076
NAME = "tess2018206045859-s{s:04d}-{tic:016d}-0120-s_lc.fits"


def lc_bytes(tic: int, sector: int, *, ticid: int | None = None) -> bytes:
    h = fits.Header()
    h["TELESCOP"] = "TESS"
    h["TICID"] = tic if ticid is None else ticid
    h["SECTOR"] = sector
    h["DATA_REL"] = 7
    h["PROCVER"] = "spoc-3.3.37"
    t = np.arange(40, dtype=float)
    table = fits.BinTableHDU.from_columns([fits.Column("TIME", "D", array=t),
                                           fits.Column("PDCSAP_FLUX", "E", array=1 + 0 * t)], name="LIGHTCURVE")
    table.header["TIMEDEL"] = 2 / 1440
    buf = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(header=h), table]).writeto(buf, checksum=True)
    return buf.getvalue()


def streamed(data: bytes | str) -> httpx.Response:
    """A body streamed as from the network (a Response built from bytes counts as read already)."""
    data = data.encode() if isinstance(data, str) else data
    return httpx.Response(200, headers={"content-length": str(len(data))}, stream=_Stream(iter([data])))


class Fake:
    def __init__(self, coverage: dict[int, list[int]]):
        self.coverage = coverage  # sector -> TICs with a 2-min light curve
        self.wrong_ticid: set[str] = set()
        self.requests: list[str] = []

    def script(self, sector: int) -> str:
        lines = ["#!/bin/sh"]
        for tic in self.coverage.get(sector, []) + [999]:  # a star nobody asked for
            n = NAME.format(s=sector, tic=tic)
            lines.append(f"curl -C - -L -o {n} https://mast.example/Download/file/?uri=mast:TESS/product/{n}")
        return "\n".join(lines) + "\n"

    def handler(self, req: httpx.Request) -> httpx.Response:
        url = str(req.url)
        self.requests.append(url)
        if "tesscurl_sector_" in url:
            return streamed(self.script(int(url.split("tesscurl_sector_")[1].split("_")[0])))
        if url.startswith(tess.sources.TAP):
            q = parse_qs(urlparse(url).query)["query"][0]
            if " from toi " in q:
                rows = ["toi,tid,tfopwg_disp"] + [f'"{i}.01",{i},"PC"' for i in range(1000, 2000)]
            else:
                rows = ["pl_name,tic_id"] + [f'"P {i}","TIC {i}"' for i in range(100)]
            return streamed("\n".join(rows) + "\n")
        if url == tess.MAST_INVOKE:
            asked = json.loads(parse_qs(req.content.decode())["request"][0])["params"]["filters"][0]["values"]
            return streamed(json.dumps({"status": "COMPLETE",
                                        "data": [{"ID": int(t), "version": "20190415"} for t in asked]}))
        if "/product/" in url:
            name = url.rsplit("/", 1)[1]
            tic, sector = int(name.split("-")[2]), int(name.split("-")[1][1:])
            return streamed(lc_bytes(tic, sector, ticid=1 if url in self.wrong_ticid else None))
        return httpx.Response(404)


@pytest.fixture
def world(tmp_path):
    fake = Fake({1: [TIC_A, TIC_B], 2: [TIC_A], 3: [TIC_B]})
    http = httpx.Client(transport=httpx.MockTransport(fake.handler))
    store = RecordStore(tmp_path / "records")
    yield fake, Fetcher(tmp_path, store, http, sleep=lambda s: None), store, tmp_path
    http.close()


def test_catalogues_scripts_and_light_curves_are_fetched_under_the_tess_namespace(world):
    fake, f, store, root = world
    cats = tess.fetch_catalogs(f, [TIC_A, TIC_B])
    assert [r.state for r in cats] == ["fetched"] * 3
    assert cats[2].record["facts"] == {"rows": 2, "versions": ["20190415"]}
    scripts = tess.fetch_scripts(f, [1, 2, 3])
    items = tess.plan(scripts, {TIC_A, TIC_B})
    assert [(it.tic, it.sector) for it in items] == [(TIC_B, 1), (TIC_B, 3), (TIC_A, 1), (TIC_A, 2)]
    results = tess.fetch(f, items)
    assert {r.state for r in results} == {"fetched"}
    facts = results[0].record["facts"]
    assert facts["sector"] == 1 and facts["timedel_s"] == 120.0 and facts["checksum"]["PRIMARY"] == "ok"
    assert all(r.key.startswith("tess/") for r in store.records("ManifestItem"))
    assert not any("999" in it.key for it in items)
    again = tess.fetch(f, items)  # a second run re-verifies and reuses
    assert {r.state for r in again} == {"reused"}


def test_a_light_curve_of_another_star_is_refused_and_leaves_nothing(world):
    fake, f, store, root = world
    items = tess.plan(tess.fetch_scripts(f, [2]), {TIC_A})
    fake.wrong_ticid.add(items[0].url)
    with pytest.raises(VerifyError, match="TICID 1"):
        f.fetch(items[0].key, items[0].url, items[0].rel, product="tess_spoc_lc", version="sector 2",
                check=tess.check_lc(TIC_A, 2))
    assert not (root / items[0].rel).exists() and store.get("ManifestItem", items[0].key) is None


def test_a_script_line_of_another_sector_is_refused(tmp_path):
    p = tmp_path / "s.sh"
    n = NAME.format(s=4, tic=TIC_A)
    p.write_text(f"curl -C - -L -o {n} https://mast.example/x/{n}\n")
    with pytest.raises(VerifyError, match="sectors \\[4\\]"):
        tess._script_check(3)(p)


def test_a_kic_and_a_tic_with_the_same_number_are_read_back_apart(tmp_path):
    """P3.1: the TESS cache is a root of its own, and every TESS key starts with tess/."""
    kepler, tess_store = RecordStore(tmp_path / "cache" / "records"), RecordStore(tmp_path / "cache-tess" / "records")
    n = 150428135
    kepler.put("ManifestItem", f"lc/{n}/kplr.fits", {"mission": "Kepler"})
    tess_store.put("ManifestItem", tess.key("lc", n, "tess.fits"), {"mission": "TESS"})
    assert kepler.get("ManifestItem", f"lc/{n}/kplr.fits").payload == {"mission": "Kepler"}
    assert tess_store.get("ManifestItem", f"tess/lc/{n}/tess.fits").payload == {"mission": "TESS"}
    assert [r.key for r in tess_store.records("ManifestItem")] == [f"tess/lc/{n}/tess.fits"]
    assert all(not r.key.startswith("tess/") for r in kepler.records("ManifestItem"))


# P3.5: dossiers, sheets and leakage on TESS

@pytest.mark.parametrize("leak", ["at 2 min", "a 120 s cadence", "every 200 s", "the 10 min images", "10-minute",
                                  "the 20 s data", "TIC 150428135", "TOI-700", "sector 14", "S14", "BTJD 1450.2",
                                  "the TESS light curve", "an FFI"])
def test_a_tess_leak_in_a_dossier_is_caught(leak):
    from transitsieve.dossier import checks
    assert checks.text_leaks(f"# Signal HVRTZ-1\n\nThe dip seen in {leak} repeats.\n")


def test_plain_durations_and_hours_are_not_taken_for_a_cadence():
    from transitsieve.dossier import checks
    assert checks.text_leaks("Period 10.5 d, duration 2.1 h, depth 410 ppm, 12 transits with data.\n") == []


def test_the_report_verifier_refuses_tess_identifiers():
    from transitsieve.batch import verify
    for leak in ("TIC 150428135", "TIC150428135", "TOI-700", "toi 700.01"):
        assert verify.leaks(f"HVRTZ-1 looks like {leak}."), leak


def test_sectors_a_year_apart_are_drawn_side_by_side_and_close_ones_as_before():
    from transitsieve.dossier import sheet
    one = np.arange(0, 27, 2 / 1440)
    t = np.concatenate([one, one + 365, one + 392])  # a sector, a year's gap, two sectors in a row
    days, cuts = sheet.axis_days(t)
    assert len(cuts) == 1 and days[-1] - days[0] < 3 * 27 + sheet.CUT_SPACER_DAYS
    assert np.all(np.diff(days) > 0)
    near = np.concatenate([one, one + 28])  # a one-day gap stays as it is
    d2, c2 = sheet.axis_days(near)
    assert len(c2) == 0 and np.array_equal(d2, near - near[0])


def test_a_tess_sheet_with_a_cut_gap_passes_the_jpeg_checks():
    from transitsieve.dossier import checks, sheet
    rng = np.random.default_rng(3)
    one = np.arange(0, 20, 10 / 1440)
    t = np.concatenate([one, one + 400])
    flux = 1 + 2e-4 * rng.standard_normal(len(t))
    flux[np.abs(((t - 1.3 + 2.5) % 5.0) - 2.5) < 0.05] -= 1e-3
    x = sheet.SheetInput("HVRTZ-1", t, flux, np.ones_like(t), flux, np.full_like(t, 2e-4), np.zeros(len(t), bool),
                         5.0, 1.3, 0.1, 1000.0, 1000.0, 1000.0, 0.0)
    jpeg, _ = sheet.render(x)
    assert checks.jpeg_problems(jpeg) == []


def test_dossier_signals_of_keep_a_tess_and_a_kepler_method_apart(tmp_path):
    from transitsieve.analysis.run import record_key
    from transitsieve.blinding.run import signals_of
    tess_m, kep_m = {"name": "tess-0", "mission": "TESS"}, {"name": "tess-0"}
    store = RecordStore(tmp_path / "records")
    store.put("Signal", f"{record_key(tess_m, 700, 'tess')}/1", {"period": 1.0})
    store.put("Signal", f"{record_key(tess_m, 700, 'inj')}/1", {"period": 4.0})
    store.put("Signal", f"{record_key(kep_m, 700, 'dr25')}/1", {"period": 2.0})
    store.put("Signal", f"{record_key(tess_m, 700, 'inv')}/1", {"period": 3.0})
    got = signals_of(store, "tess-0")
    assert got == {(700, "tess"): [(1, {"period": 1.0})], (700, "inj"): [(1, {"period": 4.0})],
                   (700, "dr25"): [(1, {"period": 2.0})]}
    assert record_key(tess_m, 700, "inj") == "tess/tess-0/700/inj"
    assert record_key({"name": "kepler-5"}, 700, "dr25") == "kepler-5/700/dr25"


# P3.4: blind injections

def _sector_fits(tic: int, sector: int, t0: float, rng) -> bytes:
    h = fits.Header()
    h["TELESCOP"], h["TICID"], h["SECTOR"] = "TESS", tic, sector
    t = t0 + np.arange(0, 25, 2 / 1440)
    n = len(t)
    noise = (1 + 1e-4 * rng.standard_normal(n)) * 5000
    cols = [fits.Column("TIME", "D", array=t), fits.Column("PDCSAP_FLUX", "E", array=noise),
            fits.Column("PDCSAP_FLUX_ERR", "E", array=np.full(n, 0.5)), fits.Column("SAP_FLUX", "E", array=noise),
            fits.Column("QUALITY", "J", array=np.zeros(n, np.int32))]
    cols += [fits.Column(c, "E", array=np.zeros(n)) for c in ("MOM_CENTR1", "MOM_CENTR1_ERR", "MOM_CENTR2",
                                                                "MOM_CENTR2_ERR")]
    table = fits.BinTableHDU.from_columns(cols, name="LIGHTCURVE")
    table.header["TIMEDEL"] = 2 / 1440
    buf = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(header=h), table]).writeto(buf, checksum=True)
    return buf.getvalue()


CLARET_TSV = ("#\n#Title: a few rows of J/A+A/600/A30/tableab\n"
              "recno\tlogg\tTeff\tZ\tL/HP\taLSM\tbLSM\taPCM\tbPCM\tchi2\tType\tMod\n"
              " \t \tK\t \t \t \t \t \t \t \t \t \n"
              "--\t--\t--\t--\t--\t--\t--\t--\t--\t--\t--\t--\n"
              "1\t4.50\t5300\t0.0\t2.0\t0.4000\t0.2000\t0\t0\t0\tr\tPC\n"
              "2\t4.50\t5300\t0.0\t2.0\t0.9000\t0.9000\t0\t0\t0\tq\tPC\n"
              "3\t4.00\t6000\t0.0\t2.0\t0.3000\t0.2500\t0\t0\t0\tr\tPC\n"
              "4\t4.50\t6100\t0.0\t2.0\t0.2800\t0.2600\t0\t0\t0\tr\tPC\n")


@pytest.fixture
def inj_cache(tmp_path):
    import hashlib
    rng = np.random.default_rng(11)
    cache = tmp_path / "cache-tess"
    (cache / "catalogs").mkdir(parents=True)
    (cache / "catalogs" / "toi.csv").write_text('toi,tid\n"700.01",150428135\n')
    (cache / "catalogs" / "planets.csv").write_text('pl_name,tic_id\n"X b","TIC 52368076"\n')
    (cache / "catalogs" / "tic-fixture.json").write_text(json.dumps(
        {"data": [{"ID": 11, "rad": 0.9, "mass": 0.95, "Teff": 5310.0, "logg": 4.6},
                  {"ID": 12, "rad": 1.2, "mass": 1.1, "Teff": 6040.0, "logg": 4.2}]}))
    (cache / tess.CLARET_REL).write_text(CLARET_TSV)
    store = RecordStore(cache / "records")
    for tic in (11, 12):
        for sector, start in ((1, 1325.3), (2, 1354.1)):
            data = _sector_fits(tic, sector, start, rng)
            rel = f"lc/{tic}/tess-s{sector:04d}-{tic:016d}_lc.fits"
            (cache / rel).parent.mkdir(parents=True, exist_ok=True)
            (cache / rel).write_bytes(data)
            store.put("ManifestItem", tess.key("lc", tic, Path(rel).name),
                      {"path": rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
                       "product": "tess_spoc_lc", "facts": {"sector": sector, "timedel_s": 120.0}})
    store.put("Sample", "tess/fx", {"kind": "tess-inject-fixture",
                                    "stars": [{"tic": 11, "tasks": ["tess", "inj"]}, {"tic": 12, "tasks": ["tess", "inj"]}]})
    return cache


def _public_text(cache) -> str:
    return "\n".join(p.read_text() for p in (cache / "records").rglob("*") if p.is_file())


def test_injection_writes_the_model_into_the_copies_and_no_parameter_into_public_records(inj_cache):
    from transitsieve.analysis.read import files_of, read_star
    from transitsieve.analysis.run import load_method
    from transitsieve.controls import tess_inject
    from transitsieve.controls.inject import Injection, relative_flux
    from transitsieve.records.sealed import SealedLedger
    with pytest.raises(SystemExit, match="2 sectors, the configuration needs 3"):
        tess_inject.cmd_inject(inj_cache, Path("config/tess-inject.toml"), "tess/fx")
    cfg = inj_cache / "tess-inject-2.toml"  # the fixture's hosts have two sectors
    cfg.write_text(Path("config/tess-inject.toml").read_text().replace("min_sectors = 3", "min_sectors = 2"))
    assert tess_inject.cmd_inject(inj_cache, cfg, "tess/fx") == 0
    store = RecordStore(inj_cache / "records")
    sealed = SealedLedger(inj_cache / "sealed")
    method, _ = load_method(Path("config/method-tess-0.toml"))
    held = sealed.get("Injection", "tess/fx/11/inj").payload  # Claret's pair at the host's nearest grid point
    assert (held["record"]["u1"], held["record"]["u2"]) == (0.4, 0.2)
    assert held["limb_darkening"] == {"table": "claret2017", "grid": {"teff": 5300.0, "logg": 4.5}}
    text = _public_text(inj_cache)
    for tic in (11, 12):
        row = sealed.get("Injection", f"tess/fx/{tic}/inj").payload
        base, _ = read_star(inj_cache, files_of(store, tic, "tess"), method)
        injd, _ = read_star(inj_cache, files_of(store, tic, "inj"), method)
        inj = Injection(**{k: v for k, v in row["record"].items() if k != "model"})
        assert np.allclose(injd.flux / base.flux, relative_flux(base.time, inj), atol=2e-7)
        assert row["i_depth"] > 0 and row["i_dur"] > 0 and 1325.3 <= row["i_epoch"] < 1325.3 + row["i_period"]
        for k in ("i_period", "i_epoch", "i_dur", "i_depth", "i_dor", "i_ror", "i_b"):
            assert k not in text
            v = row[k]
            assert repr(v) not in text and f"{v:.6g}" not in text, k
        item = store.get("InjectItem", f"tess/fx/{tic}/inj").payload
        from transitsieve.records import digest
        assert item["commitment"] == digest(row)
    seed = sealed.get("InjectionSeed", "tess/fx").payload["seed"]
    assert str(seed) not in text
    before = sorted(store.get("InjectItem", f"tess/fx/{t}/inj").payload["commitment"] for t in (11, 12))
    assert tess_inject.cmd_inject(inj_cache, cfg, "tess/fx") == 0  # a rerun writes the same bytes and records
    assert before == sorted(store.get("InjectItem", f"tess/fx/{t}/inj").payload["commitment"] for t in (11, 12))


def test_injection_refuses_a_cohort_without_pinned_catalogues_and_a_known_host(inj_cache, tmp_path):
    from transitsieve.controls import tess_inject
    store = RecordStore(inj_cache / "records")
    store.put("Sample", "tess/cohort", {"kind": "tess-field", "stars": [{"tic": 11, "tasks": ["inj"]}]})
    with pytest.raises(SystemExit, match="pinned"):
        tess_inject.cmd_inject(inj_cache, Path("config/tess-inject.toml"), "tess/cohort")
    store.put("Sample", "tess/bad", {"kind": "tess-inject-fixture", "stars": [{"tic": 150428135, "tasks": ["inj"]}]})
    with pytest.raises(SystemExit, match="TOI"):
        tess_inject.cmd_inject(inj_cache, Path("config/tess-inject.toml"), "tess/bad")
    bad = tmp_path / "no-ld.toml"
    bad.write_text('kind = "tess-inject"\nperiod = [1, 2]\nror = [0.01, 0.02]\nb_max = 0.5\nsupersample = 5\n')
    with pytest.raises(SystemExit, match="u1"):
        tess_inject.cmd_inject(inj_cache, bad, "tess/fx")


def test_the_fixture_rule_skips_known_hosts_and_does_not_depend_on_script_order(tmp_path):
    a, b = tmp_path / "a.sh", tmp_path / "b.sh"
    line = lambda tic, s: (f"curl -C - -L -o tess2018206045859-s{s:04d}-{tic:016d}-0120-s_lc.fits "
                           f"https://mast.stsci.edu/x/{tic}\n")
    a.write_text("".join(line(t, 1) for t in (5, 6, 7, 8, 9)))
    b.write_text("".join(line(t, 2) for t in (9, 8, 7, 6)))
    got = tess.fixture_tics([a, b], {7}, 2, "fx")
    assert len(got) == 2 and 7 not in got and 5 not in got
    b.write_text("".join(line(t, 2) for t in (6, 8, 9)))
    assert tess.fixture_tics([b, a], {7}, 2, "fx") == got


def test_injected_periods_fit_three_transits_in_the_span():
    from transitsieve.controls import tess_inject
    cfg, _ = tess_inject.load_config(Path("config/tess-inject.toml"))
    assert tess_inject.period_range(cfg, 81.0) == (0.5, 27.0)  # three sectors: at most T/3
    assert tess_inject.period_range(cfg, 1000.0) == (0.5, 100.0)  # the search range caps a long span
    assert tess_inject.period_range(cfg, 1.0) == (0.5, 0.5)  # never below the lower end
    with pytest.raises(ValueError):
        tess_inject.period_range(cfg, None)
    short, _ = tess_inject.load_config(Path("config/tess-inject-short.toml"))
    assert tess_inject.period_range(short, None) == (0.5, 10.0)  # fixtures without the key keep their draws
    rng = np.random.default_rng(1)
    for _ in range(200):
        inj = tess_inject.draw_tess(rng, 1325.0, {"ld": (0.3, 0.2)}, cfg, 120 / 86400, span=60.0)
        assert 0.5 <= inj.period <= 20.0 and 0.01 <= inj.ror <= 0.1


def test_claret_pair_takes_the_nearest_grid_point(tmp_path):
    table = tmp_path / "claret.tsv"
    table.write_text(CLARET_TSV)
    assert tess.claret_pair(table, "PC", "r", 5310, 4.6)[:2] == (0.4, 0.2)  # the r rows only, not q
    a, b, grid = tess.claret_pair(table, "PC", "r", 6040, 4.2)  # 0.4^2+0.4^2 to 6000/4.0 against 0.6^2+0.6^2
    assert (a, b, grid) == (0.3, 0.25, {"teff": 6000.0, "logg": 4.0})
    with pytest.raises(ValueError):
        tess.claret_pair(table, "PD", "r", 5000, 4.5)



def test_a_tess_scramble_moves_every_sector_and_keeps_its_data():
    from transitsieve.analysis.read import Series
    from transitsieve.controls.transforms import scramble, tess_order
    from transitsieve.records.seeds import stream
    sectors = [1, 2, 4, 7]
    order = tess_order(stream(5, "scramble/42"), sectors)
    assert sorted(order) == sectors and all(a != b for a, b in zip(order, sectors))
    assert order == tess_order(stream(5, "scramble/42"), sectors)
    with pytest.raises(ValueError):
        tess_order(stream(5, "x"), [3])
    t, q, f = [], [], []
    for k, sec in enumerate(sectors):
        n = 50 + 10 * k  # sectors of different lengths
        t.append(1325.0 + 27.4 * (sec - 1) + np.arange(n) * 120 / 86400)
        q.append(np.full(n, sec, np.int16))
        f.append(1.0 + 0.001 * sec + np.zeros(n))
    t, q, f = np.concatenate(t), np.concatenate(q), np.concatenate(f)
    z = np.zeros_like(t)
    s = Series(t, f, z + 1e-3, f, z, z, z, z, q, {}, [])
    out = scramble(s, order)
    assert np.all(np.diff(out.time) > 0)
    for sec in sectors:  # each block keeps its flux and its cadence spacing
        mine = out.quarter == sec
        assert mine.sum() == (q == sec).sum() and np.allclose(out.flux[mine], 1.0 + 0.001 * sec)
        assert np.allclose(np.diff(out.time[mine]), 120 / 86400)
    first = out.quarter[0]
    assert first == order[0] != sectors[0]  # the first position now holds the order's first sector
