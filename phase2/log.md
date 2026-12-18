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

## Batch p2-8

FORUM at phi-spaces `7af53a7`, transitsieve at `fcaa1d8`. Chain `cache/logs/batches-p2-7-8.log`.

| UTC | Step | Record |
|---|---|---|
| 2026-12-18 09:44–09:47 | Dossiers; 141 dossiers, none failed, 210 s | sealed `Pseudonym` `p2-8/*`; `Dossier`, `PoolScore` `kepler-5/p2-8/0f5b80c54dd3/*`; `cache/logs/dossiers-p2-8.log` |
| 2026-12-18 09:47 | Arm A; 141 candidates | `Ranking` `A/kepler-5/p2-8/0f5b80c54dd3` |
| 2026-12-18 09:47–09:49 | Arm B; 9 calls, 1.6903 USD | `ArmBPlan` `B/b-p2-8` …, `Ranking` `B/kepler-5/p2-8/0f5b80c54dd3`; `cache/logs/rank-b-p2-8.log` |
| 2026-12-18 09:49–09:57 | Arm C; **the table accepted version 10 in round 3** (Claude and Gemini approve, GPT rejects); the check passed; 769,648 tokens, 3.2819 USD | `JournalStep` `p2-8/*`, `Ranking` `C/p2-8` (`"which": "accepted"`); `cache/logs/batch-p2-8.log`; room record `phase2/p2-8/record/` |

## All eight batches frozen (2026-12-18 09:58 UTC)

Every batch of all three arms has its `Ranking` record; no label of a Phase 2 batch has been read. `transitsieve batch
replay` rebuilt arm C's ranking of all eight batches from what they froze (p2-1 with its deviation 2 revision, p2-5 with
its deviation 4 revision). The rankings the comparison reads:

| Batch | Arm A `Ranking` digest | Arm B `Ranking` digest | Arm C: the record used, its digest |
|---|---|---|---|
| p2-1 | `b68da02482f2582db0cdea7a6629d8ddadca24077d014a0f14363f3d8097c6af` | `09999eefb42afd3aca6e3710afa2410a7f80fd089b27b7df4cc52ff4a8358fba` | `C/p2-1/dev2` `2c100df135e005b518a6310ed8d16d92f8db5904fa42e8ab369a5b76c2bea6e9` |
| p2-2 | `dfcb253a720421d75a1a8bf13280b54d88f0f8337b3634e889bdf5a68ed025f4` | `00c98e8f382affe610bb0652134b717a79e3f7d576ae203856a1ad74d83118c2` | `C/p2-2` `1e72300cc97994c174541357d41723e939a890a6684fbd4df5e6ec55e2dfbcf2` |
| p2-3 | `fdf06e4efdbe2f41485e8ebe31863ae95a73ab7c8a1b6137683a4e30f11845f7` | `aca9e09b407c4a825ef964331efe67f32d3d32908e4696818304e2031a00563e` | `C/p2-3` `f63fb01755b921e125623cb66f38d7595363ce2c095fab06f7d1be2f11cc6bf4` |
| p2-4 | `6c8fc76ec97053af4f71373e0eecc37c46cea5562cae6db86d39d747b3f4cefa` | `7ec5d79a0c8ebc0f5e805c9cc572a551957796be2b43a74fdcfc74cff0ffea4a` | `C/p2-4` `8d6f530ca360bace00873ef0e1ba5f413cd4a6931b2114684ab4dbfc92c4edf3` |
| p2-5 | `22cb5040fd657693dd4048a761ac707f5559af1744596b2aee65db51ef6c0b1e` | `b230d6d7dfec8094bc8102c34312109ad7133e532b754f59e3c40c9e8dcb39aa` | `C/p2-5/dev4` `861d6eaa86e71b9c8c217cc908df20b64e2cac1edf05cb8a3554be5580c9d63c` |
| p2-6 | `c2deba80e5d2d8f8efed4e7eef52ea5f729edfa414ed681f7658a0ddb5ae1538` | `3590a2e48aafae30ffde8d18c16c4e598fadf9d9cb17d6cfe1de7a487b324153` | `C/p2-6` `9883a942d3df61511c5c1366935ac47e2e9b47cb261643197c21e06d1809bd81` |
| p2-7 | `e793e87dcccc66369afa24af77f21954a44edf795b2719f2a9c8c1e526327a64` | `4167c405e192c0ec8ded049f9866d4441e89dd63c57f25dc8e6cc2fc0bd733ed` | `C/p2-7` `14398718166cf211666d96e2cfd66fdabb5351de06cacafef67cda819ace481d` |
| p2-8 | `f55a5b22a8b7407065549a9e18108f0d116465fcf515d7401c6c1e7b65c194b8` | `28712153ae0a865511754a515b4a4c01a4aa31f85ee1f254cc05d2f8a756d6ca` | `C/p2-8` `1bf9f82a9c04ea486744a3069e0094282213c0e900fcf4be0e786b784bd85160` |

