# Brief of the Phase 4 review: the Gaia DR4 worker, the sealed run and the preregistration

Task `review-phase4` in the FORUM room `transitsieve-review-phase4`, at the commit pinned in the room.

## Brief

Review before freeze of transitsieve Phase 4: the shortlist of Phase 3's sealed evaluation field is asked about in Gaia
DR4's epoch photometry. No sealed star has been sent to the archive; after your ASSENT the preregistration is signed and
the run starts, once per method. Phase 3's code was reviewed (`reviews/2026-12-21-phase3/notes.md`) and is not reviewed
again, except where Phase 4 reads its records.

New code: `src/transitsieve/phase4/` (`gaia_dr4.py`, `judge.py`, `dev.py`, `run.py`), `_phase4` in `cli.py`, tests
`tests/test_phase4_judge.py` and `tests/test_phase4_run.py`. The draft: `preregistrations/phase4/2026-12-23.md`.

**1. The archive worker.** `gaia_dr4.py`: the identity path DR2 to DR3 to DR4 and when a star is unresolved; the time
conversion (BJD_TCB − 2455197.5 to BTJD in TDB); the additional flux error (absolute flux, by G bin, in quadrature);
the cache, the retries, and that an error answer is never taken for an empty result.

**2. The judgment.** `judge.py` and `gaia_case` in `dev.py`: visit quality; the timing uncertainty per visit from the
covariance (`sigma_at`), with the in, out, edge and untimed classes; baseline, error scaling, weighted depth; the order
of the outcomes; the neighbour rule. Is a false "supporting dimming" or a false "tension" possible by construction, for
example from variability, a single visit, scaling errors by the out-of-transit scatter only, or the TESS depth taken as
the expected depth?

**3. The sealed run.** `run.py`: the refusals before the first request (`preregistered`, with `build_differs` in
`evaluate/run.py`); `select` against the draft's candidates and null test; the opening record; that the judging code is
not told a curve's kind; no result while a case is open; labels joined only after the last outcome; `group` and
`tally`. Can a star's identity leave through output, an exception, a public record or a file outside `cache/sealed`?

**4. The preregistration.** Each rule, constant, SHA-256 and command against the code; the development numbers against
`phase4/dev/2026-12-23.json`; whether the null test measures false support for the candidates (their kinds of star
differ), whether the 10 % rule and the Fisher test are sound with about 20 judged nulls and 4 judged candidates, and
whether anything that could change the result is left open.

Two facts for the review: the constants were set before the development run and kept, by the owner's decision, which is
not up for a vote, though a flaw in them is a finding. The case counts (21 and 14 candidates, 152 and 147 on injected
curves) come from the sealed ledger and cannot be recomputed in the room.

**Result.** A document that ends with **one verdict** for the pinned commit: **ASSENT**, naming the commit, or
**REQUIRED CHANGES**, each concrete, with file and reason. Non-blocking findings stand apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. No claim about the code without having read it at the pinned commit
3. The time conversion and the timing uncertainty are recomputed by a cited script
4. Every path by which a star's identity could leave the sealed directory is named and checked
5. Every rule and constant of the draft is compared with the code
6. The null test and the reporting rules are judged for the expected small numbers
7. The verdict is one ASSENT or REQUIRED CHANGES, nothing in between

## Outline

1. Scope and commit
2. The archive worker
3. The judgment
4. The sealed run
5. The preregistration
6. Non-blocking findings
7. Verdict
