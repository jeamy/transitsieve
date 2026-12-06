"""Named seed streams from the method version's master seed (implementation plan T3, T4).

Every random choice (the 40 stars, the split by star, a scrambling order, an injection, the pseudonyms) draws from a
stream of its own, so adding a stream never shifts another and each draw can be redone from the master seed and the
stream's name alone. The name and the derived entropy are recorded with what was drawn.
"""

from __future__ import annotations

import hashlib

import numpy as np


def stream_entropy(master: int, name: str) -> int:
    """The stream's 256-bit entropy: SHA-256 of the master seed and the name, independent of numpy's version."""
    if master < 0 or not name:
        raise ValueError("a master seed is a non-negative integer and a stream has a name")
    return int.from_bytes(hashlib.sha256(f"{master}\n{name}".encode()).digest(), "big")


def stream(master: int, name: str) -> np.random.Generator:
    """A generator for the named stream (PCG64 through SeedSequence)."""
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence(stream_entropy(master, name))))
