Follow-up F1 of the review before freeze of transitsieve Phase 5 (arm B against arm A+ on 30,000 new TESS stars). Run 1 at `1a13e6cfa789` ended in REQUIRED CHANGES (`reviews/2026-12-27-phase5/run-1/result.md`). What was done for each item is in `reviews/2026-12-27-phase5/notes.md`; what needs the machine's record store is in `reviews/2026-12-27-phase5/evidence-f1.md`; the complete diff of code, tests, configuration and draft since then is `reviews/2026-12-27-phase5/run-1/changes.diff` (the room reads a snapshot without history). **F1 is narrow: review the changes and give the verdict. Do not re-review what run 1 cleared; cite it. Read a file before calling something in it unverified. Write short sections.**

**1. The sample.** Items S1 to S6 and R5-1, R5-2: `archive/tess_natural.py`, `archive/tess_field.py` (`sample_record`, `searched`, `capped_sectors`, `host_ok`), `phase5/withheld.py`, and the tests in `tests/test_phase5_run.py`.

**2. The arms and the cap.** Items A1 to A4: `blinding/run.py` `diagnostics_of`, `scripts/phase5_choose_a_plus.py`, `arms/b.py` `_ask`, `arms/ledger.py`, `phase5/budget.py`, `phase5/run.py` `frozen_rankings`.

**3. The labels and the records.** Items E1, R4-1, R4-2: `cli.py` `_evaluate`, `analysis/run.py` `searched_sectors`, `records/store.py` `put`.

**4. The draft.** Items P1 to P7: `preregistrations/phase5/2026-12-27.md` against the code, `scripts/phase5_size.py`, `scripts/phase5_power.py` and their results; whether any choice that could change the primary result is still open.

Not up for a vote, though a flaw in them is a finding: one primary test, no enrichment by catalogue, no fixed model version, the cap. Facts in `evidence-f1.md` come from the owner's machine and count as evidence. No star has been drawn.

**Result.** A document that ends with **one verdict** for the pinned commit: **ASSENT**, naming the commit (the preregistration may be signed and the run started once), or **REQUIRED CHANGES**, each concrete, with file and reason: a defect or an open choice that can change the primary result or unblind it. Non-blocking findings stand apart.
