# Brief of the follow-up review F1 of Phase 4

Task `review-phase4-f1` in the FORUM room `transitsieve-review-phase4`, at the commit pinned in the room.

## Brief

Follow-up F1 of the review before freeze of transitsieve Phase 4 (Gaia DR4). Run 1 at `7c99eaeaee24` ended in REQUIRED CHANGES (`reviews/2026-12-23-phase4/run-1/result.md`). What was done for each item is in `reviews/2026-12-23-phase4/notes.md`; the complete diff of code, tests and draft since then is `reviews/2026-12-23-phase4/run-1/changes.diff` (the room reads a snapshot without history). **F1 is narrow: review the changes and give the verdict. Do not re-review what run 1 verified; cite it. Write short sections.**

**1. Items 1 and 2.** `src/transitsieve/phase4/gaia_dr4.py` (`adql` with `columns`, every caller; `_send`; `renorm_table`) and `dev.py` `gaia_case`, `judge.py` `visit_ok`: can an error answer still close a case, can an unusable row still raise or be classified, and does a valid row get the same treatment as before?

**2. Item 3 and its replacement.** Item 3 was withdrawn by run 1 itself. `run.py` `quiet` replaces it: does any log line of `httpx` or `httpcore` reach a handler while the archive is asked? Do the tests in `tests/test_phase4_run.py` show it, and the restart and the changed case list?

**3. Items 4 to 6.** The draft `preregistrations/phase4/2026-12-23.md` ("What the outcomes mean", "What is reported") and `run.py` `tally` and `compare`: are the meanings of support and tension stated as run 1 asked, are the Gaia tables counted apart, and are the Clopper-Pearson interval, the 10 % rule and the one-sided Fisher test computed correctly? Recompute the last three by a script.

**4. Draft against code.** Only the changed lines: does each statement of the draft match the code?

The constants are the owner's decision and unchanged. No sealed star has been sent to the archive.

**Result.** A document that ends with **one verdict** for the pinned commit: **ASSENT**, naming the commit (the preregistration may be signed and the sealed run started once per method), or **REQUIRED CHANGES**, each concrete, with file and reason. Non-blocking findings stand apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. Each of run 1's required items is closed or named as open, with the code that closes it
3. The interval, the 10 % rule and the Fisher test are recomputed by a cited script
4. What run 1 verified is cited, not repeated
5. The verdict is one ASSENT or REQUIRED CHANGES, nothing in between

## Outline

1. Scope and commit
2. The archive answers and the measurements
3. The logging and the restart
4. The draft and the reported statistics
5. Non-blocking findings
6. Verdict
