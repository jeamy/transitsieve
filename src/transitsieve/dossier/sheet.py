"""The plot sheet of one signal: one JPEG of 1568 × 780 pixels (implementation plan T5; pilot plan, "Plot evidence").

Panels: the light curve before and after detrending against days from its first point, the phase fold in hours from
mid-transit, the odd and the even transits, the window half a period later (a secondary eclipse) and the depth of every
single transit against its number. Every panel is drawn from plain arrays handed in by the caller (`SheetInput`); no
axis carries an absolute time, a segment boundary or a label of the detector's columns. The gaps of the light curve stay
visible, as the plan says they must; a gap longer than `CUT_GAP_DAYS` (TESS sectors a year apart, a Kepler star's
lost quarters) is cut out of the two light-curve panels and marked by a dashed line, so the data are not squeezed
into a few columns (Phase 3 plan, P3.5). A curve without such a gap is drawn as before, to the byte.

The sheet is drawn by matplotlib's Agg backend with one style file and encoded by Pillow as a baseline JPEG with 4:4:4
chroma and no metadata: no Exif, no colour profile, no comment, only the JFIF header. The quality is the highest of
`QUALITIES` whose sheet is at most `TARGET_BYTES`, else the highest at most `MAX_BYTES`; the same arrays give the same
bytes (a test renders twice).
"""

from __future__ import annotations

import io
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

WIDTH, HEIGHT, DPI = 1568, 780, 100
QUALITIES = (90, 85, 80, 75, 70, 65, 60, 55, 50)
TARGET_BYTES = 250_000
MAX_BYTES = 400_000
STYLE = Path(__file__).with_name("style.mplstyle")
CUT_GAP_DAYS = 20.0  # longer than a Kepler downlink or a TESS orbit gap, shorter than a lost quarter or a year
CUT_SPACER_DAYS = 2.0  # the room a cut gap keeps on the axis


@dataclass
class SheetInput:
    """One signal's arrays. `time` in days (any origin: the sheet subtracts its first value), `raw` the normalized
    flux before detrending, `trend` the fitted trend, `flat` the detrended flux, `err` the flux errors; `mask` the
    points of the light curve's other signals (left out of the zoomed panels)."""
    pid: str
    time: np.ndarray
    raw: np.ndarray
    trend: np.ndarray
    flat: np.ndarray
    err: np.ndarray
    mask: np.ndarray
    period: float  # days
    t0: float  # days, same origin as `time`
    duration: float  # days
    depth_ppm: float | None
    odd_ppm: float | None
    even_ppm: float | None
    secondary_ppm: float | None


def _phase_hours(t: np.ndarray, period: float, t0: float) -> np.ndarray:
    return ((t - t0 + 0.5 * period) % period - 0.5 * period) * 24


def events_of(x: SheetInput) -> dict[str, np.ndarray]:
    """Per transit with data: its number (counted from the first such transit, shifted by one where needed so an odd
    number is an odd transit of the odd/even panels), its depth in ppm and that depth's error."""
    ok = np.isfinite(x.flat) & ~x.mask
    t, y, dy = x.time[ok], x.flat[ok], x.err[ok]
    inside = np.abs(_phase_hours(t, x.period, x.t0)) < 0.5 * x.duration * 24
    epoch = np.round((t - x.t0) / x.period).astype(np.int64)
    nums, depth, err = [], [], []
    for e in np.unique(epoch[inside]):
        sel = inside & (epoch == e)
        w = 1 / dy[sel] ** 2
        nums.append(e)
        depth.append((1 - np.sum(w * y[sel]) / np.sum(w)) * 1e6)
        err.append(np.sqrt(1 / np.sum(w)) * 1e6)
    nums = np.asarray(nums, np.int64)
    shift = int(nums[0] - nums[0] % 2) if len(nums) else 0  # numbered from 0 or 1, so odd and even keep their parity
    return {"number": nums - shift, "depth_ppm": np.asarray(depth), "err_ppm": np.asarray(err)}


def event_summary(ev: dict[str, np.ndarray]) -> dict[str, float | int | None]:
    d, e = ev["depth_ppm"], ev["err_ppm"]
    if not len(d):
        return {"median_ppm": None, "outliers": None}
    w = 1 / e ** 2
    mean = float(np.sum(w * d) / np.sum(w))
    return {"median_ppm": float(np.median(d)), "outliers": int(np.sum(np.abs(d - mean) > 3 * e))}


