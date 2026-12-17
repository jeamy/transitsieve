# Brief of the code review before freeze of Phase 2

This is the text given to the FORUM room `transitsieve-review-phase2` as its task, with its criteria and outline.
The repository is pinned to the commit named in the room.

## Brief

This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces
`docs/exoplanet-transit-search-plan-2026-12-05.en.md`, sections "Code review before freeze" and "Phase 2"), at the
commit pinned in this room. It decides whether the preregistration `preregistrations/phase2/2026-12-17-draft.md`
may be signed and the eight Phase 2 batches drawn.

**What is frozen already.** The method kepler-5 passed its review: ASSENT for `f81893def229`
(`reviews/2026-12-14-kepler-5-followup-2/record/result.md`, "Verdict"). This review does not reopen it. Show at the
pinned commit that nothing it rests on changed since `f81893def229`:
- the SHA-256 of `config/method-kepler-5.toml` begins `ec929fbda170`;
- the evaluator digest is `3b2e054370fe`: the first 12 hex digits of SHA-256 over each
  `src/transitsieve/evaluate/*.py`, in sorted order, each as name + NUL + bytes;
- `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml` and
  `scripts/build-cuda.sh` are as they were at `f81893def229` (the commit history of the pinned tree shows it).

The one change since then in the dossier writer is `src/transitsieve/blinding/run.py`: it also writes a public
`PoolScore` record (a pseudonym's SDE and SNR, arm A's input). Check that it holds no star and no signal key.

**What is new and is reviewed here.**
1. **The preregistration** `preregistrations/phase2/2026-12-17-draft.md`: its five decisions (all made by the owner
   on 2026-12-17), the measure, the gates, the power analysis and the budget.
2. **The decision** `src/transitsieve/phase2/decide.py`: the exact one-sided McNemar test, the exact 2^8
   batch-swap permutation test, the gates (net gain at least 8, no batch 3 or more below), the fixed sequence.
   Check them against the preregistration's section "The decision", and against `scripts/power_phase2.py`, whose
   tests they must equal (`tests/test_phase2.py`).
3. **The draw** `src/transitsieve/phase2/draw.py`: by star, without replacement, from the named stream
   `phase2/batches` of `config/sample-phase1.toml`'s master seed (`records/seeds.py`), at least 140 signals a batch,
   controls excluded; refused until the `Preregistration` record `phase2` holds the file's SHA-256, and a second
   time; the stars only in the sealed ledger, counts only in the public `Phase2Draw`; the replacement batch from the
   reserve split (`draw_replacement`, stream `phase2/spare`).
4. **Arm A** `src/transitsieve/arms/a.py`: SDE descending, then SNR descending (none last), then pseudonym, from
   `PoolScore` only.
5. **Arm B** `src/transitsieve/arms/b.py`, `arms/forum_model.py`, `arms/model.py`, `arms/ledger.py`,
   `config/arm-b-dev-k5-1.toml`, `config/prices-arm-b.toml`: groups of 20 with the two anchors, one merge pass over
   the top 40, calls without history, the model Claude Opus 5.5; what a prompt holds (pseudonymous dossiers and
   sheets only); how an unusable answer is retried and recorded; the cost ledger with its cache rates and the stop
   at the cap.
6. **Arm C** `src/transitsieve/batch/run.py`, `batch/verify.py`: ranks 11 to 30 of arm B reranked by a FORUM table,
   1 to 10 and 31 onward kept; a report that fails verification falls back to arm B's order and counts as a failure.
7. **The blinding of the arms.** No arm, prompt or FORUM path can read the sealed ledger: `tests/test_import_graph.py`
   and the modules' imports. `records/space_import.py` and `records/spaces.py` (the copy of the records in
   phi-spaces, T11) are not on any arm's path: confirm it.

The development runs of arm B on `dev-k5` (`reviews/` does not hold them; the implementation plan's T7 does) informed
the preregistration and are development data. The development and threshold numbers in the preregistration may be
used. The room never sees sealed labels, and no sealed file is in the repository.

**What the result is.** A review document that ends with one of:
- **ASSENT**, naming the pinned commit: the preregistration may be signed as it stands, and the batches drawn;
- **REQUIRED CHANGES**, each concrete, with file and reason.

A finding that does not block is listed apart and does not withhold assent.

## Criteria

1. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
2. No claim about the code without having read it in the repository
3. The method file's SHA-256 and the evaluator digest are recomputed at the pinned commit by a script whose result is cited
4. The gates and tests of decide.py are checked against the preregistration's "The decision" and the power script
5. The draw is checked for star-whole batches, the named stream, the refusal without the record, and counts-only in public
6. No arm, prompt or FORUM path can read the sealed ledger, shown from the imports and the import-graph test
7. Each of the five decisions is stated as the preregistration fixes it, with any inconsistency named
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## Outline

1. Scope and commit
2. kepler-5 unchanged since its assent
3. The preregistration
4. The decision: tests and gates
5. The draw of the batches
6. Arm A
7. Arm B and the cost ledger
8. Arm C
9. The blinding of the arms
10. Non-blocking findings
11. Verdict
