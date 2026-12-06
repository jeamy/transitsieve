"""The environment a method version ran in: Python, every dependency, the numeric backend, the lockfile.

Reproducibility of the numeric result is asserted against this pinned environment (pilot plan, "Repository and
integration with FORUM"), so every manifest carries `environment()`. numpy's and scipy's wheels name the BLAS/LAPACK
library they were built with (scipy-openblas and its version); those decide the last bits of a BLS power. The
"openblas configuration" string also names the kernel OpenBLAS chose for this CPU at run time (DYNAMIC_ARCH: Haswell,
SkylakeX, …), so two hosts with the same lock can still differ there, and the record shows it.
"""

from __future__ import annotations

import hashlib
import importlib.metadata as md
import platform
import sys
from pathlib import Path
from typing import Any

from . import __version__

# the direct dependencies of pyproject.toml; their own dependencies are pinned by uv.lock, whose digest is recorded
PACKAGES = ("numpy", "scipy", "astropy", "astroquery", "lightkurve", "wotan", "matplotlib", "pillow", "httpx")
NUMERIC = ("numpy", "scipy")


def _wheel_tags(dist: md.Distribution) -> list[str]:
    """The tags of the installed wheel (its WHEEL file), so a source build or another platform's wheel shows."""
    text = dist.read_text("WHEEL") or ""
    return [line.split(":", 1)[1].strip() for line in text.splitlines() if line.startswith("Tag:")]


def _build_config(name: str) -> dict[str, Any]:
    """BLAS and LAPACK as the package reports them (`show_config(mode="dicts")`): name, version, openblas config."""
    module = __import__(name)
    config = module.show_config(mode="dicts")
    deps = config.get("Build Dependencies", {})
    return {key: {k: v for k, v in deps.get(key, {}).items() if k in ("name", "version", "openblas configuration")}
            for key in ("blas", "lapack")}


def lockfile(root: Path | None = None) -> dict[str, str] | None:
    """The SHA-256 of uv.lock in the checkout this package runs from, or None when it runs from an installed wheel."""
    root = root or Path(__file__).resolve().parents[2]
    path = root / "uv.lock"
    if not path.is_file():
        return None
    return {"path": "uv.lock", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def environment() -> dict[str, Any]:
    """The pinned environment as one JSON-ready record; the same environment gives the same record."""
    packages: dict[str, Any] = {}
    for name in PACKAGES:
        dist = md.distribution(name)
        entry: dict[str, Any] = {"version": dist.version}
        if name in NUMERIC:
            entry["wheel"] = _wheel_tags(dist)
            entry["build"] = _build_config(name)
        packages[name] = entry
    return {
        "transitsieve": __version__,
        "python": {"version": platform.python_version(), "implementation": platform.python_implementation(),
                   "build": list(platform.python_build())},
        "platform": {"system": platform.system(), "machine": platform.machine(), "libc": list(platform.libc_ver())},
        "byteorder": sys.byteorder,
        "packages": packages,
        "lock": lockfile(),
    }
