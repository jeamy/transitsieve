"""`transitsieve dossiers`: a dossier and a plot sheet for every signal of a method version (implementation plan T5).

Refused unless every task of the sample has been analysed by the method file given (same SHA-256), so a set is never
partial and the panels belong to the numbers. Each light curve gets its pseudonym (`pseudonyms.py`), written to the
sealed ledger as `Pseudonym` `<batch>/<pid>` with the star, variant, stream and entropy; nothing else records the link.
A worker per light curve reads it again with the same cuts, prepares it as the analysis did (`prepare_series`: the
clipped-point count is held against the `QualityCut` record), renders each signal's sheet and dossier, runs every
check (and, since only this module knows the star, that the star's number is in neither), and writes
`<cache>/dossiers/<method>/<batch>/<template>/<pid>.md` and `.jpg`, `<template>` the first 12 hex digits of the
template's SHA-256, so a changed template is a new version beside the old one. The public `Dossier` record, keyed
`<method>/<batch>/<template>/<pid>`, holds the digests, sizes, JPEG quality, method and template digests: no star, no signal key.
The public `PoolScore` record under the same key holds the signal's SDE and SNR at full precision, arm A's input
(`arms/a.py`); the dossier shows them rounded. `PoolDiagnostics` beside it holds what arm A+ reads. Workers run within the
machine's limits as the analysis does (`limits.py`).
"""

from __future__ import annotations

import hashlib
import json
import os
import time
import tomllib
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np

from .. import limits
from ..analysis.read import files_of, read_star
from ..analysis.run import CONTROL_VARIANTS, load_method, prepare_series, record_key, split_key, stellar_row, tasks_of
from ..analysis.search import in_transit
from ..dossier import band, checks, sheet, text
from ..records import RecordStore
from ..records.sealed import SealedLedger
from .pseudonyms import assign


def signals_of(store: RecordStore, name: str) -> dict[tuple[int, str], list[tuple[int, dict]]]:
    out: dict[tuple[int, str], list[tuple[int, dict]]] = {}
    for r in store.records("Signal"):
        parts = split_key(r.key)
        if len(parts) != 4 or parts[0] != name or parts[2] in CONTROL_VARIANTS:
            continue
        out.setdefault((int(parts[1]), parts[2]), []).append((int(parts[3]), r.payload))
    return {k: sorted(v, key=lambda x: x[0]) for k, v in out.items()}


def diagnostics_of(spid: str, sig: dict[str, Any]) -> dict[str, Any]:
    """The `PoolDiagnostics` payload of a signal: what arm A+ may read of it, under the pseudonym. A record of its own,
    so that the `PoolScore` of an earlier dossier set keeps its digest. None: the search could not measure it. Pure."""
    return {"pid": spid, "method": sig["method"], "odd_even_sigma": sig["odd_even_sigma"],
            "secondary_sigma": sig["secondary_sigma"], "centroid_sigma": sig["centroid"]["significance_sigma"],
            "crowdsap": sig["crowdsap"], "depth_ppm": sig["depth_ppm"]}


