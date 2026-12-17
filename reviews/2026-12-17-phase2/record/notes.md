# Review before freeze, Phase 2: first run (2026-12-17)

- Room `transitsieve-review-phase2` on FORUM, task `review-phase2`, run `rmxrz47no2b7abfe4`, at commit `eb698f7bc629`.
- The run ended at its token budget (925k of 1M tokens, 4.91 USD): table B wrote 10 of 11 sections (version 11,
  2.08 USD), table A 7 of 11 in its first draft (version 8, 2.83 USD); neither agreed, so there was no comparison.
- `result.md` is table B's newest version (11). Its ten review sections are written; the **Verdict was not**: it holds
  only the outline's placeholder. So this run gives no ASSENT.

## What the sections ask for

1. **The frozen paths' history.** The room could not run `git log`; the owner was asked to confirm that
   `git diff f81893def229..eb698f7bc629 -- src/transitsieve/analysis/ src/transitsieve/dossier/ uv.lock pyproject.toml
   scripts/build-cuda.sh` is empty. Checked locally on 2026-12-17: it is empty.
2. **R-B1**, a committed Phase 2 run file of arm B whose SHA-256 the preregistration names: `config/arm-b-p2.toml`
   (one file for every batch, `--batch p2-<n>`), named in "The arms".
3. **R-B2**, the check of the combined spend of arms B and C against the €60 cap at the recorded ECB rate before
   every paid run: `src/transitsieve/phase2/budget.py`, called by `ArmB.run` and `Batch.run` before the paid start,
   the rate frozen once by `transitsieve phase2 rate`; described in "Budget".
4. **N-B2** (non-blocking, taken anyway): a Phase 2 run of arm B refuses a subscription's sign-in.

The other non-blocking findings stay as the result lists them. A second, shorter review run on the commit with these
changes is to check them and write the verdict.
