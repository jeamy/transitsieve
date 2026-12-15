# This is the second follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned

## Scope and commit

This is the second follow-up review before freeze of `transitsieve` method `kepler-5`, defined in `config/method-kepler-5.toml`, at the pinned commit `f81893def229` of `github.com/jeamy/transitsieve`. Repository evidence inspected for this follow-up is from that pinned tree. Carried-over findings and their code locations are attributed to the previous review, not presented as independently rechecked here.

### Narrow scope

The previous review at `53d0bbd1d767` left three required changes open, as recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md` (Verdict) and `reviews/2026-12-14-kepler-5-followup/record/notes.md`:

1. Verify the clean-tree CUDA test log for `53d0bbd1d767` (item 9 and item 12’s dependency on it). See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
2. Compare the SHA-256 hashes of `scripts/build-cuda.sh` and `uv.lock` with `provenance/phase1-sealed-kepler-5.md` (item 10), as part of the four-file hash check and review of the recorded kernel comparison. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
3. Determine separately whether items 11 and 12 record any blocking finding to carry forward. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).

To assess whether the earlier evidence applies at the new pin, the review also checks the specified build and evaluator inputs and distinguishes those checks from direct verification of the full intervening commit range. See [Nothing in the build changed](#nothing-in-the-build-changed).

### Left out of this review

- Items 1–8 and 11 remain closed unless the code they rest on changed after `53d0bbd1d767`. The prior disposition is recorded in `reviews/2026-12-14-kepler-5-followup/record/notes.md`; checking item 11 for a carryover blocker does not reopen it.
- The previous review’s non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are carried forward without re-adjudication. See [Non-blocking findings](#non-blocking-findings).
- Sealed Phase 1 labels are outside the evidence reviewed. This review does not run `transitsieve evaluate --open` or write a `ReviewAssent` record.

## Required change 1: the clean CUDA log

**Status: Resolved.**

The previous review's required change 1 (no CUDA test log at `53d0bbd1d767` from a clean tree, covering item 9 and item 12's dependency on it) is resolved by `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`.

### Clean worktree and execution context

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 7–23) records that the suite was run in a detached clean worktree at `53d0bbd` (`/media/data/programming/transitsieve-clean-53d0bbd`) with its own `.venv` from the committed `uv.lock` (`uv sync --frozen --offline --link-mode=copy`) and its own `bls.so` built from the committed `src/transitsieve/analysis/bls.cu` (`CUDA_ARCH=sm_75 bash scripts/build-cuda.sh`). None of the untracked files from the main checkout (the three untracked analysis/profiling modules and hardware config noted in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`) were present, `git status --porcelain --ignored` was empty, and `git status --porcelain` was empty both before and after the test run. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 80–84) also notes that `cache/` was not in the worktree and no sealed labels were read.

### Verification of the clean CUDA test log

Inspection of `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt` confirms every requirement from the brief:

- **Pinned commit and clean status in header (lines 1–6):** The header names the full commit `53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833` (matching `53d0bbd1d767`), the worktree path, the CUDA-enabled pytest command with `-v -rs`, and an empty `git status --porcelain` output immediately preceding the `bls.so` hash:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: commit 53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833
> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: command: TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run --frozen --offline pytest -v -rs
> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: git status --porcelain (empty = clean):
> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: bls.so sha256 fdd77ccd7da6a755534e055a90cbc52dc18d5b876bf145ec5e720f33660c3f47

- **Golden tests for `kepler-1` through `kepler-5` (lines 17–26):** All 10 golden tests in `tests/test_analysis.py`—both `test_golden_finds_the_three_injected_transits[kepler-1]` through `[kepler-5]` and `test_golden_output_is_frozen[kepler-1]` through `[kepler-5]`—ran and reported `PASSED`.
- **CUDA checks (lines 71–75):** All 5 CUDA tests in `tests/test_cuda.py` ran and reported `PASSED`:
  - `tests/test_cuda.py::test_spectrum[likelihood-True]`
  - `tests/test_cuda.py::test_spectrum[snr-False]`
  - `tests/test_cuda.py::test_ties_keep_first_duration_and_phase`
  - `tests/test_cuda.py::test_masked_passes_on_kepler_fixture[kepler-5]`
  - `tests/test_cuda.py::test_masked_passes_on_kepler_fixture[kepler-6]`
