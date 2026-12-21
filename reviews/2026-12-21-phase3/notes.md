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
