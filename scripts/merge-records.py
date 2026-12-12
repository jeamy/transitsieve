"""Merge the analysis records of another machine's store into this one (a split run, e.g. host 174, 2026-12-12).

    uv run python scripts/merge-records.py <their records dir> <method name> [<this records dir>]

Every QualityCut, Signal and StarAnalysis under `<method name>/` goes in through `RecordStore.put`, with its own
provenance (the other host's name included): a key held here with another payload stops the merge with a
DigestConflict, a key held with the same payload is left as it is. The other store is checked first (`verify`).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from transitsieve.records import RecordStore

TYPES = ("QualityCut", "Signal", "StarAnalysis")


def merge(theirs: Path, method: str, ours: Path) -> dict[str, dict[str, int]]:
    src, dst = RecordStore(theirs), RecordStore(ours)
    out: dict[str, dict[str, int]] = {}
    for t in TYPES:
        src.verify(t)
        counts = out.setdefault(t, {"written": 0, "exists": 0})
        for r in src.records(t):
            if r.key.startswith(method + "/"):
                counts[dst.put(t, r.key, r.payload, schema=r.schema, provenance=r.provenance)] += 1
    return out


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    ours = Path(sys.argv[3]) if len(sys.argv) == 4 else Path("cache/records")
    print(json.dumps(merge(Path(sys.argv[1]), sys.argv[2], ours), sort_keys=True))
