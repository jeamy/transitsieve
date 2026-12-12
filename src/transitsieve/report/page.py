"""`transitsieve report`: an HTML page of a method version's signals on the real (DR25) light curves of one split.

For the operator, who stands outside the table (pilot plan, "The operator"): the page names stars by their KIC number
and their catalogue entries, so it never goes to a FILES folder, a FORUM room or a reviewer. It is refused for the
sealed and the reserve split, which are opened once, by the evaluator ("Split and blinding"); only `development` and
`threshold` are shown, and only curves already analysed with the method file given (a running split is shown as far as
it got, with the count).

Each curve is read and prepared again as the analysis did (`prepare_series`; the clipped-point count is held against
the `QualityCut` record), its signals are matched to the star's KOIs and binary entry by the evaluator's own rule
(`evaluate.references.trains_of`, `evaluate.match.assign`), and every signal gets the dossier's plot sheet
(`dossier.sheet.pixels`) as WebP. The page sorts the signals into known objects found, known objects missed and
signals without a catalogue entry, the last with plain flags (odd/even, secondary, depth, harmonics, few transits)
beside the false-alarm rate of the split's controls. Nothing is written to the record store or the sealed ledger:
the output is `<cache>/report/<method>/<sample>-<split>/index.html` and `img/*.webp`.
"""

from __future__ import annotations

import html
import io
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from .. import limits
from ..analysis.read import files_of, read_star
from ..analysis.run import load_method, prepare_series, stellar_row, tasks_of
from ..analysis.search import in_transit
from ..dossier import sheet
from ..evaluate.match import Sig, assign
from ..evaluate.references import trains_of
from ..evaluate.run import evaluator_digest
from ..records import RecordStore
from ..records.sealed import SealedLedger

OPEN_SPLITS = ("development", "threshold")
WEBP_QUALITY = 80
THUMB_WIDTH = 392
FLAG_SIGMA = 3.0  # odd/even and secondary
DEEP_PPM = 30_000  # 3 %: deeper than any planet around a main-sequence star of the sample
HARMONIC_TOLERANCE = 0.01  # relative, on the period ratio to another signal of the curve


def flags_of(sig: dict[str, Any], siblings: list[tuple[int, dict[str, Any]]]) -> list[str]:
    """Plain warnings on one signal: each names a common non-planetary explanation the numbers point at."""
    out = []
    oe = sig.get("odd_even_sigma")
    if oe is not None and abs(oe) >= FLAG_SIGMA:
        out.append(f"odd/even differ {abs(oe):.1f}σ")
    sec = sig.get("secondary_sigma")
    if sec is not None and sec >= FLAG_SIGMA:
        out.append(f"secondary {sec:.1f}σ")
    depth = sig.get("depth_ppm")
    if depth is not None and depth >= DEEP_PPM:
        out.append(f"deep ({depth / 1e4:.1f} %)")
    if depth is not None and depth <= 0:
        out.append("no depth")
    events = sig.get("events")
    if events is not None and events < 3:
        out.append(f"{events} transit{'s' if events != 1 else ''}")
    for n, o in siblings:
        ratio = max(o["period"], sig["period"]) / min(o["period"], sig["period"])
        near = round(ratio * 2) / 2  # integer and half-integer ratios: harmonics of one periodic signal
        if abs(ratio - near) <= HARMONIC_TOLERANCE * near:
            out.append(f"same period as signal {n}" if near == 1 else f"period ratio {near:g} to signal {n}")
    return out


def _webp(img: Image.Image, quality: int = WEBP_QUALITY) -> bytes:
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=quality, method=6)
    return buf.getvalue()


def _write(path: Path, data: bytes) -> None:
    tmp = path.with_name(path.name + ".part")
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)


