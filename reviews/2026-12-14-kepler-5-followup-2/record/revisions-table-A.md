# Every version of table A's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-15 17:13:49 CET · M1 (google/gemini-4-neon) · changed: Scope and commit, Required change 1: the clean CUDA log, Required change 2: the hashes and the kernel, Required change 3: findings of items 11 and 12, Nothing in the build changed, Non-blocking findings, Verdict

### Scope and commit (rev. 1, M1 (google/gemini-4-neon))

State that this is the narrow second follow-up review of transitsieve method version `kepler-5` at the pinned commit `f81893def229`, deciding only the three required changes left open by the previous review at `53d0bbd1d767` (`reviews/2026-12-14-kepler-5-followup/record/result.md` and `notes.md`). E

### Required change 1: the clean CUDA log (rev. 1, M1 (google/gemini-4-neon))

State whether required change 1 is resolved or not resolved, citing `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`. Record the evidence that the log header names `53d

### Required change 2: the hashes and the kernel (rev. 1, M1 (google/gemini-4-neon))

State whether required change 2 is resolved or not resolved by citing the single script run (`script:s547a5332`) that recomputed SHA-256 at `f81893def229` for `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`, and comparing all four against `pr

### Required change 3: findings of items 11 and 12 (rev. 1, M1 (google/gemini-4-neon))

State whether required change 3 is resolved or not resolved by tracking items 11 and 12 separately from `reviews/2026-12-14-kepler-5-followup/record/result.md` ("Verdict", item 11, and item 12 sections) and `notes.md`. Distinguish any independent blocking finding from item 12's dependency on the cle

### Nothing in the build changed (rev. 1, M1 (google/gemini-4-neon))

Verify that nothing in the build changed after `53d0bbd1d767` by citing `script:s547a5332` for the recomputed evaluator digest (`3b2e054370fe`) against `preregistrations/phase1/2026-12-14.md`—recording the verified filename convention and exact sorted input list of `src/transitsieve/evaluate/*.py`—t

### Non-blocking findings (rev. 1, M1 (google/gemini-4-neon))

Record that the previous review's non-blocking findings (N4-a, N11-a to N11-e, N12-a) remain as they are and do not withhold assent, alongside any new non-blocking findings with repository file and line references. Ensure any remaining open decisions are listed here with a clear recommendation rathe

### Verdict (rev. 1, M1 (google/gemini-4-neon))

Deliver the single unambiguous verdict—either **ASSENT** naming the pinned commit `f81893def229` (confirming that `kepler-5`'s sealed Phase 1 split may be opened once by `transitsieve evaluate --open`) or **REQUIRED CHANGES** listing each concrete blocker with its file and reason.

## Version 2

2026-12-15 17:14:12 CET · M1 (google/gemini-4-neon) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (google/gemini-4-neon))

This is the second follow-up code review before freeze of the transitsieve method version `kepler-5` (defined by `config/method-kepler-5.toml`) at the pinned commit `f81893def229` of `github.com/jeamy/transitsieve`. Every file named in this document is read at `f81893def229`.

### Narrow scope

This review is narrow: it decides only the three required changes left open by the previous follow-up review at `53d0bbd1d767`, recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md` (section "Verdict") and `reviews/2026-12-14-kepler-5-followup/record/notes.md`:

1. **Clean-tree CUDA test log:** no CUDA test log at `53d0bbd1d767` from a clean tree (item 9, and item 12 through it) — assessed in [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
2. **Build and dependency hashes:** the SHA-256 hashes of `scripts/build-cuda.sh` and `uv.lock` not yet compared with `provenance/phase1-sealed-kepler-5.md` (item 10) — assessed alongside `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, and the kernel comparison in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
3. **Carryover from items 11 and 12:** carrying over any blocking findings recorded in the previous review's item 11 and item 12 sections — assessed in [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).

Because the pinned commit `f81893def229` sits after `53d0bbd1d767`, this review also checks that nothing in the build changed after `53d0bbd1d767` ([Nothing in the build changed](#nothing-in-the-build-changed)).

If all three required changes are resolved and the build is unchanged, the verdict is **ASSENT** for `f81893def229`, after which `kepler-5`'s sealed Phase 1 split may be opened once by `transitsieve evaluate --open`. Otherwise, the verdict is **REQUIRED CHANGES**.

### Left out of this review

- **Previously resolved items (1 to 8 and 11):** `reviews/2026-12-14-kepler-5-followup/record/notes.md` records that the previous review found items 1 to 8 and 11 resolved with no code defect. This review does not reopen them unless the code they rest on changed after `53d0bbd1d767`.
- **Sealed labels:** No sealed Phase 1 labels are present in or seen by this room.
- **Prior non-blocking findings:** The previous review's non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are not re-adjudicated; they stay as they are and are carried over in [Non-blocking findings](#non-blocking-findings).
- **Post-review actions:** Opening the sealed split with `transitsieve evaluate --open` and writing any `ReviewAssent` record occur after this review and are not performed here.

## Version 3

2026-12-15 17:14:47 CET · M1 (google/gemini-4-neon) · changed: Required change 1: the clean CUDA log

### Required change 1: the clean CUDA log (rev. 2, M1 (google/gemini-4-neon))

**Status: Resolved.**

The previous review's required change 1 (no CUDA test log at `53d0bbd1d767` from a clean tree, covering item 9 and item 12's dependency on it) is resolved by `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`.

### Clean worktree and execution context

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 7–23) records that the suite was run in a detached clean worktree at `53d0bbd` (`/media/data/programming/transitsieve-clean-53d0bbd`) with its own `.venv` from the committed `uv.lock` (`uv sync --frozen --offline --link-mode=copy`) and its own `bls.so` built from the committed `src/transitsieve/analysis/bls.cu` (`CUDA_ARCH=sm_75 bash scripts/build-cuda.sh`). None of the untracked files from the main checkout (`prepared.py`, `profile.py`, `trace.py`, hardware config) were present, `git status --porcelain --ignored` was empty, and `git status --porcelain` was empty both before and after the test run. `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 80–84) also notes that `cache/` was not in the worktree and no sealed labels were read.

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

## Version 4

2026-12-15 17:15:36 CET · M1 (google/gemini-4-neon) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 2, M1 (google/gemini-4-neon))

**Status: Resolved.**

The previous review's required change 2 (the SHA-256 hashes of `scripts/build-cuda.sh` and `uv.lock` not yet compared with `provenance/phase1-sealed-kepler-5.md`, item 10) is resolved. All four build and method inputs recomputed at `f81893def229` match `provenance/phase1-sealed-kepler-5.md` and `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, and the `cuobjdump` comparison confirms identical device code between the sealed-run kernel and the clean-checkout rebuild.

