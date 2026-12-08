"""A fake of the four archives for the archive worker's tests, on httpx.MockTransport.

Responses follow the formats recorded on 2026-12-06 (archive/sources.py): TAP CSV, the IPAC `plti` tables, the wget
scripts, the MAST directory listing, the Villanova form; the FITS files are tiny light curves made by astropy with
their checksums. The fake counts requests, the downloads running at once, and can cut a response in the middle.
"""

from __future__ import annotations

import functools
import io
import re
import threading
import time
from urllib.parse import parse_qs

import httpx
import numpy as np
from astropy.io import fits

from transitsieve.archive import sources

QUARTERS = {1: "2009166043257", 2: "2009259160929", 3: "2009350155506", 4: "2010078095331"}


@functools.cache  # astropy dates each CHECKSUM card to the second: a file is made once, as an archive's file is fixed
def lc_bytes(kic: int, quarter: int, *, data_rel: int | None = 25, rows: int = 50) -> bytes:
    h = fits.Header()
    h["TELESCOP"] = "Kepler"
    h["KEPLERID"] = kic
    h["QUARTER"] = quarter
    if data_rel is not None:
        h["DATA_REL"] = data_rel
    t = np.arange(rows, dtype=float)
    table = fits.BinTableHDU.from_columns([fits.Column("TIME", "D", array=t),
                                           fits.Column("PDCSAP_FLUX", "E", array=1 + 0 * t)], name="LIGHTCURVE")
    buf = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(header=h), table]).writeto(buf, checksum=True)
    return buf.getvalue()


def plti(run: int, rows: list[dict]) -> str:
    cols = ["KIC_ID", "Sky_Group", "i_period", "i_epoch", "N_Transit", "i_depth", "i_dur", "EB_injection",
            "Offset_from_source", "Expected_MES"]
    out = [f"\\runtype = INJ{run}", "\\", f"\\nrows = {len(rows)}", "\\",
           "|" + "|".join(cols) + "|", "|" + "|".join("float" for _ in cols) + "|"]
    out += ["   ".join(str(r.get(c, "null")) for c in cols) for r in rows]
    return "\n".join(out) + "\n"


class FakeArchive:
    def __init__(self, *, koi, stellar, inj, eb, stars: dict[int, list[int]], injected: dict[int, dict[int, list[int]]],
                 delay: float = 0.0):
        self.koi, self.stellar, self.inj, self.eb = koi, stellar, inj, eb
        self.stars, self.injected, self.delay = stars, injected, delay
        self.requests: list[str] = []
        self.cut: set[str] = set()  # URLs whose next response breaks off in the middle
        self.changed: dict[str, bytes] = {}  # URLs that now answer other bytes
        self.down: dict[str, int] = {}  # URLs whose next n requests drop the connection without an answer
        self.wrong_release: set[str] = set()
        self.active = self.peak = 0
        self._lock = threading.Lock()
        self.token = "tok123"
        self.compress_tap = False  # the real TAP server gzips its answer unless asked for identity

    def transport(self) -> httpx.MockTransport:
        return httpx.MockTransport(self.handle)

    def _csv(self, rows: list[dict]) -> str:
        cols = list(rows[0])
        return ",".join(cols) + "\n" + "\n".join(",".join("" if r[c] is None else str(r[c]) for c in cols) for r in rows) + "\n"

    def script(self, run: int) -> str:
        lines = ["#!/bin/sh", "#"]
        for q in sorted({q for per in self.injected.get(run, {}).values() for q in per}):
            for kic, qs in sorted(self.injected[run].items()):
                if q in qs:
                    name = f"kplr{kic:09d}-{QUARTERS[q]}_INJECTED-inj{run}_llc.fits.gz"
                    lines.append(f"wget -O {name} {sources.SIMULATED}///light_curves//injected-light-curves-dr25-inj{run}/q{q}/{name} -a x.log")
        return "\n".join(lines) + "\n"

    def body(self, request: httpx.Request) -> tuple[int, bytes]:
        url = str(request.url)
        if url.startswith(sources.TAP):
            q = parse_qs(request.url.query.decode())["query"][0]
            return 200, self._csv(self.koi if sources.KOI_TABLE in q else self.stellar).encode()
        if url == sources.VILLANOVA:
            if request.method == "GET":
                return 200, f"<input type='hidden' name='csrfmiddlewaretoken' value='{self.token}' />".encode()
            form = parse_qs(request.content.decode())
            if form.get("csrfmiddlewaretoken") != [self.token] or form.get("format") != ["file_csv"]:
                return 403, b"forbidden"
            head = "##\n## Kepler Eclipsing Binary Catalog\n## Revision Date (Y/M/D): Aug. 8, 2019, 2:28 p.m.\n##\n"
            cols = ["KIC", "period", "morph"]
            return 200, (head + "#" + ",".join(cols) + ",\n" + "".join(
                ",".join(str(r[c]) for c in cols) + ",\n" for r in self.eb)).encode()
        m = re.search(r"kplr_dr25_inj(\d)_plti\.txt$", url)
        if m:
            return 200, plti(int(m.group(1)), self.inj[int(m.group(1))]).encode()
        m = re.search(r"injected-light-curves-dr25-inj(\d)\.bat$", url)
        if m:
            return 200, self.script(int(m.group(1))).encode()
        m = re.search(r"/(\d{9})/$", url)
        if m and url.startswith(sources.MAST_LC):
            kic = int(m.group(1))
            if kic not in self.stars:
                return 404, b""
            links = "".join(f'<a href="kplr{kic:09d}-{QUARTERS[q]}_llc.fits">x</a>' for q in self.stars[kic])
            return 200, f"<html>{links}</html>".encode()
        m = re.search(r"kplr(\d{9})-(\d{13})_(llc\.fits|INJECTED-inj\d_llc\.fits\.gz)$", url)
        if m:
            kic, stamp = int(m.group(1)), m.group(2)
            q = next(k for k, v in QUARTERS.items() if v == stamp)
            if url in self.changed:
                return 200, self.changed[url]
            if m.group(3).startswith("INJECTED"):
                import gzip
                return 200, gzip.compress(lc_bytes(kic, q), mtime=0)
            return 200, lc_bytes(kic, q, data_rel=24 if url in self.wrong_release else 25)
        return 404, b""

    def handle(self, request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        with self._lock:
            self.requests.append(url)
            self.active += 1
            self.peak = max(self.peak, self.active)
        try:
            with self._lock:
                drop = self.down.get(url, 0) > 0
                if drop:
                    self.down[url] -= 1
            if drop:
                raise httpx.RemoteProtocolError("Server disconnected without sending a response.", request=request)
            if self.delay and "fits" in url:
                time.sleep(self.delay)
            status, data = self.body(request)
        finally:
            with self._lock:
                self.active -= 1
        if url in self.cut:
            self.cut.discard(url)
            half = data[: len(data) // 2]

            def broken():
                yield half
                raise httpx.ReadError("connection reset", request=request)
            return httpx.Response(status, headers={"content-length": str(len(data))}, stream=_Stream(broken()))
        headers = {}
        if self.compress_tap and url.startswith(sources.TAP):
            import gzip
            data, headers = gzip.compress(data), {"content-encoding": "gzip"}
        # a streamed body, as from the network (a Response built from bytes counts as read already)
        return httpx.Response(status, headers={"content-length": str(len(data)), **headers}, stream=_Stream(iter([data])))


class _Stream(httpx.SyncByteStream):
    def __init__(self, it):
        self.it = it

    def __iter__(self):
        yield from self.it
