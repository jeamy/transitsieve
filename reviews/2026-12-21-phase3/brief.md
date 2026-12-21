# Brief of the code review before freeze of Phase 3

This is the text given to the FORUM room `transitsieve-review-phase3` as its task, with its criteria and outline.
The repository is pinned to the commit named in the room.

## Brief

This is the code review before freeze of transitsieve Phase 3, the transfer of the Kepler procedure to TESS
(plan: phi-spaces `docs/transitsieve-phase3-tess-plan-2026-12-18.en.md`, sections 3a, 6, 7 and P3.9), at the commit
pinned in this room. It decides whether the preregistration `preregistrations/phase3/2026-12-20.md` may be signed
and the evaluation field drawn. Its assent is recorded for each of the two frozen methods, `tess-0` and `tess-4`.

**What is not reopened.** kepler-5 (ASSENT for `f81893def229`) and the Phase 2 comparison (ASSENT for
`617a5d352f5b`, `reviews/2026-12-17-phase2/followup/notes.md`) are closed. Phase 2's arm C, its evaluation
(`src/transitsieve/phase2/evaluate.py`), its batch deviations (`src/transitsieve/batch/`) and the scripts written for
its report are out of scope: Phase 3 does not run arm C. The Kepler evaluator `src/transitsieve/evaluate/` must be
unchanged: its digest, the first 12 hex digits of SHA-256 over each `src/transitsieve/evaluate/*.py` in sorted order,
each as name + NUL + bytes, is `3b2e054370fe`.

**The two digests to recompute at the pinned commit** (cite the script and its output):
- SHA-256 of `config/method-tess-0.toml` = `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59`,
  of `config/method-tess-4.toml` = `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6`,
  of `config/sample-tess-eval.toml` = `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6`;
- the TESS evaluator digest `55129b31bbb6`: the first 12 hex digits of SHA-256 over `src/transitsieve/evaluate/*.py`
  in sorted order, then `src/transitsieve/evaluate_tess/*.py` in sorted order, each as `<directory>/<name>` (for
  example `evaluate/run.py`) + NUL + bytes (`evaluate_tess/run.py`, `evaluator_digest`). Note the prefix: it is not
  Phase 2's construction.

**What changed since `617a5d352f5b` and is reviewed here** (`git diff --stat 617a5d352f5b..<pin>`, the in-scope
files):

```
 config/arm-b-t3eval-tess-0.toml                |  24 ++++
 config/arm-b-t3eval-tess-4.toml                |  25 +++++
 config/method-tess-0.toml                      |  73 ++++++++++++
 config/method-tess-4.toml                      |  68 +++++++++++
 config/sample-tess-eval.toml                   |  31 ++++++
 config/tess-catalogs.toml                      |  42 +++++++
 config/tess-inject.toml                        |  21 ++++
 scripts/arm_b_dev_yield_tess.py                |  91 +++++++++++++++
 scripts/power_phase3.py                        | 202 +++++++++++++++++++++++++++++++++
 src/transitsieve/analysis/backends/cuda_bls.py |  29 -----
 src/transitsieve/analysis/bls.cu               | 365 ++++++++++++++++++++++++++++++++++++++++++-----------------
 src/transitsieve/analysis/prep.py              |   2 +-
 src/transitsieve/analysis/read.py              |  33 ++++--
 src/transitsieve/analysis/run.py               | 108 ++++++++++++++----
 src/transitsieve/analysis/trace.py             |  98 ++++++++++++++++
 src/transitsieve/archive/tess.py               | 396 ++++++++++++++++++++++++++++++++++++++++++++
 src/transitsieve/archive/tess_field.py         | 267 ++++++++++++++++++++++++++++++++++++++++
 src/transitsieve/arms/a.py                     |   3 +-
 src/transitsieve/arms/b.py                     |  13 ++-
 src/transitsieve/blinding/run.py               |  21 ++--
 src/transitsieve/cli.py                        | 160 ++++++++++++++++++++++++--
 src/transitsieve/controls/run.py               |  33 +++++-
 src/transitsieve/controls/tess_inject.py       | 290 +++++++++++++++++++++++++++++++++++++++
 src/transitsieve/controls/transforms.py        |  22 +++-
 src/transitsieve/dossier/checks.py             |   4 +-
 src/transitsieve/dossier/sheet.py              |  36 +++++-
 src/transitsieve/evaluate_tess/__init__.py     |   1 +
 src/transitsieve/evaluate_tess/references.py   |  88 +++++++++++++++
 src/transitsieve/evaluate_tess/run.py          | 317 ++++++++++++++++++++++++++++++++++++++
 src/transitsieve/phase2/draw.py                |  13 +++
 src/transitsieve/phase3/__init__.py            |   1 +
 src/transitsieve/phase3/budget.py              |  68 +++++++++++
 src/transitsieve/phase3/decide.py              | 130 ++++++++++++++++++++++
 src/transitsieve/phase3/dev_batches.py         | 132 ++++++++++++++++++++++
 src/transitsieve/phase3/eval_batches.py        | 141 +++++++++++++++++++++++
 src/transitsieve/phase3/gaia.py                | 149 +++++++++++++++++++++++++
 src/transitsieve/phase3/withheld.py            | 181 ++++++++++++++++++++++++++++++
 tests/test_analysis.py, test_arms.py, test_phase3_*.py, test_tess.py, test_tess_evaluate.py, test_tess_field.py
```

`uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh` did not change since `617a5d352f5b` (owner's statement).

Review it in this order; the first two groups carry the frozen methods, so spend the room's effort there.

1. **The science path of tess-0 and tess-4.** `config/method-tess-0.toml` against kepler-5's
   (`config/method-kepler-5.toml`): only the mission adapters may differ (the `[read]` segment, quality column,
   bitmask, cadence; normalisation per sector; `pixel_arcsec`). `config/method-tess-4.toml` against tess-0: only the
   name, the comment and `sde_threshold`. In `analysis/read.py`, `prep.py`, `run.py`: a method without the new
   `[read]` keys reads and prepares exactly as before (the Kepler path unchanged). `analysis/bls.cu`: one warp per
   trial period, Astropy's FP64 summation and tie order; `analysis/trace.py`: a higher threshold replayed from a
   sieve trace at the lowest. **The room cannot run the analysis.** The owner states, with the commits that record
   it: the rewritten kernel gives records identical to the stored CPU ones on the four kepler-5 stars of sample-40
   and Astropy parity to 2e-13 in the GPU tests (`3384b03`); after the TESS adapters the same Kepler gate again 4 of
   4 identical and the replay of the injection fixtures 24 of 24 identical (`3aa661d`). Check that the code is consistent with
   those claims; do not ask for their logs.
2. **The evaluator and the sealed opening.** `evaluate_tess/run.py` and `references.py`: the strict and alias
   matches, eligibility as on Kepler (at least 3 observed events, expected SNR at least 10, duration at most 30 h),
   the reference positives. The guard of `--open` on the `sealed` and `reserve` splits: a `ReviewAssent` for the
   method on the running build (`evaluate/run.py` `build_differs`), the `Preregistration phase3` record holding the
   file's SHA-256, the method's SHA-256 named in the file, the file's evaluator digest equal to
   `evaluator_digest()`, one opening per split and method, claimed after every curve is analysed and before any
   label is read. The Kepler evaluator untouched.
3. **The evaluation field.** `archive/tess_field.py` with `config/sample-tess-eval.toml`: the withheld last sector
   (named in the public `Sample` record, never fetched with the others, never searched; scrambled controls need four
   searched sectors), the exclusions (development field, short-transit set, fixtures), the strata, the split.
   `controls/tess_inject.py`, `controls/transforms.py`: injections on the searched sectors only, no injected value in
   a public record at full precision.
4. **The batches and the arms.** `phase3/eval_batches.py` (refused before the preregistration is recorded and a
   second time; star-whole, 140 to 198 signals, the named streams; the stars only in the sealed ledger, counts only
   public), `phase3/dev_batches.py` (the development batches, already run), `arms/a.py` (the `tess/` key prefix),
   `arms/b.py` with `phase3/budget.py` and the two `arm-b-t3eval-*.toml` (4 USD a batch, 40 USD over a method's
   evaluation batches and its replacement, checked before the first call, a subscription refused; a run file for
   one method refuses the other's batches).
5. **The decision.** `phase3/decide.py` against the preregistration's section "Reference positives, the measure and
   the decision" and `scripts/power_phase3.py`: it reuses Phase 2's `decide` and adds the minimum gain 16 and the
   per-batch injection gate; the opening record of the sixteen rankings before a label is read.
6. **The withheld-sector test and the Gaia gate.** `phase3/withheld.py` (the four outcomes by the fixed rule of the
   preregistration's section; the opening record first; sealed rows, public counts) and `phase3/gaia.py` (local
   trapezoid least-squares fit with covariance, propagation to BTJD 866.0, the middle of Gaia DR4's span 2014-07-25
   to 2020-01-20, the rule sigma_pred at most half the fitted duration, "fit singular").
7. **The blinding.** No arm, dossier, analysis, batch or FORUM path reaches `transitsieve.records.sealed` or an
   evaluator: `tests/test_import_graph.py` (its guarded packages, and that `arms/b.py`'s new import
   `phase3/budget.py` imports only `records`). The `phase3` modules that read the sealed ledger (`dev_batches`,
   `eval_batches`, `decide`, `withheld`, `gaia`) do so only inside functions the evaluator's commands call.
8. **The preregistration** as a document: each number it states is consistent with the code and configs it names;
   the owner's decisions of 20 December (adjusted method by the Phase 1 threshold rule, minimum net gain 16, cap 4
   USD a batch and 40 USD a method, evaluation field of about 1,750 stars without a magnitude limit, FFI later) are
   stated as made. Its development numbers are development data and may be used. The only item open in it is the
   reviewed commit; it is filled in after this review and does not touch the code.

The room never sees a label of the evaluation field (it is not drawn), and no sealed file is in the repository.

**What the result is.** A review document that ends with one of:
- **ASSENT**, naming the pinned commit: the preregistration may be signed as it stands, and the field drawn, for
  tess-0 and tess-4;
- **REQUIRED CHANGES**, each concrete, with file and reason.

A finding that does not block is listed apart and does not withhold assent.

## Criteria

1. Every finding names a file and, where it can, a line or function at the pinned commit
2. No claim about the code without having read it in the repository
3. The three file SHA-256s, the TESS evaluator digest (with the directory prefix) and the Kepler evaluator digest
   are recomputed by a script whose result is cited
4. tess-4 is shown to differ from tess-0 only in name, comment and `sde_threshold`, and tess-0 from kepler-5 only in
   the mission adapters; the Kepler read and preparation path is shown unchanged for a method without the new keys
5. The sealed opening's guard is checked condition by condition against the preregistration
6. `phase3/decide.py` is checked against the preregistration's decision and `scripts/power_phase3.py`
7. No arm, dossier, analysis or FORUM path can read the sealed ledger, shown from the imports and the import-graph test
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## Outline

1. Scope and commit
2. Digests and frozen files
3. The science path of tess-0 and tess-4
4. The evaluator and the sealed opening
5. The evaluation field and injections
6. The batches and the arms
7. The decision
8. The withheld-sector test and the Gaia gate
9. The blinding
10. The preregistration
11. Non-blocking findings
12. Verdict