### Recomputed SHA-256 hashes at `f81893def229`

`script:s547a5332` recomputed the SHA-256 digests of all four files at `f81893def229`. Every digest matches the value recorded in `provenance/phase1-sealed-kepler-5.md` (lines 38–44) and in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–47):

| File | SHA-256 at `f81893def229` (`script:s547a5332`) | `provenance/phase1-sealed-kepler-5.md` | Match |
|---|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | Yes |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | Yes |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | Yes |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | Yes |

Because `script:s547a5332` reproduced all four `sha256sum` values recorded in `provenance/phase1-sealed-kepler-5.md` and `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` exactly, there is no encoding or line-ending discrepancy in the sandbox hashing of these four files.

### Kernel comparison

Both `provenance/phase1-sealed-kepler-5.md` (lines 46–61) and `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 57–78) record that `nvcc` builds of `bls.so` are not byte-reproducible:

- **Sealed-analysis library:** `.venv/lib/transitsieve/bls.so` (built 2026-12-12 18:01 CET before the sealed runs, with `CUDA_ARCH=sm_75`) has SHA-256 `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963` (`provenance/phase1-sealed-kepler-5.md`, lines 49–50).
- **Clean-checkout rebuild:** `bls.so` rebuilt at `53d0bbd` via `CUDA_ARCH=sm_75 bash scripts/build-cuda.sh` on the same toolchain (nvcc 13.5 / V13.5.79, driver 620.73.04, NVIDIA GeForce GTX 1660 Ti, `sm_75`) has SHA-256 `fdd77ccd7da6a755534e055a90cbc52dc18d5b876bf145ec5e720f33660c3f47` (`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`, lines 14, 59–61, 78).

To tie the sealed-run binary to `src/transitsieve/analysis/bls.cu`, `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 63–76) compares the `cuobjdump -sass` and `cuobjdump -ptx` outputs of both libraries after filtering out file-identifying header lines (`Fatbin`, `identifier`, `arch =`, `host =`, `compile_size`, `code for`, `EF_CUDA`, and blank lines for SASS):

- **SASS (2,517 lines):** identical SHA-256 `5d006754a60346068e144b07f8c027dfa711d2507b8639f20e12adb548110773` for both libraries.
- **PTX (1,006 lines):** identical SHA-256 `ab1936c4104916347376ca0ea8f9d8ab5c37fdb025275be1ef9c10065148ea07` for both libraries.

This confirms that the device code executed during the sealed Phase 1 analysis is line-for-line identical to the kernel built from `src/transitsieve/analysis/bls.cu` and verified by the clean-tree CUDA test suite in [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).

## Version 5

2026-12-15 17:16:25 CET · M1 (google/gemini-4-neon) · changed: Required change 3: findings of items 11 and 12

### Required change 3: findings of items 11 and 12 (rev. 2, M1 (google/gemini-4-neon))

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

## Version 6

2026-12-15 17:16:54 CET · M1 (google/gemini-4-neon) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 2, M1 (google/gemini-4-neon))

To confirm that the build and evaluation inputs at `f81893def229` are unchanged from `53d0bbd1d767`, we verified the evaluator digest against `preregistrations/phase1/2026-12-14.md` and cross-checked the four build and method hashes against `provenance/phase1-sealed-kepler-5.md`.

### Evaluator digest at `f81893def229`

In `src/transitsieve/evaluate/run.py` (`evaluator_digest`, lines 51–57), the digest is defined as the first 12 hex digits of SHA-256 over every `*.py` file in `src/transitsieve/evaluate`, sorted lexicographically by path, feeding each file's **basename only** (`f.name`, not its relative path), a NUL byte, and its raw bytes:

> `src/transitsieve/evaluate/run.py`:     for f in sorted(Path(__file__).parent.glob("*.py")):
> `src/transitsieve/evaluate/run.py`:         h.update(f.name.encode() + b"\0" + f.read_bytes())
> `src/transitsieve/evaluate/run.py`:     return h.hexdigest()[:12]

At `f81893def229`, `src/transitsieve/evaluate` contains exactly six `*.py` files, hashed in this sorted order:

1. `src/transitsieve/evaluate/__init__.py` (basename `__init__.py`, 94 bytes)
2. `src/transitsieve/evaluate/eligibility.py` (basename `eligibility.py`, 5,674 bytes)
3. `src/transitsieve/evaluate/intervals.py` (basename `intervals.py`, 929 bytes)
4. `src/transitsieve/evaluate/match.py` (basename `match.py`, 5,393 bytes)
5. `src/transitsieve/evaluate/references.py` (basename `references.py`, 3,491 bytes)
6. `src/transitsieve/evaluate/run.py` (basename `run.py`, 20,656 bytes)

`script:s547a5332` recomputed the digest over this exact input list using the `f.name + "\0" + bytes` convention and returned `3b2e054370fe`. This matches the value fixed in `preregistrations/phase1/2026-12-14.md` (section "The frozen method"):

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `3b2e054370fe` (SHA-256 over `src/transitsieve/evaluate/*.py`; `evaluate --open` refuses another) |

### Build and method hashes

