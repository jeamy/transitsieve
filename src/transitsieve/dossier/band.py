"""The band file for arm C and the template's digest (implementation plan T5).

`band.md` holds the 20 band dossiers in arm B's rank order, so one reading step covers them (F2's worked example); it
is checked by `checks.band_problems` and refused when a check fails. `template_sha256` digests the sources that shape
what a reviewer sees (the text template, the sheet, its style and the checks), recorded with every dossier so a frozen
one can be re-rendered or diffed against the version the reviewer saw (pilot plan, flow step 3).
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from . import checks

HERE = Path(__file__).parent
TEMPLATE_FILES = ("text.py", "sheet.py", "style.mplstyle", "checks.py", "band.py")


def template_sha256() -> str:
    h = hashlib.sha256()
    for name in TEMPLATE_FILES:
        data = (HERE / name).read_bytes()
        h.update(f"{name}\n{len(data)}\n".encode())
        h.update(data)
    return h.hexdigest()


def band(ordered: list[tuple[str, str]]) -> str:
    """`ordered`: (pseudonym, dossier text) in rank order. The band file, or ValueError with every failed check."""
    if not ordered:
        raise ValueError("an empty band")
    pids = [p for p, _ in ordered]
    if len(set(pids)) != len(pids):
        raise ValueError("a pseudonym twice in the band")
    parts = ["# Band", "", "The dossiers in this file, in order: " + ", ".join(pids) + ".", ""]
    for pid, body in ordered:
        if not body.startswith(f"# Signal {pid}\n"):
            raise ValueError(f"the dossier given for {pid} is not that signal's")
        parts += ["---", "", body.rstrip("\n").replace(f"# Signal {pid}", f"## Signal {pid}", 1), ""]
    out = "\n".join(parts).replace("\n## Alternatives", "\n### Alternatives").replace("\n## Data", "\n### Data")
    problems = checks.band_problems(out)
    if problems:
        raise ValueError("band refused: " + "; ".join(problems))
    return out
