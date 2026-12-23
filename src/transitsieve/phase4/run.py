"""The sealed run of Phase 4 (P4.4 and P4.5): the frozen shortlist of the evaluation field against Gaia DR4.

**Refused** unless the record `Preregistration phase4` holds the given file's SHA-256, the file names the method's
SHA-256, and the running build is the commit the review assented to (`assent` of that record, `evaluate.run.build_differs`).

**The cases** are Phase 3's sealed Gaia gate rows (`GaiaGateRow`) that passed: arm B's signals on the stars' own curves
(the candidates), and every shortlisted signal on an injected curve, of either arm (the null test: Gaia sees no
injection). Each keeps the fit and covariance the gate stored; nothing is fitted again.

**Order.** 1. `Phase4Opening` (sealed, write-once) with the digest of the case list, before the first request to the
archive. 2. The cases in an order shuffled by the preregistration's SHA-256; `gaia_case` receives the fit, the depth
and the star's TIC row, never the curve's kind; each outcome goes to the sealed ledger (`Phase4Row`, write-once).
3. Only when every case has its row are the kinds and the labels joined and the counts written (`Phase4Result`,
public). A case whose archive request fails has no outcome: the run ends without a result and is started again, the
answers already received coming from the cache. One process at a time runs on a cache directory.

**What leaves.** Counts only. Rows, queries and responses, which name stars, stay under `<cache>/sealed` (mode 700); a
failure prints the exception's type and HTTP status, not its text, which would hold a source id, and the HTTP library's
own log lines, which hold request URLs, are off while the archive is asked.
"""

from __future__ import annotations

import hashlib
import json
import logging
import random
import statistics
import sys
from collections import Counter
from collections.abc import Callable
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from . import gaia_dr4 as g
from . import judge as j
from .dev import gaia_case, tic_rows

SAMPLE = "tess/eval"
MAX_FALSE_SUPPORT = 0.10  # above it the report calls a support not usable as independent evidence
TABLES = ("gaia_exoplanet_candidates", "vari_planetary_transit")
JUDGED = ("supporting dimming", "tension", "ambiguous", "ambiguous source")


def preregistered(store: Any, preregistration: Path, name: str, method_sha: str,
                  build: Callable[[str], str | None] | None = None) -> str:
    """The preregistration's SHA-256 when the run may start; PermissionError otherwise."""
    from ..evaluate.run import build_differs

    raw = preregistration.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    pre = store.get("Preregistration", "phase4")
    if pre is None:
        raise PermissionError("the Phase 4 preregistration is not recorded: no sealed star goes to the archive")
    if pre.payload.get("sha256") != sha:
        raise PermissionError(f"{preregistration} is not the recorded preregistration")
    if f"{name}, `config/method-{name}.toml`, SHA-256 `{method_sha}`" not in raw.decode():
        raise PermissionError("the preregistration does not name this method with this SHA-256")
    if not pre.payload.get("assent"):
        raise PermissionError("the preregistration's record names no reviewed commit")
    why = (build or build_differs)(pre.payload["assent"])
    if why:
        raise PermissionError(f"the running build is not the reviewed one: {why}")
    return sha


def select(rows: list[tuple[str, dict[str, Any]]]) -> list[tuple[str, dict[str, Any]]]:
    """The cases among the gate rows `(key, payload)`, in key order. Pure."""
    return sorted((k, p) for k, p in rows if p["outcome"] == "passes"
                  and (p["variant"] == "inj" or (p["variant"] == "tess" and "B" in p["arms"])))


def group(variant: str, matches: list[dict[str, Any]]) -> str:
    """The class a case is counted in, from the evaluator's rows that match its signal (strict or alias). Pure."""
    if variant == "inj":
        return "null" if any(m["kind"] == "injected" for m in matches) else "injected curve, another signal"
    if not matches:
        return "candidate, not catalogued"
    if any(str(m["train"]).startswith("eb") for m in matches):
        return "candidate, catalogued eclipsing binary"
    return "candidate, TOI confirmed" if any(m.get("toi_class") == "confirmed" for m in matches) else "candidate, other TOI"


def tally(cases: list[tuple[str, dict[str, Any]]]) -> dict[str, Any]:
    """Counts by group from `(group, outcome row)`. Pure."""
    out: dict[str, Any] = {}
    for name in sorted({c[0] for c in cases}):
        rs = [r for n, r in cases if n == name]
        z = [r["depth"] / r["depth_err"] for r in rs if "depth" in r]
        sup = [r for r in rs if r["outcome"] == "supporting dimming"]
        out[name] = {"cases": len(rs), "outcomes": dict(sorted(Counter(r["outcome"] for r in rs).items())),
                     "judged": sum(r["outcome"] in JUDGED for r in rs), "supporting": len(sup),
                     "supporting_from_one_visit": sum(r["in"] == 1 for r in sup),
                     "in_gaia_tables": {t: sum(r.get("known", {}).get(t, 0) > 0 for r in rs) for t in TABLES},
                     "measured": len(z), "z_stdev": round(statistics.stdev(z), 3) if len(z) > 2 else None}
    return out


