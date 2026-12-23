"""The Gaia DR4 archive worker of Phase 4: identity, epoch photometry, error renormalisation and time.

- **Identity.** The TIC carries Gaia DR2 ids. DR2 → DR3 by `gaiadr3.dr2_neighbourhood`, DR3 → DR4 by
  `gaiadr4.dr3_neighbourhood`; each hop must be unique (one row, or one `probable_match` in DR4's table), else the star
  is unresolved. Every hop is returned with its angular distance and magnitude difference.
- **Epoch photometry** from the data server (`RETRIEVAL_TYPE=EPOCH_PHOTOMETRY`, CSV), one row per field-of-view
  transit (DR4 data model, epoch_photometry).
- **Errors.** DR4's known issue "renormalisation needed for the error of the epoch photometry" (2 December 2026): the
  published additional flux error per G magnitude bin (`AdditionalErrorsGfov.csv` of
  `gaia-dr4-coefficients-for-photometric-error-renormalization.zip`, ESA/Gaia/DPAC/CU5) is added in quadrature. Checked
  on HD 209458 (G 7.5): the additional error, 0.14 % of the flux, matches the robust scatter of its visits, 0.125 %.
- **Time.** `g_obs_time` is BJD_TCB − 2455197.5; TCB → TDB by the IAU 2006 rate; BTJD = BJD_TDB − 2457000.

Every response is kept under `<cache>/gaia/` by the sha256 of its request, so a run can be repeated offline and every
judgment traces to the bytes it read. For a sealed star the cache, like its results, is local only.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import time
from pathlib import Path
from typing import Any

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DATA = "https://gea.esac.esa.int/data-server/data"
RENORM_ZIP = ("https://anonftp.cosmos.esa.int/pub/GAIA_PUBLIC_DATA/Gaia_DR4/"
              "gaia-dr4-coefficients-for-photometric-error-renormalization.zip")
RENORM_SHA256 = "5f77c4e58643d855f63cd8d1894b8c5bfc169fa9c2eafd85fc6308885cb1fd3f"
GAIA_T0 = 2455197.5  # g_obs_time: BJD in TCB minus this (DR4 data model)
L_B = 1.550519768e-8  # dTCB/dTDB - 1, IAU 2006 Resolution B3
T_TDB0 = 2443144.5003725  # JD at which TCB and TDB coincide
BTJD0 = 2457000.0


def gaia_to_btjd(t: float) -> float:
    """A Gaia time (BJD_TCB − 2455197.5) as BTJD (BJD_TDB − 2457000). Pure."""
    jd_tcb = t + GAIA_T0
    return jd_tcb - L_B * (jd_tcb - T_TDB0) - BTJD0


EPOCH_COLUMNS = ("g_obs_time", "g_flux", "g_flux_error", "g_n_obs", "transit_proc_flags")


def with_columns(body: bytes, columns: tuple[str, ...], who: str) -> bytes:
    """`body` when it is a CSV table holding `columns`; ValueError otherwise. Pure."""
    if not set(columns) <= set(next(csv.reader(io.StringIO(body.decode())), [])):
        raise ValueError(f"the {who} answered without the table asked for")
    return body


class Archive:
    """The two services, through a cache keyed by the request. `client` is an httpx.Client (tests pass a fake)."""

    def __init__(self, cache: Path, client: Any, pause_s: float = 0.2, waits_s: tuple[float, ...] = (30, 60, 120, 300, 600)):
        self.root = Path(cache) / "gaia"
        self.client, self.pause, self.waits = client, pause_s, waits_s
        self.calls = 0  # requests that went to the network

    def _send(self, call) -> bytes:
        """The body of `call()`; a server error (5xx), "too many requests" (429) or a broken connection is retried
        after each of `waits`, any other failure raises at once."""
        import httpx

        for wait in (*self.waits, None):
            try:
                r = call()
                r.raise_for_status()
                return r.content
            except (httpx.TransportError, httpx.HTTPStatusError) as e:
                status = e.response.status_code if isinstance(e, httpx.HTTPStatusError) else 503
                if wait is None or (status < 500 and status != 429):
                    raise
                time.sleep(wait)
        raise AssertionError("unreachable")

    def _cached(self, kind: str, key: str, fetch) -> bytes:
        h = hashlib.sha256(key.encode()).hexdigest()
        p = self.root / kind / h[:2] / f"{h}.bin"
        if p.exists():
            return p.read_bytes()
        data = fetch()
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".part")
        tmp.write_bytes(data)
        tmp.replace(p)
        (p.with_suffix(".json")).write_text(json.dumps({"request": key, "bytes": len(data),
                                                         "sha256": hashlib.sha256(data).hexdigest(),
                                                         "when": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}))
        self.calls += 1
        time.sleep(self.pause)
        return data

    def adql(self, query: str, columns: tuple[str, ...]) -> list[dict[str, str]]:
        """The rows of a query whose CSV header must hold `columns`: an error text under status 200, in any form, is no
        empty result. Checked before an answer is cached and again when it is read from the cache."""
        def checked(body: bytes) -> bytes:
            return with_columns(body, columns, "TAP service")

        data = checked(self._cached("tap", query, lambda: checked(self._send(lambda: self.client.post(
            TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query})))))
        return list(csv.DictReader(io.StringIO(data.decode())))

    def epoch_photometry(self, source_id: int) -> list[dict[str, str]]:
        """The visits; [] for an empty body, the data server's answer for an id without epoch photometry (seen
        2026-12-23). Any other body must hold the columns the judgment reads, also when it comes from the cache."""
        params = {"ID": f"Gaia DR4 {source_id}", "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY", "FORMAT": "csv",
                  "RELEASE": "Gaia DR4"}

        def checked(body: bytes) -> bytes:
            return with_columns(body, EPOCH_COLUMNS, "data server") if body else body

        data = checked(self._cached("epoch", json.dumps(params, sort_keys=True), lambda: checked(self._send(
            lambda: self.client.get(DATA, params=params)))))
        return list(csv.DictReader(io.StringIO(data.decode())))

    def renorm_table(self) -> list[tuple[float, float, float]]:
        """(lo, hi, additional flux error) per G magnitude bin, from the published zip (its sha256 checked)."""
        import zipfile

        def get():
            return pinned(self._send(lambda: self.client.get(RENORM_ZIP)))

        def pinned(data):
            if hashlib.sha256(data).hexdigest() != RENORM_SHA256:
                raise ValueError("the renormalisation coefficients are not the pinned file")
            return data
        data = pinned(self._cached("aux", RENORM_ZIP, get))
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            name = next(n for n in z.namelist() if n.endswith("AdditionalErrorsGfov.csv") and "__MACOSX" not in n)
            rows = list(csv.DictReader(io.StringIO(z.read(name).decode())))
        return [(float(r["gfov_mag_lo"]), float(r["gfov_mag_hi"]), float(r["AdditionalFluxError"])) for r in rows]


def additional_error(table: list[tuple[float, float, float]], g_mag: float) -> float:
    """The additional flux error of the bin holding `g_mag`, the edge bins beyond the table's range. Pure."""
    for lo, hi, e in table:
        if lo <= g_mag < hi:
            return e
    return table[0][2] if g_mag < table[0][0] else table[-1][2]


