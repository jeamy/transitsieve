"""Phase 3, P3.1 and P3.2: the TESS archive worker on a fake MAST and NASA Exoplanet Archive (httpx.MockTransport)."""

import io
import json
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
