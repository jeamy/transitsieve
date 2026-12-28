"""`transitsieve analyse`: the analysis worker over the sample's stars (implementation plan T2).

Per star and variant (`dr25`, and `inj1`/`inj2`/`inj3` where the sample fetched one): read with the cuts, normalize,
clip, detrend, sieve, measure. Written through the store, keyed by method version, star and variant:
`QualityCut`, one `Signal` per candidate, `StarAnalysis` (inputs by SHA-256, grid, passes); the CPU time goes to the
provenance, so a second run on the same inputs writes nothing new: a different number is a `DigestConflict`, which
is the replay check of the pilot plan's Phase 1 exit. Stars run in parallel processes, one core each, within the
machine's limits (`limits.py`: half the cores, 80 % of their time); tasks already analysed under the same method
version are skipped, so a stopped run resumes.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import sys
import time
import tomllib
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np

from .. import limits
from ..records import RecordStore
from . import prep, search, variability
from .measure import measure
from .read import Series, files_of, read_star


CONTROL_VARIANTS = ("inv", "scr1", "scr2", "scr3", "scr")  # scr: a TESS star's own sector order (Phase 3)


def load_method(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    return tomllib.loads(raw.decode()), hashlib.sha256(raw).hexdigest()


_STELLAR: tuple[Path, dict[int, dict[str, Any]]] | None = None
_TIC: tuple[tuple, dict[int, dict[str, Any]]] | None = None
_STORES: dict[Path, RecordStore] = {}  # a worker's stores: a new one would read every record again for each star
_SEARCHED: dict[tuple[Path, str], dict[int, set[int]]] = {}
TESS_VARIANTS = ("tess", "inj")  # Phase 3: the SPOC curve and its blind injection (P3.4)


def record_key(method: dict[str, Any], kic: int, variant: str) -> str:
    """A curve's record key: a TESS method's records carry the mission first (Phase 3 plan, P3.1), Kepler's do not."""
    return ("tess/" if method.get("mission") == "TESS" else "") + f"{method['name']}/{kic}/{variant}"


def split_key(key: str) -> list[str]:
    """The parts of a record key without the mission prefix."""
    parts = key.split("/")
    return parts[1:] if parts[0] == "tess" else parts