def resolve(archive: Archive, dr2_id: int) -> dict[str, Any]:
    """DR2 → DR3 → DR4. `{"dr4": id or None, "why": ..., "hops": [...]}`; None when a hop is not unique."""
    out: dict[str, Any] = {"dr2": dr2_id, "hops": []}
    a = archive.adql(f"SELECT dr2_source_id, dr3_source_id, angular_distance, magnitude_difference "
                     f"FROM gaiadr3.dr2_neighbourhood WHERE dr2_source_id = {int(dr2_id)}",
                     ("dr2_source_id", "dr3_source_id", "angular_distance", "magnitude_difference"))
    out["hops"].append({"table": "gaiadr3.dr2_neighbourhood", "rows": a})
    if len(a) != 1:
        return out | {"dr4": None, "why": f"DR2 to DR3: {len(a)} matches"}
    dr3 = int(a[0]["dr3_source_id"])
    b = archive.adql(f"SELECT source_id, dr3_source_id, angular_distance, magnitude_difference, probable_match "
                     f"FROM gaiadr4.dr3_neighbourhood WHERE dr3_source_id = {dr3}",
                     ("source_id", "dr3_source_id", "angular_distance", "magnitude_difference", "probable_match"))
    out["hops"].append({"table": "gaiadr4.dr3_neighbourhood", "rows": b})
    probable = [r for r in b if str(r.get("probable_match")).lower() in ("true", "1", "t")]
    pick = probable if len(b) > 1 else b
    if len(pick) != 1:
        return out | {"dr4": None, "why": f"DR3 to DR4: {len(b)} matches, {len(probable)} probable"}
    return out | {"dr3": dr3, "dr4": int(pick[0]["source_id"]), "why": None}


def source(archive: Archive, dr4_id: int) -> dict[str, str]:
    rows = archive.adql(f"SELECT source_id, ra, dec, ref_epoch, pmra, pmdec, phot_g_mean_mag, phot_g_n_obs "
                        f"FROM gaiadr4.gaia_source WHERE source_id = {int(dr4_id)}",
                        ("source_id", "ra", "dec", "ref_epoch", "pmra", "pmdec", "phot_g_mean_mag", "phot_g_n_obs"))
    return rows[0] if rows else {}


def neighbours(archive: Archive, ra: float, dec: float, radius_arcsec: float) -> list[dict[str, str]]:
    """The DR4 sources within `radius_arcsec`, the star itself included, brightest first."""
    r = radius_arcsec / 3600
    return archive.adql(f"SELECT source_id, ra, dec, phot_g_mean_mag, DISTANCE(POINT(ra,dec), POINT({ra},{dec}))*3600 "
                        f"AS sep FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE({ra},{dec},{r})) "
                        f"ORDER BY phot_g_mean_mag", ("source_id", "ra", "dec", "phot_g_mean_mag", "sep"))


def known(archive: Archive, dr4_id: int) -> dict[str, list]:
    """Gaia's own candidate catalogues for the source."""
    return {"gaia_exoplanet_candidates": archive.adql(
                f"SELECT * FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id = {int(dr4_id)}", ("source_id",)),
            "vari_planetary_transit": archive.adql(
                f"SELECT source_id FROM gaiadr4.vari_planetary_transit WHERE source_id = {int(dr4_id)}", ("source_id",))}
