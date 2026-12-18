"""The evaluator's check of arm C's report (pilot plan, Phase 2, "Verification and fallback"; one batch, step 6).

The report must carry exactly one fenced block

    ```transit-ranking
    11 ABCDF-1
    12 GHJKL-2
    ...
    30 MNPRS-1
    ```

with one line per band member: its rank and its pseudonym. The check:

- the block is there once and parses;
- the ranks run from the band's first rank to its last without a gap, and each band member is there exactly once, with
  no pseudonym that is not in the band;
- the report names no mission, catalogue or identifier (a narrower list than the dossier's, since a report may say
  "confirmed" or "control" in plain English; the patterns of identifiers and coordinates are the same);
- a measurement cited with a unit must be one the dossier of a member the sentence speaks of shows, written the same
  way (`391 ppm`, `26.323 d`, `3.60 h`, `2.6 σ`): the members the sentence names, the members of the heading it stands
  under (`#### 23. PNTBP-1`) and those of the top-level list item it belongs to (`- **DHHCL-1 vs KNLPJ-1.**` and the
  lines indented below it; since deviation 4 of Phase 2, 2026-12-18, a heading or item that names several members holds
  the sentence to all of them); a sentence with no member in any of these is not held to a dossier. A value read off
  a sheet ("roughly 35,000 ppm") is in none;
- and, recorded but not failing: which ranked members' sheets the models viewed in the run.

A report that fails falls back to the base ranking and counts as a failure of arm C.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

BLOCK = re.compile(r"^```transit-ranking[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
LINE = re.compile(r"^\s*(\d{1,3})\s*[.):]?\s+([A-Z]{5}-\d{1,2})\s*$")
PID = re.compile(r"\b[A-Z]{5}-\d{1,2}\b")
REPORT_WORDS = (
    "kepler", "k2", "tess", "gaia", "hipparcos", "2mass", "nasa", "mast", "exofop", "simbad", "villanova",
    "kic", "koi", "tic", "toi", "epic", "kplr", "ktwo", "tce", "dr25", "dr24", "ksci",
    "bjd", "bkjd", "btjd", "pdcsap", "crowdsap", "flfrcsap", "inj1", "inj2", "inj3",
)
LEAKS = (
    (re.compile(r"(?<![A-Za-z0-9])(" + "|".join(map(re.escape, REPORT_WORDS)) + r")(?![A-Za-z0-9])", re.I),
     "a mission or catalogue name"),
    (re.compile(r"\b(KIC|KOI|TIC|TOI|EPIC|Kepler|K2)[- ]?\d+", re.I), "an identifier"),
    (re.compile(r"\d{6,}"), "a run of six or more digits"),
    # the coordinate patterns of the dossier's checks
    (re.compile(r"\b\d{1,3}[h:]\s?\d{1,2}[m:]\s?\d{1,2}(\.\d+)?s?\b"), "a sexagesimal coordinate"),
    (re.compile(r"[+-]?\d{1,3}(\.\d+)?\s?°"), "an angle in degrees"),
    (re.compile(r"\b\d{1,3}d\s?\d{1,2}m\b"), "a sexagesimal coordinate"),
)
# a cited measurement: a number and one of the dossier's units
CITED = re.compile(r"(?<![\w.])([+-]?\d[\d,]*(?:\.\d+)?)\s?(ppm|d|h|σ|mas)(?![\w])")
# a point ends a sentence only before a space or the line's end: not a decimal point, not the one of `PNTBP-1.jpg`
SENTENCE = re.compile(r"(?:[^.\n]|\.(?=\S))+(?:\.|\n|$)")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
TOP_ITEM = re.compile(r"^(?:[-*+]|\d{1,3}[.)])\s")


@dataclass
class Verdict:
    ok: bool
    order: list[str] = field(default_factory=list)  # the band in the report's order
    problems: list[str] = field(default_factory=list)
    viewed: dict[str, bool] = field(default_factory=dict)

    def as_record(self) -> dict:
        return {"ok": self.ok, "order": self.order, "problems": self.problems, "viewed": self.viewed}


def parse_block(report: str) -> tuple[list[tuple[int, str]] | None, list[str]]:
    blocks = BLOCK.findall(report)
    if len(blocks) != 1:
        return None, [f"{len(blocks)} transit-ranking blocks, not one"]
    rows, problems = [], []
    for raw in blocks[0].splitlines():
        if not raw.strip():
            continue
        m = LINE.match(raw)
        if not m:
            problems.append(f"a line of the block does not parse: {raw.strip()[:80]!r}")
            continue
        rows.append((int(m.group(1)), m.group(2)))
    return (None if problems else rows), problems


def leaks(report: str) -> list[str]:
    out = []
    for rx, what in LEAKS:
        for m in rx.finditer(report):
            out.append(f"{what}: {m.group(0)!r}")
    return out


PLUS_MINUS = re.compile(r"(?<![\w.])([+-]?\d[\d,]*(?:\.\d+)?)\s?±\s?[\d,]+(?:\.\d+)?\s?(ppm|d|h|σ|mas)(?![\w])")


def _values(text: str) -> set[tuple[str, str]]:
    """Each number with its unit; a value written `391 ± 30 ppm` gives both 391 ppm and 30 ppm."""
    found = CITED.findall(text) + PLUS_MINUS.findall(text)
    return {(n.replace(",", ""), u) for n, u in found}


def _decimals(n: str) -> int:
    return len(n.split(".")[1]) if "." in n else 0


def _shown(value: tuple[str, str], shown: set[tuple[str, str]]) -> bool:
    """A cited value is the dossier's when it is one the dossier shows, rounded to the digits the report wrote."""
    n, u = value
    d = _decimals(n)
    return any(u == su and _decimals(sn) >= d and round(float(sn), d) == float(n) for sn, su in shown)