Spent, `transitsieve phase2 budget`: 32.913 of 64.266 USD (arm B 13.4796, arm C 19.4334), no redraw. Arm C's tables
over the eight batches: no majority and the newest version used under deviation 2 in p2-1 to p2-4 and p2-7; accepted
by the table in p2-5 (round 1), p2-6 and p2-8 (round 3, under deviation 3); every report used passed the check
(p2-5 after deviation 4); no batch fell back to arm B's order.

## The evaluation (labels opened)

Before the opening: the evaluation code `src/transitsieve/phase2/evaluate.py` (`transitsieve phase2 evaluate`) was
written and committed (baf0709, then `a56a9e8`: every check that needs no label before the opening), with its tests on
made-up data. Its preflight (no label read) ran on the real records at 11:21 UTC: all 24 rankings present,
each batch's arm C ranking rebuilt by replay, every signal of every batch resolves through its batch's pseudonyms to a
`Signal` record of kepler-5, every star of the sealed split, the sealed evaluation (evaluator `3b2e054370fe`) present.
Signals per batch: 142, 140, 141, 140, 142, 140, 143, 141.

Policy: the labels are opened once (`Phase2Opening` `phase2` in the sealed ledger, with the 24 ranking digests and
the commit, written before any label is read). A run again with the same rankings at a later commit is allowed for
reproducibility and writes `Phase2Result phase2/<commit>`; with other rankings it is refused.

Reading for the paper: under the rules as preregistered, before deviations 1 to 4, every batch's arm C would have
fallen back to arm B's order (p2-1 to p2-4 and p2-7 without a majority; p2-6 and p2-8 with a majority only under
deviation 3; p2-5 failing the earlier check), so "C against B as preregistered" is C = B, a null by construction. The
four deviations were decided after arm C's outcomes were seen, never a label; the result with them is reported beside
that.

2026-12-18 11:22 UTC: `transitsieve phase2 evaluate` at `e63ca52` (`cache/logs/phase2-evaluate.log`).
`Phase2Opening` `phase2` written 11:22:14 UTC; `Phase2Result` `phase2/e63ca52e2cf6`, the whole record (aggregates
only) in `phase2/result/phase2-result.json`. Untracked files beside the build, imported by nothing tracked, named with
their digests in the result: `src/transitsieve/analysis/{prepared,profile,trace}.py`.

1,129 signals, 228 reference positives (per batch 33, 38, 24, 25, 24, 26, 23, 35), of them 152 INJ1; 296 unclassified
signals on KOI-free field stars (left out of the decision).

| Reference positives in the top 20 (eight batches) | A | B | C |
|---|---|---|---|
| all positives | 70 | 90 | 100 |
| INJ1 only | 34 | 46 | 49 |

