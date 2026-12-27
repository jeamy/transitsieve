# Brief of the Phase 5 review: the draw, the arms, the decision and the preregistration

For the FORUM room `transitsieve-phase5-review`, at the commit pinned in the room.

## Brief

Review before freeze of transitsieve Phase 5: arm B against arm A+ on 30,000 new TESS stars. No star has been drawn; after your
ASSENT the preregistration is signed and the run starts, once. The search, the evaluator's matching, arm B's prompt and
the injections were reviewed in Phase 3 (`reviews/2026-12-21-phase3/`) and are not reviewed again, except where Phase 5
changes how they are reached. The draft: `preregistrations/phase5/2026-12-27.md`.

**1. The sample.** `archive/tess_natural.py`, `config/sample-tess-phase5.toml`: the pool, the exclusions (TESS samples, Kepler
stars), the uniform draw, the choice of injection hosts, the withheld sector, what is public and what is sealed.

**2. The arms.** `arms/a_plus.py`, `config/a-plus-1.toml`, `diagnostics_of` in `blinding/run.py`: is A+ blind to labels, are
missing diagnostics handled as the draft says, and was the rule chosen fairly (`scripts/phase5_choose_a_plus.py`)? In
`arms/b.py`: the Phase 5 cap and the files' batch ranges.

**3. The evaluation.** `phase5/run.py`, `phase5/decide.py`: the batches and the rule for fewer than 50; that no label can be read
before every ranking is frozen; the guard and the claim put in place of Phase 3's; what counts as a true signal; the exact
test, the interval and the four conclusions.

**4. The faster reading.** `files_of` in `analysis/read.py`, the per-process caches in `analysis/run.py`: can a star get other
files, another radius or mass, or a stale record?

**5. The withheld sector.** `phase5/withheld.py` and the two new arguments of `phase3/withheld.py`.

**6. The preregistration.** Each number, SHA-256 and command against the code and the result files; the size against Phase 3's
rates; the power table; whether the measure can still saturate; whether anything that could change the result is open.

Not up for a vote, though a flaw in them is a finding: one primary test, no enrichment by catalogue, no fixed model
version, the cap.

**Result.** A document that ends with **one verdict** for the pinned commit: **ASSENT**, naming the commit, or **REQUIRED
CHANGES**, each concrete, with file and reason. Non-blocking findings stand apart.