- **Complete pass, nothing skipped, exit 0 (lines 15, 172–173):** Pytest collected 154 items (`collecting ... collected 154 items`) with `-rs` enabled to report skip reasons, reported zero skips, and finished with 154 passed and exit status 0:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: ======================= 154 passed in 397.03s (0:06:37) ========================
> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`: exit 0

## Required change 2: the hashes and the kernel

**Status: Resolved.** The previous review's item 10 left two SHA-256 comparisons open: `scripts/build-cuda.sh` and `uv.lock` against `provenance/phase1-sealed-kepler-5.md`. Both match. The method configuration and the CUDA source match as well.

### Recomputed SHA-256 hashes at `f81893def229`

The single recomputation run, `script:s547a5332`, returned the values below. Each value matches two records:

- the corresponding entry in `provenance/phase1-sealed-kepler-5.md` (lines 37–43);
- the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45).

| File | Recomputed SHA-256 (matches both records) |
|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

### Method limit

The sandbox returns each repository file as text rather than raw Git blob bytes, so `script:s547a5332` computed all four full SHA-256 hashes and the 12-digit evaluator digest (`3b2e054370fe`, see [Nothing in the build changed](#nothing-in-the-build-changed)) from UTF-8-encoded repository text. Raw Git blob bytes were not independently inspected. Because all four full SHA-256 values and the expected 12-digit evaluator digest match their recorded values, no encoding mismatch occurred and no open decision is needed on this point.

### Recorded kernel comparison

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 57–78) compares the library rebuilt in the clean checkout with the library used for the sealed analysis:

- **Whole-library hashes:** they differ. This agrees with the lack of byte-for-byte reproducibility documented in `provenance/phase1-sealed-kepler-5.md` (lines 45–61).
- **Filtered `cuobjdump` output:** after the documented filters were applied, the two libraries matched line for line, with 2,517 lines of SASS and 1,006 lines of PTX.

This is a reported comparison of the two library artifacts. It is not an independent observation of which instructions ran during the sealed analysis. `script:s547a5332` independently recomputed the four repository-file hashes above but did not repeat the binary comparison. The brief asks only that this comparison be read, so no finding is raised.

## Required change 3: findings of items 11 and 12

**Status: Resolved (falls away).**

The previous review's required change 3 (`reviews/2026-12-14-kepler-5-followup/record/result.md`, lines 923–928) was a placeholder written before the item 11 and item 12 sections were completed. It asked for any blocking findings recorded in those two sections to be carried over into the required-changes list, and stated that if they record none, the entry is deleted:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`:    - **If they record none:** this entry is deleted.

Tracking items 11 and 12 separately confirms that neither section records an independent blocking finding, and item 12's sole dependency on the clean CUDA log is resolved under [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).

### Item 11: the analysis worker