def _write(path: Path, data: bytes) -> None:
    tmp = path.with_name(path.name + ".part")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def render_curve(cache: Path, method_path: Path, kic: int, variant: str, pid: str, out_dir: Path,
                 batch: str) -> list[dict[str, Any]]:
    method, sha = load_method(method_path)
    name = method["name"]
    store = RecordStore(cache / "records")
    sigs = signals_of(store, name).get((kic, variant), [])
    cut_rec = store.get("QualityCut", record_key(method, kic, variant))
    if cut_rec is None:
        raise ValueError(f"no QualityCut of {record_key(method, kic, variant)}")
    s, _ = read_star(cache, files_of(store, kic, variant), method)
    s, flat, trend, _, _, clipped = prepare_series(s, method, stellar_row(cache, kic, variant), None)
    if clipped != cut_rec.payload["clipped_upward"]:
        raise ValueError(f"{kic}/{variant}: {clipped} points clipped, the analysis clipped {cut_rec.payload['clipped_upward']}")
    buffer = method["search"]["mask_buffer"]
    tsha = band.template_sha256()
    written = []
    for n, sig in sigs:
        if sig["method"] != sha:
            raise ValueError(f"signal {record_key(method, kic, variant)}/{n} is of another method file")
        spid = f"{pid}-{n}"
        others = [o for m, o in sigs if m != n]
        mask = np.zeros(len(s.time), bool)
        for o in others:
            mask |= in_transit(s.time, o["period"], o["t0"], o["duration_hours"] / 24 * (0.5 + buffer))
        x = sheet.SheetInput(pid=spid, time=s.time, raw=s.flux, trend=trend, flat=flat, err=s.flux_err, mask=mask,
                             period=sig["period"], t0=sig["t0"], duration=sig["duration_hours"] / 24,
                             depth_ppm=sig.get("depth_ppm"), odd_ppm=sig.get("odd_ppm"), even_ppm=sig.get("even_ppm"),
                             secondary_ppm=sig.get("secondary_ppm"))
        jpeg, quality = sheet.render(x)
        siblings = [(f"{pid}-{m}", o["period"] / sig["period"]) for m, o in sigs if m != n]
        facts = text.facts_of(spid, f"{spid}.jpg", sig, siblings=siblings, cuts=cut_rec.payload,
                              events=sheet.event_summary(sheet.events_of(x)))
        body = text.render(facts)
        problems = checks.dossier_problems(body) + checks.jpeg_problems(jpeg)
        if str(kic) in body:  # the KIC, or on TESS the TIC
            problems.append("the star's number")
        if problems:
            raise ValueError(f"{spid}: " + "; ".join(problems))
        _write(out_dir / f"{spid}.md", body.encode("utf-8"))
        _write(out_dir / f"{spid}.jpg", jpeg)
        rec = {"pid": spid, "picture": f"{spid}.jpg", "method": sha, "template": tsha,
               "text_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(), "text_bytes": len(body.encode("utf-8")),
               "text_lines": body.count("\n"), "sheet_sha256": hashlib.sha256(jpeg).hexdigest(),
               "sheet_bytes": len(jpeg), "jpeg_quality": quality}
        prefix = "tess/" if method.get("mission") == "TESS" else ""
        store.put("Dossier", f"{prefix}{name}/{batch}/{tsha[:12]}/{spid}", rec)
        # arm A's input (T7): the frozen score at full precision under the pseudonym, since the dossier shows it
        # rounded and the arms may not read the sealed ledger that links a pseudonym to its signal
        key = f"{prefix}{name}/{batch}/{tsha[:12]}/{spid}"
        store.put("PoolScore", key, {"pid": spid, "method": sha, "sde": sig["sde"], "snr": sig.get("snr")})
        store.put("PoolDiagnostics", key, diagnostics_of(spid, sig))  # arm A+'s input besides the score (Phase 5)
        written.append(rec)
    return written


def cmd_dossiers(cache: Path, method_path: Path, config: Path, workers: int | None, only: set[int] | None,
                 batch: str = "sample-40", sample_key: str = "sample-40") -> int:
    method, sha = load_method(method_path)
    name = method["name"]
    store = RecordStore(cache / "records")
    tasks = tasks_of(store, only, False, sample_key)
    missing = [f"{k}/{v}" for k, v in tasks
               if (r := store.get("StarAnalysis", record_key(method, k, v))) is None or r.payload["method"] != sha]
    if missing:
        raise SystemExit(f"{len(missing)} of {len(tasks)} tasks not analysed with this method file: {missing[:5]}")
    sigs = signals_of(store, name)
    curves = [t for t in tasks if t in sigs]
    master = tomllib.loads(config.read_text())["master_seed"]
    pids = assign(master, batch, curves)
    sealed = SealedLedger(cache / "sealed")
    for (kic, variant), p in sorted(pids.items()):
        sealed.put("Pseudonym", f"{batch}/{p['pid']}", {"kic": kic, "variant": variant, "batch": batch,
                                                        "stream": p["stream"], "entropy": p["entropy"]})
    out_dir = cache / "dossiers" / name / batch / band.template_sha256()[:12]
    out_dir.mkdir(parents=True, exist_ok=True)
    cap = limits.max_workers()
    workers = cap if workers is None else min(workers, cap)
    used = limits.pin()
    limits.worker_init()
    t0 = time.time()
    print(json.dumps({"curves": len(curves), "signals": sum(len(sigs[c]) for c in curves), "workers": workers,
                      "cores": used, "cpu_share": limits.CPU_SHARE, "out": str(out_dir)}), flush=True)
    failed, sizes = 0, []
    with ProcessPoolExecutor(max_workers=workers, initializer=limits.worker_init) as pool:
        futs = {pool.submit(render_curve, cache, method_path, kic, v, pids[(kic, v)]["pid"], out_dir, batch): (kic, v)
                for kic, v in curves}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                pid = pids[futs[f]]["pid"]
                try:
                    recs = f.result()
                    sizes += [(r["text_bytes"], r["sheet_bytes"], r["jpeg_quality"]) for r in recs]
                    print(json.dumps({"curve": pid, "dossiers": len(recs)}), flush=True)
                except Exception as e:  # reported by pseudonym; the star stays in the sealed ledger
                    failed += 1
                    print(json.dumps({"curve": pid, "error": repr(e)}), flush=True)
    summary = {"dossiers": len(sizes), "failed": failed, "wall_s": round(time.time() - t0, 1)}
    if sizes:
        arr = np.asarray(sizes, float)
        summary |= {"text_bytes_max": int(arr[:, 0].max()), "sheet_bytes_median": int(np.median(arr[:, 1])),
                    "sheet_bytes_max": int(arr[:, 1].max()), "jpeg_quality_min": int(arr[:, 2].min())}
    print(json.dumps(summary), flush=True)
    return 1 if failed else 0