def axis_days(t: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Days from the first point with every gap over `CUT_GAP_DAYS` shrunk to `CUT_SPACER_DAYS`, and the positions of
    the cuts on that axis (the middle of each shrunk gap). `t` sorted."""
    days = np.asarray(t, float) - t[0]
    gaps = np.diff(days)
    big = np.flatnonzero(gaps > CUT_GAP_DAYS)
    if not len(big):
        return days, np.zeros(0)
    removed = np.zeros(len(days))
    for i in big:
        removed[i + 1:] += gaps[i] - CUT_SPACER_DAYS
    out = days - removed
    return out, out[big] + 0.5 * CUT_SPACER_DAYS


def _binned(h: np.ndarray, y: np.ndarray, width: float, lo: float, hi: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    edges = np.arange(lo, hi + width, width)
    idx = np.digitize(h, edges) - 1
    xs, ms, es = [], [], []
    for i in range(len(edges) - 1):
        v = y[idx == i]
        if len(v) >= 3:
            xs.append(0.5 * (edges[i] + edges[i + 1]))
            ms.append(np.mean(v))
            es.append(np.std(v, ddof=1) / np.sqrt(len(v)))
    return np.asarray(xs), np.asarray(ms), np.asarray(es)


def _limits(y: np.ndarray, dips: np.ndarray | None = None) -> tuple[float, float]:
    """Robust limits of `y` that keep the bottom of `dips` (the signal's own points) in view."""
    y = y[np.isfinite(y)]
    if not len(y):
        return -1.0, 1.0
    lo, hi = np.percentile(y, [0.2, 99.8])
    if dips is not None:
        dips = dips[np.isfinite(dips)]
        if len(dips):
            lo = min(lo, float(np.percentile(dips, 1)))
    pad = 0.08 * (hi - lo or 1.0)
    return float(lo - pad), float(hi + pad)


def _fold_panel(ax, h: np.ndarray, y: np.ndarray, window: float, dur_h: float, level_ppm: float | None, title: str,
                xlabel: str) -> None:
    sel = np.abs(h) < window
    hh, yy = h[sel], (y[sel] - 1) * 1e6
    ax.plot(hh, yy, ".", ms=1.2, color="#9db3d9", rasterized=False)
    bx, bm, be = _binned(hh, yy, max(dur_h / 6, 0.25), -window, window)
    if len(bx):
        ax.errorbar(bx, bm, be, fmt="o", ms=2.6, color="#1f4e9c", elinewidth=0.7)
    if level_ppm is not None:
        ax.plot([-0.5 * dur_h, 0.5 * dur_h], [-level_ppm] * 2, color="#c0392b", lw=1.2)
    ax.axhline(0, color="#555555", lw=0.6)
    ax.set_xlim(-window, window)
    if len(yy):
        lo, hi = (float(v) for v in np.percentile(yy, [1, 99]))
        if len(bm):
            lo, hi = min(lo, float(np.min(bm - be))), max(hi, float(np.max(bm + be)))
        if level_ppm is not None and level_ppm > 0:
            lo = min(lo, -1.2 * level_ppm)
        pad = 0.06 * (hi - lo or 1.0)
        ax.set_ylim(lo - pad, hi + pad)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("flux − 1 (ppm)")


def _mark_cuts(ax, cuts: np.ndarray) -> None:
    for c in cuts:
        ax.axvline(c, color="#555555", lw=0.7, ls="--")


def figure(x: SheetInput) -> plt.Figure:
    with plt.style.context(str(STYLE)):
        fig = plt.figure(figsize=(WIDTH / DPI, HEIGHT / DPI), dpi=DPI)
        gs = fig.add_gridspec(3, 4, left=0.05, right=0.99, top=0.93, bottom=0.07, hspace=0.62, wspace=0.26)
        days, cuts = axis_days(x.time)
        xlabel = ("days from the first point" if not len(cuts) else
                  f"days of data from the first point, gaps over {CUT_GAP_DAYS:.0f} d cut out (dashed)")
        ok = np.isfinite(x.flat)
        mine = np.abs(_phase_hours(x.time, x.period, x.t0)) < 0.5 * x.duration * 24
        depth = x.depth_ppm if x.depth_ppm is not None and x.depth_ppm > 0 else None

        ax = fig.add_subplot(gs[0, :3])
        ax.plot(days, x.raw, ".", ms=0.8, color="#7f8fa6")
        ax.plot(days, x.trend, ",", color="#c0392b")
        ax.set_ylim(*_limits(x.raw, x.raw[mine]))
        ax.set_title("Light curve before detrending, normalized, with the fitted trend")
        _mark_cuts(ax, cuts)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("relative flux")

        ax = fig.add_subplot(gs[1, :3])
        ax.plot(days[ok & ~mine], x.flat[ok & ~mine], ".", ms=0.8, color="#7f8fa6")
        ax.plot(days[ok & mine], x.flat[ok & mine], ".", ms=1.6, color="#c0392b")
        ax.set_ylim(*_limits(x.flat[ok], x.flat[ok & mine]))
        ax.set_title("Detrended light curve, points in this signal's transits in red")
        _mark_cuts(ax, cuts)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("relative flux")

        use = ok & ~x.mask
        h = _phase_hours(x.time[use], x.period, x.t0)
        y = x.flat[use]
        dur_h = x.duration * 24
        window = min(max(3 * dur_h, 6.0), 12 * x.period)
        epoch = np.round((x.time[use] - x.t0) / x.period).astype(np.int64)
        _fold_panel(fig.add_subplot(gs[2, :2]), h, y, window, dur_h, depth,
                    f"Phase fold at {x.period:.5g} d, binned in blue, box model in red", "hours from mid-transit")
        _fold_panel(fig.add_subplot(gs[2, 2]), h[epoch % 2 == 1], y[epoch % 2 == 1], window, dur_h, x.odd_ppm,
                    "Odd transits", "hours from mid-transit")
        _fold_panel(fig.add_subplot(gs[2, 3]), h[epoch % 2 == 0], y[epoch % 2 == 0], window, dur_h, x.even_ppm,
                    "Even transits", "hours from mid-transit")
        h2 = _phase_hours(x.time[use], x.period, x.t0 + 0.5 * x.period)
        _fold_panel(fig.add_subplot(gs[1, 3]), h2, y, window, dur_h, x.secondary_ppm,
                    "Half a period later", "hours from phase 0.5")

        ax = fig.add_subplot(gs[0, 3])
        ev = events_of(x)
        if len(ev["number"]):
            ax.errorbar(ev["number"], ev["depth_ppm"], ev["err_ppm"], fmt="o", ms=2.2, color="#1f4e9c",
                        elinewidth=0.5)
        if depth:
            ax.axhline(depth, color="#c0392b", lw=1.0)
        ax.axhline(0, color="#555555", lw=0.6)
        ax.set_title("Depth of each single transit")
        ax.set_xlabel("transit number")
        ax.set_ylabel("depth (ppm)")
        fig.suptitle(f"Signal {x.pid}", x=0.05, ha="left", fontsize=11, fontweight="bold")
        return fig


def pixels(x: SheetInput) -> Image.Image:
    fig = figure(x)
    try:
        fig.canvas.draw()
        rgba = np.asarray(fig.canvas.buffer_rgba())
    finally:
        plt.close(fig)
    if rgba.shape[:2] != (HEIGHT, WIDTH):
        raise ValueError(f"sheet is {rgba.shape[1]} × {rgba.shape[0]}, not {WIDTH} × {HEIGHT}")
    return Image.fromarray(np.ascontiguousarray(rgba[..., :3]), "RGB")


def encode(img: Image.Image, quality: int) -> bytes:
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=False)
    return buf.getvalue()


def render(x: SheetInput) -> tuple[bytes, int]:
    """The JPEG and its quality."""
    img = pixels(x)
    fallback = None
    for q in QUALITIES:
        data = encode(img, q)
        if len(data) <= TARGET_BYTES:
            return data, q
        if fallback is None and len(data) <= MAX_BYTES:
            fallback = (data, q)
    if fallback is None:
        raise ValueError(f"no quality in {QUALITIES} brings the sheet of {x.pid} under {MAX_BYTES} bytes")
    return fallback
