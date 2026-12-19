"""The reference event trains of a TESS light curve (Phase 3 plan), from the star's sealed `HostRows` payload and,
for an `inj` curve, its sealed `Injection` payload.

`tess`: the star's TOIs (every disposition; the train's name carries it) and its Prša et al. (2022) eclipsing-binary
entry. `inj`: the injected train, and beside it the host's own TOIs and binary as trains of kind `host`. Controls
have none.

Times are on the light curves' clock, BTJD = BJD - 2,457,000: the TOI table's `pl_tranmid` is BJD, the binary
table's `BJD0` is BTJD already. Durations in days; the binary table gives none (its eclipse widths are phase-fold
fits, not a reference), so a binary train is matched within half the signal's own duration, as for Kepler. A TOI
without a period (a single transit) is no train; `untrained` counts it. A binary entry that is one of the TOIs
(the same test as Kepler's, `evaluate.references._same_object`) joins that TOI's group.
"""

from __future__ import annotations

from typing import Any

from ..evaluate.match import Train
from ..evaluate.references import _same_object

BTJD = 2_457_000.0
CONFIRMED = ("CP", "KP")


def _num(v: Any) -> float | None:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if x == x else None  # NaN is none


def toi_class(disposition: str | None) -> str:
    d = (disposition or "").strip().upper()
    return "confirmed" if d in CONFIRMED else "pc" if d == "PC" else "other"


def host_trains(rows: dict[str, Any], kind: str) -> list[Train]:
    out = []
    for r in rows.get("toi") or []:
        period, mid = _num(r.get("pl_orbper")), _num(r.get("pl_tranmid"))
        if not period or period <= 0 or mid is None:
            continue
        dur = _num(r.get("pl_trandurh"))
        name = f"toi {r['toi']} {toi_class(r.get('tfopwg_disp'))}"
        out.append(Train(name, kind, period, mid - BTJD, dur / 24 if dur else None))
    tois = list(out)
    for i, e in enumerate(rows.get("eb") or []):
        period, epoch = _num(e.get("Per")), _num(e.get("BJD0"))
        if not period or period <= 0 or epoch is None:
            continue
        t = Train(f"eb {i + 1}", kind, period, epoch, None)
        same = next((k for k in tois if _same_object(t, k)), None)
        out.append(Train(t.name, kind, period, epoch, None, same.name if same else ""))
    return out


def untrained(rows: dict[str, Any]) -> int:
    """TOIs and binary entries of the star that give no train (no period or epoch)."""
    n = sum(1 for r in rows.get("toi") or []
            if not (_num(r.get("pl_orbper")) or 0) > 0 or _num(r.get("pl_tranmid")) is None)
    return n + sum(1 for e in rows.get("eb") or [] if not (_num(e.get("Per")) or 0) > 0 or _num(e.get("BJD0")) is None)


def injected_train(inj: dict[str, Any]) -> Train:
    return Train("inj", "injected", float(inj["i_period"]), float(inj["i_epoch"]), float(inj["i_dur"]) / 24, "inj")


def trains_of(rows: dict[str, Any], variant: str, inj: dict[str, Any] | None = None) -> list[Train]:
    if variant == "tess":
        return host_trains(rows, "catalogue")
    if variant == "inj":
        if inj is None:
            raise ValueError("an inj curve needs its sealed injection")
        return [injected_train(inj)] + host_trains(rows, "host")
    return []


def toi_depth(rows: dict[str, Any], train: Train) -> float | None:
    """The TOI table's depth (ppm) of a catalogue train named after a TOI."""
    if not train.name.startswith("toi "):
        return None
    toi = train.name.split()[1]
    for r in rows.get("toi") or []:
        if str(r["toi"]) == toi:
            return _num(r.get("pl_trandep"))
    return None