def curve_report(cache: Path, method_path: Path, kic: int, rows: dict[str, Any],
                 sigs: list[tuple[int, dict[str, Any]]], img_dir: Path | None) -> dict[str, Any]:
    """One DR25 curve: its catalogue trains with their matches and its signals with flags; the sheets as WebP in
    `img_dir` (none when it is None, for the matching alone)."""
    method, sha = load_method(method_path)
    name = method["name"]
    store = RecordStore(cache / "records")
    cut = store.get("QualityCut", f"{name}/{kic}/dr25")
    if cut is None:
        raise ValueError(f"no QualityCut of {name}/{kic}/dr25")
    s, _ = read_star(cache, files_of(store, kic, "dr25"), method)
    s, flat, trend, _, _, clipped = prepare_series(s, method, stellar_row(cache, kic), None)
    if clipped != cut.payload["clipped_upward"]:
        raise ValueError(f"{kic}: {clipped} points clipped, the analysis clipped {cut.payload['clipped_upward']}")
    for n, p in sigs:
        if p["method"] != sha:
            raise ValueError(f"signal {name}/{kic}/dr25/{n} is of another method file")
    trains = trains_of(rows, "dr25")
    first, last = float(s.time.min()), float(s.time.max())
    matched = assign(trains, [Sig(n, p["period"], p["t0"], p["duration_hours"] / 24, p["pass"], p["sde"])
                              for n, p in sigs], first, last)
    kois = {f"koi {k['kepoi_name']} {k['koi_disposition'].lower()}": k for k in rows.get("koi") or []}
    out_trains, by_signal, seen = [], {}, set()
    for t in trains:
        g = t.group or t.name
        if g in seen:
            continue
        seen.add(g)
        m = matched[g]
        k = kois.get(t.name, {})
        entry = {"train": g, "period": t.period, "match": m["kind"], "signal": m.get("signal"),
                 "offset_hours": m.get("offset_hours"), "kepler_name": k.get("kepler_name") or None,
                 "depth_ppm": k.get("koi_depth"), "same_as": t.group if t.name.startswith("eb") else ""}
        out_trains.append(entry)
        if m.get("signal") is not None:
            by_signal[m["signal"]] = entry
    buffer = method["search"]["mask_buffer"]
    signals = []
    for n, sig in sigs:
        others = [(m, o) for m, o in sigs if m != n]
        picture = None
        if img_dir is not None:
            mask = np.zeros(len(s.time), bool)
            for _, o in others:
                mask |= in_transit(s.time, o["period"], o["t0"], o["duration_hours"] / 24 * (0.5 + buffer))
            x = sheet.SheetInput(pid=f"KIC {kic} · signal {n}", time=s.time, raw=s.flux, trend=trend, flat=flat,
                                 err=s.flux_err, mask=mask, period=sig["period"], t0=sig["t0"],
                                 duration=sig["duration_hours"] / 24, depth_ppm=sig.get("depth_ppm"),
                                 odd_ppm=sig.get("odd_ppm"), even_ppm=sig.get("even_ppm"),
                                 secondary_ppm=sig.get("secondary_ppm"))
            img = sheet.pixels(x)
            picture = f"{kic}-{n}.webp"
            _write(img_dir / picture, _webp(img))
            thumb = img.resize((THUMB_WIDTH, round(THUMB_WIDTH * img.height / img.width)),
                               resample=Image.Resampling.LANCZOS)
            _write(img_dir / f"{kic}-{n}-thumb.webp", _webp(thumb, 75))
        keep = ("period", "duration_hours", "depth_ppm", "depth_err_ppm", "sde", "snr", "events", "pass",
                "odd_even_sigma", "secondary_sigma")
        signals.append({"n": n, **{k: sig.get(k) for k in keep},
                        "centroid_sigma": (sig.get("centroid") or {}).get("significance_sigma"),
                        "flags": flags_of(sig, others), "match": by_signal.get(n), "picture": picture})
    return {"kic": kic, "trains": out_trains, "signals": signals, "span_days": last - first}


# ---- the page -------------------------------------------------------------------------------------------------------

