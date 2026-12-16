# Notes on the T8 rehearsal on big (batch `rehearsal-1`)

What the generated record does not show by itself. The rehearsal is the one billed run of the implementation plan's
T8 ("Rehearsal on big"): one linked task with the 20 real band sheets in `view` mode, the batch's journal replayed.

## Setup

- Batch file `config/batch-rehearsal-big.toml` (commit 327914d): method kepler-5, the development split's dossiers
  (batch `dev-k5`, template `0f5b80c54dd3`, 3,505 signals, none without an SNR), arm A standing in for arm B
  (`base = "A"`), band ranks 11 to 30 of arm A's order, models `anthropic/claude-opus-5-5`, `google/gemini-4-neon`,
  `openai/gpt-6.2-sol`, table B, one round, a budget of $10.
- The band's `band.md` was 21,965 bytes and 705 lines; `band_problems` found nothing. No sealed or reserve data was
  in the room: only development-split dossiers under their pseudonyms.
- Room `transitsieve-t8-rehearsal-1` on codeforum (plain, not encrypted), linked to `jeamy/transitsieve-t8-rehearsal-1/input`
  (read) and `…/output` (project). transitsieve signed in to FORUM (daily cap $10) and to FILES over OAuth with
  dynamic registration and a loopback redirect; both went through Cloudflare.

## What happened

1. The orchestrator ran freeze, files (22 files written to FILES and read back), task, copy (checked against the
   manifest), pictures (20 sheets, checked by hash) without a fault.
2. `forum_run_start` was refused: "runs through a connection are paid by your own model access". An administrator
   has no own model access in FORUM (the settings show them the installation's providers), so no administrator
   could start a run over MCP. The run was started on the room's page with the batch's settings (the same three
   models, table B, one round, $10); the orchestrator's resume reconciled its uncertain start step with that run by
   its start time (`"reconciled": true` in `journal.jsonl`). Fixed in phi-spaces 5377cf5 (an administrator's run
   over MCP takes the installation's models), on big since 2026-12-16 15:48 UTC.
3. Linking the room: the FILES consent page asked for read on the input folder besides read on the workspace root;
   FILES refuses read below an unrestricted root, so the consent failed, and with the input folder unticked it granted
   only the output folder (the root's read was not ticked) while saying "granted". Read on the workspace root was then
   granted by hand on the FILES page. Fixed in the same commit, on big since 15:49 UTC.
4. The run: 25 work items, 526,432 tokens, $2.19. Every model asked for sheets (`views` in `export.json`): all 20
   were looked at, by M1 in two items, by M2 and M3 in parts.
5. Ballots: version 4 was rejected by all three; version 7 by M2 (Opus) and M1 (GPT), approved by M3 (Gemini, whose
   ballot did not count: its words for criterion 4 are not in the document). The reasons for rejecting version 7:
   the Open decisions cite depths read from the sheets that no dossier shows (about 35,000 ppm for PNTBP-1, 4,000 to
   6,000 ppm for FXLLX-1), one item names the sheet instead of the dossier as the source of a count, and one next
   observation cannot decide between its alternatives. With one round the table had no round left to revise.
6. No result and no accepted version: `forum_result` gave the newest version (7). The orchestrator treated this as
   arm C's failure, accepted nothing, wrote the fallback export to the output folder and closed with arm A's order
   (`ranking-c.jsonl`, `"fallback": true`). `transitsieve batch replay` rebuilt the same ranking.

`result.md` is version 7 as FORUM exports the newest draft; it was **not accepted**, although the README's verdict
line reads "accepted by ? at ?" (the script's wording for a version nobody accepted).

## Found in transitsieve

The report step read the views only after a checked result, so this batch's journal records `"views": []` for a run
whose models looked at every sheet. Fixed in 327914d (views kept in every outcome, with `newest` naming what FORUM had
instead of a result). The views of this run are in `export.json`.

## What it means for the pilot

- Table B with one round does not reach a result on this task: the drafts are complete after the first round, the
  objections need a second. The pilot's arm C needs `rounds = 2` at least; the cap per batch follows from this run's
  cost ($2.19 for one round).
- The models kept to the format. Version 7 passes every check of `batch/verify.py` (run afterwards on the export:
  ok, 20 signals, no problem), including the cited-values check, although two models rejected it for depths read from
  the sheets ("roughly 35,000 ppm" for PNTBP-1, "roughly 4,000 ppm and 6,000 ppm" for FXLLX-1). The verifier misses
  such values: a gap to close before the pilot (values with a thousands separator, sentences that name the sheet).
  Closed afterwards: the point of a file name (`PNTBP-1.jpg`) had ended the sentence, so the sentence with the value
  named no signal, and a sentence under a signal's heading that did not name the signal again was held to no dossier
  (most of the section Evidence). With both fixed, version 7 fails on exactly the three values the two models named
  (FXLLX-1 4000 and 6000 ppm, PNTBP-1 35000 ppm); versions 3 to 5 also on sheet-read values of GWTHV-1 and WGPFK-1.
  The brief now asks for what is read off a sheet in words, without a number and a unit.
