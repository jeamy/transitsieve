# Brief of the follow-up review F2 of Phase 4

Task `review-phase4-f2` in the FORUM room `transitsieve-review-phase4`, at the commit pinned in the room.

## Brief

Follow-up F2 of the review before freeze of transitsieve Phase 4 (Gaia DR4). F1 at `f374e9f884e1` ended in REQUIRED CHANGES with three edge cases (`reviews/2026-12-23-phase4/f1/result.md`). The complete diff of code and tests since then is `reviews/2026-12-23-phase4/f1/changes.diff` (the room reads a snapshot without history); what was done is in `reviews/2026-12-23-phase4/notes.md`. **F2 is very narrow: review only this diff and give the verdict. Do not re-review what run 1 and F1 closed; cite it. Write short sections.**

**1. The header check on cached answers.** `src/transitsieve/phase4/gaia_dr4.py` (`with_columns`, `adql`, `epoch_photometry`, `renorm_table`): can an error answer, fresh or read from the cache, still close a case? An empty body of the data server means "no epoch photometry" (observed for an id that has none); an empty body of the TAP service is an error.

**2. The measured flux error.** `src/transitsieve/phase4/dev.py` `gaia_case`: does a measured error that is zero, negative or not finite drop the visit before the added error can hide it, and is a valid row treated as before?

**3. Logging.** `src/transitsieve/phase4/run.py` `quiet`: is logging off for the whole process while the archive is asked, whatever logger or handler is made meanwhile, and restored afterwards, also after an exception?

**4. Side effects.** Does this diff break anything that run 1 or F1 closed? Do the new tests in `tests/test_phase4_judge.py` and `tests/test_phase4_run.py` show the three fixes?

The draft's section "Review and signature" changed only to state the third run. The constants are the owner's decision and unchanged. No sealed star has been sent to the archive.

**Result.** A document that ends with **one verdict** for the pinned commit: **ASSENT**, naming the commit (the preregistration may be signed and the sealed run started once per method), or **REQUIRED CHANGES**, each concrete, with file and reason. Non-blocking findings stand apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. Each of F1's three open points is closed or named as open, with the code that closes it
3. What run 1 and F1 closed is cited, not repeated
4. The verdict is one ASSENT or REQUIRED CHANGES, nothing in between

## Outline

1. Scope and commit
2. The three fixes
3. Side effects and tests
4. Non-blocking findings
5. Verdict
