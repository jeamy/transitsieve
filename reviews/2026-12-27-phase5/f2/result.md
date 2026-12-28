## Scope and commit

F2 reviews only whether E1 is closed at `e5c66d171862`, the pinned checkout identified in the review discussion. The F1 verdict at `30135bece0c1` (`reviews/2026-12-27-phase5/f1/result.md`) establishes the baseline: E1 was the only remaining blocker. `reviews/2026-12-27-phase5/notes.md` records the review checkpoints and execution evidence.

Previously cleared choices, non-blocking items, and the unchanged TESS transit-matching logic are outside this review.

## E1 at the evaluator boundary

### Direct rejection before the sealed ledger

In `src/transitsieve/evaluate_tess/run.py`, `cmd_evaluate` checks `sample_key == PHASE5` (`tess/phase5`) and immediately raises `SystemExit` before calling `_evaluate` or constructing `SealedLedger`:

> `src/transitsieve/evaluate_tess/run.py`:     if sample_key == PHASE5:
> `src/transitsieve/evaluate_tess/run.py`:         raise SystemExit(f"refused: {PHASE5} is evaluated by `phase5 decide` alone")

As recorded in `reviews/2026-12-27-phase5/f1/changes.diff`, this blocks both the general CLI `evaluate` command and direct Python calls to `cmd_evaluate` across all splits before any sealed state is touched.

### Dedicated Phase 5 path and opening verification

`src/transitsieve/evaluate_tess/run.py` adds a dedicated `evaluate_phase5` entry point that delegates to `_evaluate` with `sample_key=SAMPLE`, `split=SPLIT`, and `open_=True`. Inside `_evaluate`, the `sample_key == phase5.SAMPLE` branch enforces `split == phase5.SPLIT` and runs `phase5.guard(store, name, sha, preregistration)` and `phase5.frozen_rankings(store, phase5.names(store))` before instantiating `SealedLedger(cache / "sealed")`. It then reads `Phase5Opening` for `phase5.PREREGISTRATION` and refuses unless the record exists and its payload equals `{"rankings": rankings, "evaluator": evaluator_digest()}`. Only after that check passes does `_evaluate` proceed to `tasks_of`, `splits_of`, and sealed label reads (`HostRows`, `SampleLabel`, `Injection`), while skipping the generic `claim_opening` path for Phase 5.

In `src/transitsieve/phase5/run.py`, `open_and_decide` verifies the preregistration, frozen rankings, and `guard`, records or matches `Phase5Opening`, and calls `tess_run.evaluate_phase5(cache, preregistration, workers)` directly. As shown in `reviews/2026-12-27-phase5/f1/changes.diff`, this removes the F1 monkeypatching of `tess_run.guard` and `tess_run.claim_opening`.

### Regression tests

Two regression tests in `tests/test_phase5_run.py` cover both halves of E1:

- `test_the_general_evaluator_refuses_the_phase5_sample` monkeypatches `tess_run.SealedLedger` to fail if instantiated and verifies that both `cli.main(["evaluate", ...])` and `tess_run.cmd_evaluate` across `development`, `threshold`, `sealed`, and `reserve` refuse `tess/phase5` with `"phase5 decide"`.
- `test_the_phase5_evaluator_demands_assent_rankings_and_their_opening` verifies that `tess_run.evaluate_phase5` refuses until `ReviewAssent` (`phase5/tess-4`), `Preregistration`, all three arm rankings, and a matching `Phase5Opening` payload are present, failing the test if `tasks_of` is reached before a valid opening exists.

### Digest and preregistration alignment

`reviews/2026-12-27-phase5/f1/changes.diff` and `preregistrations/phase5/2026-12-27.md` update the evaluator digest from `55129b31bbb6` to `72d614a9e00f` and update step 3 to match the new boundary: `phase5 decide` writes ranking digests to `Phase5Opening`, the Phase 5 evaluator verifies them along with its own digest and `guard` before reading labels, and both the general CLI and its Python entry point refuse `tess/phase5` before opening the sealed ledger. Recomputing `evaluator_digest()` over `src/transitsieve/evaluate/*.py` and `src/transitsieve/evaluate_tess/*.py` at `e5c66d171862` yields `72d614a9e00f`, matching `preregistrations/phase5/2026-12-27.md`.

## Verdict

### Open decisions

| Decision | Evidence | Recommendation |
|---|---|---|
| Is E1, the only required item left open by the F1 verdict in `reviews/2026-12-27-phase5/f1/result.md`, closed at `e5c66d171862`? | See [E1 at the evaluator boundary](#e1-at-the-evaluator-boundary). It covers the rejection before the ledger in `src/transitsieve/evaluate_tess/run.py` and the change in `reviews/2026-12-27-phase5/f1/changes.diff`. It also covers the guard and opening checks in `src/transitsieve/phase5/run.py`, the two regression tests in `tests/test_phase5_run.py`, and the evaluator digest `72d614a9e00f`. M2 recomputed that digest over `src/transitsieve/evaluate/*.py` and `src/transitsieve/evaluate_tess/*.py` (thread #5863), and it matches `preregistrations/phase5/2026-12-27.md`. | Close E1. |

No other decision is open. Confirming the pin is a factual check, and it is recorded in [Scope and commit](#scope-and-commit). Non-blocking observations stay optional and are not requirements.

### Verdict

**ASSENT** at commit `e5c66d171862`.

Lux may sign before the first draw. This assent does not depend on a signature being given first.
