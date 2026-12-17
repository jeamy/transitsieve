# Review room `transitsieve-review-phase2`

Exported 2026-12-17T20:43:49.266Z from FORUM. From 2026-12-17 20:13:39 CET to 2026-12-17 21:42:04 CET.

## The task

> This is the follow-up code review before freeze of the transitsieve Phase 2 comparison, at the commit pinned in this room (`617a5d352f5b`). It is narrow: it decides only what the first review left open, and then gives the verdict.
>
> **The first review.** It ran at `eb698f7bc629` in this room (task review-phase2). Its result is in `reviews/2026-12-17-phase2/record/result.md`, with `notes.md` beside it. It ended at its token budget, so it wrote ten review sections and no verdict. It found no blocking defect in the preregistration's tests and gates, in `decide.py`, `draw.py`, arm A, arm C's reranking and verification, kepler-5's digests or `PoolScore`. This review does not reopen those sections, unless the code they rest on changed between `eb698f7bc629` and the pinned commit. The only files that changed are listed below.
>
> **What the first review left open:**
>
> 1. **The frozen paths' history.** The room could not run `git log`. The owner ran `git diff --stat f81893def229..eb698f7bc629 -- src/transitsieve/analysis/ src/transitsieve/dossier/ uv.lock pyproject.toml scripts/build-cuda.sh` on a local checkout on 2026-12-17. The output was empty. Take this as the owner's statement, recorded in `reviews/2026-12-17-phase2/record/notes.md`. Check that no file under those paths changed between `eb698f7bc629` and the pinned commit.
> 2. **R-B1**: the Phase 2 run file of arm B. It is now `config/arm-b-p2.toml`, which `RunConfig.load(path, batch)` in `src/transitsieve/arms/b.py` loads with `--batch p2-<n>`. Check four things:
>    - that the file holds Claude Opus 5.5, the two anchors, `group_size` 20, `merge_size` 40, `pool_sample` and `cap_usd`;
>    - that it takes no batch outside `p2-1` to `p2-8` and `p2-r1`;
>    - that its SHA-256 equals the one the preregistration names in "The arms";
>    - that `tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` holds it.
> 3. **R-B2**: the comparison's €60 cap over arms B and C. It is now `src/transitsieve/phase2/budget.py`, called by `ArmB.run` (`arms/b.py`) and by `Batch._admit` (`batch/run.py`) before the paid start. Check five things:
>    - what counts as spent and committed;
>    - the frozen rate (`Phase2Rate`, `transitsieve phase2 rate`) and the refusal without it;
>    - that a run that would cross the cap writes `Phase2BudgetStop` and does not start;
>    - that the check cannot be skipped for a Phase 2 batch;
>    - that a resume of a started arm C run is not checked twice.
>
>    Hold all of it against the preregistration's "Budget" section and the tests in `tests/test_arm_b.py`, `tests/test_batch.py` and `tests/test_phase2.py`.
> 4. **N-B2**, taken although it was non-blocking: a Phase 2 run of arm B refuses a subscription's sign-in.
>
> **What is not reviewed again:** the non-blocking findings of the first review other than N-B2. They stay as listed there, unless a change above affects one.
>
> **Output.** The section "Changes since eb698f7" lists each changed file with what changed. The three sections R-B1, R-B2 and "N-B2 and the frozen paths" each end with "resolved" or "not resolved" and the reason. The Verdict is exactly one of two outcomes:
> - ASSENT naming `617a5d352f5b`;
> - REQUIRED CHANGES, each with a file and a reason.
>
> Keep it short: findings, not restatements of the code.

Criteria:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Every finding names a file and, where it can, a line or function at the pinned commit
5. No claim about the code without having read it in the repository
6. The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration
7. Each open item ends resolved or not resolved, with the reason
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## The models

- M1: anthropic/claude-opus-5-5
- M2: openai/gpt-6.2-sol
- M3: google/gemini-4-neon

## Verdict

**REQUIRED CHANGES**: version 13 of table B, accepted by ? at ?. The text is in [result.md](result.md), section "Verdict".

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

- Messages: 74; decisions: 16; objections: 19; ballots: 14; comparisons: 3; scripts: 5.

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
