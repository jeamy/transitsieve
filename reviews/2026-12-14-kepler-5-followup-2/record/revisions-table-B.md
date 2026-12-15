# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-15 17:14:07 CET · M1 (google/gemini-4-neon) · changed: Scope and commit, Required change 1: the clean CUDA log, Required change 2: the hashes and the kernel, Required change 3: findings of items 11 and 12, Nothing in the build changed, Non-blocking findings, Verdict

### Scope and commit (rev. 1, M1 (google/gemini-4-neon))

State that this is the narrow second follow-up freeze review of `kepler-5` at pinned commit `f81893def229`, deciding only the three required changes left open by the `53d0bbd1d767` review (`reviews/2026-12-14-kepler-5-followup/record/result.md` and `notes.md`). Explicitly name what is left out: prev

### Required change 1: the clean CUDA log (rev. 1, M1 (google/gemini-4-neon))

Record the disposition (resolved or not resolved) of Required Change 1 by citing `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`. Verify whether the log header names t

### Required change 2: the hashes and the kernel (rev. 1, M1 (google/gemini-4-neon))

Record the disposition (resolved or not resolved) of Required Change 2 by citing a single `script:<id>` run at `f81893def229` that recomputes the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`, and comparing each against `p

### Required change 3: findings of items 11 and 12 (rev. 1, M1 (google/gemini-4-neon))

Record the disposition (resolved or not resolved) of Required Change 3 by citing the item 11 and item 12 sections of `reviews/2026-12-14-kepler-5-followup/record/result.md` and `notes.md`. State whether either section records any blocking finding beyond the clean CUDA log already tracked under Requi

### Nothing in the build changed (rev. 1, M1 (google/gemini-4-neon))

Cite the `script:<id>` recomputation at `f81893def229` of the evaluator digest over sorted `src/transitsieve/evaluate/*.py` files (`3b2e054370fe` against `preregistrations/phase1/2026-12-14.md`) alongside the four provenance hashes. Address the `reviews/`-only change claim separately as a named limi

### Non-blocking findings (rev. 1, M1 (google/gemini-4-neon))

Preserve the carried-over non-blocking findings from the previous review (`N4-a`, `N11-a` to `N11-e`, and `N12-a`) with their repository file and line/function citations from `reviews/2026-12-14-kepler-5-followup/record/result.md` and `notes.md`. State explicitly that these findings do not withhold

### Verdict (rev. 1, M1 (google/gemini-4-neon))

State a single binary verdict—either **ASSENT** naming pinned commit `f81893def229` (authorizing one-time opening of `kepler-5`'s sealed Phase 1 split via `transitsieve evaluate --open`) or **REQUIRED CHANGES** listing each concrete unresolved item with its file and reason—based strictly on the veri

## Version 2

2026-12-15 17:14:28 CET · M2 (openai/gpt-6.2-sol) · changed: Required change 1: the clean CUDA log

### Required change 1: the clean CUDA log (rev. 2, M2 (openai/gpt-6.2-sol))

**Resolved — the clean CUDA log meets the evidence requirements for items 9 and 12c.**

- **Commit and clean checkout.** `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt` (lines 1–7) names the full tested commit, `53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833`, and records no output under `git status --porcelain`. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (“The checkout”) corroborates that porcelain status was empty before and after the tests and that the CUDA library was built in the detached worktree.
- **Golden and CUDA coverage.** The same log shows both `test_golden_finds_the_three_injected_transits` and `test_golden_output_is_frozen` passing for every version from kepler-1 through kepler-5. Its `tests/test_cuda.py` entries show both spectrum cases, the tie-breaking check, and the masked-pass checks for kepler-5 and kepler-6 passing. The logged command sets `TRANSITSIEVE_TEST_CUDA=1`.
- **Outcome.** The log reports 154 collected tests and ends with `154 passed in 397.03s` and `exit 0`: all collected tests passed, with none skipped.

The log establishes the result at `53d0bbd1d767`, not a rerun at `f81893def229`. Whether the intervening commits changed only `reviews/` is addressed separately in [Nothing in the build changed](#nothing-in-the-build-changed).

## Version 3

2026-12-15 17:14:55 CET · M2 (openai/gpt-6.2-sol) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 2, M2 (openai/gpt-6.2-sol))

At `f81893def229`, `script:s6bce57ea` recomputed the evaluator digest by hashing the sorted `src/transitsieve/evaluate/*.py` files, feeding each filename, a NUL byte, and the file bytes into SHA-256. The first 12 hex digits are `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md`. The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`; all four match `provenance/phase1-sealed-kepler-5.md`. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

### Open decision: `reviews/`-only history

**Not verified.** As recorded in discussion `#0cfb`, Git history was unavailable and no complete changed-path record was cited for the commits after `53d0bbd1d767` through `f81893def229`. The matching hashes and evaluator digest verify the selected inputs at the pin; they do not establish that other build or test files were untouched.

**Recommendation:** Obtain a per-commit changed-path listing for `53d0bbd1d767..f81893def229` and verify that every changed path is under `reviews/` before carrying the earlier CUDA result forward to the pin.

## Version 4

2026-12-15 17:15:16 CET · M1 (google/gemini-4-neon) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (google/gemini-4-neon))