| Test | b | c | net gain | d by batch | McNemar p | permutation p | gates | passed |
|---|---|---|---|---|---|---|---|---|
| **B against A** | 31 | 11 | **20** | 2, 5, 0, 2, 3, 1, 3, 4 | 0.0014 | 0.0078 | all four | **yes** |
| **C against B** | 34 | 24 | 10 | 1, 0, 5, 1, 0, 1, 1, 1 | 0.1185 | 0.0156 | McNemar fails | **no** |
| C against A (diagnostic) | 43 | 13 | 30 | 3, 5, 5, 3, 3, 2, 4, 5 | < 0.0001 | 0.0039 | all four | yes |

**Outcome by the preregistered sequence: adopt B.** B passes all four gates against A; C, tested against B because B
passed, does not pass (McNemar p = 0.12 ≥ 0.05; the other three gates hold), which the preregistration reports as no
measured difference.

Beside the decision:
- INJ1 only: B against A passes (net 12, p 0.011 and 0.016); C against B does not (net 3).
- The unclassified signals counted as positives (the upper bound): B against A does not pass (net 7 < 8, McNemar p
  0.21): arm A places 13 of them in its top 20, B and C none. C against A passes (net 17); C against B as above.
- As preregistered, without deviations 1 to 4, arm C is arm B's order in every batch: C against B is no difference by
  construction.

## The Zenodo bundle (2026-12-18)

`docs/zenodo-phase2-0.1.0/`: the paper (LaTeX and PDF), three figures, `phase2_run_summary.json` (every value of the
paper's tables and figures, with the SHA-256 of the script that wrote it) and `zenodo_description.txt`. Written by
`scripts/zenodo-phase2.py` from the record store `cache/records` (aggregates and costs only, no sealed record, no
pseudonym). Before the commit the paper was checked line by line against this log, the preregistration, the result
record and the code; its corrections are in the committed text.

2026-12-18, later: the English paper revised (every step explained, a glossary, a diagram of the design, an example
plot sheet, a timeline) and its figures drawn anew by `scripts/zenodo-phase2.py`, three of them new: what fills each
arm's top-20 lists, the net gain under the three ways of counting, and the preregistered power analysis (from
`cache/logs/power-phase2-2000.json`); `phase2_run_summary.json` holds their values. A correction against the first
version of the paper: arm B's model sees the plot sheets only, not the dossier texts (`config/arm-b-p2.toml` has no
`dossier_text`). No sheet of a Phase 2 batch is published. The README states the results of Phases 1 and 2.

The revised paper first showed the plot sheet and the measurements of arm B's high anchor as its example. The owner
had them taken out the same day, so that the anchor can be used again in Phase 3, and had the history of the
repository rewritten so that no commit holds them: the three commits of the revision (`ebfa8aa`, `ea5b5eb`,
`dd96ad4`) are one commit now, and the branch was pushed anew. The example is the plot sheet and the measurements of
VMWBC-2 instead (`example_plot_sheet.jpg`, a copy of
`cache/dossiers/kepler-5/anchors-k5b/0f5b80c54dd3/VMWBC-2.jpg`): 15.194 d, 311 ± 15 ppm, on a star of the 40-star
development sample that is neither anchor's star and is in no Phase 1 group and no Phase 2 batch.

The German translation in `de/` was removed the same day on the owner's word; it had not followed the revision.

2026-12-18, the paper revised after a review of the text (the owner's `docs/review-phase2-paper-20261218.md`, kept
local). Every finding was checked against the code and the records before it was taken over. What changed, nothing
of it a result:

- **What a reference positive is.** On a star of the confirmed stratum the evaluator takes every KOI, whatever its
  disposition, and the star's eclipsing-binary entry (`evaluate/references.py`); the criterion is the host's. The
  paper says so in the abstract, the measure, the limitations and the glossary. A breakdown of the 76 catalogue
  positives by disposition is not in the published aggregates and was not made: it would read the sealed labels again.
