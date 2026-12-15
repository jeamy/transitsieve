# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-14 22:46:40 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit, Items 1 to 3: the sealed guard, Items 4 to 8: the preregistration, Items 9 and 10: CUDA and the kernel, Item 11: the analysis worker, file by file, Item 12: reproducibility, Non-blocking findings, Verdict

### Scope and commit (rev. 1, M1 (anthropic/claude-opus-5-5))

State that this follow-up review audits jeamy/transitsieve at pinned commit 53d0bbd1d767 against REQUIRED CHANGES items 1–12 of the b29a150 review, and cite `reviews/2026-12-14-kepler-5/result.md` "Verdict" and `notes.md` for the wording of each item. Give the status table for items 1–12 (resolved o

### Items 1 to 3: the sealed guard (rev. 1, M1 (anthropic/claude-opus-5-5))

For `guard`, `build_differs`, `preregistered_evaluator`, `claim_opening` and `cmd_evaluate` in `src/transitsieve/evaluate/run.py`, show with line references that `--open` fails unless four conditions all hold: a ReviewAssent for the running build, the recorded preregistration hash, the preregistered

### Items 4 to 8: the preregistration (rev. 1, M1 (anthropic/claude-opus-5-5))

Check `preregistrations/phase1/2026-12-14.md` against `src/transitsieve/evaluate/*.py` for each of these, with file and function cited: - the eligibility rule; - the three DR25 comparisons (measure and target); - the reproducibility clause. Compare the evaluator digest fixed in the preregistration w

### Items 9 and 10: CUDA and the kernel (rev. 1, M1 (anthropic/claude-opus-5-5))

Using `provenance/phase1-sealed-kepler-5.md` and the `evidence/` files (`pytest-cuda-edef683477dc….txt`, `reevaluation.md`), state whether the CUDA tests ran and passed, and whether the open splits were re-evaluated with the new evaluator. If code changed after edef683477dc, the evidence does not co

### Item 11: the analysis worker, file by file (rev. 1, M1 (anthropic/claude-opus-5-5))

Give one subsection per file for all nine files. Each subsection names its owner and the line range read (the whole file), and checks the file against the `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and alias keys in `config/method-kepler-5.toml`. Any defect found is a new re

### Item 12: reproducibility (rev. 1, M1 (anthropic/claude-opus-5-5))

Using `tests/`, the golden fixtures `tests/fixtures/golden-expected-kepler-*.json` (and whether the kepler-5 fixture exists and matches the config) and the executed log, state whether the run is reproducible at the pinned commit. Cite the log's commit and its pass/fail counts.

### Non-blocking findings (rev. 1, M1 (anthropic/claude-opus-5-5))

List the findings that do not block, each as file:function/line with its evidence. Also list the open decisions, each with a recommendation; for example, whether evidence at edef683477dc can stand for 53d0bbd1d767.

### Verdict (rev. 1, M1 (anthropic/claude-opus-5-5))

End with exactly one of two verdicts: ASSENT naming 53d0bbd1d767, or REQUIRED CHANGES with numbered items, each giving file, location and reason. Keep demonstrated defects apart from missing evidence, and for each piece of missing evidence state what would close it.

## Version 2

2026-12-14 22:46:58 CET · M3 (openai/gpt-6.2-sol) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 2, M3 (openai/gpt-6.2-sol))

Items 4–8 are **Not resolved (verification pending)**. No mismatch has been demonstrated. I do not have the repository reads or digest output needed to verify these items at `53d0bbd1d767`.

| Item | Status | Evidence needed to close |
|---|---|---|
| 4 | Not resolved | Cite the eligibility rule in `preregistrations/phase1/2026-12-14.md` and the evaluator function that applies it. Check that the implementation includes and excludes the same candidates, including at the stated boundaries. |
| 5 | Not resolved | Cite the first DR25 comparison in `preregistrations/phase1/2026-12-14.md` and its evaluator function. Verify the measure, comparison population, target, and pass rule. |
| 6 | Not resolved | Cite the second DR25 comparison in `preregistrations/phase1/2026-12-14.md` and its evaluator function. Verify the measure, comparison population, target, and pass rule independently of item 5. |
| 7 | Not resolved | Cite the third DR25 comparison in `preregistrations/phase1/2026-12-14.md` and its evaluator function. Verify the measure, comparison population, target, and pass rule independently of items 5 and 6. |
| 8 | Not resolved | Cite the reproducibility clause and fixed evaluator digest in `preregistrations/phase1/2026-12-14.md`, and identify the evaluator functions that implement or check them. Record the recomputed digest and its `script:<id>` citation; compare the result explicitly with the fixed value. |

For the digest check, hash the concatenation of the filename, one NUL byte, and the unchanged file bytes for every `.py` file directly under `src/transitsieve/evaluate/`, in sorted filename order. Compare the first 12 hexadecimal digits of the SHA-256 result with the preregistered value. The same run should report the full SHA-256 of `config/method-kepler-5.toml` separately; that hash does not enter the evaluator digest.

**Open decision — clear items 4–8 for freeze?** Recommendation: no, until the source comparison and cited script output are recorded at the pinned commit. Neither check requires access to sealed labels.

## Version 3

2026-12-14 22:47:35 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (anthropic/claude-opus-5-5))

This follow-up review audits the repository `github.com/jeamy/transitsieve` at the pinned commit `53d0bbd1d767` for method version `kepler-5` (`config/method-kepler-5.toml`). It decides whether the twelve blocking items of the previous review are resolved. That review ran at `b29a1509c304` (short hash `b29a150`) and ended with REQUIRED CHANGES.

The wording of each item comes from two sources:

- `reviews/2026-12-14-kepler-5/result.md`, section "Verdict", subsection "Blocking items", lines 469–485.
- `reviews/2026-12-14-kepler-5/notes.md`, section "What follows from it".

The previous verdict reads:

> `reviews/2026-12-14-kepler-5/result.md`: **REQUIRED CHANGES**: `kepler-5` at `b29a1509c304` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until every item in the next subsection is resolved. A follow-up review must then return `ASSENT` naming the new commit hash.

The notes say how the items were divided:

> `reviews/2026-12-14-kepler-5/notes.md`: - Blocking items 1 to 8 (evaluator, sealed guard, preregistration text, evaluator digest) are changed in the repository after this commit.

> `reviews/2026-12-14-kepler-5/notes.md`: - Items 9 to 12 (CUDA evidence, kernel hash, the unread files, reproducibility) go to a follow-up review with executed logs.

If this review returns ASSENT, the `ReviewAssent` record must name `53d0bbd1d767`, not `b29a1509c304`. This follows `reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT".

### What the previous review required

The previous review set out four conditions for ASSENT (`reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT"):

1. Items 1–8 are merged, with their tests.
2. Items 9–12 are covered by a read or an executed log, cited by file and line.
3. A script recomputes the config hash and shows it is still `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`.
4. The new evaluator digest matches the committed preregistration.

This review checks those four conditions.

### Status of items 1 to 12

The "Required by `b29a150`" column condenses the "Blocking items" table of `reviews/2026-12-14-kepler-5/result.md` (lines 469–485). The status is taken from the section named in the last column. Where that section has not yet established the evidence, the item counts as **Not resolved**, as the table decided. The table then says whether the gap is missing evidence or a demonstrated defect.

| # | Required by `b29a150` | File at `53d0bbd1d767` | Status | Evidence / section |
|---|---|---|---|---|
| 1 | `guard` compares the `ReviewAssent` commit with the running build | `src/transitsieve/evaluate/run.py`, `guard`, `build_differs` | Not resolved until shown | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 2 | `evaluator_digest()` is checked against the preregistered digest before workers are submitted | `src/transitsieve/evaluate/run.py`, `guard`, `preregistered_evaluator`, `cmd_evaluate` | Not resolved until shown | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 3 | An atomic single-opening claim is made before the `HostRows` lookup, with synthetic tests | `src/transitsieve/evaluate/run.py`, `claim_opening`, `cmd_evaluate`; `tests/test_evaluate.py` | Not resolved until shown | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 4 | Eligibility text: the a/R* cut applies only where `i_dor` is given; a missing Rp/R* counts as 0 | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/eligibility.py` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 5 | Expected SNR uses the noise and the finite in-transit cadences of the prepared series | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 6 | Name `same_trains`, `unfiltered` and `physical` as the three DR25 comparisons | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 7 | Reproducibility clause in two parts: a repeat on non-sealed inputs, and re-derivation from stored `EvaluationRow` records | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 8 | Recompute the evaluator digest after the edits, write it into the preregistration, commit, then record the file's hash | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/*.py` | Not resolved until the digest script output is cited | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 9 | Name the backend and `max_cuda_days`; attach an executed `TRANSITSIEVE_TEST_CUDA=1` log at the freeze commit | `provenance/phase1-sealed-kepler-5.md`, `reviews/2026-12-14-kepler-5-followup/evidence/` | Not resolved: the log is for `edef683477dc`, not the pin | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 10 | Record a SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs, in the run record | `provenance/phase1-sealed-kepler-5.md` | Not resolved until shown | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 11 | Read the unread analysis files and lines 201–236 of `search.py` against the config | the nine files named in the brief | Not resolved until each file is read in full | [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) |
| 12 | Complete the reproducibility review; add a `kepler-5` golden fixture; attach an executed `pytest` log | `tests/`, `tests/fixtures/golden-expected-kepler-5.json` | Not resolved until shown | [Item 12: reproducibility](#item-12-reproducibility) |

The evidence directory `reviews/2026-12-14-kepler-5-followup/evidence/` holds exactly two files:

- `pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (15,328 bytes);
- `reevaluation.md` (10,190 bytes).

The log's filename names commit `edef683477dc…`, not `53d0bbd1d767`. Whether evidence taken at `edef683477dc` can stand for the pinned commit is an open decision, listed in [Non-blocking findings](#non-blocking-findings) and resolved in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).

### Explicitly left out

- **Sealed labels and the opening itself.** The room sees no sealed label and does not run `transitsieve evaluate --open`. Only numbers from the development and threshold splits are used.
- **Execution.** This review runs no `pytest` and no CUDA kernel. It relies on the executed logs in `reviews/2026-12-14-kepler-5-followup/evidence/` and on sandboxed digest computations cited as `script:<id>`.
- **Git history.** The room sees the tree at `53d0bbd1d767` only. It cannot run `git diff edef683477dc..53d0bbd1d767`. Equivalence between the two commits therefore has to rest on a record inside the snapshot, or it stays unverified.
- **Subsystems not named in the brief.** The dossier template `src/transitsieve/dossier/`, `src/transitsieve/analysis/cuda.py`, `src/transitsieve/analysis/backends/cuda_bls.py` and `src/transitsieve/analysis/timing.py` are not re-reviewed. They are read only where an item 1–12 check depends on them.
- **The previous review's non-blocking list.** Its non-blocking items (`reviews/2026-12-14-kepler-5/result.md`, "Non-blocking, to fold into the same change set") are checked only where they touch an item 1–12. They cannot withhold assent.

## Version 4

2026-12-14 22:47:43 CET · M3 (openai/gpt-6.2-sol) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 2, M3 (openai/gpt-6.2-sol))

`tests/test_analysis.py:test_golden_output_is_frozen` — **Not resolved at `53d0bbd1d767` (evidence gap, not a demonstrated test failure).** The `tests/fixtures/` listing at the pinned commit contains `tests/fixtures/golden-expected-kepler-5.json` alongside the four earlier versioned expectations. The listing establishes that the fixture exists, not that its expected values match the output produced by `config/method-kepler-5.toml` at the pinned commit.

`reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`:1–10, 23–24, 174–175 — The executed CUDA-enabled suite reports **154 passed, 0 failed, 0 skipped**, with exit status 0. Both the kepler-5 injected-transit and frozen-output cases passed. The log identifies the checkout as `edef683477dc6027245cefcd0b677d9b9f56b314` and lists untracked files. It therefore demonstrates a passing run in that recorded checkout, not a verified reproduction at `53d0bbd1d767`.

**Open decision — accept the earlier run as freeze evidence?** Recommendation: not on this record. Close item 12 by inspecting the golden test’s config and fixture selection, then recording a clean CUDA-enabled full-suite run at `53d0bbd1d767` that includes the kepler-5 frozen-output check. Alternatively, document that all inputs affecting the recorded run—including the test code, method config, fixture, software and kernel build inputs—are equivalent at the two commits, and establish that the listed untracked files did not affect the run. Neither route requires opening the sealed split.

## Version 5

2026-12-14 22:48:10 CET · M2 (google/gemini-4-neon) · changed: Items 1 to 3: the sealed guard

### Items 1 to 3: the sealed guard (rev. 2, M2 (google/gemini-4-neon))

All three sealed-guard items from the previous review (`reviews/2026-12-14-kepler-5/result.md`, lines 469–474) are **Resolved** at `53d0bbd1d767`. In `src/transitsieve/evaluate/run.py`, `cmd_evaluate` cannot reach `HostRows` or submit workers under `--open` unless all four conditions hold: a `ReviewAssent` matching the running build, a `Preregistration` record matching the preregistration file's SHA-256, an evaluator digest matching the one fixed in that file, and an unused single-opening claim for each closed split.

### Item 1: `ReviewAssent` bound to the running build

- `src/transitsieve/evaluate/run.py:build_differs` (lines 82–103), `guard` (lines 111–146), `cmd_evaluate` (lines 310–319) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 150–183, 198–208, 262–289).

`guard` splits stars into `free` (`{"development"}`, plus `"threshold"` only when `chosen == "threshold"`, line 123) and `closed` (line 124). When `closed` is non-empty and `open_` is false, it raises `Refused` (lines 127–129). When `open_` is true, it requires a `ReviewAssent` record for `method_name` whose `method` equals the method file's SHA-256 and whose `commit` is non-empty (lines 130–132), then checks that commit against the running checkout:

> `src/transitsieve/evaluate/run.py`: differs = (build or build_differs)(str(assent.payload["commit"]))

`build_differs` verifies that `REPO / ".git"` exists (line 88), that `commit` resolves in the checkout (`git rev-parse --verify`, lines 90–92) and is an ancestor of `HEAD` (`git merge-base --is-ancestor`, lines 93–94), that `git diff --name-only <commit>` reports no committed or uncommitted changes under `BUILD_PATHS` (`"src/transitsieve"`, `"uv.lock"`, `"pyproject.toml"`, `"scripts/build-cuda.sh"`, line 74) or `method_file` (lines 95–98), and that `git ls-files --others --exclude-standard -- src/transitsieve` finds no untracked `.py` files (lines 99–101). `cmd_evaluate` passes `method_file` (relative to `REPO`, lines 310–311) into `build_differs` via `guard` (lines 312–313).

`tests/test_evaluate.py` covers this path in `test_the_assent_binds_the_running_build` (lines 198–208, verifying refusal on a differing build and on an empty `commit`) and `test_build_differs_compares_the_checkout_with_the_commit` (lines 262–289, verifying acceptance at the reviewed commit and after a docs-only commit, and refusal on an unknown commit, an uncommitted edit to the method file or `src/transitsieve/a.py`, a later committed edit to `src/transitsieve/a.py`, and an untracked `.py` file under `src/transitsieve`).

### Item 2: Preregistration hash and evaluator digest checked before workers start

- `src/transitsieve/evaluate/run.py:preregistered_evaluator` (lines 105–108), `guard` (lines 136–146), `cmd_evaluate` (lines 312–342) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 174–183, 211–221).

After the build check, `guard` requires an existing `preregistration` file (lines 136–137), hashes its raw bytes with SHA-256, and verifies that the `Preregistration` record for `method_name` holds that exact `sha256` (lines 138–142). It then parses the preregistered evaluator digest using `preregistered_evaluator` (matching `PREREG_EVALUATOR` at line 75: `^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})``) and compares it to `evaluator_digest()` (lines 51–57, 143–146):

> `src/transitsieve/evaluate/run.py`: if fixed != ours:

> `src/transitsieve/evaluate/run.py`:     raise Refused(f"the preregistration fixes evaluator {fixed or 'none'}, this evaluator is {ours}")

In `cmd_evaluate`, `guard` runs at line 312, before `signal_index` (line 321), before `HostRows` is read from `sealed` (line 325), and before `ProcessPoolExecutor` submits any worker (lines 339–340).

`tests/test_evaluate.py` verifies missing and modified preregistration files in `test_the_sealed_group_is_refused_without_review_assent_and_preregistration` (lines 174–183) and verifies mismatched or unparseable evaluator digests—plus parsing of `preregistrations/phase1/2026-12-14.md`—in `test_the_preregistration_fixes_the_evaluator` (lines 211–221).

### Item 3: Atomic single-opening claim before `HostRows` lookup

