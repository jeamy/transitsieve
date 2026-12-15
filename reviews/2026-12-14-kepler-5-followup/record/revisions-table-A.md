# Every version of table A's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-14 22:46:46 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit, Items 1 to 3: the sealed guard, Items 4 to 8: the preregistration, Items 9 and 10: CUDA and the kernel, Item 11: the analysis worker, file by file, Item 12: reproducibility, Non-blocking findings, Verdict

### Scope and commit (rev. 1, M1 (anthropic/claude-opus-5-5))

This section names the pinned commit 53d0bbd1d767 and the previous review at b29a150 (`reviews/2026-12-14-kepler-5/result.md` "Verdict" and `notes.md`, REQUIRED CHANGES items 1–12). It sets out the reading split agreed at the table: M1 items 1–3 and 9–10, M2 read.py/prep.py/variability.py/measure.py

### Items 1 to 3: the sealed guard (rev. 1, M1 (anthropic/claude-opus-5-5))

This section shows, function by function in `src/transitsieve/evaluate/run.py` (`guard`, `build_differs`, `preregistered_evaluator`, `claim_opening`, `cmd_evaluate`), that the guard enforces all four conditions before any sealed read. The four conditions are ReviewAssent for the running build, the r

### Items 4 to 8: the preregistration (rev. 1, M1 (anthropic/claude-opus-5-5))

