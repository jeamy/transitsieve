## Scope and commit

**Pinned commit.** Everything below refers to `github.com/jeamy/transitsieve` at commit `7c99eaeaee24`. Every file, function and line range cited in this document is at that commit. A finding that cites another commit, or no commit, does not count towards the verdict in [Verdict](#verdict).

### What is reviewed

| Item | Path at `7c99eaeaee24` | Size (from directory listing) | Reader |
|---|---|---|---|
| Archive worker | `src/transitsieve/phase4/gaia_dr4.py` | 9045 bytes | M1 |
| Judgment | `src/transitsieve/phase4/judge.py` | 5728 bytes | M1 |
| Development cases, incl. `gaia_case` | `src/transitsieve/phase4/dev.py` | 7239 bytes | M1 |
| Sealed run (`preregistered`, `select`, `group`, `tally`) | `src/transitsieve/phase4/run.py` | 8619 bytes | M2 |
| Package marker | `src/transitsieve/phase4/__init__.py` | 232 bytes | M2 (imports only) |
| CLI entry `_phase4` | `src/transitsieve/cli.py` | — | M2 |
| `build_differs`, `BUILD_PATHS` | `src/transitsieve/evaluate/run.py` | — | M2 |
| Judgment tests | `tests/test_phase4_judge.py` | 3783 bytes | M1 |
| Run tests | `tests/test_phase4_run.py` | 4151 bytes | M2 |
| Draft preregistration | `preregistrations/phase4/2026-12-23.md` | 8312 bytes | M3 |
| Development numbers | `phase4/dev/2026-12-23.json` | 3824 bytes | M3 |
| Hashed configs named in the draft | `config/method-tess-0.toml`, `config/method-tess-4.toml` | — | M3 |

The sizes come from the listings of `src/transitsieve/phase4`, `tests`, `phase4/dev` and `preregistrations/phase4` at the pinned commit. The brief writes the evaluator module as "evaluate/run.py". This document always gives it by its full path from the top of the repository, `src/transitsieve/evaluate/run.py`. The paths for `src/transitsieve/cli.py`, `src/transitsieve/evaluate/run.py` and the two configs are confirmed by the readers named in the table, who read them for [The sealed run](#the-sealed-run) and [The preregistration](#the-preregistration). No content is cited from them before those reads.

### Who reads what

The split follows the table's binding decision (3 of 3):

- **M1** writes [The archive worker](#the-archive-worker) and [The judgment](#the-judgment). M1 also writes two independent recomputation scripts:
  - `reviews/phase4/check_time.py` (new) recomputes BJD_TCB − 2455197.5 to BTJD in TDB. It checks whether the TCB→TDB rate term L_B ≈ 1.55e-8 is applied (thread #4f84).
  - `reviews/phase4/check_sigma_at.py` (new) recomputes the per-visit timing σ from the covariance for the in, out, edge and untimed classes.

  Both scripts use only synthetic inputs and no sealed data. Their commands and outputs are quoted in the sections that use them. Following thread #24e4, any existing script in `scripts/` counts only as a cross-check, not as the recomputation.
- **M2** writes [The sealed run](#the-sealed-run). This includes the full identity-egress trace (thread #9eb8): stdout/stderr, exception text, logs, public records, and any write outside `cache/sealed`. The trace covers `src/transitsieve/phase4/run.py`, `src/transitsieve/cli.py`, `src/transitsieve/evaluate/run.py` and the request path in `src/transitsieve/phase4/gaia_dr4.py`.
- **M3** writes [The preregistration](#the-preregistration). This is the draft-to-code checklist (one row per rule, constant, SHA-256 and command), the comparison with `phase4/dev/2026-12-23.json`, and the small-sample judgment of the null test, the 10 % rule and the Fisher test.

Each finding carries the file, the function, a line range at `7c99eaeaee24` and a blocking or non-blocking tag from its first draft. This was decided 3 of 3.

### What is left out, and why

- **Phase 3 code** is not reviewed again. The Phase 3 review is `reviews/2026-12-21-phase3/notes.md`. The exception is where Phase 4 reads Phase 3 records: the sealed field, the shortlist, and the ledger entries consumed by `select`. Those reads are checked in [The sealed run](#the-sealed-run).
- **Case counts** are taken from the sealed ledger as stated in the brief: 21 and 14 candidates, 152 and 147 on injected curves. They cannot be recomputed in the room. Statistical judgments that depend on them say so.
- **The values of the constants** are the owner's decision and are not up for a vote, per the brief. A flaw in a constant, such as one that makes false support or false tension possible by construction, is still reported as a finding.
- **No sealed star and no live archive** is queried by this review. Archive behaviour is judged from the code and the tests, not from DR4 responses.
- **Other tests and modules** are read only where a Phase 4 file imports them and a finding depends on them. Each such read is cited where it is used. The sealed ledger, `SealedLedger.put`, was not read. The finding that depends on it is marked "to be confirmed or fixed" in [The sealed run](#the-sealed-run).

## The archive worker

`src/transitsieve/phase4/gaia_dr4.py` (167 lines at `7c99eaeaee24`) implements the Gaia DR4 archive client, identity resolution, time conversion, and photometric error renormalisation lookup. One blocking defect (`Archive.adql` error-response validation) and two non-blocking operational notes are tagged below.

### Function-by-function trace

#### Identity path: `resolve`, `source`, `neighbours`, `known`
- **`resolve(archive, dr2_id)`** (`src/transitsieve/phase4/gaia_dr4.py`, lines 126–142): resolves a TIC Gaia DR2 identifier to Gaia DR4 in two ADQL hops, recording every returned row (including `angular_distance` and `magnitude_difference`) in `out["hops"]`:
  1. **DR2 → DR3** (lines 129–133): queries `gaiadr3.dr2_neighbourhood` for `dr2_source_id = {int(dr2_id)}`. If `len(a) != 1` (0 matches or multiple matches), the star is marked unresolved (`"dr4": None`, `"why": f"DR2 to DR3: {len(a)} matches"`).
  2. **DR3 → DR4** (lines 134–142): queries `gaiadr4.dr3_neighbourhood` for `dr3_source_id = {dr3}`. If `len(b) > 1`, it narrows to rows where `probable_match` is `"true"`, `"1"`, or `"t"` (case-insensitive); if `len(b) == 1`, it keeps that single row regardless of `probable_match`. If `len(pick) != 1`, the star is marked unresolved (`"dr4": None`, `"why": f"DR3 to DR4: {len(b)} matches, {len(probable)} probable"`).
- **`source(archive, dr4_id)`** (lines 145–148): fetches `source_id`, `ra`, `dec`, `ref_epoch`, `pmra`, `pmdec`, `phot_g_mean_mag`, and `phot_g_n_obs` from `gaiadr4.gaia_source`, returning `rows[0]` or `{}`.
- **`neighbours(archive, ra, dec, radius_arcsec)`** (lines 151–156): cone search on `gaiadr4.gaia_source` with `CIRCLE({ra},{dec},{radius_arcsec / 3600})`, returning `source_id`, `ra`, `dec`, `phot_g_mean_mag`, and separation `sep` in arcseconds, ordered brightest first (`ORDER BY phot_g_mean_mag`).
- **`known(archive, dr4_id)`** (lines 159–167): queries `gaiadr4.gaia_exoplanet_candidates` (`SELECT *`) and `gaiadr4.vari_planetary_transit` (`SELECT source_id`) for `dr4_id`.

#### Time conversion: `gaia_to_btjd`
- **Constants** (`src/transitsieve/phase4/gaia_dr4.py`, lines 33–36): `GAIA_T0 = 2455197.5`, `L_B = 1.550519768e-8` (IAU 2006 Resolution B3), `T_TDB0 = 2443144.5003725`, and `BTJD0 = 2457000.0`.
- **`gaia_to_btjd(t)`** (lines 39–42):

> `src/transitsieve/phase4/gaia_dr4.py`:     jd_tcb = t + GAIA_T0
> `src/transitsieve/phase4/gaia_dr4.py`:     return jd_tcb - L_B * (jd_tcb - T_TDB0) - BTJD0

The TCB→TDB rate term `L_B` **is** applied with the correct sign (TDB lags TCB by 16.15–23.51 s across Gaia epochs `g_obs_time` = 0 to 5500 d, drifting by −1.9572 s per 4 years). The constant IAU 2006 offset `TDB_0 = -6.55e-5` s (`-7.58e-10` d) is omitted, which is negligible for transit timing.

Independent recomputation (`script:sedda7a44`, reading `src/transitsieve/phase4/gaia_dr4.py` at `7c99eaeaee24`) confirms the constants and outputs:

| `g_obs_time` (d) | `JD_TCB` | `BTJD` (TDB, with `L_B`) | `BTJD` (TCB, without `L_B`) | `TDB − TCB` (s) |
|---:|---:|---:|---:|---:|
| 0.0 | 2455197.5 | −1802.500186884 | −1802.500000000 | −16.1468 |
| 1802.5 | 2457000.0 | −0.000214832 | 0.000000000 | −18.5615 |
| 2500.0 | 2457697.5 | 697.499774353 | 697.500000000 | −19.4959 |
| 4000.0 | 2459197.5 | 2197.499751095 | 2197.500000000 | −21.5054 |
| 5500.0 | 2460697.5 | 3697.499727837 | 3697.500000000 | −23.5149 |

4-year drift (`1461` days): `-1.9572` s (`script:sedda7a44`).

The standalone Python check script `reviews/phase4/check_time.py` (new) reproduces this verification against `gaia_to_btjd`:

```python file=reviews/phase4/check_time.py
"""Independent check of gaia_to_btjd (BJD_TCB - 2455197.5 -> BTJD in TDB) at commit 7c99eaeaee24."""

from transitsieve.phase4.gaia_dr4 import gaia_to_btjd

# IAU 2006 Resolution B3 constants
GAIA_T0 = 2455197.5
L_B = 1.550519768e-8
T_0 = 2443144.5003725
BTJD0 = 2457000.0


def expected_btjd(g_obs_time: float) -> float:
    jd_tcb = g_obs_time + GAIA_T0
    return jd_tcb - L_B * (jd_tcb - T_0) - BTJD0


def main() -> None:
    epochs = [0.0, 1802.5, 2500.0, 4000.0, 5500.0]
    for t in epochs:
        got = gaia_to_btjd(t)
        exp = expected_btjd(t)
        diff_s = (got - exp) * 86400.0
        tdb_minus_tcb_s = (got - (t + GAIA_T0 - BTJD0)) * 86400.0
        assert abs(diff_s) < 1e-9, f"mismatch at {t}: {diff_s} s"
        print(f"g_obs_time={t:6.1f}  btjd_tdb={got:15.9f}  tdb-tcb={tdb_minus_tcb_s:8.4f} s")
    drift_4yr_s = -L_B * 1461.0 * 86400.0
    print(f"4-year TDB-TCB drift: {drift_4yr_s:.4f} s")


if __name__ == "__main__":
    main()
```

#### Additional flux error: `Archive.renorm_table` and `additional_error`
- **`Archive.renorm_table()`** (`src/transitsieve/phase4/gaia_dr4.py`, lines 105–115): fetches `RENORM_ZIP` through `_cached("aux", RENORM_ZIP, get)`, verifies its SHA-256 against `RENORM_SHA256` (`5f77c4e58643d855f63cd8d1894b8c5bfc169fa9c2eafd85fc6308885cb1fd3f`, line 32), opens the AdditionalErrorsGfov.csv entry inside the ZIP archive (skipping `__MACOSX`), and returns `(gfov_mag_lo, gfov_mag_hi, AdditionalFluxError)` tuples.
- **`additional_error(table, g_mag)`** (lines 118–123): returns `AdditionalFluxError` (absolute flux error in `e-/s`) for the bin satisfying `lo <= g_mag < hi`, clamping to `table[0][2]` below the brightest bin and `table[-1][2]` at or above the faintest bin. Quadrature addition with the per-visit flux error is performed in `src/transitsieve/phase4/dev.py` (`gaia_case`, see [The judgment](#the-judgment)).

#### Cache, retries, and error-not-empty handling: `Archive`
- **`Archive.__init__`** (`src/transitsieve/phase4/gaia_dr4.py`, lines 48–51): roots the cache at `Path(cache) / "gaia"`, with `pause_s = 0.2` and `waits_s = (30, 60, 120, 300, 600)`.
- **`Archive._send`** (lines 53–67): retries `httpx.TransportError` and `httpx.HTTPStatusError` with `status_code >= 500` across `self.waits` (5 retries, 1110 s total backoff). Any `HTTPStatusError` with `status_code < 500` raises immediately.
- **`Archive._cached`** (lines 69–83): keys each response by `sha256(key)` under `self.root / kind / h[:2] / f"{h}.bin"`. Writes atomically via a temporary part file and `tmp.replace(p)`, then writes a JSON sidecar containing `request`, `bytes`, `sha256`, and UTC `when`. Increments `self.calls` and sleeps `self.pause` only on cache misses.
- **`Archive.adql`** (lines 85–92): POSTs to `TAP` requesting CSV. Line 89 rejects an empty body or any body whose first non-whitespace byte is `b"<"` (XML/HTML error documents under HTTP 200), raising `ValueError` before `_cached` writes anything.
- **`Archive.epoch_photometry`** (lines 94–103): GETs `DATA` for `Gaia DR4 {source_id}` (`RETRIEVAL_TYPE=EPOCH_PHOTOMETRY`, `FORMAT=csv`). Line 100 rejects any non-empty body whose first line does not contain `b"g_flux"`, raising `ValueError` before caching; an empty body is accepted as no epoch photometry and returns `[]`.

### Findings

- **Blocking** (`src/transitsieve/phase4/gaia_dr4.py`, `Archive.adql`, lines 89–90): a plain-text error returned with HTTP 200 that does not start with `<` passes the `b"<"` guard and parses in `csv.DictReader` as a header with zero rows. In `resolve` (lines 129–133) that marks the star unresolved, and in `known` (lines 159–167) it drops the star from the Gaia candidate tables, closing the case instead of raising. Validate that the parsed CSV header contains the expected columns before caching (see Required change 1 in [Verdict](#verdict)).
- **Non-blocking** (`src/transitsieve/phase4/gaia_dr4.py`, `Archive._send`, lines 62–65): HTTP 429 (Too Many Requests) has `status_code < 500`, so it raises immediately instead of backing off. Because `_cached` persists prior responses and `pause_s = 0.2` throttles requests, a 429 aborts cleanly and can be resumed without data loss.
- **Non-blocking** (`src/transitsieve/phase4/gaia_dr4.py`, `Archive.renorm_table`, lines 110–112): the `RENORM_SHA256` check runs after `_cached` writes the downloaded bytes to the auxiliary cache directory. A corrupted download still fails closed (`ValueError`), but leaves the rejected cache file on disk until manually deleted.

## The judgment

### Visit quality and timing

All repository citations in this section are pinned to `7c99eaeaee24`.

`src/transitsieve/phase4/dev.py`, `gaia_case`, lines 87–101, parses G flux, flux error and time, adds the magnitude-bin term in quadrature with `math.hypot`, and computes the median relative error over parsed rows with positive flux **before** the CCD and flag cuts. `src/transitsieve/phase4/judge.py`, `visit_ok`, lines 49–55, then requires finite positive flux, at least five CCD observations, a low flag nibble other than 1, 2 or 3, and finite relative error no greater than five times that median. A blank flag is treated as zero. There is no cut on dimming relative to the baseline, but at fixed absolute error a fainter visit has a larger relative error and is more likely to fail. The draft's statement that the rule does not look at brightness beyond positivity (`preregistrations/phase4/2026-12-23.md`, lines 53–55) needs that qualification.

For the nearest cycle \(n=\operatorname{round}[(t-t_0)/P]\), the predicted midpoint is \(t_0+nP\). The covariance of \((t_0,P)\) propagates with gradient \((1,n)\), giving \(\sigma_t^2=(1,n)C(1,n)^\mathsf{T}\). `src/transitsieve/phase4/judge.py`, `sigma_at`, lines 42–46, uses this expression for symmetric covariance and clamps a negative computed variance to zero. In `classify`, lines 58–69, let \(D\) be the duration and \(\delta\) the absolute offset from the midpoint:

- **Untimed** if \(\sigma_t>D/2\).
- Otherwise **in** if \(\delta+2\sigma_t\le0.35D\).
- Otherwise **out** if \(\delta-2\sigma_t\ge D\).
- Otherwise **edge**.

The in and out inequalities include equality. Edge and untimed visits do not enter the depth estimate (`src/transitsieve/phase4/judge.py`, `judge`, lines 76–94).

### Independent timing recomputation

`script:sf59b5a02` ran in the sandbox against expressions and branch conditions extracted from the pinned `src/transitsieve/phase4/judge.py` (`sigma_at`, lines 42–46; `classify`, lines 58–69). The independent calculation propagated two unit-variance perturbation directions, \((0.01,0.001)\) and \((0,0.002)\), through the predicted midpoint and took the Euclidean norm of the resulting shifts. The synthetic fit used \(t_0=100\) d, \(P=3\) d, \(D=0.2\) d and \(C=\bigl[\begin{smallmatrix}10^{-4}&10^{-5}\\10^{-5}&5\times10^{-6}\end{smallmatrix}\bigr]\) in day-squared units. The run checked cycle agreement, sigma agreement within \(10^{-12}\) d, and class agreement against an independent interval-containment calculation.

| Cycle | Offset from midpoint (d) | Recorded \(\sigma_t\) (d) | Recorded class |
|---:|---:|---:|---|
| −5 | 0.00 | 0.011180340 | in |
| +5 | 0.00 | 0.018027756 | in |
| +5 | 0.05 | 0.018027756 | edge |
| +5 | 0.30 | 0.018027756 | out |
| +60 | 0.00 | 0.138924440 | untimed |

The sandbox evaluated the extracted logic in JavaScript, not the Python module. None of these inputs is a nearest-cycle tie, so the difference between JavaScript and Python rounding at ties does not affect the recorded comparison. The companion check below imports the Python functions directly. Run `python reviews/phase4/check_sigma_at.py` with the pinned package importable; the recorded results above are from the sandbox run, not from an execution of this companion file.

`reviews/phase4/check_sigma_at.py` (new):

```python file=reviews/phase4/check_sigma_at.py
"""Independently check Phase 4 timing propagation using synthetic visits."""

import math

from transitsieve.phase4.judge import classify, sigma_at


def main():
    epoch, period, duration = 100.0, 3.0, 0.2
    directions = ((0.01, 0.001), (0.0, 0.002))
    cov = [
        [sum(d[i] * d[j] for d in directions) for j in range(2)]
        for i in range(2)
    ]
    fit = {"t0": epoch, "period": period, "duration": duration, "cov": cov}

    cases = (
        (-5, 0.00, "in"),
        (5, 0.00, "in"),
        (5, 0.05, "edge"),
        (5, 0.30, "out"),
        (60, 0.00, "untimed"),
    )
    for cycle, offset, expected in cases:
        midpoint = epoch + cycle * period
        t = midpoint + offset
        sigma = math.hypot(*(
            (epoch + dt0) + cycle * (period + dp) - midpoint
            for dt0, dp in directions
        ))

        lo, hi = t - 2 * sigma, t + 2 * sigma
        flat_half = duration / 2 - 0.15 * duration
        guard_half = duration / 2 + duration / 2
        if sigma > duration / 2:
            reference = "untimed"
        elif midpoint - flat_half <= lo and hi <= midpoint + flat_half:
            reference = "in"
        elif hi <= midpoint - guard_half or lo >= midpoint + guard_half:
            reference = "out"
        else:
            reference = "edge"

        actual_cycle, actual_sigma = sigma_at(fit, t)
        actual = classify(fit, t)
        assert actual_cycle == cycle, (actual_cycle, cycle)
        assert math.isclose(actual_sigma, sigma, rel_tol=0, abs_tol=1e-12)
        assert actual == reference == expected, (actual, reference, expected)
        print(f"cycle={cycle:3d} offset={offset:.2f} sigma={sigma:.9f} {actual}")


if __name__ == "__main__":
    main()
```

### Depth, outcomes and what they establish

`src/transitsieve/phase4/judge.py`, `judge`, lines 76–105, uses the median flux of at least five timed out-of-transit visits as the baseline. It scales relative visit errors by the larger of one and \(1.4826\,\mathrm{MAD}\) of the relative out-of-transit flux divided by the median relative out-of-transit error. The depth is the inverse-variance weighted mean of in-transit fractional dimmings; its reported error is the reciprocal square root of the total weight. This error contains no separate contribution for baseline estimation or covariance among visits.

The same function checks, in order: **no usable coverage** for fewer than five out-of-transit visits, no in-transit visit, or expected depth below three reported errors; **supporting dimming** at a measured depth of at least three reported errors; **tension** at a shortfall of at least three reported errors, downgraded to **ambiguous source** if any neighbour's fraction reaches the expected depth; and **ambiguous** otherwise. Support takes precedence even if the same measurement also falls three errors below the expected depth. The neighbour test never vetoes support. `src/transitsieve/phase4/dev.py`, `gaia_case`, lines 100–108, estimates neighbour fractions from Gaia G magnitude-derived fluxes inside the 42″ cone and excludes the target from the list of potential neighbours. It does not model TESS aperture throughput, despite the aperture wording in `judge`'s docstring (`src/transitsieve/phase4/judge.py`, lines 72–75).

**Both false support and false tension are possible by construction.** In `judge` (lines 79–105), five out-of-transit fluxes of 1 with absolute errors of 0.001 give zero robust scatter and no error inflation. With expected depth 0.01, one nominal in-transit flux of 0.996 with the same error gives a four-error dimming and therefore support, even if the visit is an unrelated excursion. A flux of 0.998 instead gives a two-error dimming and an eight-error shortfall, hence tension in the absence of a qualifying neighbour—even if a real transit has Gaia-band depth 0.002. More visits need not solve coherent variability or correlated errors: out-of-transit MAD alone does not bound either. Taking the TESS depth as a Gaia lower bound assumes more than reduced dilution; differing passbands, blends and transit shapes can change the fractional depth. These are deductions from the decision rules, not claims about the sealed stars.

### Findings and recommendations

| Tag | Pinned file, function and lines | Finding and recommended disposition |
|---|---|---|
| Blocking | `src/transitsieve/phase4/dev.py`, `gaia_case`, 90–101; `src/transitsieve/phase4/judge.py`, `visit_ok`, 49–55, and `judge`, 86–98 | A nonempty parsed response with no positive flux reaches `median` on an empty sequence. A zero combined error can pass `visit_ok` and cause division by zero in `judge`; a nonfinite time can reach cycle rounding and raise. Before computing the median, require finite time, finite positive flux and finite positive combined error. Return *no usable coverage* for an empty eligible set and test each invalid input. Do not treat archive schema or request failures as empty photometry. |
| Blocking | `src/transitsieve/phase4/judge.py`, `judge`, 79–105 | A nominal three-error result, especially from one visit, is not a calibrated false-positive probability. Preregister support as a nominal phase-coincident flag. Report one-visit flags separately and do not claim independent corroboration from them alone. State that out-of-transit scaling does not control phase-correlated variability or in-transit outliers. |
| Blocking | `src/transitsieve/phase4/judge.py`, `judge`, 72–75 and 94–105; `src/transitsieve/phase4/dev.py`, `gaia_case`, 100–108 | Tension is conditional on the adopted depth and the cone-based neighbour proxy; it does not rule out a true transit. Freeze that interpretation in the reporting language, correct the docstring to describe the cone calculation, and do not treat the absence of a qualifying neighbour as excluding blending. |

The recommended changes address input handling and interpretation without reopening the owner's numerical thresholds. The separate timing-regression coverage recommendation is in [Non-blocking findings](#non-blocking-findings).

## The sealed run

All locations are `src/transitsieve/phase4/run.py` at `7c99eaeaee24` unless stated otherwise. Line numbers come from `script:s17afbde7`, which located each anchor after the file was read in full. For this revision the record store was also read at the pinned commit: `src/transitsieve/records/sealed.py` (26 lines, in full) and `src/transitsieve/records/store.py` (lines 1–220 of 225).

### Order of operations in `run` (lines 95–163)

| Step | Lines | What happens | Before the first archive request? |
|---|---|---|---|
| 1 | 103–105 | `load_method` runs, then `preregistered(store, preregistration, method_sha, build)` | yes |
| 2 | 106–108 | `GaiaGateResult tess/eval/<name>` must exist and its `method` must equal `method_sha` | yes |
| 3 | 109–110 | `select` runs over the sealed `GaiaGateRow` records with the prefix `tess/eval/<name>/` | yes |
| 4 | 111–113 | `Phase4Opening` is written to the sealed ledger, with the SHA-256 of the JSON list of case keys | yes |
| 5 | 115–120 | Signals are looked up, TIC rows are loaded, and the case order is shuffled with `random.Random(pre)` | yes |
| 6 | 122–142 | `ask` calls `renorm_table()`, then `gaia_case` for each case; each outcome goes to `Phase4Row` | the first request is at line 123 |
| 7 | 144–146 | If any case failed, a count goes to stderr and the run exits with `SystemExit(3)` | — |
| 8 | 147–163 | Labels are joined, `tally` runs, and `Phase4Result` is written publicly | — |

### Refusals before the first request: `preregistered` (lines 41–61)

Each check raises `PermissionError`. They run in this order:

1. No `Preregistration phase4` record exists (line 50).
2. The SHA-256 of the file's bytes differs from the record's `sha256` (lines 51–52).
3. `method_sha` does not occur in the file's text (line 53).
4. The record has no `assent` (lines 55–56).
5. `build_differs(assent)` returns a reason (lines 57–59).

`build_differs` is at `src/transitsieve/evaluate/run.py`, lines 83–106. It refuses in three cases:

- the assent commit is missing, or it is not an ancestor of `HEAD`;
- `git diff` since that commit touches `BUILD_PATHS`;
- there are untracked Python files under `src/transitsieve`.

> `src/transitsieve/evaluate/run.py`: BUILD_PATHS = ("src/transitsieve", "uv.lock", "pyproject.toml", "scripts/build-cuda.sh")

All four Phase 4 modules lie under `src/transitsieve`. A change to the judging code after the assent therefore refuses the run.

Phase 4 calls `build_differs` without `method_file` (line 57), whereas the Phase 3 path passes it (`src/transitsieve/evaluate/run.py`, line 312). This leaves no hole. `load_method` hashes the method file, and check 3 requires that hash in the hashed draft.

- **Non-blocking** (`preregistered`, line 53): check 3 is a plain substring test. It also accepts the other method's digest when that digest appears elsewhere in the draft. Match the digest against the method's own row of the draft's table instead.

The question of who writes `assent`, and when, is in the open-decisions table of [Verdict](#verdict).

### `select` against the candidates and the null test (lines 63–67)

> `src/transitsieve/phase4/run.py`:     return sorted((k, p) for k, p in rows if p["outcome"] == "passes"

`select` keeps two kinds of gate row:

- **Candidates:** `outcome == "passes"`, `variant == "tess"` and `"B" in arms`.
- **Null cases:** `outcome == "passes"` and `variant == "inj"`, on any arm.

This matches the module docstring (lines 7–9).

`group` (lines 69–77) counts an injected-curve case as a null only if its evaluator match is the injected train. Every other injected-curve case is counted as `"injected curve, another signal"`. The null denominator is therefore smaller than the 152 and 147 injected-curve cases, and only the run fixes it.

`"B" in arms` is a substring test if `arms` is a string. The Phase 3 record type that sets `arms` was not read. Either reading selects arm B unless an arm name contains "B" inside a longer name.

### The opening record and restart (lines 111–113), now verified against the store

`Phase4Opening` is written before `ask`, so before any request. It holds:

- the preregistration digest;
- the method digest;
- the case count;
- the SHA-256 of the sorted key list.

A test checks that no opening is written when a refusal fires (`tests/test_phase4_run.py`, line 70).

**The write semantics, read at the pinned commit.** `SealedLedger` (`src/transitsieve/records/sealed.py`, lines 17–26) does not override `put`. It inherits `RecordStore.put` (`src/transitsieve/records/store.py`, line 146), whose docstring states:

> `src/transitsieve/records/store.py`:         """Writes the record; "written", or "exists" when the key holds the same payload. DigestConflict otherwise."""

The canonical payload digest decides between the outcomes. A key that already holds the same digest returns `"exists"` and writes nothing. A key that holds another digest raises `DigestConflict`.

On a restart, the opening is therefore handled as follows:

- **Same case list, preregistration and method.** `select` sorts the keys (line 67), and `canonical` sorts the payload keys (`store.py`, `canonical`). The payload is byte-identical and `put` returns `"exists"`. The documented restart (docstring lines 15–16) works, and the opening stays write-once (line 11).
- **Anything changed in between.** A different gate-row set, draft or method raises `DigestConflict` at line 112. This happens before `ask`, so before the first request.

**Withdrawn:** the earlier blocking finding on line 112 rested on unread `put` semantics, and it is wrong. **Item 3 of the required changes in [Verdict](#verdict) is to be deleted.**

What remains is non-blocking:

- **Non-blocking** (`run`, line 112): the refusal on a changed case list relies on the store's idempotence and surfaces as `DigestConflict`, not `PermissionError`. Add a test to `tests/test_phase4_run.py` that runs, fails one case, runs again and reaches `Phase4Result`. A second test should alter one gate row between the runs and expect a refusal with no new `Phase4Row`.

`Phase4Row` puts (line 133) are skipped when a row exists (lines 124–125), so a restart never rewrites an outcome. Two concurrent runs racing one key cannot both win: `put` checks the key under `flock` (`store.py`, `put` and `_locked`).

### The judge is not told the kind (lines 122–133)

`gaia_case` receives five inputs:

- the archive;
- the renormalisation table;
- the TIC row;
- `p["fit"]`;
- `signals[k]["depth_ppm"] / 1e6`.

It does not receive `k`, `p["variant"]` or `p["arms"]`. All cases are shuffled with one seed (line 119), so the order carries no information about the kind. For an injected curve, the depth comes from that curve's own `Signal` record (line 116), which is the right expected depth for the null test.

- **Non-blocking** (line 128): `or 0` turns a missing `depth_ppm` into an expected depth of 0. `judge` then returns *no usable coverage* without trace. Raise before the opening instead.

### No result while a case is open (lines 122–146)

- Every exception from `gaia_case` is caught per case (lines 130–132), and that case gets no `Phase4Row`.
- Any failure exits at lines 144–146. This is before the label join (line 149) and before `Phase4Result` (line 162).
- `tests/test_phase4_run.py`, line 87, asserts that no result exists after a failure.

The guarantee covers exceptions only. An archive error that `gaia_case` *returns* as an outcome closes the case. `Archive.adql` allows this (item 1 of the required changes).

Two calls lie outside the per-case `try`: `renorm_table()` (line 123) and `sealed.put` (line 133). Both abort the run with no result.

### Labels joined after the last outcome (lines 147–157)

Evaluator rows are read only after the `if failed` exit, so kinds, `train` and `toi_class` enter only through `group`.

- **Non-blocking:** `group` tests for an eclipsing binary before TOI status (lines 74–77). A case with matches in both classes counts as an eclipsing binary. State this precedence in the draft.

### `tally` (lines 80–92)

`tally` reports, per group:

- the case count and the count of each outcome;
- the judged and supporting counts;
- the one-visit supports;
- the cases in any Gaia candidate table;
- the measured count and the standard deviation of depth over its error.

It computes neither the Clopper–Pearson interval nor the Fisher test, and it merges the two Gaia tables into one count (line 89). These gaps are judged against the draft in [The preregistration](#the-preregistration) and in item 6 of [Verdict](#verdict).

### Identity egress (thread #9eb8)

| Path | Location | Holds a star's identity? | Verdict |
|---|---|---|---|
| stdout | `src/transitsieve/cli.py`, `_phase4`, lines 196–201; `run`, lines 158–163 | Only `Phase4Result`: digests, evaluator, counts, `z_stdev`, constants | clean |
| stderr on a case failure | lines 130–132, 144–145 | Exception type and HTTP status only. `httpx.HTTPStatusError` text contains the request URL, which carries the source id for `epoch_photometry`, but the text is never printed, and the exception is not chained into a later one. | clean |
| Uncaught exceptions | lines 104–118, 112, 123, 133, 152 | See below | clean |
| Public record | `store.put("Phase4Result", …)`, line 162, under `<cache>/records` | Counts only | clean |
| Sealed records | `Phase4Opening` and `Phase4Row`, under `<cache>/sealed` | TIC and source ids, by design | inside `cache/sealed` |
| Store side files | `_repairs.jsonl` (`store.py`, `_repair`) and `pointers/` (`store.py`, `set_pointer`), both under the store's root | `_repairs.jsonl` holds the file name, offset and byte count, no payload | inside `cache/sealed` |
| Archive cache | `g.Archive(root, …)` with `root = cache / "sealed"` (lines 135–142) | Responses, plus sidecar files whose `request` field holds the query with the id | inside `cache/sealed` |
| Library logging | `httpx` and `httpcore` under `client()`, lines 138–142 | Request URLs with the DR4 source id: `httpx` logs them at INFO, `httpcore` at DEBUG | **leaks if a handler is configured at INFO or below** |
| Network | requests to the ESA archive | Ids are sent to the archive | inherent to the brief |

The uncaught exceptions were traced through their messages:

- **`DigestConflict` from `put`.** Its message names the type, the key and two digest prefixes (`store.py`, `put`). At line 112 the key is `tess/eval/<name>`, which holds no id. At line 133 the key would name the case, but that put is reached only when no row exists, so a conflict needs two concurrent runs.
- **`ValueError` from `_check_finite`.** It names a JSON path and the non-finite value, never the payload's ids (`store.py`, `_check_finite`).
- **`AttributeError` on a missing `Signal`** (line 116). Its text holds no value.
- **Tracebacks.** They show source lines, not local values.

**Protection of the directory.** `SealedLedger.__init__` creates `<cache>/sealed` with mode 700 and an explicit `chmod` against the umask. It refuses with `PermissionError` when the mode has any group or other bit (`src/transitsieve/records/sealed.py`, lines 19–25). Files inside are created 0644 (`store.py`, `_locked`), as are the archive's subdirectories. Their exposure therefore rests on the parent's 700 mode. The check runs at `run` line 104, before any sealed read or request.

**Conclusion, narrowed.** Under Python's default logging (WARNING), no path writes a star's identity outside `<cache>/sealed`. The exception is a concurrent double run, which can produce a `DigestConflict` naming a case key. The logging path is not closed by the code. `_phase4` was not seen to set a logging level, but any user or wrapper configuration at INFO or below prints request URLs to the console or a log file.

- **Blocking** (`run`, lines 135–142; replaces item 3 in [Verdict](#verdict)):
  - **Change:** inside `run`, before the archive is built, set `logging.getLogger("httpx")` and `logging.getLogger("httpcore")` to WARNING. Restore the previous levels in a `finally` block.
  - **Test:** add a test to `tests/test_phase4_run.py` that configures the root logger at DEBUG with a capturing handler and runs against a fake archive. Assert that no captured record contains a case's TIC or DR4 id. Cover the case-failure path too, by having the fake archive return 404.
  - **Reason:** the brief asks whether an identity can leave through output. It can, under an ordinary configuration. The fix is cheap, and it does not touch any judgment rule.
- **Non-blocking** (`run`, lines 109–133): document that one cache directory must not be run by two processes at once. Concurrent runs are the only route to a `DigestConflict` naming a case key.

## The preregistration

### Draft-to-code checklist

Every rule, constant, SHA-256 digest and command in `preregistrations/phase4/2026-12-23.md` is compared below against commit `7c99eaeaee24`. Line ranges in `src/transitsieve/phase4/run.py` are anchored to `script:s17afbde7` and `script:sc4d0f5b3` (`preregistered` 41–61, `select` 63–67, `group` 69–77, `tally` 80–92, `run` 95–163).

| Item in `preregistrations/phase4/2026-12-23.md` | Pinned source at `7c99eaeaee24` | Status |
|---|---|---|
| `config/method-tess-0.toml` SHA-256 `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` (line 32) | `config/method-tess-0.toml` (`script:s7a3424e1`) | Match |
| `config/method-tess-4.toml` SHA-256 `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` (line 33) | `config/method-tess-4.toml` (`script:s7a3424e1`) | Match |
| Additional flux error coefficients SHA-256 `5f77c4e58643d855f63cd8d1894b8c5bfc169fa9c2eafd85fc6308885cb1fd3f` (line 51) | `src/transitsieve/phase4/gaia_dr4.py`, `RENORM_SHA256`, line 32 | Match |
| Evaluator digest `55129b31bbb6` (line 40) | `src/transitsieve/cli.py`, line 464 (`--evaluator` default); verified against Phase 3 review (`reviews/2026-12-21-phase3/f4/result.md`, line 212) and Phase 3 result artifacts (`reviews/2026-12-22-phase3-results/evaluate-tess-0.json`, line 151; `reviews/2026-12-22-phase3-results/evaluate-tess-4.json`, line 151) | Match (CLI supplies default; digest pinned by Phase 3 records) |
| Candidates: arm B first 20 on own curves passing Gaia gate (lines 34–35) | Upstream shortlist restriction written to `GaiaGateRow` by `src/transitsieve/phase3/gaia.py`, `run`, lines 115, 135–142 (`shortlist(orders)`); filtered by `src/transitsieve/phase4/run.py`, `select`, lines 63–67 | Match (counts 21, 14 from sealed ledger) |
| Null test: arm A or B first 20 on injected curves passing gate; matching injected train = null, other signals apart (lines 36–37) | Upstream shortlist written by `src/transitsieve/phase3/gaia.py`, `run`, lines 135–142; filtered and grouped by `src/transitsieve/phase4/run.py`, `select`, lines 63–67, and `group`, lines 69–77 | Match (counts 152, 147 from sealed ledger) |
| Ephemeris & covariance from `GaiaGateRow`; depth from `Signal.depth_ppm` (lines 38–39) | `src/transitsieve/phase4/run.py`, `run`, lines 115–120, 129 | Match |
| Rule 1 (Identity): DR2 → DR3 (1 row) → DR4 (1 row or 1 `probable_match`), else unresolved (lines 46–48) | `src/transitsieve/phase4/gaia_dr4.py`, `resolve`, lines 126–142; `src/transitsieve/phase4/dev.py`, `gaia_case`, lines 82–86 | Match |
| Rule 2 (Measurements): DR4 G epoch photometry, additional error in quadrature, TCB → TDB (lines 49–52) | `src/transitsieve/phase4/gaia_dr4.py`, `gaia_to_btjd`, lines 39–42; `src/transitsieve/phase4/dev.py`, `gaia_case`, lines 88–99 | Match |
| Rule 3 (Visit quality): positive flux, `MIN_CCD = 5`, `transit_proc_flags & 0xF` not in (1, 2, 3), `MAX_ERR_RATIO = 5.0` (lines 53–55) | `src/transitsieve/phase4/judge.py`, lines 31–32, `visit_ok`, lines 49–55 | Match (with brightness-denominator caveat in [The judgment](#the-judgment)) |
| Rule 4 (Timing): `TOLERANCE = 0.5`, `INGRESS = 0.15`, `K = 2.0`, `OUT_MARGIN = 0.5` (lines 56–59) | `src/transitsieve/phase4/judge.py`, lines 33–36, `sigma_at`, lines 42–46, `classify`, lines 58–69 | Match |
| Rule 5 (Depth): median baseline from ≥ 5 out-of-transit visits, upward-only MAD scaling, weighted mean (lines 60–61) | `src/transitsieve/phase4/judge.py`, `judge`, lines 79–93 | Match |
| Rule 6 (Outcome order & thresholds): `SENS_MIN = 3.0`, `DETECT = 3.0`, `NEIGHBOUR_ARCSEC = 42.0`; order: no usable coverage → supporting dimming → tension / ambiguous source → ambiguous (lines 62–67) | `src/transitsieve/phase4/judge.py`, lines 37–39, `judge`, lines 94–105; `src/transitsieve/phase4/dev.py`, `gaia_case`, lines 100–106 | Match |
| Command: `transitsieve phase4 --method <file> --preregistration <this file>` (line 74) | `src/transitsieve/cli.py`, `_phase4`, lines 196–201, parser lines 460–466 | Match |
| Run sequence: refusal checks, shuffled blind judging, write-once `Phase4Row`, late label join (lines 76–86) | `src/transitsieve/phase4/run.py`, `preregistered`, lines 41–61; `run`, lines 95–163 | Match |
| Run sequence: write-once `Phase4Opening` with retry on failure (lines 78–84) | `src/transitsieve/phase4/run.py`, `run`, line 112 (`sealed.put("Phase4Opening", …)` called unconditionally) | **Unresolved / Mismatch (blocking; see [The sealed run](#the-sealed-run))** |
| Report: candidate outcomes, judged, supports, one-visit supports, `z_stdev`, known-class split (lines 90–102) | `src/transitsieve/phase4/run.py`, `group`, lines 69–77; `tally`, lines 80–92 | Match |
| Report: 95 % Clopper–Pearson interval, 10 % usability flag, one-sided Fisher exact test (lines 92–95) | `src/transitsieve/phase4/run.py`, `tally`, lines 80–92 | **Mismatch (omitted from `tally`)** |
| Report: separate counts for `gaia_exoplanet_candidates` and `vari_planetary_transit` (lines 98–99) | `src/transitsieve/phase4/run.py`, `tally`, line 90 (`in_gaia_candidate_tables`) | **Mismatch (collapsed into one count)** |

### Development numbers against `phase4/dev/2026-12-23.json`

Every development-run figure in `preregistrations/phase4/2026-12-23.md` (lines 20–24, 105–106) matches `phase4/dev/2026-12-23.json` (which records `code_commit: "0249e5cabc16ef69c83d1328fd19aa82f4e172ca"`):

| Draft claim (`preregistrations/phase4/2026-12-23.md`) | `phase4/dev/2026-12-23.json` | Match |
|---|---|---|
| 202 signals of tess-0 (line 20) | `confirmed` (28) + `eb` (34) + `inj` (120) + `pc` (20) = 202 (plus 82 shifted = 284 `rows`) | Match |
| Planets and candidates: 9 of 9 judged and supported; 19 % judged (lines 21, 105) | `confirmed` (7/7) + `pc` (2/2) = 9/9; 9/48 = 18.75 % | Match |
| Eclipsing binaries: 21 of 23 judged and supported (line 22) | `eb`: `judged` 23, `supporting dimming` 21 | Match |
| Injections: 0 of 17 judged and supported; 14 % judged (lines 22, 105) | `inj`: `judged` 17, `supporting dimming` 0; 17/120 = 14.17 % | Match |
| Half-period shifted: 0 of 7 planets/candidates, 4 of 19 eclipsing binaries (lines 22–23) | `shifted, planet or candidate`: 0/7; `shifted, eclipsing binary`: 4/19 | Match |
| All nine judgment constants (lines 53–67) | `constants` block (lines 153–163) matches `src/transitsieve/phase4/judge.py` (lines 31–39) | Match |

### Statistical soundness at small sample sizes

- **Does the null test measure false support for the candidates?** Only in part. The null cases are injected transit trains on evaluation-field stars (arm A or B), whereas the candidates are real signals on the stars' own curves (arm B). In the development run (`phase4/dev/2026-12-23.json`), `inj` had `z_stdev = 1.05` and 0/17 supports, whereas `shifted, eclipsing binary` had `z_stdev = 2.86` and 4/19 supports. Transporting the false-support rate measured on injected field stars to the sealed real candidates is an unverified assumption: the sealed candidates' astrophysical variability mix (e.g., eclipsing binaries, rotational modulation, or secondary eclipses) is unknown before unblinding, whereas injections sit on typical field stars with no astrophysical signal at the injected period. The null test therefore calibrates photometric and error-model false positives on typical field stars, not astrophysical false positives on candidate host stars.
- **The 10 % rule and 95 % Clopper–Pearson interval at \(n = 20\) judged nulls** (`script:sc4d0f5b3`):
  - At \(n = 20\), the `> 10 %` threshold triggers at \(k \ge 3\) supports.
  - Two-sided 95 % Clopper–Pearson intervals: `k = 0/20` (0 %) gives `[0.0000, 0.1684]`; `k = 1/20` (5 %) gives `[0.0013, 0.2487]`; `k = 2/20` (10 %, still passing) gives `[0.0123, 0.3170]`; `k = 3/20` (15 %, failing) gives `[0.0321, 0.3789]`.
  - Passing the 10 % rule at \(n = 20\) therefore does not rule out a true false-support rate of 17–32 %. The rule is a coarse sanity check against gross miscalibration, not a tight bound on false support.
- **One-sided Fisher exact test at \(n_1 \in \{3, 4\}\) judged candidates vs \(n_2 = 20\) judged nulls** (`script:sc4d0f5b3`, exact fractions and 5-decimal values):
  - For \(n_1 = 4, n_2 = 20\) with 0 null supports: `4/4` gives `1/10626` (\(p = 0.00009\)), `3/4` gives `4/2024` (\(p = 0.00198\)), `2/4` gives `6/276` (\(p = 0.02174\)), and `1/4` gives `4/24` (\(p = 0.16667\)). With 1 null support, `2/4` gives `124/2024` (\(p = 0.06126\)); with 2 null supports, `2/4` gives `1221/10626` (\(p = 0.11491\)).
  - For \(n_1 = 3, n_2 = 20\) with 0 null supports: `3/3` gives `1/1771` (\(p = 0.00056\)), `2/3` gives `3/253` (\(p = 0.01186\)), and `1/3` gives `3/23` (\(p = 0.13043\)).
  - The draft's own caveat that the Fisher test is descriptive and has low power (`preregistrations/phase4/2026-12-23.md`, lines 94–95) is accurate: only a high support rate among candidates paired with near-zero null support reaches \(p < 0.05\).
  - Exact Clopper–Pearson intervals and Fisher exact inference assume independent, identically distributed outcomes within each group; they do not remedy population mismatch between injected nulls and real candidates, nor dependence among cases (such as shared systematic errors or multiple signals on the same star).
- **Anything left open that could change the result?** No rule or constant affecting per-case outcomes is left open. However, `tally` (`src/transitsieve/phase4/run.py`, lines 80–92) omits the Clopper–Pearson interval and Fisher test (which can be computed deterministically from `Phase4Result` counts) and collapses `gaia_exoplanet_candidates` and `vari_planetary_transit` into one boolean count (`in_gaia_candidate_tables`, line 90), which cannot be separated from `Phase4Result` after the run. In addition, `z_stdev` (line 91) is computed over all cases with a `"depth"` key (`measured`, including `not sensitive enough`), matching `phase4/dev/2026-12-23.json`, though the draft (line 101) does not specify whether `measured` or `judged` nulls are used.

### Findings

- **Blocking** (`src/transitsieve/phase4/run.py`, `tally`, lines 80–92, specifically line 90; `preregistrations/phase4/2026-12-23.md`, lines 92–99): `tally` collapses `gaia_exoplanet_candidates` and `vari_planetary_transit` into a single `in_gaia_candidate_tables` count, which cannot be separated from `Phase4Result` after the run, and omits the 95 % Clopper–Pearson interval and one-sided Fisher exact test. Emit the two Gaia table counts separately in `tally` (or amend the draft to promise only the combined count) and state in the draft that the two statistics are computed downstream from `Phase4Result` (or add them to `tally`); see Required change 6 in [Verdict](#verdict).
- **Non-blocking** (`preregistrations/phase4/2026-12-23.md`, lines 36–37, 92–95, 101): clarify in the draft that (a) the injection null test calibrates photometric/error-model false support on typical field stars rather than astrophysical variability on candidate hosts, and exact intervals/Fisher tests do not remedy population mismatch or dependence among cases, (b) passing the 10 % rule at \(n = 20\) still permits a 95 % upper bound of 17–32 %, and (c) `z_stdev` is computed over all `measured` nulls (those with a fitted depth, including `not sensitive enough`), not only `judged` nulls.

## Non-blocking findings

All locations below are pinned to `7c99eaeaee24`.

| Tag | File, function, lines | Finding and follow-up |
|---|---|---|
| Non-blocking | `src/transitsieve/phase4/gaia_dr4.py`, `Archive._send`, 62–65 | Add bounded backoff for HTTP 429 responses. The current abort is an availability limitation, not a change to the judgment rules. |
| Non-blocking | `src/transitsieve/phase4/gaia_dr4.py`, `Archive.renorm_table`, 110–112 | A checksum mismatch prevents use of the downloaded table but leaves the rejected bytes cached. Validate before persisting, or remove the rejected entry so the next attempt can fetch it again. |
| Non-blocking | `tests/test_phase4_judge.py`, `test_an_uncertain_ephemeris_leaves_visits_untimed`, 54–56; `src/transitsieve/phase4/judge.py`, `sigma_at`, 42–46, and `classify`, 58–69 | Add regression cases with nonzero cross-covariance at both positive and negative cycle numbers. Test equality and values immediately on either side of the in, out and untimed thresholds. This is a coverage gap, not a demonstrated error in the formula. |

## Verdict

**REQUIRED CHANGES** for `github.com/jeamy/transitsieve` at commit `7c99eaeaee24`.

Do not sign this commit. After the changes below, re-hash `preregistrations/phase4/2026-12-23.md` and write the assent only for the commit that carries them. Every location below is at `7c99eaeaee24`. Each item comes from a finding tagged blocking in [The archive worker](#the-archive-worker), [The judgment](#the-judgment) or [The sealed run](#the-sealed-run). Item 6 is the one exception: it comes from a draft-to-code mismatch in [The preregistration](#the-preregistration) that cannot be repaired after the run. Line numbers in `src/transitsieve/phase4/run.py` follow [The sealed run](#the-sealed-run) (`script:s17afbde7`). Where [The preregistration](#the-preregistration) cites a different range for the same function (for example `tally`, 75–87 against 80–92), the function name is the anchor.

### Required changes

1. **`src/transitsieve/phase4/gaia_dr4.py`, `Archive.adql`, lines 89–90.**
   - **Change:** after parsing, check that the CSV header contains every column named in the query's `SELECT`. For `SELECT *`, check for `source_id`. If the check fails, raise `ValueError` before `_cached` writes anything.
   - **Test:** add a test to `tests/test_phase4_run.py` in which the fake archive answers HTTP 200 with a plain-text error body. Assert that the case has no `Phase4Row` and that no `Phase4Result` is written.
   - **Reason:** the brief requires that an error answer is never taken for an empty result.
     - At present, a plain-text body that does not start with `<` parses as zero rows.
     - In `resolve` (lines 129–133), that makes the star "unresolved".
     - In `known` (lines 159–167), it drops the star from the Gaia candidate tables.
     - Both outcomes close the case instead of raising. The run's "no result while a case is open" guarantee therefore does not cover them.

2. **`src/transitsieve/phase4/dev.py`, `gaia_case`, lines 90–101; `src/transitsieve/phase4/judge.py`, `visit_ok`, lines 49–55, and `judge`, lines 86–98.**
   - **Change, before the median:** drop rows that have any of the following:
     - a non-finite time;
     - a non-finite or non-positive flux;
     - a non-finite or zero combined error.

     If no row remains, return *no usable coverage* instead of calling `median` on an empty sequence.
   - **Change, in `visit_ok`:** require a combined error greater than 0.
   - **Test:** add row-level tests for each of these inputs to `tests/test_phase4_judge.py`.
   - **Reason:** these inputs currently raise `StatisticsError` or `ZeroDivisionError`, or let a NaN time be classified.
     - A raised exception leaves the case open, so the sealed run cannot finish.
     - A silent misclassification changes an outcome.

3. **`src/transitsieve/phase4/run.py`, `run`, line 112 (`sealed.put("Phase4Opening", …)`).**
   - **Change:** write the opening only if `sealed.get("Phase4Opening", …)` is `None`. On a restart, raise `PermissionError` before the first request unless all three stored digests equal the new ones: the key-list digest, the preregistration digest and the method digest.
   - **Test:** add a test to `tests/test_phase4_run.py` that runs, fails one case, runs again, and reaches `Phase4Result` with the opening unchanged.
   - **Reason:** the docstring documents a write-once opening (line 11) and a restart after a failed case (lines 15–16). An unconditional `put` either blocks the restart or overwrites the opening. Without the digest comparison, a case list that changed between attempts would go unnoticed.
   - **Not yet confirmed:** `SealedLedger.put` was not read. If it already refuses a second write, the fix is still required, because the documented restart is then impossible.

4. **`preregistrations/phase4/2026-12-23.md`, the definition of *supporting dimming*; `src/transitsieve/phase4/judge.py`, `judge`, lines 79–105.**
   - **Change, in the draft:** define *supporting dimming* as a nominal phase-coincident flag, not a calibrated false-positive probability.
   - **Change, in the draft:** require that supporting cases resting on one in-transit visit are reported separately and are not claimed as corroboration on their own. `tally` already counts them, so only the wording changes.
   - **Change, in the draft:** state that scaling errors by the out-of-transit scatter does not control phase-correlated variability or in-transit outliers.
   - **Reason:** [The judgment](#the-judgment) shows that five flat baseline visits and one low visit give support by construction. The thresholds stay as the owner set them. Only their stated meaning changes.

5. **`preregistrations/phase4/2026-12-23.md`, the definition of *tension*; `src/transitsieve/phase4/judge.py`, `judge` docstring, lines 72–75.**
   - **Change, in the draft:** state that tension is conditional on two assumptions, and that it does not rule out a true transit:
     - the TESS depth is taken as the expected Gaia depth;
     - neighbours are found with the 42″ cone proxy.
   - **Change, in the docstring:** replace the aperture description with the actual cone calculation in `gaia_case` (`src/transitsieve/phase4/dev.py`, lines 102–108).
   - **Reason:** passband, blending and transit shape can each make the Gaia depth smaller than the TESS depth. False tension is therefore possible by construction (thread #aa20). A reader of the frozen draft must not read a tension count as evidence against the candidates.

6. **`src/transitsieve/phase4/run.py`, `tally` (the `in_gaia_candidate_tables` count); `preregistrations/phase4/2026-12-23.md`, lines 92–99.**
   - **Change:** have `tally` emit separate counts for `gaia_exoplanet_candidates` and `vari_planetary_transit`. As an alternative, amend the draft so it promises only the combined count.
   - **Change, in the draft:** state that the 95 % Clopper–Pearson interval and the one-sided Fisher test are computed after the run from the public `Phase4Result` counts. As an alternative, add both to `tally`.
   - **Test:** if `tally` changes, extend `tests/test_phase4_run.py` to cover the two separate counts.
   - **Reason:** [The preregistration](#the-preregistration) records both points as mismatches. The two statistics can still be computed afterwards. The split by Gaia table cannot: once the combined count is written to `Phase4Result`, it cannot be separated. The draft would then promise a result that the frozen run cannot deliver. That is something left open that changes what is reported, which the brief's section 4 asks us to exclude. This item is promoted from the non-blocking tag in that section for that reason only.

### Open decisions

| Decision | Recommendation |
|---|---|
| Who writes `assent` into the `Preregistration phase4` record, and with which commit (`src/transitsieve/phase4/run.py`, `preregistered`, lines 55–56) | The owner writes it after this review's ASSENT, naming exactly the commit that carries items 1–6. `build_differs` then refuses any later change under `BUILD_PATHS`. |
| Null denominator | Judged nulls only, that is, cases that `group` counts as matching the injected train. The cases labelled "injected curve, another signal" are reported apart. The draft already says this (lines 36–37). The figures 152 and 147 are case counts, not the denominator. |
| Population for `z_stdev` (`tally`; draft line 101) | Keep the code's population: every measured case, including *not sensitive enough*, as in `phase4/dev/2026-12-23.json`. State this in the draft. This is non-blocking. |
| Whether the null test bounds false support for the candidates | It does not fully. Say so in the draft, as listed in [The preregistration](#the-preregistration). Passing the 10 % rule at about 20 judged nulls still allows a 95 % upper bound of 17–32 % (`script:s7a3424e1`). This is non-blocking. |

### Not part of the verdict

The non-blocking findings stand apart, in [Non-blocking findings](#non-blocking-findings) and in the bullets tagged non-blocking in [The sealed run](#the-sealed-run) and [The preregistration](#the-preregistration). They are not conditions for assent.