As recorded in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel), `script:s547a5332` also recomputed the SHA-256 digests at `f81893def229` of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md`, and `config/method-kepler-5.toml` (`ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`) also matches `preregistrations/phase1/2026-12-14.md` (section "The frozen method").

### Scope of the reviews-only check

This review's read-only repository interface exposes the tree at `f81893def229` without `git log` or a commit-to-commit diff against `53d0bbd1d767`. Consequently, we cannot directly inspect the intervening commit diff to prove that only files under `reviews/` changed between `53d0bbd1d767` and `f81893def229`. Every build, dependency, method, and evaluator input checked at `f81893def229` matches its pre-freeze digest byte-for-byte, and `preregistrations/phase1/2026-12-14.md` (section "What does not happen") notes that `evaluate --open` independently refuses to run if a later commit or uncommitted change touches the code, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh`, or `config/method-kepler-5.toml`. The inability to run a direct commit-range diff in this room is recorded as an open decision in [Non-blocking findings](#non-blocking-findings).

## Version 7

2026-12-15 17:17:33 CET · M1 (google/gemini-4-neon) · changed: Non-blocking findings

### Non-blocking findings (rev. 2, M1 (google/gemini-4-neon))

### Carried-over non-blocking findings

As specified in the brief, the non-blocking findings from the previous review (`reviews/2026-12-14-kepler-5-followup/record/result.md` and `reviews/2026-12-14-kepler-5-followup/record/notes.md`) remain as they are and do not withhold assent. No new non-blocking findings were identified in this narrow follow-up review.

| ID | Location | Summary | Source in previous review |
|---|---|---|---|
| `N4-a` | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | After-opening re-derivation from `EvaluationRow` records has no dedicated command or test. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 333, 804) |
| `N11-a` | `src/transitsieve/analysis/read.py`, `COLUMNS` | Flux error is always read from `PDCSAP_FLUX_ERR` regardless of `read.flux`; agrees with `kepler-5`'s `PDCSAP_FLUX`, but would mismatch if a future method sets `flux = "SAP_FLUX"`. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 543) |
| `N11-b` | `src/transitsieve/analysis/prep.py`, `clip_upward` | The running-median width `window_cadences=25` is a code constant rather than a `[preprocess]` key in the method TOML. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 561) |
| `N11-c` | `src/transitsieve/analysis/variability.py`, `remove` | The box model is charged a fixed `2 * 3` parameters while the per-quarter sine is charged `2 * 2n` per quarter; the deliberate asymmetry is not stated in the docstring. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 581) |
| `N11-d` | `src/transitsieve/analysis/bls.cu`, `fit_periods` (`fits[64]`) | `fits[lane]` and `orders[lane]` assume `blockDim.x <= 64`, enforced only by the single launch site rather than a shared `constexpr`. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 618) |
| `N11-e` | `src/transitsieve/analysis/search.py`, `merge_aliases` | When folding a weaker candidate `c` into its host, only `c`'s own period, epoch, and SDE are appended; repeats already recorded in `c.aliases` are dropped. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 670) |
| `N12-a` | `tests/test_analysis.py`, `test_golden_output_is_frozen` | No golden test separates `kepler-5` from `kepler-4`; a regression in `sde_threshold` between 9.5 and 10 would still pass the golden set. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 737–740) |

### Open decisions

**OD1. Direct verification of the reviews-only commit range (`53d0bbd1d767`..`f81893def229`).**

- **Context:** As noted in [Nothing in the build changed](#nothing-in-the-build-changed), this room's read-only repository interface exposes the tree at `f81893def229` without `git log` or a commit-to-commit diff against `53d0bbd1d767`. While `reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) states that commits after `53d0bbd` touch only `reviews/`, and `script:s547a5332` confirms that all four build/method file hashes and the evaluator digest (`3b2e054370fe`) match their pre-freeze values, this room cannot directly run `git diff --name-only 53d0bbd1d767..f81893def229` to verify that no other path outside `reviews/` changed.
- **Options:**
  - **(a) Accept as non-blocking for assent:** Rely on the exact hash and evaluator-digest matches at `f81893def229` (`script:s547a5332`) together with the runtime build-path guard in `transitsieve evaluate --open` (`src/transitsieve/evaluate/run.py`, `build_differs`), which refuses to open the sealed split if any guarded build path or `config/method-kepler-5.toml` changed.
  - **(b) Withhold assent:** Require a committed `git diff --name-only 53d0bbd1d767..f81893def229` listing before granting assent.
- **Recommendation:** Choose **(a)**. Every build, dependency, method, and evaluator input named in the brief matches byte-for-byte at `f81893def229`, and `transitsieve evaluate --open` enforces the build guard independently at execution time. As a lightweight sanity check, the operator may run `git diff --name-only 53d0bbd1d767..f81893def229` locally before invoking `transitsieve evaluate --open`.

## Version 8

2026-12-15 17:17:46 CET · M1 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 2, M1 (google/gemini-4-neon))

**ASSENT** at pinned commit `f81893def229`.

All three required changes left open by the previous follow-up review (`reviews/2026-12-14-kepler-5-followup/record/result.md`, section "Verdict") are resolved, and all checked build, dependency, method, and evaluator inputs at `f81893def229` match their pre-freeze digests:

- **Required change 1 (clean CUDA log):** Resolved ([Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log)).
- **Required change 2 (hashes and kernel comparison):** Resolved ([Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel)).
- **Required change 3 (item 11 and item 12 carryover):** Resolved; falls away ([Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12)).
- **Unchanged build:** Evaluator digest (`3b2e054370fe`) and all four build/method file hashes match at `f81893def229` via `script:s547a5332` ([Nothing in the build changed](#nothing-in-the-build-changed)).

The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) and open decision `OD1` ([Non-blocking findings](#non-blocking-findings)) do not withhold assent. Method version `kepler-5` (`config/method-kepler-5.toml`) is cleared for freeze at `f81893def229`, and its sealed Phase 1 split may now be opened once by `transitsieve evaluate --open`.

## Version 9

2026-12-15 17:18:01 CET · M1 (google/gemini-4-neon) · changed: Required change 1: the clean CUDA log

### Required change 1: the clean CUDA log (rev. 3, M1 (google/gemini-4-neon))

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

## Version 10

2026-12-15 17:18:28 CET · M2 (openai/gpt-6.2-sol) · changed: Scope and commit

### Scope and commit (rev. 3, M2 (openai/gpt-6.2-sol))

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

## Version 11

2026-12-15 17:19:08 CET · M2 (openai/gpt-6.2-sol) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 3, M2 (openai/gpt-6.2-sol))

**Status: Resolved.** The previous review’s item 10 left two SHA-256 comparisons outstanding: `scripts/build-cuda.sh` and `uv.lock` against `provenance/phase1-sealed-kepler-5.md`. Both match, as do the method configuration and CUDA source.

### Recomputed SHA-256 hashes at `f81893def229`

The single recomputation run, `script:s547a5332`, returned the values below. Each matches the corresponding entry in `provenance/phase1-sealed-kepler-5.md` (lines 37–43) and the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45).

| File | Recomputed SHA-256 (matches both records) |
|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

### Recorded kernel comparison

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 57–78) reports different whole-library SHA-256 values for the clean-checkout rebuild and the library used for the sealed analysis, consistent with the lack of byte-for-byte reproducibility documented in `provenance/phase1-sealed-kepler-5.md` (lines 45–61). The clean-checkout record reports that, after the documented filters were applied, the two libraries’ `cuobjdump` outputs matched line for line: 2,517 lines of SASS and 1,006 lines of PTX.

