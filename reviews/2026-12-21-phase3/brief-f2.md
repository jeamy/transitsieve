# Brief of the follow-up review F2: the field, the batches and arms, the decision, the withheld test and Gaia gate, the preregistration

Task `review-phase3-f2` in the FORUM room `transitsieve-review-phase3`, at the commit pinned in the room.

## Brief

Follow-up F2 of the code review before freeze of transitsieve Phase 3 (brief: `reviews/2026-12-21-phase3/brief.md`;
first run: `reviews/2026-12-21-phase3/run-1/table-A.md`, `table-B.md`, `notes.md`). The first run ended at its token
budget with no code defect found but checks left open. F2 closes the open checks of groups 3, 4, 5, 6 and 8; F1, a
separate task, closes groups 1, 2 and 7. **Do not repeat what run 1 verified (table B's "The evaluation field and
injections" and "The withheld-sector test and the Gaia gate" are largely done); close what it left open.**

**Changed since run 1** (`git diff 36dc9a2940ba..<pin>`): `archive/tess_field.py` gains `preregistered`, called in
`cmd_field` before the draw: a configuration with `withhold_last` is refused unless `--preregistration` names a file
whose SHA-256 the record `Preregistration phase3` holds and which names the configuration's SHA-256 (run 1, table A,
open check 2); `cli.py` passes `--preregistration`; `tests/test_tess_field.py` tests it and that a withheld file
(keyed `tess/withheld/<tic>/`, `phase3/withheld.py`) never enters `analysis/read.py` `files_of`, which takes
`tess/lc/<tic>/` only (table A, open check 1). The draft now states the order with `--preregistration`, the full
search without `--traces` on the evaluation field, a dip without a measurable centroid as "reproduced on target"
(table B, N-W1) and too few points in the fit windows as "fit singular" (N-W3). Review these changes first.

**3. The evaluation field.** `archive/tess.py` `known_hosts` (line 237) and `excluded_hosts` (line 382) at the
boundary of `archive/tess_field.py` `pools` (line 82): EBs without a TOI, free stars without any catalogue host,
as on the development field (plan P3.7)? `draw` (line 110): star-whole strata, the
reserve, the `take_all_if_short` strata.

**4. The batches and arms.** `phase3/eval_batches.py` `run` (line 64) and `_draw` (line 91) with
`phase2/draw.py` `draw` (line 39): whole stars, at least 140 signals; a batch above 198 raises: can it occur, given
the most signals one curve can have under tess-0 (`[search]` `max_passes`)? The refusal before the record and the
second time; stars only in the sealed ledger. `run_replacement` (line 102). `arms/b.py` (the `{batch}` run file,
another method's batches refused, `phase3.admit` before the first call and only while the ranking is not written)
with `phase3/budget.py` (`method_of` line 29, `spent` line 35, `admit` line 46: 4 USD a batch by the run file's
`cap_usd`, 40 USD over a method's batches and replacement, a subscription refused). Trace the cap to the first
provider call and on a resumed run.

**5. The decision.** `phase3/decide.py` (`injection_gate` line 41, `outcome` line 47, `run` line 51) with
`phase2/decide.py` (`mcnemar_p` line 27, `permutation_p` line 35, `decide` line 42) against the draft's "Reference
positives, the measure and the decision" (gates 1–5, minimum gain 16) and `scripts/power_phase3.py`, whose test must
be the same; the opening record of the sixteen rankings before a label is read; where the reference positives come
from.

**6. The withheld test and the Gaia gate.** Run 1 (table B) checked both and listed N-W1 to N-W4. Close: the order
(`WithheldOpening` before any withheld file is read), what a repeat run does (`RecordStore.put`, `records/store.py`
line 146: write-once, "exists" for the same payload, `DigestConflict` otherwise), and that `gaia.py` `gate` (line 93)
applies sigma_pred at most half the fitted duration at BTJD 866.0.

**8. The preregistration** `preregistrations/phase3/2026-12-20.md`: each number and SHA-256 it states against the
code and configs it names (the digests are in run 1); the development figures may be used as stated; the threshold
table against the rule (all four thresholds reach 85 %, the highest is SDE 11, tess-4). The reviewed commit stays
open until assent.

The room never sees a label of the evaluation field (it is not drawn).

**Result.** A document that ends with **ASSENT** for groups 3, 4, 5, 6 and 8, naming the pinned commit, for tess-0
and tess-4, or **REQUIRED CHANGES**, each concrete, with file and reason. Non-blocking findings are listed apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. No claim about the code without having read it at the pinned commit
3. The change since run 1 (`preregistered`) is checked against the draft's order and its test
4. The strata's exclusions are cited from `known_hosts`, `excluded_hosts` and `pools`
5. The batch bounds and the caps are traced to the code that enforces them, the first call and a resume included
6. decide.py's tests and gates are checked against the draft and the power script
7. Checks run 1 verified are not repeated beyond a citation
8. The verdict is ASSENT or REQUIRED CHANGES for groups 3, 4, 5, 6 and 8, nothing in between

## Outline

1. Scope and commit
2. The change since run 1
3. The evaluation field
4. The batches and the arms
5. The decision
6. The withheld test and the Gaia gate
7. The preregistration
8. Non-blocking findings
9. Verdict