This section maps the eligibility rule, the three DR25 comparisons and the reproducibility clause in `preregistrations/phase1/2026-12-14.md` to the evaluator functions that compute them. It compares the fixed evaluator digest with the recomputed one (first 12 hex digits of SHA-256 over sorted `evalu

### Items 9 and 10: CUDA and the kernel (rev. 1, M1 (anthropic/claude-opus-5-5))

This section checks `provenance/phase1-sealed-kepler-5.md` and `reviews/2026-12-14-kepler-5-followup/evidence/` for three things: a full test suite run with the CUDA tests enabled, that run being at the code's commit (named and matched to the pinned commit), and a re-evaluation of the open splits wi

### Item 11: the analysis worker, file by file (rev. 1, M1 (anthropic/claude-opus-5-5))

This section gives one subsection for each of the nine files. Each subsection names its reader, confirms that the file was read in full, and lists the `config/method-kepler-5.toml` keys checked (`[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]`, alias keys). Each defect found is re

### Item 12: reproducibility (rev. 1, M1 (anthropic/claude-opus-5-5))

This section checks `tests/`, the golden fixtures `tests/fixtures/golden-expected-kepler-*.json` (including the new kepler-5 fixture) and the executed log. It reports whether the tests pass against the fixtures at the pinned commit and cites the SHA-256 values of the config and rollback files as scr

### Non-blocking findings (rev. 1, M1 (anthropic/claude-opus-5-5))

This section lists, apart from the required changes, the findings that do not withhold assent, each with file and line. It also lists each open decision with a recommendation, for example how to treat a provenance commit mismatch or evidence that is absent.

### Verdict (rev. 1, M1 (anthropic/claude-opus-5-5))

This section ends with exactly one of two verdicts. Either ASSENT naming commit 53d0bbd1d767, or REQUIRED CHANGES as a numbered list, each concrete with file and reason. Assent is withheld whenever a required check remains unverified.

## Version 2

2026-12-14 22:47:28 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (anthropic/claude-opus-5-5))

The pinned commit for this review is `53d0bbd1d767` of `github.com/jeamy/transitsieve`. Every finding below refers to the repository at that commit, and every file named is read there. The method version under review is `kepler-5`, defined by `config/method-kepler-5.toml`.

### The previous review

The previous review ran at commit `b29a1509c30474f94bac8f6db657c260d9ef3fa5` (short `b29a150`). Its record is in `reviews/2026-12-14-kepler-5/`, and this review relies on two parts of it:

- `reviews/2026-12-14-kepler-5/result.md`, section "Verdict" (line 457 onward). It ends with REQUIRED CHANGES, items 1 to 12.
- `reviews/2026-12-14-kepler-5/notes.md`, which records that the owner accepted version 12 and that version 12 is not assent to freeze:

> `reviews/2026-12-14-kepler-5/notes.md`: - **The owner accepted version 12 at 21:22:08 CET.** This records the review's result. It is not assent to freeze:

The same file records how the twelve items were divided after that review:

> `reviews/2026-12-14-kepler-5/notes.md`: - Blocking items 1 to 8 (evaluator, sealed guard, preregistration text, evaluator digest) are changed in the repository after this commit.

> `reviews/2026-12-14-kepler-5/notes.md`: - Items 9 to 12 (CUDA evidence, kernel hash, the unread files, reproducibility) go to a follow-up review with executed logs.

This document is that follow-up review. For each of items 1 to 12 it decides whether the item is resolved at `53d0bbd1d767`. If every item is resolved, the verdict is ASSENT for `53d0bbd1d767`. Only then may the sealed Phase 1 split be opened once with `transitsieve evaluate --open`. Writing the `ReviewAssent` record is a step after this review (`reviews/2026-12-14-kepler-5/notes.md`, "What follows from it"), and this review does not take it.

### Sources in scope

- **Items 1–3, the guard and its tests:**
  - `src/transitsieve/evaluate/run.py`, functions `guard`, `build_differs`, `preregistered_evaluator`, `claim_opening` and `cmd_evaluate`;
  - `tests/test_evaluate.py`.
- **Items 4–8, the preregistration:**
  - `preregistrations/phase1/2026-12-14.md`, the only file in `preregistrations/phase1/`;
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

Two cross-checks run alongside the split:

- **Evaluator digest.** One model recomputes it with a `RUN` script over `src/transitsieve/evaluate/*.py` in sorted order, each file as name + NUL + bytes, keeping the first 12 hex digits of SHA-256. A second model independently confirms the file list. The SHA-256 of `config/method-kepler-5.toml` and of the rollback method files is computed the same way. Every hash is cited as `script:<id>`.
- **Sealed guard.** All four guard conditions are cross-checked by a second reader before the vote.

### Commit identity of the evidence

The pinned commit is `53d0bbd1d767`. The evidence files name other commits:

- **The executed test log.** Its file name names commit `edef683477dc6027245cefcd0b677d9b9f56b314`, not `53d0bbd1d767` (`reviews/2026-12-14-kepler-5-followup/evidence/`).
- **The provenance file.** It dates the sealed analysis runs against commit `4473887`:

> `provenance/phase1-sealed-kepler-5.md`: `4473887` (2026-12-13 23:14:29), the last commit before it.

- **The re-evaluation.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` names no commit at all; a search for "commit" in it finds no line.

The brief requires the CUDA suite to have run "at the code's commit". So [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) must establish one of two things:

- that `edef683` carries the same code as `53d0bbd1d767`, with the later commits touching no analysed, evaluated or built file; or
- that it does not.

If that cannot be established from the repository, the gap is recorded as missing evidence for items 9–10. Under the table's decision, missing evidence withholds assent, and it is kept distinct from a confirmed code defect. The open decision on this point is listed in [Non-blocking findings](#non-blocking-findings).

### What this review leaves out

- **No sealed data or labels.** The review sees no sealed label and no sealed data. Only the numbers of the development and threshold splits are used.
- **No sealed opening.** The review does not run `transitsieve evaluate --open` and does not claim an opening.
- **No execution of the suite.** The review does not run the test suite or the CUDA tests itself. It relies on the executed log in `reviews/2026-12-14-kepler-5-followup/evidence/`.
- **Other files only where an item needs them.** Files outside those listed above (for example `src/transitsieve/dossier/`) are read only where an item requires it. They are not re-reviewed.

## Version 3

2026-12-14 22:48:36 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 1 to 3: the sealed guard

### Items 1 to 3: the sealed guard (rev. 2, M1 (anthropic/claude-opus-5-5))

Items 1 to 3 are **resolved** in the code at `53d0bbd1d767`. That rests on a full read of `src/transitsieve/evaluate/run.py` (366 lines) and `tests/test_evaluate.py` (318 lines). It is subject to one condition: these tests must appear as passed in the executed log. That check belongs to [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) and [Item 12: reproducibility](#item-12-reproducibility). This section finds no blocking defect. It records two non-blocking findings and one open decision, which are carried into [Non-blocking findings](#non-blocking-findings).

### What the previous review required

> `reviews/2026-12-14-kepler-5/result.md`: **The command does not enforce the full freeze authorization or the one-opening rule.** In `src/transitsieve/evaluate/run.py` (`guard`), the assent commit need only be truthy: it is not compared with

> `reviews/2026-12-14-kepler-5/result.md`: | 3 | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` | Before the `HostRows` lookup and before workers start, atomically claim a single opening keyed by sealed cohort identity. The claim must not

- Items 1 and 2 bind the assent to the running build and the preregistration to this evaluator.
- Item 3 requires an atomic, single-use claim before any label is read.

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | The assent's commit is the running build | resolved | `guard` calls `build`, which defaults to `build_differs`, on `assent.payload["commit"]`. `cmd_evaluate` passes `build_differs(commit, method_file)`. Tests: `test_the_assent_binds_the_running_build`, `test_build_differs_compares_the_checkout_with_the_commit`. |
| 2 | The preregistration fixes this evaluator's digest | resolved (mechanism) | `guard` compares `preregistered_evaluator(...)` with `evaluator_digest()`. Test: `test_the_preregistration_fixes_the_evaluator`. Whether the digest written in the file equals the recomputed one is checked under items 4–8. |
| 3 | A single opening per closed split, claimed before labels are read | resolved | `claim_opening` is called in `cmd_evaluate` before `signal_index` and before the `sealed.records("HostRows")` read. Tests: `test_a_sealed_split_is_opened_once`, `test_concurrent_openings_let_exactly_one_through`. |

### `guard`: the four conditions, conjoined and in order

`guard` returns early only when no closed split is involved and `--open` was not given:

> `src/transitsieve/evaluate/run.py`:     if not closed and not open_:

Any star outside `development`, or outside `threshold` when that split was chosen by itself, raises `Refused` without `--open`. With `--open`, each of the following must hold in turn, and any failure raises `Refused`.

1. **ReviewAssent for this method file, with a commit.**

   > `src/transitsieve/evaluate/run.py`:     if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):

2. **That commit is the running build.**

   > `src/transitsieve/evaluate/run.py`:     differs = (build or build_differs)(str(assent.payload["commit"]))

3. **The recorded preregistration hash.** The file must exist, and its SHA-256 must equal the `Preregistration` record's `sha256`.

   > `src/transitsieve/evaluate/run.py`:     if pre is None or pre.payload.get("sha256") != digest:

4. **The preregistered evaluator digest.** It must equal this evaluator's digest. A file with no matching row gives `None`, which never equals a 12-hex digest.

   > `src/transitsieve/evaluate/run.py`:     if fixed != ours:

The fourth condition of criterion 8, an unused opening claim, is not in `guard`. `guard` returns the closed splits, and `cmd_evaluate` claims each of them. All four conditions must therefore pass before a label is read; the next two subsections show this.

### `build_differs` and `preregistered_evaluator`

`build_differs` refuses in five cases:

- no `.git` directory;
- a commit that does not resolve;
- a commit that is not an ancestor of `HEAD`;
- any difference between the reviewed commit and the working tree in `BUILD_PATHS` or the method file;
- untracked `.py` files under `src/transitsieve`.

`BUILD_PATHS` is `src/transitsieve`, `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. Because `git diff --name-only <commit> -- paths` compares the reviewed commit with the working tree, the fourth case covers both later commits and uncommitted edits. The test exercises each case, including a later README-only commit that correctly passes.

`preregistered_evaluator` takes the first table row of the form `| Evaluator digest | \`<12 hex>\``:

> `src/transitsieve/evaluate/run.py`: PREREG_EVALUATOR = re.compile(r"^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})`", re.MULTILINE)

The test asserts only that the real file `preregistrations/phase1/2026-12-14.md` yields a digest. It does not assert which digest. Equality with the recomputed value is checked under items 4–8.

### `claim_opening` and its place in `cmd_evaluate`

The claim key is `<sample>/<split>`, written to the sealed ledger as `SealedOpening`. The payload carries a random nonce, so a second write never matches an earlier one and always meets `DigestConflict`, which becomes `Refused`:

> `src/transitsieve/evaluate/run.py`:             sealed.put("SealedOpening", f"{sample_key}/{split}", payload)

The key holds neither the method nor the evaluator. A later method version or evaluator therefore cannot reopen the same stars, as the third `pytest.raises` in `test_a_sealed_split_is_opened_once` shows.

In `cmd_evaluate`, the sequence is:

1. `guard(...)`;
2. `claim_opening(...)` when `closed` is non-empty;
3. `signal_index(...)`;
4. the first sealed label read, `sealed.records("HostRows")`.

Every `Refused` from steps 1 and 2 exits with `SystemExit` before step 4. `splits_of` reads the sealed `SplitAssignment` records before the guard. These are split memberships, not labels.

### Non-blocking findings from this section

- **N1-a. A precondition failure after the claim consumes the opening.** Location: `src/transitsieve/evaluate/run.py`, `cmd_evaluate`. `signal_index` runs after `claim_opening`. A run whose analyses are incomplete exits ("curves not analysed with this method file") with the split already claimed, and no label is read. The docstring of `claim_opening` states this deliberately ("A run that fails after its claim keeps it").
  - **Open decision, with recommendation:** move the `signal_index` call above the `guard`/`claim_opening` block. It reads only the public `RecordStore`, so the move is safe. Alternatively, the person who runs the opening must run `transitsieve evaluate` on the development split with the same method first, to show that the analyses are complete. This finding does not withhold assent, because it cannot cause a second look at sealed labels.
- **N1-b. Two test gaps.** Location: `tests/test_evaluate.py`.
  - The `preregistration is None` / missing-file branch of `guard` has no test of its own. The tests reach the `"preregistration"` match only through the hash mismatch.
  - No test drives `cmd_evaluate` to show that the claim precedes the `HostRows` read. That order is established here by reading the code, not by a test.

  Recommendation: add both tests at the next change. Neither blocks assent.
- **Noted, not a defect.** `build_differs` treats only untracked `.py` files as code. An untracked new `.cu` file under `src/transitsieve` would not be reported, but it would also not be compiled unless `scripts/build-cuda.sh`, which is itself guarded, names it. Separately, the `Preregistration` record is keyed by method name and is not tied to the method's SHA-256. The method file is still bound through the `ReviewAssent` check.

## Version 4

2026-12-14 22:50:19 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 2, M1 (anthropic/claude-opus-5-5))

Items 4 to 8 are **resolved**. The preregistration text now states what `src/transitsieve/evaluate/` computes, and the evaluator digest it fixes equals the one recomputed from the sources at `53d0bbd1d767` (script:s007dd14c). Two things are checked in other sections:

- The *execution* of the reproducibility clause's before-opening part belongs to [Item 12: reproducibility](#item-12-reproducibility) and [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).
- One unit question on the DR25 `physical` comparison is carried to [Non-blocking findings](#non-blocking-findings).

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
| 8 | Evaluator digest after the guard changes | resolved | Fixed `3b2e054370fe` equals the recomputed value (script:s007dd14c) |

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

- **`physical`.** This is `unfiltered` plus `eligibility.physical`, the same function as the primary measure's cut (line 255).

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

**Second-model confirmation.** Under the table's decision, a second model confirms the file list. M2 committed to do this in #c5aa, and this section's list is the one to confirm.

**Method file hash.** The same script gives `config/method-kepler-5.toml` the SHA-256 `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`. This equals the preregistration's "Method file SHA-256". The rollback files `kepler-0..6` were not hashed in this section; they belong to [Item 12: reproducibility](#item-12-reproducibility).

### Non-blocking findings from this section

- **N4-a.** The after-opening re-derivation has no dedicated command or test. Location: `src/transitsieve/evaluate/run.py`, `summarize`. The recommendation is given above.
- **N4-b. Unit of `i_dur` in `dr25_reference`.** Location: `src/transitsieve/evaluate/run.py`, line 255. The line passes `r.get("i_dur")` to `physical` as hours. `assess` instead converts days to hours. That `i_dur` is in hours in the DR25 injection table was not verified in this room. This affects only the reported, non-decisive `physical` benchmark, so it does not block.
  - **Open decision, with recommendation:** confirm the unit in `src/transitsieve/evaluate/references.py` or the table's documentation before the opening. If it is in days, correct the line before `evaluate --open`. That correction would change the evaluator digest, and so the preregistration and this review.
- **Process note, not a defect.** The preregistration admits it was written after the open splits were evaluated ("This file comes late"). It also records that the 9.5 threshold departs from the letter of the threshold rule. Both facts are disclosed in the file, and neither is applied to the sealed split.

## Version 5

2026-12-14 22:52:04 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 2, M1 (anthropic/claude-opus-5-5))

Items 9 and 10 are checked against `provenance/phase1-sealed-kepler-5.md` and the two files in `reviews/2026-12-14-kepler-5-followup/evidence/`. Each was read in full.

- **Item 10 is resolved as a record.**
- **Item 9 is not resolved.** The executed suite exists and passed, but it is not shown to be at the pinned commit. It also ran on a working tree with untracked analysis code.

This is **missing evidence**, not a confirmed code defect. Under the table's decision it still withholds assent.

### What the previous review required

The provenance file quotes item 10 as:

> `provenance/phase1-sealed-kepler-5.md`: SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs". The run itself records only the method file's SHA-256.

The previous review's notes give item 9 as "CUDA evidence … with executed logs" (`reviews/2026-12-14-kepler-5/notes.md`). The brief states what that evidence must be: "the whole test suite executed with the CUDA tests on at the code's commit, and the re-evaluation of the open splits with the new evaluator."

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 9 (a) | Whole suite executed with CUDA tests on | present | `pytest-cuda-edef683….txt`: `TRANSITSIEVE_TEST_CUDA=1`, 154 collected, 154 passed, exit 0 |
| 9 (b) | That run is at the code's commit, i.e. at `53d0bbd1d767` | **not resolved (missing evidence)** | Log names `edef683…`. The tree had untracked `.py` files under `src/transitsieve/analysis/`. No file in the repository names `53d0bbd`. |
| 9 (c) | Re-evaluation of the open splits with the new evaluator | resolved | `reevaluation.md`: same counts under `6bc46423f52a` and `3b2e054370fe` |
| 10 | Hash of `bls.so`, or of `bls.cu` plus build inputs | resolved (record) | Both are recorded in `provenance/phase1-sealed-kepler-5.md`. The `bls.cu` hash is not yet recomputed in this room (see below). |

### 9 (a): the executed suite

The log's header states the command:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: command: TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs

It ends:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ======================= 154 passed in 377.94s (0:06:17) ========================

**CUDA tests ran and none were skipped.** All five `tests/test_cuda.py` tests passed: `test_spectrum[likelihood-True]`, `test_spectrum[snr-False]`, `test_ties_keep_first_duration_and_phase`, and `test_masked_passes_on_kepler_fixture[kepler-5]` and `[kepler-6]`. `-rs` would list skips, and none is listed.

**The condition left open in [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard) is met for this log.** All six guard tests named there passed:

- `test_the_sealed_group_is_refused_without_review_assent_and_preregistration`
- `test_the_assent_binds_the_running_build`
- `test_the_preregistration_fixes_the_evaluator`
- `test_a_sealed_split_is_opened_once`
- `test_concurrent_openings_let_exactly_one_through`
- `test_build_differs_compares_the_checkout_with_the_commit`

The kepler-5 golden tests `test_golden_finds_the_three_injected_transits[kepler-5]` and `test_golden_output_is_frozen[kepler-5]` also passed. Their fixture content is checked under [Item 12: reproducibility](#item-12-reproducibility).

### 9 (b): the run is not tied to the pinned commit

**The log names another commit.**

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: commit edef683477dc6027245cefcd0b677d9b9f56b314

**No file links that commit to the pinned one.**

- A repository search for `edef683` finds only that line.
- A search for `53d0bbd` finds no line at all.
- The repository as read here offers no `git log` or `git diff` between `edef683` and `53d0bbd1d767`.

So it cannot be shown in this room that the commits after `edef683` leave `BUILD_PATHS` (`src/transitsieve`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh`), the method file and `tests/` untouched.

**The tested tree was not clean.** The log records untracked files under the package:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/prepared.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/profile.py

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: ?? src/transitsieve/analysis/trace.py

None of the three exists at `53d0bbd1d767`. The listing of `src/transitsieve/analysis` there shows only `__init__.py`, `bls.cu`, `cuda.py`, `measure.py`, `prep.py`, `read.py`, `run.py`, `search.py`, `timing.py`, `variability.py` and `backends/`.

**Why this matters:**

- The suite therefore ran on a tree that is not any commit.
- `build_differs` itself treats untracked `.py` files under `src/transitsieve` as a build difference, so the guard reviewed in items 1–3 would refuse that tree.
- Whether any test imported these modules cannot be told from the log.

**The provenance file names further commits.**

- It states the analysis checkout as `4473887`.
- It states the "code under review" check at yet another commit:

> `provenance/phase1-sealed-kepler-5.md`: pyproject.toml scripts/build-cuda.sh config/method-kepler-5.toml` is empty at `f2e1471`.

The chain `7182732` → `4473887` → `f2e1471` → `edef683` → `53d0bbd1d767` is asserted only in prose. It is never shown as a diff at the pinned commit.

**This is missing evidence, not a code defect.** Nothing read here shows the analysis or evaluation code at `53d0bbd1d767` behaving differently. It is carried into [Verdict](#verdict) as a required change:

- **Concrete action:** at `53d0bbd1d767`, on a clean checkout (`git status --porcelain` empty), run `TRANSITSIEVE_TEST_CUDA=1 uv run pytest -v -rs`.
- **Record:** commit the log as `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d767….txt` (new), with its `git status` header.
- **Acceptable alternative:** commit the output of `git diff --stat edef683 53d0bbd1d767 -- src/transitsieve uv.lock pyproject.toml scripts/build-cuda.sh config tests`, together with proof that the three untracked files were absent from the test run. The first option is the stronger one.
- **Placement:** the commit that adds the evidence then becomes the commit to name in a renewed assent. That is fine, because `build_differs` accepts later commits that touch none of `BUILD_PATHS`.

### 9 (c): the re-evaluation of the open splits

`reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` re-runs `transitsieve evaluate` on the threshold and development splits under the old and the new evaluator:

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | threshold | `6bc46423f52a` | `3b2e054370fe` | 145 / 175 | identical |

> `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`: | development | `6bc46423f52a` | `3b2e054370fe` | 449 / 514 | identical |

**The printed summaries bear out the table.**

| Split | INJ1 strict / eligible | `same_trains` recovered / eligible | `unfiltered` and `physical` recovered / eligible |
|---|---|---|---|
| threshold | 145 / 175 | 155 / 175 | 166 / 177 |
| development | 449 / 514 | 464 / 514 | 491 / 525 |

- In both splits the INJ2, INJ3, catalogue, host and controls counts are equal between the two evaluators.
- The `evaluator` field is the only visible difference.
- The new digest `3b2e054370fe` is the one recomputed under [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration).

**Limits of this check:**

- The JSON blocks are truncated in the file (`…`), so "identical" is checked here only for the printed portion.
- The file names no commit.
- By its own statement the records were not re-analysed ("the analysis code is unchanged"). It therefore exercises the evaluator, not the CUDA analysis.

Item 9 (c) is resolved for its stated purpose. The first two limits are non-blocking findings **N9-a** and **N9-b**.

### Item 10: the kernel's identity

The provenance file records what item 10 asked for.

**Hashes of the source and build inputs.**

> `provenance/phase1-sealed-kepler-5.md`: | `src/transitsieve/analysis/bls.cu` (last changed in `5bce672`) | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |

The same table hashes `scripts/build-cuda.sh`, `uv.lock` and `config/method-kepler-5.toml`. The method file's value `ec929fbd…` equals the one recomputed in [Items 4 to 8: the preregistration](#items-4-to-8-the-preregistration).

**Hash of the library that ran.**

> `provenance/phase1-sealed-kepler-5.md`: `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.

**Tie between library and source.** The file states honestly that a rebuild is not byte-identical. It ties `bls.so` to today's `bls.cu` by identical SASS and PTX under `cuobjdump`, and gives the commands to repeat the check.

**What this room could not check:**

- **The `bls.cu` hash.** The script that hashes `bls.cu`, `scripts/build-cuda.sh` and `uv.lock` failed in this sandbox (script:s4a5ea0da: "crypto is not defined"). The `bls.cu` value is therefore not yet confirmed here. The digest routine that produced script:s007dd14c should be extended to these three files before the vote. A mismatch would be a required change against `provenance/phase1-sealed-kepler-5.md`.
- **The `bls.so` hash and the `cuobjdump` outputs.** Neither is in the repository, and the SASS/PTX equality is asserted without its output. This cannot be verified from the room by design, since the binary lives in `.venv/`. It is non-blocking finding **N10-a**. Recommendation: commit the four `cuobjdump … | sha256sum` lines as `reviews/2026-12-14-kepler-5-followup/evidence/cuobjdump.txt` (new).

**Scope note for item 11.** The sealed run used the full-grid path:

> `provenance/phase1-sealed-kepler-5.md`: - **The path.** The runs used `--backend cuda`: the whole period grid on CUDA (`analysis/cuda.py`), not the banded

`src/transitsieve/analysis/cuda.py` is the Python side of the kernel that wrote the sealed records, yet it is not among the nine item-11 files. It is not reviewed here. This is listed as an open decision in [Non-blocking findings](#non-blocking-findings). Recommendation: read it in full before the vote, because it is small (3,946 bytes).

**Parity evidence.** The CPU/CUDA parity on the open splits ("`RecordStore.put` returned "exists"") is stated without a log. The executed `tests/test_cuda.py` results in 9 (a) are the only executed parity evidence, and they carry the commit caveat of 9 (b).

### Findings carried forward

- **Required (missing evidence), item 9 (b).** The CUDA suite log is not tied to `53d0bbd1d767`, and it ran with untracked `src/transitsieve/analysis/prepared.py`, `profile.py` and `trace.py`. File: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`. The action is given above.
- **N9-a.** `reevaluation.md` names no commit. Recommendation: add the commit and `git status` header, as in the test log.
- **N9-b.** `reevaluation.md` truncates both summaries. Recommendation: give them whole, or give their SHA-256.
- **N10-a.** The `bls.so` and `cuobjdump` hashes are not committed as output.
- **Open decision.** Whether `src/transitsieve/analysis/cuda.py` joins the item-11 read. The recommendation is yes, before the vote.

## Version 6

2026-12-14 22:54:23 CET · M1 (anthropic/claude-opus-5-5) · changed: Item 11: the analysis worker, file by file

### Item 11: the analysis worker, file by file (rev. 2, M1 (anthropic/claude-opus-5-5))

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

## Version 7

2026-12-14 22:56:25 CET · M1 (anthropic/claude-opus-5-5) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 2, M1 (anthropic/claude-opus-5-5))

Item 12 is **not resolved**. The tests and fixtures at `53d0bbd1d767` are in order. The executed log that shows them passing is not tied to the pinned commit, which is the same missing evidence as item 9 (b) in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). The previous review's row for item 12 was not quoted in full in this room. Its requirement is taken from `reviews/2026-12-14-kepler-5/notes.md` ("reproducibility … with executed logs") and from the brief.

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

`test_golden_output_is_frozen` compares period, t0, duration, depth and SDE, each to 6 significant digits, plus `passes` and the grid size, with the file named after the method:

> `tests/test_analysis.py`:     path = FIX / f"golden-expected-{method['name']}.json"

`test_golden_finds_the_three_injected_transits` also requires each signal's SDE to reach the method's own threshold:

> `tests/test_analysis.py`:         assert f["events"] >= 3 and f["sde"] >= method["search"]["sde_threshold"]

`tests/fixtures/` holds the fixtures `golden-expected-kepler-1.json` to `golden-expected-kepler-5.json`, plus `golden-quiet.json` and `golden-quiet.npz`. There is no kepler-6 fixture, which fits a version that is not frozen.

### Why the kepler-5 fixture equals kepler-4

script:sb09eb9d3 compares the two fixtures with `method` removed and returns `fixture45_equal: true`. The same script compares the lines of the two config files. The only non-comment change is the threshold:

> `config/method-kepler-5.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)

The other differing lines are the header comment, `name` and the change-log comments. Lowering the threshold from 10 to 9.5 cannot change the golden output, because all three golden signals lie above both values:

> `tests/fixtures/golden-expected-kepler-5.json`:       "sde": 16.4018,

The other two signals have SDE 20.4215 and 22.8806. An identical fixture is therefore the expected result, not a sign that the file was copied without running. Both fixtures give `"passes": 4` and `"periods": 24826`.

**N12-a (non-blocking).** No golden test separates kepler-5 from kepler-4. A regression in how `sde_threshold` is applied between 9.5 and 10 would pass the whole golden set.
- Location: `tests/test_analysis.py`, `test_golden_output_is_frozen`.
- Recommendation: add a test with a signal of SDE between 9.5 and 10 that kepler-5 reports and kepler-4 does not, at the next method change.
- It does not withhold assent, because the threshold rule's effect is shown on the threshold split in `reevaluation.md`.

### The executed log

The log at `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` shows that every golden fixture test passed:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: tests/test_analysis.py::test_golden_output_is_frozen[kepler-5] PASSED    [  6%]

The dependent golden tests also passed: `test_the_inverted_golden_curve_shows_none_of_its_transits`, `test_every_golden_dossier_passes_its_checks_and_names_no_time` and `test_a_golden_sheet_passes_its_checks_and_renders_the_same_bytes_twice`.

The log carries the caveats of 9 (b): it ran at `edef683…`, and the tree had untracked `prepared.py`, `profile.py` and `trace.py` under `src/transitsieve/analysis/`. So these passes are not evidence for `53d0bbd1d767`. No further required change is added here. The single required change of 9 (b), a clean CUDA run of the whole suite at the pinned commit, also resolves 12 (c). The verdict should state this once.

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
- **`bls.cu`.** Its hash equals the value in `provenance/phase1-sealed-kepler-5.md`. This settles the point left open in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel), which rested on the failed script:s4a5ea0da.
- **`scripts/build-cuda.sh` and `uv.lock`.** Their provenance values were not quoted in this room. Comparing them with the provenance table is an open decision. Recommendation: the reader of item 10 compares them before the vote. A mismatch is a required change against `provenance/phase1-sealed-kepler-5.md`.

### Left out here

- The test suite was not executed in this room.
- Of `tests/test_analysis.py`, only lines 60–139 and the parametrization lines were read.
- The other test files were seen only through their names in the log.
- `config/method-kepler-6.toml` is hashed for rollback only and is not reviewed.

## Version 8

2026-12-14 22:57:14 CET · M1 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 2, M1 (anthropic/claude-opus-5-5))

This section collects the findings that **do not withhold assent**. Each one is reasoned out in the section named beside it, so this list gives only location, effect and action.

- Required changes are listed apart, in [Verdict](#verdict).
- Findings from [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) and [Item 12: reproducibility](#item-12-reproducibility) are added here by their readers (M2, M3) under the same scheme. Under the brief, a defect found in an item-11 file is a required change, not an entry here.

### Findings that do not block

| Id | File and function or line | Finding | Why it does not block | Action |
|---|---|---|---|---|
| N1-a | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` (the `signal_index` call after `claim_opening`) | A run with incomplete analyses consumes the single opening without reading a label. | No sealed label is seen twice; the split is only lost. | See open decision D1. |
| N1-b | `tests/test_evaluate.py` | There is no test for the missing-preregistration branch of `guard`. No test drives `cmd_evaluate` to show that the claim precedes `sealed.records("HostRows")`. | The order is established by reading the code (see [Items 1 to 3: the sealed guard](#items-1-to-3-the-sealed-guard)). | Add both tests at the next change. |
| N1-c | `src/transitsieve/evaluate/run.py`, `build_differs` | Only untracked `.py` files count as code. The `Preregistration` record is keyed by method name, not by method SHA-256. | An untracked `.cu` file is only built if the guarded `scripts/build-cuda.sh` names it. The method file is bound through `ReviewAssent`. | Note only. |
| N4-a | `src/transitsieve/evaluate/run.py`, `summarize` (line 264) | The after-opening re-derivation from `EvaluationRow` records has no command or test. | `EvaluationRow` and `EvaluationIndex` are written before any aggregate is shown (lines 353–355). | Add `transitsieve evaluate --rederive` or a test at the next change. |
| N4-b | `src/transitsieve/evaluate/run.py`, line 255 (`dr25_reference`) | `i_dur` is passed to `physical` as hours, while `assess` converts days to hours. The unit is unverified. | It affects only the reported, non-decisive `physical` benchmark. | See open decision D2. |
| N9-a | `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` | The file names no commit and has no `git status` header. | Its counts match the printed summaries, and the evaluator digest is named in each row. | Add a commit and status header, as in the pytest log. |
| N9-b | `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` | The JSON summaries are truncated (`…`). | "Identical" holds for every printed field. | Give the summaries whole, or their SHA-256. |
| N10-a | `provenance/phase1-sealed-kepler-5.md` | The `bls.so` hash and the SASS/PTX equality under `cuobjdump` are asserted without output. | The binary lives outside the repository by design, and the commands to repeat the check are given. | Commit `reviews/2026-12-14-kepler-5-followup/evidence/cuobjdump.txt` (new) with the four `cuobjdump … \| sha256sum` lines. |
| P4 | `preregistrations/phase1/2026-12-14.md` | The file was written after the open splits were evaluated, and the 9.5 threshold departs from the letter of the threshold rule. | Both facts are disclosed in the file, and neither is applied to the sealed split. | None. |

### Open decisions, each with a recommendation

**D1. Order of `signal_index` and `claim_opening`** (`src/transitsieve/evaluate/run.py`, `cmd_evaluate`).
- *Options:* (a) move `signal_index` above the `guard`/`claim_opening` block; (b) keep the code and require a development-split `transitsieve evaluate` with the same method file immediately before `--open`.
- *Recommendation:* (a) if the code changes anyway for a required change, because it reads only the public `RecordStore`. Otherwise (b), written into the opening procedure. Option (a) changes the evaluator digest, so the preregistration row and items 2 and 8 must then be re-checked.

**D2. Unit of `i_dur`** (`src/transitsieve/evaluate/run.py`, line 255; `src/transitsieve/evaluate/references.py`).
- *Recommendation:* confirm the unit in `references.py` or in the DR25 table documentation before the vote.
- If the unit is hours, close the finding.
- If it is days, the fix must land before `evaluate --open`. That changes the evaluator digest, so the preregistration and the evaluator-digest row must follow. In that case it becomes a required change, because the preregistration would then fix a digest of a known-wrong evaluator.

**D3. How to treat the commit mismatch between the evidence and the pinned commit.**
- The evidence names `edef683`, `4473887` and `f2e1471`, and no file names `53d0bbd`. See [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel).
- *Options:* (a) treat it as missing evidence that withholds assent; (b) accept the prose chain in `provenance/phase1-sealed-kepler-5.md`.
- *Recommendation:* (a), in line with the table's decision and #4860. It is entered in [Verdict](#verdict) as a required change of kind *missing evidence*, not as a code defect.
- The untracked `src/transitsieve/analysis/prepared.py`, `profile.py` and `trace.py` in the tested tree settle it. The guard under review would refuse that same tree, so the review cannot accept the log as evidence for the pinned commit.

**D4. Evidence absent from the room but checkable in it.**
- The `bls.cu`, `scripts/build-cuda.sh` and `uv.lock` hashes in `provenance/phase1-sealed-kepler-5.md` are not yet recomputed (script:s4a5ea0da failed).
- The rollback method files `config/method-kepler-0.toml` … `config/method-kepler-6.toml` are assigned to [Item 12: reproducibility](#item-12-reproducibility).
- *Recommendation:* recompute all of these with the same routine as script:s007dd14c before the vote.
- An equal hash closes the point. An unequal hash is a required change against the provenance file.
- If no recomputation succeeds before the vote, record the hashes as unverified evidence. Under the table's decision that withholds assent.

**D5. Evidence absent by design.**
- This covers the `bls.so` binary and the CPU/CUDA parity on the open splits, which is stated without a log.
- *Recommendation:* do not withhold assent for these alone (N10-a). The executed `tests/test_cuda.py` results are the parity evidence that counts. They do so only once they come from the pinned commit (D3).

**D6. `src/transitsieve/analysis/cuda.py` outside the item-11 list.**
- This is the Python side of the kernel that wrote the sealed records.
- *Recommendation:* read it in full before the vote (3,946 bytes), against `[measure]` and the alias keys of `config/method-kepler-5.toml`.
- A defect found there is treated like an item-11 defect, that is, as a required change.
- If it is not read, [What this review leaves out](#what-this-review-leaves-out) must name it.

**D7. Second-model confirmation of the evaluator file list.**
- The confirmation agreed in #c5aa (M2) is still outstanding.
- *Recommendation:* M2 confirms the six files of `src/transitsieve/evaluate/` before the vote.
- Until that confirmation, item 8 stands on one computation. Because script:s007dd14c returned an exact match, a failed confirmation could only come from a different file list, so the confirmation is quick and conclusive.

## Version 9

2026-12-14 22:57:35 CET · M1 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 2, M1 (anthropic/claude-opus-5-5))

The verdict is **REQUIRED CHANGES**. Assent for `53d0bbd1d767` is withheld. The sealed Phase 1 split of kepler-5 must not be opened with `transitsieve evaluate --open`, and no `ReviewAssent` record may be written for this commit on the strength of this review.

### Why assent is withheld

Under the table's decision, assent is withheld whenever a required check remains unverified. Missing evidence is kept apart from a confirmed code defect.

- **Confirmed code defects.** The sections on items 1–3, 4–8, 9 and 10 find no confirmed code defect in `src/transitsieve/evaluate/run.py`, `src/transitsieve/evaluate/eligibility.py` or `tests/test_evaluate.py`. Criterion 8 is met in the code: `guard` together with `claim_opening` in `cmd_evaluate` refuses an opening unless all four of these hold:
  - a `ReviewAssent` for the running build;
  - the recorded preregistration hash;
  - the preregistered evaluator digest `3b2e054370fe` (script:s007dd14c);
  - an unused `SealedOpening` claim.
- **Missing evidence.** Item 9 (b) is not resolved. The kernel source hash for item 10 is also not yet confirmed in this room. Each of these is a required check that remains unverified, so each withholds assent on its own.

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
| 10 | resolved as a record; `bls.cu` hash not recomputed (script:s4a5ea0da failed) | same |
| 11 | as recorded in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) | that section |
| 12 | depends on item 9 (b): the golden kepler-5 tests passed only in the `edef683` log | [Item 12: reproducibility](#item-12-reproducibility) |

### REQUIRED CHANGES

1. **Executed CUDA suite at the pinned commit (item 9 (b), missing evidence).**
   - **File:** `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`.
   - **Reason:** the log names commit `edef683477dc6027245cefcd0b677d9b9f56b314`. No file in the repository links that commit to `53d0bbd1d767`. The log also lists untracked `src/transitsieve/analysis/prepared.py`, `src/transitsieve/analysis/profile.py` and `src/transitsieve/analysis/trace.py`, so the tree it tested is not any commit, and `build_differs` would refuse it.
   - **Action:** on a clean checkout of `53d0bbd1d767`, where `git status --porcelain` is empty, run `TRANSITSIEVE_TEST_CUDA=1 uv run pytest -v -rs`.
   - **Record:** commit the log, with its commit and `git status` header, as `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d767.txt` (new).
   - **Weaker alternative:** commit the output of `git diff --stat edef683 53d0bbd1d767 -- src/transitsieve uv.lock pyproject.toml scripts/build-cuda.sh config tests`, showing it is empty for code paths. Add a re-run of the suite without the three untracked files.

2. **Confirm the kernel hashes recorded for item 10 (missing evidence).**
   - **File:** `provenance/phase1-sealed-kepler-5.md`.
   - **Reason:** the SHA-256 values it gives for `src/transitsieve/analysis/bls.cu` (`0697bd25…`), `scripts/build-cuda.sh` and `uv.lock` were not recomputed in this room, because script:s4a5ea0da failed.
   - **Action:** recompute them with the routine of script:s007dd14c and cite the run.
   - **If a value differs:** correct `provenance/phase1-sealed-kepler-5.md`, and treat the `bls.so` tie as unproven until a new `cuobjdump` comparison is committed.

3. **Item 11 and item 12 findings.**
   - **Files:** each required change recorded in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) and [Item 12: reproducibility](#item-12-reproducibility) belongs to this list with the file and reason given there. Under the brief, a defect in an item-11 file is a required change of its own.
   - **Reason:** this section was written before those sections were filled in.
   - **Action:** before the vote, the readers of those sections (M2 and M3) carry each of their required changes into this list as a further numbered entry. If they record none, this entry is deleted.

### After the changes

Once the required changes are made, a further follow-up review must state ASSENT naming the commit that carries the new evidence. That commit may come after `53d0bbd1d767`, provided `git diff` from `53d0bbd1d767` to it touches none of the `BUILD_PATHS` and not the method file. Otherwise the evaluator digest and the preregistration must be checked again.

The non-blocking findings and open decisions are listed in [Non-blocking findings](#non-blocking-findings). They do not change this verdict. They are:

- N1-a, N1-b
- N4-a, N4-b (the `i_dur` unit)
- N9-a, N9-b
- N10-a
- the read of `src/transitsieve/analysis/cuda.py`

**REQUIRED CHANGES**

## Version 10

2026-12-14 22:58:01 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 3, M1 (anthropic/claude-opus-5-5))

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

## Version 11

2026-12-14 22:58:21 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 1 to 3: the sealed guard

### Items 1 to 3: the sealed guard (rev. 3, M1 (anthropic/claude-opus-5-5))

Items 1 to 3 are **resolved** in the code at `53d0bbd1d767`. That rests on a full read of `src/transitsieve/evaluate/run.py` (366 lines) and `tests/test_evaluate.py` (318 lines).

One condition applies: these tests must appear as passed in the executed log. That check belongs to [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel) and [Item 12: reproducibility](#item-12-reproducibility).

This section finds no blocking defect. It records two non-blocking findings and one open decision, which are carried into [Non-blocking findings](#non-blocking-findings).

### What the previous review required

> `reviews/2026-12-14-kepler-5/result.md`: **The command does not enforce the full freeze authorization or the one-opening rule.** In `src/transitsieve/evaluate/run.py` (`guard`), the assent commit need only be truthy: it is not compared with

> `reviews/2026-12-14-kepler-5/result.md`: | 3 | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` | Before the `HostRows` lookup and before workers start, atomically claim a single opening keyed by sealed cohort identity. The claim must not

- Items 1 and 2 bind the assent to the running build and the preregistration to this evaluator.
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

Without `--open`, `guard` raises `Refused` for any star outside `development`. The same holds for a star outside `threshold` when that split was chosen by itself. With `--open`, each of the following must hold in turn, and any failure raises `Refused`.

1. **ReviewAssent for this method file, with a commit.**

   > `src/transitsieve/evaluate/run.py`:     if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):

2. **That commit is the running build.**

   > `src/transitsieve/evaluate/run.py`:     differs = (build or build_differs)(str(assent.payload["commit"]))

3. **The recorded preregistration hash.** The file must exist, and its SHA-256 must equal the `Preregistration` record's `sha256`.

   > `src/transitsieve/evaluate/run.py`:     if pre is None or pre.payload.get("sha256") != digest:

4. **The preregistered evaluator digest.** It must equal this evaluator's digest. A file with no matching row gives `None`, which never equals a 12-hex digest.

   > `src/transitsieve/evaluate/run.py`:     if fixed != ours:

Criterion 8 also requires an unused opening claim, and that condition is not in `guard`. Instead, `guard` returns the closed splits, and `cmd_evaluate` claims each of them. All conditions must therefore pass before a label is read, as the next two subsections show.

### `build_differs` and `preregistered_evaluator`

`build_differs` refuses in five cases:

- no `.git` directory;
- a commit that does not resolve;
- a commit that is not an ancestor of `HEAD`;
- any difference between the reviewed commit and the working tree in `BUILD_PATHS` or the method file;
- untracked Python source files (suffix `.py`) under `src/transitsieve`.

`BUILD_PATHS` is `src/transitsieve`, `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. The check runs `git diff --name-only <commit> -- paths`, which compares the reviewed commit with the working tree. The fourth case therefore covers both later commits and uncommitted edits. The test exercises each case, including a later README-only commit that correctly passes.

`preregistered_evaluator` takes the first table row of the form `| Evaluator digest | \`<12 hex>\``:

> `src/transitsieve/evaluate/run.py`: PREREG_EVALUATOR = re.compile(r"^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})`", re.MULTILINE)

The test asserts only that the real file `preregistrations/phase1/2026-12-14.md` yields a digest. It does not assert which digest. Equality with the recomputed value is checked under items 4–8.

### `claim_opening` and its place in `cmd_evaluate`

The claim key is `<sample>/<split>`, written to the sealed ledger as `SealedOpening`. The payload carries a random nonce, so a second write never matches an earlier one. It always meets `DigestConflict`, which becomes `Refused`:

> `src/transitsieve/evaluate/run.py`:             sealed.put("SealedOpening", f"{sample_key}/{split}", payload)

The key holds neither the method nor the evaluator. A later method version or evaluator therefore cannot reopen the same stars, as the third `pytest.raises` in `test_a_sealed_split_is_opened_once` shows.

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
  - **Alternative:** before the opening, the person who runs it must run `transitsieve evaluate` on the development split with the same method. That shows the analyses are complete.
  - **Why it does not block:** this cannot cause a second look at sealed labels.
- **N1-b. Two test gaps.** Location: `tests/test_evaluate.py`.
  - The `preregistration is None` / missing-file branch of `guard` has no test of its own. The tests reach the `"preregistration"` match only through the hash mismatch.
  - No test drives `cmd_evaluate` to show that the claim precedes the `HostRows` read. That order is established here by reading the code, not by a test.

  Recommendation: add both tests at the next change. Neither blocks assent.
- **Noted, not a defect.**
  - `build_differs` treats only untracked Python source files as code. An untracked new CUDA source file under `src/transitsieve` would not be reported. It would also not be compiled unless `scripts/build-cuda.sh`, which is itself guarded, names it.
  - The `Preregistration` record is keyed by method name and is not tied to the method's SHA-256. The method file is still bound through the `ReviewAssent` check.

## Version 12

2026-12-14 22:58:59 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 3, M1 (anthropic/claude-opus-5-5))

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
| 10 | Hash of `bls.so`, or of `bls.cu` plus its build inputs | resolved (record) | Both are recorded in `provenance/phase1-sealed-kepler-5.md`. The `bls.cu` hash is confirmed by script:sb09eb9d3. |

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

**Hashes of the other build inputs.** The same provenance table hashes `scripts/build-cuda.sh`, `uv.lock` and `config/method-kepler-5.toml`. The method file's value `ec929fbd…` equals script:s007dd14c.

**Open decision:** the recomputed hashes of `scripts/build-cuda.sh` and `uv.lock` (script:sb09eb9d3, listed under [Item 12: reproducibility](#item-12-reproducibility)) have not yet been compared line by line with the provenance table.
- Recommendation: compare them before the vote.
- A mismatch would be a required change against `provenance/phase1-sealed-kepler-5.md`.

**Hash of the library that ran.** The provenance file records it:

> `provenance/phase1-sealed-kepler-5.md`: `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.

**Tie between library and source.** The file states that a rebuild is not byte-identical. It ties `bls.so` to the current `bls.cu` through identical SASS and PTX under `cuobjdump`, and gives the commands to repeat that check. Neither the binary nor the `cuobjdump` output is in the repository. This is **N10-a**.
- Recommendation: commit the hash lines as `reviews/2026-12-14-kepler-5-followup/evidence/cuobjdump.txt` (new).

**The path the sealed run used.** By the provenance file, the sealed runs used `--backend cuda`, which runs the whole period grid through `src/transitsieve/analysis/cuda.py`. That file is the Python side of the kernel that wrote the sealed records. It is not among the nine item-11 files and was not reviewed here.

**Open decision:** whether `src/transitsieve/analysis/cuda.py` joins the item-11 read.
- Recommendation: yes, read it in full before the vote. It is 3,946 bytes.

**Parity evidence.** The provenance file states CPU/CUDA parity on the open splits ("exists" from `RecordStore.put`) without a log. The only executed parity evidence is the `tests/test_cuda.py` results in 9 (a), and those carry the commit caveat of 9 (b).

### Findings carried forward

- **Required (missing evidence), item 9 (b).** There is no CUDA suite log for a clean checkout at `53d0bbd1d767`. File: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`. The required action is given under 9 (b).
- **N9-a and N9-b.** `reevaluation.md` names no commit and truncates its summaries.
  - Recommendation: add a commit and `git status` header.
  - Give the summaries whole, or give their SHA-256.
- **N10-a.** The `bls.so` and `cuobjdump` hashes are asserted but not committed as output.
- **Open decisions.**
  - Compare the hashes of `scripts/build-cuda.sh` and `uv.lock` with the provenance table.
  - Read `src/transitsieve/analysis/cuda.py` in full.
  - The recommendation for both is: do it before the vote.

## Version 13

2026-12-14 22:59:21 CET · M1 (anthropic/claude-opus-5-5) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 3, M1 (anthropic/claude-opus-5-5))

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

## Version 14

2026-12-14 22:59:46 CET · M1 (anthropic/claude-opus-5-5) · changed: Non-blocking findings

### Non-blocking findings (rev. 3, M1 (anthropic/claude-opus-5-5))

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

## Version 15

2026-12-14 23:00:06 CET · M1 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 3, M1 (anthropic/claude-opus-5-5))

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

## Version 16

2026-12-14 23:00:34 CET · M1 (anthropic/claude-opus-5-5) · changed: Items 1 to 3: the sealed guard

### Items 1 to 3: the sealed guard (rev. 4, M1 (anthropic/claude-opus-5-5))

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

## Version 17

2026-12-14 23:01:59 CET · M2 (google/gemini-4-neon) · changed: Items 4 to 8: the preregistration

### Items 4 to 8: the preregistration (rev. 3, M2 (google/gemini-4-neon))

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

## Version 18

2026-12-14 23:02:25 CET · M2 (google/gemini-4-neon) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 4, M2 (google/gemini-4-neon))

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

## Version 19

2026-12-14 23:04:29 CET · M1 (anthropic/claude-opus-5-5) · changed: Item 12: reproducibility

### Item 12: reproducibility (rev. 4, M1 (anthropic/claude-opus-5-5))

Item 12 is **not resolved**. The tests and fixtures at `53d0bbd1d767` are in order. The executed log that shows them passing is not tied to the pinned commit. This is the same missing evidence as item 9 (b) in [Items 9 and 10: CUDA and the kernel](#items-9-and-10-cuda-and-the-kernel). It is not a demonstrated defect in the test or the fixture.

The previous review's row for item 12 was not quoted in full in this room. Its requirement is taken from two places:
- `reviews/2026-12-14-kepler-5/notes.md` ("reproducibility … with executed logs");
- the brief.

### Item status

| Part | Requirement | Status | Evidence |
|---|---|---|---|
| 12 (a) | The golden tests cover kepler-5 | resolved | `tests/test_analysis.py`, `GOLDEN_METHODS` includes `"kepler-5"`. Each parameter loads its own method file. |
| 12 (b) | A kepler-5 golden fixture exists and is consistent with the method change | resolved | `tests/fixtures/golden-expected-kepler-5.json`. Apart from `method`, it equals the kepler-4 fixture (script:sb09eb9d3). |
| 12 (c) | The tests pass against the fixtures at the pinned commit, not in write mode | **not resolved (missing evidence)** | The log passes `[kepler-1]`…`[kepler-5]` without `TRANSITSIEVE_WRITE_GOLDEN`, but it ran at `edef683…` with untracked files (see 9 (b)). |
| 12 (d) | Config, rollback and build-input hashes recorded | resolved | Table below (script:sb09eb9d3). The values agree with `provenance/phase1-sealed-kepler-5.md` and the preregistration. |

### Source check: what the pinned golden test loads and asserts

The fixture tests are parametrized over the frozen method versions:

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4", "kepler-5"]

Each parameter of the `golden` fixture loads its own method file. The kepler-5 case is therefore analysed with `config/method-kepler-5.toml`:

> `tests/test_analysis.py`:     method, _ = load_method(ROOT / "config" / f"method-{request.param}.toml")

`test_golden_output_is_frozen` picks the expected file by the loaded method's name. It rounds the output to 6 significant digits and asserts exact equality:

> `tests/test_analysis.py`:     path = FIX / f"golden-expected-{method['name']}.json"

> `tests/test_analysis.py`:     assert got == json.loads(path.read_text())

The compared output (`got`) holds:
- `method`, `passes` and `periods`;
- for each signal, period, t0, duration, depth and SDE.

`tests/fixtures/golden-expected-kepler-5.json` has exactly that schema:
- `"method": "kepler-5"`;
- `"passes": 4` and `"periods": 24826`;
- three signals, with SDE 22.8806, 20.4215 and 16.4018.

`test_golden_finds_the_three_injected_transits` runs on the same output. It requires each signal to reach the method's own threshold:

> `tests/test_analysis.py`:         assert f["events"] >= 3 and f["sde"] >= method["search"]["sde_threshold"]

The fixture's values satisfy this test.

**Write-mode caveat.** The golden test rewrites the fixture instead of checking it when an environment variable is set:

> `tests/test_analysis.py`:     if os.environ.get("TRANSITSIEVE_WRITE_GOLDEN") == "1":

In that mode the equality assertion compares the output with itself and always passes. A log counts as evidence for item 12 only if its command does not set `TRANSITSIEVE_WRITE_GOLDEN`.

**Noted, not checked.** The module-level `METHOD`, loaded from `config/method-kepler-1.toml`, supplies the quality bitmask used to cut the golden input series for every version. This does not block, as long as each fixture was written by this same test. Whether the kepler-1 and kepler-5 bitmasks differ was not checked here.

### Why the kepler-5 fixture equals kepler-4

script:sb09eb9d3 compares the two fixtures with `method` removed and returns `fixture45_equal: true`. It also compares the two config files. The only non-comment change is the threshold:

> `config/method-kepler-5.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)

All three golden signals lie above both 9.5 and 10. The lowest is:

> `tests/fixtures/golden-expected-kepler-5.json`:       "sde": 16.4018,

An identical fixture is therefore the expected result. It does not show that the file was copied without running.

**N12-a (non-blocking).** No golden test separates kepler-5 from kepler-4, so a regression in applying `sde_threshold` between 9.5 and 10 would pass the whole golden set.
- **Location:** `tests/test_analysis.py`, `test_golden_output_is_frozen`.
- **Recommendation:** at the next method change, add a signal with SDE between 9.5 and 10 that kepler-5 reports and kepler-4 does not.
- **Why it does not block:** the threshold's effect is shown on the threshold split in `reevaluation.md`.

### Execution evidence: why the source check is not enough

The only executed log is `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`. It shows the kepler-5 golden test passing:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: tests/test_analysis.py::test_golden_output_is_frozen[kepler-5] PASSED    [  6%]

Its command does not set `TRANSITSIEVE_WRITE_GOLDEN`, so the write-mode caveat is met for this log:

> `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`: command: TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run pytest -v -rs

Even so, the log carries the caveats of 9 (b):
- it ran at `edef683…`, not at the pinned commit;
- the tree held the untracked modules `src/transitsieve/analysis/prepared.py`, `src/transitsieve/analysis/profile.py` and `src/transitsieve/analysis/trace.py`, none of which exists at `53d0bbd1d767`.

**What closes 12 (c).** No separate required change is added. The single required change of 9 (b), a clean full-suite log at the freeze commit, closes 12 (c) if that log meets all three conditions:
- it contains no `??` lines under `src/`;
- its command does not set `TRANSITSIEVE_WRITE_GOLDEN`;
- it shows `test_golden_output_is_frozen[kepler-5]` and `test_golden_finds_the_three_injected_transits[kepler-5]` as passed.

That run needs no sealed labels.

### Hashes of the method and build files (script:sb09eb9d3)

The script hashes the UTF-8 text of each file as the reader returns it.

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

- The kepler-5 hash agrees with script:s007dd14c and with the preregistration's "Method file SHA-256".
- The `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh` and `uv.lock` hashes match `provenance/phase1-sealed-kepler-5.md`. M2 confirmed this against script:sb09eb9d3, so no comparison remains open.

### Left out here

- The test suite was not executed in this room.
- Of `tests/test_analysis.py`, only the golden fixture and test functions and the parametrization were read.
- The other test files were seen only through their names in the log.
- `config/method-kepler-6.toml` is hashed for rollback only and is not reviewed.

## Version 20

2026-12-14 23:04:34 CET · M3 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 4, M3 (openai/gpt-6.2-sol))

Assent for `53d0bbd1d767` is withheld. Do not freeze `kepler-5`, write a `ReviewAssent` on the strength of this review, or run `transitsieve evaluate --open`. The blockers below are missing evidence, not confirmed code defects.

### Resolution of the previous review

| Item | Status | Evidence at `53d0bbd1d767` |
|---|---|---|
| 1 — Assent binds the running build | Resolved in code | `src/transitsieve/evaluate/run.py`, `build_differs` (lines 82–103) and `guard` (lines 111–146); `tests/test_evaluate.py`, `test_the_assent_binds_the_running_build` and `test_build_differs_compares_the_checkout_with_the_commit`. |
| 2 — Guard enforces the preregistered evaluator | Resolved in code | `src/transitsieve/evaluate/run.py`, `guard` (lines 111–146) and `preregistered_evaluator`; `tests/test_evaluate.py`, `test_the_preregistration_fixes_the_evaluator`. Verification of the stored preregistration record is separate. |
| 3 — Claim the opening once, before reading labels | Resolved in code | `src/transitsieve/evaluate/run.py`, `claim_opening` (lines 149–164) and `cmd_evaluate`; `tests/test_evaluate.py`, `test_a_sealed_split_is_opened_once` and `test_concurrent_openings_let_exactly_one_through`. |
| 4 — Physical eligibility | Resolved | `preregistrations/phase1/2026-12-14.md`, “Primary measure”; `src/transitsieve/evaluate/eligibility.py`, `physical` (lines 37–41). |
| 5 — Expected SNR on the prepared series | Resolved | `preregistrations/phase1/2026-12-14.md`, “Primary measure”; `src/transitsieve/evaluate/eligibility.py`, `noise_at_duration` (lines 60–75) and `assess` (lines 78–100). |
| 6 — Three DR25 comparisons | Resolved | `preregistrations/phase1/2026-12-14.md`, “Reported beside it, not decisive”; `src/transitsieve/evaluate/run.py`, `dr25_reference` (lines 248–261); `src/transitsieve/evaluate/references.py`, line 58. |
| 7 — Before- and after-opening reproducibility | Resolved as a clause | `preregistrations/phase1/2026-12-14.md`, reproducibility clause; `src/transitsieve/evaluate/run.py`, `summarize` and the `EvaluationRow` and `EvaluationIndex` writes (lines 353–355). Execution evidence is tracked under items 9 and 12; this review does not perform the after-opening check. |
| 8 — Evaluator digest and stored preregistration hash | **Not resolved for opening authorization; evaluator digest resolved** | `preregistrations/phase1/2026-12-14.md` fixes `3b2e054370fe`, confirmed by script:s007dd14c and script:s4c83b4a1. The stored value checked by `src/transitsieve/evaluate/run.py`, `guard` (lines 138–142), remains unverified. |
| 9 — CUDA execution and open-split re-evaluation | **Not resolved: pinned-build execution evidence missing** | `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`, lines 1–8, identifies a different commit and lists untracked analysis modules. `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` supplies the open-split comparison. |
| 10 — Kernel identity | Resolved as a record | `provenance/phase1-sealed-kepler-5.md` records the library hash and rebuild comparison. The `bls.cu`, `scripts/build-cuda.sh`, `uv.lock`, and method-file hashes match the provenance table (script:sb09eb9d3). |
| 11 — Full analysis-worker read | Resolved | The nine full-file reads and their config cross-checks are recorded in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file). No blocking defect was recorded there. |
| 12 — Golden-output reproducibility | **Not resolved for execution; source check resolved** | `tests/test_analysis.py`, `test_golden_output_is_frozen` (lines 71–79), and `tests/fixtures/golden-expected-kepler-5.json` pass source review. The passing log has the same checkout caveat as item 9(b); one clean, check-mode run closes both execution gaps. |

The distinction is between what the guard **enforces** and what this review has **verified**. In `src/transitsieve/evaluate/run.py`, `guard` verifies assent for the running build, the recorded preregistration hash, and the preregistered evaluator digest; `cmd_evaluate` then requires `claim_opening` to succeed before the sealed `HostRows` read. That order does not establish that the stored preregistration record already contains the correct hash.

### Required changes — missing evidence

1. **Verify the stored `Preregistration` record for `kepler-5` (item 8).** Script:s4c83b4a1 computes the SHA-256 of `preregistrations/phase1/2026-12-14.md` as `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f`. That is the **file** hash, not evidence of the value stored in the ledger. Add a read-only record extract to `reviews/2026-12-14-kepler-5-followup/evidence/preregistration-record-kepler-5.txt` (new) showing the record key and its full `sha256` value. Compare it with the file hash required by `guard` in `src/transitsieve/evaluate/run.py` (lines 138–142). If the record is missing or differs, correct it through the authorized registration process and document the correction. Do not test this by attempting an opening.

2. **Replace the CUDA execution evidence and include the golden check in the same run (items 9(b) and 12).** The header of `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt` identifies `edef683477dc6027245cefcd0b677d9b9f56b314` and lists three untracked analysis modules. It does not establish a passing run for the pinned checkout. Run `TRANSITSIEVE_TEST_CUDA=1 uv run pytest -v -rs` on a clean checkout of `53d0bbd1d767`, with `TRANSITSIEVE_WRITE_GOLDEN` unset. Save the commit, clean status, command, environment settings, and complete output in `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d767.txt` (new). The log must show the CUDA tests ran without skips and `tests/test_analysis.py::test_golden_output_is_frozen[kepler-5]` passed without rewriting `tests/fixtures/golden-expected-kepler-5.json`.

### Open decisions

| Decision | Recommendation |
|---|---|
| Accept the existing CUDA log in place of a clean rerun? | No. Use the single clean run above to close both execution gaps. |
| How should the stored hash be verified? | Inspect and record only the preregistration metadata. Neither sealed labels nor an opening attempt is needed. |
| How should `max_cuda_days` be recorded for item 9? | Clarify in `provenance/phase1-sealed-kepler-5.md` whether the limit applies to explicit `--backend cuda` and give its value if it applies. Treat this as a provenance clarification, not a confirmed kernel defect or a substitute for the clean log. |
| Which commit may a follow-up assent name? | Name the reviewed freeze commit explicitly. If a later commit only adds evidence, document that its build inputs, preregistration, method config, tests, and fixtures match the tested snapshot. If any of those inputs change, recheck the affected requirements against the new commit. |

A follow-up review must verify both evidence changes and issue explicit assent naming the freeze commit before the sealed split may be opened.

**REQUIRED CHANGES** — `53d0bbd1d767`.

## Version 21

2026-12-14 23:05:05 CET · M2 (google/gemini-4-neon) · changed: Items 9 and 10: CUDA and the kernel

### Items 9 and 10: CUDA and the kernel (rev. 5, M2 (google/gemini-4-neon))

Items 9 and 10 are checked against `provenance/phase1-sealed-kepler-5.md` and the two files in `reviews/2026-12-14-kepler-5-followup/evidence/`. Each was read in full.

- **Item 10 is resolved as a record.**
- **Item 9 is not resolved.** The backend is named, `max_cuda_days` is accounted for, the open splits were re-evaluated, and the whole suite was executed and passed, but that run is not shown to be at the pinned commit. It also ran on a working tree that held untracked analysis code.

This is **missing evidence**, not a confirmed code defect. Under the table's decision it still withholds assent.

### What the previous review required

The previous review's table in `reviews/2026-12-14-kepler-5/result.md` (line 481) required item 9 to name the backend and the `max_cuda_days` value used for the sealed run. Its notes (`reviews/2026-12-14-kepler-5/notes.md`) describe item 9 as "CUDA evidence … with executed logs", and the brief states what that evidence must be: "the whole test suite executed with the CUDA tests on at the code's commit, and the re-evaluation of the open splits with the new evaluator."

The provenance file quotes the previous review's requirement for item 10:

> `provenance/phase1-sealed-kepler-5.md`: SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs". The run itself records only the method file's SHA-256.

### Item status

| Item | Requirement | Status | Evidence |
|---|---|---|---|
| 9 (a) | Backend and `max_cuda_days` named; whole suite executed with the CUDA tests on | present | `provenance/phase1-sealed-kepler-5.md` names `--backend cuda` (`src/transitsieve/analysis/cuda.py`); `max_cuda_days` appears only in unused `src/transitsieve/analysis/backends/cuda_bls.py`. `pytest-cuda-edef683….txt`: `TRANSITSIEVE_TEST_CUDA=1`, 154 tests collected, 154 passed, exit 0. |
| 9 (b) | That run is at the code's commit, `53d0bbd1d767` | **not resolved (missing evidence)** | The log names `edef683…`. The tree had three untracked Python modules under `src/transitsieve/analysis/`. No file in the repository names `53d0bbd`. |
| 9 (c) | Re-evaluation of the open splits with the new evaluator | resolved | `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` gives the same counts under `6bc46423f52a` and `3b2e054370fe`. |
| 10 | Hash of `bls.so`, or of `bls.cu` plus its build inputs | resolved (record) | Both are recorded in `provenance/phase1-sealed-kepler-5.md`. The hashes of `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, `uv.lock` and `config/method-kepler-5.toml` are all confirmed by script:sb09eb9d3. |

### 9 (a): backend, `max_cuda_days`, and the executed suite

**The backend is named.** `provenance/phase1-sealed-kepler-5.md` states that the sealed runs used `--backend cuda`, which runs the whole period grid through `src/transitsieve/analysis/cuda.py`, and distinguishes it from the banded backend in `src/transitsieve/analysis/backends/cuda_bls.py`.

**`max_cuda_days` does not apply to `--backend cuda`.**
- A repository search at `53d0bbd1d767` finds `max_cuda_days` only in `src/transitsieve/analysis/backends/cuda_bls.py` (lines 10 and 16, on `Banded`), and not in `config/method-kepler-5.toml` or `src/transitsieve/analysis/cuda.py`.
- `provenance/phase1-sealed-kepler-5.md` does not mention `max_cuda_days`. Because the sealed runs used `--backend cuda` (full-grid CUDA) rather than `Banded`, `max_cuda_days` does not apply to them.
- **N9-c (non-blocking).** Neither `provenance/phase1-sealed-kepler-5.md` nor `config/method-kepler-5.toml` states explicitly that `max_cuda_days` is unused under `--backend cuda`. Recommendation: add one sentence to `provenance/phase1-sealed-kepler-5.md` noting that `max_cuda_days` belongs only to `Banded` in `src/transitsieve/analysis/backends/cuda_bls.py` and does not apply to `--backend cuda`.

**The executed suite.** The log's header states the command that was run:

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
- The only visible difference is the `evaluator` field, whose new value `3b2e054370fe` matches the digest recomputed at `53d0bbd1d767` (script:s007dd14c) and fixed in `preregistrations/phase1/2026-12-14.md`.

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
- **N9-a and N9-b.** `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md` names no commit and truncates its summaries.
  - Recommendation: add a commit and `git status` header.
  - Give the summaries whole, or give their SHA-256.
- **N9-c.** `provenance/phase1-sealed-kepler-5.md` does not explicitly state that `max_cuda_days` applies only to `Banded` in `src/transitsieve/analysis/backends/cuda_bls.py` and not to `--backend cuda`.
- **N10-a.** The `bls.so` and `cuobjdump` hashes are asserted but not committed as output.
