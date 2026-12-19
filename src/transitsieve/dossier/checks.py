"""The blocking checks of dossiers, sheets and the band file (implementation plan T5).

`text_leaks`: no mission, catalogue, survey or archive name, no identifier pattern (KIC/KOI/TIC/TOI/EPIC/Gaia), no
time scale (BJD, BKJD, BTJD, MJD), no observing segment (quarter, sector, Q7), no cadence, no detector column name
(PDCSAP, SAP, CROWDSAP, FLFRCSAP, MOM_CENTR), no word of the experiment's own making (injection, inverted, scrambled,
control, ledger), no coordinate pattern (right ascension or declination, sexagesimal or degrees) and no run of six or
more digits, which could be a catalogue number. `text_budget`: at most 2 kB and 45 lines, UTF-8 with LF, no BOM, no
character outside the BMP. `jpeg_problems`: a baseline JPEG of the sheet's size whose only application segment is the
JFIF header (FORUM also lets a colour profile through; the sheets carry none), no comment, at most 400 kB.
`band_problems`: at most 45 kB and 900 lines, no 300 consecutive lines over 16 kB.
"""

from __future__ import annotations

import re
import struct

from . import sheet, text

WORDS = (
    "kepler", "k2", "tess", "gaia", "hipparcos", "2mass", "nasa", "mast", "esa", "exofop", "simbad", "villanova",
    "kic", "koi", "tic", "toi", "epic", "kplr", "ktwo", "tce", "dr25", "dr24", "dr2", "dr3", "dr4", "ksci",
    "bjd", "bkjd", "btjd", "mjd", "hjd", "jd", "utc", "tdb",
    "quarter", "quarters", "sector", "sectors", "season", "campaign", "cadence", "cadences", "ffi",
    "pdc", "pdcsap", "sap", "crowdsap", "flfrcsap", "mom_centr1", "mom_centr2", "sap_quality",
    "injection", "injected", "inj1", "inj2", "inj3", "inverted", "inversion", "scrambled", "scrambling",
    "control", "controls", "ledger", "mes", "confirmed", "disposition",
    "ra", "dec", "declination", "ascension", "galactic",
)
PATTERNS = (
    # letters and digits bound a word, an underscore does not (BJD_TDB, MOM_CENTR1)
    (re.compile(r"(?<![A-Za-z0-9])(" + "|".join(map(re.escape, WORDS)) + r")(?![A-Za-z0-9])", re.I),
     "a name the dossier must not carry"),
    (re.compile(r"\bQ\d{1,2}\b"), "a segment label"),
    (re.compile(r"\bS\d{1,3}\b"), "a segment label"),
    (re.compile(r"\d{6,}"), "a run of six or more digits"),
    (re.compile(r"\b\d{1,3}[h:]\s?\d{1,2}[m:]\s?\d{1,2}(\.\d+)?s?\b"), "a sexagesimal coordinate"),
    (re.compile(r"[+-]?\d{1,3}(\.\d+)?\s?°"), "an angle in degrees"),
    (re.compile(r"\b\d{1,3}d\s?\d{1,2}m\b"), "a sexagesimal coordinate"),
    # Kepler 29.4 min and 1 min, TESS 2 min (120 s), 10 min (600 s), 200 s, 20 s and 30 min (1800 s)
    (re.compile(r"\b(29\.4|1(\.0)?|2|10|20|30|120|200|600|1800)\s?-?(min|mins|minute|minutes|sec|second|seconds|s)\b",
                re.I), "a cadence"),
)


def text_leaks(s: str) -> list[str]:
    out = []
    for rx, what in PATTERNS:
        for m in rx.finditer(s):
            out.append(f"{what}: {m.group(0)!r}")
    return out


def text_budget(s: str) -> list[str]:
    out = []
    raw = s.encode("utf-8")
    if len(raw) > text.MAX_BYTES:
        out.append(f"{len(raw)} bytes, over {text.MAX_BYTES}")
    lines = s.count("\n") + (0 if s.endswith("\n") else 1)
    if lines > text.MAX_LINES:
        out.append(f"{lines} lines, over {text.MAX_LINES}")
    if "\r" in s:
        out.append("a carriage return")
    if s.startswith("﻿"):
        out.append("a byte order mark")
    if any(ord(c) > 0xFFFF for c in s):
        out.append("a character outside the BMP")
    return out


def dossier_problems(s: str) -> list[str]:
    return text_leaks(s) + text_budget(s)


def jpeg_problems(data: bytes) -> list[str]:
    """Walks the segments up to the start of scan, as FORUM does (codemode-forum/server/images.ts)."""
    out = []
    if len(data) > sheet.MAX_BYTES:
        out.append(f"{len(data)} bytes, over {sheet.MAX_BYTES}")
    if data[:2] != b"\xff\xd8":
        return out + ["not a JPEG"]
    i, size = 2, None
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            return out + [f"no marker at byte {i}"]
        marker = data[i + 1]
        if marker == 0xFF:
            i += 1
            continue
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        (length,) = struct.unpack(">H", data[i + 2:i + 4])
        body = data[i + 4:i + 2 + length]
        if marker == 0xE0:
            if not body.startswith(b"JFIF\0"):
                out.append("an APP0 segment that is not JFIF")
        elif 0xE1 <= marker <= 0xEF:
            out.append(f"metadata: an APP{marker - 0xE0} segment")
        elif marker == 0xFE:
            out.append("metadata: a comment")
        elif marker in (0xC0, 0xC1, 0xC2):
            if marker != 0xC0:
                out.append("not a baseline JPEG")
            h, w = struct.unpack(">HH", body[1:5])
            size = (w, h)
        elif marker == 0xDA:
            break
        i += 2 + length
    if size is None:
        out.append("no frame header")
    elif size != (sheet.WIDTH, sheet.HEIGHT):
        out.append(f"{size[0]} × {size[1]}, not {sheet.WIDTH} × {sheet.HEIGHT}")
    return out


BAND_BYTES = 45_000
BAND_LINES = 900
WINDOW_LINES = 300
WINDOW_BYTES = 16_000


def band_problems(s: str) -> list[str]:
    out = []
    raw = s.encode("utf-8")
    if len(raw) > BAND_BYTES:
        out.append(f"{len(raw)} bytes, over {BAND_BYTES}")
    lines = s.split("\n")
    if s.endswith("\n"):
        lines = lines[:-1]
    if len(lines) > BAND_LINES:
        out.append(f"{len(lines)} lines, over {BAND_LINES}")
    sizes = [len(line.encode("utf-8")) + 1 for line in lines]
    run = sum(sizes[:WINDOW_LINES])
    worst = run
    for k in range(WINDOW_LINES, len(sizes)):
        run += sizes[k] - sizes[k - WINDOW_LINES]
        worst = max(worst, run)
    if worst > WINDOW_BYTES:
        out.append(f"{WINDOW_LINES} lines of {worst} bytes, over {WINDOW_BYTES}")
    return out + text_leaks(s)
