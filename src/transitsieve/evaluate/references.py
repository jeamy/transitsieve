"""The reference event trains of a light curve, from a star's sealed `HostRows` payload (implementation plan T6).

`dr25`: the star's KOIs and its eclipsing-binary entry. `inj1`-`inj3`: the injection rows of that table, and beside
them the host's own KOIs and binary as trains of kind `host`, so a real signal on an injection host is labelled apart
from the injected train (pilot plan, Phase 1) and neither counts as a false alarm nor takes the injection's match.
INJ3 has two rows a star (primary and secondary, one period): one train group, matched by either row; `match.assign`
assigns signals to groups globally and one-to-one. Controls have none.

Times are on the light curves' clock (BKJD): KOI `koi_time0bk` and the injection epochs as stored, the Villanova
binary epoch as BJD - 2,454,833. Durations in days; the binary table has none.
"""

from __future__ import annotations

from typing import Any

from .match import Train

BKJD = 2_454_833.0
VILLANOVA_OFFSET = 2_400_000.0  # the table's bjd0 is BJD - 2,400,000


SAME_PERIOD = 1e-3  # relative; a binary entry and a KOI of one eclipse agree far better (8129189: 6e-8)


def _same_object(eb: Train, koi: Train) -> bool:
    """The binary entry describes the KOI's eclipses: its period is the KOI's or twice it (equal eclipses), and its
    epoch is one of the KOI's midpoints within half the KOI's duration."""
    if not koi.duration:
        return False
    for ratio in (1.0, 2.0):
        if abs(eb.period / (koi.period * ratio) - 1) <= SAME_PERIOD:
            off = (eb.epoch - koi.epoch + 0.5 * koi.period) % koi.period - 0.5 * koi.period
            return abs(off) <= 0.5 * koi.duration
    return False


def host_trains(rows: dict[str, Any], kind: str) -> list[Train]:
    """A binary entry that is one of the KOIs (`_same_object`) joins that KOI's group: one object, one train, so the
    one-to-one assignment does not leave its double unmatched."""
    out = []
    for k in rows.get("koi") or []:
        out.append(Train(f"koi {k['kepoi_name']} {k['koi_disposition'].lower()}", kind, float(k["koi_period"]),
                         float(k["koi_time0bk"]), float(k["koi_duration"]) / 24 if k.get("koi_duration") else None))
    kois = list(out)
    for i, e in enumerate(rows.get("eb") or []):
        if e.get("period") and e.get("bjd0") is not None:
            t = Train(f"eb {i + 1}", kind, float(e["period"]), float(e["bjd0"]) + VILLANOVA_OFFSET - BKJD, None)
            same = next((k for k in kois if _same_object(t, k)), None)
            out.append(Train(t.name, kind, t.period, t.epoch, None, same.name if same else ""))
    return out


def trains_of(rows: dict[str, Any], variant: str) -> list[Train]:
    if variant == "dr25":
        return host_trains(rows, "catalogue")
    if variant not in ("inj1", "inj2", "inj3"):
        return []
    out = []
    for i, r in enumerate(rows.get(variant) or []):
        group = f"{variant} {r['i_period']:.6g}" if variant == "inj3" else f"{variant} {i + 1}"
        out.append(Train(group, "injected", float(r["i_period"]), float(r["i_epoch"]),
                         float(r["i_dur"]) / 24 if r.get("i_dur") else None, group))
    return out + host_trains(rows, "host")


def injection_row(rows: dict[str, Any], train: Train, variant: str) -> dict[str, Any] | None:
    for r in rows.get(variant) or []:
        if abs(float(r["i_period"]) - train.period) < 1e-9 and abs(float(r["i_epoch"]) - train.epoch) < 1e-9:
            return r
    return None