That is a reported comparison of the two library artifacts, not an independent observation of which instructions executed during the sealed analysis. `script:s547a5332` independently recomputed the four repository-file hashes above; it did not repeat the binary comparison.

## Version 12

2026-12-15 17:19:22 CET · M2 (openai/gpt-6.2-sol) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 3, M2 (openai/gpt-6.2-sol))

### Verified build, method, and evaluator inputs

At `f81893def229`, the single recomputation run `script:s547a5332` returned the preregistered evaluator digest, `3b2e054370fe`. The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`; all four match `provenance/phase1-sealed-kepler-5.md`, as shown in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel). The method configuration hash also matches `preregistrations/phase1/2026-12-14.md` (“The frozen method”).

The filename convention was checked before the run against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 **basename**, not its repository-relative path, followed by one NUL byte and the file’s raw bytes. It takes the first 12 hexadecimal digits of the resulting digest. The exact ordered input list for `script:s547a5332` was:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

The result, `3b2e054370fe`, matches `preregistrations/phase1/2026-12-14.md` (“The frozen method”).

### Reported commit history and verification limit

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that commits after `53d0bbd1d767` touch only `reviews/`. The repository interface exposes the pinned tree, not the intervening commit history. The matching digests verify the specified inputs against their recorded values; they do not prove that every intervening commit was confined to `reviews/`. See [Open decisions](#open-decisions) for the recommendation on that remaining limitation.

## Version 13

2026-12-15 17:19:35 CET · M2 (openai/gpt-6.2-sol) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 4, M2 (openai/gpt-6.2-sol))

### Verified build, method, and evaluator inputs

At `f81893def229`, the single recomputation run `script:s547a5332` produced the evaluator digest `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md` (“The frozen method”). The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md`; the full values appear in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel). The method configuration hash also matches “The frozen method” in `preregistrations/phase1/2026-12-14.md`.

The filename convention was checked before the run against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 **basename**, not its repository-relative path, followed by one NUL byte and the file’s raw bytes. It takes the first 12 hexadecimal digits of the resulting digest. The exact ordered input list for `script:s547a5332` was:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

### Reported commit history and verification limit

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that commits after `53d0bbd1d767` touch only `reviews/`. The repository interface exposes the pinned tree, not the intervening commit history. The matching digests verify the specified inputs against their recorded values; they do not prove that every intervening commit was confined to `reviews/`. See decision **OD1** under [Non-blocking findings](#non-blocking-findings) for the recommendation on that limitation.

## Version 14

2026-12-15 17:19:59 CET · M3 (anthropic/claude-opus-5-5) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 4, M3 (anthropic/claude-opus-5-5))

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

The sandbox gives each file as text, not as raw bytes. So `script:s547a5332` hashed the UTF-8 encoding of the text it was given.

A mismatch could therefore have come from the encoding rather than the file. A match cannot: all four results equal the independently sealed values in `provenance/phase1-sealed-kepler-5.md`. Re-encoding the text therefore reproduced these files' bytes exactly, and the comparison stands as a byte-exact pass.

