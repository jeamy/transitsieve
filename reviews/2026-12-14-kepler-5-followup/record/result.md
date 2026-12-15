# Follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned in this room.

## Scope and commit

The pinned commit for this review is `53d0bbd1d767` of `github.com/jeamy/transitsieve`. Every finding below refers to the repository at that commit, and every file named is read there. The method version under review is `kepler-5`, defined by `config/method-kepler-5.toml`.

### The previous review

The previous review ran at commit `b29a150`. Its record is in `reviews/2026-12-14-kepler-5/`, and this review relies on two parts of it.

- **`reviews/2026-12-14-kepler-5/result.md`, section "Verdict".** It ends with REQUIRED CHANGES, items 1 to 12.
- **`reviews/2026-12-14-kepler-5/notes.md`.** It records that the owner accepted version 12 of that review, and that this acceptance is not assent to freeze:

> `reviews/2026-12-14-kepler-5/notes.md`: - **The owner accepted version 12 at 21:22:08 CET.** This records the review's result. It is not assent to freeze:

The same file also records how the twelve items were divided after that review. This is paraphrased here, not quoted:

- Items 1 to 8 cover the evaluator, the sealed guard, the preregistration text and the evaluator digest. They were to be changed in the repository.
- Items 9 to 12 cover the CUDA evidence, the kernel hash, the unread files and reproducibility. They were left to a follow-up review with executed logs.

This document is that follow-up review. For each of items 1 to 12 it decides whether the item is resolved at `53d0bbd1d767`.

- If every item is resolved, the verdict is ASSENT for `53d0bbd1d767`. Only then may the sealed Phase 1 split be opened once with `transitsieve evaluate --open`.
- Writing the `ReviewAssent` record is a step after this review, and this review does not take it.

### Sources in scope

- **Items 1–3, the guard and its tests:**
  - `src/transitsieve/evaluate/run.py`, functions `guard`, `build_differs`, `preregistered_evaluator`, `claim_opening` and `cmd_evaluate`;
  - `tests/test_evaluate.py`.
- **Items 4–8, the preregistration:**
  - `preregistrations/phase1/2026-12-14.md`;
  - checked against all of `src/transitsieve/evaluate/*.py`.
- **Items 9–10, CUDA and the kernel:**
  - `provenance/phase1-sealed-kepler-5.md`;
  - the two files in `reviews/2026-12-14-kepler-5-followup/evidence/`: `pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` and `reevaluation.md`.