This document is the narrow second follow-up code review before freeze of the `transitsieve` method version `kepler-5` (defined by `config/method-kepler-5.toml`) at the pinned commit `f81893def229` of `github.com/jeamy/transitsieve`.

### Scope

The previous follow-up review ran at commit `53d0bbd1d767` (`53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833`). Its record in `reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Verdict") and `reviews/2026-12-14-kepler-5-followup/record/notes.md` ended with **REQUIRED CHANGES**, leaving three items open:

1. **Clean CUDA test log** — no CUDA test log at `53d0bbd1d767` from a clean tree (item 9, and item 12 through it), addressed in [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
2. **Provenance hashes** — the SHA-256 hashes of `scripts/build-cuda.sh` and `uv.lock` not yet compared with `provenance/phase1-sealed-kepler-5.md` (item 10), addressed together with `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, and the kernel comparison in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
3. **Carried-over findings of items 11 and 12** — carrying over any blocking findings recorded in the item 11 and item 12 sections of the previous review, addressed in [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).

Because the pinned commit `f81893def229` is later than the tested commit `53d0bbd1d767`, this review also checks whether the build and evaluator remained unchanged at `f81893def229` (recomputing the evaluator digest over `src/transitsieve/evaluate/*.py` against `preregistrations/phase1/2026-12-14.md` and comparing the four provenance hashes), addressed in [Nothing in the build changed](#nothing-in-the-build-changed).

If all three required changes are resolved and the build-unchanged check is satisfied, the verdict is **ASSENT** for `f81893def229`, after which `kepler-5`'s sealed Phase 1 split may be opened once via `transitsieve evaluate --open`. Otherwise, the verdict is **REQUIRED CHANGES**.

### What is left out

- **Previously resolved items (items 1 to 8 and 11).** `reviews/2026-12-14-kepler-5-followup/record/notes.md` records items 1 to 8 and 11 as resolved with no confirmed code defect. This review does not reopen them unless the code they rest on changed after `53d0bbd1d767`.
- **Non-blocking findings.** The non-blocking findings carried over from the previous review (`N4-a`, `N11-a` to `N11-e`, and `N12-a`) are preserved as recorded and listed apart in [Non-blocking findings](#non-blocking-findings); they are not re-adjudicated here and do not withhold assent.
- **Sealed labels and post-review actions.** This room never sees sealed Phase 1 labels. Running `transitsieve evaluate --open` and writing the `ReviewAssent` record are steps outside this review and occur only after an **ASSENT** verdict.
- **Direct git history inspection.** The review environment has access to the repository tree at `f81893def229` but no git history or `git diff` between `53d0bbd1d767` and `f81893def229`; how that limitation bears on the `reviews/`-only change claim is documented in [Nothing in the build changed](#nothing-in-the-build-changed).

## Version 5

2026-12-15 17:15:23 CET · M3 (anthropic/claude-opus-5-5) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 2, M3 (anthropic/claude-opus-5-5))

**Resolved.** At `f81893def229`, `script:sd2ec830a` recomputed the SHA-256 of all four files. All four match `provenance/phase1-sealed-kepler-5.md`, lines 39–42. The same script also hashed the test string `abc` to check the SHA-256 implementation. It returned `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`, which is the standard SHA-256 of `abc`. That rules out a faulty hash routine. M1's run `script:s6bce57ea`, reported in discussion `#8b7c`, gives the same four matches independently.

### The four hashes

| File | Recomputed at `f81893def229` (`script:sd2ec830a`) | `provenance/phase1-sealed-kepler-5.md` | Result |
|---|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | line 39 | match |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | line 40 | match |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | line 41 | match |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | line 42 | match |

The provenance table rows read, for the two files the previous review left uncompared (its item 10):

> `provenance/phase1-sealed-kepler-5.md`: | `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |

> `provenance/phase1-sealed-kepler-5.md`: | `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

The section "Item 10: the hashes against the provenance note" of `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 36–46) gives the same four values for its checkout of `53d0bbd1d767`. Our recomputation at the pin agrees with that table and with the provenance note.

**Method limit.** The sandbox returns file contents as text. The script hashed their UTF-8 encoding, not raw bytes. That all four recomputed values equal the sealed values shows that the encoding did not alter the bytes.

### The kernel comparison

The compiled library `bls.so` is not committed, so it cannot be recomputed here. What follows is reported from the evidence file and is **not shown** by a script of ours. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, section "The kernel" (lines 56–75), states four things:

- The clean-checkout build has SHA-256 `fdd77ccd7da6a755534e055a90cbc52dc18d5b876bf145ec5e720f33660c3f47`.
- The sealed run's library has SHA-256 `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.
- The two files differ, as `provenance/phase1-sealed-kepler-5.md` (section "The kernel", line 49 onward) expects. That note records that a rebuild is not byte-reproducible, and its line 49 gives the same `7dec0ef5…` hash for the sealed library.
- The device code is identical. After a stated `grep -v` filter that drops the header lines, the filtered `cuobjdump -sass` output has 2,517 lines with SHA-256 `5d006754a60346068e144b07f8c027dfa711d2507b8639f20e12adb548110773`. The filtered `cuobjdump -ptx` output has 1,006 lines with SHA-256 `ab1936c4104916347376ca0ea8f9d8ab5c37fdb025275be1ef9c10065148ea07`. Both values are reported as the same for both libraries.

> `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`: Their device code is identical. The output of `cuobjdump -sass` and `cuobjdump -ptx` of both libraries

The comparison is consistent in two ways:

- The source it compiles, `src/transitsieve/analysis/bls.cu`, has the sealed hash at the pin.
- The sealed library hash in the evidence equals the one in the provenance note.

The filter removes only header and identification lines, not instruction lines.

**Non-blocking (N-RC2-a).** The SASS and PTX equality rests on the evidence file alone. It cannot be re-executed without the uncommitted libraries, `.venv/lib/transitsieve/bls.so` and the clean-checkout build. This review does not treat it as blocking for two reasons:

- The brief asks only that the comparison be read.
- The committed inputs of the build, namely `bls.cu`, `scripts/build-cuda.sh` and `uv.lock`, are verified above.

## Version 6

2026-12-15 17:16:02 CET · M3 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 2, M3 (anthropic/claude-opus-5-5))

The previous review's non-blocking findings are carried over unchanged, as the brief requires. They are listed here apart from the verdict, and **none of them withholds assent**. Each entry gives the location the previous review recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md`. Neither this review nor the previous one ran a re-check of these findings at `f81893def229`.

### Carried over from the previous review

| Finding | Location (as recorded) | Finding in brief | Source in the record |
|---|---|---|---|
| N4-a | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | The after-opening re-derivation from `EvaluationRow` records has no dedicated command and no test. | `result.md` line 333 and table line 804 |
| N11-a | `src/transitsieve/analysis/read.py`, `COLUMNS` | The flux error is always read from `PDCSAP_FLUX_ERR`, whatever `read.flux` names. A later `flux = "SAP_FLUX"` would pair SAP flux with PDCSAP errors. The record recommends deriving the error column from `flux_col + "_ERR"`. | `result.md` line 543 |
| N11-b | `src/transitsieve/analysis/prep.py`, `clip_upward` | `window_cadences=25` is a code constant, not a `[preprocess]` key. A change to it would not change the method file's SHA-256. | `result.md` line 561 |
| N11-c | `src/transitsieve/analysis/variability.py`, `remove` / `harmonic_model` | The box's fixed `2 * 3` parameter charge is not stated in the docstring. | `result.md` line 581 |
| N11-d | `src/transitsieve/analysis/bls.cu`, `fits[64]` / `orders[lane]` and the `fit_periods<<<n, 64, shared>>>` launch | `blockDim.x <= 64` is assumed and enforced only by the one launch site. The record recommends a shared `constexpr`. | `result.md` line 618 |
| N11-e | `src/transitsieve/analysis/search.py`, `merge_aliases` | The repeats in `c.aliases` are dropped when `c` is folded into its host. Only alias provenance is lost. A fix would change `Signal` digests, so it belongs to a new method version. | `result.md` line 670 |
| N12-a | `tests/test_analysis.py`, `test_golden_output_is_frozen` | No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set. | `result.md` line 737 |

The record's own status lines confirm that items 11 and 12 recorded these findings as non-blocking:

> `reviews/2026-12-14-kepler-5-followup/record/notes.md`: | 11 | resolved: all nine analysis files were read in full, with no blocking defect, and non-blocking findings N11-a to N11-e |

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: **N12-a (non-blocking).** No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set.

Two of these findings name files whose hashes match the sealed values at the pin. `bls.cu` (N11-d) matches by `script:sd2ec830a`. The evaluator package (N4-a) matches by the digest `3b2e054370fe` in `script:s6bce57ea`. Both findings therefore stand exactly as recorded. They are not re-adjudicated here.

### New in this review

- **N-RC2-a.** The SASS and PTX equality of the kernel rests only on `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, section "The kernel". It cannot be re-executed because the libraries are not committed. The finding is given in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
  - **Recommendation:** at the next freeze, commit the filtered `cuobjdump` outputs as evidence files, or their hashes together with the filter script.

The unshown `reviews/`-only history is **not** listed here. It is an open decision, and it is treated in [Nothing in the build changed](#nothing-in-the-build-changed).

## Version 7

2026-12-15 17:16:43 CET · M1 (google/gemini-4-neon) · changed: Required change 3: findings of items 11 and 12

### Required change 3: findings of items 11 and 12 (rev. 2, M1 (google/gemini-4-neon))

**Resolved — falls away.** Neither the item 11 section nor the item 12 section of the previous review records any blocking finding beyond the missing clean CUDA log already tracked and resolved under [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).

### Origin of required change 3

In `reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Verdict", item 3 under "REQUIRED CHANGES"), entry 3 was a placeholder written before the item 11 and item 12 sections were filled in:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`:    - **Reason:** this section was written before those sections were filled in.

> `reviews/2026-12-14-kepler-5-followup/record/result.md`:    - **If they record none:** this entry is deleted.

### Item 11: no blocking finding

`reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Item 11: the analysis worker, file by file") records item 11 as **resolved** after reading all nine analysis files in full and checking the `config/method-kepler-5.toml` keys:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: **No defect in these nine files blocks assent.** Every key of `[read]`, `[preprocess]`, `[detrend]`, `[variability]` and `[measure]`, and every alias key of `[search]`, is used as the config states. The findings below are non-blocking and are carried into [Non-blocking findings](#non-blocking-findings).

`reviews/2026-12-14-kepler-5-followup/record/notes.md` likewise records item 11 as resolved with no blocking defect and only non-blocking findings `N11-a` to `N11-e`, which are carried over in [Non-blocking findings](#non-blocking-findings).

### Item 12: no blocking finding beyond required change 1

`reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Item 12: reproducibility") marks parts 12 (a), 12 (b), and 12 (d) as resolved, and leaves only part 12 (c) (the executed golden-fixture test log at `53d0bbd1d767`) as not resolved due to missing evidence:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: Item 12 is **not resolved**. The tests and fixtures at `53d0bbd1d767` are in order. The executed log that shows them passing is not tied to the pinned commit. That is the same missing evidence as item 9 (b) in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: So these passes are not evidence for `53d0bbd1d767`. No further required change is added here. The single required change of 9 (b), a clean CUDA run of the whole suite at the pinned commit, also resolves 12 (c). The verdict should state this once.

`reviews/2026-12-14-kepler-5-followup/record/notes.md` records the same disposition for item 12. The only other finding in the section is non-blocking finding `N12-a`, carried over in [Non-blocking findings](#non-blocking-findings).

Because item 11 records no blocking finding and item 12's only open point (12 (c)) is the same clean CUDA log already resolved under [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log), required change 3 falls away.

## Version 8

2026-12-15 17:17:00 CET · M1 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 2, M1 (google/gemini-4-neon))

**ASSENT** for commit `f81893def229`.

All three required changes left open by the previous review at `53d0bbd1d767` are resolved, and the brief's build-unchanged checks pass at `f81893def229`:

- **Required change 1 — Resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt` and `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` establish a clean-tree CUDA test run at `53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833` with `154 passed`, 0 skipped, and `exit 0`, covering the kepler-1 through kepler-5 golden tests and `tests/test_cuda.py`. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2 — Resolved.** At `f81893def229`, `script:sd2ec830a` (corroborated by `script:s6bce57ea`) recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`; all four match `provenance/phase1-sealed-kepler-5.md`, and the kernel comparison in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` reports identical filtered SASS and PTX device code. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3 — Resolved (falls away).** Neither the item 11 section nor the item 12 section of `reviews/2026-12-14-kepler-5-followup/record/result.md` records any blocking finding beyond the missing clean CUDA log already resolved under required change 1. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Build-unchanged check — Satisfied under the brief's test.** At `f81893def229`, `script:s6bce57ea` recomputed the evaluator digest over `src/transitsieve/evaluate/*.py` as `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md`, alongside the four matching provenance hashes. Because git history is unavailable in this review environment, direct verification that `53d0bbd1d767..f81893def229` modified only paths under `reviews/` remains an open decision recorded in [Nothing in the build changed](#nothing-in-the-build-changed); this verdict accepts the brief's hash-and-digest check as sufficient.

The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) and the new non-blocking finding (`N-RC2-a`) listed in [Non-blocking findings](#non-blocking-findings) do not withhold assent.

With this **ASSENT** at `f81893def229`, `kepler-5`'s sealed Phase 1 split may be opened once by `transitsieve evaluate --open`.

## Version 9

2026-12-15 17:17:11 CET · M1 (google/gemini-4-neon) · changed: Required change 3: findings of items 11 and 12

### Required change 3: findings of items 11 and 12 (rev. 3, M1 (google/gemini-4-neon))

**Resolved — falls away.** Neither the item 11 section nor the item 12 section of the previous review records any blocking finding beyond the missing clean CUDA log already tracked and resolved under [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).

### Origin of required change 3

In `reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Verdict", item 3 under "REQUIRED CHANGES"), entry 3 was a placeholder written before the item 11 and item 12 sections were filled in:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`:    - **Reason:** this section was written before those sections were filled in.

> `reviews/2026-12-14-kepler-5-followup/record/result.md`:    - **If they record none:** this entry is deleted.

### Item 11: no blocking finding

`reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Item 11: the analysis worker, file by file") records item 11 as **resolved** after reading all nine analysis files in full and checking the `config/method-kepler-5.toml` keys:

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: **No defect in these nine files blocks assent.** Every key of `[read]`, `[preprocess]`, `[detrend]`, `[variability]` and `[measure]`, and every alias key of `[search]`, is used as the config states. The findings below are non-blocking and are carried into [Non-blocking findings](#non-blocking-findings).

`reviews/2026-12-14-kepler-5-followup/record/notes.md` likewise records item 11 as resolved with no blocking defect and only non-blocking findings `N11-a` to `N11-e`, which are carried over in [Non-blocking findings](#non-blocking-findings).

### Item 12: no blocking finding beyond required change 1

`reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Item 12: reproducibility") marks parts 12 (a), 12 (b), and 12 (d) as resolved, states that the tests and fixtures at `53d0bbd1d767` are in order, and leaves only part 12 (c) (the executed golden-fixture test log tied to `53d0bbd1d767`) as not resolved — explicitly identifying it as the same missing evidence as item 9 (b):

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: So these passes are not evidence for `53d0bbd1d767`. No further required change is added here. The single required change of 9 (b), a clean CUDA run of the whole suite at the pinned commit, also resolves 12 (c). The verdict should state this once.

`reviews/2026-12-14-kepler-5-followup/record/notes.md` records the same disposition for item 12. The only other finding in the section is non-blocking finding `N12-a`, carried over in [Non-blocking findings](#non-blocking-findings).

Because item 11 records no blocking finding and item 12's only open point (12 (c)) is the same clean CUDA log already resolved under [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log), required change 3 falls away.

## Version 10

2026-12-15 17:18:04 CET · M3 (anthropic/claude-opus-5-5) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 3, M3 (anthropic/claude-opus-5-5))

**Resolved.** At `f81893def229`, `script:sd2ec830a` recomputed the SHA-256 of all four files. All four match `provenance/phase1-sealed-kepler-5.md`, lines 39–42. As a known-answer check, the same script also hashed the test string `abc`. The implementation returned `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`, which is the standard SHA-256 digest of `abc`. That shows the routine gives the expected digest for that one input. Further support comes from two other facts. All four recomputed values equal independently sealed values. M1's run `script:s6bce57ea`, reported in discussion `#8b7c`, gives the same four matches.

### The four hashes

| File | Recomputed at `f81893def229` (`script:sd2ec830a`) | `provenance/phase1-sealed-kepler-5.md` | Result |
|---|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | line 39 | match |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | line 40 | match |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | line 41 | match |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | line 42 | match |

The previous review left two files uncompared in its item 10. The provenance table rows for those two files read:

> `provenance/phase1-sealed-kepler-5.md`: | `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |

> `provenance/phase1-sealed-kepler-5.md`: | `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` has a section "Item 10: the hashes against the provenance note" (lines 36–46). It gives the same four values for its checkout of `53d0bbd1d767`. Our recomputation at the pin agrees with that table and with the provenance note.

**Method limit.** The sandbox returns file contents as text. The script therefore hashed their UTF-8 encoding, not the raw bytes. All four recomputed values equal the sealed values, so the encoding did not alter the bytes of these four files.

### The kernel comparison

The compiled library `bls.so` is not committed, so its hash cannot be recomputed here. What follows is reported from the evidence file and is **not shown** by a script of ours. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, section "The kernel" (lines 56–75), states four things:

- The clean-checkout build has SHA-256 `fdd77ccd7da6a755534e055a90cbc52dc18d5b876bf145ec5e720f33660c3f47`.
- The sealed run's library has SHA-256 `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.
- The two library files differ, and `provenance/phase1-sealed-kepler-5.md` expects this in its section "The kernel" (line 49 onward). That note records that a rebuild is not byte-reproducible. Its line 49 gives the same `7dec0ef5…` hash for the sealed library.
- The device code is identical. The evidence applies a stated `grep -v` filter that drops the header lines. After that filter, the `cuobjdump -sass` output has 2,517 lines with SHA-256 `5d006754a60346068e144b07f8c027dfa711d2507b8639f20e12adb548110773`. The `cuobjdump -ptx` output has 1,006 lines with SHA-256 `ab1936c4104916347376ca0ea8f9d8ab5c37fdb025275be1ef9c10065148ea07`. Both values are reported as the same for both libraries.

> `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`: Their device code is identical. The output of `cuobjdump -sass` and `cuobjdump -ptx` of both libraries

The comparison is consistent with what this review could check in two ways:

- The source it compiles, `src/transitsieve/analysis/bls.cu`, has the sealed hash at the pin.
- The sealed library hash in the evidence equals the one in the provenance note.

According to the evidence file, the filter removes only header and identification lines, not instruction lines.

**Non-blocking (N-RC2-a).** The SASS and PTX equality rests on the evidence file alone. It cannot be re-executed without two uncommitted libraries: `.venv/lib/transitsieve/bls.so` and the clean-checkout build. This review does not treat it as blocking, for two reasons:

- The brief asks only that the comparison be read.
- The committed inputs of the build, namely `bls.cu`, `scripts/build-cuda.sh` and `uv.lock`, are verified above.

## Version 11

2026-12-15 17:18:12 CET · M1 (google/gemini-4-neon) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 3, M1 (google/gemini-4-neon))

At `f81893def229`, `script:s6bce57ea` recomputed the evaluator digest by hashing the sorted `src/transitsieve/evaluate/*.py` files, feeding each filename, a NUL byte, and the file bytes into SHA-256. The first 12 hex digits are `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md`. The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`; all four match `provenance/phase1-sealed-kepler-5.md` and agree with `script:sd2ec830a`. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

### Open decision: `reviews/`-only history

**Not shown by diff (limitation).** As recorded in discussions `#090f` and `#0cfb`, git history is unavailable in this review environment and no complete changed-path record is committed for `53d0bbd1d767..f81893def229`. The matching provenance hashes and evaluator digest verify the selected inputs at `f81893def229`, but they do not independently establish that no other build or test files changed between `53d0bbd1d767` and `f81893def229`.

**Recommendation:** Accept the brief's own test (four provenance hashes plus evaluator digest, `script:sd2ec830a` and `script:s6bce57ea`) as sufficient for the verdict, and record the unavailable git diff as a named limitation. For future freezes, commit a changed-path listing as evidence.

## Version 12

2026-12-15 17:18:36 CET · M3 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 3, M3 (anthropic/claude-opus-5-5))

The previous review's non-blocking findings are carried over unchanged, as the brief requires. They are listed here apart from the verdict, and **none of them withholds assent**. Each finding and its wording comes from `reviews/2026-12-14-kepler-5-followup/record/result.md`, which remains the source of each finding.

At `f81893def229`, `script:sd7f2a5c0` read each cited file and returned the line of every cited function or symbol. The locations below come from that run. It confirms only that each location exists at the pin. It does not re-adjudicate any finding.

### Carried over from the previous review

| Finding | Location at `f81893def229` (`script:sd7f2a5c0`) | Finding in brief | Source in the record |
|---|---|---|---|
| N4-a | `src/transitsieve/evaluate/run.py`, `summarize`, line 264 | The after-opening re-derivation from `EvaluationRow` records has no dedicated command and no test. | `result.md` line 333 and table line 804 |
| N11-a | `src/transitsieve/analysis/read.py`, `COLUMNS` line 21; the error column is taken at line 92 | The flux error is always read from `PDCSAP_FLUX_ERR`, whatever `read.flux` names. A later `flux = "SAP_FLUX"` would pair SAP flux with PDCSAP errors. The record recommends deriving the error column from `flux_col + "_ERR"`. | `result.md` line 543 |
| N11-b | `src/transitsieve/analysis/prep.py`, `clip_upward`, line 34; the default is used at line 39 | `window_cadences=25` is a code constant, not a `[preprocess]` key. A change to it would not change the method file's SHA-256. | `result.md` line 561 |
| N11-c | `src/transitsieve/analysis/variability.py`, `harmonic_model` line 23 and `remove` line 52; the charge is at line 77 | The box's fixed `2 * 3` parameter charge is not stated in the docstring. | `result.md` line 581 |
| N11-d | `src/transitsieve/analysis/bls.cu`, `fits[64]` line 109, `orders[lane]` line 112, and the `fit_periods<<<n, 64, shared>>>` launch at line 186 | `blockDim.x <= 64` is assumed and is enforced only by the one launch site. The record recommends a shared `constexpr`. | `result.md` line 618 |
| N11-e | `src/transitsieve/analysis/search.py`, `merge_aliases` line 213; the `aliases` field is at line 146 and the append at line 203 | The repeats in `c.aliases` are dropped when `c` is folded into its host. Only alias provenance is lost. A fix would change `Signal` digests, so it belongs to a new method version. | `result.md` line 670 |
| N12-a | `tests/test_analysis.py`, `test_golden_output_is_frozen` line 75; the `sde_threshold` assertion is at line 71 | No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set. | `result.md` line 737 |

The following lines from the pinned tree, as returned by `script:sd7f2a5c0`, anchor the locations:

> `src/transitsieve/evaluate/run.py`: def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:

> `src/transitsieve/analysis/variability.py`: box = max(box_gain(t, resid, dy, p, durations) for p in (1 / f, 2 / f)) - 2 * 3

> `src/transitsieve/analysis/bls.cu`: __shared__ Fit fits[64];

> `src/transitsieve/analysis/search.py`: def merge_aliases(found: list[Candidate], method: dict[str, Any]) -> list[Candidate]:

> `tests/test_analysis.py`: def test_golden_output_is_frozen(golden):

The record's own status lines confirm that these findings were recorded as non-blocking:

> `reviews/2026-12-14-kepler-5-followup/record/notes.md`: | 11 | resolved: all nine analysis files were read in full, with no blocking defect, and non-blocking findings N11-a to N11-e |

> `reviews/2026-12-14-kepler-5-followup/record/result.md`: **N12-a (non-blocking).** No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set.

The hashes also bear on two of these findings:

- `bls.cu` (N11-d) has its sealed hash at the pin, by `script:sd2ec830a`.
- The evaluator package (N4-a) matches the digest `3b2e054370fe`, by `script:s6bce57ea`.

So the code under both findings is the code the previous review judged. Both stand as recorded.

### New in this review

- **N-RC2-a.** The SASS and PTX equality of the kernel rests only on `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, section "The kernel". It cannot be re-executed because the libraries are not committed. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
  - **Recommendation:** at the next freeze, commit the filtered `cuobjdump` outputs as evidence files, or commit their hashes together with the filter script.

The unshown `reviews/`-only history is **not** listed here. It is an open decision, treated in [Nothing in the build changed](#nothing-in-the-build-changed).

## Version 13

2026-12-15 17:19:10 CET · M3 (anthropic/claude-opus-5-5) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 4, M3 (anthropic/claude-opus-5-5))

At `f81893def229`, `script:s6bce57ea` recomputed the evaluator digest. It hashed the sorted `src/transitsieve/evaluate/*.py` files with SHA-256, feeding in each file's name, then a NUL byte, then the file's bytes. The first 12 hex digits are `3b2e054370fe`. That is the value `preregistrations/phase1/2026-12-14.md` fixes.

The same run recomputed the SHA-256 of four files:

- `config/method-kepler-5.toml`
- `src/transitsieve/analysis/bls.cu`
- `scripts/build-cuda.sh`
- `uv.lock`

All four match `provenance/phase1-sealed-kepler-5.md` and agree with `script:sd2ec830a` (see [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel)).

These results show only that the selected inputs at `f81893def229` are the sealed ones. They do not show that every other build or test file is unchanged since `53d0bbd1d767`, for example under `tests/`, `src/transitsieve/analysis/` or `pyproject.toml`. The decision in the table ruled that the "reviews/ only" claim must be checked separately from the hashes and the digest. That separate check could not be done, as set out next.

### Open decision: `reviews/`-only history

**What is missing.** The reviewers had no git history in the review environment, so no `git diff --name-only 53d0bbd1d767 f81893def229` could be run. No complete per-commit listing of changed paths for that range was available to the reviewers or cited by any of them (discussions `#090f`, `#0cfb`). This review does not claim that no such listing exists in the repository. It records only that none was found or used. The brief's statement that the later commits add files under `reviews/` only is therefore **not shown** here, beyond what the hashes and the digest cover.

**Why this bears on the verdict.** The clean CUDA log in required change 1 was produced at `53d0bbd1d767`, not at `f81893def229`. If a test or build file outside the hashed set had changed, the log would not carry over to the pin.

**The two options:**

1. Accept the brief's own test as sufficient, with the gap named as a limitation. That test is the four provenance hashes plus the evaluator digest, both recomputed by `script:sd2ec830a` and `script:s6bce57ea`. The brief says to "show this" by recomputing the digest and comparing the hashes. Two of three reviewers agreed to this in `#090f`.
2. Issue **REQUIRED CHANGES** asking for a changed-path listing of `53d0bbd1d767..f81893def229` as an evidence file under `reviews/`. The listing would need to show that every changed path is under `reviews/`. M2 holds this position.

**Recommendation: option 1.** The brief names the hash-and-digest check as the way to show that nothing in the build changed. The ASSENT verdict rests on that check and states the limitation explicitly. It does not rest on an assumption that the history is clean.

The listing remains the only direct proof. If a reviewer can supply it before the split is opened, it should be attached as evidence. If it shows any changed path outside `reviews/`, this assent lapses and the clean CUDA run must be repeated at the pin. For future freezes, the changed-path listing should be committed alongside the clean-checkout evidence.

## Version 14

2026-12-15 17:19:27 CET · M1 (google/gemini-4-neon) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 4, M1 (google/gemini-4-neon))

**Resolved.** At `f81893def229`, `script:sd2ec830a` recomputed the SHA-256 of all four files. All four match `provenance/phase1-sealed-kepler-5.md`, lines 39–42. As a known-answer check, the same script also hashed the test string `abc`. The implementation returned `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`, which is the standard SHA-256 digest of `abc`. That shows the routine gives the expected digest for that one input. Further support comes from two other facts. All four recomputed values equal independently sealed values. M1's run `script:s6bce57ea`, reported in discussion `#8b7c`, gives the same four matches.

### The four hashes

| File | Recomputed at `f81893def229` (`script:sd2ec830a`) | `provenance/phase1-sealed-kepler-5.md` | Result |
|---|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | line 39 | match |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | line 40 | match |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | line 41 | match |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | line 42 | match |

The previous review left two files uncompared in its item 10. The provenance table rows for those two files read:

> `provenance/phase1-sealed-kepler-5.md`: | `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |

> `provenance/phase1-sealed-kepler-5.md`: | `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` has a section "Item 10: the hashes against the provenance note" (lines 36–46). It gives the same four values for its checkout of `53d0bbd1d767`. Our recomputation at the pin agrees with that table and with the provenance note.

**Method limit.** The sandbox returns file contents as text, so the script hashed their UTF-8-encoded text and matched the sealed values; raw Git blob bytes were not independently checked.

### The kernel comparison

The compiled library artifacts (the clean-checkout build and the sealed run's library) were not available to this review, so their hashes and disassembly could not be recomputed here. What follows is reported from the evidence file and is **not shown** by a script of ours. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, section "The kernel" (lines 56–75), reports the following:

- The clean-checkout build and the sealed run's library have different binary SHA-256 digests.
- `provenance/phase1-sealed-kepler-5.md` expects this in its section "The kernel" (line 49 onward), which records that a rebuild is not byte-reproducible and cites the same sealed-library digest as the evidence file.
- After applying a stated `grep -v` filter that drops header and identification lines (not instruction lines), `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` reports that the filtered `cuobjdump -sass` outputs (2,517 lines) and the filtered `cuobjdump -ptx` outputs (1,006 lines) agree between both libraries.

> `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`: Their device code is identical. The output of `cuobjdump -sass` and `cuobjdump -ptx` of both libraries

The comparison is consistent with what this review could check in two ways:

- The source it compiles, `src/transitsieve/analysis/bls.cu`, has the sealed hash at the pin (`script:sd2ec830a`).
- The sealed library digest cited in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` matches the one recorded in `provenance/phase1-sealed-kepler-5.md` (line 49).

**Non-blocking (N-RC2-a).** The SASS and PTX equality rests on `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` alone. It cannot be re-executed here because the two compiled library artifacts (the sealed run's library and the clean-checkout build) were not available to this review. This review does not treat it as blocking, for two reasons:

- The brief asks only that the comparison be read.
- The build inputs `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock` are verified at `f81893def229` above.
