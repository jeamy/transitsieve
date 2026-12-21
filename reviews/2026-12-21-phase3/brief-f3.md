# Brief of the follow-up review F3: the closing checks and the overall verdict

Task `review-phase3-f3` in the FORUM room `transitsieve-review-phase3`, at the commit pinned in the room.

## Brief

Follow-up F3, the last of the code review before freeze of transitsieve Phase 3 (brief:
`reviews/2026-12-21-phase3/brief.md`; records: `reviews/2026-12-21-phase3/notes.md`, `run-1/`, `f1/`, `f2/`). It
closes what F2 left open and gives **one overall verdict** for tess-0 and tess-4. It is narrow: **do not re-review
what run 1, F1 or F2 verified; cite them.**

**Where things stand.**
- F1 (`f1/result.md`): **ASSENT** for groups 1, 2 and 7 at `4c50eb3dd74d`.
- F2 (`f2/result.md`): **ASSENT** for groups 3, 5 and 6. Its section "The batches and the arms" ends "ASSENT for
  group 4 … under serial execution within each method", but its Verdict was written before that section and still
  lists group 4 as unverified. Its section "The preregistration" verified every SHA-256 and the threshold rule and left
  four numbers and the four new draft statements open.

**1. Code unchanged since F1 and F2.** Show that `git diff 4c50eb3dd74d..<pin>` touches only
`preregistrations/phase3/2026-12-20.md` and `reviews/` (none of `src/transitsieve`, `uv.lock`, `pyproject.toml`,
`scripts/build-cuda.sh`, `config/`, `scripts/power_phase3.py`), so F1's and F2's results hold at the pin. The one
draft change since `4c50eb3dd74d`: arm B's evaluation runs of a method run one at a time (F2, N-B1), in "The arms".

**2. Group 4.** Confirm F2's own conclusion (section "The batches and the arms": the 198 bound cannot be reached,
139 + 10; the caps traced to the first call and on resume) and state the group's verdict; serial execution is now in
the draft.

**3. Group 8, the four open numbers** (F2, "The preregistration", "Open decision"):
- the clip window of 25 cadences: `analysis/prep.py` `clip_upward` (line 34, default `window_cadences=25`), called
  without that argument at `analysis/run.py` line 88;
- Python 3.13: `pyproject.toml` line 8, `requires-python = "==3.13.*"`;
- 2,000 simulations and seed 20261220: `scripts/power_phase3.py` lines 109–110;
- 97 confirmed, 97 PC, 195 EB: `archive/tess_field.py` `stratum_sizes` (line 104) on `config/sample-tess-eval.toml`
  (1,750 stars, fractions 0.05, 0.05, 0.10 of the non-reserve strata by largest remainder; recompute by a script).
  The pool counts beside them (118, 168, 542) were counted from the public catalogues without a draw: the owner's
  statement, commit `4f3a104`; they are not checkable without fetching the catalogues and are taken as stated.

**4. The four draft statements added after run 1** (F2, "Open decisions"), each against the code:
- the order with `--preregistration`: `archive/tess_field.py` `preregistered`, `cli.py` (`fetch tess-field`);
- the full search without `--traces`: `cli.py` line 335, `--traces` is `store_true`, off by default;
- a dip without a measurable centroid is "reproduced on target": `phase3/withheld.py` `outcome` (lines 62–65);
- too few points in the fit windows is "fit singular": `phase3/gaia.py` `refine` (lines 57–58, fewer than 10).

**Result.** A document that ends with **one overall verdict** for the preregistration
`preregistrations/phase3/2026-12-20.md` and the methods tess-0 and tess-4: **ASSENT**, naming the pinned commit (the
draft may be signed with that commit filled in, and the evaluation field drawn), or **REQUIRED CHANGES**, each
concrete, with file and reason. Non-blocking findings of all runs stay as listed there; name any new one apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. The diff since 4c50eb3dd74d is shown to leave the code, configs and power script untouched
3. The four numbers are cited from the code, the 97/97/195 by a cited script
4. The four new draft statements are each checked against the code
5. Run 1, F1 and F2 are cited, not repeated
6. The verdict is one ASSENT or REQUIRED CHANGES for tess-0 and tess-4, nothing in between

## Outline

1. Scope and commit
2. Code unchanged since F1 and F2
3. Group 4
4. Group 8: the four numbers
5. The new draft statements
6. Non-blocking findings
7. Verdict