def stellar_row(cache: Path, kic: int, variant: str = "dr25") -> dict[str, Any] | None:
    """Radius and mass of the star: the DR25 stellar table for Kepler, the cached TIC rows for TESS (`kic` is then
    the TIC id)."""
    if variant in TESS_VARIANTS:
        global _TIC
        files = sorted((Path(cache).resolve() / "catalogs").glob("tic-*.json"))
        seen = tuple((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in files)
        if _TIC is None or _TIC[0] != seen:  # read once a process, again when a chunk was added
            rows: dict[int, dict[str, Any]] = {}
            for p in files:
                rows |= {int(r["ID"]): {"radius": r.get("rad"), "mass": r.get("mass")}
                         for r in json.loads(p.read_text())["data"]}
            _TIC = (seen, rows)
        row = _TIC[1].get(kic)
        return None if row is None else dict(row)
    from ..archive.catalogs import catalog_path, read_tap_csv
    global _STELLAR
    root = Path(cache).resolve()
    if _STELLAR is None or _STELLAR[0] != root:
        _STELLAR = (root, {r["kepid"]: r for r in read_tap_csv(catalog_path(cache, "stellar"))})
    return _STELLAR[1].get(kic)


def prepare_series(s: Series, method: dict[str, Any], star: dict[str, Any] | None,
                   control: str | None = None,
                   order: tuple[int, ...] | None = None) -> tuple[Series, np.ndarray, np.ndarray, dict[str, Any], search.Plan, int]:
    """Normalizes, scrambles, upward-clips, detrends, inverts (before variability removal) and removes guarded
    variability. Shared by `analyse_series` and dossier plot rendering so raw and detrended panels agree in sign."""
    from ..controls import transforms

    s = prep.normalize(s)
    if control in transforms.ORDERS:
        s = transforms.scramble(s, control)
    elif control == "scr":  # TESS: the order comes with the control's record
        if not order:
            raise ValueError("a TESS scrambled control needs its sector order")
        s = transforms.scramble(s, tuple(order))
    s, clipped = prep.clip_upward(s, method["preprocess"]["clip_sigma_upper"], method["preprocess"]["clip_iterations"])
    span = float(s.time.max() - s.time.min())
    p = search.plan(method, span, star)
    flat, trend, det = prep.detrend(s, method, p.d_max)
    if control == "inv":
        s = transforms.invert_series(s)
        flat = transforms.invert(flat)
        trend = transforms.invert(trend)
    if "variability" in method:  # kepler-2 on; kepler-1's records have no such field
        flat, removed = variability.remove(s.time, flat, s.flux_err, s.quarter, p.durations, det["window_days"],
                                           method["variability"])
        det = det | {"variability": removed}
    return s, flat, trend, det, p, clipped


def analyse_series(s: Series, method: dict[str, Any], star: dict[str, Any] | None, control: str | None = None,
                   *, backend: str = "cpu", trace_root: Path | None = None,
                   trace_id: str | None = None, order: tuple[int, ...] | None = None) -> dict[str, Any]:
    """Everything after reading: the golden test runs this on its fixture. `control` names a T3 control: `scr1`-`scr3`
    move the quarters after the normalization, `inv` inverts the detrended series right after detrending
    (KSCI-19114-002, sections 2.3, 2.4)."""
    s, flat, _, det, p, clipped = prepare_series(s, method, star, control, order)
    span = float(s.time.max() - s.time.min())
    t0 = time.process_time()
    replayed = False
    if trace_root is not None and trace_id is not None:
        from . import trace as trace_mod

        found, passes, replayed = trace_mod.run(
            trace_root, trace_id, method,
            lambda tr: search.sieve(s.time, flat, s.flux_err, p, method, backend=backend, trace=tr),
        )
    else:
        found, passes = search.sieve(s.time, flat, s.flux_err, p, method, backend=backend)
    signals = [measure(s, flat, c, [o for o in found if o is not c], method) for c in found]
    out = {"signals": signals, "passes": passes, "clipped": clipped, "detrend": det, "grid": p.describe(),
           "points": int(np.isfinite(flat).sum()), "span_days": span, "search_cpu_s": time.process_time() - t0}
    if trace_root is not None and trace_id is not None:
        out["trace_replayed"] = replayed
    return out


def _round(x: Any) -> Any:
    """Floats to 12 significant digits: the records hold the numeric result, not the last bits of the platform."""
    if isinstance(x, float):
        return float(f"{x:.12g}")
    if isinstance(x, dict):
        return {k: _round(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_round(v) for v in x]
    return x


def searched_sectors(store: RecordStore, sample_key: str) -> dict[int, set[int]]:
    """Star -> the sectors it may be searched on, for a sample that withholds sectors; empty for any other. A `Sample` is
    written once, so it is read once a process."""
    at = (store.root.resolve(), sample_key)
    if at not in _SEARCHED:
        rec = store.get("Sample", sample_key)
        _SEARCHED[at] = {int(s["tic"]): set(s["sectors"]) for s in (rec.payload["stars"] if rec else []) if "withheld" in s}
    return _SEARCHED[at]


def analyse_star(cache: Path, method_path: Path, kic: int, variant: str, sample_key: str = "sample-40",
                 *, backend: str = "cpu", traces: bool = False) -> dict[str, Any]:
    method, sha = load_method(method_path)
    name = method["name"]
    store = _STORES.setdefault((cache / "records").resolve(), RecordStore(cache / "records"))
    cpu0, wall0 = time.process_time(), time.time()
    control = order = None
    base = "tess" if method.get("mission") == "TESS" else "dr25"  # the curve a control is built from
    if variant in CONTROL_VARIANTS:
        from ..controls.run import controls_of

        item = controls_of(store, sample_key).get((kic, variant))
        if item is None:
            raise ValueError(f"no {variant} control of {kic}: run `transitsieve controls` first")
        control = variant
        order = tuple(item["order"]) if variant == "scr" else None
        files = files_of(store, kic, base)
        if [{"key": f["key"], "sha256": f["sha256"]} for f in files] != item["source"]:
            raise ValueError(f"the {base} files of {kic} differ from those its {variant} control lists")
    else:
        files = files_of(store, kic, variant)
        if variant == "inj" and method.get("mission") == "TESS":  # the sample's own injection, not another's
            item = store.get("InjectItem", f"{sample_key}/{kic}/inj")
            if item is None or [{"key": f["key"], "sha256": f["sha256"]} for f in files] != item.payload["injected"]:
                raise ValueError(f"the injected files of {kic} are not those of {sample_key}'s injection")
    if not files:
        raise ValueError(f"no {variant} files of {kic} in the manifest")
    allowed = searched_sectors(store, sample_key).get(kic) if method.get("mission") == "TESS" else None
    if allowed is not None and sorted(f["facts"]["sector"] for f in files) != sorted(allowed):
        raise ValueError(f"the {variant} files of {kic} are not exactly its searched sectors")
    s, cuts = read_star(cache, files, method)
    star = stellar_row(cache, kic, base if control else variant)
    trace_root = trace_id = None
    if traces:
        from . import trace as trace_mod

        trace_root = cache / "traces"
        trace_id = trace_mod.identity(files, control if order is None else f"{control}:{list(order)}", star, method,
                                      backend)
    out = analyse_series(s, method, star, control, backend=backend, trace_root=trace_root, trace_id=trace_id,
                         order=order)
    key = record_key(method, kic, variant)  # Phase 3, P3.1
    cuts |= {"clipped_upward": out["clipped"], "detrend": out["detrend"]}
    states = [store.put("QualityCut", key, _round(cuts))]
    for i, sig in enumerate(out["signals"], 1):
        states.append(store.put("Signal", f"{key}/{i}", _round(sig | {"method": sha})))
    cpu = time.process_time() - cpu0
    summary = {"method": sha, "inputs": s.files, "points": out["points"], "span_days": out["span_days"],
               "grid": out["grid"], "passes": out["passes"], "signals": len(out["signals"]),
               "star": {k: (star or {}).get(k) for k in ("radius", "mass")}}
    if control:
        summary["control"] = control
    prov = {"backend": backend, "cpu_s": round(cpu, 2), "search_cpu_s": round(out["search_cpu_s"], 2),
            "wall_s": round(time.time() - wall0, 2), "host": platform.node()}
    if "trace_replayed" in out:
        prov["trace_replayed"] = out["trace_replayed"]
    states.append(store.put("StarAnalysis", key, _round(summary), provenance=prov))
    return {"key": key, "signals": len(out["signals"]), "passes": out["passes"], "cpu_s": round(cpu, 1),
            "periods": out["grid"]["periods"], "new": "written" in states}


def tasks_of(store: RecordStore, only: set[int] | None, controls: bool = False,
             sample_key: str = "sample-40") -> list[tuple[int, str]]:
    """The sample's stars with their variants; with `controls`, their T3 controls instead. A star that lists its
    `tasks` (Phase 1) has exactly those, its control among them where it is a control star."""
    rec = store.get("Sample", sample_key)
    if rec is None:
        raise SystemExit("no sample: run `transitsieve fetch sample` first")
    listed = None
    if controls and not any("tasks" in s for s in rec.payload["stars"]):
        from ..controls.run import controls_of

        listed = sorted(controls_of(store, sample_key))
        if not listed:
            raise SystemExit("no controls: run `transitsieve controls` first")
    out = []
    for s in rec.payload["stars"]:
        star = s["kic"] if "kic" in s else s["tic"]  # a TESS sample names TIC ids (Phase 3)
        if only and star not in only:
            continue
        if "tasks" in s:  # Phase 1: one curve a star, a control star's control included
            out += [(star, v) for v in s["tasks"] if (not controls or v in CONTROL_VARIANTS)
                    and not (v == "inj" and "tic" in s
                             and store.get("InjectItem", f"{sample_key}/{star}/inj") is None)]  # TESS: no injection
            continue
        if listed is not None:
            out += [(k, v) for k, v in listed if k == s["kic"]]
            continue
        out.append((s["kic"], "dr25"))
        out += [(s["kic"], p) for p in s["products"] if p.startswith("inj")]
    return out


def done_of(store: RecordStore, method_name: str, sha: str) -> set[tuple[int, str]]:
    """The tasks already analysed under this method version: a stopped run resumes without them."""
    out = set()
    for r in store.records("StarAnalysis"):
        m, kic, variant = split_key(r.key)
        if m == method_name and r.payload["method"] == sha:
            out.add((int(kic), variant))
    return out


def cmd_analyse(cache: Path, method_path: Path, workers: int | None, only: set[int] | None, *, replay: bool = False,
                controls: bool = False, sample_key: str = "sample-40", backend: str = "cpu",
                traces: bool = False) -> int:
    if replay and traces:
        raise SystemExit("--replay runs the full search from scratch and cannot be combined with --traces")
    method, sha = load_method(method_path)
    store = RecordStore(cache / "records")
    store.put("MethodVersion", ("tess/" if method.get("mission") == "TESS" else "") + method["name"], {"name": method["name"], "sha256": sha, "config": method},
              provenance={"file": str(method_path)})
    tasks = tasks_of(store, only, controls, sample_key)
    done = set() if replay else done_of(store, method["name"], sha)
    todo = [t for t in tasks if t not in done]
    cap = 1 if backend == "cuda" else limits.max_workers()
    if workers is None or workers > cap:
        if workers is not None:
            print(json.dumps({"note": f"{workers} workers asked, at most {cap} for {backend}"}), flush=True)
        workers = cap
    used = limits.pin()
    limits.worker_init()
    t0 = time.time()
    failed = 0
    print(json.dumps({"tasks": len(tasks), "backend": backend, "done_before": len(tasks) - len(todo), "workers": workers, "cores": used,
                      "cpu_share": limits.CPU_SHARE}), flush=True)
    with ProcessPoolExecutor(max_workers=workers, initializer=limits.worker_init) as pool:
        if todo and backend == "cuda":
            from .cuda import check_device
            try:
                pool.submit(check_device).result()
            except RuntimeError as exc:
                print(json.dumps({"backend": backend, "error": str(exc)}), flush=True)
                return 1
        futs = {pool.submit(analyse_star, cache, method_path, kic, v, sample_key, backend=backend, traces=traces): (kic, v) for kic, v in todo}
        with limits.Throttle(lambda: list(getattr(pool, "_processes", {}) or {})):
            for f in as_completed(futs):
                try:
                    print(json.dumps(f.result(), sort_keys=True), flush=True)
                except Exception as e:  # one star's failure is reported, the others go on
                    failed += 1
                    print(json.dumps({"key": f"{method['name']}/{futs[f][0]}/{futs[f][1]}", "error": repr(e)}), flush=True)
    print(json.dumps({"tasks": len(todo), "failed": failed, "workers": workers, "wall_s": round(time.time() - t0, 1),
                      "python": sys.version.split()[0]}), flush=True)
    return 1 if failed else 0