def cited_problems(report: str, dossiers: dict[str, str]) -> list[str]:
    body = BLOCK.sub("", report)
    shown = {pid: _values(text) for pid, text in dossiers.items()}
    # under: the members of the heading the line stands under; item: those of the top-level list item it belongs to
    # (its first line and the lines indented below it). Deviation 4 of Phase 2 (2026-12-18): a sentence that compares
    # two members by name in its heading or item ("DHHCL-1 vs KNLPJ-1: ... `0.6 σ` against `2.7 σ`") is held to the
    # dossiers of all of them; before, a heading with several members held it to none and an item to none.
    out, under, item = [], set(), set()
    for line in body.splitlines():
        named = {p for p in PID.findall(line) if p in dossiers}
        if HEADING.match(line):
            under, item = named, set()
        elif TOP_ITEM.match(line):
            item = named
        elif line.strip() and not line[0].isspace():
            item = set()  # a paragraph of its own
        for sentence in SENTENCE.findall(line):
            refs = {p for p in PID.findall(sentence) if p in dossiers} | under | item
            if not refs:
                continue
            for value in sorted(_values(sentence)):
                if not any(_shown(value, shown[p]) for p in refs):
                    out.append(f"{'/'.join(sorted(refs))}: {value[0]} {value[1]} is not in its dossier")
    return out


def verify(report: str, band: list[str], first_rank: int, dossiers: dict[str, str],
           viewed: set[str] | None = None) -> Verdict:
    """`band`: the members in the base order; `first_rank`: the base rank of the first (11)."""
    rows, problems = parse_block(report)
    order: list[str] = []
    if rows is not None:
        ranks = sorted(r for r, _ in rows)
        want = list(range(first_rank, first_rank + len(band)))
        if ranks != want:
            problems.append(f"the ranks are {ranks[:3]}…{ranks[-3:]} ({len(ranks)}), not {want[0]} to {want[-1]}"
                            if ranks else "the block is empty")
        pids = [p for _, p in rows]
        if sorted(pids) != sorted(band):
            missing = sorted(set(band) - set(pids))
            extra = sorted(set(pids) - set(band))
            twice = sorted({p for p in pids if pids.count(p) > 1})
            problems.append(f"the members differ from the band: missing {missing}, not in the band {extra}, "
                            f"twice {twice}")
        if not problems:
            order = [p for _, p in sorted(rows)]
    problems += leaks(report)
    problems += cited_problems(report, dossiers)
    seen = {p: (p in viewed) for p in band} if viewed is not None else {}
    return Verdict(ok=not problems, order=order if not problems else [], problems=problems, viewed=seen)
