# Notes on the room of batch p2-1 (arm C)

Written by hand after the run; what the generated record does not show by itself.

## Outcome

The table ran its two rounds of review (FORUM counts the closing ballot as round 3) and ended "no majority within 2
rounds". Version 10 of table B got three ballots: M3 (Claude Opus 5.5) approved and its ballot counted; M2 (Gemini 4
Neon) approved, but its ballot did not count; M1 (GPT-6.2 Sol) rejected (criteria 3, 5 and 8, see
`objections-and-ballots.md`). With one counted approval of three there was no majority, so FORUM set no result;
`forum_result` gave the newest version, and the orchestrator treated this as arm C's failure: nothing accepted, the
fallback file exported, `Ranking` `C/p2-1` with arm B's order and `"fallback": true`. This is the preregistered rule
(DECISION 3: a table whose two rounds end without a verified report falls back to arm B's order and counts as a
failure; no third round is added).

## Why M2's approval did not count

FORUM counts an approval only if every criterion is backed by at least three words that stand in the document
(`codemode-forum/server/ballots.ts`, `quoted` and `counts`). The ballot parser reads one line per criterion. M2 quoted
the ranking block for criterion 4 over several lines; only its first line reached the check, `"11 GTWPX-1` (two
words), so criterion 4 counted as not backed and the approval did not count. M1's ballot shows the same cut quote for
criterion 4 (it rejected anyway); M3 quoted the block on one line ("11 GTWPX-1 12 PVSXR-1 13 BGMRP-1") and counted.

The rehearsal (`reviews/2026-12-16-t8-rehearsal-1/record/notes.md`, item 5) lost Gemini's approval of version 7 to
criterion 4 in the same way.

## Version 10 against the evaluator's check (informational)

Run afterwards on version 10 as the report step builds the text (the sections of `versions.B.10`), with the batch's
dossiers and the views of the run: `batch/verify.py` gives ok, no problem. Had M2's approval counted (two of three),
the tally's other conditions permitting, version 10 would have been the run's result and would have passed the check.
This does not change the batch's outcome: the preregistered rule applies to what FORUM decided.

## With FORUM's ballot fix of 2026-12-18 (counterfactual, informational)

FORUM was changed after this batch (Deviation 1 in `phase2/log.md`): words quoted over several lines are read whole,
and words not quite the document's no longer void an approval. Fed through the changed rules, version 10's ballots
give: M3 counts, M2 counts (seven of eight criteria backed), M1 rejects; two of three approve. The tally would still
not have accepted version 10: its rule that approval is "not the authors' alone" requires that of the sections changed
since the last round of ballots (versions 8 to 10: s1 by M2, s3 by M3, s2 by M1) at least one approving model wrote
none, and both approvers wrote one. In the closing round every model had objected in round 2 and revised its section,
so the rule could only be met by a model that had not objected. The fix alone would not have changed p2-1.