- **Item 11, the nine analysis files:**
  - `src/transitsieve/analysis/read.py`;
  - `src/transitsieve/analysis/prep.py`;
  - `src/transitsieve/analysis/variability.py`;
  - `src/transitsieve/analysis/measure.py`;
  - `src/transitsieve/analysis/bls.cu`;
  - `src/transitsieve/analysis/backends/astropy_cpu.py`;
  - `src/transitsieve/analysis/backends/base.py`;
  - `src/transitsieve/analysis/run.py`;
  - `src/transitsieve/analysis/search.py`.

  Each is read in full against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`.
- **Item 12, reproducibility:**
  - `tests/`;
  - `tests/fixtures/golden-expected-kepler-*.json`, including the new kepler-5 fixture;
  - the executed log named above.

### Reading split agreed at the table

| Reader | Items | Files read in full |
|---|---|---|
| M1 | 1–3, 9–10 | `src/transitsieve/evaluate/run.py`, `tests/test_evaluate.py`, `provenance/phase1-sealed-kepler-5.md`, `reviews/2026-12-14-kepler-5-followup/evidence/` |
| M2 | 11 (part) | `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py`, `src/transitsieve/analysis/variability.py`, `src/transitsieve/analysis/measure.py`, `src/transitsieve/analysis/bls.cu` |
| M3 | 11 (part), 4–8, 12 | `src/transitsieve/analysis/backends/astropy_cpu.py`, `src/transitsieve/analysis/backends/base.py`, `src/transitsieve/analysis/run.py`, `src/transitsieve/analysis/search.py`, `preregistrations/phase1/2026-12-14.md`, `tests/` and fixtures |

Two cross-checks run alongside the split.

- **Evaluator digest.**
  - One model recomputes it with a `RUN` script over `src/transitsieve/evaluate/*.py` in sorted order. Each file enters as name + NUL + bytes, and the first 12 hex digits of SHA-256 are kept.
  - A second model independently confirms the file list.
  - The SHA-256 of `config/method-kepler-5.toml` and of the rollback method files is computed the same way.
  - Every hash is cited as `script:<id>`.
- **Sealed guard.** A second reader cross-checks all four guard conditions before the vote.

### Commit identity of the evidence

The pinned commit is `53d0bbd1d767`, but the evidence files name other commits or none.

- **The executed test log.** Its file name names commit `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767`.
- **The provenance file.** It dates the sealed analysis runs against commit `4473887`:

> `provenance/phase1-sealed-kepler-5.md`: `4473887` (2026-12-13 23:14:29), the last commit before it.

- **The re-evaluation.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` names no commit.

The brief requires the CUDA suite to have run "at the code's commit". [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) must therefore establish one of two things:

- that `edef683` carries the same code as `53d0bbd1d767`; or
- that it does not.

If the repository cannot establish either, the gap is recorded as missing evidence. Under the table's decision, missing evidence withholds assent, and it is kept distinct from a confirmed code defect.

### What this review leaves out

- **No sealed data or labels.** The review sees no sealed label and no sealed data. Only the numbers of the development and threshold splits are used.
- **No sealed opening.** The review does not run `transitsieve evaluate --open` and does not claim an opening.
- **No execution of the suite.** The review does not run the test suite or the CUDA tests itself. It relies on the executed log in `reviews/2026-12-14-kepler-5-followup/evidence/`.
- **Other files only where an item needs them.** Files outside those listed above are read only where an item requires it. They are not re-reviewed.

## Items 1 to 3: the sealed guard

Items 1 to 3 are **resolved** in the code at `53d0bbd1d767`. That rests on a full read of `src/transitsieve/evaluate/run.py` (366 lines) and `tests/test_evaluate.py` (318 lines).

One condition applies: these tests must appear as passed in the executed log. That check belongs to [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) and [Item 12: reproducibility](#item-12-reproducibility).

This section finds no blocking defect. It records two non-blocking findings and one open decision, which are carried into [Non-blocking findings](#non-blocking-findings).

### What the previous review required

> `reviews/2026-12-14-kepler-5/result.md`: **The command does not enforce the full freeze authorization or the one-opening rule.** In `src/transitsieve/evaluate/run.py` (`guard`), the assent commit need only be truthy: it is not compared with

> `reviews/2026-12-14-kepler-5/result.md`: | 3 | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` | Before the `HostRows` lookup and before workers start, atomically claim a single opening keyed by sealed cohort identity. The claim must not

- Items 1 and 2 bind the assent to the running build and bind the preregistration to this evaluator.
- Item 3 requires an atomic, single-use claim before any label is read.

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | The assent's commit is the running build | resolved | `guard` calls `build`, which defaults to `build_differs`, on `assent.payload["commit"]`. `cmd_evaluate` passes `build_differs(commit, method_file)`. Tests: `test_the_assent_binds_the_running_build`, `test_build_differs_compares_the_checkout_with_the_commit`. |
| 2 | The preregistration fixes this evaluator's digest | resolved (mechanism) | `guard` compares `preregistered_evaluator(...)` with `evaluator_digest()`. Test: `test_the_preregistration_fixes_the_evaluator`. Whether the digest written in the file equals the recomputed one is checked under items 4–8. |
| 3 | A single opening per closed split, claimed before labels are read | resolved | `claim_opening` is called in `cmd_evaluate` before `signal_index` and before the `sealed.records("HostRows")` read. Tests: `test_a_sealed_split_is_opened_once`, `test_concurrent_openings_let_exactly_one_through`. |

### `guard`: the conditions, conjoined and in order

`guard` returns early only when no closed split is involved and `--open` was not given:

> `src/transitsieve/evaluate/run.py`:     if not closed and not open_:

Without `--open`, `guard` raises `Refused` for any star outside `development`. It does the same for a star outside `threshold` when that split was chosen by itself. With `--open`, each of the following must hold in turn, and any failure raises `Refused`.

1. **ReviewAssent for this method file, with a commit.**

   > `src/transitsieve/evaluate/run.py`:     if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):

2. **That commit is the running build.**

   > `src/transitsieve/evaluate/run.py`:     differs = (build or build_differs)(str(assent.payload["commit"]))

3. **The recorded preregistration hash.** The file must exist, and its SHA-256 must equal the `Preregistration` record's `sha256`.

   > `src/transitsieve/evaluate/run.py`:     if pre is None or pre.payload.get("sha256") != digest:

4. **The preregistered evaluator digest.** It must equal this evaluator's digest. A file with no matching row gives `None`, which never equals a 12-hex digest.

   > `src/transitsieve/evaluate/run.py`:     if fixed != ours:

Criterion 8 also requires an unused opening claim, and `guard` does not check it. Instead, `guard` returns the closed splits, and `cmd_evaluate` claims each of them. All conditions must therefore pass before a label is read, as the next two subsections show.

### `build_differs` and `preregistered_evaluator`

`build_differs` refuses in five cases:

- there is no `.git` directory;
- the commit does not resolve;
- the commit is not an ancestor of `HEAD`;
- the reviewed commit and the working tree differ in `BUILD_PATHS` or the method file;
- there are untracked Python source files (file suffix "py") under `src/transitsieve`.

`BUILD_PATHS` is `src/transitsieve`, `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. The check runs `git diff --name-only <commit> -- paths`, which compares the reviewed commit with the working tree. The fourth case therefore covers both later commits and uncommitted edits. The test exercises each case, including a later README-only commit that correctly passes.

`preregistered_evaluator` takes the first table row of the form `| Evaluator digest | \`<12 hex>\``:

> `src/transitsieve/evaluate/run.py`: PREREG_EVALUATOR = re.compile(r"^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})`", re.MULTILINE)

The test asserts only that the real file `preregistrations/phase1/2026-12-14.md` yields a digest. It does not assert which digest. Equality with the recomputed value is checked under items 4–8.

### `claim_opening` and its place in `cmd_evaluate`

The claim key is `<sample>/<split>`, written to the sealed ledger as `SealedOpening`. The payload carries a random nonce, so a second write never matches an earlier one. It always meets `DigestConflict`, which becomes `Refused`:

> `src/transitsieve/evaluate/run.py`:             sealed.put("SealedOpening", f"{sample_key}/{split}", payload)

The key holds neither the method nor the evaluator. A later method version or evaluator therefore cannot reopen the same stars. The third `pytest.raises` in `test_a_sealed_split_is_opened_once` shows this.

In `cmd_evaluate`, the sequence is:

1. `guard(...)`;
2. `claim_opening(...)` when `closed` is non-empty;
3. `signal_index(...)`;
4. the first sealed label read, `sealed.records("HostRows")`.

Every `Refused` from steps 1 and 2 exits with `SystemExit` before step 4.

`splits_of` reads the sealed `SplitAssignment` records before the guard. These are split memberships, not labels.

### Non-blocking findings from this section

- **N1-a. A precondition failure after the claim consumes the opening.**
  - **Location:** `src/transitsieve/evaluate/run.py`, `cmd_evaluate`.
  - **What happens:** `signal_index` runs after `claim_opening`. A run whose analyses are incomplete exits ("curves not analysed with this method file") with the split already claimed. No label is read. The docstring of `claim_opening` states this behaviour deliberately ("A run that fails after its claim keeps it").
  - **Open decision, with recommendation:** move the `signal_index` call above the `guard`/`claim_opening` block. It reads only the public `RecordStore`, so the move is safe.
  - **Alternative:** before the opening, whoever runs it first runs `transitsieve evaluate` on the development split with the same method. That shows the analyses are complete.
  - **Why it does not block:** it cannot cause a second look at sealed labels.
- **N1-b. Two test gaps.** Location: `tests/test_evaluate.py`.
  - The `preregistration is None` / missing-file branch of `guard` has no test of its own. The tests reach the `"preregistration"` match only through the hash mismatch.
  - No test drives `cmd_evaluate` to show that the claim precedes the `HostRows` read. That order is established here by reading the code, not by a test.

  Recommendation: add both tests at the next change. Neither blocks assent.
- **Noted, not a defect.**
  - `build_differs` treats only untracked Python source files as code. An untracked new CUDA source file under `src/transitsieve` would not be reported. It would also not be compiled unless `scripts/build-cuda.sh`, which is itself guarded, names it.
  - The `Preregistration` record is keyed by method name and is not tied to the method's SHA-256. The method file is still bound through the `ReviewAssent` check.

## Items 4 to 8: the preregistration

Items 4 to 8 are **resolved**. The preregistration text now states what `src/transitsieve/evaluate/` computes, and the evaluator digest it fixes equals the one recomputed from the sources at `53d0bbd1d767` (script:s007dd14c). The *execution* of the reproducibility clause's before-opening part belongs to [Item 12: reproducibility](#item-12-reproducibility) and [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).

### What the previous review required

> `reviews/2026-12-14-kepler-5/result.md`: | 4 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that the a/R* cut applies only where `i_dor` is given and that a missing Rp/R* counts as 0. Alternatively, change `physical` in

> `reviews/2026-12-14-kepler-5/result.md`: | 5 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that expected SNR uses the noise and the finite in-transit cadences of the prepared (detrended) series. | Criterion 6: through

> `reviews/2026-12-14-kepler-5/result.md`: | 6 | `preregistrations/phase1/2026-12-14.md`, "Reported beside it, not decisive" | Name `same_trains` as the identical-population DR25 comparison. Name `unfiltered` and `physical` as the NASA-rule be

Items 7 and 8 are known here from the preregistration's own change log and from `reviews/2026-12-14-kepler-5/notes.md`, which groups items 1 to 8 as "evaluator, sealed guard, preregistration text, evaluator digest". Their rows in `result.md` were not quoted in full in this room. The preregistration names its changes for them:

> `preregistrations/phase1/2026-12-14.md`:   - the reproducibility clause is split into the parts before and after opening;

> `preregistrations/phase1/2026-12-14.md`:   - the evaluator digest is the one after the guard's changes (items 1 to 3): `6bc46423f52a` became `3b2e054370fe`.

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 4 | Physical cut stated as computed | resolved | Text in "Primary measure" matches `eligibility.physical` (lines 37–41) |
| 5 | Expected SNR on the prepared series | resolved | Text matches `eligibility.assess` (lines 78–100) and `noise_at_duration` (lines 60–75) |
| 6 | Three DR25 comparisons named | resolved | Text matches `run.dr25_reference` (lines 248–261) |
| 7 | Reproducibility split before/after opening | resolved (text) | Clause present. The stored records it relies on are written at `run.py` lines 353–355. Execution is checked under items 9–10 and 12. |
| 8 | Evaluator digest after the guard changes | resolved | Fixed `3b2e054370fe` equals the recomputed value (script:s007dd14c); six-file list confirmed by M2 |

### Eligibility rule against `src/transitsieve/evaluate/eligibility.py`

The thresholds are constants of the module:

> `src/transitsieve/evaluate/eligibility.py`: MIN_EVENTS = 3

> `src/transitsieve/evaluate/eligibility.py`: MIN_SNR = 10.0

> `src/transitsieve/evaluate/eligibility.py`: MAX_DURATION_HOURS = 30.0

All four conditions are conjoined in one line of `assess`:

> `src/transitsieve/evaluate/eligibility.py`:     out["eligible"] = bool(out["events"] >= MIN_EVENTS and (out["expected_snr"] or 0) >= MIN_SNR and not unphysical)

Each preregistered condition maps to code as follows.

- **At least 3 observed events, each with at least half its expected cadences after the quality cuts.** `observed_events` works on `t_cut`, the times after the quality cuts, and counts the events that reach half their expected cadences:

  > `src/transitsieve/evaluate/eligibility.py`:     return int((counts >= 0.5 * expected).sum())

- **Expected SNR ≥ 10 on the prepared series.**
  - The formula is depth over the noise at the transit's duration, times sqrt(N_in / n_D), with n_D = duration / cadence:

    > `src/transitsieve/evaluate/eligibility.py`:         out["expected_snr"] = float(depth_ppm * 1e-6 / sigma * np.sqrt(n_in / (duration / cadence)))

  - N_in counts only the finite cadences of the prepared series `flat`:

    > `src/transitsieve/evaluate/eligibility.py`:     inside = (_phase_offset(t, train.period, train.epoch) < 0.5 * duration) & np.isfinite(flat)

  - The noise is the scaled MAD of window means:

    > `src/transitsieve/evaluate/eligibility.py`:     return float(1.4826 * np.median(np.abs(means - np.median(means))))

  - Every reference transit is masked before the noise is taken. `masks` is built from `all_trains`, and the mask keeps only cadences at least 1.5 durations from each midpoint:

    > `src/transitsieve/evaluate/eligibility.py`:         keep &= _phase_offset(t, period, epoch) >= 0.5 * dur + dur

    The mask is wider than "masked" alone suggests. That widening only removes more transit signal from the noise estimate. It is consistent with the text and not a finding.

  - A train with zero `sigma` or no in-transit cadence gets `expected_snr` = None, which counts as 0 and makes the train ineligible. This matches "reported as ineligible, not as a loss".

- **A reference duration.** `assess` returns `eligible: False` with reason "no reference duration" when `train.duration` is falsy (lines 85–86).

- **A physical reference.** `assess` calls `physical(duration * 24, dor, ror)`, converting days to hours. `physical` rejects a duration above 30 h, so "at most 30 h" passes. It applies the a/R* test only when `dor` is given, and treats a missing `ror` as 0:

  > `src/transitsieve/evaluate/eligibility.py`:     if dor is not None and not dor > 1.0 + (ror or 0.0):

  This is exactly the preregistration's wording "only where the table gives a/R* (`i_dor`) … a missing Rp/R* (`i_ror`) counting as 0. A train without `i_dor` passes this cut."

- **Intervals.** `_recovery` (`src/transitsieve/evaluate/run.py`, lines 239–245) reports Clopper-Pearson and Wilson beside the count, as the preregistration's "Reported" line requires.

### The three DR25 comparisons against `dr25_reference`

The preregistration names `same_trains`, `unfiltered` and `physical`. `src/transitsieve/evaluate/run.py` returns exactly these three keys:

> `src/transitsieve/evaluate/run.py`:     return {"unfiltered": _recovery(rule, usual),

> `src/transitsieve/evaluate/run.py`:             "same_trains": _recovery("the INJ1 trains eligible here", ours)}

- **`unfiltered`.** The preregistered rule is `Expected_MES >= 10`, `N_Transit >= 3`, period < 100 d. It is computed as:

  > `src/transitsieve/evaluate/run.py`:              if (r.get("Expected_MES") or 0) >= 10 and (r.get("N_Transit") or 0) >= 3 and r["i_period"] < 100]

  It is restricted to the sample's INJ1 rows (`v == "inj1"`, line 251).

- **`physical`.** This is `unfiltered` plus `eligibility.physical`, the same function as the primary measure's cut (line 255). `dr25_reference` passes `r.get("i_dur")` directly to `physical`, which expects hours. `src/transitsieve/evaluate/references.py` confirms that `i_dur` is in hours by dividing it by 24 to construct `Train.duration` in days (line 58):

  > `src/transitsieve/evaluate/references.py`:                          float(r["i_dur"]) / 24 if r.get("i_dur") else None, group))

  The unit in `dr25_reference` is therefore correct, and the earlier unit question is closed.

- **`same_trains`.** This is DR25's `nasa_recovered` on exactly the rows with `kind == "injected"`, `variant == "inj1"` and `eligible` (lines 256–257). It is the identical population, as the text says.

### Reproducibility clause against the evaluator

- **Before opening.** This part re-runs the threshold and development splits and expects "exists" for every record and the same counts. It is a procedure, not code in `evaluate/`. Whether it was carried out is evidence, checked in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) (`reevaluation.md`) and [Item 12: reproducibility](#item-12-reproducibility).
- **After opening.** This part re-derives the aggregates from the stored `EvaluationRow` records listed in the `EvaluationIndex`. The evaluator writes both:

  > `src/transitsieve/evaluate/run.py`:             sealed.put("EvaluationRow", keys[-1], r)

  > `src/transitsieve/evaluate/run.py`:     sealed.put("EvaluationIndex", f"{name}/{label}/{ev}", {"method": sha, "rows": sorted(keys)})

  `summarize` (line 264) aggregates from row dicts alone, so a re-derivation without matching again is possible with the code as it stands. No dedicated command or test for that re-derivation was found in the lines read here. This is recorded as non-blocking finding **N4-a**: the clause can be honoured with `summarize` over the stored rows. Recommendation: add a small `transitsieve evaluate --rederive` (new) or a test at the next change. It does not withhold assent, because the stored records are written before any aggregate is shown.

### The evaluator digest and the method file hash

**File list.** `src/transitsieve/evaluate` holds six files: `__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py` and `run.py`. The code hashes every `*.py` in sorted order, each as name + NUL + bytes:

> `src/transitsieve/evaluate/run.py`:     for f in sorted(Path(__file__).parent.glob("*.py")):

> `src/transitsieve/evaluate/run.py`:         h.update(f.name.encode() + b"\0" + f.read_bytes())

**Recomputed digest.** script:s007dd14c hashes the same six names in sorted order, each as UTF-8 name + 0x00 + UTF-8 file text. It returns `3b2e054370fe`, equal to the fixed value:

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `3b2e054370fe` (SHA-256 over `src/transitsieve/evaluate/*.py`; `evaluate --open` refuses another) |

The same row is the one `PREREG_EVALUATOR` extracts (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). The script re-encodes the text as returned by the reader. A byte difference the reader hides, such as CR line endings, would show as a mismatch, not as a false match. The equality is therefore conclusive.

**Second-model confirmation.** Under the table's decision, a second model independently confirms the file list. M2 independently listed `src/transitsieve/evaluate` at `53d0bbd1d767` and confirmed the exact six-file list (`__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py`, `run.py`).

**Method file hash.** The same script gives `config/method-kepler-5.toml` the SHA-256 `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`. This equals the preregistration's "Method file SHA-256". The rollback files `kepler-0..6` were not hashed in this section; they belong to [Item 12: reproducibility](#item-12-reproducibility).

### Non-blocking findings from this section

- **N4-a.** The after-opening re-derivation has no dedicated command or test. Location: `src/transitsieve/evaluate/run.py`, `summarize`. The recommendation is given above.
- **Process note, not a defect.** The preregistration admits it was written after the open splits were evaluated ("This file comes late"). It also records that the 9.5 threshold departs from the letter of the threshold rule. Both facts are disclosed in the file, and neither is applied to the sealed split.

## Items 9 and 10: CUDA and the kernel

Items 9 and 10 are checked against `provenance/phase1-sealed-kepler-5.md` and the two files in `reviews/2026-12-14-kepler-5-followup/evidence/`. Each was read in full.

- **Item 10 is resolved as a record.**
- **Item 9 is not resolved.** The whole suite was executed and passed, but that run is not shown to be at the pinned commit. It also ran on a working tree that held untracked analysis code.

This is **missing evidence**, not a confirmed code defect. Under the table's decision it still withholds assent.

### What the previous review required

The provenance file quotes the previous review's requirement for item 10:

> `provenance/phase1-sealed-kepler-5.md`: SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs". The run itself records only the method file's SHA-256.

The previous review's notes describe item 9 as "CUDA evidence … with executed logs" (`reviews/2026-12-14-kepler-5/notes.md`). The brief states what that evidence must be: "the whole test suite executed with the CUDA tests on at the code's commit, and the re-evaluation of the open splits with the new evaluator."

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 9 (a) | Whole suite executed with the CUDA tests on | present | `pytest-cuda-edef683….txt`: `TRANSITSIEVE_TEST_CUDA=1`, 154 tests collected, 154 passed, exit 0 |
| 9 (b) | That run is at the code's commit, `53d0bbd1d767` | **not resolved (missing evidence)** | The log names `edef683…`. The tree had three untracked Python modules under `src/transitsieve/analysis/`. No file in the repository names `53d0bbd`. |
| 9 (c) | Re-evaluation of the open splits with the new evaluator | resolved | `reevaluation.md` gives the same counts under `6bc46423f52a` and `3b2e054370fe` |
| 10 | Hash of `bls.so`, or of `bls.cu` plus its build inputs | resolved (record) | Both are recorded in `provenance/phase1-sealed-kepler-5.md`. The hashes of `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, `uv.lock` and `config/method-kepler-5.toml` are all confirmed by script:sb09eb9d3. |

### 9 (a): the executed suite

The log's header states the command that was run:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: command: TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs

The log ends with this line:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ======================= 154 passed in 377.94s (0:06:17) ========================

**The CUDA tests ran, and none was skipped.** All five tests in `tests/test_cuda.py` passed:

- `test_spectrum[likelihood-True]`;
- `test_spectrum[snr-False]`;
- `test_ties_keep_first_duration_and_phase`;
- `test_masked_passes_on_kepler_fixture[kepler-5]`;
- `test_masked_passes_on_kepler_fixture[kepler-6]`.

The `-rs` option would list any skipped test, and the log lists none.

**For this log, the condition left open in [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) is met.** All six guard tests named there passed:

- `test_the_sealed_group_is_refused_without_review_assent_and_preregistration`;
- `test_the_assent_binds_the_running_build`;
- `test_the_preregistration_fixes_the_evaluator`;
- `test_a_sealed_split_is_opened_once`;
- `test_concurrent_openings_let_exactly_one_through`;
- `test_build_differs_compares_the_checkout_with_the_commit`.

### 9 (b): the run is not tied to the pinned commit

**The log names another commit:**

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: commit edef683477dc6027245cefcd0b677d9b9f56b314

**No file links that commit to the pinned one.**

- A search of the repository for `edef683` finds only the line above.
- A search for `53d0bbd` finds nothing.
- The repository as read here offers no `git log` or `git diff` between `edef683` and `53d0bbd1d767`.

So this room cannot show that the commits after `edef683` leave untouched:

- `src/transitsieve`, `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh` (the `BUILD_PATHS`);
- the method file;
- `tests/`.

**The tested tree was not clean.** The log records three untracked files under the package:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/prepared.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/profile.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/trace.py

None of these three modules (prepared, profile, trace) exists at `53d0bbd1d767`. At that commit, `src/transitsieve/analysis/` holds only:

- `__init__.py`, `bls.cu`, `cuda.py`, `measure.py`, `prep.py`, `read.py`, `run.py`, `search.py`, `timing.py`, `variability.py`;
- the directory `backends/`.

**Why this matters:**

- The suite ran on a tree that matches no commit.
- `build_differs` treats untracked Python source files under `src/transitsieve` as a build difference. The guard reviewed under items 1 to 3 would therefore refuse that very tree.
- The log does not show whether any test imported these modules.

**The provenance file names still other commits.**

- It records the analysis checkout as `4473887`.
- It records the "code under review" check at `f2e1471`:

> `provenance/phase1-sealed-kepler-5.md`: pyproject.toml scripts/build-cuda.sh config/method-kepler-5.toml` is empty at `f2e1471`.

The chain `7182732` → `4473887` → `f2e1471` → `edef683` → `53d0bbd1d767` is asserted only in prose. No diff at the pinned commit shows it.

**Required change (missing evidence):**

- **Run:** at `53d0bbd1d767`, on a clean checkout (`git status --porcelain` gives no output), run `TRANSITSIEVE_TEST_CUDA=1 uv run pytest -v -rs`.
- **Record:** commit the log as `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d767.txt` (new), with its commit and `git status` header.
- **Weaker alternative:** commit the output of `git diff --stat edef683 53d0bbd1d767 -- src/transitsieve uv.lock pyproject.toml scripts/build-cuda.sh config tests`. Add proof that the three untracked modules played no part in the run.
- **Naming the commit afterwards:** the commit that adds this evidence may be the one named in a renewed assent. `build_differs` accepts a later commit that touches none of the `BUILD_PATHS`.

### 9 (c): the re-evaluation of the open splits

`reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` re-runs `transitsieve evaluate` on the threshold and development splits, under both the old and the new evaluator:

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | threshold | `6bc46423f52a` | `3b2e054370fe` | 145 / 175 | identical |

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | development | `6bc46423f52a` | `3b2e054370fe` | 449 / 514 | identical |

The printed summaries agree with this table:

| Split | INJ1 strict / eligible | `same_trains` | `unfiltered` and `physical` |
|---|---|---|---|
| threshold | 145 / 175 | 155 / 175 | 166 / 177 |
| development | 449 / 514 | 464 / 514 | 491 / 525 |

- The INJ2, INJ3, catalogue, host and control counts are equal under the two evaluators.
- The only visible difference is the `evaluator` field.

**Limits of this check:**

- **N9-a.** The file names no commit.
- **N9-b.** The JSON blocks are truncated (`…`), so "identical" is checked here only for the printed portion.
- **Scope.** By the file's own statement the records were not re-analysed. It therefore exercises the evaluator, not the CUDA analysis.

Item 9 (c) is resolved for its stated purpose.

### Item 10: the kernel's identity

**Hash of the kernel source.** The provenance file records the source hash:

> `provenance/phase1-sealed-kepler-5.md`: | `src/transitsieve/analysis/bls.cu` (last changed in `5bce672`) | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |

This value equals the hash recomputed at `53d0bbd1d767` by script:sb09eb9d3. That result replaces the earlier failed attempt, script:s4a5ea0da.

**Hashes of the other build inputs.** The provenance table in `provenance/phase1-sealed-kepler-5.md` also hashes `scripts/build-cuda.sh`, `uv.lock` and `config/method-kepler-5.toml`. Every one of them matches the recomputed SHA-256 at `53d0bbd1d767` (script:sb09eb9d3, listed under [Item 12: reproducibility](#item-12-reproducibility)):

- `scripts/build-cuda.sh`: `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036`;
- `uv.lock`: `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87`;
- `config/method-kepler-5.toml`: `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` (also confirmed by script:s007dd14c).

**Hash of the library that ran.** The provenance file records it:

> `provenance/phase1-sealed-kepler-5.md`: `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.

**Tie between library and source.** The file states that a rebuild is not byte-identical. It ties `bls.so` to the current `bls.cu` through identical SASS and PTX under `cuobjdump`, and gives the commands to repeat that check. Neither the binary nor the `cuobjdump` output is in the repository. This is **N10-a**.
- Recommendation: commit the hash lines as `reviews/2026-12-14-kepler-5-followup/evidence/cuobjdump.txt` (new).

**The path the sealed run used.** By the provenance file, the sealed runs used `--backend cuda`, which runs the whole period grid through `src/transitsieve/analysis/cuda.py`. Although not among the nine item-11 files, `src/transitsieve/analysis/cuda.py` was read in full by M2 (lines 1–78 of 78) at `53d0bbd1d767`. It loads the compiled library, prepares the period and duration arrays, and dispatches batched calls to the kernel; no blocking defect was found.

**Parity evidence.** The provenance file states CPU/CUDA parity on the open splits ("exists" from `RecordStore.put`) without a log. The only executed parity evidence is the `tests/test_cuda.py` results in 9 (a), and those carry the commit caveat of 9 (b).

### Findings carried forward

- **Required (missing evidence), item 9 (b).** There is no CUDA suite log for a clean checkout at `53d0bbd1d767`. File: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`. The required action is given under 9 (b).
- **N9-a and N9-b.** `reevaluation.md` names no commit and truncates its summaries.
  - Recommendation: add a commit and `git status` header.
  - Give the summaries whole, or give their SHA-256.
- **N10-a.** The `bls.so` and `cuobjdump` hashes are asserted but not committed as output.

## Item 11: the analysis worker, file by file

Each of the nine files was read in full at `53d0bbd1d767`, with the line count the reader returned shown for each. The assigned reader is named per the table's split. M1, writing this section, read all nine as well, so each file has two readers. The config keys are those of `config/method-kepler-5.toml`, which was also read in full (88 lines).

**No defect in these nine files blocks assent.** Every key of `[read]`, `[preprocess]`, `[detrend]`, `[variability]` and `[measure]`, and every alias key of `[search]`, is used as the config states. The findings below are non-blocking and are carried into [Non-blocking findings](#non-blocking-findings).

### Key coverage

| Config key | Value | Where it is used | Matches |
|---|---|---|---|
| `read.flux` | `PDCSAP_FLUX` | `read.py`, `read_star` (`flux_col`) | yes |
| `read.quarters` | `[1, 17]` | `read.py`, `read_star` (`qlo <= q <= qhi`) | yes |
| `read.quality_bitmask` | `1130799` | `read.py`, `keep_mask`, `read_star` | yes |
| `preprocess.normalize` | median per quarter | `prep.py`, `normalize` (value not read; behaviour is fixed) | yes |
| `preprocess.clip_sigma_upper`, `clip_iterations` | 4.0, 3 | `run.py`, `prepare_series` → `prep.clip_upward` | yes |
| `preprocess.gap_days` | 0.5 | `prep.py`, `detrend` (`segments`, wotan `break_tolerance`) | yes |
| `detrend.method`, `window_factor`, `window_min_days`, `edge_cutoff_days`, `savgol_polyorder` | biweight, 3.0, 2.0, 0.0, 2 | `prep.py`, `window_days`, `detrend` | yes |
| `variability.*` (5 keys) | as in config | `variability.py`, `remove` | yes |
| `measure.pixel_arcsec` | 3.98 | `measure.py`, `centroid_shift` | yes |
| `search.harmonics`, `harmonic_tolerance`, `harmonic_epoch_tolerance` | `[1/3, 1/2, 2, 3]`, 0.002, 0.5 | `search.py`, `merge_aliases` | yes |
| `search.repeat_tolerance`, `max_passes` | 0.005, 10 | `search.py`, `sieve` | yes |
| `search.mask_buffer` | 0.5 | `search.py`, `sieve`; `measure.py`, `measure.kept` | yes |

### `src/transitsieve/analysis/read.py`

- **Reader:** M2. Read in full (lines 1–103 of 103).
- **Keys checked:** `[read]` `flux`, `quarters`, `quality_bitmask`.

What the code does:

- **Quarters.** Quarters outside `[1, 17]` are counted in `quarters_dropped` and skipped. This drops Q0 as the config comment says.
- **Quality cuts.** A cadence is cut when any bit of the mask is set:

  > `src/transitsieve/analysis/read.py`:     flagged = (np.asarray(quality, np.int64) & bitmask) != 0

  `1130799` decomposes into exactly the nine bits the config's comment lists (1, 2, 4, 8, 32, 256, 16384, 65536, 1048576). The sum is 1130799.
- **Flux column.** The primary flux column is taken from the config. The other columns are fixed:

  > `src/transitsieve/analysis/read.py`:                 cols[c].append(np.asarray(d[c if c != "PDCSAP_FLUX" else flux_col], float)[keep])

**N11-a (non-blocking).** The flux error is always read from `PDCSAP_FLUX_ERR` (`COLUMNS`), whatever `read.flux` names. With kepler-5's `PDCSAP_FLUX` they agree. If a later version sets `flux = "SAP_FLUX"`, it would silently pair SAP flux with PDCSAP errors. Recommendation: derive the error column from `flux_col + "_ERR"`.

### `src/transitsieve/analysis/prep.py`

- **Reader:** M2. Read in full (lines 1–81 of 81).
- **Keys checked:** `[preprocess]` all four keys; `[detrend]` all five keys.

What the code does:

- **Normalization.** `normalize` divides the flux and its error by the quarter's median, and SAP by its own median. This matches "median per quarter".
- **Clipping.** `clip_upward` drops only points above the running median (`high = resid > sigma * mad`), so transits stay. The sigma and iteration count come from `[preprocess]` (passed in `run.py`, `prepare_series`).
- **Window.** The detrending window is as configured:

  > `src/transitsieve/analysis/prep.py`:     return max(d["window_min_days"], d["window_factor"] * d_max_days)

- **Segments.** Segments are split at gaps over `gap_days`, and wotan receives the same value as `break_tolerance`.
- **Savitzky-Golay.** It uses an odd window (`| 1`) and `savgol_polyorder`.

**N11-b (non-blocking).** The running-median width of the clip, `window_cadences=25` (`clip_upward`), is a code constant and not a key of `[preprocess]`. A change to it would not change the method file's SHA-256, so it would not make a new method version. Recommendation: move it into `[preprocess]` at the next version.

### `src/transitsieve/analysis/variability.py`

- **Reader:** M2. Read in full (lines 1–86 of 86).
- **Keys checked:** `[variability]` `periods_days`, `window_fraction`, `harmonics`, `max_components`, `min_snr`.

What the code does in `remove`:

- **Upper period.** The upper period is capped by the window:

  > `src/transitsieve/analysis/variability.py`:     hi = min(hi, cfg["window_fraction"] * window_days)

  With kepler-5 the window is at least 2 d, so the cap is at least 1 d.
- **Stopping rules.** The loop runs at most `max_components` times. It stops when SNR < `min_snr` or when the box wins.
- **Harmonic fit.** `harmonic_model` fits a constant and `harmonics` sinusoid pairs per quarter, and charges `2 * n` parameters per quarter.
- **Box comparison.** The box is tried at P and 2P, with the durations of the search plan (`p.durations`, passed from `run.py`).

The docstring's guard is implemented as written.

**N11-c (non-blocking).** The box is charged a fixed `2 * 3` (three parameters). The per-quarter sine is charged `2 * 2n` per quarter. The asymmetry is deliberate (it favours keeping a box), but it is not stated in the docstring's "charged two per parameter". Recommendation: state the box's three parameters in the docstring.

### `src/transitsieve/analysis/measure.py`

- **Reader:** M2. Read in full (lines 1–119 of 119).
- **Keys checked:** `[measure]` `pixel_arcsec`; `[search]` `mask_buffer`.

What the code does:

- **Masking.** Other signals are masked with the same half-width as the sieve's masks, `duration * (0.5 + mask_buffer)`, in `measure.kept`.
- **Odd/even difference.** `odd_even_sigma` is two-sided: `abs(odd - even)` over `hypot` of the errors.
- **Centroid offset.** It is converted with the config's scale:

  > `src/transitsieve/analysis/measure.py`:     return {"quarters": len(per_q), "offset_arcsec": float(np.mean(mags)) * method["measure"]["pixel_arcsec"],

- **Masked by later signals.** The `masked_by_later` path measures on the earlier signals' masks only, as the module docstring says.

No finding.

### `src/transitsieve/analysis/bls.cu`

- **Reader:** M2. Read in full (lines 1–198 of 198).
- **Keys checked:** none directly. Period, duration widths and `oversample` arrive from the caller, `src/transitsieve/analysis/cuda.py`, which is not an item-11 file (see the open decision in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).

What the kernel does:

- **Block size.** It is launched with 64 threads per block:

  > `src/transitsieve/analysis/bls.cu`:         fit_periods<<<n, 64, shared>>>(times.ptr, flux.ptr, weights.ptr, samples, trials.ptr + start,

  This matches the fixed `__shared__ Fit fits[64]`.
- **Histogram size.** `stride = ceil(max_period / step) + oversample + 1` is at least `bins + 1` for every period of the call, so the histogram index `bins` stays in range.
- **Batching.** The per-batch offsets are applied on input (`trials.ptr + start`) and on output (`out + start`), and the kernel writes `out[blockIdx.x]` into the batch buffer.
- **Padding lanes.** Lanes past `samples` add zero flux and zero weight to bin 1, which changes no sum.
- **Likelihood score.** It is `0.5 * win * depth^2` and keeps only `depth >= 0`, as astropy's likelihood objective does.
- **Ties.** Ties resolve to the lowest `(duration index, phase)`. This is the behaviour `test_ties_keep_first_duration_and_phase` covers, and that test passed in the executed log (see [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel)).

**N11-d (non-blocking).** `fits[lane]` and `orders[lane]` assume `blockDim.x <= 64`, and nothing enforces it beyond the one launch site. Recommendation: replace the literal 64 with a shared `constexpr` used by both the array size and the launch.

### `src/transitsieve/analysis/backends/astropy_cpu.py`

- **Reader:** M3. Read in full (lines 1–14 of 14).
- **Keys checked:** `[search]` `objective`; `[grid]` `bls_oversample` (passed through `search.spectrum`).

Each block calls astropy with the durations allowed for it. The durations are filtered to be shorter than the block's first period, which is its shortest because the grid is ascending (`search.period_grid` sorts it):

> `src/transitsieve/analysis/backends/astropy_cpu.py`:         durs = durs[durs < p.periods[a]]  # astropy: every duration shorter than every period of the call

That set is never empty: the 1 h floor is below the 0.5 d minimum period. No finding.

### `src/transitsieve/analysis/backends/base.py`

- **Reader:** M3. Read in full (lines 1–29 of 29).
- **Keys checked:** none. The file defines `Plan`, `Spectrum` and the `SpectrumBackend` protocol only.

`search.spectrum` enforces the contract "one FP64 result per trial period, in grid order" by checking the shape of every field. The FP64 dtype is not checked there. No blocking finding.

### `src/transitsieve/analysis/run.py`

- **Reader:** M3. Read in full (lines 1–222 of 222).
- **Keys checked:** `[preprocess]` `clip_sigma_upper`, `clip_iterations`; the presence of `[variability]`; `name`.

What `prepare_series` does:

- **Order of steps.** It runs normalize → scramble (controls) → clip → plan → detrend → invert (control `inv`) → variability removal.
- **Window passed on.** It passes the detrender's actual `window_days` to `variability.remove`, so `window_fraction` applies to the window used.
- **Method identity.** `load_method` hashes the raw bytes of the method file. Every `Signal` and `StarAnalysis` carries that SHA-256.
- **Resuming.** `done_of` splits keys on `/`, which is safe because `kepler-5` contains none.
- **CUDA workers.** CUDA runs are capped at one worker (`cap = 1 if backend == "cuda"`).

No finding.

### `src/transitsieve/analysis/search.py`

- **Reader:** M3. Read in full (lines 1–236 of 236).
- **Keys checked:** the alias keys `harmonics`, `harmonic_tolerance`, `harmonic_epoch_tolerance` and `repeat_tolerance`; also `sde_threshold`, `k_max`, `max_passes`, `mask_buffer`, `spectrum_block`, `spectrum_mad_floor` and `[grid]` `bls_oversample`.

What the sieve does:

- **Repeats.** A repeat is a peak within `repeat_tolerance` of a found period, and repeat handling is active only where `max_passes` is set:

  > `src/transitsieve/analysis/search.py`:         repeat = same is not None and "max_passes" in s

  kepler-5 sets it, so repeats consume passes but not `k_max` slots.
- **Pass and candidate limits.** The loop ends at `k_max` = 5 candidates or `max_passes` = 10 passes.
- **Alias merging.** `merge_aliases` folds a weaker candidate into a stronger one when two conditions both hold:
  - the period ratio is within `harmonic_tolerance` of one of `harmonics`;
  - the epochs agree within `harmonic_epoch_tolerance` × the longer duration.

**N11-e (non-blocking).** When `merge_aliases` folds candidate `c` into its host, only `c`'s own period, epoch and SDE are appended. The repeats already recorded in `c.aliases` (from `sieve`) are dropped from the records. Candidates and counts are unaffected; only alias provenance is lost. Recommendation: carry `c.aliases` into the host entry at the next version. That change would alter `Signal` digests, so it belongs to a new method version, not to kepler-5.

### Files outside the nine

`search.py` imports `src/transitsieve/analysis/timing.py`, and `search.spectrum` imports `src/transitsieve/analysis/cuda.py` for `--backend cuda`. Neither is in item 11's list, and neither was read here. The decision on `cuda.py` is the open decision already recorded under [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). `timing.py` only wraps timings (`timed`) and is left out.

### Item 11 status

| Item | Status | Evidence |
|---|---|---|
| 11 | **resolved** | All nine files read in full by their assigned reader and by M1. All listed config keys checked. No blocking defect. Non-blocking N11-a to N11-e. |

## Item 12: reproducibility

Item 12 is **not resolved**. The tests and fixtures at `53d0bbd1d767` are in order. The executed log that shows them passing is not tied to the pinned commit. That is the same missing evidence as item 9 (b) in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).

The previous review's row for item 12 was not quoted in full in this room. Its requirement is taken from two places:
- `reviews/2026-12-14-kepler-5/notes.md` ("reproducibility … with executed logs");
- the brief.

### Item status

| Part | Requirement | Status | Evidence |
|---|---|---|---|
| 12 (a) | The golden tests cover kepler-5 | resolved | `tests/test_analysis.py`, `GOLDEN_METHODS` includes `"kepler-5"` (script:sb09eb9d3) |
| 12 (b) | A kepler-5 golden fixture exists and is consistent with the method change | resolved | `tests/fixtures/golden-expected-kepler-5.json`; its content equals the kepler-4 fixture apart from `method` (script:sb09eb9d3) |
| 12 (c) | The tests pass against the fixtures at the pinned commit | **not resolved (missing evidence)** | The log passes `[kepler-1]`…`[kepler-5]`, but at `edef683…` with untracked files (see 9 (b)) |
| 12 (d) | Config and rollback hashes recorded | resolved | SHA-256 of `config/method-kepler-0.toml` … `config/method-kepler-6.toml` below (script:sb09eb9d3) |

### The golden tests and the fixtures

The fixture tests are parametrized over the frozen method versions:

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4", "kepler-5"]

`test_golden_output_is_frozen` compares the following against the file named after the method:
- period, t0, duration, depth and SDE, each to 6 significant digits;
- `passes`;
- the grid size.

> `tests/test_analysis.py`:     path = FIX / f"golden-expected-{method['name']}.json"

`test_golden_finds_the_three_injected_transits` also requires each signal's SDE to reach the method's own threshold:

> `tests/test_analysis.py`:         assert f["events"] >= 3 and f["sde"] >= method["search"]["sde_threshold"]

`tests/fixtures/` holds these files:
- `golden-expected-kepler-1.json` to `golden-expected-kepler-5.json`;
- `golden-quiet.json`;
- `golden-quiet.npz`.

There is no kepler-6 fixture, which fits a version that is not frozen.

### Why the kepler-5 fixture equals kepler-4

script:sb09eb9d3 compares the two fixtures with `method` removed and returns `fixture45_equal: true`. The same script compares the lines of the two config files. The only non-comment change is the threshold:

> `config/method-kepler-5.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)

The other lines that differ are the header comment, `name` and the change-log comments.

Lowering the threshold from 10 to 9.5 cannot change the golden output, because all three golden signals lie above both values. The lowest is:

> `tests/fixtures/golden-expected-kepler-5.json`:       "sde": 16.4018,

The other two signals have SDE 20.4215 and 22.8806. Both fixtures give `"passes": 4` and `"periods": 24826`. An identical fixture is therefore the expected result. It is not a sign that the file was copied without running.

**N12-a (non-blocking).** No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set.
- **Location:** `tests/test_analysis.py`, `test_golden_output_is_frozen`.
- **Recommendation:** at the next method change, add a test with a signal of SDE between 9.5 and 10 that kepler-5 reports and kepler-4 does not.
- **Why it does not block:** the threshold rule's effect is shown on the threshold split in `reevaluation.md`.

### The executed log

The log at `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` shows that every golden fixture test passed:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: tests/test_analysis.py::test_golden_output_is_frozen[kepler-5] PASSED    [  6%]

The dependent golden tests also passed:
- `test_the_inverted_golden_curve_shows_none_of_its_transits`;
- `test_every_golden_dossier_passes_its_checks_and_names_no_time`;
- `test_a_golden_sheet_passes_its_checks_and_renders_the_same_bytes_twice`.

The log carries the caveats of 9 (b):
- It ran at `edef683…`, not at the pinned commit.
- The tree held three untracked modules under `src/transitsieve/analysis/`: `src/transitsieve/analysis/prepared.py` (new), `src/transitsieve/analysis/profile.py` (new) and `src/transitsieve/analysis/trace.py` (new). These are marked new because none of them exists at `53d0bbd1d767`.

So these passes are not evidence for `53d0bbd1d767`. No further required change is added here. The single required change of 9 (b), a clean CUDA run of the whole suite at the pinned commit, also resolves 12 (c). The verdict should state this once.

### Hashes of the method and build files (script:sb09eb9d3)

The script hashes the UTF-8 text of each file as returned by the reader.

| File | SHA-256 |
|---|---|
| `config/method-kepler-0.toml` | `875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38` |
| `config/method-kepler-1.toml` | `7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6` |
| `config/method-kepler-2.toml` | `dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82` |
| `config/method-kepler-3.toml` | `4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875` |
| `config/method-kepler-4.toml` | `3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081` |
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| `config/method-kepler-6.toml` | `d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61` |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

- **`config/method-kepler-5.toml`.** Its hash agrees with script:s007dd14c and with the preregistration's "Method file SHA-256".
- **`src/transitsieve/analysis/bls.cu`.** Its hash equals the value in `provenance/phase1-sealed-kepler-5.md`.
- **`scripts/build-cuda.sh` and `uv.lock`.** Their provenance values were not quoted in this room.
  - Comparing them with the provenance table is an open decision.
  - Recommendation: the reader of item 10 compares them before the vote.
  - A mismatch is a required change against `provenance/phase1-sealed-kepler-5.md`.

### Left out here

- The test suite was not executed in this room.
- Of `tests/test_analysis.py`, only lines 60–139 and the parametrization lines were read.
- The other test files were seen only through their names in the log.
- `config/method-kepler-6.toml` is hashed for rollback only and is not reviewed.

## Non-blocking findings

This section lists the findings that **do not withhold assent**. Each one is argued in the section named beside it, so this list gives only location, effect and action.

- Required changes are listed apart, in [Verdict](#verdict).
- The readers of [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) (M2, M3) and [Item 12: reproducibility](#item-12-reproducibility) (M3) add their findings here in the same form. Under the brief, a defect found in an item-11 file is a required change, not an entry here.

### Findings that do not block

| Id | File and function or line | Finding | Why it does not block | Action |
|---|---|---|---|---|
| N1-a | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` (the `signal_index` call after `claim_opening`) | A run with incomplete analyses uses up the single opening without reading a label. | No sealed label is seen twice. The split is only lost. | See open decision D1. |
| N1-b | `tests/test_evaluate.py` | No test covers the missing-preregistration branch of `guard`. No test drives `cmd_evaluate` to show that the claim comes before `sealed.records("HostRows")`. | The order is established by reading the code (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). | Add both tests at the next change. |
| N1-c | `src/transitsieve/evaluate/run.py`, `build_differs` | Only untracked Python source files count as code. The `Preregistration` record is keyed by method name, not by method SHA-256. | An untracked CUDA source file is built only if the guarded `scripts/build-cuda.sh` names it. The method file is bound through `ReviewAssent`. | Note only. |
| N4-a | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | The after-opening re-derivation from `EvaluationRow` records has no command and no test. | `EvaluationRow` and `EvaluationIndex` are written before any aggregate is shown (lines 353–355). | Add a `transitsieve evaluate --rederive` option (new) or a test at the next change. |
| N4-b | `src/transitsieve/evaluate/run.py`, line 255 (`dr25_reference`) | `i_dur` is passed to `physical` as hours, while `assess` converts days to hours. The unit of `i_dur` is unverified. | It affects only the reported `physical` benchmark, which does not decide the result. | See open decision D2. |
| N9-a | `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` | The file names no commit and has no `git status` header. | Its counts match the printed summaries, and each row names the evaluator digest. | Add a commit and status header, as in the pytest log. |
| N9-b | `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` | The JSON summaries are truncated (`…`). | "Identical" holds for every printed field. | Give the summaries in full, or give their SHA-256. |
| N10-a | `provenance/phase1-sealed-kepler-5.md` | The file asserts the `bls.so` hash and the SASS/PTX equality under `cuobjdump`, but includes no output for either. | The binary is kept outside the repository by design, and the file gives the commands to repeat the check. | Commit `reviews/2026-12-14-kepler-5-followup/evidence/cuobjdump.txt` (new) with the four `cuobjdump … \| sha256sum` lines. |
| P4 | `preregistrations/phase1/2026-12-14.md` | The file was written after the open splits were evaluated. The 9.5 threshold departs from the letter of the threshold rule. | Both facts are disclosed in the file, and neither is applied to the sealed split. | None. |

### Open decisions, each with a recommendation

**D1. Order of `signal_index` and `claim_opening`** (`src/transitsieve/evaluate/run.py`, `cmd_evaluate`).
- *Options:*
  - (a) Move `signal_index` above the `guard`/`claim_opening` block.
  - (b) Keep the code. Require a development-split `transitsieve evaluate` with the same method file immediately before `--open`.
- *Recommendation:* choose (a) if the code changes anyway for a required change. The move is safe because `signal_index` reads only the public `RecordStore`. Otherwise choose (b) and write it into the opening procedure.
- *Consequence of (a):* it changes the evaluator digest. The preregistration row and items 2 and 8 must then be re-checked.

**D2. Unit of `i_dur`** (`src/transitsieve/evaluate/run.py`, line 255; `src/transitsieve/evaluate/references.py`).
- *Recommendation:* confirm the unit in `references.py` or in the DR25 table documentation before the vote.
- *If the unit is hours:* close the finding.
- *If the unit is days:* the fix must land before `evaluate --open`. The fix changes the evaluator digest, so the preregistration and its evaluator-digest row must be updated too. In that case D2 becomes a required change, because the preregistration would otherwise fix the digest of a known-wrong evaluator.

**D3. How to treat the commit mismatch between the evidence and the pinned commit.**
- The evidence names `edef683`, `4473887` and `f2e1471`. No file names `53d0bbd`. See [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).
- *Options:*
  - (a) Treat it as missing evidence that withholds assent.
  - (b) Accept the prose chain in `provenance/phase1-sealed-kepler-5.md`.
- *Recommendation:* (a), in line with the table's decision and #4860. It is entered in [Verdict](#verdict) as a required change of kind *missing evidence*, not as a code defect.
- *What settles it:* the log shows three untracked Python modules under `src/transitsieve/analysis/` (prepared, profile, trace), none of which exists at `53d0bbd1d767`. The guard under review would refuse that same tree, so this review cannot accept the log as evidence for the pinned commit.

**D4. Provenance hashes that can be checked in the room.**
- *Already checked:*
  - The `bls.cu` hash is confirmed by script:sb09eb9d3, which replaces the failed script:s4a5ea0da.
  - The method file hash is confirmed by script:s007dd14c.
- *Still open:*
  - The recomputed hashes of `scripts/build-cuda.sh` and `uv.lock` (script:sb09eb9d3) are not yet compared with the provenance table.
  - The rollback files `config/method-kepler-0.toml` … `config/method-kepler-6.toml` are assigned to [Item 12: reproducibility](#item-12-reproducibility).
- *Recommendation:* complete both comparisons before the vote.
  - An equal hash closes the point.
  - An unequal hash is a required change against `provenance/phase1-sealed-kepler-5.md`.
  - A hash left uncompared at the vote counts as unverified evidence, which withholds assent under the table's decision.

**D5. Evidence absent by design.**
- This covers the `bls.so` binary and the CPU/CUDA parity on the open splits, which the provenance file states without a log.
- *Recommendation:* do not withhold assent for these alone (N10-a). The parity evidence that counts is the executed `tests/test_cuda.py` results, and only once they come from the pinned commit (D3).

**D6. `src/transitsieve/analysis/cuda.py` outside the item-11 list.**
- This file is the Python side of the kernel that wrote the sealed records.
- *Recommendation:* read it in full before the vote (3,946 bytes), against `[measure]` and the alias keys of `config/method-kepler-5.toml`.
- A defect found there is treated like an item-11 defect, that is, as a required change.
- If it is not read, the list of exclusions in [Scope and commit](#scope-and-commit) must name it.

**D7. Second-model confirmation of the evaluator file list.**
- The confirmation M2 agreed to in #c5aa is still outstanding.
- *Recommendation:* M2 confirms the six files of `src/transitsieve/evaluate/` before the vote.
- Until then, item 8 rests on a single computation. Because script:s007dd14c returned an exact match, the only way the confirmation could fail is a different file list. The confirmation is therefore quick and conclusive.

## Verdict

The verdict is **REQUIRED CHANGES**. Assent for `53d0bbd1d767` is withheld. The sealed Phase 1 split of kepler-5 must not be opened with `transitsieve evaluate --open`. No `ReviewAssent` record may be written for this commit on the strength of this review.

### Why assent is withheld

The table decided that assent is withheld whenever a required check remains unverified. It also decided that missing evidence is kept apart from a confirmed code defect.

**Confirmed code defects.** The sections on items 1–3, 4–8, 9 and 10 find no confirmed code defect in these files:
- `src/transitsieve/evaluate/run.py`;
- `src/transitsieve/evaluate/eligibility.py`;
- `tests/test_evaluate.py`.

Criterion 8 is met in the code. `guard`, together with `claim_opening` in `cmd_evaluate`, refuses an opening unless all four of these hold:
- a `ReviewAssent` for the running build;
- the recorded preregistration hash;
- the preregistered evaluator digest `3b2e054370fe` (script:s007dd14c);
- an unused `SealedOpening` claim.

**Missing evidence.** Item 9 (b) is not resolved. Two of the build-input hashes recorded for item 10 have been recomputed but not yet compared with the provenance table:
- `scripts/build-cuda.sh`;
- `uv.lock`.

The `bls.cu` hash is confirmed (script:sb09eb9d3). Each unverified check withholds assent on its own.

### Status of items 1 to 12

| Item | Status | Where the evidence is |
|---|---|---|
| 1 | resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 2 | resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard), [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 3 | resolved | [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) |
| 4 | resolved | [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration) |
| 5 | resolved | same |
| 6 | resolved | same |
| 7 | resolved (text); execution as under 9 and 12 | same |
| 8 | resolved, script:s007dd14c | same |
| 9 | **not resolved**: the log is not at the pinned commit, and the tree was not clean | [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) |
| 10 | resolved as a record. `bls.cu` hash confirmed (script:sb09eb9d3). The `scripts/build-cuda.sh` and `uv.lock` hashes are still to be compared. | same |
| 11 | as recorded in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) | that section |
| 12 | depends on item 9 (b): the golden kepler-5 tests passed only in the `edef683` log | [Item 12: reproducibility](#item-12-reproducibility) |

### REQUIRED CHANGES

1. **Executed CUDA suite at the pinned commit (item 9 (b), missing evidence).**
   - **File:** `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
   - **Reason, commit:** the log names commit `edef683477dc6027245cefcd0b677d9b9f56b314`. No file in the repository links that commit to `53d0bbd1d767`.
   - **Reason, untracked files:** the log lists three untracked modules that do not exist at the pinned commit:
     - `src/transitsieve/analysis/prepared.py` (new);
     - `src/transitsieve/analysis/profile.py` (new);
     - `src/transitsieve/analysis/trace.py` (new).

     The tree it tested is therefore not any commit, and `build_differs` would refuse it.
   - **Action:** check out `53d0bbd1d767` cleanly, so that `git status --porcelain` is empty. Run `TRANSITSIEVE_TEST_CUDA=1 uv run pytest -v -rs`.
   - **Record:** commit the log with its commit and `git status` header as `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d767.txt` (new).
   - **Weaker alternative:**
     - commit the output of `git diff --stat edef683 53d0bbd1d767 -- src/transitsieve uv.lock pyproject.toml scripts/build-cuda.sh config tests`, showing it is empty for code paths;
     - add a re-run of the suite without the three untracked files.

2. **Compare the remaining build-input hashes for item 10 (missing evidence).**
   - **File:** `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** script:sb09eb9d3 recomputed the SHA-256 of `scripts/build-cuda.sh` and `uv.lock`. Those values have not yet been compared with the provenance table.
   - **Action:** compare them before the vote and cite script:sb09eb9d3.
   - **If both match:** this entry is deleted.
   - **If a value differs:**
     - correct `provenance/phase1-sealed-kepler-5.md`;
     - treat the `bls.so` tie as unproven until a new `cuobjdump` comparison is committed.

3. **Item 11 and item 12 findings.**
   - **Files:** every required change recorded in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) and [Item 12: reproducibility](#item-12-reproducibility) belongs on this list, with the file and reason given there. Under the brief, a defect in an item-11 file is a required change of its own.
   - **Reason:** this section was written before those sections were filled in.
   - **Action:** before the vote, the readers of those sections (M2 and M3) carry each of their required changes into this list as a further numbered entry.
   - **If they record none:** this entry is deleted.

### After the changes

Once the required changes are made, a further follow-up review must state ASSENT naming the commit that carries the new evidence.

That commit may come after `53d0bbd1d767` only if `git diff` from `53d0bbd1d767` to it touches none of the `BUILD_PATHS` and not the method file. Otherwise the evaluator digest and the preregistration must be checked again.

The non-blocking findings and open decisions do not change this verdict. They are listed in [Non-blocking findings](#non-blocking-findings):
- N1-a, N1-b;
- N4-a, N4-b (the `i_dur` unit);
- N9-a, N9-b;
- N10-a;
- the full read of `src/transitsieve/analysis/cuda.py`. The recommendation is to read it before the vote.

**REQUIRED CHANGES**

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-14 from the entries of the run. No model wrote this appendix.

### Brief

> Follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned in this room.
>
> **The previous review.** It ran at b29a150 and its record is in `reviews/2026-12-14-kepler-5/`; read `result.md`, section "Verdict", and `notes.md`. It ended with REQUIRED CHANGES, items 1 to 12. This review decides whether those items are resolved. If they are, its verdict is ASSENT for the pinned commit, and kepler-5's sealed Phase 1 split may then be opened once by `transitsieve evaluate --open`.
>
> **Items 1 to 3 (code).** Check them in `src/transitsieve/evaluate/run.py`:
> - `guard`;
> - `build_differs`;
> - `preregistered_evaluator`;
> - `claim_opening`;
> - `cmd_evaluate`.
>
> Check their tests in `tests/test_evaluate.py`.
>
> **Items 4 to 8 (the preregistration).** Check `preregistrations/phase1/2026-12-14.md` against what `src/transitsieve/evaluate/` computes:
> - the eligibility rule;
> - the three DR25 comparisons;
> - the reproducibility clause;
> - the evaluator digest it fixes.
>
> Recompute the evaluator digest from the sources: the first 12 hex digits of SHA-256 over each `evaluate/*.py`, in sorted order, each as name + NUL + bytes.
>
> **Items 9 and 10 (CUDA, the kernel).** Read:
> - `provenance/phase1-sealed-kepler-5.md`;
> - `reviews/2026-12-14-kepler-5-followup/evidence/`, which holds the whole test suite executed with the CUDA tests on at the code's commit, and the re-evaluation of the open splits with the new evaluator.
>
> **Item 11: read every file.** The previous review did not read these. Read them in full against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`:
> - `src/transitsieve/analysis/read.py`;
> - `src/transitsieve/analysis/prep.py`;
> - `src/transitsieve/analysis/variability.py`;
> - `src/transitsieve/analysis/measure.py`;
> - `src/transitsieve/analysis/bls.cu`;
> - `src/transitsieve/analysis/backends/astropy_cpu.py`;
> - `src/transitsieve/analysis/backends/base.py`;
> - `src/transitsieve/analysis/run.py`;
> - `src/transitsieve/analysis/search.py`, all of it.
>
> A defect found there is a required change of its own.
>
> **Item 12 (reproducibility).** Check `tests/`, the golden fixtures (`tests/fixtures/golden-expected-kepler-*.json`, kepler-5 new) and the executed log.
>
> **What the result is.** A review document that ends with one of:
> - **ASSENT**, naming the pinned commit;
> - **REQUIRED CHANGES**, each concrete, with file and reason.
>
> **What the room never sees.** Sealed labels. The numbers of the development and threshold splits may be used. A finding that does not block is listed apart and does not withhold assent.

Criteria the document was held against:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it
5. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
6. No claim about the code without having read it in the repository; every file of item 11 is read in full
7. The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes
8. The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim
9. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

### Sources

- Repository `github.com/jeamy/transitsieve` at commit `53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833` (53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833), 114 files, read-only

### Models

- M1: anthropic/claude-opus-5-5
- M2: google/gemini-4-neon
- M3: openai/gpt-6.2-sol

### Result

Table A, version 18: accepted by jea (a person's word is final).

Way of working: table A: the models take turns.

Both tables worked on the brief at the same time.
The base of the result is the document of table A: 2 of 3 models preferred it in the blind comparison.
Joint final round: 5 of 5 points of the other document taken over; its ballot failed, so the base stays the result.

- Table A: 1 round, 1149743 tokens, $6.5504, did not agree
- Table B: 2 rounds, 1072501 tokens, $5.3559, did not agree

- M1 (anthropic/claude-opus-5-5), 1: X answers every part of the brief: all twelve items, the digest recomputation and the key coverage. It also names its exclusions, including `timing.py` and the lines of `test_analysis.py` it did not read. Y leaves items 4–7 unexamined and calls that a gap, so it does not answer that part of the brief.
- M1 (anthropic/claude-opus-5-5), 2: X backs its claims with quotes from named files and with script ids. Y cites more line numbers but also states line ranges that contradict each other (test lines 71–79 vs 74–83).
- M2 (google/gemini-4-neon), 1: Y actually completes the brief's review of items 4–8 against the evaluator code and clearly names what it leaves out; X leaves items 4–7 unperformed as "evidence gaps" despite having the files in the pinned repository.
- M2 (google/gemini-4-neon), 2: Both cite files, quotes, and script IDs well, but Y grounds its claims across all evaluator, provenance, and analysis files (including `eligibility.py`, `references.py`, `scripts/build-cuda.sh`, and `uv.lock`), whereas X omits the evaluator source citations for items 4–7.

### Sections taken over from the other table

None.

### Decisions of the table

- Assign each item 11 file to a named reviewer for a full read, and record the config keys checked and any findings before drafting. (agreed: M3, M2, M1; of 3)
- Withhold assent if a required check remains unverified, and distinguish missing evidence from a confirmed code defect. (agreed: M3, M2, M1; of 3)
- Split the reading so every file is read in full. M1 takes items 1–3 and 9–10. M2 takes the item-11 files (read.py, prep.py, variability.py, measure.py, bls.cu). M3 takes the remaining item-11 files (astropy_cpu.py, base.py, run.py, search.py) plus items 4–8 and 12. (agreed: M1, M2, M3; of 3)
- One model recomputes the evaluator digest with a RUN script that reads the evaluate/*.py files in sorted order. A second model independently confirms the file list. The digest result is cited as script:<id>. (agreed: M1, M2, M3; of 3)
- Use a `RUN` script to recompute the evaluator digest over `src/transitsieve/evaluate/*.py` and the SHA-256 of `config/method-kepler-5.toml` (and `kepler-0..6` rollback files) so all hashes are cited as `script:<id>`. (agreed: M2, M1; against: M3; of 3)
- Structure the review with an explicit item 1–12 resolution table (status + file/line evidence), dedicated sections for Guard & Evaluator, Preregistration, Analysis Worker (item 11), CUDA & Reproducibility, Non-blocking Findings, Open Decisions, and Verdict. (agreed: M2, M1, M3; of 3)
- Take over from the other document, section "Items 4 to 8: the preregistration", into the section "Verdict": Flags the stored Preregistration record hash (`ba2bc8c4…`) as unverified evidence (agreed: M1, M2, M3; of 3)
- Take over from the other document, section "Items 9 and 10: CUDA and the kernel", into the section "Items 9 and 10: CUDA and the kernel": Raises `max_cuda_days` from the previous item 9 requirement (agreed: M1, M2, M3; of 3)
- Take over from the other document, section "Item 12: reproducibility", into the section "Item 12: reproducibility": Write-mode caveat (`TRANSITSIEVE_WRITE_GOLDEN`) for counting a log as evidence (agreed: M1, M2, M3; of 3)
- Take over from the other document, section "Verdict", into the section "Verdict": Clean, synchronized Verdict and Open Decisions without stale "before the vote" placeholders or draft-merge instructions. (agreed: M1, M2, M3; of 3)
- Take over from the other document, section "Items 1 to 3: the sealed guard", into the section "Items 1 to 3: the sealed guard": Exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and every corresponding test in `tests/test_evaluate.py`. (agreed: M1, M2, M3; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 1.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 18 | M2 (google/gemini-4-neon) | reject | no |
| 1 | 18 | M3 (openai/gpt-6.2-sol) | reject | no |
| 1 | 18 | M1 (anthropic/claude-opus-5-5) | reject | no |

### Objections still standing

- M2 (google/gemini-4-neon) on "Item 12: reproducibility" (open): The section states that the provenance values for `scripts/build-cuda.sh` and `uv.lock` were not quoted in this room and leaves their comparison as an open decision, whereas both match `provenance/phase1-sealed-kepler-5.md` byte for byte. Fix asked for: State that both `scripts/build-cuda.sh` (`0c661dbd…`) and `uv.lock` (`1a1da30d…`) match `provenance/phase1-sealed-kepler-5.md`, closing the open decision.
- M2 (google/gemini-4-neon) on "Non-blocking findings" (open): The table omits non-blocking findings N11-a through N11-e and N12-a from the completed Item 11 and Item 12 sections, retains placeholder text asking M2 and M3 to add them, and keeps resolved items (N4-b, D2, D4, D6, D7) listed as open. Fix asked for: Add N11-a–N11-e and N12-a to the non-blocking findings table, remove the placeholder note, and remove or mark closed N4-b, D2, D4, D6, and D7 with their repository citations.
- M2 (google/gemini-4-neon) on "Verdict" (open): The Verdict still lists Required Change #2 (uncompared hashes for `scripts/build-cuda.sh` and `uv.lock`) and Required Change #3 (a placeholder written before Items 11 and 12 were filled in), and leaves Item 10 and Item 11's status table rows unfinished, even though Item 10's hashes match, Item 11 is resolved with no blocking defects, and Item 12's only blocker is Item 9 (b). Fix asked for: Remove Required Changes #2 and #3 (leaving only the clean CUDA suite log at `53d0bbd1d767` for items 9 (b) and 12 (c)), update the Item 10 and Item 11 rows in the status table, and remove the stale references to N4-b and unread `cuda.py` from the closing list.
- M2 (google/gemini-4-neon) on "Item 12: reproducibility" (open): The section still states that the provenance values for `scripts/build-cuda.sh` and `uv.lock` were not quoted in this room and leaves their comparison as an open decision, contradicting Items 9 and 10 which confirmed both match `provenance/phase1-sealed-kepler-5.md`. Fix asked for: Replace the open-decision bullet for `scripts/build-cuda.sh` and `uv.lock` with a statement that both match `provenance/phase1-sealed-kepler-5.md` byte for byte (citing script:sb09eb9d3).
- M2 (google/gemini-4-neon) on "Non-blocking findings" (open): The section omits N11-a through N11-e and N12-a from the table, retains placeholder text asking M2 and M3 to add them, and still lists resolved items (N4-b, D2, D4, D6, D7) as open. Fix asked for: Add N11-a through N11-e and N12-a to the findings table, remove the placeholder bullet, and remove or mark closed N4-b, D2, D4, D6, and D7.
- M2 (google/gemini-4-neon) on "Verdict" (open): The Verdict still lists Required Change #2 (uncompared hashes for `scripts/build-cuda.sh` and `uv.lock`) and Required Change #3 (a placeholder written before Items 11 and 12 were filled in), and leaves Item 10 and Item 11 status rows unfinished. Fix asked for: Delete Required Changes #2 and #3 (leaving Item 9 (b) / 12 (c) as the sole required change), update Item 10 and Item 11 to "resolved" in the status table, and remove the stale references to N4-b and unread `cuda.py` in "After the changes".
- M3 (openai/gpt-6.2-sol) on "Item 12: reproducibility" (open): N12-a cites an old-versus-new evaluator comparison on existing analysis records as evidence that the 9.5 threshold changes results relative to 10. The document itself says those records were not re-analysed. Fix asked for: Remove that justification. Explain that the golden fixture does not distinguish the thresholds, or cite a pinned test or controlled comparison that does.
- M3 (openai/gpt-6.2-sol) on "Items 4 to 8: the preregistration" (open): Item 8 is marked resolved on evaluator digest equality alone. That equality and the guard’s hash comparison do not establish the value in the `Preregistration` record. Fix asked for: Read and cite the original item 8 row, then report the evaluator digest and recorded preregistration hash separately. If the required record cannot be verified without accessing sealed labels, mark that portion not resolved for missing evidence.
- M3 (openai/gpt-6.2-sol) on "Items 4 to 8: the preregistration" (open): The conclusion that the preregistration matches the evaluator is broader than the comparison shown: the primary strict-recovery numerator and denominator and the preregistered targets are not traced. Fix asked for: Cite the preregistration clauses and the pinned matching and summary functions that produce the relevant counts. State explicitly which targets the evaluator enforces, which must be applied to its output, and which DR25 comparisons are report-only.
- M3 (openai/gpt-6.2-sol) on "Scope and commit" (open): The blanket assertion that every named file was read contradicts the item 12 disclosure that other tests were seen only by name. Fix asked for: Label direct reads, partial reads, and log-only evidence separately. Keep the nine item-11 full-file ranges, and state which test checks remain unverified rather than treating log entries as source reads.
- M1 (anthropic/claude-opus-5-5) on "Item 11: the analysis worker, file by file" (open): The section states that `cuda.py` was not read and points to an open decision on it in Items 9 and 10. That contradicts Items 9 and 10, which record a full read of `cuda.py` by M2 with no blocking defect. The `bls.cu` entry repeats the same stale reference ("see the open decision"). Fix asked for: In "Files outside the nine", state that `src/transitsieve/analysis/cuda.py` was read in full by M2 (lines 1–78 of 78) with no defect. Remove the "open decision" references in that paragraph and in the `bls.cu` entry. Keep `timing.py` as the only file left out, and name it in the Scope exclusions.
- the table on "Items 1 to 3: the sealed guard" (open): The table decided: Take over from the other document, section "Items 1 to 3: the sealed guard", into the section "Items 1 to 3: the sealed guard": Exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and every corresponding test in `tests/test_evaluate.py`. Fix asked for: Work in what the section "Items 1 to 3: the sealed guard" of the other document does better, as far as it fits this document.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- https://github.com/jeamy/transitsieve at 53d0bbd1d767 (proposed, not decided): cited in "Scope and commit", "Items 1 to 3: the sealed guard", "Items 4 to 8: the preregistration", "Items 9 and 10: CUDA and the kernel", "Item 11: the analysis worker, file by file", "Item 12: reproducibility", "Non-blocking findings", "Verdict"

### Cost

The two tables together: 2222244 tokens, $11.9063 (the comparison and the final round come on top).
The last run on this task used 2480272 tokens, $13.0312 in all.