CSS = """
body{font:14px/1.45 system-ui,sans-serif;margin:24px auto;max-width:1400px;padding:0 16px;color:#1d2330;background:#fafbfc}
h1{font-size:22px;margin:0 0 4px} h2{font-size:18px;margin:32px 0 8px;border-bottom:1px solid #d5dae3;padding-bottom:4px}
.meta{color:#5a6475;font-size:13px} .note{background:#fff7e0;border:1px solid #e8d48a;padding:10px 14px;border-radius:6px;margin:14px 0}
table{border-collapse:collapse;width:100%;background:#fff} th,td{border-bottom:1px solid #e3e7ee;padding:6px 8px;text-align:left;vertical-align:top}
th{background:#eef1f6;font-weight:600;font-size:13px;position:sticky;top:0} td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
img.thumb{width:260px;height:auto;border:1px solid #d5dae3;display:block} .flag{display:inline-block;background:#fde2e1;color:#8a1c1c;border-radius:4px;padding:0 6px;margin:1px 2px;font-size:12px}
.ok{display:inline-block;background:#dff3e4;color:#1d6b35;border-radius:4px;padding:0 6px;font-size:12px}
.tag{display:inline-block;background:#e4ebf7;color:#23406e;border-radius:4px;padding:0 6px;font-size:12px}
.stats td{border:none;padding:2px 12px 2px 0} a{color:#1f4e9c}
"""


def _f(x: Any, fmt: str) -> str:
    return "–" if x is None else format(x, fmt)


def _kic_link(kic: int) -> str:
    return (f'<a href="https://exoplanetarchive.ipac.caltech.edu/overview/KIC%20{kic}" target="_blank" '
            f'rel="noopener">KIC {kic}</a>')


def _picture(s: dict[str, Any]) -> str:
    if not s.get("picture"):
        return ""
    stem = s["picture"].removesuffix(".webp")
    return f'<a href="img/{s["picture"]}" target="_blank"><img class="thumb" loading="lazy" src="img/{stem}-thumb.webp" alt=""></a>'


def _signal_cells(s: dict[str, Any]) -> str:
    return "".join([
        f'<td class="num">{_f(s["period"], ".5f")}</td>',
        f'<td class="num">{_f(s["duration_hours"], ".2f")}</td>',
        f'<td class="num">{_f(s["depth_ppm"], ",.0f")}</td>',
        f'<td class="num">{_f(s["sde"], ".1f")}</td>',
        f'<td class="num">{_f(s["snr"], ".1f")}</td>',
        f'<td class="num">{_f(s["events"], "d")}</td>',
    ])


SIGNAL_HEAD = ("<th>P (d)</th><th>Dur (h)</th><th>Depth (ppm)</th><th>SDE</th><th>SNR</th><th>Transits</th>")


def _train_label(t: dict[str, Any]) -> str:
    parts = t["train"].split()
    if parts[0] == "koi":
        label = f'<span class="tag">KOI {html.escape(parts[1])}</span> {html.escape(" ".join(parts[2:]))}'
        if t.get("kepler_name"):
            label += f" · {html.escape(t['kepler_name'])}"
        return label
    return f'<span class="tag">eclipsing binary</span> (Villanova){" = " + html.escape(t["same_as"]) if t.get("same_as") else ""}'