The same reasoning covers the evaluator digest in the same run, which equals `3b2e054370fe` (see [Nothing in the build changed](#nothing-in-the-build-changed)). This settles the concern raised at the table (#3c54) for these inputs, and it needs no open decision.

### Recorded kernel comparison

`reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 57–78) compares the library rebuilt in the clean checkout with the library used for the sealed analysis:

- **Whole-library hashes:** they differ. This agrees with the lack of byte-for-byte reproducibility documented in `provenance/phase1-sealed-kepler-5.md` (lines 45–61).
- **Filtered `cuobjdump` output:** after the documented filters were applied, the two libraries matched line for line, with 2,517 lines of SASS and 1,006 lines of PTX.

This is a reported comparison of the two library artifacts. It is not an independent observation of which instructions ran during the sealed analysis. `script:s547a5332` independently recomputed the four repository-file hashes above but did not repeat the binary comparison. The brief asks only that this comparison be read, so no finding is raised.

## Version 15

2026-12-15 17:20:17 CET · M3 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 3, M3 (anthropic/claude-opus-5-5))

### Carried-over non-blocking findings

As the brief specifies, the non-blocking findings of the previous review (`reviews/2026-12-14-kepler-5-followup/record/result.md` and `reviews/2026-12-14-kepler-5-followup/record/notes.md`) stay as they are and do not withhold assent. They are listed here as the previous review recorded them; this review has not re-adjudicated them or rechecked their code locations. This narrow follow-up identified no new non-blocking findings.

| ID | Location (as recorded by the previous review) | Summary | Source in previous review |
|---|---|---|---|
| `N4-a` | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | Re-deriving the summary from `EvaluationRow` records after opening has no dedicated command or test. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 333, 804) |
| `N11-a` | `src/transitsieve/analysis/read.py`, `COLUMNS` | The flux error is always read from `PDCSAP_FLUX_ERR`, whatever `read.flux` says. This agrees with `kepler-5`'s `PDCSAP_FLUX`. It would mismatch if a future method set `flux = "SAP_FLUX"`. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 543) |
| `N11-b` | `src/transitsieve/analysis/prep.py`, `clip_upward` | The running-median width `window_cadences=25` is a code constant, not a `[preprocess]` key in the method TOML. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 561) |
| `N11-c` | `src/transitsieve/analysis/variability.py`, `remove` | The box model is charged a fixed `2 * 3` parameters. The per-quarter sine is charged `2 * 2n` per quarter. The docstring does not state that this asymmetry is deliberate. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 581) |
| `N11-d` | `src/transitsieve/analysis/bls.cu`, `fit_periods` (`fits[64]`) | `fits[lane]` and `orders[lane]` assume `blockDim.x <= 64`. Only the single launch site enforces this; no shared `constexpr` does. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 618) |
| `N11-e` | `src/transitsieve/analysis/search.py`, `merge_aliases` | When a weaker candidate `c` is folded into its host, only `c`'s own period, epoch and SDE are appended. Repeats already recorded in `c.aliases` are dropped. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 670) |
| `N12-a` | `tests/test_analysis.py`, `test_golden_output_is_frozen` | No golden test separates `kepler-5` from `kepler-4`. A regression in `sde_threshold` between 9.5 and 10 would still pass the golden set. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 737–740) |

The open decision formerly listed here has moved to its own section, [Open decisions](#open-decisions), as the table agreed for the outline. The pointer in [Nothing in the build changed](#nothing-in-the-build-changed) should be updated to read "See decision **OD1** under [Open decisions](#open-decisions)".

## Open decisions

**OD1. Direct verification of the reviews-only commit range (`53d0bbd1d767`..`f81893def229`).**

- **Context:** The repository interface in this room exposes only the tree at `f81893def229`. It has no commit log and no diff against `53d0bbd1d767`. `reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that the later commits touch only `reviews/`. `script:s547a5332` confirms that the four build and method file hashes and the evaluator digest `3b2e054370fe` match their recorded values. Those matches cover only the inputs the brief names. They do not show that no other path outside `reviews/` changed.
- **Options:**
  - **(a) Accept as non-blocking:** Rely on the exact matches from `script:s547a5332` for every build, dependency, method and evaluator input the brief names.
  - **(b) Withhold assent:** Require a committed listing of `git diff --name-only 53d0bbd1d767..f81893def229` before assent.
- **Recommendation:** Choose **(a)**. The brief defines "nothing in the build changed" through exactly these hashes and this digest, and all of them match. As a sanity check, the operator should run `git diff --name-only 53d0bbd1d767..f81893def229` locally before invoking `transitsieve evaluate --open`, and should stop if any path outside `reviews/` appears.
- **Note:** An earlier draft also cited a runtime guard, `build_differs` in `src/transitsieve/evaluate/run.py`. Nobody at the table confirmed reading that function at the pin (#cfdb), so this review makes no claim about it, under criterion 7.

## Version 16

2026-12-15 17:20:22 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 3, M3 (anthropic/claude-opus-5-5))

**ASSENT** at pinned commit `f81893def229`.

The previous follow-up review left three required changes open (`reviews/2026-12-14-kepler-5-followup/record/result.md`, section "Verdict"). All three are resolved. Every build, dependency, method and evaluator input the brief names matches its recorded value at `f81893def229`:

- **Required change 1 (clean CUDA log):** Resolved. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2 (hashes and kernel comparison):** Resolved. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3 (item 11 and item 12 carryover):** Resolved; the entry falls away. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Unchanged build:** The evaluator digest (`3b2e054370fe`) and all four build and method file hashes match at `f81893def229`, per `script:s547a5332`. See [Nothing in the build changed](#nothing-in-the-build-changed).

The following do not withhold assent:

- the carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`), listed in [Non-blocking findings](#non-blocking-findings);
- open decision `OD1`, in [Open decisions](#open-decisions). Its recommendation is option (a), with the operator's local `git diff --name-only 53d0bbd1d767..f81893def229` check before opening.

Method version `kepler-5` (`config/method-kepler-5.toml`) is cleared for freeze at `f81893def229`. Its sealed Phase 1 split may now be opened once by `transitsieve evaluate --open`.

## Version 17

2026-12-15 17:20:40 CET · M3 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 4, M3 (anthropic/claude-opus-5-5))

### Carried-over non-blocking findings

As the brief specifies, the previous review's non-blocking findings stay as they are and do not withhold assent. Their source is `reviews/2026-12-14-kepler-5-followup/record/result.md` and `reviews/2026-12-14-kepler-5-followup/record/notes.md`. They are listed here as the previous review recorded them. This review has not re-adjudicated them or rechecked their code locations. This narrow follow-up identified no new non-blocking findings.

| ID | Location (as recorded by the previous review) | Summary | Source in previous review |
|---|---|---|---|
| `N4-a` | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | No dedicated command or test re-derives the summary from `EvaluationRow` records after opening. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 333, 804) |
| `N11-a` | `src/transitsieve/analysis/read.py`, `COLUMNS` | The flux error is always read from `PDCSAP_FLUX_ERR`, whatever `read.flux` says. This agrees with `kepler-5`'s `PDCSAP_FLUX`. It would mismatch if a future method set `flux = "SAP_FLUX"`. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 543) |
| `N11-b` | `src/transitsieve/analysis/prep.py`, `clip_upward` | The running-median width `window_cadences=25` is a code constant. It is not a `[preprocess]` key in the method TOML. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 561) |
| `N11-c` | `src/transitsieve/analysis/variability.py`, `remove` | The box model is charged a fixed `2 * 3` parameters. The per-quarter sine is charged `2 * 2n` per quarter. The docstring does not state that this asymmetry is deliberate. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 581) |
| `N11-d` | `src/transitsieve/analysis/bls.cu`, `fit_periods` (`fits[64]`) | `fits[lane]` and `orders[lane]` assume `blockDim.x <= 64`. Only the single launch site enforces this; no shared `constexpr` does. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 618) |
| `N11-e` | `src/transitsieve/analysis/search.py`, `merge_aliases` | When a weaker candidate `c` is folded into its host, only `c`'s own period, epoch and SDE are appended. Repeats already recorded in `c.aliases` are dropped. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (line 670) |
| `N12-a` | `tests/test_analysis.py`, `test_golden_output_is_frozen` | No golden test separates `kepler-5` from `kepler-4`. A regression in `sde_threshold` between 9.5 and 10 would still pass the golden set. | `reviews/2026-12-14-kepler-5-followup/record/result.md` (lines 737–740) |

### Open decisions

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

## Version 18

2026-12-15 17:20:46 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 4, M3 (anthropic/claude-opus-5-5))

**ASSENT** at pinned commit `f81893def229`.

The previous follow-up review left three required changes open, as recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md`, section "Verdict". All three are resolved. At `f81893def229`, every build, dependency, method and evaluator input that the brief names matches its recorded value.

- **Required change 1 (clean CUDA log):** Resolved. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2 (hashes and kernel comparison):** Resolved. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3 (item 11 and item 12 carryover):** Resolved, and the entry falls away. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Unchanged build:** At `f81893def229`, the evaluator digest (`3b2e054370fe`) and all four build and method file hashes match, per `script:s547a5332`. See [Nothing in the build changed](#nothing-in-the-build-changed).

The following do not withhold assent:

- The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are listed in [Non-blocking findings](#non-blocking-findings).
- Open decision `OD1` appears under "Open decisions" within [Non-blocking findings](#non-blocking-findings). It recommends option (a): before opening, the operator runs `git diff --name-only 53d0bbd1d767..f81893def229` locally and stops if any path outside `reviews/` appears.

Method version `kepler-5` (`config/method-kepler-5.toml`) is cleared for freeze at `f81893def229`. Its sealed Phase 1 split may now be opened once by `transitsieve evaluate --open`.

## Version 19

2026-12-15 17:21:38 CET · M1 (google/gemini-4-neon) · changed: Required change 2: the hashes and the kernel

### Required change 2: the hashes and the kernel (rev. 5, M1 (google/gemini-4-neon))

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

## Version 20

2026-12-15 17:21:54 CET · M1 (google/gemini-4-neon) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 5, M1 (google/gemini-4-neon))

### Verified build, method, and evaluator inputs

At `f81893def229`, the single recomputation run `script:s547a5332` produced the evaluator digest `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md` (“The frozen method”). The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md`; the full values appear in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel). The method configuration hash also matches “The frozen method” in `preregistrations/phase1/2026-12-14.md`.

The filename convention was checked before the run against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 **basename**, not its repository-relative path, followed by one NUL byte and the file’s raw bytes. It takes the first 12 hexadecimal digits of the resulting digest. The exact ordered input list for `script:s547a5332` was:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

### Reported commit history and verification limit

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that commits after `53d0bbd1d767` touch only `reviews/`. The repository interface in this room exposes only the pinned tree at `f81893def229`, not the commit log or per-commit diffs against `53d0bbd1d767`.

The matching hashes and evaluator digest verify every build, dependency, method, and evaluator input named by the brief. They do not exclude changes to other build or test files outside that list, and they do not verify that each intervening commit between `53d0bbd1d767` and `f81893def229` was confined to `reviews/`. That verification limit and its options—accepting the verified inputs as non-blocking or requiring a committed changed-path listing before opening—are recorded as decision **OD1** in [Open decisions](#open-decisions).

## Version 21

2026-12-15 17:22:31 CET · M1 (google/gemini-4-neon) · changed: Non-blocking findings

### Non-blocking findings (rev. 5, M1 (google/gemini-4-neon))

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

## Version 22

2026-12-15 17:22:41 CET · M1 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 5, M1 (google/gemini-4-neon))

**ASSENT** at pinned commit `f81893def229`.

The previous follow-up review left three required changes open, as recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md`, section "Verdict". All three are resolved. At `f81893def229`, every build, dependency, method and evaluator input that the brief names matches its recorded value.

- **Required change 1 (clean CUDA log):** Resolved. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2 (hashes and kernel comparison):** Resolved. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3 (item 11 and item 12 carryover):** Resolved, and the entry falls away. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Unchanged build:** At `f81893def229`, the evaluator digest (`3b2e054370fe`) and all four build and method file hashes match, per `script:s547a5332`. See [Nothing in the build changed](#nothing-in-the-build-changed).

The following do not withhold assent:

- The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are listed in [Non-blocking findings](#non-blocking-findings).
- Open decision `OD1` ([Open decisions](#open-decisions)) recommends option (a): before opening, the operator runs `git diff --name-only 53d0bbd1d767..f81893def229` locally and stops if any path outside `reviews/` appears.

Method version `kepler-5` (`config/method-kepler-5.toml`) is cleared for freeze at `f81893def229`. Its sealed Phase 1 split may now be opened once by `transitsieve evaluate --open`.

## Version 23

2026-12-15 17:22:53 CET · M1 (google/gemini-4-neon) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 6, M1 (google/gemini-4-neon))

### Verified build, method, and evaluator inputs

At `f81893def229`, the single recomputation run `script:s547a5332` produced the evaluator digest `3b2e054370fe`, matching `preregistrations/phase1/2026-12-14.md` (“The frozen method”). The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md`; the full values appear in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel). The method configuration hash also matches “The frozen method” in `preregistrations/phase1/2026-12-14.md`.

The filename convention was checked before the run against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 **basename**, not its repository-relative path, followed by one NUL byte and the file’s raw bytes. It takes the first 12 hexadecimal digits of the resulting digest. The exact ordered input list for `script:s547a5332` was:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

### Reported commit history and verification limit

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that commits after `53d0bbd1d767` touch only `reviews/`. The repository interface in this room exposes only the pinned tree at `f81893def229`, not the commit log or per-commit diffs against `53d0bbd1d767`.

The matching hashes and evaluator digest verify every build, dependency, method, and evaluator input named by the brief. They do not exclude changes to other build or test files outside that list, and they do not verify that each intervening commit between `53d0bbd1d767` and `f81893def229` was confined to `reviews/`. That verification limit and its options—accepting the verified inputs as non-blocking or requiring a committed changed-path listing before opening—are recorded as decision **OD1** in the Open decisions section.

## Version 24

2026-12-15 17:23:01 CET · M1 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 6, M1 (google/gemini-4-neon))

**ASSENT** at pinned commit `f81893def229`.

The previous follow-up review left three required changes open, as recorded in `reviews/2026-12-14-kepler-5-followup/record/result.md`, section "Verdict". All three are resolved. At `f81893def229`, every build, dependency, method and evaluator input that the brief names matches its recorded value.

- **Required change 1 (clean CUDA log):** Resolved. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2 (hashes and kernel comparison):** Resolved. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3 (item 11 and item 12 carryover):** Resolved, and the entry falls away. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **Unchanged build:** At `f81893def229`, the evaluator digest (`3b2e054370fe`) and all four build and method file hashes match, per `script:s547a5332`. See [Nothing in the build changed](#nothing-in-the-build-changed).

The following do not withhold assent:

- The carried-over non-blocking findings (`N4-a`, `N11-a` to `N11-e`, `N12-a`) are listed in [Non-blocking findings](#non-blocking-findings).
- Open decision `OD1` (in the Open decisions section above) recommends option (a): before opening, the operator runs `git diff --name-only 53d0bbd1d767..f81893def229` locally and stops if any path outside `reviews/` appears.

Method version `kepler-5` (`config/method-kepler-5.toml`) is cleared for freeze at `f81893def229`. Its sealed Phase 1 split may now be opened once by `transitsieve evaluate --open`.

## Version 25

2026-12-15 17:23:28 CET · M2 (openai/gpt-6.2-sol) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 7, M2 (openai/gpt-6.2-sol))

### Build and evaluator inputs at the pin

At `f81893def229`, `script:s547a5332` recomputed the evaluator digest as `3b2e054370fe`, matching “The frozen method” in `preregistrations/phase1/2026-12-14.md`. The same run recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md` and the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45). The method configuration hash also matches the preregistration. The full values and the run’s text-to-bytes limitation are recorded in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

Before the run, the filename convention was checked against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 **basename** (not its repository-relative path), one NUL byte, and the file’s bytes. It returns the first 12 hexadecimal digits of the resulting digest. The exact ordered inputs to `script:s547a5332` were:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

### What the commit-range evidence does not establish

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that commits after `53d0bbd1d767` touch only `reviews/`. The repository interface exposes the pinned tree, not the intervening history, so that report has not been independently verified. The matching hashes support applying the clean CUDA log to the pin for the inputs checked; they do not establish that other build or test files were unchanged.

An endpoint check with `git diff --name-only 53d0bbd1d767 f81893def229` can reveal net changes outside `reviews/`, but it cannot reveal a change later reverted. Verifying the stronger reviews-only history claim requires inspecting changed paths for each intervening commit against its parent. See OD1 in [Open decisions](#open-decisions) for the recommendation on applying the log at the pin.

*Cross-reference edit: use “Build and evaluator inputs at the pin” as the section title and update inbound links to `#build-and-evaluator-inputs-at-the-pin`.*

## Version 26

2026-12-15 17:23:39 CET · M2 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 7, M2 (openai/gpt-6.2-sol))

The log closes the missing-evidence finding at `53d0bbd1d767`, but its applicability at `f81893def229` is not yet established.

- **Required change 1:** The clean CUDA log is verified at `53d0bbd1d767`. Applying it at the freeze pin remains open. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2:** Resolved. All four SHA-256 values match the provenance note, and the recorded kernel comparison was read. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3:** The carryover entry falls away. Item 11 records no blocker, and item 12 adds no independent blocker beyond its dependency on the clean log. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).

For [Open decisions](#open-decisions) item OD1, require a changed-path record before assent rather than an operator check after assent. The matching hashes and evaluator digest (`script:s547a5332`) verify the named inputs, not the full change range. The [Non-blocking findings](#non-blocking-findings) do not affect this verdict.

**REQUIRED CHANGES at `f81893def229`.** Add `reviews/2026-12-14-kepler-5-followup/evidence/changed-paths.md` (new), recording the commits in `53d0bbd1d767..f81893def229` and the paths changed by each against its parent. The record must establish that changes were confined to `reviews/` for the earlier clean CUDA log to carry forward on that basis. If it shows a path outside `reviews/`, assess that change before relying on the log. Do not run `transitsieve evaluate --open` before assent.

## Version 27

2026-12-15 17:23:53 CET · M2 (openai/gpt-6.2-sol) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 8, M2 (openai/gpt-6.2-sol))

### Build and evaluator inputs at the pin

Before the recomputation, the filename convention was checked against `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57). In sorted path order, the function feeds SHA-256 each file’s UTF-8 basename (not its repository-relative path), one NUL byte, and the file’s bytes. It returns the first 12 hexadecimal digits. The exact ordered inputs to `script:s547a5332` were:

1. `src/transitsieve/evaluate/__init__.py`
2. `src/transitsieve/evaluate/eligibility.py`
3. `src/transitsieve/evaluate/intervals.py`
4. `src/transitsieve/evaluate/match.py`
5. `src/transitsieve/evaluate/references.py`
6. `src/transitsieve/evaluate/run.py`

At `f81893def229`, `script:s547a5332` returned `3b2e054370fe`, matching “The frozen method” in `preregistrations/phase1/2026-12-14.md`. The same run recomputed the hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`. All four match `provenance/phase1-sealed-kepler-5.md` and the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45). The method configuration hash also matches the preregistration. The full values and the run’s text-to-bytes limitation are recorded in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

### Limits of the commit-range evidence

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that the commits in `53d0bbd1d767..f81893def229` touch only `reviews/`. The repository interface exposes the pinned tree, not the intervening history, so this review has not independently verified that report. The matching hashes and evaluator digest verify the named inputs, not whether other build or test files changed.

An endpoint comparison can show net changed paths but cannot reveal a change that was later reverted. To verify the reviews-only history claim before carrying the clean CUDA log forward on that basis, inspect each intervening commit’s changed paths against its parent. See [Verdict](#verdict) for the required evidence record.

## Version 28

2026-12-15 17:24:01 CET · M2 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 8, M2 (openai/gpt-6.2-sol))

The clean CUDA log is verified at `53d0bbd1d767`, but required change 1 remains open at the freeze pin: the log’s applicability to `f81893def229` has not been established. Required change 2 is resolved by the matching hashes (`script:s547a5332`) and the [recorded kernel comparison](#required-change-2-the-hashes-and-the-kernel). Required change 3 falls away: [item 11 records no blocker, and item 12 adds none independent of the clean log](#required-change-3-findings-of-items-11-and-12). The [Non-blocking findings](#non-blocking-findings) do not affect the verdict.

**REQUIRED CHANGES at `f81893def229`.** Add `reviews/2026-12-14-kepler-5-followup/evidence/changed-paths.md` (new), listing each commit in `53d0bbd1d767..f81893def229` and the paths it changed against its parent. As explained in [Nothing in the build changed](#nothing-in-the-build-changed), the matching hashes and evaluator digest verify the named inputs, not the full commit range. Use the record to verify that changes were confined to `reviews/`; if it shows any path outside `reviews/`, assess its effect on the clean CUDA evidence before carrying the log forward. Do not run `transitsieve evaluate --open` before assent.

## Version 29

2026-12-15 17:24:22 CET · M3 (anthropic/claude-opus-5-5) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 9, M3 (anthropic/claude-opus-5-5))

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

At `f81893def229`, `script:s547a5332` returned `3b2e054370fe`. This matches "The frozen method" in `preregistrations/phase1/2026-12-14.md`.

The same run recomputed the hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh` and `uv.lock`. All four match two records:

- `provenance/phase1-sealed-kepler-5.md`;
- the clean-checkout hash table in `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md` (lines 38–45).

The method configuration hash also matches the preregistration. The full values and the run's text-to-bytes limitation are recorded in [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).

### Limits of the commit-range evidence

`reviews/2026-12-14-kepler-5-followup/record/notes.md` (lines 55–56) reports that the commits in `53d0bbd1d767..f81893def229` touch only `reviews/`. The repository interface exposes the pinned tree, not the intervening history, so this review has not independently verified that report.

The matching hashes and evaluator digest verify every build, dependency, method and evaluator input the brief names. They do not show whether other paths outside `reviews/` changed. The brief defines "nothing in the build changed" through exactly these hashes and this digest, so this gap does not withhold assent. It is listed as decision OD1, with a recommendation and an operator check before opening, in [Open decisions](#open-decisions).

## Version 30

2026-12-15 17:24:31 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 9, M3 (anthropic/claude-opus-5-5))

The verdict follows the sections above. All three of the previous review's required changes are resolved, and the build inputs the brief names are unchanged at the pin.

- **Required change 1: resolved.** The clean-tree CUDA log at `53d0bbd1d767` names the commit and an empty `git status --porcelain`. It runs the golden tests of `kepler-1` to `kepler-5` and the CUDA checks, skips nothing, and ends with 154 passed and exit 0. See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2: resolved.** The SHA-256 hashes of these four files at `f81893def229` match `provenance/phase1-sealed-kepler-5.md` (`script:s547a5332`):
  - `config/method-kepler-5.toml`
  - `src/transitsieve/analysis/bls.cu`
  - `scripts/build-cuda.sh`
  - `uv.lock`

  The recorded kernel comparison was read as the brief asks. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3: falls away.** Item 11 records no blocking finding. Item 12's only open part, 12 (c), depended on the clean log and is resolved with required change 1. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **The build is unchanged at the pin.** The evaluator digest recomputed at `f81893def229` is `3b2e054370fe`, the value that `preregistrations/phase1/2026-12-14.md` fixes (`script:s547a5332`). This carries the clean log at `53d0bbd1d767` forward to the pin for every input the brief names. See [Nothing in the build changed](#nothing-in-the-build-changed).
- **The commit range was not checked directly.** The repository interface does not expose the intervening history. This gap is decided under OD1 with recommendation (a) and does not withhold assent. See [Open decisions](#open-decisions).
- **The non-blocking findings stay as they are.** `N4-a`, `N11-a` to `N11-e` and `N12-a` do not affect the verdict. See [Non-blocking findings](#non-blocking-findings).

### Before opening

The operator must run this command once, before invoking `transitsieve evaluate --open`:

`git diff --name-only 53d0bbd1d767..f81893def229`

- If any listed path lies outside `reviews/`, do not open the split. Treat that as voiding this assent and return the matter to review.
- If every path lies under `reviews/`, kepler-5's sealed Phase 1 split may be opened once.

**ASSENT for `f81893def229`.**

## Version 31

2026-12-15 17:24:42 CET · M3 (anthropic/claude-opus-5-5) · changed: Nothing in the build changed

### Nothing in the build changed (rev. 10, M3 (anthropic/claude-opus-5-5))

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

## Version 32

2026-12-15 17:24:50 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 10, M3 (anthropic/claude-opus-5-5))

The verdict follows the sections above. All three of the previous review's required changes are resolved, and the build inputs named in the brief are unchanged at the pin.

- **Required change 1: resolved.** The clean-tree CUDA log at `53d0bbd1d767` meets every check in the brief:
  - Its header names the commit and an empty `git status --porcelain`.
  - It runs the golden tests of `kepler-1` to `kepler-5` and the CUDA checks.
  - Nothing is skipped.
  - It ends with 154 passed and exit 0.

  See [Required change 1: the clean CUDA log](#required-change-1-the-clean-cuda-log).
- **Required change 2: resolved.** At `f81893def229`, the SHA-256 hashes of these four files match `provenance/phase1-sealed-kepler-5.md` (`script:s547a5332`):
  - `config/method-kepler-5.toml`
  - `src/transitsieve/analysis/bls.cu`
  - `scripts/build-cuda.sh`
  - `uv.lock`

  The recorded kernel comparison was read, as the brief asks. See [Required change 2: the hashes and the kernel](#required-change-2-the-hashes-and-the-kernel).
- **Required change 3: falls away.** Item 11 records no blocking finding. Item 12's only open part, 12 (c), depended on the clean log and is resolved with required change 1. See [Required change 3: findings of items 11 and 12](#required-change-3-findings-of-items-11-and-12).
- **The build is unchanged at the pin.** The evaluator digest recomputed at `f81893def229` is `3b2e054370fe` (`script:s547a5332`). This is the value fixed by `preregistrations/phase1/2026-12-14.md`. The match carries the clean log at `53d0bbd1d767` forward to the pin for every input the brief names. See [Nothing in the build changed](#nothing-in-the-build-changed).
- **The commit range was not checked directly.** The repository interface does not expose the intervening history. This gap is decision OD1 in the "Open decisions" part of this document. Its recommendation is option (a), and it does not withhold assent.
- **The non-blocking findings stay as they are.** `N4-a`, `N11-a` to `N11-e` and `N12-a` do not affect the verdict. See [Non-blocking findings](#non-blocking-findings).

### Before opening

Before invoking `transitsieve evaluate --open`, the operator must run this command once:

`git diff --name-only 53d0bbd1d767..f81893def229`

- If any listed path lies outside `reviews/`, do not open the split. That result voids this assent and returns the matter to review.
- If every listed path lies under `reviews/`, kepler-5's sealed Phase 1 split may be opened once.

**ASSENT for `f81893def229`.**

## Version 33

2026-12-15 17:26:01 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 11, M3 (anthropic/claude-opus-5-5))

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