- **Arm C is marked "C (amended)"** in tables and figures. The statement about the signed rules is limited to the
  recorded reports and ballots (the original software was not run again). The two groups of four under deviation 3
  followed one another in time and were not randomised.
- **No pass is not equality.** "No measured difference" is the preregistration's phrase; the paper reads it as
  "the criterion for superiority was not met; equivalence was not tested". The two tests use the same rankings and
  are not independent confirmations; their null assumptions are named.
- **Power.** At a loss of 5 % the grid points are 11.8 (70.6 %) and 19.3 (95.8 %); a straight line gives 80 % at
  14.6, about 75 % at 13 (the preregistration read "about 13"). No power is stated for C against B.
- **Blinding and evaluation.** "No direct identifier" instead of "nothing that could identify"; the injection
  parameters are public. The evaluator bound the analysis to one set of 24 rankings and evaluates the same set again
  (`claim` in `phase2/evaluate.py`); only arm C's eight rankings are rebuilt by replay.
- **Corrections.** The table of p2-1 started at 22:40 UTC (21:46 was the end of the rooms' setup). The strata shares
  are of 5,000 stars with a reserve of 502. A strict match also needs periods within 2 % and is one to one. The 152
  strict INJ1 matches of the batches and the 152 eligible trains recovered in Phase 1 are different counts. The check
  of a report is formal. The reconciliation of the costs with the provider's billing is open.
- **New, exploratory, not preregistered:** `unclassified_bound` in `phase2_run_summary.json`, from the result's
  counts alone. Arm A's 13 unclassified top-20 signals lie in the batches as 2, 3, 0, 0, 2, 0, 5, 1; over all 432
  ways of calling some of them real, B against A passes with up to six always, with seven in 63 of 66 ways, with
  eight or more never.
- **Form.** A new title ("AI-Assisted Ranking of Kepler Transit Signals at a Fixed Review Budget"), "panel" for
  FORUM's table of three models, references, larger type in the figures, the costs stacked, the fold panels of the
  example sheet enlarged (`example_plot_sheet_folds.jpg`, a crop of the sheet). 14 pages.

The same day, a second analysis of the text (the owner's `docs/analyse-phase2-paper-20261218.md`, kept local),
checked the same way. Beyond what the review had found: deviation 4 is described as the code was (before it, a
sentence was held to the signals it names and to the one signal of its heading; a heading with several signals and
a list item held it to none); why every objecting model becomes an author under deviation 3 (three sections, three
models, a section is revised by a model that did not object to it); with 58 discordant positives the McNemar gate
alone needs a net gain of 14, and the power figure no longer marks C against B; arm B's mean cost is 1.68 USD a
batch (13.4796 / 8), not 1.69; the search's aliases are at a third, a half, twice and three times a period, the
evaluator's at a half and twice; the glossary's terms end with a period, floats come after their first mention,
link targets are the tops of figures.

## The catalogue positives by disposition (2026-12-18, after the evaluation, exploratory)

Decided by the owner on 2026-12-18 ("ja, mach das"), after both readings of the paper named the definition of a
catalogue positive as its first open point: the criterion is the host's, so the 76 catalogue positives need not be
confirmed planets. The sealed ledger was read once more for this, by `scripts/phase2-catalogue-breakdown.py`
(`uv run python scripts/phase2-catalogue-breakdown.py`, log `cache/logs/phase2-catalogue-breakdown.log`): the
evaluation rows' train names, the strata and the batches' pseudonyms, only for the 24 rankings of `Phase2Opening`
(the script refuses others). It is not part of the preregistration, changes no count of the result and writes sums
over the eight batches only, in `phase2/result/phase2-catalogue-breakdown.json`.

| | Confirmed | Candidate | False positive | Eclipsing-binary entry | Total |
|---|---|---|---|---|---|
| Catalogue positives in the batches | 71 | 5 | 0 | 0 | 76 |
| In arm A's top-20 lists | 36 | 0 | 0 | 0 | 36 |
| In arm B's top-20 lists | 44 | 0 | 0 | 0 | 44 |
| In arm C's top-20 lists (amended) | 50 | 1 | 0 | 0 | 51 |

The totals agree with the result (76; 36, 44, 51). The disposition is the KOI table's as downloaded for the sample.
The paper states it in the abstract, the secondary analyses, the limitations and the glossary.

2026-12-18, the review's second reading (at `8e6b23c`) taken over: the example sheet is shown once, as the models
received it (the repeated bottom row was not larger than the original and is gone, `example_plot_sheet_folds.jpg`
removed); unclassified signals keep their ranks and occupy review slots (not "left out of the decision"); the power
simulation's batches hold at least 146 signals; the fixed sequence spares the correction only for valid single tests
of procedures fixed in advance, which the amended arm C is not; arm C against B estimates the whole reranking
procedure and cannot isolate deliberation from further measurements and calls; "signals that match the study's
reference events" instead of "of known transit origin"; a shorter abstract; acceptance needs a qualifying majority
under FORUM's authorship rule. The breakdown by disposition is also in the bundle as
`phase2_catalogue_breakdown.json`, a copy of the file in `phase2/result/`.

2026-12-18, the paper's references checked against outside records (publishers' and repositories' pages, Crossref,
the Kepler document itself): all 13 entries agree in authors, year, title, journal, volume and first page. Added:
the DOIs of the nine journal articles, the address of KSCI-19110-001, the page range 3–18 of Maurer et al. KSCI-19110-001
names the injections Group 1 (on-target planets), Group 2 (off-target) and Group 3 (eclipsing binaries); INJ1 to
INJ3 are the archive's names for them.

2026-12-18, a correction of method in the paper: the BLS spectra of the sealed split were computed by transitsieve's
own CUDA backend (`analyse --backend cuda`, Phase 1 preregistration, "The analysis of the sealed split"), not by
Astropy's `BoxLeastSquares`, which was the CPU reference (identical records on the threshold split and the
development panel). The paper's section on the search said Astropy; it now says both. Also: the eclipsing-binary
catalogue's revision (8 August 2019, the header of the downloaded file), the KOI table and its disposition field,
the injection depth as the model's depth, two further references (Fagerland et al. 2013 for the exact conditional
McNemar test, Hemerik and Goeman 2018 for sign-flip tests; both checked against the publishers' records), and the
last page's columns balanced.

