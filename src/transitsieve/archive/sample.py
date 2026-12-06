"""The 40-star test sample, drawn from the cached catalogues by a named seed stream (implementation plan T1).

Four anchors (a confirmed planet, a real eclipsing binary, an INJ1 injection in the acceptance group, a quiet star),
the other 36 stratified by the pilot plan's sampling fractions without its 10% reserve: INJ1 10 (spread over the
expected-MES bins), confirmed planets 2, INJ2 2, INJ3 4, KOI-free field stars 18 (the inverted and scrambled controls
are made from ordinary curves, so they count with the field). Every star is drawn once, needs at least
`MIN_QUARTERS` quarters, and goes to the *development* split: stars looked at now never enter the sealed group.

The stratum of a star and the catalogue row it came from are labels: they go to the sealed ledger (`SampleLabel`).
The public `Sample` record lists the stars and the products to fetch for each, nothing more.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np

from ..records.seeds import stream, stream_entropy

STREAM = "sample-40"
MIN_QUARTERS = 14
PERIOD = (0.5, 100.0)  # the Kepler pilot's search range (days)
MES_BINS = (0.0, 7.1, 10.0, 20.0, float("inf"))
REST = {"inj1": 10, "confirmed": 2, "inj2": 2, "inj3": 4, "field": 18}
PRODUCTS = {"planet": ["dr25-llc"], "eb": ["dr25-llc"], "quiet": ["dr25-llc"], "confirmed": ["dr25-llc"],
            "field": ["dr25-llc"], "inj1": ["dr25-llc", "inj1"], "inj2": ["dr25-llc", "inj2"],
            "inj3": ["dr25-llc", "inj3"]}


@dataclass(frozen=True)
class Drawn:
    kic: int
    stratum: str  # planet, eb, inj1-anchor, quiet, or a key of REST
    row: dict[str, Any]  # the catalogue row that made it eligible

    @property
    def products(self) -> list[str]:
        return PRODUCTS[self.stratum.removesuffix("-anchor")]


def _quarters(st: dict[str, Any]) -> int:
    q = st.get("st_quarters")
    return str(q).count("1") if q is not None else 0


def _in_range(p: Any) -> bool:
    return isinstance(p, (int, float)) and PERIOD[0] <= p <= PERIOD[1]


def draw(*, master: int, koi: list[dict], stellar: list[dict], inj1: list[dict], inj2: list[dict],
         inj3: list[dict], eb: list[dict]) -> list[Drawn]:
    rng = stream(master, STREAM)
    stars = {s["kepid"]: s for s in stellar if _quarters(s) >= MIN_QUARTERS}
    koi_stars = {k["kepid"] for k in koi}
    eb_stars = {e["KIC"] for e in eb}
    taken: set[int] = set()
    out: list[Drawn] = []

    def pick(stratum: str, rows: list[dict], kic_of: Callable[[dict], int], n: int, ok: Callable[[dict], bool]):
        pool = sorted((r for r in rows if kic_of(r) in stars and kic_of(r) not in taken and ok(r)), key=kic_of)
        # one row per star: the first by the catalogue's order (a star may carry several KOIs)
        seen, unique = set(), []
        for r in pool:
            if kic_of(r) not in seen:
                seen.add(kic_of(r))
                unique.append(r)
        if len(unique) < n:
            raise ValueError(f"{stratum}: {len(unique)} eligible stars, {n} needed")
        for i in sorted(rng.choice(len(unique), size=n, replace=False)):
            r = unique[int(i)]
            taken.add(kic_of(r))
            out.append(Drawn(kic_of(r), stratum, r))

    kepid, kic = (lambda r: r["kepid"]), (lambda r: r["KIC_ID"])
    confirmed = lambda r: (r["koi_disposition"] == "CONFIRMED" and _in_range(r["koi_period"])
                           and r["koi_model_snr"] is not None and r["koi_model_snr"] >= 10)
    on_target = lambda r: (r["Offset_from_source"] == 0 and r["EB_injection"] == 0 and _in_range(r["i_period"])
                           and r["N_Transit"] is not None and r["N_Transit"] >= 3)
    field = lambda r: r["kepid"] not in koi_stars and r["kepid"] not in eb_stars

    # the anchors
    pick("planet", koi, kepid, 1, confirmed)
    pick("eb", eb, lambda r: r["KIC"], 1,
         lambda r: _in_range(r["period"]) and r["morph"] is not None and 0 <= r["morph"] < 0.7)
    pick("inj1-anchor", inj1, kic, 1, lambda r: on_target(r) and r["Expected_MES"] is not None and r["Expected_MES"] >= 10)
    pick("quiet", stellar, kepid, 1, lambda r: field(r) and r["ntce"] == 0)
    # the rest, stratified
    per_bin = np.diff(np.linspace(0, REST["inj1"], len(MES_BINS)).round()).astype(int)  # 10 over 4 bins: 2,3,2,3
    for (lo, hi), n in zip(zip(MES_BINS, MES_BINS[1:]), per_bin):
        pick("inj1", inj1, kic, int(n),
             lambda r, lo=lo, hi=hi: on_target(r) and r["Expected_MES"] is not None and lo <= r["Expected_MES"] < hi)
    pick("confirmed", koi, kepid, REST["confirmed"], confirmed)
    pick("inj2", inj2, kic, REST["inj2"], lambda r: r["Offset_from_source"] == 1 and _in_range(r["i_period"]))
    pick("inj3", inj3, kic, REST["inj3"], lambda r: r["EB_injection"] == 1 and _in_range(r["i_period"]))
    pick("field", stellar, kepid, REST["field"], field)
    return out


def sample_record(master: int, drawn: list[Drawn]) -> dict[str, Any]:
    """The public record: how it was drawn and what to fetch, without the strata."""
    return {
        "stream": STREAM, "entropy": f"{stream_entropy(master, STREAM):064x}", "split": "development",
        "rules": {"min_quarters": MIN_QUARTERS, "period_days": list(PERIOD), "mes_bins": list(MES_BINS[:-1]),
                  "rest": REST},
        "stars": [{"kic": d.kic, "products": d.products} for d in sorted(drawn, key=lambda d: d.kic)],
    }


def host_rows(kics: list[int], *, koi: list[dict], inj1: list[dict], inj2: list[dict], inj3: list[dict],
              eb: list[dict]) -> dict[int, dict[str, Any]]:
    """Every catalogue row on each sampled star, for the sealed ledger (`HostRows`): all its KOIs, its EB entry, its
    INJ1/2/3 rows (INJ3 has two per star: the primary and secondary eclipse, one period). The pilot plan asks that a
    real planet or binary already on an injection host be labelled apart from the injected train; `real_on_host`
    marks those stars, and the evaluator (T6) matches the trains by period and epoch."""
    want = set(kics)
    out: dict[int, dict[str, Any]] = {k: {"koi": [], "eb": [], "inj1": [], "inj2": [], "inj3": []} for k in want}
    for name, rows, kic_of in (("koi", koi, "kepid"), ("eb", eb, "KIC"), ("inj1", inj1, "KIC_ID"),
                               ("inj2", inj2, "KIC_ID"), ("inj3", inj3, "KIC_ID")):
        for r in rows:
            if r[kic_of] in want:
                out[r[kic_of]][name].append(r)
    for rows in out.values():
        injected = any(rows[f"inj{n}"] for n in (1, 2, 3))
        rows["real_on_host"] = injected and bool(rows["koi"] or rows["eb"])
    return out
