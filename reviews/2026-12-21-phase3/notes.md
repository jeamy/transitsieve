# Review before freeze, Phase 3: first run (2026-12-21)

- Room `transitsieve-review-phase3` on FORUM, task `review-phase3` (`bmxwsi4uo2ac86afa`), run `rmxwsikc7cfb3f8cc`,
  at commit `36dc9a2940ba3ffd8a59dc14284bdf92688ef491` (444 files from GitHub `jeamy/transitsieve`).
- Room and defaults through transitsieve's MCP client: models google/gemini-4-neon, openai/gpt-6.2-sol,
  anthropic/claude-opus-5-5; both tables, 2 rounds; 1M tokens (the operator's ceiling, a 2M budget was refused);
  15 USD. The task was created on the page (a GitHub source can only be chosen there): brief, criteria and outline as
  in `brief.md` at that commit. The page takes a brief of at most 8,000 characters and a full commit SHA.

## How the first run ended

The run ended at its token budget (967k of 1M tokens, 4.15 USD) without an accepted version and without a comparison.
Table A wrote all twelve sections (version 16); table B wrote ten of twelve (version 9), its "Batches and arms",
"Blinding", "Non-blocking findings" and "Verdict" only as placeholders.

- **Table A's verdict: REQUIRED CHANGES**, every item "to the review record": open evidence it did not finish
  (the config comparisons, the Kepler path, the matcher and eligibility helpers, the opening's ledger, the batches'
  bounds, the decision against the power script, the import paths, the preregistration's numbers). It names no code
  defect; its own digest section (`script:sd8908bb0`) found all five digests equal and asks that the first item be
  dropped.
- **Table B** recomputed the five digests (`script:s171a9350`, all equal), compared kepler-5 and tess-0 key by key
  (only the mission adapters differ) and found **no blocking finding** in the groups it finished; non-blocking:
  N1 (the confirmed/TOI shortfall only on stdout), N2 (reserve TICs public), N3 (the four-sector rule at the draw, not
  in the transform), N-W1 (a dip without a measurable centroid counts as reproduced on target), N-W2 (a rerun of the
  withheld test on the same rankings), N-W3 (a further reason for "fit singular"), N-W4 (a fit on its bounds).

Two of table A's open checks were looked at by the owner's side on 2026-12-21:

1. **The evaluation field's draw before the preregistration** (A, "The evaluation field", open check 2): true,
   `fetch tess-field` did not itself check the record. Fixed: `archive/tess_field.py` `preregistered` refuses a
   configuration with `withhold_last` unless `--preregistration` names a file whose SHA-256 the record
   `Preregistration phase3` holds and which names the configuration's SHA-256; development samples are not held to
   it (`tests/test_tess_field.py`).
2. **A withheld or foreign sector reaching injection or search** (open check 1): does not occur. The withheld test
   keys its files `tess/withheld/<tic>/…` (`phase3/withheld.py`, `tess.key("withheld", …)`), and `files_of` takes only
   `tess/lc/<tic>/` for `tess` (`analysis/read.py`); the evaluation field excludes every development, short-transit
   and fixture star, so no other sample's files exist for its TICs. A test holds the key separation
   (`tests/test_tess_field.py`).

The preregistration now states N-W1 and N-W3 as the code applies them, and the order names `--preregistration`.

## Follow-ups F1 and F2 (2026-12-21, at `4c50eb3dd74d`)

Each a task of its own in the same room, table B only (all models at one table), 2 rounds, 1M tokens, 15 USD cap.

- **F1** (`review-phase3-f1`, run `rmxwt9j0rcf469fee`, 997k tokens, 4.80 USD; `f1/result.md`, version 23):
  **ASSENT** for groups 1, 2 and 7 (science path, evaluator and sealed opening, blinding) for tess-0 and tess-4. Its
  limits: GPU parity rests on source inspection plus the owner's measurements; the import-graph test was read, not run.
- **F2** (`review-phase3-f2`, run `rmxwtl53b6629caaf`, 954k tokens, 3.96 USD; `f2/result.md`, version 17):
  **ASSENT** for groups 3, 5 and 6; its section on group 4 concludes ASSENT under serial execution within a method
  (N-B1), but its Verdict, written before that section, still lists group 4 as unverified; group 8 left four numbers
  and the four new draft statements open. No code defect.
- The draft now states that a method's arm B evaluation runs run one at a time (N-B1). F3 closes the rest and gives
  the overall verdict (`brief-f3.md`).

## Follow-up F3 and the verdict (2026-12-21, at `70f311a6005f`)

- F3 (`review-phase3-f3`, table B only, 2 rounds, 15 USD cap). Its first start (run `rmxwtxoyqdaea1ed8`) ended at the
  roll call: google/gemini-4-neon answered 402, "prepayment credits are depleted" (0.003 USD). Restarted as run
  `rmxwtzsi53c41f88d` with the same Gemini model through OpenRouter (`openrouter/~google/gemini-neon-latest`),
  openai/gpt-6.2-sol and anthropic/claude-opus-5-5: 489k tokens, 2.38 USD, version 14 **accepted** (`f3/result.md`).
- Its verdict is REQUIRED CHANGES with one item only: record `git diff --name-status 4c50eb3dd74d..70f311a6005f` and
  the draft's diff over that range, because the room reads a snapshot without history. The verdict fixes the outcome:
  if the first lists only the draft and paths under `reviews/`, and the second only the serial-execution edit,
  **ASSENT naming `70f311a6005f` without re-reviewing anything else**. Everything else it checked passes (group 4 as
  F2's section concluded, the four numbers of group 8, the four new draft statements); no change to code,
  configuration or draft wording.
- Run on the owner's checkout on 2026-12-21:

```
$ git diff --name-status 4c50eb3dd74d..70f311a6005f
M	preregistrations/phase3/2026-12-20.md
A	reviews/2026-12-21-phase3/brief-f3.md
A	reviews/2026-12-21-phase3/f1/result.md
A	reviews/2026-12-21-phase3/f2/result.md
M	reviews/2026-12-21-phase3/notes.md

$ git diff 4c50eb3dd74d..70f311a6005f -- preregistrations/phase3/2026-12-20.md
@@ -142,7 +142,9 @@
-  `config/prices-arm-b.toml`. Measured on the development batches: 1.66–1.71 USD a batch.
+  `config/prices-arm-b.toml`. Measured on the development batches: 1.66–1.71 USD a batch. A method's evaluation
+  runs of arm B run one at a time: the 40 USD check counts what is booked and the starting run's remaining cap, not
+  the allowance of another run in flight (review F2, N-B1).
```

  Both conditions hold. By the verdict's own condition the review ends in **ASSENT for `70f311a6005f`**
  (`70f311a6005f574f598f1e48c1f630f3eebc9fcf`) for tess-0 and tess-4: F1 for groups 1, 2, 7, F2 for 3, 5, 6, F3 for 4
  and 8. The build that runs must equal it (`build_differs`: no later change to `src/transitsieve`, `uv.lock`,
  `pyproject.toml`, `scripts/build-cuda.sh`).

## Cost and records

Run 1 4.15 USD, F1 4.80, F2 3.96, F3 0.003 + 2.38: **15.29 USD**. Each directory holds the table documents as
`forum_result` returned them and `discussion.json`, the messages and decisions as `forum_discussion` returned them.
The objections, ballots, every version and the scripts are in the room on FORUM; the full page export
(`scripts/forum-review-record.py`) needs a download from the signed-in page.

The non-blocking findings stay open as the results list them (run 1 table B N1–N3, N-W1–N-W4; F1: FMA contraction
in `bls.cu`, `rglob` in the import-graph test, the notes path, the Kepler digest's place; F2: N-C1, N-B1 (now in the
draft), N-D1–N-D3; F3-N1, F2's stale group-4 line). F3 also asks that the confirmed and TOI shortfall be confirmed
after the draw from the draw's report.

## Follow-up F4: deviation 2 (2026-12-22, at `fdf5d742b3aa`)

- Task `review-phase3-f4`, run `rmxy8aqv6d0bcfdf8`, table B only, Gemini through OpenRouter; 722k tokens, 3.93 USD,
  version 20 **accepted**: **ASSENT** for tess-0 and tess-4 with seven and six evaluation batches (`f4/result.md`).
- Non-blocking: `phase3/budget.py` `PATTERN` still admits `e7`/`e8` names that cannot be drawn (left until after the
  evaluation). Taken: the power table's command and the deletion of the rehearsal copy are in `deviations.md`; if the
  replacement rule applies, the report states "no decision, arm A kept".
- Reviews in all: 19.23 USD.
