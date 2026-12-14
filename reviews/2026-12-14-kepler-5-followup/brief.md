# Brief of the follow-up review of kepler-5

The text given to the FORUM room `transitsieve-review-kepler-5-2` as its task, with its criteria. The repository is
pinned to the commit named in the room.

## Brief

Follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned in this room.

**The previous review.** It ran at b29a150 and its record is in `reviews/2026-12-14-kepler-5/`; read `result.md`,
section "Verdict", and `notes.md`. It ended with REQUIRED CHANGES, items 1 to 12. This review decides whether those
items are resolved. If they are, its verdict is ASSENT for the pinned commit, and kepler-5's sealed Phase 1 split may
then be opened once by `transitsieve evaluate --open`.

**Items 1 to 3 (code).** Check them in `src/transitsieve/evaluate/run.py`:
- `guard`;
- `build_differs`;
- `preregistered_evaluator`;
- `claim_opening`;
- `cmd_evaluate`.

Check their tests in `tests/test_evaluate.py`.

**Items 4 to 8 (the preregistration).** Check `preregistrations/phase1/2026-12-14.md` against what
`src/transitsieve/evaluate/` computes:
- the eligibility rule;
- the three DR25 comparisons;
- the reproducibility clause;
- the evaluator digest it fixes.

Recompute the evaluator digest from the sources: the first 12 hex digits of SHA-256 over each `evaluate/*.py`, in
sorted order, each as name + NUL + bytes.

**Items 9 and 10 (CUDA, the kernel).** Read:
- `provenance/phase1-sealed-kepler-5.md`;
- `reviews/2026-12-14-kepler-5-followup/evidence/`, which holds the whole test suite executed with the CUDA tests on at
  the code's commit, and the re-evaluation of the open splits with the new evaluator.

**Item 11: read every file.** The previous review did not read these. Read them in full against `[read]`,
`[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`:
- `src/transitsieve/analysis/read.py`;
- `src/transitsieve/analysis/prep.py`;
- `src/transitsieve/analysis/variability.py`;
- `src/transitsieve/analysis/measure.py`;
- `src/transitsieve/analysis/bls.cu`;
- `src/transitsieve/analysis/backends/astropy_cpu.py`;
- `src/transitsieve/analysis/backends/base.py`;
- `src/transitsieve/analysis/run.py`;
- `src/transitsieve/analysis/search.py`, all of it.

A defect found there is a required change of its own.

**Item 12 (reproducibility).** Check `tests/`, the golden fixtures (`tests/fixtures/golden-expected-kepler-*.json`,
kepler-5 new) and the executed log.

**What the result is.** A review document that ends with one of:
- **ASSENT**, naming the pinned commit;
- **REQUIRED CHANGES**, each concrete, with file and reason.

**What the room never sees.** Sealed labels. The numbers of the development and threshold splits may be used. A
finding that does not block is listed apart and does not withhold assent.

## Criteria

1. Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it
2. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
3. No claim about the code without having read it in the repository; every file of item 11 is read in full
4. The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes
5. The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim
6. The verdict is ASSENT or REQUIRED CHANGES, nothing in between