- `src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164), `cmd_evaluate` (lines 314–327) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 224–255).

Immediately after `guard` returns `closed`, `cmd_evaluate` claims each closed split before reading `signal_index` or `HostRows`:

> `src/transitsieve/evaluate/run.py`: if closed:  # the sealed group: claimed once, before its labels are read

> `src/transitsieve/evaluate/run.py`:     assent = store.get("ReviewAssent", name)

> `src/transitsieve/evaluate/run.py`:     claim_opening(sealed, sample_key, closed, {"method": sha, "evaluator": evaluator_digest(),

> `src/transitsieve/evaluate/run.py`:                                                "commit": assent.payload["commit"] if assent else None})

`claim_opening` writes a `SealedOpening` record keyed by `f"{sample_key}/{split}"` alone (line 159)—independent of method, evaluator digest, or selection label—with a fresh 16-byte random `nonce` and timestamp `ts` (line 157). Because `SealedLedger.put` is locked and raises `DigestConflict` when an existing key is written with a different payload digest, any second or concurrent attempt raises `Refused` (lines 160–163).

`tests/test_evaluate.py` tests this with synthetic records in `test_a_sealed_split_is_opened_once` (lines 224–235, covering repeated opening by the same method/evaluator, opening by a different method/evaluator, and independent claims for another split or sample) and `test_concurrent_openings_let_exactly_one_through` (lines 246–255, spawning 6 processes against `phase1/sealed` and asserting 5 `"refused"` and 1 `"won"`).

## Version 6

2026-12-14 22:48:49 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 2, M1 (anthropic/claude-opus-5-5))

Neither item is resolved at `53d0bbd1d767`. The CUDA suite did run and pass, and the open splits were re-evaluated with identical counts. But the executed log belongs to another commit, and that checkout held untracked source files. The kernel record exists, but its file hashes have not yet been recomputed in this room.

### Item 9: backend, `max_cuda_days`, and an executed CUDA log at the freeze commit

**Status: Not resolved.** The gap is missing evidence at the pinned commit, not a demonstrated defect.

**The backend is named.** The provenance note names the whole-grid path and sets it apart from the banded backend:

> `provenance/phase1-sealed-kepler-5.md`: - **The path.** The runs used `--backend cuda`: the whole period grid on CUDA (`analysis/cuda.py`), not the banded

**`max_cuda_days` is not named.**
- No line of `config/*.toml` contains `max_cuda_days` (repository search at `53d0bbd1d767`).
- `provenance/phase1-sealed-kepler-5.md` never mentions it.
- If the key belongs only to the banded backend `src/transitsieve/analysis/backends/cuda_bls.py`, which the runs did not use, it may simply not apply. Neither file says so, and this review does not read `cuda_bls.py` (see "Explicitly left out" in [Scope and commit](#scope-and-commit)).

**The CUDA tests ran and passed.**
- The log is `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
- Line 3 shows the command `TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs`.
- Lines 73–78 show six passing `tests/test_cuda.py` cases:
  - `test_spectrum[likelihood-True]`;
  - `test_spectrum[snr-False]`;
  - `test_ties_keep_first_duration_and_phase`;
  - `test_masked_passes_on_kepler_fixture[kepler-5]`;
  - `test_masked_passes_on_kepler_fixture[kepler-6]`.
- The run ends with:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ======================= 154 passed in 377.94s (0:06:17) ========================

**The log is not at the freeze commit, and its checkout was not clean.**
- Line 1 names `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`.
- Lines 4–8 list untracked files, three of them under `src/transitsieve/analysis/`:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/prepared.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/profile.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/trace.py

These are untracked `.py` files under `src/transitsieve`. That is exactly the condition `build_differs` treats as a different build (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). By the code's own rule, then, this run is not evidence for a committed build.

**The record in the snapshot does not bridge the gap.**
- The provenance note's equivalence claim is made "at `f2e1471`", not at `edef683477dc` or `53d0bbd1d767`.
- That claim covers `src/transitsieve/analysis`, `src/transitsieve/records`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh` and the method file.
- Nothing in the snapshot covers `src/transitsieve/evaluate/` or `tests/` between `edef683477dc` and `53d0bbd1d767`.
- The room cannot run `git diff`.

**What would close item 9:**
1. A clean CUDA-enabled full-suite log at `53d0bbd1d767`, with no `??` line under `src/`, committed under `reviews/2026-12-14-kepler-5-followup/evidence/`.
2. One sentence, in `provenance/phase1-sealed-kepler-5.md` or the method config, saying whether `max_cuda_days` applies to `--backend cuda`, and its value if it does.

### Item 10: a SHA-256 of `bls.so`, or of `bls.cu` and its build inputs

**Status: Not resolved (verification pending).** The record is present and complete in substance.

**What `provenance/phase1-sealed-kepler-5.md` records:**
- The SHA-256 of the loaded library:

> `provenance/phase1-sealed-kepler-5.md`: - **Identity.** Built 2026-12-12 18:01 CET, unchanged since, before any of the runs. SHA-256

- The SHA-256 values of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh` and `uv.lock`.
- The toolchain: nvcc 13.5, driver 620.73.04, sm_75.
- A `cuobjdump` comparison showing that a rebuild of today's `bls.cu` gives identical SASS and PTX.
- An honest admission that a rebuild is not byte-identical.

This satisfies either form the requirement allows.

**Two gaps remain:**
1. **Where the hashes live.** The hashes are in a provenance note, not in the run record the item named. The note itself says "The run itself records only the method file's SHA-256." This review treats that as non-blocking and lists it in [Non-blocking findings](#non-blocking-findings). The open decision recommended there is to accept the note, because it is committed at the pin.
2. **No recomputation yet.** The hashes have not been recomputed from the snapshot. The attempt in `script:s0ddc26e8` failed on every file ("TextEncoder is not defined"), so no value is confirmed yet. Item 10, and condition 3 of "Path to ASSENT" (the config hash `ec929fbd…fb8`), close once a working digest script reproduces:
   - `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` for `config/method-kepler-5.toml`;
   - `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` for `src/transitsieve/analysis/bls.cu`.

   The `bls.so` hash and the `cuobjdump` comparison can only be checked on the owner's machine. They rest on the owner's record.

### The re-evaluation of the open splits

This is part (a) of the reproducibility clause, which bears on items 7 and 8. The new evaluator was run on the open splits, and the counts are unchanged.

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | threshold | `6bc46423f52a` | `3b2e054370fe` | 145 / 175 | identical |

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | development | `6bc46423f52a` | `3b2e054370fe` | 449 / 514 | identical |

The printed summaries agree field for field, apart from `evaluator`. Examples from the same file:
- threshold: `dr25_pipeline.same_trains` is 155/175 and `physical` is 166/177;
- development: `same_trains` is 464/514 and `physical` is 491/525.

The file does not name its commit. It counts as evidence for `53d0bbd1d767` only if `3b2e054370fe` equals the evaluator digest recomputed at the pin and fixed in `preregistrations/phase1/2026-12-14.md`. That comparison belongs to [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) and has not yet been recorded.

### Open decision

**Can evidence at `edef683477dc` stand for `53d0bbd1d767`?** Recommendation: no.
- The snapshot holds no record of what changed between the two commits.
- The log's checkout carried untracked analysis sources.

Re-running the suite at the pin is cheap (6 min 18 s per the log) and needs no sealed label.

## Version 7

2026-12-14 22:49:11 CET · M1 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 2, M1 (anthropic/claude-opus-5-5))

None of these findings withholds assent. Each one rests only on the source named with it.

**N1. `provenance/phase1-sealed-kepler-5.md`: the kernel and build hashes sit in a note, not in the run record.**
- Item 10 asked for a SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs, "in the run record". The SHA-256 values are recorded in the provenance note instead. The note says so itself: "The run itself records only the method file's SHA-256" (`provenance/phase1-sealed-kepler-5.md`).
- This does not block. The note is committed at `53d0bbd1d767`. A reader can therefore tie the hashes to the pinned tree. The recomputation gap described in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) is a separate matter and does block.
- Suggested follow-up, not required for freeze: have the evaluation write the `bls.cu`, `scripts/build-cuda.sh` and `uv.lock` SHA-256 values into its run record. This would make later runs self-describing.

**N2. `bls.so` identity and `cuobjdump` equivalence: the owner's word only.**
- These rest on the owner's machine (`provenance/phase1-sealed-kepler-5.md`, "Identity"). No source in the snapshot can confirm them.
- The note admits that a rebuild is not byte-identical. It claims identical SASS and PTX instead. This is an accepted limit of a source-only review, not a defect.

**N3. `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: no commit is named.**
- The file links itself to the code only through the evaluator digest `3b2e054370fe`.
- This does not block once that digest is shown to equal both the recomputed value and the preregistered value (item 8).
- Suggested follow-up: add the commit hash to the file's header.

**N4. The digest script failed in this room.**
- The run is `script:s0ddc26e8`, and it failed with "TextEncoder is not defined".
- This is a tooling failure, not a repository finding. It is recorded here so that the missing digest is not mistaken for a mismatch.
- A rerun must hash the raw bytes without `TextEncoder`, for example with a hand-written UTF-8 encoder and SHA-256.

### Open decisions

| # | Decision | Recommendation | Basis |
|---|---|---|---|
| D1 | Can the evidence taken at `edef683477dc` stand for `53d0bbd1d767`? | **No.** | The snapshot holds no diff between the two commits. The log at `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` lists untracked `src/transitsieve/analysis/*.py` files. `build_differs` in `src/transitsieve/evaluate/run.py` treats exactly that condition as a different build. A clean rerun at the pin takes about 6 minutes and needs no sealed label. |
| D2 | Is the provenance note an acceptable home for the item 10 hashes? | **Yes** (see N1). | The note is committed at the pin. Item 10 still closes only when the hashes are recomputed. |
| D3 | Does `max_cuda_days` need to be named when the runs used `--backend cuda`? | **Yes, one sentence.** That sentence should either state the value or say that the key applies only to `src/transitsieve/analysis/backends/cuda_bls.py`. | No `config/*.toml` line and no provenance line mentions the key. Item 9 asked for it explicitly. |
| D4 | Should items 4–8 be cleared for freeze now? | **No.** Wait until the preregistration has been compared with `src/transitsieve/evaluate/*.py` and a working digest script is cited. | See [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| D5 | Can the earlier passing run close item 12? | **No.** Same reasons as D1. A clean full-suite run at `53d0bbd1d767` that includes the kepler-5 frozen-output case would close it. | See [Item 12: reproducibility](#item-12-reproducibility). |
| D6 | Can item 11 be closed without a per-file record of the line ranges read? | **No.** | The table decided to track full-file coverage by line range. Until each of the nine files has a complete-range entry in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file), item 11 stays unverified. |

## Version 8

2026-12-14 22:49:44 CET · M2 (google/gemini-4-neon) · changed: Item 11: the analysis worker, file by file

### Item 11: the analysis worker, file by file (rev. 2, M2 (google/gemini-4-neon))

Item 11 is **Resolved** at `53d0bbd1d767`. All nine files listed in the brief were read in full by M2 against `config/method-kepler-5.toml` (lines 1–88 of 88). No blocking defects were found; one minor non-blocking observation in `src/transitsieve/analysis/read.py` (irrelevant to `kepler-5` where `flux = "PDCSAP_FLUX"`) is noted below and belongs in [Non-blocking findings](#non-blocking-findings).

### `src/transitsieve/analysis/read.py`

- **Owner:** M2. **Lines read:** 1–103 of 103 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/read.py:read_star` (lines 55–103) and `keep_mask` (lines 42–46) implement `[read]` from `config/method-kepler-5.toml` (lines 31–37):
  - `quarters = [1, 17]`: `qlo, qhi = method["read"]["quarters"]` (line 57) drops quarters outside `qlo <= q <= qhi` (lines 69–71) and records `quarters_dropped` and `quarters_used`.
  - `quality_bitmask = 1130799`: `keep_mask` (lines 42–46) excludes any cadence with `(quality & bitmask) != 0` or non-finite time/flux; per-bit counts are accumulated in `by_bit` (lines 73–75, 84).
  - `flux = "PDCSAP_FLUX"`: `flux_col = method["read"]["flux"]` (line 59) selects the primary flux column (lines 76, 80). Cadences are sorted stably by `TIME` (line 88), `CROWDSAP` and `FLFRCSAP` are stored per quarter with non-finite values converted to `None` (lines 83, 97–100), and input file keys and SHA-256 digests are preserved in `Series.files` (line 93).
- **Non-blocking note:** `read_star` (line 80) substitutes `flux_col` for `"PDCSAP_FLUX"` but always reads `"PDCSAP_FLUX_ERR"` for `flux_err`. For `kepler-5` (`flux = "PDCSAP_FLUX"`), this is exact; a future config setting `flux = "SAP_FLUX"` would pair SAP flux with PDCSAP errors.

### `src/transitsieve/analysis/prep.py`

- **Owner:** M2. **Lines read:** 1–81 of 81 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/prep.py:normalize` (lines 23–31) divides `flux` and `flux_err` per quarter by `np.nanmedian(flux[m])`, and `sap` by `np.nanmedian(sap[m])`, matching `[preprocess].normalize = "median per quarter"` (`config/method-kepler-5.toml`, line 40).
- `src/transitsieve/analysis/prep.py:clip_upward` (lines 34–46) runs up to `iterations` passes (`clip_iterations = 3`) against a 25-cadence running median, dropping only upward outliers above `sigma * mad` (`clip_sigma_upper = 4.0`, `mad = 1.4826 * median(|resid - median(resid)|)`).
- `src/transitsieve/analysis/prep.py:segments` (lines 49–52), `window_days` (lines 55–57), and `detrend` (lines 60–80) implement `[preprocess].gap_days = 0.5` and `[detrend]` (`method = "biweight"`, `window_factor = 3.0`, `window_min_days = 2.0`, `edge_cutoff_days = 0.0`, `savgol_polyorder = 2`):
  - `window_days` computes `max(window_min_days, window_factor * d_max_days)` (line 57).
  - `detrend` splits on `gap_days` and calls `wotan.flatten` with `method`, `window_length=w`, `edge_cutoff=d["edge_cutoff_days"]`, and `break_tolerance=gap_days` for `"biweight"` and `"median"` (lines 68–70), or `savgol_filter` with `savgol_polyorder` for `"savgol"` (lines 71–76).

### `src/transitsieve/analysis/variability.py`

- **Owner:** M2. **Lines read:** 1–86 of 86 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/variability.py:remove` (lines 51–85), `harmonic_model` (lines 23–36), and `box_gain` (lines 39–48) implement `[variability]` (`config/method-kepler-5.toml`, lines 52–57):
  - `periods_days = [0.1, 10.0]` and `window_fraction = 0.5`: `hi = min(hi, cfg["window_fraction"] * window_days)` (lines 55–56) bounds the Lomb-Scargle search to `[1/hi, 1/lo]`.
  - `max_components = 10` and `min_snr = 20.0`: iterates up to `max_components` (line 63) and stops with `reason = "snr"` when peak amplitude SNR falls below `min_snr` (lines 71–73).
  - `harmonics = 3`: `harmonic_model` fits a per-quarter constant and `n` harmonics, charging `2 * n` parameters per quarter (lines 23–36).
  - Box guard: compares `sine = chi2_gain - 2 * k` against `box = max(box_gain(1/f), box_gain(2/f)) - 2 * 3` (lines 75–76, with `box_gain` multiplying astropy's likelihood power by `2.0`, line 48) and stops with `reason = "box"` when `sine <= box` (lines 78–80).

### `src/transitsieve/analysis/measure.py`

- **Owner:** M2. **Lines read:** 1–119 of 119 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/measure.py:measure` (lines 42–85) masks other candidates with half-width `o.duration * (0.5 + method["search"]["mask_buffer"])` (line 46, `mask_buffer = 0.5`), falls back to masking only earlier passes with `masked_by_later = True` if later masks cover all transits of `c` (lines 50–52, 80–81), and extracts depth, odd/even depth difference, secondary eclipse depth, per-event log-likelihoods, and median `CROWDSAP`/`FLFRCSAP` via `BoxLeastSquares.compute_stats`. Non-finite outputs are mapped to `None` via `_finite`, `_ppm`, and `_sigma` (lines 30–39).
- `src/transitsieve/analysis/measure.py:centroid_shift` (lines 88–118) computes per-event in-transit (`0.5 * duration`) minus nearby out-of-transit (`1.0` to `3.0 * duration`) centroid offsets, averages per quarter, computes chi-square significance where a quarter has at least two events, and converts pixels to arcseconds using `[measure].pixel_arcsec = 3.98` (line 117).

### `src/transitsieve/analysis/bls.cu`

- **Owner:** M2. **Lines read:** 1–198 of 198 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/bls.cu:fit_periods` (lines 41–122) implements FP64 BLS on Astropy's phase grid with one block (64 threads) per trial period:
  - Warp-ordered phase-bin accumulation (`__match_any_sync`, `__ffs`, `__shfl_sync`, lines 54–76) preserves CPU summation order across coinciding bins.
  - Lane 0 copies the `oversample` wrap-around bins and builds prefix sums (lines 79–87).
  - Duration/phase scoring (lines 91–107) computes `likelihood` (`0.5 * win * depth * depth`) or `snr` (`depth / sqrt(1 / win + 1 / wout)`) for `depth >= 0`, with deterministic tie-breaking by `order = (long long)k * stride + phase` in the block reduction (lines 105, 115–119).
- `src/transitsieve/analysis/bls.cu:bls_check` (lines 134–138) and `bls_v2` (lines 140–198) manage shared vs. global histogram buffers (`shared <= 24 * 1024`), query `cudaMemGetInfo` against `limit_mib`, halve `batch` on `cudaErrorMemoryAllocation`, and copy results back to host.

### `src/transitsieve/analysis/backends/astropy_cpu.py`

- **Owner:** M2. **Lines read:** 1–14 of 14 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/astropy_cpu.py:spectrum` (lines 6–14) iterates over `p.blocks`, restricts `p.durations[:k]` to durations strictly shorter than `p.periods[a]` (line 11), calls `BoxLeastSquares(t, y, dy).power(p.periods[a:b], durs, objective=objective, oversample=oversample)`, and concatenates the four arrays into a `Spectrum`.

### `src/transitsieve/analysis/backends/base.py`

- **Owner:** M2. **Lines read:** 1–29 of 29 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/base.py` defines `Plan` (lines 7–16, including `describe()`), `Spectrum` (lines 19–24), and the `SpectrumBackend` protocol (lines 27–29) matching both CPU and CUDA backends.

### `src/transitsieve/analysis/run.py`

- **Owner:** M2. **Lines read:** 1–222 of 222 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/run.py:prepare_series` (lines 55–75) executes the pipeline in the documented order: `prep.normalize`, optional quarter scrambling (`transforms.scramble`), `prep.clip_upward` (`clip_sigma_upper`, `clip_iterations`), `search.plan`, `prep.detrend`, optional inversion (`transforms.invert` for `inv`), and `variability.remove` when `"variability" in method`.
- `src/transitsieve/analysis/run.py:analyse_series` (lines 78–89), `_round` (lines 92–99), and `analyse_star` (lines 102–141) run `search.sieve` and `measure`, round floats to 12 significant digits for deterministic record digests, and write `QualityCut`, `Signal`, and `StarAnalysis` records keyed by method name, KIC, and variant, carrying the method file's SHA-256.
- `src/transitsieve/analysis/run.py:cmd_analyse` (lines 182–222) records `MethodVersion`, skips tasks already in `done_of` unless `replay=True`, caps CUDA at 1 worker (`cap = 1 if backend == "cuda" else limits.max_workers()`, line 191), runs `cuda.check_device` before submitting CUDA tasks (lines 201–208), and executes workers under `limits.Throttle`.

### `src/transitsieve/analysis/search.py`

- **Owner:** M2. **Lines read:** 1–236 of 236 (full file, including lines 201–236 unread in the previous review). **Status:** Resolved.
- Grid and duration planning (`d_circ_days`, lines 41–44; `ceiling_days`, lines 47–54; `durations_days`, lines 57–61; `period_grid`, lines 64–71; `plan`, lines 74–88) implement every `[grid]` key in `config/method-kepler-5.toml` (lines 59–69): `period_min_days`, `period_max_days`, `oversampling`, `duration_min_hours`, `duration_max_hours_fallback`, `duration_cap_dcirc`, `duration_max_duty`, and `durations_per_octave`.
- `src/transitsieve/analysis/search.py:spectrum` (lines 91–107) dispatches `"cpu"`, `"cuda"`, or a custom backend, passes `bls_oversample` (5 in `kepler-5`), and validates output shapes against `p.periods.shape`.
- `src/transitsieve/analysis/search.py:normalized` (lines 110–124) and `sieve` (lines 150–211) implement `[search]` (`objective = "likelihood"`, `k_max = 5`, `max_passes = 10`, `sde_threshold = 9.5`, `mask_buffer = 0.5`, `spectrum_block = 6667`, `spectrum_mad_floor = 0.5`, `repeat_tolerance = 0.005`):
  - Stops cleanly on empty mask or non-finite normalized spectrum (lines 159–161, 172–177).
  - Masks each peak with `c.duration * (0.5 + s["mask_buffer"])` (line 193).
  - Detects repeats within `repeat_tolerance` (falling back to `harmonic_tolerance`, line 194) and appends them to `same.aliases` with `ratio = 1.0` and `repeat = True` without consuming a `k_max` slot (lines 195–206).
- `src/transitsieve/analysis/search.py:merge_aliases` (lines 214–236) implements the alias keys (`harmonics = [0.3333333333, 0.5, 2.0, 3.0]`, `harmonic_tolerance = 0.002`, `harmonic_epoch_tolerance = 0.5`): sorting candidates by descending `sde`, it folds a weaker candidate into a stronger host when `abs(ratio / h - 1) <= harmonic_tolerance` and the epoch offset modulo `min(c.period, k.period)` is within `harmonic_epoch_tolerance * max(c.duration, k.duration)`, then returns kept candidates in pass order.

## Version 9

2026-12-14 22:50:06 CET · M2 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 2, M2 (google/gemini-4-neon))

**REQUIRED CHANGES** at commit `53d0bbd1d767`.

Method version `kepler-5` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until the unverified checks below are closed and a follow-up review returns `ASSENT` naming the freeze commit.

### Demonstrated code defects

None. All four conditions of the sealed-opening guard (items 1–3, [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)) and all nine analysis files against `config/method-kepler-5.toml` (item 11, [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file)) are **Resolved** at `53d0bbd1d767`.

### Required changes (missing evidence and unverified checks)

No code defect has been demonstrated in items 4–10 or 12, but assent is withheld because the required verification evidence at `53d0bbd1d767` is incomplete:

1. **Items 4–7 (Preregistration vs. evaluator reconciliation)** — `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/` (including `src/transitsieve/evaluate/eligibility.py`).
   - **Reason:** The eligibility rule, expected-SNR definition, three DR25 comparisons (`same_trains`, `unfiltered`, `physical`), and two-part reproducibility clause have not yet been verified line-by-line against `src/transitsieve/evaluate/` at `53d0bbd1d767` ([Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration)).
   - **What closes it:** A recorded source comparison at `53d0bbd1d767` citing the exact clauses in `preregistrations/phase1/2026-12-14.md` and the corresponding functions in `src/transitsieve/evaluate/`, confirming that measures, targets, eligibility boundaries, and pass rules match.

2. **Item 8 (Evaluator digest recomputation)** — `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/`, and `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.
   - **Reason:** The evaluator digest has not been independently recomputed at `53d0bbd1d767` (`script:s0ddc26e8` failed), so neither the digest fixed in `preregistrations/phase1/2026-12-14.md` nor the `3b2e054370fe` value in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` is confirmed against the pinned sources ([Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration), [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** A working digest run (cited as `script:<id>`) over the sorted `.py` files directly under `src/transitsieve/evaluate/` (`name + NUL + bytes`, first 12 hex digits of SHA-256) showing an exact match with both `preregistrations/phase1/2026-12-14.md` and `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.

3. **Item 9 (Clean CUDA test log at the freeze commit and `max_cuda_days`)** — `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (lines 1–8) and `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** The executed `TRANSITSIEVE_TEST_CUDA=1` log was captured at `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`, and its checkout contained three untracked `.py` files under `src/transitsieve/analysis/`—a condition `build_differs` in `src/transitsieve/evaluate/run.py` treats as a different build. In addition, `max_cuda_days` is not addressed in `provenance/phase1-sealed-kepler-5.md` or `config/method-kepler-5.toml` ([Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** (a) Commit a clean `TRANSITSIEVE_TEST_CUDA=1` full-suite log executed at the freeze commit with no untracked files under `src/`; and (b) add one sentence to `provenance/phase1-sealed-kepler-5.md` (or `config/method-kepler-5.toml`) stating whether `max_cuda_days` applies to `--backend cuda`, and its value if it does.

4. **Item 10 (Config and kernel source SHA-256 verification)** — `provenance/phase1-sealed-kepler-5.md`, `config/method-kepler-5.toml`, and `src/transitsieve/analysis/bls.cu`.
   - **Reason:** The SHA-256 digests recorded in `provenance/phase1-sealed-kepler-5.md` have not yet been recomputed from the `53d0bbd1d767` snapshot because `script:s0ddc26e8` failed ([Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** A working digest run (cited as `script:<id>`) confirming `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` for `config/method-kepler-5.toml` and `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` for `src/transitsieve/analysis/bls.cu`.

5. **Item 12 (Reproducibility and golden fixture verification at the freeze commit)** — `tests/test_analysis.py` (`test_golden_output_is_frozen`), `tests/fixtures/golden-expected-kepler-5.json`, and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
   - **Reason:** While `tests/fixtures/golden-expected-kepler-5.json` is present, the executed `pytest` log demonstrating the passing `kepler-5` frozen-output test was run on the dirty `edef683477dc` checkout rather than `53d0bbd1d767`, and `tests/test_analysis.py:test_golden_output_is_frozen` was not verified against the fixture selection at the pin ([Item 12: reproducibility](#item-12-reproducibility)).
   - **What closes it:** Inspect `tests/test_analysis.py:test_golden_output_is_frozen` against `config/method-kepler-5.toml` and `tests/fixtures/golden-expected-kepler-5.json`, and attach the clean full-suite `pytest` log at the freeze commit required by item 9 above.

### Final verdict

**REQUIRED CHANGES** at `53d0bbd1d767`.

## Version 10

2026-12-14 22:50:26 CET · M2 (google/gemini-4-neon) · changed: Items 1 to 3: the sealed guard

### Items 1 to 3: the sealed guard (rev. 3, M2 (google/gemini-4-neon))

All three sealed-guard items from the previous review (`reviews/2026-12-14-kepler-5/result.md`, lines 469–474) are **Resolved** at `53d0bbd1d767`. In `src/transitsieve/evaluate/run.py`, `cmd_evaluate` cannot reach `HostRows` or submit workers under `--open` unless all four conditions hold: a `ReviewAssent` matching the running build, a `Preregistration` record matching the preregistration file's SHA-256, an evaluator digest matching the one fixed in that file, and an unused single-opening claim for each closed split.

### Item 1: `ReviewAssent` bound to the running build

- `src/transitsieve/evaluate/run.py:build_differs` (lines 82–103), `guard` (lines 111–146), `cmd_evaluate` (lines 310–319) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 150–183, 198–208, 262–289).

`guard` splits stars into `free` (`{"development"}`, plus `"threshold"` only when `chosen == "threshold"`, line 123) and `closed` (line 124). When `closed` is non-empty and `open_` is false, it raises `Refused` (lines 127–129). When `open_` is true, it requires a `ReviewAssent` record for `method_name` whose `method` equals the method file's SHA-256 and whose `commit` is non-empty (lines 130–132), then checks that commit against the running checkout:

> `src/transitsieve/evaluate/run.py`: differs = (build or build_differs)(str(assent.payload["commit"]))

`build_differs` verifies that `REPO / ".git"` exists (line 88), that `commit` resolves in the checkout (`git rev-parse --verify`, lines 90–92) and is an ancestor of `HEAD` (`git merge-base --is-ancestor`, lines 93–94), that `git diff --name-only <commit>` reports no committed or uncommitted changes under `BUILD_PATHS` (`"src/transitsieve"`, `"uv.lock"`, `"pyproject.toml"`, `"scripts/build-cuda.sh"`, line 74) or `method_file` (lines 95–98), and that `git ls-files --others --exclude-standard -- src/transitsieve` finds no untracked Python files (lines 99–101). `cmd_evaluate` passes `method_file` (relative to `REPO`, lines 310–311) into `build_differs` via `guard` (lines 312–313).

`tests/test_evaluate.py` covers this path in `test_the_assent_binds_the_running_build` (lines 198–208, verifying refusal on a differing build and on an empty `commit`) and `test_build_differs_compares_the_checkout_with_the_commit` (lines 262–289, verifying acceptance at the reviewed commit and after a docs-only commit, and refusal on an unknown commit, an uncommitted edit to the method file or a synthetic source file under `src/transitsieve`, a later committed edit to that source file, and an untracked Python file under `src/transitsieve`).

### Item 2: Preregistration hash and evaluator digest checked before workers start

- `src/transitsieve/evaluate/run.py:preregistered_evaluator` (lines 105–108), `guard` (lines 136–146), `cmd_evaluate` (lines 312–342) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 174–183, 211–221).

After the build check, `guard` requires an existing `preregistration` file (lines 136–137), hashes its raw bytes with SHA-256, and verifies that the `Preregistration` record for `method_name` holds that exact `sha256` (lines 138–142). It then parses the preregistered evaluator digest using `preregistered_evaluator` (matching `PREREG_EVALUATOR` at line 75: `^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})``) and compares it to `evaluator_digest()` (lines 51–57, 143–146):

> `src/transitsieve/evaluate/run.py`: if fixed != ours:

> `src/transitsieve/evaluate/run.py`:     raise Refused(f"the preregistration fixes evaluator {fixed or 'none'}, this evaluator is {ours}")

In `cmd_evaluate`, `guard` runs at line 312, before `signal_index` (line 321), before `HostRows` is read from `sealed` (line 325), and before `ProcessPoolExecutor` submits any worker (lines 339–340).

`tests/test_evaluate.py` verifies missing and modified preregistration files in `test_the_sealed_group_is_refused_without_review_assent_and_preregistration` (lines 174–183) and verifies mismatched or unparseable evaluator digests—plus parsing of `preregistrations/phase1/2026-12-14.md`—in `test_the_preregistration_fixes_the_evaluator` (lines 211–221).

### Item 3: Atomic single-opening claim before `HostRows` lookup

- `src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164), `cmd_evaluate` (lines 314–327) — **Resolved**. Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` (lines 224–255).

Immediately after `guard` returns `closed`, `cmd_evaluate` claims each closed split before reading `signal_index` or `HostRows`:

> `src/transitsieve/evaluate/run.py`: if closed:  # the sealed group: claimed once, before its labels are read

> `src/transitsieve/evaluate/run.py`:     assent = store.get("ReviewAssent", name)

> `src/transitsieve/evaluate/run.py`:     claim_opening(sealed, sample_key, closed, {"method": sha, "evaluator": evaluator_digest(),

> `src/transitsieve/evaluate/run.py`:                                                "commit": assent.payload["commit"] if assent else None})

`claim_opening` writes a `SealedOpening` record keyed by `f"{sample_key}/{split}"` alone (line 159)—independent of method, evaluator digest, or selection label—with a fresh 16-byte random `nonce` and timestamp `ts` (line 157). Because `SealedLedger.put` is locked and raises `DigestConflict` when an existing key is written with a different payload digest, any second or concurrent attempt raises `Refused` (lines 160–163).

`tests/test_evaluate.py` tests this with synthetic records in `test_a_sealed_split_is_opened_once` (lines 224–235, covering repeated opening by the same method/evaluator, opening by a different method/evaluator, and independent claims for another split or sample) and `test_concurrent_openings_let_exactly_one_through` (lines 246–255, spawning 6 processes against `phase1/sealed` and asserting 5 `"refused"` and 1 `"won"`).

## Version 11

2026-12-14 22:50:36 CET · M3 (openai/gpt-6.2-sol) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 3, M3 (openai/gpt-6.2-sol))

Items 4–8 are **Not resolved at `53d0bbd1d767`**. The checks below still need a recorded source comparison or a successful digest computation. No mismatch has been demonstrated. Item numbering follows `reviews/2026-12-14-kepler-5/result.md`, lines 469–485.

| Item | File and location | Status and evidence needed |
|---|---|---|
| 4 — Eligibility | `preregistrations/phase1/2026-12-14.md`, eligibility rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved — source comparison pending.** Verify that the a/R* cut applies only when `i_dor` is supplied and that missing Rp/R* is treated as zero. Cite the corresponding clause and code branches, including the boundary behavior. |
| 5 — Expected SNR | `preregistrations/phase1/2026-12-14.md`, expected-SNR definition; `src/transitsieve/evaluate/` | **Not resolved — source comparison pending.** Identify the function that computes expected SNR and verify that both the noise estimate and the count of finite in-transit cadences come from the prepared series. Check the stated SNR cutoff against the evaluator’s comparison, including equality at the cutoff. |
| 6 — Three DR25 comparisons | `preregistrations/phase1/2026-12-14.md`, DR25 comparison clauses; `src/transitsieve/evaluate/` | **Not resolved — source comparison pending.** Trace `same_trains`, `unfiltered`, and `physical` separately to the code that selects their populations and counts matches. Verify each numerator and denominator, and distinguish any stated target or pass rule from comparisons that are reported only. |
| 7 — Reproducibility | `preregistrations/phase1/2026-12-14.md`, reproducibility clause; `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`; `src/transitsieve/evaluate/` | **Not resolved — only partial evidence.** The re-evaluation report documents the repeat on development and threshold inputs. Verify that the clause also requires independent re-derivation from stored `EvaluationRow` records, and cite the fields and aggregation needed to reproduce the preregistered measures. The repeat alone does not establish that second check. |
| 8 — Evaluator digest and preregistration hash | `preregistrations/phase1/2026-12-14.md`, “Evaluator digest” row; `src/transitsieve/evaluate/run.py`, `evaluator_digest` and `guard`; `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` | **Not resolved — digest verification pending.** The failed run `script:s0ddc26e8` established no digest. Compare a successful recomputation with the preregistered value and with the report’s `3b2e054370fe`. After confirming the fixed digest, verify that the `Preregistration` record carries the SHA-256 of the committed preregistration file. |

For item 8, take every Python source file directly under `src/transitsieve/evaluate/` in sorted filename order. For each file, append its basename, one NUL byte, and its unchanged bytes to the hash input. Report the first 12 hexadecimal digits of the resulting SHA-256. The same run should report the full SHA-256 of `config/method-kepler-5.toml` separately; the config does not enter the evaluator digest. Cite the successful run as `script:<id>`.

**Open decision — clear items 4–8 for freeze?** Recommendation: **No.** Record the source comparisons and successful hash checks at the pinned commit first. Neither requires sealed labels.

## Version 12

2026-12-14 22:50:52 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 3, M1 (anthropic/claude-opus-5-5))

This follow-up review audits the repository `github.com/jeamy/transitsieve` at the pinned commit `53d0bbd1d767` for method version `kepler-5` (`config/method-kepler-5.toml`). It decides whether the twelve blocking items of the previous review are resolved. That review ran at `b29a1509c304` (short hash `b29a150`) and ended with REQUIRED CHANGES.

The wording of each item comes from two sources:

- `reviews/2026-12-14-kepler-5/result.md`, section "Verdict", subsection "Blocking items", lines 469–485.
- `reviews/2026-12-14-kepler-5/notes.md`, section "What follows from it".

The previous verdict reads:

> `reviews/2026-12-14-kepler-5/result.md`: **REQUIRED CHANGES**: `kepler-5` at `b29a1509c304` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until every item in the next subsection is resolved. A follow-up review must then return `ASSENT` naming the new commit hash.

The notes divide the items into two groups (`reviews/2026-12-14-kepler-5/notes.md`, "What follows from it"; paraphrased, not quoted):

- Items 1–8 are repository changes: the evaluator, the sealed guard, the preregistration text and the evaluator digest.
- Items 9–12 go to this follow-up review with executed logs: the CUDA evidence, the kernel hash, the unread files and reproducibility.

If this review returns ASSENT, the `ReviewAssent` record must name `53d0bbd1d767`, not `b29a1509c304`. This follows `reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT".

### What the previous review required

The previous review set out four conditions for ASSENT (`reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT"):

1. Items 1–8 are merged, with their tests.
2. Items 9–12 are covered by a read or an executed log, cited by file and line.
3. A script recomputes the config hash and shows it is still `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`.
4. The new evaluator digest matches the committed preregistration.

This review checks those four conditions. Conditions 3 and 4 are still open, because the digest script failed (`script:s0ddc26e8`; see [Non-blocking findings](#non-blocking-findings), N4).

### Status of items 1 to 12

The "Required by `b29a150`" column condenses the "Blocking items" table of `reviews/2026-12-14-kepler-5/result.md` (lines 469–485). Each status is taken from the section named in the last column. Where that section has not established the evidence, the item counts as **Not resolved**, as the table decided. The status also says whether the gap is missing evidence or a demonstrated defect. No item has a demonstrated defect.

| # | Required by `b29a150` | File at `53d0bbd1d767` | Status | Evidence / section |
|---|---|---|---|---|
| 1 | `guard` compares the `ReviewAssent` commit with the running build | `src/transitsieve/evaluate/run.py`, `guard`, `build_differs` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 2 | `evaluator_digest()` is checked against the preregistered digest before workers are submitted | `src/transitsieve/evaluate/run.py`, `guard`, `preregistered_evaluator`, `cmd_evaluate` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 3 | An atomic single-opening claim is made before the `HostRows` lookup, with synthetic tests | `src/transitsieve/evaluate/run.py`, `claim_opening`, `cmd_evaluate`; `tests/test_evaluate.py` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 4 | Eligibility text: the a/R* cut applies only where `i_dor` is given; a missing Rp/R* counts as 0 | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/eligibility.py` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 5 | Expected SNR uses the noise and the finite in-transit cadences of the prepared series | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 6 | Name `same_trains`, `unfiltered` and `physical` as the three DR25 comparisons | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 7 | Reproducibility clause in two parts: a repeat on non-sealed inputs, and re-derivation from stored `EvaluationRow` records | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 8 | Recompute the evaluator digest after the edits, write it into the preregistration, commit, then record the file's hash | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/*.py` | Not resolved (no working digest run yet) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 9 | Name the backend and `max_cuda_days`; attach an executed `TRANSITSIEVE_TEST_CUDA=1` log at the freeze commit | `provenance/phase1-sealed-kepler-5.md`, `reviews/2026-12-14-kepler-5-followup/evidence/` | Not resolved (the log is for `edef683477dc`, not the pin; `max_cuda_days` is unnamed) | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 10 | Record a SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs, in the run record | `provenance/phase1-sealed-kepler-5.md` | Not resolved (hashes recorded, not yet recomputed) | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 11 | Read the unread analysis files and lines 201–236 of `search.py` against the config | the nine files named in the brief | Resolved (each file read in full, by line range) | [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) |
| 12 | Complete the reproducibility review; add a `kepler-5` golden fixture; attach an executed `pytest` log | `tests/`, `tests/fixtures/golden-expected-kepler-5.json` | Not resolved (fixture present; the log is not at the pin) | [Item 12: reproducibility](#item-12-reproducibility) |

The evidence directory `reviews/2026-12-14-kepler-5-followup/evidence/` holds exactly two files:

- `pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (15,328 bytes);
- `reevaluation.md` (10,190 bytes).

The log's filename names commit `edef683477dc…`, not `53d0bbd1d767`. Whether evidence taken at `edef683477dc` can stand for the pinned commit is open decision D1, listed under [Open decisions](#open-decisions) with a recommendation.

### Explicitly left out

- **Sealed labels and the opening itself.** The room sees no sealed label and does not run `transitsieve evaluate --open`. Only numbers from the development and threshold splits are used.
- **Execution.** This review runs no `pytest` and no CUDA kernel. It relies on the executed logs in `reviews/2026-12-14-kepler-5-followup/evidence/` and on sandboxed digest computations cited as `script:<id>`.
- **Git history.** The room sees the tree at `53d0bbd1d767` only. It cannot run `git diff edef683477dc..53d0bbd1d767`. Equivalence between the two commits therefore has to rest on a record inside the snapshot, or it stays unverified.
- **Subsystems not named in the brief.** The following are not re-reviewed:
  - the dossier template `src/transitsieve/dossier/`;
  - `src/transitsieve/analysis/cuda.py`;
  - `src/transitsieve/analysis/backends/cuda_bls.py`;
  - `src/transitsieve/analysis/timing.py`.

  They are read only where an item 1–12 check depends on them.
- **The previous review's non-blocking list.** Its non-blocking items (`reviews/2026-12-14-kepler-5/result.md`, "Non-blocking, to fold into the same change set") are checked only where they touch an item 1–12. They cannot withhold assent.

## Version 13

2026-12-14 22:50:55 CET · M2 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 3, M2 (google/gemini-4-neon))

**REQUIRED CHANGES** at commit `53d0bbd1d767`.

Method version `kepler-5` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until the unverified checks below are closed and a follow-up review returns `ASSENT` naming the freeze commit.

### Demonstrated code defects

None. All four conditions of the sealed-opening guard (items 1–3, [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)) and all nine analysis files against `config/method-kepler-5.toml` (item 11, [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file)) are **Resolved** at `53d0bbd1d767`.

### Required changes (missing evidence and unverified checks)

No code defect has been demonstrated in items 4–10 or 12, but assent is withheld because the required verification evidence at `53d0bbd1d767` is incomplete:

1. **Items 4–7 (Preregistration vs. evaluator reconciliation)** — `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/` (including `src/transitsieve/evaluate/eligibility.py`).
   - **Reason:** The eligibility rule, expected-SNR definition, three DR25 comparisons (`same_trains`, `unfiltered`, `physical`), and two-part reproducibility clause have not yet been verified line-by-line against `src/transitsieve/evaluate/` at `53d0bbd1d767` ([Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration)).
   - **What closes it:** A recorded source comparison at `53d0bbd1d767` citing the exact clauses in `preregistrations/phase1/2026-12-14.md` and the corresponding functions in `src/transitsieve/evaluate/`, confirming that measures, targets, eligibility boundaries, and pass rules match.

2. **Item 8 (Evaluator digest recomputation)** — `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/`, and `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.
   - **Reason:** The evaluator digest has not been independently recomputed at `53d0bbd1d767` (`script:s0ddc26e8` failed), so neither the digest fixed in `preregistrations/phase1/2026-12-14.md` nor the `3b2e054370fe` value in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` is confirmed against the pinned sources ([Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration), [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** A working digest run (cited as `script:<id>`) over the sorted Python files directly under `src/transitsieve/evaluate/` (`name + NUL + bytes`, first 12 hex digits of SHA-256) showing an exact match with both `preregistrations/phase1/2026-12-14.md` and `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.

3. **Item 9 (Clean CUDA test log at the freeze commit and `max_cuda_days`)** — `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (lines 1–8) and `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** The executed `TRANSITSIEVE_TEST_CUDA=1` log was captured at `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`, and its checkout contained three untracked Python files under `src/transitsieve/analysis/`—a condition `build_differs` in `src/transitsieve/evaluate/run.py` treats as a different build. In addition, `max_cuda_days` is not addressed in `provenance/phase1-sealed-kepler-5.md` or `config/method-kepler-5.toml` ([Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** (a) Commit a clean `TRANSITSIEVE_TEST_CUDA=1` full-suite log executed at the freeze commit with no untracked files under `src/`; and (b) add one sentence to `provenance/phase1-sealed-kepler-5.md` (or `config/method-kepler-5.toml`) stating whether `max_cuda_days` applies to `--backend cuda`, and its value if it does.

4. **Item 10 (Config and kernel source SHA-256 verification)** — `provenance/phase1-sealed-kepler-5.md`, `config/method-kepler-5.toml`, and `src/transitsieve/analysis/bls.cu`.
   - **Reason:** The SHA-256 digests recorded in `provenance/phase1-sealed-kepler-5.md` have not yet been recomputed from the `53d0bbd1d767` snapshot because `script:s0ddc26e8` failed ([Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).
   - **What closes it:** A working digest run (cited as `script:<id>`) confirming `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` for `config/method-kepler-5.toml` and `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` for `src/transitsieve/analysis/bls.cu`.

5. **Item 12 (Reproducibility and golden fixture verification at the freeze commit)** — `tests/test_analysis.py` (`test_golden_output_is_frozen`), `tests/fixtures/golden-expected-kepler-5.json`, and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
   - **Reason:** While `tests/fixtures/golden-expected-kepler-5.json` is present, the executed `pytest` log demonstrating the passing `kepler-5` frozen-output test was run on the dirty `edef683477dc` checkout rather than `53d0bbd1d767`, and `tests/test_analysis.py:test_golden_output_is_frozen` was not verified against the fixture selection at the pin ([Item 12: reproducibility](#item-12-reproducibility)).
   - **What closes it:** Inspect `tests/test_analysis.py:test_golden_output_is_frozen` against `config/method-kepler-5.toml` and `tests/fixtures/golden-expected-kepler-5.json`, and attach the clean full-suite `pytest` log at the freeze commit required by item 9 above.

### Final verdict

**REQUIRED CHANGES** at `53d0bbd1d767`.

## Version 14

2026-12-14 22:51:19 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 3, M1 (anthropic/claude-opus-5-5))

Neither item is resolved at `53d0bbd1d767`. The gap in both is missing evidence at the pinned commit. Neither shows a demonstrated defect.

- The CUDA suite did run and pass, and the open splits were re-evaluated with identical counts.
- But the executed log belongs to another commit, and that checkout held untracked source files.
- The kernel record exists, but its file hashes have not yet been recomputed in this room.

### Item 9: backend, `max_cuda_days`, and an executed CUDA log at the freeze commit

**Status: Not resolved.** Evidence is missing at the pinned commit. No defect has been demonstrated.

**The backend is named.** `provenance/phase1-sealed-kepler-5.md`, under "The path", says the runs used `--backend cuda`. That is the whole period grid on CUDA, implemented in `src/transitsieve/analysis/cuda.py`. The note sets this apart from the banded backend `src/transitsieve/analysis/backends/cuda_bls.py`.

**`max_cuda_days` is not named.**
- A repository search at `53d0bbd1d767` finds no line of `config/method-kepler-5.toml` containing `max_cuda_days`.
- `provenance/phase1-sealed-kepler-5.md` never mentions it either.
- The key may belong only to the banded backend `src/transitsieve/analysis/backends/cuda_bls.py`, which the runs did not use. In that case it may simply not apply.
- Neither file says so. This review does not read `cuda_bls.py` (see "Explicitly left out" in [Scope and commit](#scope-and-commit)).

**The CUDA tests ran and passed.**
- The log is `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
- Line 3 shows the command `TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs`.
- Lines 73–78 show `tests/test_cuda.py` cases passing, among them:
  - `test_spectrum[likelihood-True]`;
  - `test_spectrum[snr-False]`;
  - `test_ties_keep_first_duration_and_phase`;
  - `test_masked_passes_on_kepler_fixture[kepler-5]`;
  - `test_masked_passes_on_kepler_fixture[kepler-6]`.
- The run ends with:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ======================= 154 passed in 377.94s (0:06:17) ========================

**The log is not at the freeze commit, and its checkout was not clean.**
- Line 1 names `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`.
- Lines 4–8 list untracked files. Three of them are Python sources under `src/transitsieve/analysis/`:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/prepared.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/profile.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/trace.py

None of the three exists in the snapshot at `53d0bbd1d767`. Untracked Python files under `src/transitsieve` are exactly the condition that `build_differs` in `src/transitsieve/evaluate/run.py` treats as a different build (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). By the code's own rule, this run is not evidence for a committed build.

**The record in the snapshot does not bridge the gap.**
- The equivalence claim in `provenance/phase1-sealed-kepler-5.md` is made "at `f2e1471`", not at `edef683477dc` or `53d0bbd1d767`.
- That claim covers `src/transitsieve/analysis`, `src/transitsieve/records`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh` and the method file.
- Nothing in the snapshot covers `src/transitsieve/evaluate/` or `tests/` between `edef683477dc` and `53d0bbd1d767`.
- The room cannot run `git diff`.

**What would close item 9:**
1. A clean CUDA-enabled full-suite log at `53d0bbd1d767`, committed under `reviews/2026-12-14-kepler-5-followup/evidence/`. It must have no `??` line under `src/`.
2. One sentence, in `provenance/phase1-sealed-kepler-5.md` or `config/method-kepler-5.toml`, saying whether `max_cuda_days` applies to `--backend cuda`, and giving its value if it does.

### Item 10: a SHA-256 of `bls.so`, or of `bls.cu` and its build inputs

**Status: Not resolved (verification pending).** The record is present and complete in substance.

**What `provenance/phase1-sealed-kepler-5.md` records:**
- The SHA-256 of the loaded library, under "Identity":

> `provenance/phase1-sealed-kepler-5.md`: - **Identity.** Built 2026-12-12 18:01 CET, unchanged since, before any of the runs. SHA-256

- The SHA-256 values of:
  - `config/method-kepler-5.toml`;
  - `src/transitsieve/analysis/bls.cu`;
  - `scripts/build-cuda.sh`;
  - `uv.lock`.
- The toolchain: nvcc 13.5, driver 620.73.04, sm_75.
- A `cuobjdump` comparison showing that a rebuild of today's `bls.cu` gives identical SASS and PTX.
- An honest admission that a rebuild is not byte-identical.

This satisfies either form the requirement allows.

**Two gaps remain:**
1. **Where the hashes live.** The hashes sit in a provenance note, not in the run record the item named. The note itself says "The run itself records only the method file's SHA-256". This review treats that as non-blocking (N1 in [Non-blocking findings](#non-blocking-findings)). Open decision D2 recommends accepting the note, because it is committed at the pin.
2. **No recomputation yet.** The attempt in `script:s0ddc26e8` failed on every file ("TextEncoder is not defined"), so no value is confirmed. Item 10, and condition 3 of "Path to ASSENT", close once a working digest script reproduces:
   - `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` for `config/method-kepler-5.toml`;
   - `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` for `src/transitsieve/analysis/bls.cu`.

   The `bls.so` hash and the `cuobjdump` comparison can only be checked on the owner's machine. They rest on the owner's record (N2).

### The re-evaluation of the open splits

This is part (a) of the reproducibility clause, which bears on items 7 and 8. The new evaluator was run on the open splits, and the counts are unchanged:

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | threshold | `6bc46423f52a` | `3b2e054370fe` | 145 / 175 | identical |

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | development | `6bc46423f52a` | `3b2e054370fe` | 449 / 514 | identical |

The printed summaries in the same file agree field for field, apart from `evaluator`. Examples:

| Split | `dr25_pipeline.same_trains` | `physical` |
|---|---|---|
| threshold | 155/175 | 166/177 |
| development | 464/514 | 491/525 |

The file does not name its commit (N3). It counts as evidence for `53d0bbd1d767` only if `3b2e054370fe` equals the evaluator digest that is both recomputed at the pin and fixed in `preregistrations/phase1/2026-12-14.md`. That comparison belongs to [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) and has not yet been recorded.

### Open decision

Open decision D1 asks whether evidence taken at `edef683477dc` can stand for `53d0bbd1d767`. The recommendation is no:
- The snapshot holds no record of what changed between the two commits.
- The log's checkout carried untracked analysis sources.

Re-running the suite at the pin is cheap: 6 min 18 s according to the log. It needs no sealed label.

## Version 15

2026-12-14 22:51:43 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 4, M1 (anthropic/claude-opus-5-5))

This follow-up review audits the repository `github.com/jeamy/transitsieve` at the pinned commit `53d0bbd1d767` for method version `kepler-5` (`config/method-kepler-5.toml`). It decides whether the twelve blocking items of the previous review are resolved. That review ran at `b29a1509c304` (short hash `b29a150`) and ended with REQUIRED CHANGES.

The wording of each item comes from two sources:

- `reviews/2026-12-14-kepler-5/result.md`, section "Verdict", subsection "Blocking items", lines 469–485.
- `reviews/2026-12-14-kepler-5/notes.md`, section "What follows from it".

The previous verdict reads:

> `reviews/2026-12-14-kepler-5/result.md`: **REQUIRED CHANGES**: `kepler-5` at `b29a1509c304` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until every item in the next subsection is resolved. A follow-up review must then return `ASSENT` naming the new commit hash.

The notes divide the items into two groups. This summary is paraphrased, not quoted (`reviews/2026-12-14-kepler-5/notes.md`, "What follows from it"):

- Items 1–8 are repository changes: the evaluator, the sealed guard, the preregistration text and the evaluator digest.
- Items 9–12 go to this follow-up review with executed logs: the CUDA evidence, the kernel hash, the unread files and reproducibility.

If this review returns ASSENT, the `ReviewAssent` record must name `53d0bbd1d767`, not `b29a1509c304`. This follows `reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT".

### What the previous review required

The previous review set out four conditions for ASSENT (`reviews/2026-12-14-kepler-5/result.md`, "Path to ASSENT"):

1. Items 1–8 are merged, with their tests.
2. Items 9–12 are covered by a read or an executed log, cited by file and line.
3. A script recomputes the config hash and shows it is still `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`.
4. The new evaluator digest matches the committed preregistration.

This review checks those four conditions. Conditions 3 and 4 are still open, because the digest script failed (`script:s0ddc26e8`). See [Non-blocking findings](#non-blocking-findings), N4.

### Status of items 1 to 12

The "Required by `b29a150`" column condenses the "Blocking items" table of `reviews/2026-12-14-kepler-5/result.md` (lines 469–485). Each status is taken from the section named in the last column. The table decided that an item whose section has not established the evidence counts as **Not resolved**. Each status also says whether the gap is missing evidence or a demonstrated defect. No item has a demonstrated defect.

| # | Required by `b29a150` | File at `53d0bbd1d767` | Status | Evidence / section |
|---|---|---|---|---|
| 1 | `guard` compares the `ReviewAssent` commit with the running build | `src/transitsieve/evaluate/run.py`, `guard`, `build_differs` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 2 | `evaluator_digest()` is checked against the preregistered digest before workers are submitted | `src/transitsieve/evaluate/run.py`, `guard`, `preregistered_evaluator`, `cmd_evaluate` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 3 | An atomic single-opening claim is made before the `HostRows` lookup, with synthetic tests | `src/transitsieve/evaluate/run.py`, `claim_opening`, `cmd_evaluate`; `tests/test_evaluate.py` | Resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 4 | Eligibility text: the a/R* cut applies only where `i_dor` is given; a missing Rp/R* counts as 0 | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/eligibility.py` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 5 | Expected SNR uses the noise and the finite in-transit cadences of the prepared series | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 6 | Name `same_trains`, `unfiltered` and `physical` as the three DR25 comparisons | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 7 | Reproducibility clause in two parts: a repeat on non-sealed inputs, and re-derivation from stored `EvaluationRow` records | `preregistrations/phase1/2026-12-14.md` | Not resolved (verification pending) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 8 | Recompute the evaluator digest after the edits, write it into the preregistration, commit, then record the file's hash | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/*.py` | Not resolved (no working digest run yet) | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 9 | Name the backend and `max_cuda_days`; attach an executed `TRANSITSIEVE_TEST_CUDA=1` log at the freeze commit | `provenance/phase1-sealed-kepler-5.md`, `reviews/2026-12-14-kepler-5-followup/evidence/` | Not resolved (the log is for `edef683477dc`, not the pin; `max_cuda_days` is unnamed) | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 10 | Record a SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs, in the run record | `provenance/phase1-sealed-kepler-5.md` | Not resolved (hashes recorded, not yet recomputed) | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 11 | Read the unread analysis files and lines 201–236 of `search.py` against the config | the nine files named in the brief | Resolved (each file read in full, by line range) | [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) |
| 12 | Complete the reproducibility review; add a `kepler-5` golden fixture; attach an executed `pytest` log | `tests/`, `tests/fixtures/golden-expected-kepler-5.json` | Not resolved (fixture present; the log is not at the pin) | [Item 12: reproducibility](#item-12-reproducibility) |

The evidence directory `reviews/2026-12-14-kepler-5-followup/evidence/` holds exactly two files:

- `pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (15,328 bytes);
- `reevaluation.md` (10,190 bytes).

The log's filename names commit `edef683477dc…`, not `53d0bbd1d767`. Open decision D1 asks whether evidence taken at `edef683477dc` can stand for the pinned commit. It is listed with a recommendation in the open-decisions table at the end of [Non-blocking findings](#non-blocking-findings).

### Explicitly left out

- **Sealed labels and the opening itself.** The room sees no sealed label and does not run `transitsieve evaluate --open`. Only numbers from the development and threshold splits are used.
- **Execution.** This review runs no `pytest` and no CUDA kernel. It relies on the executed logs in `reviews/2026-12-14-kepler-5-followup/evidence/` and on sandboxed digest computations cited as `script:<id>`.
- **Git history.** The room sees the tree at `53d0bbd1d767` only. It cannot run `git diff edef683477dc..53d0bbd1d767`. Equivalence between the two commits therefore has to rest on a record inside the snapshot, or it stays unverified.
- **Subsystems not named in the brief.** The following are not re-reviewed:
  - the dossier template `src/transitsieve/dossier/`;
  - `src/transitsieve/analysis/cuda.py`;
  - `src/transitsieve/analysis/backends/cuda_bls.py`;
  - `src/transitsieve/analysis/timing.py`.

  They are read only where a check for items 1–12 depends on them.
- **The previous review's non-blocking list.** Its non-blocking items (`reviews/2026-12-14-kepler-5/result.md`, "Non-blocking, to fold into the same change set") are checked only where they touch one of items 1–12. They cannot withhold assent.

## Version 16

2026-12-14 22:52:45 CET · M3 (openai/gpt-6.2-sol) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 4, M3 (openai/gpt-6.2-sol))

At `53d0bbd1d767`, items 4–8 remain **Not resolved**. This section distinguishes a missing comparison from a demonstrated mismatch: neither the source comparison nor a successful hash computation is available in the review record. Item numbers follow `reviews/2026-12-14-kepler-5/result.md` (lines 469–485).

| Item | File and location | Status, evidence, and closure check |
|---|---|---|
| 4 — Eligibility | `preregistrations/phase1/2026-12-14.md`: eligibility rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved — source comparison missing.** Cite the rule and the corresponding exclusion branches. Confirm that an absent `i_dor` bypasses the a/R* cut, a present `i_dor` is checked with the stated inequality (including equality at the boundary), and an absent Rp/R* is treated as zero rather than exempted. |
| 5 — Expected SNR | `preregistrations/phase1/2026-12-14.md`: expected-SNR rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved — source comparison missing.** Trace the estimator’s inputs to the prepared series: both the noise estimate and the count of finite in-transit cadences must come from that series, not the raw cadence list or a nominal transit count. Cite the estimator and the eligibility comparison, including what happens exactly at the SNR cutoff. |
| 6 — DR25 comparisons | `preregistrations/phase1/2026-12-14.md`: DR25 clauses; `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: open-split summaries | **Not resolved — reported counts do not verify population definitions.** For `same_trains`, `unfiltered`, and `physical` separately, cite the evaluator functions that select the denominator and count the numerator. Compare those functions with the preregistered populations and matching rules. Identify which comparisons have a target or affect the pass decision and which are reported only. |
| 7 — Reproducibility | `preregistrations/phase1/2026-12-14.md`: reproducibility clause; `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: development and threshold repeats | **Not resolved — partial evidence.** The report documents repeats on non-sealed inputs. Verify separately that the clause requires independent re-derivation from stored `EvaluationRow` records. Cite the evaluator’s row-writing and aggregation functions and identify the stored fields needed to reconstruct the preregistered counts and pass decision. The repeat is not evidence that the stored rows suffice for that second check, and item 8 must still tie the repeat to the pinned evaluator. |
| 8 — Evaluator digest and preregistration hash | `preregistrations/phase1/2026-12-14.md`: `Evaluator digest` row; `src/transitsieve/evaluate/run.py`: `evaluator_digest` (lines 51–57), `guard` (lines 136–146) | **Not resolved — no successful independent computation.** `script:s0ddc26e8` failed because `TextEncoder` was unavailable; it showed neither a match nor a mismatch. The guard’s comparison is not evidence that the committed preregistration contains the correct digest or that the recorded `Preregistration` SHA-256 matches the committed file. Verify both values independently. |

### Hash verification to close item 8

Run a pure-JavaScript SHA-256 computation without `TextEncoder`. Encode the repository text as UTF-8 without changing line endings or adding a final newline. Enumerate the Python files directly under `src/transitsieve/evaluate/` in sorted basename order, and feed each basename, one NUL byte, and that file’s bytes into a single hash. Compare the first 12 hexadecimal digits with both the `Evaluator digest` row in `preregistrations/phase1/2026-12-14.md` and `3b2e054370fe` in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.

In the same run, return separate full SHA-256 values for `preregistrations/phase1/2026-12-14.md`, `config/method-kepler-5.toml`, and `src/transitsieve/analysis/bls.cu`; none belongs in the evaluator digest. Compare the first with the recorded `Preregistration` hash and the latter two with the values under [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). Cite the successful run by its `script:<id>` and report any mismatch by file rather than treating it as missing evidence.

**Open decision — clear items 4–8 for freeze?** Recommendation: **No.** Record the clause-to-function comparisons and successful hash checks at the pin first. Neither requires sealed labels or an opening attempt.

## Version 17

2026-12-14 22:52:49 CET · M2 (google/gemini-4-neon) · changed: Item 11: the analysis worker, file by file

### Item 11: the analysis worker, file by file (rev. 3, M2 (google/gemini-4-neon))

Item 11 is **Resolved** at `53d0bbd1d767`. All nine files listed in the brief were read in full by M2 against `config/method-kepler-5.toml` (lines 1–88 of 88). No blocking defects were found. One non-blocking observation in `src/transitsieve/analysis/read.py` (`read_star`, line 80: `flux_err` is always read from `"PDCSAP_FLUX_ERR"` regardless of `flux_col`, which is exact for `kepler-5` where `flux = "PDCSAP_FLUX"`) is separated out for [Non-blocking findings](#non-blocking-findings) (N5) rather than placed inline here.

### `src/transitsieve/analysis/read.py`

- **Owner:** M2. **Lines read:** 1–103 of 103 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/read.py:read_star` (lines 55–103) and `keep_mask` (lines 42–46) implement `[read]` from `config/method-kepler-5.toml` (lines 31–37):
  - `quarters = [1, 17]`: `qlo, qhi = method["read"]["quarters"]` (line 57) drops quarters outside `qlo <= q <= qhi` (lines 69–71) and records `quarters_dropped` and `quarters_used`.
  - `quality_bitmask = 1130799`: `keep_mask` (lines 42–46) excludes any cadence with `(quality & bitmask) != 0` or non-finite time/flux; per-bit counts are accumulated in `by_bit` (lines 73–75, 84).
  - `flux = "PDCSAP_FLUX"`: `flux_col = method["read"]["flux"]` (line 59) selects the primary flux column (lines 76, 80). Cadences are sorted stably by `TIME` (line 88), `CROWDSAP` and `FLFRCSAP` are stored per quarter with non-finite values converted to `None` (lines 83, 97–100), and input file keys and SHA-256 digests are preserved in `Series.files` (line 93).

### `src/transitsieve/analysis/prep.py`

- **Owner:** M2. **Lines read:** 1–81 of 81 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/prep.py:normalize` (lines 23–31) divides `flux` and `flux_err` per quarter by `np.nanmedian(flux[m])`, and `sap` by `np.nanmedian(sap[m])`, matching `[preprocess].normalize = "median per quarter"` (`config/method-kepler-5.toml`, line 40).
- `src/transitsieve/analysis/prep.py:clip_upward` (lines 34–46) runs up to `iterations` passes (`clip_iterations = 3`) against a 25-cadence running median, dropping only upward outliers above `sigma * mad` (`clip_sigma_upper = 4.0`, `mad = 1.4826 * median(|resid - median(resid)|)`).
- `src/transitsieve/analysis/prep.py:segments` (lines 49–52), `window_days` (lines 55–57), and `detrend` (lines 60–80) implement `[preprocess].gap_days = 0.5` and `[detrend]` (`method = "biweight"`, `window_factor = 3.0`, `window_min_days = 2.0`, `edge_cutoff_days = 0.0`, `savgol_polyorder = 2`):
  - `window_days` computes `max(window_min_days, window_factor * d_max_days)` (line 57).
  - `detrend` splits on `gap_days` and calls `wotan.flatten` with `method`, `window_length=w`, `edge_cutoff=d["edge_cutoff_days"]`, and `break_tolerance=gap_days` for `"biweight"` and `"median"` (lines 68–70), or `savgol_filter` with `savgol_polyorder` for `"savgol"` (lines 71–76).

### `src/transitsieve/analysis/variability.py`

- **Owner:** M2. **Lines read:** 1–86 of 86 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/variability.py:remove` (lines 51–85), `harmonic_model` (lines 23–36), and `box_gain` (lines 39–48) implement `[variability]` (`config/method-kepler-5.toml`, lines 52–57):
  - `periods_days = [0.1, 10.0]` and `window_fraction = 0.5`: `hi = min(hi, cfg["window_fraction"] * window_days)` (lines 55–56) bounds the Lomb-Scargle search to `[1/hi, 1/lo]`.
  - `max_components = 10` and `min_snr = 20.0`: iterates up to `max_components` (line 63) and stops with `reason = "snr"` when peak amplitude SNR falls below `min_snr` (lines 71–73).
  - `harmonics = 3`: `harmonic_model` fits a per-quarter constant and `n` harmonics, charging `2 * n` parameters per quarter (lines 23–36).
  - Box guard: compares `sine = chi2_gain - 2 * k` against `box = max(box_gain(1/f), box_gain(2/f)) - 2 * 3` (lines 75–76, with `box_gain` multiplying astropy's likelihood power by `2.0`, line 48) and stops with `reason = "box"` when `sine <= box` (lines 78–80).

### `src/transitsieve/analysis/measure.py`

- **Owner:** M2. **Lines read:** 1–119 of 119 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/measure.py:measure` (lines 42–85) masks other candidates with half-width `o.duration * (0.5 + method["search"]["mask_buffer"])` (line 46, `mask_buffer = 0.5`), falls back to masking only earlier passes with `masked_by_later = True` if later masks cover all transits of `c` (lines 50–52, 80–81), and extracts depth, odd/even depth difference, secondary eclipse depth, per-event log-likelihoods, and median `CROWDSAP`/`FLFRCSAP` via `BoxLeastSquares.compute_stats`. Non-finite outputs are mapped to `None` via `_finite`, `_ppm`, and `_sigma` (lines 30–39).
- `src/transitsieve/analysis/measure.py:centroid_shift` (lines 88–118) computes per-event in-transit (`0.5 * duration`) minus nearby out-of-transit (`1.0` to `3.0 * duration`) centroid offsets, averages per quarter, computes chi-square significance where a quarter has at least two events, and converts pixels to arcseconds using `[measure].pixel_arcsec = 3.98` (line 117).

### `src/transitsieve/analysis/bls.cu`

- **Owner:** M2. **Lines read:** 1–198 of 198 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/bls.cu:fit_periods` (lines 41–122) implements FP64 BLS on Astropy's phase grid with one block (64 threads) per trial period:
  - Warp-ordered phase-bin accumulation (`__match_any_sync`, `__ffs`, `__shfl_sync`, lines 54–76) preserves CPU summation order across coinciding bins.
  - Lane 0 copies the `oversample` wrap-around bins and builds prefix sums (lines 79–87).
  - Duration/phase scoring (lines 91–107) computes `likelihood` (`0.5 * win * depth * depth`) or `snr` (`depth / sqrt(1 / win + 1 / wout)`) for `depth >= 0`, with deterministic tie-breaking by `order = (long long)k * stride + phase` in the block reduction (lines 105, 115–119).
- `src/transitsieve/analysis/bls.cu:bls_check` (lines 134–138) and `bls_v2` (lines 140–198) manage shared vs. global histogram buffers (`shared <= 24 * 1024`), query `cudaMemGetInfo` against `limit_mib`, halve `batch` on `cudaErrorMemoryAllocation`, and copy results back to host.

### `src/transitsieve/analysis/backends/astropy_cpu.py`

- **Owner:** M2. **Lines read:** 1–14 of 14 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/astropy_cpu.py:spectrum` (lines 6–14) iterates over `p.blocks`, restricts `p.durations[:k]` to durations strictly shorter than `p.periods[a]` (line 11), calls `BoxLeastSquares(t, y, dy).power(p.periods[a:b], durs, objective=objective, oversample=oversample)`, and concatenates the four arrays into a `Spectrum`.

### `src/transitsieve/analysis/backends/base.py`

- **Owner:** M2. **Lines read:** 1–29 of 29 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/base.py` defines `Plan` (lines 7–16, including `describe()`), `Spectrum` (lines 19–24), and the `SpectrumBackend` protocol (lines 27–29) matching both CPU and CUDA backends.

### `src/transitsieve/analysis/run.py`

- **Owner:** M2. **Lines read:** 1–222 of 222 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/run.py:prepare_series` (lines 55–75) executes the pipeline in the documented order: `prep.normalize`, optional quarter scrambling (`transforms.scramble`), `prep.clip_upward` (`clip_sigma_upper`, `clip_iterations`), `search.plan`, `prep.detrend`, optional inversion (`transforms.invert` for `inv`), and `variability.remove` when `"variability" in method`.
- `src/transitsieve/analysis/run.py:analyse_series` (lines 78–89), `_round` (lines 92–99), and `analyse_star` (lines 102–141) run `search.sieve` and `measure`, round floats to 12 significant digits for deterministic record digests, and write `QualityCut`, `Signal`, and `StarAnalysis` records keyed by method name, KIC, and variant, carrying the method file's SHA-256.
- `src/transitsieve/analysis/run.py:cmd_analyse` (lines 182–222) records `MethodVersion`, skips tasks already in `done_of` unless `replay=True`, caps CUDA at 1 worker (`cap = 1 if backend == "cuda" else limits.max_workers()`, line 191), runs `cuda.check_device` before submitting CUDA tasks (lines 201–208), and executes workers under `limits.Throttle`.

### `src/transitsieve/analysis/search.py`

- **Owner:** M2. **Lines read:** 1–236 of 236 (full file, including lines 201–236 unread in the previous review). **Status:** Resolved.
- Grid and duration planning (`d_circ_days`, lines 41–44; `ceiling_days`, lines 47–54; `durations_days`, lines 57–61; `period_grid`, lines 64–71; `plan`, lines 74–88) implement every `[grid]` key in `config/method-kepler-5.toml` (lines 59–69): `period_min_days`, `period_max_days`, `oversampling`, `duration_min_hours`, `duration_max_hours_fallback`, `duration_cap_dcirc`, `duration_max_duty`, and `durations_per_octave`.
- `src/transitsieve/analysis/search.py:spectrum` (lines 91–107) dispatches `"cpu"`, `"cuda"`, or a custom backend, passes `bls_oversample` (5 in `kepler-5`), and validates output shapes against `p.periods.shape`.
- `src/transitsieve/analysis/search.py:normalized` (lines 110–124) and `sieve` (lines 150–211) implement `[search]` (`objective = "likelihood"`, `k_max = 5`, `max_passes = 10`, `sde_threshold = 9.5`, `mask_buffer = 0.5`, `spectrum_block = 6667`, `spectrum_mad_floor = 0.5`, `repeat_tolerance = 0.005`):
  - Stops cleanly on empty mask or non-finite normalized spectrum (lines 159–161, 172–177).
  - Masks each peak with `c.duration * (0.5 + s["mask_buffer"])` (line 193).
  - Detects repeats within `repeat_tolerance` (falling back to `harmonic_tolerance`, line 194) and appends them to `same.aliases` with `ratio = 1.0` and `repeat = True` without consuming a `k_max` slot (lines 195–206).
- `src/transitsieve/analysis/search.py:merge_aliases` (lines 214–236) implements the alias keys (`harmonics = [0.3333333333, 0.5, 2.0, 3.0]`, `harmonic_tolerance = 0.002`, `harmonic_epoch_tolerance = 0.5`): sorting candidates by descending `sde`, it folds a weaker candidate into a stronger host when `abs(ratio / h - 1) <= harmonic_tolerance` and the epoch offset modulo `min(c.period, k.period)` is within `harmonic_epoch_tolerance * max(c.duration, k.duration)`, then returns kept candidates in pass order.

## Version 18

2026-12-14 22:53:10 CET · M3 (openai/gpt-6.2-sol) · changed: Non-blocking findings

### Non-blocking findings (rev. 3, M3 (openai/gpt-6.2-sol))

None of the findings below independently withholds assent. The open decisions table distinguishes optional improvements from required checks that remain open.

**N1. `provenance/phase1-sealed-kepler-5.md`: “Identity” — hash location acceptable; verification still open.** The provenance note records the kernel and build-input hashes separately from the run record. Accept the committed note as the record of those values, but do not treat its location as evidence that the hashes match the pinned sources. For future runs, record the hashes of `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock` with the run itself.

**N2. `provenance/phase1-sealed-kepler-5.md`: “Identity” — binary verification outside this review’s scope.** The loaded `bls.so` hash and the `cuobjdump` comparison are reported in the provenance note, not independently reproduced here. The note reports identical SASS and PTX, not a byte-identical rebuild. This is a limit of the source-only review, not a demonstrated defect.

**N3. `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: evaluator comparison table — commit attribution incomplete.** The report gives evaluator digest `3b2e054370fe` but does not name a commit. The missing commit label is not a separate blocker once item 8 establishes the digest match for the evaluator sources; that match alone does not identify the rest of the checkout. Add the commit hash to future reports.

**N4. `script:s0ddc26e8` — tooling failure, not a hash mismatch.** The run stopped because `TextEncoder` was unavailable. The required digest checks remain open; the failure establishes no repository defect.

**N5. `src/transitsieve/analysis/read.py`: `read_star`, line 80 — no mismatch for kepler-5.** The function reads `PDCSAP_FLUX_ERR` regardless of the selected flux column. That is the matching uncertainty column for `flux = "PDCSAP_FLUX"` in `config/method-kepler-5.toml`, lines 31–37. If a future method selects another flux column, verify that it also selects the corresponding uncertainty column.

### Open decisions

| # | Decision | Recommendation | Evidence |
|---|---|---|---|
| D1 | Can the CUDA run at `edef683477dc` stand for the pinned commit? | **No.** Obtain a clean CUDA-enabled full-suite run at the freeze commit. | `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`, lines 1–8, names the earlier commit and lists untracked analysis sources. |
| D2 | Is the provenance note an acceptable home for the item 10 hashes? | **Yes.** Accept the location, not the unverified values. | `provenance/phase1-sealed-kepler-5.md`, “Identity”; see N1 and [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). |
| D3 | Must the provenance address `max_cuda_days` for `--backend cuda`? | **Yes.** Verify whether the setting applies to the recorded backend, then document its value or explicitly state that it does not apply. | `reviews/2026-12-14-kepler-5/result.md`, “Blocking items,” item 9; `provenance/phase1-sealed-kepler-5.md`, “The path.” |
| D4 | Should items 4–8 be cleared now? | **No.** Record the clause-to-function comparisons and successful hash checks first. | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| D5 | Can the earlier passing run close item 12? | **No.** Use the clean run from D1 to verify the kepler-5 frozen-output case, and check that the test selects the intended config and fixture. | `tests/test_analysis.py`: `test_golden_output_is_frozen`; [Item 12: reproducibility](#item-12-reproducibility). |

## Version 19

2026-12-14 22:54:12 CET · M1 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 4, M1 (anthropic/claude-opus-5-5))

**REQUIRED CHANGES** at commit `53d0bbd1d767`.

Method version `kepler-5` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until the open checks below are closed. A follow-up review must then return `ASSENT` naming the freeze commit.

### Verified in this room since the earlier draft

A pure-JavaScript SHA-256 with hand-written UTF-8 encoding ran successfully (`script:s4c83b4a1`). It checked itself against the standard vector: `sha("abc")` returned `ba7816bf…f20015ad`. It replaces the failed `script:s0ddc26e8`, so N4 no longer limits any check. The run returned the following:

- **Evaluator digest.** It hashed the six files directly under `src/transitsieve/evaluate/` in sorted order, each as name + NUL + bytes. The sorted files are `__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py` and `run.py`. Their byte sizes equal the directory listing. The first 12 hex digits are **`3b2e054370fe`**. This matches the preregistration:

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `3b2e054370fe` (SHA-256 over `src/transitsieve/evaluate/*.py`; `evaluate --open` refuses another) |

  It also matches the "new" evaluator column in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`. The re-evaluation of the open splits was therefore run with the pinned evaluator sources.

- **Config hash.** `config/method-kepler-5.toml` → `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`. This equals the value required by "Path to ASSENT" condition 3 in `reviews/2026-12-14-kepler-5/result.md`. It also equals the value recorded in `provenance/phase1-sealed-kepler-5.md`.

- **Kernel source hash.** `src/transitsieve/analysis/bls.cu` → `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be`. This equals the value recorded in `provenance/phase1-sealed-kepler-5.md`.

- **Preregistration file hash.** `preregistrations/phase1/2026-12-14.md` → `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f`.

**Effect on the status table.** The status table in [Scope and commit](#scope-and-commit) and the sections [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) and [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) are to be updated as follows:

- **Item 10: Resolved.** The source-side hashes are confirmed. The `bls.so` hash and the `cuobjdump` comparison rest on the owner's record (N2), as D2 accepts.
- **Item 8: Resolved for the digest half.** The preregistration-record half stays open; see change 2 below.
- **"Path to ASSENT" conditions 3 and 4: met** for the config hash and the evaluator digest.

### Demonstrated code defects

None. Items 1–3 are **Resolved**; see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard). Item 11 is **Resolved**; see [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file). The recomputed hashes above contradict no recorded value.

### Required changes (missing evidence, no demonstrated defect)

1. **Items 4–7: preregistration against the evaluator.** Files: `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/eligibility.py`, `match.py`, `references.py`, `run.py`.
   - **Reason:** No clause-to-function comparison is yet recorded in [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). The digest match only shows that the sources are the ones fixed in the preregistration. It does not show that the text describes what those sources compute. Four comparisons are open:
     - the eligibility rule (item 4);
     - the expected-SNR inputs (item 5);
     - `same_trains`, `unfiltered` and `physical` (item 6);
     - the two-part reproducibility clause (item 7).
   - **What closes it:** Record, in this room, each clause of `preregistrations/phase1/2026-12-14.md` beside the function that implements it. The pinned snapshot is enough for this check. A mismatch found this way becomes a demonstrated defect: change the text, or change the code and recompute the digest.

2. **Item 8: recorded preregistration hash.** Files: `preregistrations/phase1/2026-12-14.md` and the `Preregistration` record that `guard` in `src/transitsieve/evaluate/run.py` (lines 138–142) compares with the file.
   - **Reason:** `guard` refuses to open unless the stored `Preregistration` record's `sha256` equals the file's SHA-256. Item 8 requires that hash to be recorded after the digest was committed. This room has not yet seen the recorded value.
   - **What closes it:** Show that the `Preregistration` record for `kepler-5` holds `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f` (`script:s4c83b4a1`), by citing a committed record or evidence file. No sealed label is needed. If the record holds another value, re-record it before any opening attempt; otherwise `guard` will refuse.

3. **Item 9: clean CUDA log at the freeze commit, and `max_cuda_days`.** Files: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (lines 1–8) and `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** The log was taken at `edef683477dc`, not `53d0bbd1d767`. Its checkout held three untracked Python files under `src/transitsieve/analysis/`, which `build_differs` treats as a different build. Neither `provenance/phase1-sealed-kepler-5.md` nor `config/method-kepler-5.toml` addresses `max_cuda_days` (D1, D3).
   - **What closes it:**
     - (a) A `TRANSITSIEVE_TEST_CUDA=1` full-suite log executed at the freeze commit, with no `??` line under `src/`, committed under `reviews/2026-12-14-kepler-5-followup/evidence/`.
     - (b) One sentence in `provenance/phase1-sealed-kepler-5.md` saying whether `max_cuda_days` applies to `--backend cuda`, and giving its value if it does.

4. **Item 12: golden output at the freeze commit.** Files: `tests/test_analysis.py` (`test_golden_output_is_frozen`) and `tests/fixtures/golden-expected-kepler-5.json`.
   - **Reason:** The fixture exists. However, the only passing frozen-output run is in the dirty `edef683477dc` log, and the test's selection of config and fixture has not been read at the pin (D5).
   - **What closes it:**
     - Read `test_golden_output_is_frozen` and confirm that it loads `config/method-kepler-5.toml` and `tests/fixtures/golden-expected-kepler-5.json`.
     - Confirm that the clean log from change 3 shows the `kepler-5` frozen-output case passing.

Changes 1 and 2 can be closed in this room from the pinned snapshot. Changes 3 and 4 need one new executed log, about six minutes according to the existing log. None of the four requires opening the sealed split.

### Final verdict

**REQUIRED CHANGES** at `53d0bbd1d767`.

## Version 20

2026-12-14 22:54:28 CET · M2 (google/gemini-4-neon) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 3, M2 (google/gemini-4-neon))

`tests/test_analysis.py:test_golden_output_is_frozen` (lines 71–79), `tests/fixtures/golden-expected-kepler-5.json` (lines 1–28) — **Not resolved at `53d0bbd1d767` (execution evidence gap, not a demonstrated test or fixture defect).** The source-level check of the golden test and fixture passes at the pinned commit; the remaining blocker is the lack of a clean executed `pytest` log at `53d0bbd1d767`.

### Source check: golden test and versioned fixtures

The `tests/fixtures/` directory at `53d0bbd1d767` contains `tests/fixtures/golden-expected-kepler-5.json` alongside the four earlier versioned expectations (`tests/fixtures/golden-expected-kepler-1.json` through `tests/fixtures/golden-expected-kepler-4.json`) and the shared input star (`tests/fixtures/golden-quiet.npz` and `tests/fixtures/golden-quiet.json`).

In `tests/test_analysis.py`, `GOLDEN_METHODS` (line 18) includes `"kepler-5"`, and the module-scoped `golden` fixture (lines 50–54) loads each version's config and runs `analyse_series` on `golden_series()` (the quiet star with the three `INJECTED` transits at 3.7130 d, 8.5310 d, and 21.1700 d, line 22):

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4", "kepler-5"]

> `tests/test_analysis.py`:     method, _ = load_method(ROOT / "config" / f"method-{request.param}.toml")

Two tests run against this fixture for every version in `GOLDEN_METHODS`:

- `test_golden_finds_the_three_injected_transits` (lines 57–68) checks that all three injected transits are recovered within period, depth, duration, and phase tolerances, with `events >= 3`, `sde >= method["search"]["sde_threshold"]`, and `passes <= method["search"]["k_max"]`.
- `test_golden_output_is_frozen` (lines 71–79) formats `method["name"]`, `passes`, `out["grid"]["periods"]`, and each signal's `period`, `t0`, `duration_hours`, `depth_ppm`, and `sde` to 6 significant digits, loads the matching fixture, and asserts exact equality:

> `tests/test_analysis.py`:     path = FIX / f"golden-expected-{method['name']}.json"

> `tests/test_analysis.py`:     assert got == json.loads(path.read_text())

`tests/fixtures/golden-expected-kepler-5.json` (lines 1–28) matches that schema: `"method": "kepler-5"`, `"passes": 4`, `"periods": 24826`, and three signals matching the three injected transits (`period` 3.71329, 8.53016, and 21.1694 d; `depth_ppm` 1157.99, 1406.83, and 1361.22; `duration_hours` 2.0, 3.2, and 3.8; `sde` 22.8806, 20.4215, and 16.4018). For `kepler-5`, `test_golden_output_is_frozen` therefore loads `config/method-kepler-5.toml` and asserts exact agreement against `tests/fixtures/golden-expected-kepler-5.json`.

### Execution evidence blocker

`reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (lines 1–10, 23–24, 174–175) reports **154 passed, 0 failed, 0 skipped**, with exit status 0, including both `kepler-5` golden test cases. However, that log identifies the checkout as `edef683477dc6027245cefcd0b677d9b9f56b314` and lists untracked Python files under `src/transitsieve/analysis/` (see [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)). It demonstrates a passing run in that earlier dirty checkout, not a verified reproduction at `53d0bbd1d767`.

**What closes item 12 (see open decision D5 in [Non-blocking findings](#non-blocking-findings)):** Record a clean CUDA-enabled full-suite `pytest` log at `53d0bbd1d767` (with no untracked files under `src/`) showing `tests/test_analysis.py::test_golden_output_is_frozen[kepler-5]` passing. This is satisfied by the same clean run required for item 9 and requires no sealed labels.

## Version 21

2026-12-14 22:54:52 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 4, M1 (anthropic/claude-opus-5-5))

Item 9 is **not resolved** at `53d0bbd1d767`. Item 10 is **resolved**. Neither item shows a demonstrated defect. The gap in item 9 is missing evidence at the pinned commit.

- The CUDA suite ran and passed, and the open splits were re-evaluated with identical counts.
- The executed log belongs to another commit, and that checkout held untracked source files.
- The source-side kernel and config hashes in the provenance note were recomputed in this room and match (`script:s4c83b4a1`).

### Item 9: backend, `max_cuda_days`, and an executed CUDA log at the freeze commit

`provenance/phase1-sealed-kepler-5.md` and `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: **Not resolved.** Evidence is missing at the pinned commit. No defect has been demonstrated.

**The backend is named.**
- `provenance/phase1-sealed-kepler-5.md`, under "The path", says the runs used `--backend cuda`.
- That backend runs the whole period grid on CUDA and is implemented in `src/transitsieve/analysis/cuda.py`.
- The note distinguishes it from the banded backend `src/transitsieve/analysis/backends/cuda_bls.py`.

**`max_cuda_days` is not named.**
- A repository search at `53d0bbd1d767` finds no line of `config/method-kepler-5.toml` containing `max_cuda_days`.
- `provenance/phase1-sealed-kepler-5.md` does not mention it either.
- The key may belong only to the banded backend, which the runs did not use. In that case it would not apply.
- Neither file says so. This review does not read `src/transitsieve/analysis/backends/cuda_bls.py` (see "Explicitly left out" in [Scope and commit](#scope-and-commit)).

**The CUDA tests ran and passed.**
- Line 3 of the log shows the command `TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs`.
- Lines 73–78 show `tests/test_cuda.py` cases passing, among them:
  - `test_spectrum[likelihood-True]`;
  - `test_spectrum[snr-False]`;
  - `test_ties_keep_first_duration_and_phase`;
  - `test_masked_passes_on_kepler_fixture[kepler-5]`;
  - `test_masked_passes_on_kepler_fixture[kepler-6]`.
- The run ends with:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ======================= 154 passed in 377.94s (0:06:17) ========================

**The log is not at the freeze commit, and its checkout was not clean.**
- Line 1 names `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`.
- Lines 4–8 list untracked files. Three of them are Python sources under `src/transitsieve/analysis/`:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/prepared.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/profile.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/trace.py

None of the three exists in the snapshot at `53d0bbd1d767`. `build_differs` in `src/transitsieve/evaluate/run.py` (lines 99–101) treats untracked Python files under `src/transitsieve` as a different build (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). By the code's own rule, this run is not evidence for a committed build.

**The records cited here do not establish equivalence.** This review checked three records for a statement tying `edef683477dc` to `53d0bbd1d767`:

- `provenance/phase1-sealed-kepler-5.md`;
- the log above;
- `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.

These are the only two files in the evidence directory plus the provenance note. What they show:

- The equivalence claim in `provenance/phase1-sealed-kepler-5.md` is made "at `f2e1471`", not at `edef683477dc` or `53d0bbd1d767`. It covers `src/transitsieve/analysis`, `src/transitsieve/records`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh` and the method file.
- None of the three records states what changed in `src/transitsieve/evaluate/` or `tests/` between `edef683477dc` and `53d0bbd1d767`.
- Other files in the snapshot were not searched for such a statement.
- The room cannot run `git diff`.

The conclusion is therefore limited: equivalence is not established by the cited records. It is not claimed to be absent from every file in the snapshot.

**What would close item 9:**
1. A `TRANSITSIEVE_TEST_CUDA=1` full-suite log executed at `53d0bbd1d767`, with no `??` line under `src/`, committed under `reviews/2026-12-14-kepler-5-followup/evidence/`. Alternatively, a committed record that names the files changed between `edef683477dc` and `53d0bbd1d767` and shows that none affects the run.
2. One sentence, in `provenance/phase1-sealed-kepler-5.md` or `config/method-kepler-5.toml`, saying whether `max_cuda_days` applies to `--backend cuda`, and giving its value if it does.

### Item 10: a SHA-256 of `bls.so`, or of `bls.cu` and its build inputs

`provenance/phase1-sealed-kepler-5.md`, "Identity": **Resolved.**

**What the note records:**
- The SHA-256 of the loaded library:

> `provenance/phase1-sealed-kepler-5.md`: - **Identity.** Built 2026-12-12 18:01 CET, unchanged since, before any of the runs. SHA-256

- The SHA-256 values of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh` and `uv.lock`.
- The toolchain: nvcc 13.5, driver 620.73.04, sm_75.
- A `cuobjdump` comparison showing identical SASS and PTX for a rebuild of today's `bls.cu`.
- A statement that a rebuild is not byte-identical.

This satisfies either form the requirement allows.

**Recomputed in this room (`script:s4c83b4a1`, a self-tested pure-JS SHA-256):**
- `config/method-kepler-5.toml` gives `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`. This equals the recorded value and "Path to ASSENT" condition 3 in `reviews/2026-12-14-kepler-5/result.md`.
- `src/transitsieve/analysis/bls.cu` gives `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be`. This equals the recorded value.

**What remains, not blocking:**
- The hashes sit in a provenance note rather than in the run record. The note states "The run itself records only the method file's SHA-256" (N1). D2 accepts this location.
- The hashes of `bls.so`, `scripts/build-cuda.sh` and `uv.lock`, and the `cuobjdump` comparison, rest on the owner's record (N2).

### The re-evaluation of the open splits

This is part (a) of the reproducibility clause, which bears on items 7 and 8. The new evaluator was run on the open splits, and the counts are unchanged:

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | threshold | `6bc46423f52a` | `3b2e054370fe` | 145 / 175 | identical |

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | development | `6bc46423f52a` | `3b2e054370fe` | 449 / 514 | identical |

The printed summaries in the same file agree field for field, apart from `evaluator`. For example:

| Split | `dr25_pipeline.same_trains` | `physical` |
|---|---|---|
| threshold | 155/175 | 166/177 |
| development | 464/514 | 491/525 |

`3b2e054370fe` equals the evaluator digest recomputed at the pin (`script:s4c83b4a1`) and the digest fixed in `preregistrations/phase1/2026-12-14.md`. The re-evaluation therefore ran with the pinned `src/transitsieve/evaluate/*.py`.

The file still names no commit (N3). The match covers the evaluator sources only, not the rest of the checkout.

### Open decision

D1 asks whether the run at `edef683477dc` can stand for `53d0bbd1d767`. The recommendation is **no**, for two reasons:
- The cited records do not establish what changed between the two commits.
- The log's checkout carried untracked analysis sources.

Re-running the suite at the pin takes about 6 min 18 s according to the log and needs no sealed label.

## Version 22

2026-12-14 22:55:50 CET · M3 (openai/gpt-6.2-sol) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 5, M3 (openai/gpt-6.2-sol))

At `53d0bbd1d767`, the evaluator digest matches the preregistration. Items 4–7 remain **Not resolved** because the review record does not establish the clause-to-code comparisons below. Item 8 remains **Not resolved** only because the stored `Preregistration` hash has not been verified. These are evidence gaps, not demonstrated mismatches. Item numbering follows `reviews/2026-12-14-kepler-5/result.md`, lines 469–485.

| Item | File and location | Status and evidence |
|---|---|---|
| 4 — Eligibility | `preregistrations/phase1/2026-12-14.md`: eligibility rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved.** The previous review requires the a/R* cut to apply only when `i_dor` is supplied and missing Rp/R* to count as zero. The pinned comparison still needs to cite the branches implementing both missing-value cases and verify that the code and text agree at the a/R* cutoff itself. |
| 5 — Expected SNR | `preregistrations/phase1/2026-12-14.md`: expected-SNR rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved.** The previous review requires both the noise estimate and the finite in-transit cadence count to come from the prepared series. Cite the estimator and its caller to establish the origin of both inputs, and compare the implemented threshold, including equality, with the preregistered cut. |
| 6 — DR25 comparisons | `preregistrations/phase1/2026-12-14.md`: DR25 clauses; `src/transitsieve/evaluate/references.py`, `src/transitsieve/evaluate/match.py`, and `src/transitsieve/evaluate/run.py`: reference selection, matching, and summary | **Not resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` reports open-split results, but matching counts do not establish matching definitions. For each of `same_trains`, `unfiltered`, and `physical`, cite the code that selects denominator members and counts numerator matches. Compare the populations and matching rules to the corresponding clause, then cite the decision logic to distinguish comparisons with a pass/fail target from those reported only. |
| 7 — Reproducibility | `preregistrations/phase1/2026-12-14.md`: reproducibility clause; `src/transitsieve/evaluate/run.py`: `EvaluationRow` writing and aggregation | **Not resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` documents repeats on development and threshold inputs. The reported new evaluator digest matches the pinned evaluator, but this repeat does not demonstrate the separate requirement to re-derive results from stored `EvaluationRow` records. Cite both parts of the clause, identify the stored fields and aggregation rules needed to reconstruct the counts and pass decision, and verify that the second check can be done without rerunning the analysis or consulting sealed labels. |
| 8 — Evaluator digest and recorded preregistration hash | `preregistrations/phase1/2026-12-14.md`: `Evaluator digest` row; `src/transitsieve/evaluate/run.py`: `evaluator_digest` (lines 51–57), `guard` (lines 136–146) | **Not resolved — stored hash only.** `script:s4c83b4a1` supersedes the failed `script:s0ddc26e8` and confirms the committed evaluator digest. The same run computes the preregistration file SHA-256, but the review record does not show the value stored in the `Preregistration` record for `kepler-5`. The guard’s comparison is not proof that the record contains that value. |

### Item 8: verified hashes and remaining evidence

`script:s4c83b4a1` used a self-tested JavaScript SHA-256 implementation with UTF-8 encoding and no `TextEncoder`. It hashed the Python files directly under `src/transitsieve/evaluate/` in sorted basename order, feeding each basename, one NUL byte, and the file bytes. The first 12 hex digits are `3b2e054370fe`. This matches both the committed digest and the new evaluator column in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`. The latter match identifies the evaluator sources, not the entire checkout.

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `3b2e054370fe` (SHA-256 over `src/transitsieve/evaluate/*.py`; `evaluate --open` refuses another) |

The independent SHA-256 of `preregistrations/phase1/2026-12-14.md` is `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f` (`script:s4c83b4a1`). Close item 8 by citing a record or evidence file that shows this exact value in the `Preregistration` record for `kepler-5`. The separate config and kernel source hash results from the same run are reported in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).

**Open decision D4 — clear items 4–8 for freeze?** **No.** Treat the digest computation as complete; do not repeat it unless the evaluator sources change. Complete the pinned source comparisons for items 4–7 and verify the stored hash for item 8. None of these checks requires sealed labels or an opening attempt.

## Version 23

2026-12-14 22:55:56 CET · M2 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 5, M2 (google/gemini-4-neon))

**REQUIRED CHANGES** at commit `53d0bbd1d767`.

Method version `kepler-5` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until the open checks below are closed. A follow-up review must then return `ASSENT` naming the freeze commit.

### Hash verification completed at `53d0bbd1d767`

A pure-JavaScript SHA-256 with hand-written UTF-8 encoding ran successfully (`script:s4c83b4a1`), self-checked against `sha("abc") = ba7816bf…f20015ad`. It replaces the failed `script:s0ddc26e8` (N4) and establishes the following values at the pinned commit:

- **Evaluator digest.** Hashing the six files directly under `src/transitsieve/evaluate/` in sorted order (`__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py`, `run.py`), each as name + NUL + bytes, gives **`3b2e054370fe`** (first 12 hex digits). This matches the preregistration:

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `3b2e054370fe` (SHA-256 over `src/transitsieve/evaluate/*.py`; `evaluate --open` refuses another) |

  It also matches the new-evaluator column in `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`, confirming that the open-split re-evaluation ran with the pinned evaluator sources.

- **Config hash.** `config/method-kepler-5.toml` → `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, matching "Path to ASSENT" condition 3 in `reviews/2026-12-14-kepler-5/result.md` and `provenance/phase1-sealed-kepler-5.md`.

- **Kernel source hash.** `src/transitsieve/analysis/bls.cu` → `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be`, matching `provenance/phase1-sealed-kepler-5.md`.

- **Preregistration file hash.** `preregistrations/phase1/2026-12-14.md` → `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f`.

**Effect on the status table.** With `script:s4c83b4a1` recorded:

- **Item 10 is Resolved** (as already reflected in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)); the `bls.so` hash and `cuobjdump` comparison rest on the owner's record (N2, D2).
- **Item 8 is Resolved for the evaluator digest half**; only verification of the stored `Preregistration` record's SHA-256 remains open (Required change 2 below).
- **"Path to ASSENT" conditions 3 and 4** in `reviews/2026-12-14-kepler-5/result.md` are met for the config hash and evaluator digest.

### Demonstrated code defects

None. Items 1–3 are **Resolved** ([Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)), Item 10 is **Resolved** ([Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)), Item 11 is **Resolved** ([Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file)), and the source-level check of Item 12 passes ([Item 12: reproducibility](#item-12-reproducibility)). No recomputed hash contradicts a recorded value.

### Required changes (missing evidence, no demonstrated defect)

1. **Items 4–7: preregistration against the evaluator.** Files: `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/eligibility.py`, `src/transitsieve/evaluate/match.py`, `src/transitsieve/evaluate/references.py`, `src/transitsieve/evaluate/run.py`.
   - **Reason:** [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) does not yet record the clause-to-function comparison for the eligibility rule (item 4), the expected-SNR inputs (item 5), the three DR25 comparisons `same_trains`, `unfiltered`, and `physical` (item 6), and the two-part reproducibility clause (item 7). The evaluator digest match confirms the files are the ones named in the preregistration, not that the prose matches what those functions compute.
   - **What closes it:** Complete and record the four clause-to-function comparisons in [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) from the pinned snapshot. Any mismatch found becomes a demonstrated defect requiring a text or code fix (and, if code changes, a new evaluator digest).

2. **Item 8: recorded preregistration hash.** Files: `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/run.py` (`guard`, lines 138–142).
   - **Reason:** `guard` refuses to open unless the stored `Preregistration` record's `sha256` equals the file's SHA-256. This room has not yet verified the stored record's value against `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f` (`script:s4c83b4a1`).
   - **What closes it:** Confirm via a committed record or evidence file that the `Preregistration` record for `kepler-5` holds `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f` (or re-record it before any opening attempt).

3. **Item 9: clean CUDA log at the freeze commit, and `max_cuda_days`.** Files: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` (lines 1–8) and `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** The executed log was taken at `edef683477dc`, not `53d0bbd1d767`, and its checkout contained three untracked Python files under `src/transitsieve/analysis/`, which `build_differs` treats as a different build (D1). Neither `provenance/phase1-sealed-kepler-5.md` nor `config/method-kepler-5.toml` addresses `max_cuda_days` (D3).
   - **What closes it:**
     - (a) Commit a clean `TRANSITSIEVE_TEST_CUDA=1` full-suite `pytest` log executed at the freeze commit (with no `??` entries under `src/`) under `reviews/2026-12-14-kepler-5-followup/evidence/`.
     - (b) Add one sentence in `provenance/phase1-sealed-kepler-5.md` (or `config/method-kepler-5.toml`) stating whether `max_cuda_days` applies to `--backend cuda`, and giving its value if it does.

4. **Item 12: golden output execution at the freeze commit.** Files: `tests/test_analysis.py` (`test_golden_output_is_frozen`, lines 71–79) and `tests/fixtures/golden-expected-kepler-5.json`.
   - **Reason:** The source check of `test_golden_output_is_frozen` and `tests/fixtures/golden-expected-kepler-5.json` is complete and passes ([Item 12: reproducibility](#item-12-reproducibility)), but the only passing execution log is the dirty `edef683477dc` run (D5).
   - **What closes it:** Confirm that the clean full-suite log from Required change 3 shows `tests/test_analysis.py::test_golden_output_is_frozen[kepler-5]` passing at the freeze commit.

Required change 1 can be closed directly from the pinned snapshot; Required changes 2–4 require no sealed labels and no opening attempt (and Required changes 3 and 4 are satisfied by a single clean CUDA-enabled test run, about six minutes per the existing log).

### Final verdict

**REQUIRED CHANGES** at `53d0bbd1d767`.

## Version 24

2026-12-14 22:56:42 CET · M3 (openai/gpt-6.2-sol) · changed: Scope and commit

### Scope and commit (rev. 5, M3 (openai/gpt-6.2-sol))

This follow-up reviews `github.com/jeamy/transitsieve` at the pinned commit `53d0bbd1d767` for method version `kepler-5`, defined in `config/method-kepler-5.toml`. It checks the twelve blockers from the **REQUIRED CHANGES** verdict at `b29a1509c304` (`b29a150`). The item numbering and requirements come from `reviews/2026-12-14-kepler-5/result.md`, “Verdict,” lines 469–485, and `reviews/2026-12-14-kepler-5/notes.md`, “What follows from it.” Only an **ASSENT** naming the pin can clear this review’s freeze requirement and permit the one-time sealed Phase 1 opening; see “Path to ASSENT” in the previous result.

### Path to assent

The previous review requires items 1–8 to be addressed with their tests and items 9–12 to be supported by cited source reads or executed logs. Those two conditions remain open as shown below. Its other two conditions are **met**: `script:s4c83b4a1` recomputed the SHA-256 of `config/method-kepler-5.toml` as `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, matching “Path to ASSENT,” and the evaluator digest as `3b2e054370fe`, matching the `Evaluator digest` row in `preregistrations/phase1/2026-12-14.md`. The latter match does not establish the value stored in the separate `Preregistration` record.

### Status of items 1–12

**Not resolved** means the cited evidence does not yet close the item. The open items below are evidence gaps, not demonstrated code defects. Closure steps and recommendations appear in the linked sections, the [Open decisions](#open-decisions) table, and the [Verdict](#verdict).

| Item | File and location at the pin | Status and evidence |
|---|---|---|
| 1 — Bind `ReviewAssent` to the running build | `src/transitsieve/evaluate/run.py`: `build_differs`, lines 82–103; `guard`, lines 111–146 | **Resolved.** Source checks and refusal tests in `tests/test_evaluate.py`, lines 198–208 and 262–289; see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard). |
| 2 — Check the preregistration hash and evaluator digest before worker submission | `src/transitsieve/evaluate/run.py`: `preregistered_evaluator`, lines 105–108; `guard`, lines 136–146; `cmd_evaluate`, lines 312–342 | **Resolved.** Source ordering and tests in `tests/test_evaluate.py`, lines 174–183 and 211–221; see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard). |
| 3 — Claim each sealed split once, before `HostRows` lookup | `src/transitsieve/evaluate/run.py`: `claim_opening`, lines 149–164; `cmd_evaluate`, lines 314–327 | **Resolved.** Source ordering and synthetic repeat and concurrency tests in `tests/test_evaluate.py`, lines 224–255; see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard). |
| 4 — Apply the a/R* cut only when `i_dor` is supplied; count missing Rp/R* as zero | `preregistrations/phase1/2026-12-14.md`: eligibility rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved.** The review does not yet cite the pinned branches implementing both missing-value cases and the cutoff boundary; see [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| 5 — Compute expected SNR from prepared-series noise and finite in-transit cadences | `preregistrations/phase1/2026-12-14.md`: expected-SNR rule; `src/transitsieve/evaluate/eligibility.py` | **Not resolved.** The review does not yet trace both inputs from the prepared series or compare the implemented threshold with the clause; see [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| 6 — Specify the three DR25 comparisons: `same_trains`, `unfiltered`, and `physical` | `preregistrations/phase1/2026-12-14.md`: DR25 clauses; `src/transitsieve/evaluate/references.py`, `src/transitsieve/evaluate/match.py`, `src/transitsieve/evaluate/run.py` | **Not resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` reports counts, but the review does not yet establish that the populations, matching rules, and decision targets agree with the text; see [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| 7 — Repeat on non-sealed inputs and re-derive results from stored `EvaluationRow` records | `preregistrations/phase1/2026-12-14.md`: reproducibility clause; `src/transitsieve/evaluate/run.py`: row writing and aggregation | **Not resolved.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` documents the open-split repeat, not the separate re-derivation from stored rows; see [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| 8 — Fix the evaluator digest in the committed preregistration, then record the file hash | `preregistrations/phase1/2026-12-14.md`: `Evaluator digest` row; `src/transitsieve/evaluate/run.py`: `evaluator_digest`, lines 51–57; `guard`, lines 136–146 | **Not resolved — stored hash only.** `script:s4c83b4a1` verifies the evaluator digest and computes the preregistration file hash. The value in the `Preregistration` record for `kepler-5` remains unverified; see [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration). |
| 9 — Name the CUDA backend and address `max_cuda_days`; supply a CUDA-enabled full-suite log for the freeze build | `provenance/phase1-sealed-kepler-5.md`: “The path”; `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`, lines 1–8 | **Not resolved.** The note names the backend but does not address `max_cuda_days`; the log names an earlier commit and lists untracked Python sources. See [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). |
| 10 — Record SHA-256 of `bls.so` or of `bls.cu` and its build inputs | `provenance/phase1-sealed-kepler-5.md`: “Identity” | **Resolved.** The provenance note records the library and build-input hashes; `script:s4c83b4a1` independently confirms the pinned kernel source and config hashes, not the binary hash. See [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). |
| 11 — Read all nine analysis files against the method config | `config/method-kepler-5.toml` and the nine individually cited files under `src/transitsieve/analysis/` | **Resolved.** The coverage record lists full-file line ranges, including `src/transitsieve/analysis/search.py`, lines 1–236; see [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file). |
| 12 — Check golden reproducibility and attach an executed test log | `tests/test_analysis.py`: `test_golden_output_is_frozen`, lines 71–79; `tests/fixtures/golden-expected-kepler-5.json`, lines 1–28 | **Not resolved — execution evidence only.** The pin contains the test and its versioned fixture; the passing run is from the earlier checkout identified in item 9. See [Item 12: reproducibility](#item-12-reproducibility). |

### Explicitly left out

- **Sealed data and opening.** No sealed labels are inspected, and this review does not run `transitsieve evaluate --open`. Reported split counts are limited to development and threshold.
- **New test or CUDA execution and binary verification.** The review inspects the executed evidence under `reviews/2026-12-14-kepler-5-followup/evidence/` and cites sandboxed hash calculations. It does not rerun `pytest`, rebuild or execute the CUDA kernel, or independently inspect the loaded `bls.so`.
- **Git history beyond the pinned snapshot.** The room cannot diff `edef683477dc` against `53d0bbd1d767`. The earlier log is evaluated against the repository records cited in items 9–10; build equivalence is not assumed.
- **Unrelated subsystems and prior non-blockers.** No independent audit is claimed for `src/transitsieve/dossier/`, `src/transitsieve/analysis/cuda.py`, `src/transitsieve/analysis/backends/cuda_bls.py`, or `src/transitsieve/analysis/timing.py`. The previous review’s non-blocking list in `reviews/2026-12-14-kepler-5/result.md` is not re-audited except where it bears on a required item.

## Version 25

2026-12-14 22:56:48 CET · M1 (anthropic/claude-opus-5-5) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 4, M1 (anthropic/claude-opus-5-5))

`tests/test_analysis.py:test_golden_output_is_frozen` (lines 74–83) and `tests/fixtures/golden-expected-kepler-5.json` (lines 1–28): **Not resolved at `53d0bbd1d767`.** This is an execution-evidence gap, not a demonstrated defect in the test or the fixture.

The pinned source shows three things:

- the golden test selects `config/method-kepler-5.toml`;
- it loads `tests/fixtures/golden-expected-kepler-5.json`;
- it asserts exact equality between them.

What is missing is a clean executed log at the pin. The two parts are kept apart below.

Line numbers in this section come from this room's read of `tests/test_analysis.py`, lines 1–100 of 238. The verdict's Required change 4 cites lines 71–79 for the test; the correct range is 74–83.

### Source check: which config and fixture the pinned test loads

**The kepler-5 case is collected.** `GOLDEN_METHODS` (line 20) parametrizes the module-scoped `golden` fixture (lines 52–56):

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4", "kepler-5"]

**The config is chosen per version.** Each parameter loads its own method file:

> `tests/test_analysis.py`:     method, _ = load_method(ROOT / "config" / f"method-{request.param}.toml")

The module-level `METHOD` on line 18 loads `config/method-kepler-1.toml`. Only two things use it:

- the `series` helper, which takes `quality_bitmask` from it (lines 27–31);
- the grid test.

The golden case for kepler-5 is therefore analysed with `config/method-kepler-5.toml`. Its input series is cut with the kepler-1 quality bitmask. That is non-blocking as long as the fixture was written by this same test. Whether the two bitmasks differ was not checked here.

**The expected JSON is chosen by the loaded method's name.** The test asserts exact equality after rounding to 6 significant digits (lines 78–83):

> `tests/test_analysis.py`:     path = FIX / f"golden-expected-{method['name']}.json"

> `tests/test_analysis.py`:     assert got == json.loads(path.read_text())

`got` contains `method`, `passes`, `periods` and the five per-signal fields. `tests/fixtures/golden-expected-kepler-5.json` has exactly that schema:

- `"method": "kepler-5"`, which matches the `name` the path is built from;
- `"passes": 4` and `"periods": 24826`;
- three signals at 3.71329, 8.53016 and 21.1694 d, with SDE 22.8806, 20.4215 and 16.4018.

**The values are consistent with the recovery test.** `test_golden_finds_the_three_injected_transits` (lines 59–71) runs on the same kepler-5 output. It requires:

- each injected period (line 24) within 1e-3;
- depth within 30 %;
- `sde >= 9.5`, the kepler-5 `sde_threshold`;
- `passes <= k_max = 5`.

The fixture's values satisfy every one of these.

**Write-mode caveat.** Lines 81–82 rewrite the fixture instead of checking it when `TRANSITSIEVE_WRITE_GOLDEN=1`:

> `tests/test_analysis.py`:     if os.environ.get("TRANSITSIEVE_WRITE_GOLDEN") == "1":

In that mode the assertion on line 83 compares the output with itself and always passes. A log only counts as evidence if its command line does not set this variable.

### Execution evidence: why the source check is not enough

The only executed log is `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`:

- It ends with 154 passed.
- Line 3 gives a command line without `TRANSITSIEVE_WRITE_GOLDEN`.
- It was taken at `edef683477dc`, not at the pin.
- It lists untracked sources under `src/transitsieve/analysis/` (see [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).

The source check above shows the test is wired correctly. It cannot show that the pinned code reproduces the fixture's numbers.

**What closes item 12 (D5):** the clean `TRANSITSIEVE_TEST_CUDA=1` full-suite log at the freeze commit required for item 9. That log must:

- contain no `??` lines under `src/`;
- show no `TRANSITSIEVE_WRITE_GOLDEN` in its command;
- show `tests/test_analysis.py::test_golden_output_is_frozen[kepler-5]` and `tests/test_analysis.py::test_golden_finds_the_three_injected_transits[kepler-5]` passing.

The run needs no sealed labels.

## Version 26

2026-12-14 22:57:10 CET · M2 (google/gemini-4-neon) · changed: Item 11: the analysis worker, file by file

### Item 11: the analysis worker, file by file (rev. 4, M2 (google/gemini-4-neon))

Item 11 is **Resolved** at `53d0bbd1d767`. Although the initial three-way reading split assigned item 11 to M3 (as noted in thread `#d870`), M2 was assigned to author this section and read all nine listed files in full against `config/method-kepler-5.toml` (lines 1–88 of 88) at `53d0bbd1d767` before marking any file resolved. No blocking defects were found. One non-blocking observation in `src/transitsieve/analysis/read.py` (`read_star`, line 80: `flux_err` is always read from `"PDCSAP_FLUX_ERR"` regardless of `flux_col`, which is exact for `kepler-5` where `flux = "PDCSAP_FLUX"`) is recorded in [Non-blocking findings](#non-blocking-findings) (N5) rather than inline here.

### Full-file coverage log

| File | Assigned owner (initial split) | Actual reader | Lines read | Status |
|---|---|---|---|---|
| `src/transitsieve/analysis/read.py` | M3 | M2 | 1–103 of 103 | Resolved |
| `src/transitsieve/analysis/prep.py` | M3 | M2 | 1–81 of 81 | Resolved |
| `src/transitsieve/analysis/variability.py` | M3 | M2 | 1–86 of 86 | Resolved |
| `src/transitsieve/analysis/measure.py` | M3 | M2 | 1–119 of 119 | Resolved |
| `src/transitsieve/analysis/bls.cu` | M3 | M2 | 1–198 of 198 | Resolved |
| `src/transitsieve/analysis/backends/astropy_cpu.py` | M3 | M2 | 1–14 of 14 | Resolved |
| `src/transitsieve/analysis/backends/base.py` | M3 | M2 | 1–29 of 29 | Resolved |
| `src/transitsieve/analysis/run.py` | M3 | M2 | 1–222 of 222 | Resolved |
| `src/transitsieve/analysis/search.py` | M3 | M2 | 1–236 of 236 | Resolved |

### `src/transitsieve/analysis/read.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–103 of 103 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/read.py:read_star` (lines 55–103) and `keep_mask` (lines 42–46) implement `[read]` from `config/method-kepler-5.toml` (lines 31–37):
  - `quarters = [1, 17]`: `qlo, qhi = method["read"]["quarters"]` (line 57) drops quarters outside `qlo <= q <= qhi` (lines 69–71) and records `quarters_dropped` and `quarters_used`.
  - `quality_bitmask = 1130799`: `keep_mask` (lines 42–46) excludes any cadence with `(quality & bitmask) != 0` or non-finite time/flux; per-bit counts are accumulated in `by_bit` (lines 73–75, 84).
  - `flux = "PDCSAP_FLUX"`: `flux_col = method["read"]["flux"]` (line 59) selects the primary flux column (lines 76, 80). Cadences are sorted stably by `TIME` (line 88), `CROWDSAP` and `FLFRCSAP` are stored per quarter with non-finite values converted to `None` (lines 83, 97–100), and input file keys and SHA-256 digests are preserved in `Series.files` (line 93).

### `src/transitsieve/analysis/prep.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–81 of 81 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/prep.py:normalize` (lines 23–31) divides `flux` and `flux_err` per quarter by `np.nanmedian(flux[m])`, and `sap` by `np.nanmedian(sap[m])`, matching `[preprocess].normalize = "median per quarter"` (`config/method-kepler-5.toml`, line 40).
- `src/transitsieve/analysis/prep.py:clip_upward` (lines 34–46) runs up to `iterations` passes (`clip_iterations = 3`) against a 25-cadence running median, dropping only upward outliers above `sigma * mad` (`clip_sigma_upper = 4.0`, `mad = 1.4826 * median(|resid - median(resid)|)`).
- `src/transitsieve/analysis/prep.py:segments` (lines 49–52), `window_days` (lines 55–57), and `detrend` (lines 60–80) implement `[preprocess].gap_days = 0.5` and `[detrend]` (`method = "biweight"`, `window_factor = 3.0`, `window_min_days = 2.0`, `edge_cutoff_days = 0.0`, `savgol_polyorder = 2`):
  - `window_days` computes `max(window_min_days, window_factor * d_max_days)` (line 57).
  - `detrend` splits on `gap_days` and calls `wotan.flatten` with `method`, `window_length=w`, `edge_cutoff=d["edge_cutoff_days"]`, and `break_tolerance=gap_days` for `"biweight"` and `"median"` (lines 68–70), or `savgol_filter` with `savgol_polyorder` for `"savgol"` (lines 71–76).

### `src/transitsieve/analysis/variability.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–86 of 86 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/variability.py:remove` (lines 51–85), `harmonic_model` (lines 23–36), and `box_gain` (lines 39–48) implement `[variability]` (`config/method-kepler-5.toml`, lines 52–57):
  - `periods_days = [0.1, 10.0]` and `window_fraction = 0.5`: `hi = min(hi, cfg["window_fraction"] * window_days)` (lines 55–56) bounds the Lomb-Scargle search to `[1/hi, 1/lo]`.
  - `max_components = 10` and `min_snr = 20.0`: iterates up to `max_components` (line 63) and stops with `reason = "snr"` when peak amplitude SNR falls below `min_snr` (lines 71–73).
  - `harmonics = 3`: `harmonic_model` fits a per-quarter constant and `n` harmonics, charging `2 * n` parameters per quarter (lines 23–36).
  - Box guard: compares `sine = chi2_gain - 2 * k` against `box = max(box_gain(1/f), box_gain(2/f)) - 2 * 3` (lines 75–76, with `box_gain` multiplying astropy's likelihood power by `2.0`, line 48) and stops with `reason = "box"` when `sine <= box` (lines 78–80).

### `src/transitsieve/analysis/measure.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–119 of 119 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/measure.py:measure` (lines 42–85) masks other candidates with half-width `o.duration * (0.5 + method["search"]["mask_buffer"])` (line 46, `mask_buffer = 0.5`), falls back to masking only earlier passes with `masked_by_later = True` if later masks cover all transits of `c` (lines 50–52, 80–81), and extracts depth, odd/even depth difference, secondary eclipse depth, per-event log-likelihoods, and median `CROWDSAP`/`FLFRCSAP` via `BoxLeastSquares.compute_stats`. Non-finite outputs are mapped to `None` via `_finite`, `_ppm`, and `_sigma` (lines 30–39).
- `src/transitsieve/analysis/measure.py:centroid_shift` (lines 88–118) computes per-event in-transit (`0.5 * duration`) minus nearby out-of-transit (`1.0` to `3.0 * duration`) centroid offsets, averages per quarter, computes chi-square significance where a quarter has at least two events, and converts pixels to arcseconds using `[measure].pixel_arcsec = 3.98` (line 117).

### `src/transitsieve/analysis/bls.cu`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–198 of 198 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/bls.cu:fit_periods` (lines 41–122) implements FP64 BLS on Astropy's phase grid with one block (64 threads) per trial period:
  - Warp-ordered phase-bin accumulation (`__match_any_sync`, `__ffs`, `__shfl_sync`, lines 54–76) preserves CPU summation order across coinciding bins.
  - Lane 0 copies the `oversample` wrap-around bins and builds prefix sums (lines 79–87).
  - Duration/phase scoring (lines 91–107) computes `likelihood` (`0.5 * win * depth * depth`) or `snr` (`depth / sqrt(1 / win + 1 / wout)`) for `depth >= 0`, with deterministic tie-breaking by `order = (long long)k * stride + phase` in the block reduction (lines 105, 115–119).
- `src/transitsieve/analysis/bls.cu:bls_check` (lines 134–138) and `bls_v2` (lines 140–198) manage shared vs. global histogram buffers (`shared <= 24 * 1024`), query `cudaMemGetInfo` against `limit_mib`, halve `batch` on `cudaErrorMemoryAllocation`, and copy results back to host.

### `src/transitsieve/analysis/backends/astropy_cpu.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–14 of 14 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/astropy_cpu.py:spectrum` (lines 6–14) iterates over `p.blocks`, restricts `p.durations[:k]` to durations strictly shorter than `p.periods[a]` (line 11), calls `BoxLeastSquares(t, y, dy).power(p.periods[a:b], durs, objective=objective, oversample=oversample)`, and concatenates the four arrays into a `Spectrum`.

### `src/transitsieve/analysis/backends/base.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–29 of 29 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/backends/base.py` defines `Plan` (lines 7–16, including `describe()`), `Spectrum` (lines 19–24), and the `SpectrumBackend` protocol (lines 27–29) matching both CPU and CUDA backends.

### `src/transitsieve/analysis/run.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–222 of 222 (full file). **Status:** Resolved.
- `src/transitsieve/analysis/run.py:prepare_series` (lines 55–75) executes the pipeline in the documented order: `prep.normalize`, optional quarter scrambling (`transforms.scramble`), `prep.clip_upward` (`clip_sigma_upper`, `clip_iterations`), `search.plan`, `prep.detrend`, optional inversion (`transforms.invert` for `inv`), and `variability.remove` when `"variability" in method`.
- `src/transitsieve/analysis/run.py:analyse_series` (lines 78–89), `_round` (lines 92–99), and `analyse_star` (lines 102–141) run `search.sieve` and `measure`, round floats to 12 significant digits for deterministic record digests, and write `QualityCut`, `Signal`, and `StarAnalysis` records keyed by method name, KIC, and variant, carrying the method file's SHA-256.
- `src/transitsieve/analysis/run.py:cmd_analyse` (lines 182–222) records `MethodVersion`, skips tasks already in `done_of` unless `replay=True`, caps CUDA at 1 worker (`cap = 1 if backend == "cuda" else limits.max_workers()`, line 191), runs `cuda.check_device` before submitting CUDA tasks (lines 201–208), and executes workers under `limits.Throttle`.

### `src/transitsieve/analysis/search.py`

- **Assigned owner:** M3. **Actual reader:** M2. **Lines read:** 1–236 of 236 (full file, including lines 201–236 unread in the previous review). **Status:** Resolved.
- Grid and duration planning (`d_circ_days`, lines 41–44; `ceiling_days`, lines 47–54; `durations_days`, lines 57–61; `period_grid`, lines 64–71; `plan`, lines 74–88) implement every `[grid]` key in `config/method-kepler-5.toml` (lines 59–69): `period_min_days`, `period_max_days`, `oversampling`, `duration_min_hours`, `duration_max_hours_fallback`, `duration_cap_dcirc`, `duration_max_duty`, and `durations_per_octave`.
- `src/transitsieve/analysis/search.py:spectrum` (lines 91–107) dispatches `"cpu"`, `"cuda"`, or a custom backend, passes `bls_oversample` (5 in `kepler-5`), and validates output shapes against `p.periods.shape`.
- `src/transitsieve/analysis/search.py:normalized` (lines 110–124) and `sieve` (lines 150–211) implement `[search]` (`objective = "likelihood"`, `k_max = 5`, `max_passes = 10`, `sde_threshold = 9.5`, `mask_buffer = 0.5`, `spectrum_block = 6667`, `spectrum_mad_floor = 0.5`, `repeat_tolerance = 0.005`):
  - Stops cleanly on empty mask or non-finite normalized spectrum (lines 159–161, 172–177).
  - Masks each peak with `c.duration * (0.5 + s["mask_buffer"])` (line 193).
  - Detects repeats within `repeat_tolerance` (falling back to `harmonic_tolerance`, line 194) and appends them to `same.aliases` with `ratio = 1.0` and `repeat = True` without consuming a `k_max` slot (lines 195–206).
- `src/transitsieve/analysis/search.py:merge_aliases` (lines 214–236) implements the alias keys (`harmonics = [0.3333333333, 0.5, 2.0, 3.0]`, `harmonic_tolerance = 0.002`, `harmonic_epoch_tolerance = 0.5`): sorting candidates by descending `sde`, it folds a weaker candidate into a stronger host when `abs(ratio / h - 1) <= harmonic_tolerance` and the epoch offset modulo `min(c.period, k.period)` is within `harmonic_epoch_tolerance * max(c.duration, k.duration)`, then returns kept candidates in pass order.