def compare(groups: dict[str, Any]) -> dict[str, Any]:
    """Supports among the judged: the nulls with their 95 % Clopper-Pearson interval, the candidates together, and the
    one-sided Fisher exact p that candidates have the higher share (descriptive). Pure."""
    from scipy.stats import beta, fisher_exact

    k, n = groups.get("null", {}).get("supporting", 0), groups.get("null", {}).get("judged", 0)
    own = [g_ for name, g_ in groups.items() if name.startswith("candidate, ")]
    a, m = sum(x["supporting"] for x in own), sum(x["judged"] for x in own)
    lo = float(beta.ppf(0.025, k, n - k + 1)) if k else 0.0
    hi = float(beta.ppf(0.975, k + 1, n - k)) if k < n else 1.0
    p = float(fisher_exact([[a, m - a], [k, n - k]], alternative="greater")[1]) if n and m else None
    return {"null_judged": n, "null_supporting": k, "null_ci95": [round(lo, 4), round(hi, 4)],
            "support_usable": k / n <= MAX_FALSE_SUPPORT if n else None,
            "candidates_judged": m, "candidates_supporting": a, "fisher_one_sided_p": p}


@contextmanager
def quiet():
    """The HTTP library logs request URLs, which name sources: inside, nothing of `httpx` or `httpcore` reaches a
    handler, whatever the level (a child logger passes its lines up to these two, and they pass nothing on)."""
    logs = [logging.getLogger(n) for n in ("httpx", "httpcore")]
    logs += [logging.getLogger(n) for n in list(logging.root.manager.loggerDict) if n.startswith(("httpx.", "httpcore."))]
    held = [(x.disabled, x.propagate) for x in logs]
    for x in logs:
        x.disabled, x.propagate = True, False
    try:
        yield
    finally:
        for x, (d, p) in zip(logs, held):
            x.disabled, x.propagate = d, p


def run(cache: Path, method_path: Path, preregistration: Path, evaluator: str, http: Any = None,
        build: Callable[[str], str | None] | None = None) -> dict[str, Any]:
    from ..analysis.run import load_method
    from ..archive.fetch import client
    from ..records import RecordStore
    from ..records.sealed import SealedLedger

    method, method_sha = load_method(method_path)
    name = method["name"]
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    pre = preregistered(store, preregistration, name, method_sha, build)
    gate = store.get("GaiaGateResult", f"{SAMPLE}/{name}")
    if gate is None or gate.payload["method"] != method_sha:
        raise PermissionError("Phase 3's Gaia gate has no result for this method")
    prefix = f"{SAMPLE}/{name}/"
    cases = select([(r.key, r.payload) for r in sealed.records("GaiaGateRow") if r.key.startswith(prefix)])
    signals = {}
    for k, p in cases:
        signals[k] = store.get("Signal", f"tess/{name}/{p['tic']}/{p['variant']}/{p['signal']}").payload
    if any(not s.get("depth_ppm") for s in signals.values()):
        raise ValueError("a case has no measured depth: nothing is asked")
    listed = hashlib.sha256(json.dumps([k for k, _ in cases]).encode()).hexdigest()
    sealed.put("Phase4Opening", f"{SAMPLE}/{name}", {"preregistration": pre, "method": method_sha, "cases": len(cases),
                                                    "list": listed})  # another list: DigestConflict, nothing asked
    rows = tic_rows(cache)
    order = list(cases)
    random.Random(pre).shuffle(order)
    failed: Counter = Counter()

    def ask(archive):
        renorm = archive.renorm_table()
        for k, p in order:
            if sealed.get("Phase4Row", k) is not None:
                continue
            try:
                res = gaia_case(archive, renorm, rows.get(int(p["tic"])), p["fit"],
                                float(signals[k]["depth_ppm"]) / 1e6)
            except Exception as e:  # the text may name a source: type and status only
                failed[f"{type(e).__name__} {getattr(getattr(e, 'response', None), 'status_code', '')}".strip()] += 1
                continue
            sealed.put("Phase4Row", k, res)

    root = cache / "sealed"  # the archive's cache of sealed stars lies inside the ledger's directory (mode 700)
    with quiet():
        if http is not None:
            ask(g.Archive(root, http, pause_s=0, waits_s=()))
        else:
            import httpx

            with client() as c:
                c.timeout = httpx.Timeout(180.0, connect=20.0)
                ask(g.Archive(root, c))
    if failed:
        print(f"{sum(failed.values())} of {len(cases)} cases have no answer yet ({dict(failed)}): run again", file=sys.stderr)
        raise SystemExit(3)
    # every outcome is frozen: only now the kinds and the labels
    matches: dict[tuple, list] = {}
    for r in sealed.records("EvaluationRow"):
        e = r.key.split("/")
        if len(e) == 8 and e[1] == name and e[2] == "eval" and e[4] == evaluator and r.payload.get("match"):
            q = r.payload
            matches.setdefault((int(q["tic"]), q["variant"], int(q["signal"])), []).append(q)
    if not matches:
        raise ValueError(f"no evaluation rows of evaluator {evaluator}")
    joined = [(group(p["variant"], matches.get((int(p["tic"]), p["variant"], int(p["signal"])), [])),
               sealed.get("Phase4Row", k).payload) for k, p in cases]
    public = {"method": method_sha, "sample": SAMPLE, "preregistration": pre, "evaluator": evaluator,
              "cases": len(cases), "groups": (groups := tally(joined)), "comparison": compare(groups),
              "constants": {c: getattr(j, c) for c in ("MIN_CCD", "MAX_ERR_RATIO", "TOLERANCE", "K", "INGRESS",
                                                       "OUT_MARGIN", "SENS_MIN", "DETECT", "NEIGHBOUR_ARCSEC")}}
    store.put("Phase4Result", f"{SAMPLE}/{name}", public)
    return public
