"""The target lists, fetched once into `cache/catalogs/` with their manifest records (implementation plan T1).

The DR25 KOI and stellar tables (TAP, only the columns the pilot uses), the three injection tables (`plti`), the
Villanova eclipsing-binary catalogue and the three wget scripts of the injected light curves. The readers below turn
the cached files into rows; nothing reads a catalogue from the network but `fetch_catalogs`.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

import httpx

from . import sources
from .fetch import Fetcher, VerifyError

CATALOGS = "catalogs"
INJ_RUNS = (1, 2, 3)
# a TAP answer cut short is refused: the tables hold 8,054 and 200,038 rows
MIN_ROWS = {"koi": 8000, "stellar": 190000}


def _tap(table: str, columns: tuple[str, ...]):
    query = sources.tap_query(table, columns)
    url = str(httpx.URL(sources.TAP, params={"query": query, "format": "csv"}))
    return url, query


def _csv_check(first: str, min_rows: int):
    def check(path: Path) -> dict[str, Any]:
        with open(path, newline="", encoding="utf-8") as fh:
            header = fh.readline().strip().strip('"')
            rows = sum(1 for _ in fh)
        if not header.replace('"', "").startswith(first):
            raise VerifyError(f"{path.name}: header {header[:60]!r}, expected {first}…")
        if rows < min_rows:
            raise VerifyError(f"{path.name}: {rows} rows, expected at least {min_rows}")
        return {"rows": rows}
    return check


def _plti_check(run: int):
    def check(path: Path) -> dict[str, Any]:
        head = path.read_bytes()[:4096].decode("ascii", "replace")
        m = re.search(r"\\runtype = (\S+)", head)
        n = re.search(r"\\nrows = (\d+)", head)
        if not m or m.group(1) != f"INJ{run}" or not n:
            raise VerifyError(f"{path.name}: not the INJ{run} table")
        rows = sum(1 for line in open(path, encoding="ascii", errors="replace") if line[:1] not in ("\\", "|"))
        if rows != int(n.group(1)):
            raise VerifyError(f"{path.name}: {rows} rows, the header says {n.group(1)}")
        return {"runtype": m.group(1), "rows": rows}
    return check


def _eb_check(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    rev = re.search(r"## Revision Date \(Y/M/D\): (.+)", text)
    if "## Kepler Eclipsing Binary Catalog" not in text or not rev:
        raise VerifyError(f"{path.name}: not the Kepler Eclipsing Binary Catalog")
    rows = sum(1 for line in text.splitlines() if line and not line.startswith("#"))
    return {"revision": rev.group(1).strip(), "rows": rows}


def _script_check(run: int):
    def check(path: Path) -> dict[str, Any]:
        lines = 0
        with open(path, encoding="ascii", errors="replace") as fh:
            for line in fh:
                if line.startswith("wget "):
                    lines += 1
        if lines == 0:
            raise VerifyError(f"{path.name}: no wget lines")
        return {"lines": lines}
    return check


def _villanova_form(http: httpx.Client) -> dict[str, str]:
    page = http.get(sources.VILLANOVA)
    page.raise_for_status()
    m = re.search(r"name='csrfmiddlewaretoken' value='([^']+)'", page.text)
    if not m:
        raise VerifyError("the Villanova page carries no CSRF token")
    return {"csrfmiddlewaretoken": m.group(1)}


def fetch_catalogs(f: Fetcher, *, scripts: bool = False) -> list:
    """The target lists; with `scripts` also the three wget scripts (763 MB together)."""
    out = []
    for name, table, cols in (("koi", sources.KOI_TABLE, sources.KOI_COLUMNS),
                              ("stellar", sources.STELLAR_TABLE, sources.STELLAR_COLUMNS)):
        url, query = _tap(table, cols)
        out.append(f.fetch(f"catalog/{name}", url, f"{CATALOGS}/{table}.csv", product=table,
                           version="DR25", check=_csv_check("kepid", MIN_ROWS[name]), request=query))
    for run in INJ_RUNS:
        out.append(f.fetch(f"catalog/inj{run}-plti", sources.plti_url(run), f"{CATALOGS}/kplr_dr25_inj{run}_plti.txt",
                           product=f"kplr_dr25_inj{run}_plti", version="DR25", check=_plti_check(run)))
    out.append(f.fetch("catalog/villanova-eb", sources.VILLANOVA, f"{CATALOGS}/villanova_eb.csv",
                       product="Kepler Eclipsing Binary Catalog", version="3", check=_eb_check,
                       data={"format": "file_csv"}, prepare=_villanova_form, request="format=file_csv"))
    if scripts:
        for run in INJ_RUNS:
            out.append(f.fetch(f"catalog/inj{run}-script", sources.injected_script_url(run),
                               f"{CATALOGS}/injected-light-curves-dr25-inj{run}.bat",
                               product=f"injected-light-curves-dr25-inj{run}", version="DR25",
                               check=_script_check(run)))
    return out


# readers of the cached files


STRING_COLUMNS = frozenset({"st_quarters", "kepoi_name", "kepler_name", "koi_disposition", "koi_pdisposition", "st_delivname"})


def _string(v: str) -> str | None:
    v = v.strip().strip('"')
    return None if v in ("", "null") else v


def _number(v: str) -> Any:
    v = v.strip().strip('"')
    if v in ("", "null"):
        return None
    try:
        return int(v)
    except ValueError:
        try:
            return float(v)
        except ValueError:
            return v


def read_tap_csv(path: Path) -> list[dict[str, Any]]:
    with open(path, newline="", encoding="utf-8") as fh:
        return [{k: _string(v) if k in STRING_COLUMNS else _number(v) for k, v in row.items()} for row in csv.DictReader(fh)]


def read_plti(path: Path) -> list[dict[str, Any]]:
    """The IPAC table: the first `|` line names the columns; values are whitespace-separated, `null` is None."""
    names: list[str] | None = None
    rows = []
    for line in open(path, encoding="ascii", errors="replace"):
        if line.startswith("\\"):
            continue
        if line.startswith("|"):
            if names is None:
                names = [c.strip() for c in line.strip().strip("|").split("|")]
            continue
        if names and line.strip():
            values = line.split()
            if len(values) != len(names):
                raise ValueError(f"{path.name}: a row of {len(values)} values for {len(names)} columns")
            rows.append({k: _number(v) for k, v in zip(names, values)})
    return rows


def _villanova_cell(k: str, v: str) -> Any:
    # Villanova encodes missing numeric values (morph, bjd0, errors, Teff, magnitudes) as -1 / -1.0000
    val = _number(v)
    if k != "KIC" and isinstance(val, (int, float)) and val < 0:
        return None
    return val


def read_villanova(path: Path) -> list[dict[str, Any]]:
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line and not line.startswith("##")]
    header = lines[0].lstrip("#").rstrip(",").split(",")
    return [{k: _villanova_cell(k, v) for k, v in zip(header, line.rstrip(",").split(","))} for line in lines[1:]]


WGET = re.compile(r"^wget -O (\S+) (\S+)")
QUARTER_DIR = re.compile(r"/q(\d+)/")


def script_lines(path: Path, kics: set[int]) -> dict[int, list[tuple[int, str, str]]]:
    """The lines of the sampled stars: per KIC its (quarter, file name, URL), streamed through the whole script."""
    out: dict[int, list[tuple[int, str, str]]] = {k: [] for k in kics}
    with open(path, encoding="ascii", errors="replace") as fh:
        for line in fh:
            m = WGET.match(line)
            if not m:
                continue
            name, url = m.groups()
            kic = int(name[4:13])
            if kic in out:
                q = QUARTER_DIR.search(url)
                if not q:
                    raise ValueError(f"{path.name}: no quarter directory in {url}")
                out[kic].append((int(q.group(1)), name, url))
    return {k: sorted(v) for k, v in out.items()}


def catalog_path(cache: Path, name: str) -> Path:
    return {
        "koi": cache / CATALOGS / f"{sources.KOI_TABLE}.csv",
        "stellar": cache / CATALOGS / f"{sources.STELLAR_TABLE}.csv",
        "inj1": cache / CATALOGS / "kplr_dr25_inj1_plti.txt",
        "inj2": cache / CATALOGS / "kplr_dr25_inj2_plti.txt",
        "inj3": cache / CATALOGS / "kplr_dr25_inj3_plti.txt",
        "eb": cache / CATALOGS / "villanova_eb.csv",
    }[name]


def wget_path(cache: Path, run: int) -> Path:
    return cache / CATALOGS / f"injected-light-curves-dr25-inj{run}.bat"