- 2026-12-18, paper, two cosmetic points: the second NASA page of reference 10 carries its official title
  ("Simulated data for completeness and reliability"); the last page's columns are balanced by a manual break
  in the glossary (before "Evaluator"), `flushend` removed because it did not balance the `description` list.

- 2026-12-18, paper, references (16 now): Clopper & Pearson with the publisher's DOI (10.1093/biomet/26.4.404,
  checked at Crossref); Hemerik & Goeman 2018 removed, because it treats randomly drawn permutations while the
  sign-flip test here enumerates all 256 patterns (now said in the text, Fisher 1935 remains); added Mathur et
  al. 2017 (the DR25 stellar table `Q1_Q17_DR25_KS` the sample is drawn from, DOI checked at Crossref) and
  Coughlin 2017, KSCI-19114-002 (the off-target and EB injection groups, inversion and scrambling; title and
  sections 2.2 to 2.4 read in the PDF). Order of first citation checked by script; the column break of the last
  page moved to before "Dossier".

- 2026-12-18, paper, a complete check against the records (method and sample configuration, run log, both
  preregistrations, `phase2_run_summary.json`, the catalogue breakdown, the Phase 1 result, the commits and
  digests it names; every table, sum, share, p-value and figure label recomputed; all 14 pages read as rendered;
  spelling). No wrong number or statement found. Five wordings made exact: the CPU reference ran on "a set of
  development stars" (the paper keeps "panel" for FORUM's table); "The result of the search is a spectrum"; the
  605 other signals "count as" not positive (not all of them carry a label); a panel's cost varied "by more than
  a factor of two (1.45 to 3.28 USD)"; two cross-references point to their subsections (3.6 power analysis, 3.1
  preregistration) instead of section 3. Not checked: whether the GitHub addresses are publicly reachable.

