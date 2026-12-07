"""The dossier text: one Markdown file per signal from a frozen template (implementation plan T5; pilot plan, flow step 3).

The template is fed a whitelist (`Facts`), not a measurement record: what is not a field here cannot reach a reviewer.
`facts_of` copies the allowed fields from a `Signal` payload and leaves the rest behind: the reference epoch and the
absolute times of the single events, the pass of the sieve, the BLS power, the detector's own names for its columns.
The text names no mission, catalogue, time scale, observing segment or cadence (`checks.text_leaks` holds it to that);
period, duration and depth stay, since they are the evidence under review. Numbers are rounded to what a reviewer
needs and grouped by thousands, so no long run of digits appears that could be a catalogue number.

Alternatives are facts of the analysis, not a classification: the sieve's period aliases of this signal and the other
signals found in the same light curve with their period ratios. Odd/even and secondary measurements stand as numbers;
a rule that turns them into a verdict would be a method change of its own (pilot plan, "Example and acceptance test").
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

MAX_BYTES = 2048
MAX_LINES = 45


@dataclass(frozen=True)
class Facts:
    pid: str
    picture: str
    period_days: float
    duration_hours: float
    depth_ppm: float | None
    depth_err_ppm: float | None
    snr: float | None
    sde: float
    events: int
    odd_ppm: float | None
    odd_err_ppm: float | None
    even_ppm: float | None
    even_err_ppm: float | None
    odd_even_sigma: float | None
    secondary_ppm: float | None
    secondary_err_ppm: float | None
    secondary_sigma: float | None
    crowding: float | None
    flux_fraction: float | None
    centroid_arcsec: float | None
    centroid_sigma: float | None
    event_depth_median_ppm: float | None = None
    event_outliers: int | None = None
    aliases: list[tuple[float, float]] = field(default_factory=list)  # (period ratio to this signal, SDE)
    siblings: list[tuple[str, float]] = field(default_factory=list)  # (pseudonym, its period over this one's)
    points: int | None = None
    read: int | None = None
    clipped: int | None = None
    variability_periods: list[float] = field(default_factory=list)


def facts_of(pid: str, picture: str, sig: dict[str, Any], *, siblings: list[tuple[str, float]] = (),
             cuts: dict[str, Any] | None = None, events: dict[str, Any] | None = None) -> Facts:
    """The allowed fields of a `Signal` payload, a `QualityCut` payload (counts only) and the sheet's event summary."""
    cuts = cuts or {}
    events = events or {}
    centroid = sig.get("centroid") or {}
    removed = [c["period"] for c in ((cuts.get("detrend") or {}).get("variability") or []) if c.get("removed")]
    return Facts(
        pid=pid, picture=picture, period_days=sig["period"], duration_hours=sig["duration_hours"],
        depth_ppm=sig.get("depth_ppm"), depth_err_ppm=sig.get("depth_err_ppm"), snr=sig.get("snr"), sde=sig["sde"],
        events=sig["events"], odd_ppm=sig.get("odd_ppm"), odd_err_ppm=sig.get("odd_err_ppm"),
        even_ppm=sig.get("even_ppm"), even_err_ppm=sig.get("even_err_ppm"), odd_even_sigma=sig.get("odd_even_sigma"),
        secondary_ppm=sig.get("secondary_ppm"), secondary_err_ppm=sig.get("secondary_err_ppm"),
        secondary_sigma=sig.get("secondary_sigma"), crowding=sig.get("crowdsap"), flux_fraction=sig.get("flfrcsap"),
        centroid_arcsec=centroid.get("offset_arcsec"), centroid_sigma=centroid.get("significance_sigma"),
        event_depth_median_ppm=events.get("median_ppm"), event_outliers=events.get("outliers"),
        aliases=[(a["period"] / sig["period"], a["sde"]) for a in sig.get("aliases") or []],
        siblings=list(siblings), points=cuts.get("kept"), read=cuts.get("cadences_read"),
        clipped=cuts.get("clipped_upward"), variability_periods=removed)


