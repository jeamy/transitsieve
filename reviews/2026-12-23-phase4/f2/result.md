## Scope and commit

Scope: this section covers F2 only. F2 reviews only the diff `reviews/2026-12-23-phase4/f1/changes.diff`, read in the repository snapshot at the pinned commit `70776ffb64b5`. The changes it records are listed in the "Follow-up F1" table of `reviews/2026-12-23-phase4/notes.md`.

`f374e9f884e1` is named only as F1's base. F1 ran at that commit and ended in REQUIRED CHANGES with three edge cases (`reviews/2026-12-23-phase4/f1/result.md`). The verdict in [Verdict](#verdict) is for `70776ffb64b5`.

The snapshot carries no history. That the diff is the complete change since `f374e9f884e1` is taken from the brief and from `notes.md`. It is not established here by a git comparison.

### What is reviewed

The three open points of F1 are reviewed in [The three fixes](#the-three-fixes):

- **The header check** on fresh and cached answers, in `src/transitsieve/phase4/gaia_dr4.py`:
  - An empty data-server body means "no epoch photometry".
  - An empty TAP body is an error.
- **The measured flux error filter**, in `src/transitsieve/phase4/dev.py` `gaia_case`.
- **Process-wide logging suppression with restoration**, in `src/transitsieve/phase4/run.py` `quiet`.

The tests added in `tests/test_phase4_judge.py` and `tests/test_phase4_run.py` are reviewed in [Side effects and tests](#side-effects-and-tests). So are possible regressions of anything run 1 or F1 closed.

For each fix, the review says whether a test demonstrates it or whether only code inspection establishes it.

### What is left out

- **Findings already closed by run 1 and F1.** These are cited from `reviews/2026-12-23-phase4/f1/result.md` and the tables in `notes.md`, not re-reviewed. They include:
  - run 1's items 1–6, with item 3 withdrawn;
  - F1's closure of items 4–6;
  - the recomputed interval, 10 % rule and Fisher test.

  They return only if this diff touches their code.
- **The owner's constants.** The brief marks them as the owner's decision and unchanged, and `notes.md` states "No threshold changed".
- **The draft's section "Review and signature".** Per the brief, it changed only to state the third run.
- **Live archive behaviour.** No sealed star has been sent to the archive (brief; `notes.md`: "no request for a sealed star was ever made"). No live request was made for this review.
- **Earlier runs.** The 2026-12-23 observation of a zero-byte status-200 data-server answer is taken from `notes.md` and not re-tested. The pass count of 311 tests and the unchanged development counts are also taken from `notes.md` and not re-run.

## The three fixes

### 1. Header check — closed

**Code inspection at `70776ffb64b5`.** In `src/transitsieve/phase4/gaia_dr4.py`, `Archive.adql` and `Archive.epoch_photometry` call `with_columns` on fresh answers before caching and on cached answers before parsing rows. A non-table error body therefore raises instead of becoming a zero-row result. `Archive.adql` rejects an empty TAP body because it has no required header. `Archive.epoch_photometry` treats a zero-byte body as no epoch photometry, as intended, but requires all five visit columns from any nonempty body. `Archive.renorm_table` is unchanged: its pinned digest is checked on fetch and on cache read, as documented in `reviews/2026-12-23-phase4/f1/result.md`.

**Tests inspected.** In `tests/test_phase4_judge.py`, `test_an_error_document_under_status_200_is_not_an_empty_answer` covers fresh error answers; `test_an_error_body_already_in_the_cache_closes_no_case` covers cached error text, VOTable, and the different empty-body rules; `test_a_real_cache_file_with_an_error_body_is_refused` exercises an actual TAP cache hit.

### 2. Measured flux error — closed

**Code inspection at `70776ffb64b5`.** In `src/transitsieve/phase4/dev.py`, `gaia_case` computes `hypot(e, add)` first, but the keep predicate separately requires the original measured error `e` to be finite and strictly positive. A positive added error cannot rescue a zero, negative, or non-finite measurement. Valid rows retain the same combined error and downstream treatment; invalid rows no longer contribute to the median.

**Test inspected.** In `tests/test_phase4_judge.py`, `test_unusable_measurements_are_dropped_and_never_raise` rejects NaN and infinite errors and checks that adding a zero- or negative-error row with a positive added error leaves the count at 20. It also checks that adding the rejected rows to valid rows does not change the outcome in the zero-added-error fixture.

### 3. Logging — F1’s direct-handler defect closed; full suppression remains open

**Code inspection at `70776ffb64b5`.** In `src/transitsieve/phase4/run.py`, `quiet` uses a process-wide threshold, so ordinary logging calls at standard levels are blocked before reaching any handler, including handlers attached to loggers created during the request. Its `finally` restores the previous threshold on both normal and exceptional exit. But `logging.disable(logging.CRITICAL)` only blocks levels up to and including `CRITICAL`: an enabled logger can still deliver a record at a higher custom level to a direct handler. That leaves the brief’s unqualified requirement to turn logging off unmet.

**Test inspected.** In `tests/test_phase4_run.py`, `test_quiet_holds_for_a_logger_made_inside` verifies direct-handler and ancestor suppression at `DEBUG` and `CRITICAL`, and delivery after normal exit. It does not cover higher custom levels or restoration after an exception.

**Open decision — recommendation:** Make suppression in `src/transitsieve/phase4/run.py` (`quiet`) independent of record level. Extend `tests/test_phase4_run.py` (`test_quiet_holds_for_a_logger_made_inside` or a companion test) to exercise a level above `CRITICAL` and verify restoration of the pre-existing logging threshold after an exception.

## Side effects and tests

### Side effects on prior closures

By inspection of `reviews/2026-12-23-phase4/f1/changes.diff` at `70776ffb64b5`, the diff touches only `src/transitsieve/phase4/gaia_dr4.py`, `src/transitsieve/phase4/dev.py`, `src/transitsieve/phase4/run.py`, `tests/test_phase4_judge.py`, and `tests/test_phase4_run.py`. It does not modify `src/transitsieve/phase4/judge.py`, `tally`, `compare`, `Archive.renorm_table`, `Archive._send`, or the outcome and statistics definitions in the preregistration. Nothing closed by Run 1 or F1—including items 4–6 and withdrawn item 3 (`reviews/2026-12-23-phase4/f1/result.md`, "Verdict"; `reviews/2026-12-23-phase4/notes.md`, "Follow-up F1")—is reopened.

The diff also closes F1's three non-blocking findings (`reviews/2026-12-23-phase4/f1/result.md`, "Non-blocking findings"; `reviews/2026-12-23-phase4/notes.md`, "Follow-up F1") without introducing regressions:

- **N1:** `src/transitsieve/phase4/gaia_dr4.py` (`EPOCH_COLUMNS`, `with_columns`, `Archive.epoch_photometry`) now requires all five visit columns (`g_obs_time`, `g_flux`, `g_flux_error`, `g_n_obs`, `transit_proc_flags`) on any non-empty data-server body, preventing an uncaught `KeyError` in `gaia_case`.
- **N2:** `src/transitsieve/phase4/dev.py` (`gaia_case`) now parses `phot_g_mean_mag` with `float(src.get("phot_g_mean_mag") or "nan")` and checks `math.isfinite(gmag)`, returning `no usable coverage` (`"no G magnitude"`) for `"nan"` instead of falling into the faintest error bin.
- **N3:** `tests/test_phase4_run.py` (`test_a_failed_request_gives_no_result_and_a_rerun_completes_it`) now records each call in `asked` and asserts `sorted(asked) == [0.001, 0.001001, 0.001001]`, demonstrating that a completed case is not requested again on rerun.

Per `reviews/2026-12-23-phase4/notes.md`, 311 tests pass and the development counts are unchanged (not re-run in this snapshot).

### New tests for the three F1 fixes

- **Fix 1 (Header check) — demonstrated.** In `tests/test_phase4_judge.py`:
  - `test_an_error_body_already_in_the_cache_closes_no_case` (parametrized over `"<VOTABLE/>"`, plain error text, and `""`) shows that cached error bodies raise `ValueError` for `resolve`, `source`, `neighbours`, `known`, and `gaia_case`, that an empty TAP body raises `ValueError`, and that `epoch_photometry` returns `[]` for an empty body while raising `ValueError` for non-empty error bodies.
  - `test_a_real_cache_file_with_an_error_body_is_refused` shows that an actual on-disk TAP cache file holding an error body is rejected by `Archive.adql`.
- **Fix 2 (Measured flux error) — demonstrated.** In `tests/test_phase4_judge.py`:
  - `test_unusable_measurements_are_dropped_and_never_raise` adds `-1` and `"inf"` to `bad`, tests `e in (-1, 0)` with a positive added error (`0.5`) to verify `kept_visits == 20`, and tests `gmag in ("", "nan")` for N2.
- **Fix 3 (Logging) — blocking test gap.** In `tests/test_phase4_run.py`:
  - `test_quiet_holds_for_a_logger_made_inside` attaches a direct `Direct` handler to a logger created inside `quiet` at `DEBUG`, demonstrating suppression at `DEBUG` and `CRITICAL` and restoration after normal exit.
  - **Missing regression coverage (blocking):** Neither `test_quiet_holds_for_a_logger_made_inside` nor any other test in `tests/test_phase4_run.py` exercises a custom level above `CRITICAL` or verifies that `quiet` restores the pre-existing logging threshold after an exception (restoration on exception is currently established only by code inspection of `try`/`finally` in `src/transitsieve/phase4/run.py` `quiet`). See [The three fixes](#the-three-fixes) and [Verdict](#verdict).

## Non-blocking findings

### N1. Valid-row invariance is shown only for a zero added error

**File and function:** `tests/test_phase4_judge.py`, `test_unusable_measurements_are_dropped_and_never_raise`.

**Finding.** The code that keeps valid rows unchanged is established by inspection in [The three fixes](#the-three-fixes), point 2. The test checks two things separately:

- that rejected rows leave the outcome unchanged, but only in the zero-added-error fixture;
- that a zero or negative measured error is dropped when the added error is positive, but only through the count of 20.

No test checks that valid rows produce the same median and outcome when the added error is positive. A positive added error is the case where `hypot(e, add)` could mask a defect.

**Recommendation:** non-blocking, because the fix itself is demonstrated. Add an assertion to the same test, or a companion test, that compares the outcome with and without the rejected rows while the added error is positive.

### N2. Combined error computed before the keep predicate

**File and function:** `src/transitsieve/phase4/dev.py`, `gaia_case`.

**Finding.** `hypot(e, add)` is evaluated for every row, including rows the predicate then drops. The result is correct, because the predicate tests the measured `e` and not the combined value. However, the order invites a later edit that filters on the combined error instead, which would reopen F1's point.

**Recommendation:** non-blocking style point. Filter on `e` first and combine afterwards, or add a one-line comment saying the predicate must test the measured error.

### N3. `renorm_table` has no new cache test in this diff

**File and function:** `src/transitsieve/phase4/gaia_dr4.py`, `Archive.renorm_table`.

**Finding.** This function is unchanged by `reviews/2026-12-23-phase4/f1/changes.diff`. Its digest check on fetch and on cache read was closed by F1 (`reviews/2026-12-23-phase4/f1/result.md`). The new cached-error tests listed in [The three fixes](#the-three-fixes), point 1, do not exercise it.

**Recommendation:** none required. It is not reopened, and redundant coverage is not blocking under #fc32.

### N4. Empty TAP body exercised only through the cache path

**File and function:** `tests/test_phase4_judge.py`, `test_an_error_body_already_in_the_cache_closes_no_case`. The code under test is `Archive.adql` in `src/transitsieve/phase4/gaia_dr4.py`.

**Finding.** The rule that an empty TAP body is an error is tested on a cached answer. On a fresh answer it is established only by inspection: the same `with_columns` call runs before caching.

**Recommendation:** non-blocking. Optionally add a fresh-answer case with an empty TAP body to `test_an_error_document_under_status_200_is_not_an_empty_answer`.

### Open decisions

None beyond the logging decision already stated in [The three fixes](#the-three-fixes), point 3. That decision concerns an F1 blocker that is not fully closed, so it belongs to the verdict, not to this list.

## Verdict

**REQUIRED CHANGES** for `70776ffb64b5`. Do not sign the preregistration or start the sealed run until both changes are made:

- In `src/transitsieve/phase4/run.py`, make `quiet` suppress logging at every level during archive requests. The current `logging.disable(logging.CRITICAL)` lets higher custom levels reach handlers. Preserve restoration of the prior logging state on normal and exceptional exit.
- In `tests/test_phase4_run.py`, extend `test_quiet_holds_for_a_logger_made_inside` or add a companion regression test. Verify that a logger created inside `quiet` cannot emit to its own handler at a level above `CRITICAL`, and that an exception restores the exact pre-existing logging threshold.
