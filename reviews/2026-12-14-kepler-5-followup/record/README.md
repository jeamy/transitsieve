# Review room `transitsieve-review-kepler-5-2`

Exported 2026-12-14T22:29:34.899Z from FORUM. From 2026-12-14 22:44:11 CET to 2026-12-14 23:29:23 CET.

## The task

> Follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinned in this room.
>
> **The previous review.** It ran at b29a150 and its record is in `reviews/2026-12-14-kepler-5/`; read `result.md`, section "Verdict", and `notes.md`. It ended with REQUIRED CHANGES, items 1 to 12. This review decides whether those items are resolved. If they are, its verdict is ASSENT for the pinned commit, and kepler-5's sealed Phase 1 split may then be opened once by `transitsieve evaluate --open`.
>
> **Items 1 to 3 (code).** Check them in `src/transitsieve/evaluate/run.py`:
> - `guard`;
> - `build_differs`;
> - `preregistered_evaluator`;
> - `claim_opening`;
> - `cmd_evaluate`.
>
> Check their tests in `tests/test_evaluate.py`.
>
> **Items 4 to 8 (the preregistration).** Check `preregistrations/phase1/2026-12-14.md` against what `src/transitsieve/evaluate/` computes:
> - the eligibility rule;
> - the three DR25 comparisons;
> - the reproducibility clause;
> - the evaluator digest it fixes.
>
> Recompute the evaluator digest from the sources: the first 12 hex digits of SHA-256 over each `evaluate/*.py`, in sorted order, each as name + NUL + bytes.
>
> **Items 9 and 10 (CUDA, the kernel).** Read:
> - `provenance/phase1-sealed-kepler-5.md`;
> - `reviews/2026-12-14-kepler-5-followup/evidence/`, which holds the whole test suite executed with the CUDA tests on at the code's commit, and the re-evaluation of the open splits with the new evaluator.
>
> **Item 11: read every file.** The previous review did not read these. Read them in full against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`:
> - `src/transitsieve/analysis/read.py`;
> - `src/transitsieve/analysis/prep.py`;
> - `src/transitsieve/analysis/variability.py`;
> - `src/transitsieve/analysis/measure.py`;
> - `src/transitsieve/analysis/bls.cu`;
> - `src/transitsieve/analysis/backends/astropy_cpu.py`;
> - `src/transitsieve/analysis/backends/base.py`;
> - `src/transitsieve/analysis/run.py`;
> - `src/transitsieve/analysis/search.py`, all of it.
>
> A defect found there is a required change of its own.
>
> **Item 12 (reproducibility).** Check `tests/`, the golden fixtures (`tests/fixtures/golden-expected-kepler-*.json`, kepler-5 new) and the executed log.
>
> **What the result is.** A review document that ends with one of:
> - **ASSENT**, naming the pinned commit;
> - **REQUIRED CHANGES**, each concrete, with file and reason.
>
> **What the room never sees.** Sealed labels. The numbers of the development and threshold splits may be used. A finding that does not block is listed apart and does not withhold assent.

Criteria:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it
5. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
6. No claim about the code without having read it in the repository; every file of item 11 is read in full
7. The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes
8. The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim
9. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## The models

- M1: anthropic/claude-opus-5-5
- M2: google/gemini-4-neon
- M3: openai/gpt-6.2-sol

## Verdict

**REQUIRED CHANGES**: version 18 of table A, accepted by jea at 2026-12-14 23:29:22 CET. The text is in [result.md](result.md), section "Verdict".

## How the decision came about

FORUM's own account of the run, line by line:

- 2026-12-14 22:44:11 CET: Document task "review-kepler-5-2" created with github.com/jeamy/transitsieve at 53d0bbd1d767 (114 files): Follow-up code review before freeze of the transitsieve method version kepler-5, at the commit pinne…
- 2026-12-14 22:45:22 CET: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 2500000 tokens
- 2026-12-14 22:57:19 CET: Table B finished (the document does not pass the checks: no ballots on it): 3 of 3 models answered the roll call; 36 messages, 7 decisions; the table wrote 8 of 8 sections (version 26, 1 check failure left); 2 review rounds, 20 objections, 1 open (1072501 tokens, $5.3559)
- 2026-12-14 23:03:03 CET: Table A finished (budget used up): 3 of 3 models answered the roll call; 30 messages, 6 decisions; M1 wrote 8 of 8 sections of the first draft (version 18, checks passed); 1 round of turns, 5 objections, 3 open (1149743 tokens, $6.5504)
- 2026-12-14 23:03:03 CET: Both tables are through: 3 models compare the two documents blind (table A version 18, table B version 26)
- 2026-12-14 23:03:42 CET: The base is table A's document (2 of 3 models prefer it); 5 points of the other document for the final round
- 2026-12-14 23:05:31 CET: Final round finished (the document does not pass the checks: no ballots on it): 3 models; 20 messages, 5 decisions; the table wrote 8 of 8 sections (version 21, 3 check failures left) (123042 tokens, $0.5832)
- 2026-12-14 23:05:31 CET: Run finished: table A did not agree (budget), table B did not agree (checks); base: table A (the comparison, preferred by 2 of 3); final round: 5 of 5 points taken over, not accepted, the base stays; result: table A, version 18 (2480272 tokens, $13.0312)
- 2026-12-14 23:29:22 CET: jea accepted version 18 of table A
- 2026-12-14 23:29:23 CET: Version 18 cites 1 source the room has not accepted: "https://github.com/jeamy/transitsieve at 53d0bbd1d767" (proposed)

- Messages: 88; decisions: 18; objections: 38; ballots: 9; comparisons: 3; scripts: 8.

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