- 2026-12-18, paper, the reason given for deviation 3 made exact (found while the room replays for the website were
  written against the exports). The paper said a model that objects to a section "is thus given another to revise".
  FORUM gives a section with objections to a model that did not object to it unless every model at the table did,
  and in the eight rooms 22 of 44 revisions were written by a model that had itself objected to that section, each
  time because all three had (counted from `talkB.objections` and `planB.versions` of the eight exports; one
  further case mixes two rounds). New wording: each section with objections is revised by one model (one that did
  not object to it, unless all three did), so that between two ballots several models revise a section each. The
  consequence stated (all approvers in the closing ballot were authors, p2-1 and p2-4) is unchanged; no number
  changed; 14 pages. The GitHub addresses named in the paper answer publicly (checked the same day).

- 2026-12-18, paper, a paragraph "Website" under Code and Data Availability: transitsieve.eibrain.org explains every
  step in detail and shows the FORUM rooms as replays (the owner's request). The same link in the README and in
  the Zenodo description. 14 pages, nothing else changed.

- 2026-12-18, the review before the freeze read again against its two exports (while its replays were written).
  - Times: 19:13:39 UTC is when the room was set up, the first task was created at 19:43:11, and 20:42:04 is the
    end of the second run, whose verdict was REQUIRED CHANGES with one item and a fixed closing condition. It
    became the ASSENT for `617a5d352f5b` by the owner's diff the same evening (`followup/notes.md`; no time
    recorded), before the signature at 21:07. The paper's timeline said "assent at 20:42"; it now says the second
    run ends at 20:42 with a conditional verdict, which becomes an assent. 14 pages, no number changed.
  - **Two findings of table A's unfinished draft (first run, one model's text, never voted on) were not taken
    up**, neither in the follow-up nor in the notes, and stand in the signed preregistration and the code:
    (D1) `phase2/decide.py` `outcome` raises when B passed and C was stopped at the cap, and the text names no
    outcome for that case; (P1) "What does not happen" says a failed batch is redrawn into the spare, while
    DECISION 5 says the replacement comes from the reserve split and `p2-spare` is not used (the same wording in
    `phase2/draw.py`). Neither case occurred in the run: arm C ended at 32.91 of 64.27 USD and no batch was
    redrawn. The draft's third point is R-B1, which was done. The website's page on the review says this; the
    paper names both under Limitations ("Two gaps in the signed text", the owner's word of 2026-12-18: mention it
    where it makes sense); the hand-set column break of the glossary removed, 14 pages.
  - `reviews/2026-12-17-phase2/record/README.md` and `transcript.md` label the first run's models with the second
    run's aliases (the export of a room with two runs holds only the last run's roll call): in the first run M2
    was Gemini and M3 GPT. Not corrected in the record; noted here.

- 2026-12-18, Zenodo: draft record 25394611 with the eleven files of `docs/zenodo-phase2-0.1.0/` (paper PDF and
  LaTeX, the six figures, the example sheet, both JSON files; the description from `zenodo_description.txt`),
  resource type preprint, CC BY 4.0, version 0.1.0, related works the repository and the website. DOI reserved:
  10.5281/zenodo.25394611, now on the paper's title page and under Code and Data Availability (14 pages). Not yet
  published: publishing fixes the files for good and is the owner's step.
- 2026-12-18, Zenodo record 25394611 published by the owner (https://zenodo.org/records/25394611,
  doi:10.5281/zenodo.25394611); linked from the README, the website's start page and its sources chapter.
