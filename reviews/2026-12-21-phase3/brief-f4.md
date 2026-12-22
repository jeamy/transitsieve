# Brief of the follow-up review F4: seven and six evaluation batches (deviation 2)

Task `review-phase3-f4` in the FORUM room `transitsieve-review-phase3`, at the commit pinned in the room.

## Brief

Follow-up F4 of the code review of transitsieve Phase 3. The review ended in ASSENT for `70f311a6005f`
(`reviews/2026-12-21-phase3/notes.md`), the preregistration `preregistrations/phase3/2026-12-20.md` was signed, the
evaluation field drawn, injected and analysed. Then the field turned out to hold too few signals for eight batches of
140. The owner decided **deviation 2**: seven batches of tess-0, six of tess-4, everything else as preregistered
(`preregistrations/phase3/deviations.md`, "Deviation 2"). The number of batches is in the code, so the running build
differs from the reviewed one. **F4 is narrow: it reviews this change only and does not re-review what run 1, F1, F2
and F3 verified; cite them.** The owner's decision itself is not up for a vote; a flaw in it is a finding.

**1. The scope of the change.** The room reads a snapshot without history, so the complete diff since
`70f311a6005f` is in `reviews/2026-12-21-phase3/f4/diff.txt`: the changed paths, then every change under `src`,
`tests`, `config`, `scripts`, `pyproject.toml` and `uv.lock`, up to the code commit `e5d5e940e008`. After that commit only
files under `reviews/` were added (owner's statement). Check that the new lines in the diff stand in the pinned files,
and that under `src/transitsieve` only `phase3/eval_batches.py` changes behaviour; `phase3/decide.py`,
`phase3/budget.py` and `cli.py` change comments and help texts only.

**2. The batches.** `phase3/eval_batches.py`: `BATCHES` and `names` (seven, six, a refusal for any other method), used by
`run`, by `decide.py` `run` and by `cli.py` for `withheld` and `gaia`. Nothing else may still assume eight. `_draw` and
`phase2/draw.py` `draw` are unchanged: 140 to 198 signals, whole stars. `run_replacement` does not depend on the
number. `phase3/budget.py` `PATTERN` still admits `e8`; such a batch cannot be drawn.

**3. The decision.** `phase2/decide.py` `decide` and `permutation_p` take any number of batches (2^n sign flips): the
smallest reachable p is 1/128 and 1/64, below 0.05. The gates keep their values, the minimum net gain of 16 included.
`decide.py` `run` requires both arms' rankings of every batch in `names` before the opening. Tests:
`tests/test_phase3_decide.py`, `tests/test_phase3_dev_batches.py`.

**4. The evaluator.** Recompute by a script: the TESS evaluator digest is still `55129b31bbb6` (construction in the
preregistration's "The frozen methods") and the SHA-256s of `config/method-tess-0.toml` and `config/method-tess-4.toml`
are those the preregistration names.

**5. The record.** `deviations.md`, deviations 1 and 2, against the preregistration and the code: is each complete and
consistent, and does deviation 2 rest on signal counts alone, not on labels? Its rule for a replacement that does not
fill (no decision, arm A kept) is new. Deviation 1 (`config/tess-inject-eval.toml`, only `min_sectors = 2`) changed no
code; check it against `config/tess-inject.toml` and `controls/tess_inject.py` `cmd_inject`.

No batch is drawn, no arm has run and no label of the evaluation field was read. The room never sees one.

**Result.** A document that ends with **one verdict** for the build at the pinned commit with tess-0 and tess-4:
**ASSENT**, naming the pinned commit (the batches may be drawn, the arms run and the labels opened as preregistered with
deviations 1 and 2), or **REQUIRED CHANGES**, each concrete, with file and reason. Non-blocking findings stand apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. The recorded diff is checked against the pinned files, and behaviour changes only in eval_batches.py
3. No code path of the evaluation still assumes eight batches
4. The decision's tests and gates are shown to hold for seven and six batches
5. The evaluator digest and both method SHA-256s are recomputed by a cited script
6. Deviations 1 and 2 are checked against the preregistration and the code
7. The verdict is one ASSENT or REQUIRED CHANGES for tess-0 and tess-4, nothing in between

## Outline

1. Scope and commit
2. The change since 70f311a6005f
3. The batches
4. The decision
5. The evaluator and the methods
6. The deviations
7. Non-blocking findings
8. Verdict
