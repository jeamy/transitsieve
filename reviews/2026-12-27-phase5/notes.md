# Review before freeze, Phase 5

Room `transitsieve-phase5-review`, table B, 2 rounds, at most 1M tokens a run; models `openrouter/~google/gemini-neon-latest`,
`openai/gpt-6.2-sol`, `anthropic/claude-opus-5-5`. At most 20 USD for all runs (owner's word, 27 December 2026).

## Run 1, at `1a13e6cfa789`

Task `bmy7rmjiqd839e356`, run `rmy7ropka87552bf3`, 957k tokens, 4.57 USD, version 18 (`run-1/result.md`). Verdict: **REQUIRED
CHANGES**. Cleared: the batch rule, the label gate of `phase5 decide`, guard and claim, the true-signal definition, the test,
the interval, the four conclusions, the gate of the withheld run.

| Item | Done |
|---|---|
| S1 composition printed | `tess_natural.py` `select`: only the pool's counts, exclusions and digest are printed |
| S2, R5-1, R5-2 the public record | `tests/test_phase5_run.py` `test_labels_and_the_public_record` (it stood at the reviewed commit): per star only `tic`, `sectors`, `withheld`, `tasks`; `rules.sectors` is `[1, 26]`. The serializer is `tess_field.py` `sample_record` and `searched`. New: `phase5/withheld.py` refuses a sample with a star without a withheld sector in the range |
| S3 hosts | `select`: `hosts` leaves out `tess.excluded_hosts` (TOI, planets, binaries, ExoMiner++), `host_ok` asks for the parameters; tested in `test_the_selection_on_a_small_sky` |
| S4 reserves, S5 Kepler | `evidence-f1.md`; new rule `kepler_status` for unclassifiable stars |
| S6 order of sectors | `tess_field.py` `capped_sectors`: `tuple(sorted(s)[:max_n])`; tested unsorted, with more than six, in the same test |
| A1 diagnostics | `blinding/run.py` `diagnostics_of` copies six fields of the public `Signal` record, written by `analysis/measure.py`; the analysis cannot import the sealed ledger (`tests/test_import_graph.py`). A missing key raises, an unmeasured value is None. The rule is in the draft |
| A2 truth join | variant in the key; the choice repeated, unchanged (`evidence-f1.md`) |
| A3 ranges and cap | tests for 1, 25, 26, 43, 50, 51; `arms/ledger.py`: every call is booked under its run and read back on a resume; the drift runs rank `p5dev-2` and so count in `phase5/budget.py`; new: the allowance for drift checks still to come |
| A4 owner's discretion | fixed in the draft: another model name or an incomplete batch means no primary result. In code: `arms/b.py` `_ask` stops, `phase5/run.py` `frozen_rankings` refuses |
| E1 direct evaluation | `cli.py` `_evaluate` refuses `tess/phase5` before anything is opened; tested. Not put into `evaluate_tess/`, whose digest `55129b31bbb6` was reviewed in Phase 3 and is frozen here |
| R4-1 searched sectors | `analysis/run.py` `searched_sectors`: files must be exactly the star's searched sectors; tested |
| R4-2 stores | `records/store.py` `put` reads on to the file's end under a lock and refuses another payload; tested with two stores. So a key stands once in the manifest |
| P1 digests | `evidence-f1.md` |
| P2 commands | the draft names the script, the records and the template |
| P3 size, P4 power | `scripts/phase5_size.py`, `scripts/phase5_power.py` with their results. The 8,000 signals include binaries at 1.57 a star, which the review's 7,510 left out. Two power cells changed by 0.01 |
| P5 saturation, P7 drift | fixed in the draft |

Non-blocking items taken: `withhold_last` must be true, the outcomes of the withheld run, its docstring, the scope of recovery.

## F1, at `30135bece0c1`

Task `bmy7tbfya9b7d2ee3`. The first roll call (`rmy7tc1oeca3f784d`) stopped because OpenRouter reported insufficient
credits, costing 0.003052 USD. The same task ran with direct `google/gemini-4-neon` instead; GPT-6.2 Sol and Claude
Opus 5.5 unchanged. Run `rmy7tek6t322de5cc` completed with 952,431 tokens, 4.290339 USD (`f1/result.md`,
`f1/discussion.json`). Total review spend 8.861436 USD. Verdict: **REQUIRED CHANGES**, one blocker, E1.

- The general TESS evaluator now rejects `tess/phase5` before constructing `SealedLedger`, through the CLI and the Python
  command entry point. The dedicated evaluator checks the Phase 5 guard and every drawn batch's frozen rankings, then
  verifies `Phase5Opening` against those rankings and this evaluator's digest before reading any split or label.
  `phase5 decide` no longer replaces the legacy guard or claim at runtime. The matching, rows and calculation are unchanged.
- Direct rejection tested on every split; the dedicated path refuses Phase 3 assent, absent preregistration, missing ranking,
  absent or mismatched opening, and passes the gate with the correct opening. Targeted result: 29 passed.
- Recomputed the evaluator digest (`72d614a9e00f`); the draft now pins this digest. Earlier phase records are untouched.
- The draft clarifies N1–N4 without changing the research design: unplanned drift allowance, answered calls versus estimates,
  public operational tasks versus pseudonymous dossiers, and the development-only saturation figure.

## F2, at `e5c66d171862`

Task `bmy7tu1xtdf76b8f6`, run `rmy7tuphq223aa64f`, same three models as the completed F1. The table accepted in round 1.
206,255 tokens, 0.821394 USD; total review spend 9.682830 USD of the 20 USD allowance.
Verdict: **ASSENT** at `e5c66d171862c0b7bbd3e495dba322751d2c6d9c`; E1 closed (`f2/result.md`, `f2/discussion.json`).

Tests on the assented build: `uv run pytest -q`: 347 passed, 7 skipped (427.78 s);
`TRANSITSIEVE_TEST_CUDA=1 uv run pytest -q tests/test_cuda.py`: 5 passed (47.25 s).
No Phase 5 assent or preregistration ledger record has been written; the signature and star draw are still pending.
