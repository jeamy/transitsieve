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
