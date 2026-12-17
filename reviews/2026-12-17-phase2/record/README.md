# Review room `transitsieve-review-phase2`

Exported 2026-12-17T20:43:46.340Z from FORUM. From 2026-12-17 20:13:39 CET to 2026-12-17 21:42:04 CET.

## The task

> This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces
> `docs/exoplanet-transit-search-plan-2026-12-05.en.md`, sections "Code review before freeze" and "Phase 2"), at the
> commit pinned in this room. It decides whether the preregistration `preregistrations/phase2/2026-12-17-draft.md`
> may be signed and the eight Phase 2 batches drawn.
>
> **What is frozen already.** The method kepler-5 passed its review: ASSENT for `f81893def229`
> (`reviews/2026-12-14-kepler-5-followup-2/record/result.md`, "Verdict"). This review does not reopen it. Show at the
> pinned commit that nothing it rests on changed since `f81893def229`:
> - the SHA-256 of `config/method-kepler-5.toml` begins `ec929fbda170`;
> - the evaluator digest is `3b2e054370fe`: the first 12 hex digits of SHA-256 over each
>   `src/transitsieve/evaluate/*.py`, in sorted order, each as name + NUL + bytes;
> - `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml` and
>   `scripts/build-cuda.sh` are as they were at `f81893def229` (the commit history of the pinned tree shows it).
>
> The one change since then in the dossier writer is `src/transitsieve/blinding/run.py`: it also writes a public
> `PoolScore` record (a pseudonym's SDE and SNR, arm A's input). Check that it holds no star and no signal key.
>
> **What is new and is reviewed here.**
> 1. **The preregistration** `preregistrations/phase2/2026-12-17-draft.md`: its five decisions (all made by the owner
>    on 2026-12-17), the measure, the gates, the power analysis and the budget.
> 2. **The decision** `src/transitsieve/phase2/decide.py`: the exact one-sided McNemar test, the exact 2^8
>    batch-swap permutation test, the gates (net gain at least 8, no batch 3 or more below), the fixed sequence.
>    Check them against the preregistration's section "The decision", and against `scripts/power_phase2.py`, whose
>    tests they must equal (`tests/test_phase2.py`).
> 3. **The draw** `src/transitsieve/phase2/draw.py`: by star, without replacement, from the named stream
>    `phase2/batches` of `config/sample-phase1.toml`'s master seed (`records/seeds.py`), at least 140 signals a batch,
>    controls excluded; refused until the `Preregistration` record `phase2` holds the file's SHA-256, and a second
>    time; the stars only in the sealed ledger, counts only in the public `Phase2Draw`; the replacement batch from the
>    reserve split (`draw_replacement`, stream `phase2/spare`).
> 4. **Arm A** `src/transitsieve/arms/a.py`: SDE descending, then SNR descending (none last), then pseudonym, from
>    `PoolScore` only.
> 5. **Arm B** `src/transitsieve/arms/b.py`, `arms/forum_model.py`, `arms/model.py`, `arms/ledger.py`,
>    `config/arm-b-dev-k5-1.toml`, `config/prices-arm-b.toml`: groups of 20 with the two anchors, one merge pass over
>    the top 40, calls without history, the model Claude Opus 5.5; what a prompt holds (pseudonymous dossiers and
>    sheets only); how an unusable answer is retried and recorded; the cost ledger with its cache rates and the stop
>    at the cap.
> 6. **Arm C** `src/transitsieve/batch/run.py`, `batch/verify.py`: ranks 11 to 30 of arm B reranked by a FORUM table,
>    1 to 10 and 31 onward kept; a report that fails verification falls back to arm B's order and counts as a failure.
> 7. **The blinding of the arms.** No arm, prompt or FORUM path can read the sealed ledger: `tests/test_import_graph.py`
>    and the modules' imports. `records/space_import.py` and `records/spaces.py` (the copy of the records in
>    phi-spaces, T11) are not on any arm's path: confirm it.
>
> The development runs of arm B on `dev-k5` (`reviews/` does not hold them; the implementation plan's T7 does) informed
> the preregistration and are development data. The development and threshold numbers in the preregistration may be
> used. The room never sees sealed labels, and no sealed file is in the repository.
>
> **What the result is.** A review document that ends with one of:
> - **ASSENT**, naming the pinned commit: the preregistration may be signed as it stands, and the batches drawn;
> - **REQUIRED CHANGES**, each concrete, with file and reason.
>
> A finding that does not block is listed apart and does not withhold assent.

Criteria:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
5. No claim about the code without having read it in the repository
6. The method file's SHA-256 and the evaluator digest are recomputed at the pinned commit by a script whose result is cited
7. The gates and tests of decide.py are checked against the preregistration's "The decision" and the power script
8. The draw is checked for star-whole batches, the named stream, the refusal without the record, and counts-only in public
9. No arm, prompt or FORUM path can read the sealed ledger, shown from the imports and the import-graph test
10. Each of the five decisions is stated as the preregistration fixes it, with any inconsistency named
11. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## The models

- M1: anthropic/claude-opus-5-5
- M2: openai/gpt-6.2-sol
- M3: google/gemini-4-neon

## Verdict

**REQUIRED CHANGES**: version 11 of table B, accepted by ? at ?. The text is in [result.md](result.md), section "Verdict".

## How the decision came about

FORUM's own account of the run, line by line:

- 2026-12-17 20:13:39 CET: jea via Claude set the room's defaults: models google/gemini-4-neon, openai/gpt-6.2-sol, anthropic/claude-opus-5-5; way both; 2 rounds; budget 1000000 tokens; budget $10
- 2026-12-17 20:43:11 CET: Document task "review-phase2" created with github.com/jeamy/transitsieve at eb698f7bc629 (184 files): This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces…
- 2026-12-17 20:49:57 CET: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 1000000 tokens / $10
- 2026-12-17 20:55:27 CET: Table B finished (budget used up): 3 of 3 models answered the roll call; 23 messages, 4 decisions; the table wrote 10 of 11 sections (version 11) (457851 tokens, $2.0836)
- 2026-12-17 20:57:13 CET: Table A finished (budget used up): 3 of 3 models answered the roll call; 29 messages, 5 decisions; M1 wrote 7 of 11 sections of the first draft (version 8) (467082 tokens, $2.8281)
- 2026-12-17 20:57:14 CET: Run finished (budget used up): table A did not agree (budget), table B did not agree (budget); no result (924933 tokens, $4.9117)
- 2026-12-17 21:16:25 CET: Document task "review-phase2-followup" created with github.com/jeamy/transitsieve at 617a5d352f5b (188 files): This is the follow-up code review before freeze of the transitsieve Phase 2 comparison, at the commi…
- 2026-12-17 21:31:45 CET: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 1000000 tokens / $10
- 2026-12-17 21:38:16 CET: Table B finished (no majority within 2 rounds): 3 of 3 models answered the roll call; 28 messages, 7 decisions; the table wrote 5 of 5 sections (version 13, checks passed); 3 review rounds, 8 objections, 2 open (372353 tokens, $1.7550)
- 2026-12-17 21:40:35 CET: Table A finished (budget used up): 3 of 3 models answered the roll call; 26 messages, 5 decisions; M1 wrote 5 of 5 sections of the first draft (version 14, checks passed); 2 rounds of turns, 7 objections, 2 open (466196 tokens, $2.5044)
- 2026-12-17 21:40:35 CET: Both tables are through: 3 models compare the two documents blind (table A version 14, table B version 13)
- 2026-12-17 21:41:00 CET: The base is table B's document (2 of 3 models prefer it); 4 points of the other document for the final round
- 2026-12-17 21:42:04 CET: Final round finished (the document does not pass the checks: no ballots on it): 3 models; 16 messages, 4 decisions; the table wrote 5 of 5 sections (version 18, 2 check failures left) (79967 tokens, $0.3594)
- 2026-12-17 21:42:04 CET: Run finished: table A did not agree (budget), table B did not agree (rounds); base: table B (the comparison, preferred by 2 of 3); final round: 4 of 4 points taken over, not accepted, the base stays; result: table B, version 13 (954401 tokens, $4.8068)

- Messages: 52; decisions: 9; objections: 0; ballots: 0; comparisons: 0; scripts: 4.

## The files

- [notes.md](notes.md): written by hand, not generated: what the record does not show by itself.
- [transcript.md](transcript.md): everything said and done, in order of time.
- [decisions.md](decisions.md): each decision with its proposal and every vote.
- [objections-and-ballots.md](objections-and-ballots.md): every objection and every ballot.
- [comparison.md](comparison.md): the blind comparison and the final round.
- [scripts.md](scripts.md): the scripts the models ran, with code and result.
- [revisions-table-A.md](revisions-table-A.md), [revisions-table-B.md](revisions-table-B.md): every version.
- [result.md](result.md): the accepted document with FORUM's appendix.
- [export.json](export.json): the export these files are generated from (`scripts/forum-review-record.py`).