- **Independent blocking findings:** None.
- **Evidence:** In `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 676–680), item 11 is marked **resolved** with no blocking defect:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: | 11 | **resolved** | All nine files read in full by their assigned reader and by M1. All listed config keys checked. No blocking defect. Non-blocking N11-a to N11-e. |

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (line 38) confirms the same result: all nine analysis files were read in full with no blocking defect, leaving only the non-blocking findings `N11-a` to `N11-e` (carried over in [Non-blocking findings](#non-blocking-findings)).

### Item 12: reproducibility

- **Independent blocking findings:** None.
- **Evidence:** In `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 692–699), three of item 12's four parts are marked **resolved**:
  - **12 (a):** `tests/test_analysis.py` (`GOLDEN_METHODS`) covers `kepler-5`;
  - **12 (b):** `tests/fixtures/golden-expected-kepler-5.json` exists and is consistent with the threshold change from `kepler-4`;
  - **12 (d):** config and rollback SHA-256 hashes are recorded (`config/method-kepler-0.toml` through `config/method-kepler-6.toml`).

  The only finding recorded in the item 12 section is the non-blocking finding `N12-a` (`reviews/2026-12-14-kepler-5-followup/record/result.md`, lines 731–734), carried over in [Non-blocking findings](#non-blocking-findings).

- **Dependency on the clean CUDA log (part 12 (c)):** Item 12 was marked **not resolved** solely because part 12 (c)—passing the golden tests against the fixtures at the pinned commit—lacked a clean-tree log at `53d0bbd1d767` (the prior log ran at `edef683…` with three untracked modules). `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 755) explicitly records that item 12 adds no separate required change beyond item 9 (b):

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: So these passes are not evidence for `53d0bbd1d767`. No further required change is added here. The single required change of 9 (b), a clean CUDA run of the whole suite at the pinned commit, also resolves 12 (c). The verdict should state this once.

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 40, 43–44) confirms that item 12 depends only on item 9 and that required change 3 needs nothing done. Because the clean CUDA test log at `53d0bbd1d767` passes all golden tests for `kepler-1` through `kepler-5` with 154 passed, 0 skipped, and exit 0 ([Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log)), part 12 (c) is resolved and required change 3 falls away.

## Nothing in the build changed

### Build and evaluator inputs at the pin

The filename convention was checked against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57) before the recomputation. The function takes the files in sorted path order. For each file it feeds SHA-256 three things in turn:

- the file's UTF-8 basename, not its repository-relative path;
- one NUL byte;
- the file's bytes.

It returns the first 12 hexadecimal digits. The exact ordered inputs to `script:s547a5332` were:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

At `f81893def229`, `script:s547a5332` returned `3b2e054370fe`. This matches the value fixed in "The frozen method" in `preregistrations/phase1/2026-12-14.md`.

The same run recomputed the hashes of these four files:

- `config/method-kepler-5.toml`
- `src/transitsieve/analysis/bls.cu`
- `scripts/build-cuda.sh`
- `uv.lock`

All four match two records:

- `provenance/phase1-sealed-kepler-5.md`;
- the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45).

The hash of the method configuration also matches the preregistration. The full values and the run's text-to-bytes limitation are recorded in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

### Limits of the commit-range evidence

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that the commits in `53d0bbd1d767..f81893def229` touch only `reviews/`. The repository interface exposes the pinned tree but not the intervening history. This review has therefore not independently verified that report.

The matching hashes and evaluator digest verify every build, dependency, method and evaluator input that the brief names. They do not show whether any other path outside `reviews/` changed. This gap does not withhold assent, because the brief defines "nothing in the build changed" through exactly these hashes and this digest.

The gap is recorded as decision OD1 in the "Open decisions" part of this document, with a recommendation. The operator check required before opening is stated under [Verdict](#verdict).

## Non-blocking findings

### Carried-over non-blocking findings

As the brief specifies, the previous review's non-blocking findings stay as they are and do not withhold assent. Their source is `reviews/2026-12-14-kepler-5-followup/record/result.md` and `reviews/2026-12-14-kepler-5-followup/record/notes.md`. This review has not re-adjudicated them, but has confirmed each cited symbol location at the pinned commit `f81893def229`. This narrow follow-up identified no new non-blocking findings.

| ID | Location (confirmed at `f81893def229`) | Summary | Source in previous review |
|---|---|---|---|
| `N4-a` | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | No dedicated command or test re-derives the summary from `EvaluationRow` records after opening. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 333, 804) |
| `N11-a` | `src/transitsieve/analysis/read.py`, `COLUMNS` (line 21) | The flux error is always read from `PDCSAP_FLUX_ERR`, whatever `read.flux` says. This agrees with `kepler-5`'s `PDCSAP_FLUX`. It would mismatch if a future method set `flux = "SAP_FLUX"`. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 543) |
| `N11-b` | `src/transitsieve/analysis/prep.py`, `clip_upward` (line 34) | The running-median width `window_cadences=25` is a code constant. It is not a `[preprocess]` key in the method TOML. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 561) |
| `N11-c` | `src/transitsieve/analysis/variability.py`, `remove` (line 52) | The box model is charged a fixed `2 * 3` parameters. The per-quarter sine is charged `2 * 2n` per quarter. The docstring does not state that this asymmetry is deliberate. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 581) |
| `N11-d` | `src/transitsieve/analysis/bls.cu`, `fit_periods` (line 42; `fits[64]` at line 109) | `fits[lane]` and `orders[lane]` assume `blockDim.x <= 64`. Only the single launch site enforces this; no shared `constexpr` does. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 618) |
| `N11-e` | `src/transitsieve/analysis/search.py`, `merge_aliases` (line 213) | When a weaker candidate `c` is folded into its host, only `c`'s own period, epoch and SDE are appended. Repeats already recorded in `c.aliases` are dropped. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 670) |
| `N12-a` | `tests/test_analysis.py`, `test_golden_output_is_frozen` (line 75) | No golden test separates `kepler-5` from `kepler-4`. A regression in `sde_threshold` between 9.5 and 10 would still pass the golden set. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 737–740) |

## Open decisions

The pointer to decision **OD1** in [Nothing in the build changed](#nothing-in-the-build-changed) leads here. This is the review's only open decision. It does not withhold assent.

**OD1. Direct verification of the reviews-only commit range (`53d0bbd1d767`..`f81893def229`).**

- **Context:**
  - The repository interface in this room exposes only the tree at `f81893def229`. It offers no commit log and no diff against `53d0bbd1d767`.
  - `reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that the later commits touch only `reviews/`.
  - `script:s547a5332` confirms that the four build and method file hashes and the evaluator digest `3b2e054370fe` match their recorded values.
  - Those matches cover only the inputs the brief names. They do not show that no other path outside `reviews/` changed.
- **Options:**
  - **(a) Accept as non-blocking:** Rely on the exact matches from `script:s547a5332` for every build, dependency, method and evaluator input the brief names.
  - **(b) Withhold assent:** Require a committed listing of `git diff --name-only 53d0bbd1d767..f81893def229` before assent.
- **Recommendation: choose (a).**
  - The brief defines "nothing in the build changed" through exactly these hashes and this digest, and all of them match.
  - As a sanity check, the operator should run `git diff --name-only 53d0bbd1d767..f81893def229` locally before invoking `transitsieve evaluate --open`.
  - The operator should stop if any path outside `reviews/` appears.
- **Excluded claim:** An earlier draft also cited a runtime guard, `build_differs` in `src/transitsieve/evaluate/run.py`. Nobody at the table confirmed reading that function at the pin (#cfdb). Under criterion 7, this review makes no claim about it.

## Verdict

**ASSENT** for commit `f81893def229`.

All three required changes left open by the previous review at `53d0bbd1d767` are resolved. The build-unchanged checks the brief names pass at `f81893def229`.

- **Required change 1: resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt` and `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` record a clean-tree CUDA run at `53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833`. The log shows:
  - an empty `git status --porcelain`;
  - the golden tests of `kepler-1` to `kepler-5` and the checks in `tests/test_cuda.py`;
  - 0 skipped;
  - `154 passed` and `exit 0`.

  See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2: resolved.** `script:s547a5332` recomputed the SHA-256 hashes of four files at `f81893def229`:
  - `config/method-kepler-5.toml`
  - `src/transitsieve/analysis/bls.cu`
  - `scripts/build-cuda.sh`
  - `uv.lock`

  All four match `provenance/phase1-sealed-kepler-5.md`. The kernel comparison in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` was read, as the brief asks. It reports identical filtered SASS and PTX. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3: resolved (falls away).** The item 11 section of `reviews/2026-12-14-kepler-5-followup/record/result.md` records no blocking finding. The item 12 section records none either, beyond its dependency on the clean log, which required change 1 resolves. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Build-unchanged check: satisfied under the brief's test.** `script:s547a5332` recomputed the evaluator digest over `src/transitsieve/evaluate/*.py` as `3b2e054370fe`. This matches `preregistrations/phase1/2026-12-14.md`, and the four hashes above also match. Direct verification of the commit range `53d0bbd1d767..f81893def229` is open decision OD1 in the "Open decisions" part of this document. This verdict adopts its recommendation (a) and accepts the brief's hash-and-digest check as sufficient. The `git diff --name-only` run that OD1 suggests is an operator sanity check. It is not a condition of this assent.

The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are listed in [Non-blocking findings](#non-blocking-findings). They do not withhold assent.

With this **ASSENT** for `f81893def229`, kepler-5's sealed Phase 1 split may be opened once by `transitsieve evaluate --open`.

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-15 from the entries of the run. No model wrote this appendix.

### Brief

> This is the second follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned in this room. It is narrow: it decides only the required changes left open by the previous review.
>
> **The previous review.** It ran at `53d0bbd1d767`. Its record is in `reviews/2026-12-14-kepler-5-followup/record/`: read `result.md`, section "Verdict", and `notes.md`. It ended with REQUIRED CHANGES:
>
> 1. no CUDA test log at the pinned commit from a clean tree (item 9, and item 12 through it);
> 2. the hashes of `scripts/build-cuda.sh` and `uv.lock` not yet compared with `provenance/phase1-sealed-kepler-5.md` (item 10);
> 3. carrying over the blocking findings of its item 11 and item 12 sections.
>
> It found items 1 to 8 and 11 resolved, and no code defect. This review does not reopen them, unless the code they rest on changed after `53d0bbd1d767`.
>
> If all three are resolved, the verdict is ASSENT for the pinned commit, and kepler-5's sealed Phase 1 split may then be opened once by `transitsieve evaluate --open`.
>
> **Required change 1 (the clean log).** Read:
> - `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`;
> - `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`.
>
> Check that the log's header names `53d0bbd1d767` and an empty `git status --porcelain`, and that it ends with 154 passed and exit 0. Check that it holds the golden tests of kepler-1 to kepler-5 and the CUDA checks, and that nothing is skipped.
>
> **Required change 2 (the hashes).** Recompute the SHA-256 at the pinned commit of these files:
> - `config/method-kepler-5.toml`;
> - `src/transitsieve/analysis/bls.cu`;
> - `scripts/build-cuda.sh`;
> - `uv.lock`.
>
> Compare them with `provenance/phase1-sealed-kepler-5.md`. Read the kernel comparison in `clean-checkout.md`.
>
> **Required change 3.** State whether the previous review's item 11 and item 12 sections record a blocking finding. If they record none, the entry falls away.
>
> **Nothing in the build changed.** The commits after `53d0bbd1d767` add files under `reviews/` only. Show this at the pinned commit: recompute the evaluator digest, which is the first 12 hex digits of SHA-256 over each `src/transitsieve/evaluate/*.py`, in sorted order, each as name + NUL + bytes. It must be `3b2e054370fe`, the value `preregistrations/phase1/2026-12-14.md` fixes. Also compare the hashes of required change 2 with the provenance note.
>
> **What the result is.** A review document that ends with one of:
> - **ASSENT**, naming the pinned commit;
> - **REQUIRED CHANGES**, each concrete, with file and reason.
>
> **What the room never sees.** Sealed labels. A finding that does not block is listed apart and does not withhold assent. The non-blocking findings of the previous review (N4-a, N11-a to N11-e, N12-a) stay as they are.

Criteria the document was held against:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Each of the previous review's required changes 1 to 3 is named, with resolved or not resolved and the evidence for it
5. Every hash and the evaluator digest is recomputed at the pinned commit by a script whose result is cited
6. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
7. No claim about a file without having read it in the repository
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

### Sources

- Repository `github.com/jeamy/transitsieve` at commit `f81893def229049590c9315ec38c0f8bd056fd4f` (f81893def229049590c9315ec38c0f8bd056fd4f), 127 files, read-only

### Models

- M1: google/gemini-4-neon
- M2: openai/gpt-6.2-sol
- M3: anthropic/claude-opus-5-5

### Result

Table A, version 33: accepted by a majority of the models: M1, M3 (2 of 3) in round 1.

Way of working: table A: the models take turns.

Both tables worked on the brief at the same time.
The base of the result is the document of table A: 3 of 3 models preferred it in the blind comparison.
Joint final round: 1 of 3 points of the other document taken over; its ballot passed, so its version is the result.

- Table A: 2 rounds, 841538 tokens, $3.7268, did not agree
- Table B: 3 rounds, 521682 tokens, $2.5771, did not agree

- M3 (anthropic/claude-opus-5-5), 1: Both answer the brief and name what they leave out. X keeps a single scope list and a single verdict path. Its "Before opening" operator check makes the ASSENT something an operator can act on.
- M3 (anthropic/claude-opus-5-5), 2: Both cite files with line ranges. X gives line ranges more consistently, for example clean-checkout.md lines 7–23 and the result.md line numbers. Y often cites by section name only.
- M2 (openai/gpt-6.2-sol), 1: It stays within the narrow review scope and gives the operator a concrete stop rule before opening the split. X makes the same history check optional even though it identifies why the missing evidence matters.
- M2 (openai/gpt-6.2-sol), 3: OD1 is separately labeled, presents both options, and recommends an action. Its wording should distinguish the release gate from the review verdict: the history check is non-blocking for assent but mandatory before opening.
- M1 (google/gemini-4-neon), 2: Both cite repository files and script runs thoroughly, but X keeps its sourcing cleaner; Y leaks internal table process ("M1's run", "M2 holds this position", "Two of three reviewers agreed to this in `#090f`") into the document as sources.
- M1 (google/gemini-4-neon), 3: X gives open decisions their own top-level section (`## Open decisions`) with context, options, and a clear recommendation, whereas Y buries its open decision as a subsection inside `## Nothing in the build changed`.

### Sections taken over from the other table

- "Verdict": from table B, version 14, section "Verdict"

### Decisions of the table

- One model runs a single script for all four hashes plus the digest, so we spend only one cited run. Each model checks the result independently by reading the inputs. (agreed: M3, M2, M1; of 3)
- The outline follows the brief's order: RC1, RC2, RC3, unchanged build, non-blocking findings, open decisions, verdict. (agreed: M3, M2, M1; of 3)
- Track items 11 and 12 separately under required change 3, distinguishing any independent blocker from item 12’s dependency on the clean log. (agreed: M2, M1, M3; of 3)
- Verify the evaluator’s filename convention before running the digest script, and record the convention and exact input list with the result. (agreed: M2, M1, M3; of 3)
- take over "The kernel comparison" into "Required change 2: the hashes and the kernel": Adopt its distinction between the reported binary comparison and the independent source-file hash run, without importing its separate script citations or adding a new finding for a comparison the brief only asks us to read. (agreed: M2, M3, M1; of 3)
- Take over from the other document, section "Verdict", into the section "Verdict": Keeps the Verdict a clean, unconditional **ASSENT** without adding a pre-opening gate that voids assent (agreed: M1, M3; against: M2; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 2.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 18 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 1 | 18 | M1 (google/gemini-4-neon) | approve | yes |
| 1 | 18 | M2 (openai/gpt-6.2-sol) | reject | no |
| 2 | 32 | M3 (anthropic/claude-opus-5-5) | approve | yes |
| 2 | 32 | M1 (google/gemini-4-neon) | approve | yes |
| 2 | 32 | M2 (openai/gpt-6.2-sol) | reject | no |
| 1 | 33 | M3 (anthropic/claude-opus-5-5) | approve | yes |
| 1 | 33 | M1 (google/gemini-4-neon) | approve | yes |
| 1 | 33 | M2 (openai/gpt-6.2-sol) | reject | no |

### Objections still standing

- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): The heading asserts more than the selected-input checks establish, and the section sends readers to the wrong heading for the unresolved history question. Fix asked for: Retitle the section to reflect verified inputs, cite `record/notes.md` for the reported reviews-only history, and link directly to Open decisions for the limitation.
- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): The selected-input checks do not exclude changes to other build or test files. The proposed endpoint diff would check net tree changes, not the stronger claim about each intervening commit. Fix asked for: Cite a complete per-commit changed-path listing for the range and verify that it is confined to `reviews/`. If that evidence is unavailable, state the gap as a required change under `reviews/` rather than authorizing opening.
- M2 (openai/gpt-6.2-sol) on "Required change 2: the hashes and the kernel" (open): The text treats matching hashes as proof that the sandbox reproduced raw Git bytes, then extends that claim to a truncated evaluator digest. Fix asked for: Report the four full SHA-256 matches and the expected 12-digit evaluator digest match as computed from UTF-8-encoded repository text; state that raw Git blob bytes were not independently inspected.
- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): The cited hashes and digest verify selected inputs, but the section heading claims the whole build was unchanged. The prior notes report reviews-only history; they do not independently establish that the earlier CUDA log applies to the pin. Fix asked for: Retitle the section “Build and evaluator inputs at the pin,” update its links, and state that the full-range check remains unverified. Distinguish an endpoint comparison from a per-commit check: an endpoint diff cannot detect changes later reverted.
- M2 (openai/gpt-6.2-sol) on "Verdict" (open): The review delegates a check it treats as necessary for opening, yet issues ASSENT now. Fix asked for: If the check is necessary, issue REQUIRED CHANGES and request a per-commit changed-path listing for the range as a review evidence file. If the brief’s named checks suffice, issue ASSENT without making the history check a prerequisite.
- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): The scope of the heading and verdict exceeds the evidence, and the proposed endpoint diff would not detect a change reverted within the range. Fix asked for: Limit the verified conclusion to the named inputs, attribute the reviews-only report to the prior notes, and use a per-commit changed-path listing if verifying the stronger claim.
- M2 (openai/gpt-6.2-sol) on "Required change 2: the hashes and the kernel" (open): The method caveat turns matching outputs into a categorical statement about encoding despite the lack of raw-blob inspection. Fix asked for: Say that hashing the UTF-8 repository text reproduced all expected values and that raw Git blob bytes were not independently inspected.
- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): The heading presents a whole-build conclusion where the evidence establishes matches for named inputs and separately attributes the reviews-only history to the prior notes. Fix asked for: Rename the section “Build inputs and commit-range evidence,” update its inbound links, and preserve the distinction between recomputed matches and reported history.
- M2 (openai/gpt-6.2-sol) on "Required change 2: the hashes and the kernel" (open): The script result supports agreement with the recorded values, not the categorical claim that the sandbox reproduced raw Git bytes. Fix asked for: Say that all computed values match their records and that raw Git blob bytes were not independently checked.
- M2 (openai/gpt-6.2-sol) on "Nothing in the build changed" (open): This section calls the operator check required while the Verdict says it is not a condition of assent. OD1’s stop instruction reinforces the contradiction. Fix asked for: Remove the sentence pointing to a required check under Verdict and make any remaining OD1 sanity check explicitly optional, without a stop instruction. Keep the unconditional Verdict.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- https://github.com/jeamy/transitsieve at f81893def229 (proposed, not decided): cited in "Scope and commit", "Required change 1: the clean CUDA log", "Required change 2: the hashes and the kernel", "Required change 3: findings of items 11 and 12", "Nothing in the build changed", "Non-blocking findings", "Verdict"

### Cost

The two tables together: 1363220 tokens, $6.3039 (the comparison and the final round come on top).
The last run on this task used 1486676 tokens, $6.8751 in all.
