"""Pseudonyms of light curves (implementation plan T5; pilot plan, "Split by star").

A stable, per-batch, content-blind map from a light curve, a star and variant, to a random opaque ID: each pair gets
its own (decided 2026-12-06), so the ordinary curve and an injected one of the same star look unrelated to a reviewer
who would otherwise see the same noise with one more dip. The ID is five consonants drawn from the named stream
`pseudonym/<batch>/<kic>/<variant>` of the master seed: no vowel, so it never spells a word or a catalogue's name,
and no digit, so the dossier's check against long digit runs stays exact. A signal is `<curve ID>-<n>`, n its rank in
the sieve. A clash within the batch is redrawn from `<stream>/<k>`, the pairs taken in sorted order. The map goes only
to the sealed ledger (`run.py`).
"""

from __future__ import annotations

from ..records.seeds import stream, stream_entropy

ALPHABET = "BCDFGHJKLMNPRSTVWXZ"  # consonants without Q, which reads as a segment label before a digit
LENGTH = 5


def draw(master: int, name: str) -> str:
    rng = stream(master, name)
    return "".join(ALPHABET[int(i)] for i in rng.integers(len(ALPHABET), size=LENGTH))


def assign(master: int, batch: str, curves: list[tuple[int, str]]) -> dict[tuple[int, str], dict]:
    """(kic, variant) to {"pid", "stream", "entropy"}, collision-free within the batch."""
    out: dict[tuple[int, str], dict] = {}
    taken: set[str] = set()
    for kic, variant in sorted(set(curves)):
        base = f"pseudonym/{batch}/{kic}/{variant}"
        name, k = base, 0
        pid = draw(master, name)
        while pid in taken:
            k += 1
            name = f"{base}/{k}"
            pid = draw(master, name)
        taken.add(pid)
        out[(kic, variant)] = {"pid": pid, "stream": name, "entropy": f"{stream_entropy(master, name):064x}"}
    return out
