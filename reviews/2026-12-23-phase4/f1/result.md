## Scope and commit

**Pinned commit.** This follow-up review (F1) covers `github.com/jeamy/transitsieve` at commit `f374e9f884e1`. Every file, function, and line number cited in the findings below is pinned to `f374e9f884e1`.

### Delta scope and sources

Run 1 at `7c99eaeaee24` (`7c99eaeaee246fe2336f9a2697932913d6371e7b`) ended in **REQUIRED CHANGES** (`reviews/2026-12-23-phase4/run-1/result.md`). F1 is a narrow delta review of the changes made since Run 1, using three baseline artifacts:

- `reviews/2026-12-23-phase4/run-1/result.md` — Run 1's required items and verified findings.
- `reviews/2026-12-23-phase4/notes.md` — the owner's summary of what was changed for each item (including non-blocking items taken).
- `reviews/2026-12-23-phase4/run-1/changes.diff` — the complete diff of code, tests, and draft since `7c99eaeaee24`.

### Reader split

The review work is split across the table as follows:

- **M1** reviews Run 1 items 1 and 2 across `src/transitsieve/phase4/gaia_dr4.py`, `src/transitsieve/phase4/dev.py`, `src/transitsieve/phase4/judge.py`, and their tests in [The archive answers and the measurements](#the-archive-answers-and-the-measurements).
- **M3** reviews withdrawn item 3 and its replacement (`quiet` in `src/transitsieve/phase4/run.py` and `tests/test_phase4_run.py`) in [The logging and the restart](#the-logging-and-the-restart), and checks the changed lines of `preregistrations/phase4/2026-12-23.md` against the code.
- **M2** reviews Run 1 items 4 to 6 in `preregistrations/phase4/2026-12-23.md` and `src/transitsieve/phase4/run.py` (`tally`, `compare`) and runs the independent recomputation script for the Clopper–Pearson interval, the 10 % rule, and the one-sided Fisher test in [The draft and the reported statistics](#the-draft-and-the-reported-statistics).

### What is left out

- **Items verified in Run 1** are not re-reviewed; where needed, they are cited from `reviews/2026-12-23-phase4/run-1/result.md` and `reviews/2026-12-23-phase4/notes.md`.
- **The constants and thresholds** are the owner's decision and unchanged (`reviews/2026-12-23-phase4/notes.md`); they are not re-evaluated.
- **Live archive queries and sealed stars** are out of scope; no sealed star has been sent to the archive, and archive behaviour is assessed from code and tests only.

## The archive answers and the measurements

**Status.** Run 1 item 1 is **open**: `src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` (lines 87–97) and `Archive.epoch_photometry` (lines 99–108) validate the response header only on a cache miss, so a pre-cached error body is read back unchecked and can still close a case. Run 1 item 2 is **open**: `src/transitsieve/phase4/dev.py` `gaia_case` (lines 95–102) keeps a visit whose own flux error is negative or zero.

Run 1's trace of `resolve`, `source`, `neighbours`, `known`, `gaia_to_btjd` and `additional_error` is cited from `reviews/2026-12-23-phase4/run-1/result.md`, "The archive worker". It is not repeated here.

### Item 1: an error answer under status 200

On a cache miss, `Archive.adql` (lines 87–97) now takes `columns`, parses the first CSV line of the body, and raises inside `get` before `_cached` writes anything:

> `src/transitsieve/phase4/gaia_dr4.py`:             if not set(columns) <= set(header):

On a fresh fetch, an empty body (`next(..., [])` yields `[]`), HTML or plain error text, and a VOTable error document all raise `ValueError`. Each of the six callers passes the columns its query selects:

| Caller | Columns passed |
|---|---|
| `resolve`, first hop (line 139) | `dr2_source_id, dr3_source_id, angular_distance, magnitude_difference` |
| `resolve`, second hop (line 146) | the second hop's five columns, `probable_match` included |
| `source` (line 158) | all eight selected columns |
| `neighbours` (line 167) | all five, `sep` included |
| `known`, `SELECT *` (line 174) | `source_id` |
| `known`, `vari_planetary_transit` (line 176) | `source_id` |

A valid answer is unchanged: it is the same `csv.DictReader` over the same cached bytes. `renorm_table` (lines 110–126) checks the pinned SHA-256 both on fetch and on every cache read (`pinned(self._cached(...))`, line 122). `_send` (lines 53–68) retries 5xx, 429 and transport errors and raises on any other status. A raised error reaches `src/transitsieve/phase4/dev.py` `run`, where it is recorded as `{"outcome": "error"}` and counted, never as `unresolved` or `no usable coverage`:

> `src/transitsieve/phase4/dev.py`:                     except Exception as e:  # recorded, counted, never dropped

`tests/test_phase4_judge.py` `test_an_error_document_under_status_200_is_not_an_empty_answer` (lines 83–90) checks `<VOTABLE/>` and plain error text against `resolve` on a fresh cache. The sealed path is checked in [The logging and the restart](#the-logging-and-the-restart) (`tests/test_phase4_run.py` `test_no_log_line_names_a_source_and_an_error_text_closes_no_case`).

**The open defect: cached error bodies are not validated and still close cases.** `_cached` (`src/transitsieve/phase4/gaia_dr4.py`, lines 70–74) returns `p.read_bytes()` on a cache hit without calling `get()`. Because the cache key is `query` (without `columns`), an error body written under `7c99eaeaee24` is read back unchecked and passed directly to `csv.DictReader`:

- A one-line error body (such as `"<VOTABLE/>"` or `"ERROR: the service is busy, try again"`) or an empty body is parsed as a header with zero data rows (`[]`).
- In `resolve` (`src/transitsieve/phase4/gaia_dr4.py`, lines 136–152), `len(a) != 1` returns `{"dr4": None, ...}`, which `gaia_case` (`src/transitsieve/phase4/dev.py`, lines 85–87) closes as `{"outcome": "unresolved"}`.
- In `source` (line 155), `[]` returns `{}`, which `gaia_case` (lines 89–90) closes as `{"outcome": "no usable coverage", "why": "no G magnitude"}`.
- In `epoch_photometry` (lines 99–108), the `g_flux` check also runs only inside `get()`. A cached one-line error body yields `[]`, which `gaia_case` (lines 103–104) closes as `{"outcome": "no usable coverage", "why": "no epoch photometry"}`.
- In `neighbours` (line 163) and `known` (line 171), `[]` silently drops neighbours or Gaia catalogue matches.

No enforced clean-cache precondition exists in the code or draft, and `reviews/2026-12-23-phase4/notes.md` confirms the development rerun read from the existing cache with 0 archive calls.

**Required change.** Validate the CSV header on cache reads as well as on fetch in `src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` (lines 87–97) and `Archive.epoch_photometry` (lines 99–108), matching `renorm_table`'s `pinned(self._cached(...))` pattern (or enforce a clean-cache precondition before the run starts). Add a test in `tests/test_phase4_judge.py` confirming that a pre-cached error body raises `ValueError`.

### Item 2: unusable measurements

`gaia_case` now parses each row under `try/except (TypeError, ValueError)`. It keeps the row only if four conditions hold: `t` finite, `f` finite and `> 0`, and the combined `err = hypot(e, add)` finite and `> 0`. The median relative error is taken over kept rows only (line 104). `visit_ok` (`src/transitsieve/phase4/judge.py`, lines 55–61) adds `math.isfinite(rel_err) and 0 < rel_err`. A row with NaN, ±inf, an empty field or `f <= 0` is therefore dropped and cannot raise in `statistics.median` or be classified.

**The open defect: the check is on the combined error, not the measured one.**

> `src/transitsieve/phase4/dev.py`:         if math.isfinite(t) and math.isfinite(f) and f > 0 and math.isfinite(err) and err > 0:

`additional_error` is positive for every bin, so `hypot(e, add) > 0` holds for `e = -5`, for `e = 0` and for any finite `e`. Such a row is kept with error `sqrt(e² + add²)`, passes `visit_ok`, and is classified. That is the misclassification run 1's item 2 names. It also contradicts `reviews/2026-12-23-phase4/notes.md` and `preregistrations/phase4/2026-12-23.md` (lines 54–56), which require a "finite positive error".

**Required change.** In `src/transitsieve/phase4/dev.py` `gaia_case`, add `math.isfinite(e) and e > 0` to the keep condition (line 101). In `tests/test_phase4_judge.py` `test_unusable_measurements_are_dropped_and_never_raise`, add a row with `g_flux_error` set to `-1` and one set to `0`, and assert `kept_visits` excludes both.

**A valid row is treated as before.** A row with finite `t`, `f > 0` and `e > 0` takes the same `hypot`, the same `visit_ok` thresholds (`MIN_CCD`, flags, `MAX_ERR_RATIO`) and the same classification. The median now excludes dropped rows, which is the intended change. `reviews/2026-12-23-phase4/notes.md` reports unchanged development counts with 0 archive calls.

### Non-blocking, for the list at the end

- **`src/transitsieve/phase4/dev.py` `gaia_case`, lines 96–98: a missing column raises.** `epoch_photometry` checks only `g_flux` in the header. A table without `g_flux_error` or `g_obs_time` raises `KeyError`, which is not caught. The case then ends as `error`, which is safe but uninformative. *Recommendation:* pass all three columns to the header check in `epoch_photometry`.
- **`src/transitsieve/phase4/dev.py` `gaia_case`, lines 89–91: a non-finite G magnitude passes.** `phot_g_mean_mag` of `"nan"` passes `src.get(...)`, and `additional_error` then falls to the faintest bin. *Recommendation:* require `math.isfinite(gmag)`, or return `no usable coverage`.

## The logging and the restart

**Run 1 item 3 — withdrawn.** `reviews/2026-12-23-phase4/run-1/result.md:321` withdraws the restart finding. At `f374e9f884e1`, `src/transitsieve/phase4/run.py:run` still writes `Phase4Opening` before asking the archive and skips cases that already have a `Phase4Row`. In `tests/test_phase4_run.py`, `test_a_failed_request_gives_no_result_and_a_rerun_completes_it` checks that an interrupted run publishes no result, a rerun completes, and another rerun returns the same result with only one opening. It does not count calls to prove that a completed case was not asked again. `test_a_changed_case_list_is_refused_before_a_request` adds a case after failure and requires `DigestConflict` before the `gaia_case` sentinel is called; the fixture stubs out the renormalization fetch.

**Item 3 replacement — open.** `src/transitsieve/phase4/run.py:run` wraps the archive work in `quiet` for both client paths. `src/transitsieve/phase4/run.py:quiet` disables the `httpx` and `httpcore` loggers and their existing descendants, turns off their propagation, and restores both settings on exit. That blocks ordinary logging calls on those loggers, including delivery to their direct handlers. For a descendant created inside the context, propagation stops at a configured ancestor, but its own handlers run first: for example, a new `httpcore` child with a direct handler can emit during the request. Disabling the parent does not disable the child. Thus the implementation does not guarantee that no handler receives a line.

`tests/test_phase4_run.py:test_no_log_line_names_a_source_and_an_error_text_closes_no_case` checks that a mock HTTP request was made and that the tested source ID does not appear in captured logs or stderr for either error response. `tests/test_phase4_run.py:test_quiet_holds_for_a_logger_made_inside` checks ancestor capture for a new child **without a direct handler** and confirms logging resumes after exit. Neither test checks delivery to a direct handler on a newly created child.

**Required change:** In `src/transitsieve/phase4/run.py:quiet`, suppress `httpx` and `httpcore` records, including records from descendants created during the request, before any direct or ancestor handler can receive them. In `tests/test_phase4_run.py:test_quiet_holds_for_a_logger_made_inside`, attach a recording handler directly to the new child and assert it receives nothing inside the context and receives a record after exit.

## The draft and the reported statistics

**Status.** Run 1 items 4–6 are **closed** at `f374e9f884e1`: items 4–5 by `preregistrations/phase4/2026-12-23.md` (“What the outcomes mean,” lines 73–82) and `src/transitsieve/phase4/judge.py` (module docstring, lines 25–28); item 6 by the draft’s “What is reported” (lines 101–120) and `src/transitsieve/phase4/run.py` (`tally`, lines 83–95; `compare`, lines 98–111). M3’s changed-draft check finds two qualifications: the measured-error mismatch remains **open** under item 2, and the non-finite G-magnitude edge case remains **non-blocking** (N2). Neither reopens items 4–6.

Unchanged draft sections and unchanged `tally` fields are not re-reviewed; see `reviews/2026-12-23-phase4/run-1/result.md` (“The sealed run,” “`tally`,” and “The preregistration”).

### Items 4 and 5 — Meaning of the outcomes

- **Item 4, supporting dimming.** `preregistrations/phase4/2026-12-23.md` (lines 75–78, linked from line 16) describes dimming by at least three errors at the predicted times as a nominal flag, not a calibrated probability. Scaling errors by out-of-transit scatter does not control variability in phase with the signal or an anomalous in-transit visit. One-visit support is reported separately and is not corroboration on its own.
- **Item 5, tension.** The same draft (lines 79–82) makes explicit that tension assumes the TESS depth is the depth Gaia should see and that sources within 42″ represent what the TESS aperture blends. Differences in band, blending, or transit shape can make a real transit shallower in Gaia. Tension neither rules out a transit nor counts as evidence against a candidate; failure to find a sufficiently bright neighbour does not exclude blending.

Both qualifications are also stated in `src/transitsieve/phase4/judge.py` (module docstring, lines 25–28).

### Item 6 — Separate table counts and reported statistics

`src/transitsieve/phase4/run.py` defines the two tables at line 42. For each group, `tally` (line 93) counts rows with a positive `known` count for `gaia_exoplanet_candidates` and for `vari_planetary_transit` independently. A row can contribute to both counts. This matches `preregistrations/phase4/2026-12-23.md` (lines 114–115).

`src/transitsieve/phase4/run.py` `compare` (lines 98–111) takes null supports and judged cases as `(k, n)` and sums candidate supports and judged cases as `(a, m)` over groups whose names start with `"candidate, "`. It reports a two-sided 95% Clopper–Pearson interval rounded to four decimal places, uses the observed null fraction `k/n <= 0.10` rather than the confidence bound for the usability rule, and tests for a higher support rate among candidates with `fisher_exact([[a, m-a], [k, n-k]], alternative="greater")`.

**Independent recomputation.** `script:sde690fb2` inverts the binomial tails by bisection, tests the threshold with integer arithmetic (`10*k <= n`), and sums the upper hypergeometric tail conditional on the margins. The outputs below agree with the formulas and guards in `compare` by inspection; the script does not invoke Python or SciPy.

| `(k, n, a, m)` | 95% interval | Support usable | One-sided Fisher \(p\) |
|---|---:|:---:|---:|
| `(0, 20, 4, 4)` | `[0, 0.1684]` | true | 0.000094109 |
| `(2, 20, 3, 4)` | `[0.0123, 0.3170]` | true | 0.018351214 |
| `(3, 20, 3, 4)` | `[0.0321, 0.3789]` | false | 0.035290796 |
| `(1, 10, 2, 4)` | `[0.0025, 0.4450]` | true | 0.175824176 |
| `(20, 20, 4, 4)` | `[0.8316, 1]` | false | 1 |
| `(0, 0, 2, 4)` | `[0, 1]` | null | null |
| `(1, 20, 0, 0)` | `[0.0013, 0.2487]` | true | null |

The 2/20 and 1/10 cases both pass at exactly 10%; 3/20 fails. With no judged nulls, the code reports `[0, 1]` and leaves usability unset; with either group empty it omits the Fisher result. The recomputed upper bounds of about 32% at 2/20 and 17% at 0/20 match the draft examples at lines 106–107.

### Draft against code — Changed lines only

M3 checked the draft hunks in `reviews/2026-12-23-phase4/run-1/changes.diff` (lines 1–96) against the pinned code. The outcome meanings and reported comparison are checked above; the remaining changes are:

- **Visit quality and coverage.** `preregistrations/phase4/2026-12-23.md` (lines 54–56) calls for finite positive flux and error. `src/transitsieve/phase4/dev.py` `gaia_case` (line 101) checks the combined error, not whether the measured error is positive; see the open item 2 in [The archive answers and the measurements](#the-archive-answers-and-the-measurements). The draft’s coverage wording (line 64) matches the missing-magnitude and unusable-photometry branches of `gaia_case`, with the non-blocking qualification that `"nan"` passes the magnitude check (lines 89–91; N2).
- **Run and restart.** The draft’s refusal on a changed case list, method, or preregistration (lines 90–91) matches `Phase4Opening` in `src/transitsieve/phase4/run.py` `run` (lines 147–148). Its archive-error wording (lines 96–97) matches the rejection paths in `src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` and `epoch_photometry`, subject to the pre-existing TAP-cache caveat under [The archive answers and the measurements](#the-archive-answers-and-the-measurements).
- **Reporting.** The changed reporting text in `preregistrations/phase4/2026-12-23.md` (lines 105–120) matches binary-over-TOI precedence in `src/transitsieve/phase4/run.py` `group` (lines 78–79) and null depth scatter over all measured null depths, including cases not sensitive enough, in `tally` (lines 88, 94). `run` writes the `tally` and `compare` outputs into `Phase4Result` (lines 198–202).

## Non-blocking findings

The following findings do not block the verdict. All code and test references are at `f374e9f884e1`. Items 4–6 have no additional findings; see [The draft and the reported statistics](#the-draft-and-the-reported-statistics) and `script:sa0414c02`.

| # | Where | Finding | Recommendation |
|---|---|---|---|
| N1 | `src/transitsieve/phase4/gaia_dr4.py` `Archive.epoch_photometry` (lines 99–108); `src/transitsieve/phase4/dev.py` `gaia_case` (lines 96–98) | The epoch header check covers only `g_flux`. If `g_flux_error` or `g_obs_time` is absent, `gaia_case` raises `KeyError` and the case is recorded as `error` rather than as a scientific outcome. | Check all three columns in `Archive.epoch_photometry` so the error identifies the malformed response. |
| N2 | `src/transitsieve/phase4/dev.py` `gaia_case` (lines 89–91) | A `phot_g_mean_mag` of `"nan"` passes the presence check and falls into the faintest error bin. | Require a finite G magnitude; otherwise return `no usable coverage`. |
| N3 | `tests/test_phase4_run.py` `test_a_failed_request_gives_no_result_and_a_rerun_completes_it` | The test checks completion and a single opening, but does not count calls to show that completed cases are skipped. Run 1 withdrew the restart item (`reviews/2026-12-23-phase4/run-1/result.md`, line 321). | On rerun, assert that the `gaia_case` stub is not called for cases that already have a `Phase4Row`. |

### Open decisions

| # | Decision and anchor | Recommendation |
|---|---|---|
| D1 | **How to close item 1.** `src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` (lines 87–97) and `Archive.epoch_photometry` (lines 99–108): the implementation choice is open, but preventing cached error bodies from closing cases is required. | Validate headers on both cache hits and fresh fetches, and test a pre-cached error body. If the owner instead chooses a clean-cache precondition, enforce it in code before archive work; draft wording alone is not sufficient. |
| D2 | **What F2 should review.** The current verdict applies to `f374e9f884e1`. | Pin F2 to the commit containing the fixes and check all outstanding blockers and their regression tests, including item 1’s cache handling. |
| D3 | **How to close the logging replacement.** `src/transitsieve/phase4/run.py` `quiet`: a parent logger’s level or filters do not reliably stop an explicitly configured child’s direct handler. | Prefer a scoped, namespace-specific guard before handler dispatch for `httpx`, `httpcore`, and their descendants, restored on exit. In `tests/test_phase4_run.py` `test_quiet_holds_for_a_logger_made_inside`, give the new child an explicit level and a direct recording handler; verify silence inside the context and delivery after exit. |

## Verdict

| Run 1 item | F1 status | Closing evidence or remaining blocker |
|---|---|---|
| 1: Archive error answers | **Open** | On a fresh fetch, `src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` (lines 87–97) and its six callers check the columns. `epoch_photometry` (lines 99–108), `renorm_table` (lines 110–126) and `_send` (lines 53–68) raise on an error answer. `src/transitsieve/phase4/dev.py` `run` records a raised error as `error`. The blocker is the cache path. `_cached` (lines 70–74) returns cached bytes without the header check, so a cached error body can still close a case as `unresolved` or `no usable coverage`. See [The archive answers and the measurements](#the-archive-answers-and-the-measurements). |
| 2: Unusable measurements | **Open** | `src/transitsieve/phase4/dev.py` `gaia_case` (line 101) tests the combined `err = hypot(e, add) > 0`, not the measured `e`. A row with `g_flux_error` ≤ 0 is therefore kept and classified. `src/transitsieve/phase4/judge.py` `visit_ok` (lines 55–61) is correct. |
| 3: Restart | Withdrawn by Run 1 | `reviews/2026-12-23-phase4/run-1/result.md`, line 321. No change is required. N3 records a test gap that is not blocking. |
| 3 replacement: Archive logging | **Open** | `src/transitsieve/phase4/run.py` `quiet` lets a direct handler on a descendant logger created during the request receive a record. `tests/test_phase4_run.py` `test_quiet_holds_for_a_logger_made_inside` does not test that case. See [The logging and the restart](#the-logging-and-the-restart). |
| 4: Meaning of supporting dimming | Closed | `preregistrations/phase4/2026-12-23.md` "What the outcomes mean" (lines 75–78) and the module docstring of `src/transitsieve/phase4/judge.py` (lines 25–28). |
| 5: Meaning of tension | Closed | `preregistrations/phase4/2026-12-23.md` "What the outcomes mean" (lines 79–82) and the module docstring of `src/transitsieve/phase4/judge.py` (lines 25–28). |
| 6: Separate Gaia table counts and reported statistics | Closed | `src/transitsieve/phase4/run.py` `tally` (line 93, per `TABLES`) and `compare` (lines 98–111). `script:sa0414c02` recomputed the Clopper–Pearson interval, the 10 % rule (including `k/n == 0.10`) and the one-sided Fisher test. See [The draft and the reported statistics](#the-draft-and-the-reported-statistics). |

### Required changes before signing or starting the sealed run

1. **`src/transitsieve/phase4/gaia_dr4.py` `Archive.adql` (lines 87–97) and `Archive.epoch_photometry` (lines 99–108).** Run the header check on cache reads as well as on fetch. Follow the pattern of `renorm_table`'s `pinned(self._cached(...))`. With this change, an error body cached under `7c99eaeaee24` raises instead of closing a case. It also settles D1, which this change supersedes.
2. **`tests/test_phase4_judge.py`.** Add a test that pre-writes an error body (`<VOTABLE/>`, plain error text, empty) into the cache for a `resolve` query. Assert that it raises `ValueError` and that the cached body does not yield `unresolved`. Also cover `epoch_photometry` the same way.
3. **`src/transitsieve/phase4/dev.py` `gaia_case`, line 101.** Add `math.isfinite(e) and e > 0` to the keep condition. The code then matches the draft's "finite positive error" (`preregistrations/phase4/2026-12-23.md`, lines 54–56) and `reviews/2026-12-23-phase4/notes.md`.
4. **`tests/test_phase4_judge.py` `test_unusable_measurements_are_dropped_and_never_raise`.** Add rows with `g_flux_error` set to `-1` and to `0`. Assert that `kept_visits` excludes both.
5. **`src/transitsieve/phase4/run.py` `quiet`.** Suppress `httpx` and `httpcore` records before any direct or ancestor handler can receive them. This must include descendants created during the request (see D3).
6. **`tests/test_phase4_run.py` `test_quiet_holds_for_a_logger_made_inside`.** Attach a recording handler directly to a new child that has an explicit `DEBUG` level. Assert that the handler receives nothing inside `quiet` and receives a record after exit.

Consistency fixes for this document, made along with the verdict:
- D1 is resolved by required change 1 and should be dropped from Open decisions.
- N4 should be removed, because section 1 describes that test's assertions.
- The Non-blocking intro should cite `script:sa0414c02`.

The next follow-up (F2) reviews only these six changes at their new commit (D2).

**REQUIRED CHANGES — `f374e9f884e1`.**

