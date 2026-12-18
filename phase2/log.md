# Phase 2: the run log

What was done for the Phase 2 comparison (`preregistrations/phase2/2026-12-17.md`), in order, with the time
(UTC), the command or step, and where its record is. Records named here are in `cache/records` (public) or
`cache/sealed` (the evaluator's ledger), mirrored into the learning and evaluator Spaces (T11); FORUM rooms are exported
after their runs into `phase2/<batch>/record/` (`scripts/forum-review-record.py`). Sealed batches appear by
pseudonym only until the evaluation.

## Before the batches

| UTC | Step | Record |
|---|---|---|
| 2026-12-17 19:13–20:42 | Code review before freeze, two runs in FORUM room `transitsieve-review-phase2`; ASSENT for `617a5d352f5b` | `reviews/2026-12-17-phase2/` |
| 2026-12-17 21:07 | Preregistration signed, commit `59a6e2bf70ea` | `Preregistration` `phase2` (file SHA-256, commit, assent commit) |
| 2026-12-17 21:15 | The draw: `phase2.draw.run`, stream `phase2/batches`, at least 140 signals a batch | sealed `Phase2Batch` `phase2/p2-1`…`p2-8`, `p2-spare`; public `Phase2Draw` `phase2` |
| 2026-12-17 21:17 | EUR-USD rate frozen: ECB reference rate of 2026-12-17, 1.0711 USD per EUR (`transitsieve phase2 rate`); the cap is 64.27 USD | `Phase2Rate` `eur-usd` |

The draw (counts only):

| Batch | Stars | Signals |
|---|---|---|
| p2-1 | 66 | 142 |
| p2-2 | 68 | 140 |
| p2-3 | 76 | 141 |
| p2-4 | 59 | 140 |
| p2-5 | 61 | 142 |
| p2-6 | 70 | 140 |
| p2-7 | 60 | 143 |
| p2-8 | 74 | 141 |
| p2-spare (not used) | 20 | 42 |

## The rooms of arm C

2026-12-17 21:30–21:46: eight FORUM rooms `transitsieve-p2-1` … `transitsieve-p2-8`, each linked to its own two FILES
folders in the owner's workspace `jeamy`: `transitsieve-phase2/p2-<n>/input` (read) and `.../output` (project).
Each room's agent `room-transitsieve-p2-<n>` (host `forum-big`) was granted, on FILES' consent page, viewer on its input
folder, editor on its output folder and, as FILES requires for folders inside a workspace, read on the workspace
`jeamy`. A task copies only the linked folders as its source (`forum_task_create`, `workspace: true`), so a table sees
its own batch's files; the workspace read is an access right of the agent, not material of the task. The owner chose
the shared workspace over one workspace per batch (2026-12-17). Batch files: `config/batch-p2-<n>.toml` (budget
5.0 USD a batch, the rehearsal's table, view mode, 2 rounds, `way = "parallel"`).

## Batch p2-1

| UTC | Step | Record |
|---|---|---|
| 2026-12-17 21:18–21:20 | Dossiers: `transitsieve dossiers --method config/method-kepler-5.toml --phase2 p2-1 --batch p2-1 --sample phase1 --config config/sample-phase1.toml`; 142 dossiers, none failed, 134 s | sealed `Pseudonym` `p2-1/*`; public `Dossier`, `PoolScore` `kepler-5/p2-1/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-1.log` |
| 2026-12-17 21:20 | Arm A: `transitsieve rank-a --method kepler-5 --batch p2-1 --template 0f5b80c54dd3`; 142 candidates | `Ranking` `A/kepler-5/p2-1/0f5b80c54dd3` |
| 2026-12-17 21:20 | Arm B, first start: the cap check passed (`Phase2BudgetCheck` `B/p2-1/0`), the plan fixed (`ArmBPlan` `B/b-p2-1`); FORUM refused the first call, the transitsieve connection's daily cap was spent by the review runs; no call was made, nothing booked | `cache/logs/rank-b-p2-1.log` |
| 2026-12-17 22:36 | The owner connected transitsieve to FORUM again with a daily cap of 30 USD (FORUM settings, Connections; `transitsieve forum sign-in forum`) | — |
| 2026-12-17 22:37–22:39 | Arm B resumed: `transitsieve rank-b --config config/arm-b-p2.toml --batch p2-1`; Claude Opus 5.5, 8 groups and the merge, 9 calls, no unusable answer, 1.7004 USD | `ArmBPlan` `B/b-p2-1`, `ArmBGroup` `B/b-p2-1/group/*`, `ArmBMerge` `B/b-p2-1/merge`, `ArmBCall` `B/b-p2-1/*`, `Ranking` `B/kepler-5/p2-1/0f5b80c54dd3`; `cache/logs/rank-b-p2-1.log` |
| 2026-12-17 22:39–22:49 | Arm C: `transitsieve batch run --config config/batch-p2-1.toml`; freeze, files, task, copy, pictures, run (table B, 3 models, 2 rounds, 22:40–22:47), report, accept, export, close. The run ended "no majority within 2 rounds" (version 10: M3 approve and counted, M2 approve but not counted, M1 reject); no result, so **fallback to arm B's order**, a failure of arm C as preregistered; 499,625 tokens, 2.3467 USD. Budget after the batch: 4.0471 of 64.266 USD | `JournalStep` `p2-1/*`, `Ranking` `C/p2-1` (`"fallback": true`), output folder `transit-ranking-fallback.json`; `cache/logs/batch-p2-1.log`; room record `phase2/p2-1/record/` (see its `notes.md`) |

## Correction: the signed text committed late

The signing commit 59a6e2b (2026-12-17 21:07 UTC) recorded only the rename of `2026-12-17-draft.md` to
`2026-12-17.md`; the signed text (title, status paragraph, "Review and signature") stayed uncommitted in the working
tree. The `Preregistration` record `phase2` written at the signing holds that text's SHA-256
`f30956c30a9b1509efee40e9f3a3195c366e0f399cef97212f1a856ddfb6f5aa` (the commit at 59a6e2b holds the draft's,
`4c5c9b57…`). The file was not edited after the signing: on 2026-12-17 22:50 UTC its SHA-256 still matched the record,
and it was committed unchanged then, with this log entry. Found when committing batch p2-1.

## Deviation 1: FORUM's counting of ballots (from p2-2 on)

2026-12-18 06:37 UTC, FORUM on big redeployed at phi-spaces `0090d48` (web, agents, model, sources; the Space on nano
unchanged). What changed: only how FORUM counts a model's approval. Words a ballot quotes over several lines are read
whole (before, only the first line was checked), and words not quite the document's no longer void an approval; an
approval none of whose words stand in the document is still none. Every other rule of the table (every criterion met,
no own objection standing, the approval not the authors' alone, two rounds) is unchanged, and so are transitsieve's
brief, criteria, check and fallback rule. Why: in p2-1, as in the rehearsal, Gemini's approval was voided because its
quote of the ranking block ran over several lines; the owner decided on 2026-12-18 that a slip of form is no reason
for a table to fail ("Formfehler sind kein Abbruchsgrund"). p2-1 stands as recorded; with the new counting it would
still not have been accepted (`phase2/p2-1/record/notes.md`). Applies to p2-2 to p2-8; each batch's log names the
FORUM commit its run ran on. The deploy also carried phi-spaces `513ae42` (the core's unique writes), which has no
effect in FORUM's processes on big: they are clients of the Space on nano.

## Deviation 2: a table without a majority is checked on its newest version (from p2-1 on, p2-1 revised)

Decided by the owner on 2026-12-18 ("ja"), implemented in transitsieve `d7477d1`. Before: a run that ended without a
result (no majority within its rounds) was arm C's failure, and the batch fell back to arm B's order. Now: the table's
newest version is checked by `batch/verify.py` like a result; when it passes, it is arm C's report and its order arm C's
ranking, used without acceptance in the table's name (`forum_accept` is called only for a version the table agreed
on); when it fails, or the run left no document, the batch falls back as before. Why: the "not the authors' alone" rule
of FORUM's tally is rarely met in the closing round of table B, where every model that objected revised a section
(p2-1, `phase2/p2-1/record/notes.md`), so the earlier rule measured whether three models agree, not whether their
ranking holds up against the data. The brief, the criteria, the check and the two rounds are unchanged.

p2-1, closed on the earlier rule, keeps its journal and `Ranking C/p2-1` (fallback). 2026-12-18 06:47 UTC:
`transitsieve batch revise --config config/batch-p2-1.toml` read version 10 of table B (the newest version the report
step had recorded) again from FORUM, checked it on the frozen inputs and the recorded views: ok, no problem. Written:
`BatchRevision` `p2-1/dev2`, `Ranking` `C/p2-1/dev2` (arm C's ranking of p2-1 from now on, `"revises": "C/p2-1"`),
`cache/batches/p2-1/report-dev2.md`, and `transit-ranking-report.md` in the batch's project folder beside the earlier
fallback file. `transitsieve batch replay --config config/batch-p2-1.toml` rebuilds both. No model call, no cost. For
p2-2 on, the batch itself writes `Ranking C/<batch>` under the new rule (`"which"` names the version used).

## Batch p2-2

FORUM at phi-spaces `0090d48` (deviation 1), transitsieve at `d7477d1` (deviation 2).

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 06:37–06:42 | Dossiers: `transitsieve dossiers --method config/method-kepler-5.toml --phase2 p2-2 --batch p2-2 --sample phase1 --config config/sample-phase1.toml`; 140 dossiers, none failed, 276 s | sealed `Pseudonym` `p2-2/*`; public `Dossier`, `PoolScore` `kepler-5/p2-2/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-2.log` |
| 2026-12-18 06:42 | Arm A: `transitsieve rank-a --method kepler-5 --batch p2-2 --template 0f5b80c54dd3`; 140 candidates | `Ranking` `A/kepler-5/p2-2/0f5b80c54dd3`; `cache/logs/rank-a-p2-2.log` |
| 2026-12-18 06:42–06:44 | Arm B: `transitsieve rank-b --config config/arm-b-p2.toml --batch p2-2`; Claude Opus 5.5, 7 groups and the merge, 8 calls, no unusable answer, 1.6627 USD | `ArmBPlan` `B/b-p2-2`, `ArmBGroup`, `ArmBMerge`, `ArmBCall` `B/b-p2-2/*`, `Ranking` `B/kepler-5/p2-2/0f5b80c54dd3`; `cache/logs/rank-b-p2-2.log` |
| 2026-12-18 06:48–06:55 | Arm C: `transitsieve batch run --config config/batch-p2-2.toml`; table B, 3 models, 2 rounds; no majority (version 10: Gemini approve, Claude and GPT reject); version 10 checked under deviation 2: **passed**, used without acceptance; 541,093 tokens, 2.5470 USD. Budget after the batch: 8.2568 of 64.266 USD | `JournalStep` `p2-2/*`, `Ranking` `C/p2-2` (`"which": "newest"`), project folder `transit-ranking-report.md`; `cache/logs/batch-p2-2.log`; room record `phase2/p2-2/record/` |

## Acceptance of the version used (2026-12-18)

The owner asked to take version 10 over in the room of p2-1 so that its run is closed ("plan übernehmen, damit der lauf
abgeschlossen ist"). 2026-12-18 about 07:10 UTC (between the commit 03a3d67 and 07:14), over the owner's Claude connector: `forum_accept` of table B version 10 in
`transitsieve-p2-1` (task `bmxs56wzfa948d6fd`) and in `transitsieve-p2-2` (task `bmxsmmtjfc279ebb8`), each the version
arm C's ranking of the batch rests on; FORUM answered `{"accepted": 10}` for both. The journals keep what the batches
did (p2-1: nothing accepted; p2-2: `accept` outcome "used without acceptance"); the room records exported before
show the state before the acceptance. From p2-3 on the batch accepts such a version itself in the owner's name
(transitsieve `5a1a3b9`; `accept` outcome `"by": "owner"`). This changes nothing of what is measured.

## Batch p2-3

FORUM at phi-spaces `0090d48`, transitsieve at `5a1a3b9`. Steps run by one chain over p2-3 and p2-4 (`cache/logs/batches-p2-3-4.log`; its first start at 06:56:56 was stopped within seconds and started again at 06:57:11, the dossier step resumed).

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 06:57–07:24 | Dossiers (same command, `p2-3`); 141 dossiers, none failed, 298 s of work; the wall time longer, the disk busy with another job | sealed `Pseudonym` `p2-3/*`; `Dossier`, `PoolScore` `kepler-5/p2-3/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-3.log` |
| 2026-12-18 07:24 | Arm A; 141 candidates | `Ranking` `A/kepler-5/p2-3/0f5b80c54dd3` |
| 2026-12-18 07:24–07:26 | Arm B; 9 calls, 1.6923 USD | `ArmBPlan` `B/b-p2-3` …, `Ranking` `B/kepler-5/p2-3/0f5b80c54dd3`; `cache/logs/rank-b-p2-3.log` |
| 2026-12-18 07:26–07:32 | Arm C; no majority (versions 4, 7, 9 rejected by all three); version 9 checked under deviation 2: **passed**, accepted in the owner's name; 433,674 tokens, 2.1803 USD | `JournalStep` `p2-3/*`, `Ranking` `C/p2-3`; `cache/logs/batch-p2-3.log`; room record `phase2/p2-3/record/` |

## Batch p2-4

FORUM at phi-spaces `0090d48`, transitsieve at `5a1a3b9`; same chain as p2-3.

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 07:32–07:37 | Dossiers; 140 dossiers, none failed, 304 s | sealed `Pseudonym` `p2-4/*`; `Dossier`, `PoolScore` `kepler-5/p2-4/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-4.log` |
| 2026-12-18 07:37 | Arm A; 140 candidates | `Ranking` `A/kepler-5/p2-4/0f5b80c54dd3` |
| 2026-12-18 07:37–07:39 | Arm B; 8 calls, 1.6639 USD | `ArmBPlan` `B/b-p2-4` …, `Ranking` `B/kepler-5/p2-4/0f5b80c54dd3`; `cache/logs/rank-b-p2-4.log` |
| 2026-12-18 07:39–07:45 | Arm C; no majority; version 8 checked under deviation 2: **passed**, accepted in the owner's name; 623,890 tokens, 2.8910 USD. Budget after the batch: 16.6842 of 64.266 USD | `JournalStep` `p2-4/*`, `Ranking` `C/p2-4`; `cache/logs/batch-p2-4.log`; room record `phase2/p2-4/record/` (exported at 08:10 UTC, after the owner signed in again) |

## Batch p2-5

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 07:45–07:51 | Dossiers; 142 dossiers, none failed, 336 s | sealed `Pseudonym` `p2-5/*`; `Dossier`, `PoolScore` `kepler-5/p2-5/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-5.log` |
| 2026-12-18 07:51 | Arm A; 142 candidates | `Ranking` `A/kepler-5/p2-5/0f5b80c54dd3` |
| 2026-12-18 07:51–07:53 | Arm B, first part: three groups answered (`ArmBGroup` `B/b-p2-5/group/0000` to `0002`, 3 `ArmBCall` records), the next group refused by FORUM: the transitsieve connection's daily cap (30 USD a UTC day, run budgets counted at their start) had 0.21 USD left. Nothing booked for the refused call; arm B resumes from its plan on the next UTC day | `ArmBPlan` `B/b-p2-5`, `ArmBCall` `B/b-p2-5/*`; `cache/logs/rank-b-p2-5.log` |

## Deviation 3: FORUM's rule against approval by authors alone (from p2-5 on; p2-1 to p2-4 old, p2-5 to p2-8 new)

Decided by the owner on 2026-12-18 ("jetzt. 4 alt, 4 neu als vergleich"): the rule is changed now, so that four
batches run under the old rule and four under the new one, as a comparison. 2026-12-18 08:24 UTC, FORUM on big
redeployed at phi-spaces `7af53a7` (web, agents, model, sources; the Space on nano unchanged). Before: from the second
round of ballots on, a version was accepted only if at least one approving model had written none of the sections
changed since the last round. Now, in every round as before only in the first: each changed section needs an
approving model that did not write it. With two or more counted approvals this is always met, so the table's majority
of counted approvals decides. Why: in table B every model that objects revises its section, so in the closing round
all approvers were authors and the old rule could not be met (p2-1 and p2-4: two counted approvals, no majority).

The old rule against the new on p2-1 to p2-4 (rounds 1 and 2 had no approval in any batch, so only the closing
ballot matters; p2-1 with deviation 1's counting):

| Batch | Closing ballot | Old rule | New rule |
|---|---|---|---|
| p2-1 | version 10: Claude, Gemini approve; GPT rejects | no majority | accepted |
| p2-2 | version 10: Gemini approves; Claude, GPT reject | no majority | no majority |
| p2-3 | version 9: all three reject | no majority | no majority |
| p2-4 | version 8: Claude, Gemini approve; GPT rejects | no majority | accepted |

What arm C's ranking rests on is the same under both rules for these four batches (the closing version, checked by
`verify.py` under deviation 2); the rule changes whether the table or the owner accepts it, and could end a run a
round earlier when a majority forms in round 1 or 2. p2-5 has arms A and B partly done and arm C not started: it is
the first batch under the new rule.

2026-12-18 09:00 UTC: at the owner's request the transitsieve connection to FORUM was made anew with a daily cap of
50 USD: the two earlier connections of the client (30 USD) disconnected in FORUM's settings, `transitsieve forum
sign-in forum`, the owner set 50 USD on the consent page and approved it. FORUM counts a client's connections
together per UTC day, so the day's 29.79 USD already booked stay counted. The cap books each arm C run at its budget
(5 USD) and each arm B call at its worst case, not at what they cost; it limits the pace, not the comparison's cost.

## Batch p2-5, continued

FORUM at phi-spaces `7af53a7` (deviations 1 and 3), transitsieve at `5a1a3b9`.

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 09:00–09:02 | Arm B resumed from its plan after the new connection; 9 calls in all, 1.6988 USD | `Ranking` `B/kepler-5/p2-5/0f5b80c54dd3`; `cache/logs/rank-b-p2-5.log` |
| 2026-12-18 09:02–09:05 | Arm C; the table accepted version 4 in round 1 (Gemini and Claude approve, GPT rejects); 368,078 tokens, 1.4516 USD. The check failed on one value ("KNLPJ-1: 2.7 σ is not in its dossier", a comparison of two signals, see the room notes): **fallback** to arm B's order | `JournalStep` `p2-5/*`, `Ranking` `C/p2-5` (`"fallback": true`); `cache/logs/batch-p2-5.log`; room record `phase2/p2-5/record/` |

## Deviation 4: the check holds a sentence to the members of its heading or list item (from p2-5 on, p2-5 revised)

Decided by the owner on 2026-12-18 ("ja. nach b ändern"), after the check of p2-5 failed on a correct comparison of
two signals; implemented in transitsieve `fcaa1d8` (09:09 UTC, before arm C of p2-6 started). Before: a cited value
had to be in the dossier of a member the sentence names, or of the one member of the heading it stands under; a
heading with several members held its sentences to none, a list item to nothing. Now: the members the sentence names,
those of its heading (one or several) and those of the top-level list item it belongs to (its first line and the
lines indented below it). A value that is in none of these dossiers still fails the check; a heading with several
members, unchecked before, is now checked. No label of a Phase 2 batch was read for this.

The changed check on the five reports so far (`cache/batches/<batch>/report.md`, p2-1 `report-dev2.md`): p2-1 to p2-4
pass with the same order as before; p2-5 passes. `transitsieve batch revise --rule dev4 --config
config/batch-p2-5.toml`: `BatchRevision` `p2-5/dev4`, `Ranking` `C/p2-5/dev4` (`"revises": "C/p2-5"`), the report in
the project folder beside the fallback file; nothing accepted anew in FORUM (the table had accepted version 4).
`transitsieve batch replay` of p2-1 to p2-5: all rebuilt (p2-1 with dev2, p2-5 with dev4). Budget after p2-5: 19.8347 of 64.266 USD.

## Batch p2-6

FORUM at phi-spaces `7af53a7` (deviations 1 and 3), transitsieve at `fcaa1d8` (deviation 4). Chain `cache/logs/batches-p2-5-6.log`.

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 09:05–09:10 | Dossiers; 140 dossiers, none failed, 293 s | sealed `Pseudonym` `p2-6/*`; `Dossier`, `PoolScore` `kepler-5/p2-6/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-6.log` |
| 2026-12-18 09:10 | Arm A; 140 candidates | `Ranking` `A/kepler-5/p2-6/0f5b80c54dd3` |
| 2026-12-18 09:10–09:12 | Arm B; 8 calls, 1.6628 USD | `ArmBPlan` `B/b-p2-6` …, `Ranking` `B/kepler-5/p2-6/0f5b80c54dd3`; `cache/logs/rank-b-p2-6.log` |
| 2026-12-18 09:12–09:18 | Arm C; **the table accepted version 9 in round 3** (Claude and Gemini approve, GPT rejects; a majority under deviation 3, none under the old rule); the check passed; 470,962 tokens, 2.1781 USD. Budget after the batch: 23.6756 of 64.266 USD | `JournalStep` `p2-6/*`, `Ranking` `C/p2-6` (`"which": "accepted"`); `cache/logs/batch-p2-6.log`; room record `phase2/p2-6/record/` |

2026-12-18 09:30 UTC: at the owner's request ("erhöhe das auf 100 und mache die batches fertig") the transitsieve
connection to FORUM was made anew with a daily cap of 100 USD, as at 09:00 (the 50 USD connection disconnected,
`transitsieve forum sign-in forum`, the owner set 100 USD on the consent page and approved it).

## Batch p2-7

FORUM at phi-spaces `7af53a7`, transitsieve at `fcaa1d8`. Chain `cache/logs/batches-p2-7-8.log`.

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 09:30–09:35 | Dossiers; 143 dossiers, none failed, 236 s | sealed `Pseudonym` `p2-7/*`; `Dossier`, `PoolScore` `kepler-5/p2-7/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-7.log` |
| 2026-12-18 09:35 | Arm A; 143 candidates | `Ranking` `A/kepler-5/p2-7/0f5b80c54dd3` |
| 2026-12-18 09:35–09:37 | Arm B; 9 calls, 1.7084 USD | `ArmBPlan` `B/b-p2-7` …, `Ranking` `B/kepler-5/p2-7/0f5b80c54dd3`; `cache/logs/rank-b-p2-7.log` |
| 2026-12-18 09:37–09:44 | Arm C; no majority (version 10: Gemini approves, Claude and GPT reject); version 10 checked under deviation 2: **passed**, accepted in the owner's name; 551,980 tokens, 2.5568 USD. Budget after the batch: 27.9407 of 64.266 USD | `JournalStep` `p2-7/*`, `Ranking` `C/p2-7`; `cache/logs/batch-p2-7.log`; room record `phase2/p2-7/record/` |
