# Review room `transitsieve-review-kepler-5`

Exported 2026-12-14T20:22:56.652Z from FORUM. From 2026-12-14 20:47:39 CET to 2026-12-14 21:22:08 CET.

## The task

> Code review before freeze (pilot plan phi-space docs/exoplanet-transit-search-plan-2026-12-05.en.md, section 'Code review before freeze') of the transitsieve method version kepler-5, at commit b29a150 of jeamy/transitsieve. The review decides whether kepler-5 may be frozen and its sealed Phase 1 split opened once by `transitsieve evaluate --open`.
>
> Review: config/method-kepler-5.toml (SHA-256 ec929fbd...); the analysis worker src/transitsieve/analysis/ (read, preprocess, detrend, variability, search, measure, the CUDA BLS backend cuda.py/bls.cu against Astropy); the dossier template src/transitsieve/dossier/; the evaluator src/transitsieve/evaluate/ (matching, eligibility, intervals, the sealed guard); and the preregistration preregistrations/phase1/2026-12-14.md. Check them against the motivating cases in the method file's history, the rollback path (the earlier method versions kepler-0..6 stay as they are) and the reproducibility suite (tests/, the golden fixture, the CUDA-vs-Astropy tests).
>
> The result is a review document that ends with one of: ASSENT (with the commit hash) or REQUIRED CHANGES (each one concrete, with file and reason). The room never sees sealed labels; the development and threshold numbers in the preregistration may be used.

Criteria:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Every finding names a file and, where it can, a line or function in the repository at b29a150
5. No claim about the code without having read it in the repository
6. The preregistration's measures, targets and eligibility match what the evaluator computes
7. The sealed guard cannot be passed without ReviewAssent and the recorded preregistration hash
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## The models

- M1: google/gemini-4-neon
- M2: openai/gpt-6.2-sol
- M3: anthropic/claude-opus-5-5

## Verdict

**REQUIRED CHANGES**: version 12 of table B, accepted by jea at 2026-12-14 21:22:08 CET. The text is in [result.md](result.md), section "Verdict".

## How the decision came about

FORUM's own account of the run, line by line:

- 2026-12-14 20:47:39 CET: Document task "review-kepler-5" created with github.com/jeamy/transitsieve at b29a1509c304 (98 files): Code review before freeze (pilot plan phi-space docs/exoplanet-transit-search-plan-2026-12-05.en.md,…
- 2026-12-14 20:51:03 CET: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 1500000 tokens
- 2026-12-14 20:57:41 CET: Table B finished (budget used up): 3 of 3 models answered the roll call; 30 messages, 6 decisions; the table wrote 9 of 9 sections (version 12, checks passed); 2 review rounds, 4 objections, 4 open (689326 tokens, $3.3403)
- 2026-12-14 21:04:20 CET: Table A finished (the document does not pass the checks: no ballots on it): 3 of 3 models answered the roll call; 27 messages, 6 decisions; M1 wrote 9 of 9 sections of the first draft (version 10, 1 check failure left) (637291 tokens, $2.5761)
- 2026-12-14 21:04:20 CET: Both tables are through: 3 models compare the two documents blind (table A version 10, table B version 12)
- 2026-12-14 21:05:06 CET: The base is table B's document (2 of 3 models prefer it); 3 points of the other document for the final round
- 2026-12-14 21:05:54 CET: Final round finished (budget used up): 3 models; 12 messages, 3 decisions; the table wrote 9 of 9 sections (version 13) (102326 tokens, $0.4683)
- 2026-12-14 21:05:54 CET: Run finished: table A did not agree (checks), table B did not agree (budget); base: table B (the comparison, preferred by 2 of 3); final round: 3 of 3 points taken over, not accepted, the base stays; result: table B, version 12 (1551590 tokens, $6.8958)
- 2026-12-14 21:22:08 CET: jea accepted version 12 of table B
- 2026-12-14 21:22:08 CET: Version 12 cites 1 source the room has not accepted: "https://github.com/jeamy/transitsieve at b29a1509c304" (proposed)

- Messages: 71; decisions: 15; objections: 10; ballots: 6; comparisons: 3; scripts: 9.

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