def render_page(curves: list[dict[str, Any]], meta: dict[str, Any]) -> str:
    found, missed, unknown = [], [], []
    for c in curves:
        for t in c["trains"]:
            if t["signal"] is None:
                missed.append((c, t))
        for s in c["signals"]:
            (found if s["match"] else unknown).append((c, s))
    unknown.sort(key=lambda cs: (len(cs[1]["flags"]), -(cs[1]["sde"] or 0)))
    found.sort(key=lambda cs: (cs[0]["kic"], cs[1]["n"]))
    clean = sum(1 for _, s in unknown if not s["flags"])
    ev, ctl = meta.get("evaluation"), meta.get("controls")
    out = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
           f"<title>transitsieve · {html.escape(meta['method'])} · {html.escape(meta['label'])}</title>",
           f"<style>{CSS}</style></head><body>",
           f"<h1>Signals of {html.escape(meta['method'])} on real Kepler light curves</h1>",
           f'<div class="meta">Sample {html.escape(meta["sample"])}, split <b>{html.escape(meta["split"])}</b> · '
           f'method file {meta["sha"][:12]} · evaluator {meta["evaluator"]} · {meta["curves_done"]} of '
           f'{meta["curves_total"]} DR25 curves analysed · built {html.escape(meta["built"])}</div>',
           '<div class="note"><b>Read this first.</b> This is the operator\'s page: it names stars and catalogue entries '
           "and must not go to reviewers, FILES or FORUM. The sealed and reserve splits are never shown. "
           "A signal without a catalogue entry is not a discovery: "]
    if ctl:
        rate = ctl["with_a_signal"] / ctl["controls"] if ctl["controls"] else 0
        out.append(f"in the same split, {ctl['with_a_signal']} of {ctl['controls']} control curves (inverted or "
                   f"scrambled, so without any real transit) carry at least one signal ({rate:.0%}), "
                   f"{ctl['signals']} signals in all. Most entries of the last table are of that kind.")
    else:
        out.append("the false-alarm rate of the controls is not known for this split yet.")
    out.append(" The flags name the usual non-planetary explanations; an entry without flags is only one with nothing "
               "obviously against it.</div>")
    out.append('<table class="stats">')
    rows = [("Known objects found", len(found)), ("Known objects missed", len(missed)),
            ("Signals without a catalogue entry", len(unknown)), ("… of them without a flag", clean)]
    if ev:
        i = ev["inj1"]
        rows += [("INJ1 strict recovery (evaluator)", f"{i['strict']} / {i['eligible']} ({i['fraction']:.1%}), "
                  f"alias {i['alias']}"),
                 ("DR25 catalogue trains strict (evaluator)", f"{ev['catalogue']['strict']} / {ev['catalogue']['trains']}")]
    out += [f"<tr><td>{html.escape(a)}</td><td><b>{b}</b></td></tr>" for a, b in rows]
    out.append("</table>")

    out.append(f"<h2>Signals without a catalogue entry ({len(unknown)})</h2>")
    out.append('<p class="meta">Sorted by the number of flags, then by SDE. The thumbnails open the full sheet: light '
               "curve before and after detrending, the depth of each transit, the window half a period later, the "
               "phase fold and the odd and even transits.</p>")
    out.append(f"<table><tr><th>Star</th><th>#</th>{SIGNAL_HEAD}<th>Flags</th><th>Sheet</th></tr>")
    for c, s in unknown:
        flags = "".join(f'<span class="flag">{html.escape(f)}</span>' for f in s["flags"]) or '<span class="ok">none</span>'
        out.append(f"<tr><td>{_kic_link(c['kic'])}</td><td>{s['n']}</td>{_signal_cells(s)}<td>{flags}</td>"
                   f"<td>{_picture(s)}</td></tr>")
    out.append("</table>")

    out.append(f"<h2>Known objects found ({len(found)})</h2>")
    out.append(f"<table><tr><th>Star</th><th>#</th><th>Catalogue</th><th>Match</th>{SIGNAL_HEAD}<th>Sheet</th></tr>")
    for c, s in found:
        t = s["match"]
        match = t["match"] + (f", {t['offset_hours']:.2f} h" if t.get("offset_hours") is not None else "")
        out.append(f"<tr><td>{_kic_link(c['kic'])}</td><td>{s['n']}</td><td>{_train_label(t)}<br>"
                   f'<span class="meta">P {t["period"]:.5f} d</span></td><td>{html.escape(match)}</td>'
                   f"{_signal_cells(s)}<td>{_picture(s)}</td></tr>")
    out.append("</table>")

    out.append(f"<h2>Known objects missed ({len(missed)})</h2>")
    out.append("<table><tr><th>Star</th><th>Catalogue</th><th>P (d)</th><th>Depth (ppm)</th><th>Closest</th>"
               "<th>Signals of the curve</th></tr>")
    for c, t in missed:
        sigs = ", ".join(f"{s['n']}: {s['period']:.4f} d" for s in c["signals"]) or "none"
        out.append(f"<tr><td>{_kic_link(c['kic'])}</td><td>{_train_label(t)}</td><td class=\"num\">{t['period']:.5f}</td>"
                   f"<td class=\"num\">{_f(t.get('depth_ppm'), ',.0f')}</td><td>{html.escape(t['match'] or 'none')}</td>"
                   f"<td>{html.escape(sigs)}</td></tr>")
    out.append("</table></body></html>\n")
    return "\n".join(out)


# ---- the command ----------------------------------------------------------------------------------------------------

