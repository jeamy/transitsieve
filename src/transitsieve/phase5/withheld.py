"""The withheld-sector description of Phase 5: Phase 3's test on the shortlists of A, A+ and B, with one correction.

Phase 3 counted a dip whose centroid shift has no measured significance (for example a single transit in the withheld
sector) as "reproduced on target". Here it is "centroid unavailable". Phase 3's own rule stays as it was run.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from ..phase3 import withheld as p3

ARMS = ("A", "A+", "B")
UNAVAILABLE = "centroid unavailable"
OUTCOMES = (*p3.OUTCOMES, UNAVAILABLE)


def outcome(row: dict[str, Any]) -> str:
    """The outcome of a row Phase 3's rule has judged. Pure."""
    if row["outcome"] == "reproduced on target" and row["centroid_sigma"] is None:
        return UNAVAILABLE
    return row["outcome"]


def run(cache: Path, method_path: Path, sample_key: str, batches: list[str], template: str) -> dict[str, Any]:
    from ..records import RecordStore

    sample = RecordStore(cache / "records").get("Sample", sample_key)
    first, last = sample.payload["rules"]["sectors"]
    if not all(s.get("withheld") and all(first <= n <= last for n in s["withheld"]) for s in sample.payload["stars"]):
        raise PermissionError("a star of the sample names no withheld sector within the sample's range: nothing opens")
    return p3.run(cache, method_path, sample_key, batches, template, arms_of=ARMS, reclassify=outcome)
