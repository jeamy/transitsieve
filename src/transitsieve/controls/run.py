"""`transitsieve controls`: the inverted and scrambled controls of the sample's stars, listed (implementation plan T3).

For every star of the sample (in a Phase 1 sample only the control stars, each with the one control it lists): an
inverted control (`inv`) and one scrambled control in an order drawn from the named
stream `scramble/<kic>` of the sample's master seed (`scr1`, `scr2` or `scr3`, as in the pilot plan: one of the three
DR25 orders a star). Each is a `ControlItem` record keyed `<sample>/<kic>/<variant>`: the transform, the order, the
stream and its entropy, and the star's DR25 files by SHA-256 from which the analysis builds it. The curves themselves
are not written: the transforms are deterministic and run inside the analysis (`analyse --controls`).
"""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

from ..analysis.read import files_of
from ..records import RecordStore
from ..records.seeds import stream, stream_entropy
from .transforms import ORDERS, tess_order

RECORD = "ControlItem"


def order_of(master: int, kic: int) -> tuple[str, str, int]:
    name = f"scramble/{kic}"
    pick = sorted(ORDERS)[int(stream(master, name).integers(len(ORDERS)))]
    return pick, name, stream_entropy(master, name)


def tess_controls(store: RecordStore, master: int, sample_key: str, stars: list[dict],
                  only: set[int] | None) -> dict[str, int]:
    """A TESS field's control stars (Phase 3): `inv`, or `scr` with the star's own sector order (`tess_order`, the
    stream `scramble/<tic>`), each built from the star's SPOC files."""
    counts: dict[str, int] = {}
    for s in stars:
        tic = int(s["tic"])
        wanted = [v for v in s["tasks"] if v in ("inv", "scr")]
        if not wanted or (only is not None and tic not in only):
            continue
        files = files_of(store, tic, "tess")
        if not files:
            raise SystemExit(f"no SPOC files of a control star: fetch the sample's light curves first")
        sectors = sorted({int(f["facts"]["sector"]) for f in files})
        for variant in wanted:
            body: dict = {"transform": "invert", "after": "detrend"}
            if variant == "scr":
                name = f"scramble/{tic}"
                body = {"transform": "scramble", "order": list(tess_order(stream(master, name), sectors)),
                        "after": "normalize", "stream": name, "entropy": f"{stream_entropy(master, name):064x}"}
            store.put(RECORD, f"{sample_key}/{tic}/{variant}",
                      {"kic": tic, "variant": variant, "source": [{"key": f["key"], "sha256": f["sha256"]} for f in files]}
                      | body)
            counts[variant] = counts.get(variant, 0) + 1
    return counts


def cmd_controls(cache: Path, config: Path, sample_key: str = "sample-40", only: set[int] | None = None) -> int:
    master = tomllib.loads(config.read_text())["master_seed"]
    store = RecordStore(cache / "records")
    rec = store.get("Sample", sample_key)
    if rec is None:
        raise SystemExit("no sample: run `transitsieve fetch sample` first")
    if rec.payload.get("kind") == "tess-field":
        counts = tess_controls(store, int(master), sample_key, rec.payload["stars"], only)
        print(json.dumps({"sample": sample_key, "stars": len(rec.payload["stars"]), "controls": counts}, sort_keys=True))
        return 0
    counts: dict[str, int] = {}
    for s in rec.payload["stars"]:
        kic = s["kic"]
        if only is not None and kic not in only:
            continue
        wanted = [v for v in s.get("tasks", ["inv", "scr"]) if v == "inv" or v.startswith("scr")]
        if not wanted:  # Phase 1: only the control stars have a control
            continue
        files = [{"key": f["key"], "sha256": f["sha256"]} for f in files_of(store, kic, "dr25")]
        if not files:
            raise SystemExit(f"no DR25 files of {kic}: run `transitsieve fetch lc` first")
        order, name, entropy = order_of(master, kic)
        items = {"inv": {"transform": "invert", "after": "detrend"},
                 order: {"transform": "scramble", "order": list(ORDERS[order]), "after": "normalize",
                         "stream": name, "entropy": f"{entropy:064x}"}}
        if "tasks" in s:
            if any(v not in items for v in wanted):
                raise SystemExit(f"{kic}: the sample lists {wanted}, the seed draws {order}")
            items = {v: items[v] for v in wanted}
        for variant, body in items.items():
            store.put(RECORD, f"{sample_key}/{kic}/{variant}", {"kic": kic, "variant": variant, "source": files} | body)
            counts[variant] = counts.get(variant, 0) + 1
    print(json.dumps({"sample": sample_key, "stars": len(rec.payload["stars"]), "controls": counts}, sort_keys=True))
    return 0


def controls_of(store: RecordStore, sample_key: str = "sample-40") -> dict[tuple[int, str], dict]:
    prefix = f"{sample_key}/"
    return {(r.payload["kic"], r.payload["variant"]): r.payload for r in store.records(RECORD) if r.key.startswith(prefix)}