def split_of(sealed: SealedLedger, sample_key: str) -> dict[int, str]:
    return {int(r.key.split("/")[1]): r.payload["split"] for r in sealed.records("SplitAssignment")
            if r.key.startswith(sample_key + "/")}


def cmd_report(cache: Path, method_path: Path, workers: int | None, *, sample_key: str, split: str,
               out: Path | None = None, pictures: bool = True) -> int:
    if split not in OPEN_SPLITS:
        raise SystemExit(f"refused: the {split} split is opened once, by the evaluator; the page shows "
                         f"{' and '.join(OPEN_SPLITS)} only")
    method, sha = load_method(method_path)
    name = method["name"]
    store = RecordStore(cache / "records")
    sealed = SealedLedger(cache / "sealed")
    splits = split_of(sealed, sample_key)
    members = {k for k, v in splits.items() if v == split}
    if not members:
        raise SystemExit(f"no star of {sample_key} in the split {split}")
    curves = [(k, v) for k, v in tasks_of(store, members, False, sample_key) if v == "dr25"]
    if any(splits.get(k) != split for k, _ in curves):  # tasks_of filtered by `members`; held once more
        raise SystemExit("refused: a star outside the split")
    done = {int(r.key.split("/")[1]) for r in store.records("StarAnalysis")
            if r.key.startswith(name + "/") and r.key.endswith("/dr25") and r.payload["method"] == sha}
    todo = sorted(k for k, _ in curves if k in done)
    sigs: dict[int, list[tuple[int, dict[str, Any]]]] = {k: [] for k in todo}
    for r in store.records("Signal"):
        m, k, v, n = r.key.split("/")
        if m == name and v == "dr25" and int(k) in sigs:
            sigs[int(k)].append((int(n), r.payload))
    for v in sigs.values():
        v.sort(key=lambda x: x[0])
    wanted = {f"{sample_key}/{k}" for k in todo}
    rows = {int(r.key.split("/")[1]): r.payload for r in sealed.records("HostRows") if r.key in wanted}
    # a curve with neither a signal nor a catalogue entry adds nothing to the page
    work = [k for k in todo if sigs[k] or (rows.get(k, {}).get("koi") or rows.get(k, {}).get("eb"))]
    ev_digest = evaluator_digest()
    label = f"{sample_key}-{split}"
    out = out or cache / "report" / name / label
    img_dir = out / "img"
    img_dir.mkdir(parents=True, exist_ok=True)
    ev = store.get("Evaluation", f"{name}/{sample_key}/{split}/{ev_digest}")
    controls = ev.payload.get("controls") if ev else None
    cap = limits.max_workers()
    workers = cap if workers is None else min(workers, cap)
    used = limits.pin()
    limits.worker_init()
    t0 = time.time()
    print(json.dumps({"curves": len(work), "analysed": len(todo), "in_split": len(curves), "workers": workers,
                      "cores": used, "cpu_share": limits.CPU_SHARE, "out": str(out)}), flush=True)
    results, failed = [], 0
    with ProcessPoolExecutor(max_workers=workers, initializer=limits.worker_init) as pool:
        futs = {pool.submit(curve_report, cache, method_path, k, rows.get(k, {}), sigs[k],
                            img_dir if pictures else None): k for k in work}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                try:
                    results.append(f.result())
                except Exception as e:
                    failed += 1
                    print(json.dumps({"kic": futs[f], "error": repr(e)}), flush=True)
    results.sort(key=lambda c: c["kic"])
    meta = {"method": name, "sha": sha, "sample": sample_key, "split": split, "label": label, "evaluator": ev_digest,
            "curves_done": len(todo), "curves_total": len(curves), "built": time.strftime("%Y-%m-%d %H:%M"),
            "evaluation": ev.payload if ev else None, "controls": controls}
    _write(out / "index.html", render_page(results, meta).encode("utf-8"))
    _write(out / "report.json", json.dumps({"meta": meta, "curves": results}, indent=1, default=float).encode())
    print(json.dumps({"page": str(out / "index.html"), "curves": len(results), "failed": failed,
                      "wall_s": round(time.time() - t0, 1)}), flush=True)
    return 1 if failed else 0
