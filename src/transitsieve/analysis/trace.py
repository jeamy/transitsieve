"""Reconstruct the search prefix at a higher stopping threshold, before alias merging."""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import tempfile
from functools import cache
from pathlib import Path
from typing import Any, Callable

from ..env import environment
from ..records import digest
from .search import Candidate, merge_aliases


def _file_hash(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


@cache
def _implementation() -> str:
    package = Path(__file__).resolve().parents[1]
    code = {
        str(p.relative_to(package)): _file_hash(p)
        for d in ("analysis", "controls")
        for p in sorted((package / d).rglob("*"))
        if p.is_file() and p.suffix in {".py", ".cu"}
    }
    return digest({"schema": 1, "environment": environment(), "code": code})


def identity(files: list[dict[str, Any]], control: str | None, star: dict[str, Any] | None,
             method: dict[str, Any], backend: str = "cpu") -> str:
    """Hash of everything that determines the sieve trajectory except `name` and `search.sde_threshold`."""
    params = {
        k: ({sk: sv for sk, sv in v.items() if sk != "sde_threshold"} if k == "search" and isinstance(v, dict) else v)
        for k, v in method.items()
        if k != "name"
    }
    return digest({
        "implementation": _implementation(),
        "backend": backend,
        "files": [(f["key"], f["sha256"]) for f in files],
        "control": control,
        "stellar": {k: (star or {}).get(k) for k in ("radius", "mass")},
        "parameters": params,
    })


def prefix(trace: dict[str, Any], method: dict[str, Any]) -> tuple[list[Candidate], int]:
    threshold = method["search"]["sde_threshold"]
    if threshold < trace["threshold"]:
        raise ValueError("the stored search stopped at a higher threshold")
    found: dict[int, Candidate] = {}
    passes = trace["passes"]
    for entry in trace["peaks"]:
        c = Candidate(**(entry["candidate"] | {"aliases": []}))
        if c.sde < threshold:
            passes = c.pass_
            break
        if entry["repeat"] is None:
            found[c.pass_] = c
        else:
            alias = {"period": c.period, "t0": c.t0, "ratio": 1.0, "sde": c.sde, "pass": c.pass_, "repeat": True}
            if c.sde_raw is not None:
                alias["sde_raw"] = c.sde_raw
            found[entry["repeat"]].aliases.append(alias)
    return merge_aliases(list(found.values()), method), passes


def run(root: Path, trace_id: str, method: dict[str, Any],
        search_fn: Callable[[dict[str, Any]], tuple[list[Candidate], int]]) -> tuple[list[Candidate], int, bool]:
    """Return `(candidates, passes, replayed)` using or updating the trace stored under `trace_id`."""
    root.mkdir(parents=True, mode=0o700, exist_ok=True)
    path = root / (trace_id + ".json")
    with (root / (trace_id + ".lock")).open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if path.exists():
            saved = json.loads(path.read_text())
            if saved["identity"] != trace_id or digest(saved["trace"]) != saved["sha256"]:
                raise ValueError("search trace digest mismatch")
            if saved["trace"]["threshold"] <= method["search"]["sde_threshold"]:
                found, passes = prefix(saved["trace"], method)
                return found, passes, True
        trace: dict[str, Any] = {}
        found, passes = search_fn(trace)
        with tempfile.NamedTemporaryFile(mode="w", dir=root, delete=False) as out:
            try:
                json.dump({"identity": trace_id, "sha256": digest(trace), "trace": trace}, out, allow_nan=False)
                out.flush()
                os.fsync(out.fileno())
                os.replace(out.name, path)
            finally:
                Path(out.name).unlink(missing_ok=True)
        return found, passes, False