def sig_digits(x: float, n: int) -> str:
    """`x` to `n` significant digits, grouped by thousands, never in exponent form."""
    if x == 0 or not math.isfinite(x):
        return "0" if x == 0 else "n/a"
    if abs(x) < 1e-3:  # never a run of zeros and digits that could read as a catalogue number
        return "< 0.001" if x > 0 else "> -0.001"
    decimals = max(0, n - 1 - int(math.floor(math.log10(abs(x)))))
    return f"{round(x, decimals):,.{decimals}f}"


def ppm(x: float | None, err: float | None = None) -> str:
    if x is None:
        return "n/a"
    out = f"{round(x):,}"
    if err is not None:
        out += f" ± {round(err):,}"
    return out + " ppm"


def sigma(x: float | None) -> str:
    return "n/a" if x is None else f"{x:,.1f} σ"


def render(f: Facts) -> str:
    lines = [
        f"# Signal {f.pid}",
        "",
        f"Picture: {f.picture}",
        "",
        "| Measurement | Value |",
        "|---|---|",
        f"| Period | {sig_digits(f.period_days, 5)} d |",
        f"| Duration | {sig_digits(f.duration_hours, 3)} h |",
        f"| Depth | {ppm(f.depth_ppm, f.depth_err_ppm)} |",
        f"| Signal-to-noise of the depth | {'n/a' if f.snr is None else f'{f.snr:,.1f}'} |",
        f"| Detection strength (SDE) | {f.sde:,.1f} |",
        f"| Transits with data | {f.events:,} |",
        f"| Odd transits' depth | {ppm(f.odd_ppm, f.odd_err_ppm)} |",
        f"| Even transits' depth | {ppm(f.even_ppm, f.even_err_ppm)} |",
        f"| Odd minus even | {sigma(f.odd_even_sigma)} |",
        f"| Depth half a period later | {ppm(f.secondary_ppm, f.secondary_err_ppm)}, {sigma(f.secondary_sigma)} |",
        f"| Share of the aperture's flux from the target | {'n/a' if f.crowding is None else f'{f.crowding:.3f}'} |",
        f"| Share of the target's flux in the aperture | {'n/a' if f.flux_fraction is None else f'{f.flux_fraction:.3f}'} |",
        f"| Centroid shift in transit | {'n/a' if f.centroid_arcsec is None else sig_digits(f.centroid_arcsec * 1e3, 2) + ' mas'}, {sigma(f.centroid_sigma)} |",
    ]
    if f.event_depth_median_ppm is not None:
        lines.append(f"| Median depth of single transits | {ppm(f.event_depth_median_ppm)} |")
    if f.event_outliers is not None:
        lines.append(f"| Single transits off the mean depth by over 3 σ | {f.event_outliers:,} |")
    lines += ["", "## Alternatives found by the search", ""]
    alts = [f"- The same period found again after masking, at {sig_digits(r, 5)} × (SDE {s:,.1f})" if abs(r - 1) < 0.01
            else f"- Period alias at {sig_digits(r, 3)} × this period (SDE {s:,.1f})" for r, s in f.aliases]
    alts += [f"- Other signal {p} in the same light curve, at {sig_digits(r, 3)} × this period" for p, r in f.siblings]
    lines += alts or ["- None"]
    lines += ["", "## Data and cuts", ""]
    if f.points is not None:
        of = f" of {f.read:,} read (the rest cut by quality flags or without time or flux)" if f.read else ""
        lines.append(f"- Points used: {f.points:,}{of}")
    if f.clipped is not None:
        lines.append(f"- Upward outliers clipped: {f.clipped:,}")
    if f.variability_periods:
        shown = ", ".join(f"{sig_digits(p, 3)} d" for p in f.variability_periods[:4])
        more = f" and {len(f.variability_periods) - 4:,} more" if len(f.variability_periods) > 4 else ""
        lines.append(f"- Periodic variability removed before the search at {shown}{more}")
    return "\n".join(lines) + "\n"
