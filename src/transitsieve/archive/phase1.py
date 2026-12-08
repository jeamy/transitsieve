"""The Phase 1 sample and its split by star (pilot plan, Phase 1; implementation plan T6).

Decided with the user (2026-12-08), all of it in `config/sample-phase1.toml`, whose SHA-256 the public `Sample`
record carries:

- **Size and strata.** N stars, of them the reserve's share; the rest by the pilot plan's fractions (INJ1 25 %,
  confirmed planets 5 %, INJ2 5 %, INJ3 10 %, KOI- and EB-free field stars 30 %, inverted 7.5 %, scrambled 7.5 %). The
  reserve is drawn from the same strata: each stratum gets N * fraction / (1 - reserve) stars, a tenth of them reserve.
- **One curve per star.** An injection host brings only its injected curve (the host's own signals are in it, and the
  evaluator labels them as `host` trains), a field or confirmed star its DR25 curve, a control star only its control
  (built from its DR25 curve). No star appears twice, and none of the 40 development stars of `sample-40`.
- **INJ1 by signal strength and period.** Expected-MES bins with fixed weights, inside each bin equal thirds over the
  period bins; a cell with too few stars gives all it has and its shortfall goes in equal parts to the bin's other
  cells. The observed-event count follows from the period and is reported, not drawn on.
- **Physical references only.** An injection is drawn only when `eligibility.physical` accepts it (duration at most
  30 h, a/R* > 1 + Rp/R*): the evaluator would put the others aside anyway.
- **The split by star**, inside each stratum (inside each INJ1 cell): the reserve first, the rest 60/20/20 to
  `development`, `threshold` and `sealed`, by the largest remainder, from a seed stream of its own.

The split, the strata and the catalogue rows are labels: they go to the sealed ledger (`SplitAssignment`,
`SampleLabel`, `HostRows`, keyed `<sample>/<kic>`). The public record lists each star's products and its one task
(the curve variant), which the file paths of its downloads show anyway, and nothing else.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np

from ..evaluate.eligibility import physical
from ..records.seeds import stream
from .sample import MIN_QUARTERS, PERIOD, _in_range, _quarters

STRATA = ("inj1", "confirmed", "inj2", "inj3", "field", "inv", "scr")
SPLITS = ("development", "threshold", "sealed")
PRODUCT = {"inj1": "inj1", "inj2": "inj2", "inj3": "inj3"}


@dataclass(frozen=True)
class Star:
    kic: int
    stratum: str
    cell: str  # the split group: the stratum, or the INJ1 cell "mes <lo>-<hi> p <lo>-<hi>"
    row: dict[str, Any]
    split: str = ""
    task: str = ""

    @property
    def products(self) -> list[str]:
        return [PRODUCT[self.stratum]] if self.stratum in PRODUCT else ["dr25-llc"]


def largest_remainder(total: int, weights: list[float]) -> list[int]:
    w = np.asarray(weights, dtype=float)
    exact = total * w / w.sum()
    out = np.floor(exact).astype(int)
    for i in np.argsort(-(exact - out), kind="stable")[: total - int(out.sum())]:
        out[i] += 1
    return [int(x) for x in out]


def stratum_sizes(n: int, fractions: dict[str, float]) -> dict[str, int]:
    """Stars a stratum gets, reserve included: n * fraction / (1 - reserve), summing to n."""
    names = list(STRATA)
    if abs(sum(fractions[s] for s in names) + fractions["reserve"] - 1) > 1e-9:
        raise ValueError("the fractions do not sum to 1")
    return dict(zip(names, largest_remainder(n, [fractions[s] for s in names])))


def cell_targets(n: int, available: list[int]) -> list[int]:
    """Equal shares over the cells; a cell short of stars gives what it has, the rest goes evenly to the others."""
    target, left = [0] * len(available), n
    while left:
        open_ = [i for i in range(len(available)) if target[i] < available[i]]
        if not open_:
            raise ValueError(f"{left} stars more than the cells hold")
        for i, k in zip(open_, largest_remainder(left, [1.0] * len(open_))):
            t = min(k, available[i] - target[i])
            target[i] += t
            left -= t
    return target


def physical_row(r: dict[str, Any]) -> bool:
    return physical(r.get("i_dur"), r.get("i_dor"), r.get("i_ror")) is None


def draw(cfg: dict[str, Any], *, koi: list[dict], stellar: list[dict], inj1: list[dict], inj2: list[dict],
         inj3: list[dict], eb: list[dict], exclude: set[int], scramble_order: Callable[[int], str]) -> list[Star]:
    master, n = int(cfg["master_seed"]), int(cfg["stars"])
    sizes = stratum_sizes(n, cfg["fractions"])
    stars = {s["kepid"]: s for s in stellar if _quarters(s) >= MIN_QUARTERS}
    koi_stars, eb_stars = {k["kepid"] for k in koi}, {e["KIC"] for e in eb}
    taken: set[int] = set(exclude)
    out: list[Star] = []

    def unique(rows: list[dict], kic_of: Callable[[dict], int], ok: Callable[[dict], bool]) -> list[dict]:
        seen, pool = set(), []
        for r in sorted((r for r in rows if kic_of(r) in stars and kic_of(r) not in taken and ok(r)), key=kic_of):
            if kic_of(r) not in seen:  # one row a star: the first by the catalogue's order
                seen.add(kic_of(r))
                pool.append(r)
        return pool

    def take(stratum: str, cell: str, pool: list[dict], kic_of: Callable[[dict], int], k: int) -> None:
        if len(pool) < k:
            raise ValueError(f"{stratum} {cell}: {len(pool)} eligible stars, {k} needed")
        rng = stream(master, f"phase1/draw/{stratum}/{cell}")
        for i in sorted(rng.choice(len(pool), size=k, replace=False)):
            r = pool[int(i)]
            taken.add(kic_of(r))
            out.append(Star(kic_of(r), stratum, cell, r))

    kic = lambda r: r["KIC_ID"]
    kepid = lambda r: r["kepid"]
    # INJ1: the MES bins by weight, the period bins inside each by equal shares
    c = cfg["inj1"]
    mes, weights, pb = c["mes_bins"] + [float("inf")], c["mes_weights"], c["period_bins"]
    on_target = lambda r: (r["Offset_from_source"] == 0 and r["EB_injection"] == 0 and _in_range(r["i_period"])
                           and r["N_Transit"] is not None and r["N_Transit"] >= 3 and r["Expected_MES"] is not None
                           and physical_row(r))
    for (lo, hi), k in zip(zip(mes, mes[1:]), largest_remainder(sizes["inj1"], weights)):
        pools = [unique(inj1, kic, lambda r, lo=lo, hi=hi, plo=plo, phi=phi: on_target(r)
                        and lo <= r["Expected_MES"] < hi and plo <= r["i_period"] < phi)
                 for plo, phi in zip(pb, pb[1:])]
        for (plo, phi), pool, t in zip(zip(pb, pb[1:]), pools, cell_targets(k, [len(p) for p in pools])):
            take("inj1", f"mes {lo:g}-{hi:g} p {plo:g}-{phi:g}", pool, kic, t)
    take("inj2", "inj2", unique(inj2, kic, lambda r: r["Offset_from_source"] == 1 and _in_range(r["i_period"])
                                and physical_row(r)), kic, sizes["inj2"])
    take("inj3", "inj3", unique(inj3, kic, lambda r: r["EB_injection"] == 1 and _in_range(r["i_period"])
                                and physical_row(r)), kic, sizes["inj3"])
    take("confirmed", "confirmed",
         unique(koi, kepid, lambda r: r["koi_disposition"] == "CONFIRMED" and _in_range(r["koi_period"])
                and r["koi_model_snr"] is not None and r["koi_model_snr"] >= 10), kepid, sizes["confirmed"])
    field = lambda r: r["kepid"] not in koi_stars and r["kepid"] not in eb_stars
    for s in ("field", "inv", "scr"):
        take(s, s, unique(stellar, kepid, field), kepid, sizes[s])

    # the split, inside each cell: reserve first, then 60/20/20 by the largest remainder
    reserve_share = cfg["fractions"]["reserve"]  # of each stratum, whose size already includes it
    split_w = [cfg["split"][s] for s in SPLITS]
    by_cell: dict[tuple[str, str], list[Star]] = {}
    for s in out:
        by_cell.setdefault((s.stratum, s.cell), []).append(s)
    done: list[Star] = []
    for (stratum, cell), members in by_cell.items():
        members = sorted(members, key=lambda s: s.kic)
        rng = stream(master, f"phase1/split/{stratum}/{cell}")
        order = [members[int(i)] for i in rng.permutation(len(members))]
        n_res = int(round(len(members) * reserve_share))
        labels = ["reserve"] * n_res
        for name, k in zip(SPLITS, largest_remainder(len(members) - n_res, split_w)):
            labels += [name] * k
        for s, split in zip(order, labels):
            task = {"inv": "inv", "scr": None}.get(s.stratum, PRODUCT.get(s.stratum, "dr25"))
            if task is None:
                task = scramble_order(s.kic)
            done.append(Star(s.kic, s.stratum, s.cell, s.row, split, task))
    return sorted(done, key=lambda s: s.kic)


def sample_record(cfg: dict[str, Any], config_sha: str, drawn: list[Star], name: str) -> dict[str, Any]:
    """The public record: how it was drawn and what to fetch and analyse per star, no stratum, no split."""
    return {
        "sample": name, "config": config_sha,
        "streams": "phase1/draw/<stratum>/<cell> and phase1/split/<stratum>/<cell> of the config's master seed",
        "rules": {"min_quarters": MIN_QUARTERS, "period_days": list(PERIOD), "stars": int(cfg["stars"]),
                  "fractions": cfg["fractions"], "split": cfg["split"], "inj1": cfg["inj1"],
                  "reference_cut": "eligibility.physical"},
        "stars": [{"kic": s.kic, "products": s.products, "tasks": [s.task]} for s in drawn],
    }


def summary(drawn: list[Star]) -> dict[str, Any]:
    """Counts by stratum, cell and split: for the operator's terminal, not for a public record."""
    out: dict[str, dict[str, int]] = {}
    for s in drawn:
        key = s.stratum if s.stratum != "inj1" else f"inj1 {s.cell}"
        out.setdefault(key, {}).setdefault(s.split, 0)
        out[key][s.split] += 1
    return out
