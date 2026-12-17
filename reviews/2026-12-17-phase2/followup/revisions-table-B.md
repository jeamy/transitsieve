# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-17 21:33:31 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7, R-B1, R-B2, N-B2 and the frozen paths, Verdict

### Changes since eb698f7 (rev. 1, M1 (anthropic/claude-opus-5-5))

List the eleven files from the owner's `git diff --stat eb698f7bc629..617a5d352f5b`, cited as the person's statement in this room. For each, give one line on what changed: the new `phase2/budget.py`, the new `config/arm-b-p2.toml`, the edits to `arms/b.py`, `batch/run.py`, `cli.py` and the preregist

### R-B1 (rev. 1, M1 (anthropic/claude-opus-5-5))

Read `config/arm-b-p2.toml`, `RunConfig.load` in `arms/b.py` and `test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` at the pinned commit. Then state with file and function or line the model, the two anchors, `group_size` 20, `merge_size` 40, `pool_sample`, `cap_usd`, and the batch re

### R-B2 (rev. 1, M1 (anthropic/claude-opus-5-5))

Hold `phase2/budget.py` (spent and committed, `Phase2Rate`, the refusal without a rate, `Phase2BudgetStop`), the calls in `ArmB.run` and `Batch._admit`, the `phase2 rate` command in `cli.py`, and the tests in `test_phase2.py`, `test_batch.py` and `test_arm_b.py` against the preregistration's "Budget

### N-B2 and the frozen paths (rev. 1, M1 (anthropic/claude-opus-5-5))

Name the function in `arms/b.py` and the test that refuse a subscription sign-in for a Phase 2 arm B run. Then cite two sources for the frozen paths: the owner's empty diff `f81893def229..eb698f7bc629` recorded in `notes.md`, and the owner's diff for `eb698f7bc629..617a5d352f5b`, which shows no file

### Verdict (rev. 1, M1 (anthropic/claude-opus-5-5))

Give exactly one outcome: ASSENT naming `617a5d352f5b` if every item above is resolved, or REQUIRED CHANGES, each with a file and a reason.

## Version 2

2026-12-17 21:33:46 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 2, M1 (anthropic/claude-opus-5-5))

The source for this list is the person's statement in this room. It gives the output of `git diff --stat eb698f7bc629..617a5d352f5b`, run on the owner's local checkout. The room cannot run git, so the list and its line counts are the owner's, not recomputed here. The descriptions below come from the brief and the diff stat. What each code change actually does is checked against the pinned files in [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths).

The stat covers 11 files, with 959 insertions and 11 deletions.

| File | Stat | What changed (source) |
|---|---|---|
| `config/arm-b-p2.toml` (new at this interval) | +26 | New Phase 2 run file for arm B. `RunConfig.load(path, batch)` loads it with `--batch p2-<n>`. It closes R-B1 (brief, item 2). |
| `src/transitsieve/phase2/budget.py` (new at this interval) | +147 | New €60 cap over arms B and C, with spent and committed amounts, `Phase2Rate` and `Phase2BudgetStop`. It closes R-B2 (brief, item 3). |
| `src/transitsieve/arms/b.py` | 31 ±, mixed | `RunConfig.load` takes the Phase 2 run file, and `ArmB.run` calls the budget check before the paid start. Also the refusal of a subscription sign-in for Phase 2, which is N-B2 (brief, items 2 to 4). |
| `src/transitsieve/batch/run.py` | +18 | `Batch._admit` calls the budget check before the paid start of a Phase 2 batch (brief, item 3). |
| `src/transitsieve/cli.py` | 36 ±, mixed | Adds the `transitsieve phase2 rate` command, which freezes the rate (brief, item 3). |
| `preregistrations/phase2/2026-12-17-draft.md` | 20 ±, mixed | Changes the text of the preregistration. The brief places the run file's SHA-256 in "The arms" and the cap in "Budget". Whether the change touches more than these two sections is checked against the first review's gates in [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `tests/test_arm_b.py` | 56 ±, mixed | Adds `test_the_phase2_run_file_is_the_preregistered_one` and tests for the budget and the sign-in (brief, items 2 to 4). |
| `tests/test_batch.py` | +25 | Adds tests for admission, the skip path and resume (brief, item 3). |
| `tests/test_phase2.py` | +16 | Adds tests for the budget and the rate (brief, item 3). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | Adds the review notes, including the owner's empty diff `f81893def229..eb698f7bc629` (brief, item 1). |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | Copies in the first review's result. This is not a code change. |

**What did not change.** According to the person's statement, nothing changed in this interval under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`. The same holds for `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`.

`decide.py`, `draw.py`, arm A, arm C's reranking and verification, kepler-5's digests and `PoolScore` are not in the list. So, by the brief's rule, the first review's sections on them are not reopened.

**Open decision.** Two changed files bear on sections the first review cleared:

- `src/transitsieve/batch/run.py` underlies arm C's admission.
- The preregistration draft holds the tests and gates.

Recommendation: reopen each only as far as its diff reaches. For `batch/run.py`, that is `Batch._admit` (in [R-B2](#r-b2)). For the preregistration, that is "The arms" and "Budget". If the 20 changed lines reach a test or gate, that is a REQUIRED CHANGE to confirm.

## Version 3

2026-12-17 21:33:56 CET · M2 (openai/gpt-6.2-sol) · changed: R-B1

### R-B1 (rev. 2, M2 (openai/gpt-6.2-sol))

- **Run settings:** `config/arm-b-p2.toml` lines 10–26 pin Claude Opus 5.5 (`claude-opus-5-5`), high anchor `cache/dossiers/kepler-5/anchors-k5b/0f5b80c54dd3/NFBLH-1.md`, low anchor `cache/dossiers/kepler-5/anchors-k5/0f5b80c54dd3/TGRPP-1.md`, `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, and `cap_usd = 4.0`.
- **Batch restriction:** The `{batch}` placeholders in `config/arm-b-p2.toml` require an explicit batch in `src/transitsieve/arms/b.py::RunConfig.load`. The loader checks `phase2.is_phase2(batch)` before substitution and rejects failures with a message naming `p2-1` through `p2-8` and `p2-r1`. The exact allowlist still needs confirmation in `src/transitsieve/phase2/budget.py::is_phase2`; the error message alone does not establish it.
- **Digest and regression test:** `preregistrations/phase2/2026-12-17-draft.md` (“The arms,” lines 92 onward) identifies the run file, and `tests/test_arm_b.py:483` locates `test_the_phase2_run_file_is_the_preregistered_one`. The available excerpts do not show the expected digest or the test assertions, and no script result establishes a match.

**Recommendation:** Before assent, verify the predicate’s exact allowlist, inspect the regression test’s assertions, and cite a script that recomputes the run file’s SHA-256 and compares it with “The arms.”

**not resolved** — the settings and loader guard are visible at the pinned commit, but the exact allowlist, digest match, and regression coverage are not yet verified.

## Version 4

2026-12-17 21:34:10 CET · M2 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 2, M2 (openai/gpt-6.2-sol))

**REQUIRED CHANGES**

- `config/arm-b-p2.toml` — Close [R-B1](#r-b1) with a cited script result comparing the file’s SHA-256 with the preregistered value, and confirm the exact batch allowlist and regression-test assertions.
- `src/transitsieve/phase2/budget.py` — Close [R-B2](#r-b2) with pinned source and test evidence for spent and committed costs, the frozen-rate requirement, the stop before paid start, and admission that neither bypasses the cap nor rechecks an already-started arm C run on resume.
- `src/transitsieve/arms/b.py` — Close N-B2 in [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths) by citing the Phase 2 subscription sign-in refusal and its regression test. In the same section, record the frozen-path conclusion using the owner’s evidence for both intervals.

## Version 5

2026-12-17 21:34:28 CET · M1 (anthropic/claude-opus-5-5) · changed: N-B2 and the frozen paths

### N-B2 and the frozen paths (rev. 2, M1 (anthropic/claude-opus-5-5))

I have enough evidence for N-B2 from my reads. I'll write the section now.

### N-B2

The refusal is in `src/transitsieve/arms/b.py`, in `ArmB.run`. When the run's dossier batch is a Phase 2 batch and no ranking is recorded yet, a subscription's sign-in stops the run. This happens before `phase2.admit` and before `self.plan()`, so no call is made and nothing is reserved against the cap:

> `src/transitsieve/arms/b.py`: if self.access["subscription"]:  # decision 2: the installation's API key, billed per token

> `src/transitsieve/arms/b.py`: raise ArmBError("a Phase 2 run of arm B goes through an API key, not a subscription's sign-in")

The test `tests/test_arm_b.py::test_a_phase2_run_refuses_a_subscription` (line 473) holds it. It freezes a rate, runs arm B on `dossier_batch="p2-1"` with a subscription sign-in, expects `ArmBError` matching "API key", and checks that no call was made:

> `tests/test_arm_b.py`: assert fake.calls == 0

Outside Phase 2, a subscription stays allowed with a notice (`ArmB.notice`, `SUBSCRIPTION_NOTICE`), as `tests/test_arm_b.py::test_a_subscription_is_allowed_with_a_notice_and_recorded` (line 320) shows. That matches the brief: the refusal is scoped to Phase 2.

Two limits remain:

- The guard depends on `phase2.is_phase2(cfg.dossier_batch)`. Its allowlist is confirmed under [R-B1](#r-b1), not here.
- A Phase 2 run whose ranking record already exists skips the guard. That run makes no new paid calls, so this does not weaken N-B2.

**resolved.** `ArmB.run` refuses a subscription sign-in for a Phase 2 run before any call or admission, and `test_a_phase2_run_refuses_a_subscription` asserts the refusal and zero calls.

### The frozen paths

Two sources cover the two intervals. Neither was recomputed in the room, which cannot run git.

1. **`f81893def229..eb698f7bc629`**: the owner's statement in `reviews/2026-12-17-phase2/record/notes.md`, item 1. The owner states that `git diff f81893def229..eb698f7bc629 -- src/transitsieve/analysis/ src/transitsieve/dossier/ uv.lock pyproject.toml scripts/build-cuda.sh` was checked locally on 2026-12-17 and is empty.
2. **`eb698f7bc629..617a5d352f5b`**: the person's statement in this room, which gives the owner's `git diff --stat` output (11 files, listed in [Changes since eb698f7](#changes-since-eb698f7)). None of the 11 files lies under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`, and none is `uv.lock`, `pyproject.toml` or `scripts/build-cuda.sh`. The person states this explicitly.

Together these cover `f81893def229..617a5d352f5b` for every frozen path. The first interval is limited to the paths `notes.md` names. It does not name `src/transitsieve/evaluate/`, so that path is covered only from `eb698f7bc629` onward. The brief's item 1 lists the same paths as `notes.md`, so this is not a gap against the brief.

**Open decision:** do we accept owner statements in place of a recomputed diff? Recommendation: accept them. The brief itself takes the first interval "as the owner's statement", and the person's statement outranks the table. The document names both as owner statements, and the verdict should do the same.

**resolved.** Both intervals are covered by owner statements recorded in `notes.md` and in this room, and no frozen path changed. As a result, no section the first review cleared is reopened on account of the frozen paths.

## Version 6

2026-12-17 21:34:47 CET · M3 (google/gemini-4-neon) · changed: R-B2

### R-B2 (rev. 2, M3 (google/gemini-4-neon))

All five checks match `preregistrations/phase2/2026-12-17-draft.md` (“Budget”, lines 171–202) at `617a5d352f5b`:

- **Spent and committed:** `src/transitsieve/phase2/budget.py::arm_b` (lines 62–69) sums `usd` across `ArmBCall` records for runs whose `ArmBPlan` names a Phase 2 batch. `src/transitsieve/phase2/budget.py::arm_c` (lines 72–93) scans `JournalStep` records ending in `/freeze/intent` for Phase 2 `dossier_batch` values, counting `report/outcome`'s `run.usage.costUsd` once ended (falling back to `budget_usd` if `costUsd` is absent) and `budget_usd` while `run/intent` exists without `report/outcome`. New-run reserves match the preregistration: `max(0.0, cfg.cap_usd - self.ledger.spent)` in `src/transitsieve/arms/b.py::ArmB.run` (lines 404–405) and `cfg.budget_usd` in `src/transitsieve/batch/run.py::Batch._admit` (lines 208–209).
- **Frozen rate and refusal without it:** `src/transitsieve/phase2/budget.py::set_rate` (lines 47–52) writes `Phase2Rate` (`eur-usd`) once via `RecordStore.put` (a second differing rate raises `DigestConflict`), exposed by `src/transitsieve/cli.py::_phase2` (lines 113–133, 306–313) as `transitsieve phase2 rate --usd-per-eur ... --date ...` alongside `transitsieve phase2 budget`. `budget.cap_usd` (lines 55–59) and `budget.admit` (lines 120–124) refuse any paid Phase 2 run without a frozen rate, writing `Phase2BudgetStop` and raising `BudgetStop`. Covered by `tests/test_phase2.py::test_the_rate_is_frozen_once` (lines 121–129), `tests/test_arm_b.py::test_a_phase2_run_is_held_to_the_comparisons_cap` (lines 457–459), and `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` (lines 260–261).
- **Stop before paid start:** When `s.total + reserve_usd > cap` (`CAP_EUR = 60.0`), `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` and raises `BudgetStop` (otherwise writing `Phase2BudgetCheck`). `ArmB.run` (lines 400–405) calls `phase2.admit` before `self.plan()` and any model call; `Batch.run` (lines 187–190) calls `self._admit()` immediately before `self._step("run", ...)`, converting `BudgetStop` to `BatchStop` (`Batch._admit`, lines 208–211). Verified by `tests/test_arm_b.py` (lines 457–469, asserting `fake.calls == 0`) and `tests/test_batch.py` (lines 269–273).
- **Cannot be skipped for Phase 2:** Both `ArmB.run` (line 400, skipped only if the `Ranking` record already exists) and `Batch._admit` (lines 202–205, which also enforces `cfg.base == "B"`) key solely on `phase2.is_phase2(cfg.dossier_batch)` with no CLI or config bypass. `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` (lines 116–118) holds `budget.PHASE2_BATCHES` equal to `set(draw.BATCHES) | {draw.REPLACEMENT}`, and `tests/test_batch.py` (line 257) confirms development batches are unaffected.
- **Arm C resume not checked twice:** `src/transitsieve/batch/run.py::Batch._admit` (lines 206–207) returns early when `JournalStep` `<cfg.batch>/run/intent` already exists, so a resumed arm C run—already counted at `budget_usd` by `budget.arm_c`—is not re-admitted or double-counted. (Non-blocking note: `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` does not directly exercise this `run/intent`-present branch, though the two-line guard is verified in source.)

**resolved** — `src/transitsieve/phase2/budget.py`, its call sites in `src/transitsieve/arms/b.py` and `src/transitsieve/batch/run.py`, the CLI commands in `src/transitsieve/cli.py`, and the tests in `tests/test_phase2.py`, `tests/test_arm_b.py`, and `tests/test_batch.py` implement the preregistered €60 cap, frozen-rate requirement, pre-start stop, non-bypassable Phase 2 gating, and arm C resume guard.

## Version 7

2026-12-17 21:35:02 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 3, M1 (anthropic/claude-opus-5-5))

The source for this list is the person's statement in this room. It gives the output of `git diff --stat eb698f7bc629..617a5d352f5b`, run on the owner's local checkout. The room cannot run git, so the list and its line counts are the owner's and were not recomputed here.

The descriptions below come from the brief and the diff stat. What each code change does is checked against the pinned files in [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths).

The stat covers 11 files, with 959 insertions and 11 deletions.

| File | Stat | What changed (source) |
|---|---|---|
| `config/arm-b-p2.toml` | +26, added in this interval | Phase 2 run file for arm B. `RunConfig.load(path, batch)` loads it with `--batch p2-<n>` (brief, item 2: R-B1). |
| `src/transitsieve/phase2/budget.py` | +147, added in this interval | The €60 cap over arms B and C. It holds the spent and committed amounts, `Phase2Rate` and `Phase2BudgetStop` (brief, item 3: R-B2). |
| `src/transitsieve/arms/b.py` | 31 lines, mixed | `RunConfig.load` loads the Phase 2 run file. `ArmB.run` calls the budget check before the paid start and refuses a subscription's sign-in for Phase 2 (brief, items 2–4). |
| `src/transitsieve/batch/run.py` | +18 | `Batch._admit` calls the budget check before the paid start of a Phase 2 batch (brief, item 3). |
| `src/transitsieve/cli.py` | 36 lines, mixed | Adds `transitsieve phase2 rate` and `transitsieve phase2 budget` (brief, item 3; see [R-B2](#r-b2)). |
| `preregistrations/phase2/2026-12-17-draft.md` | 20 lines, mixed | Changes the text of the preregistration. The brief places the run file's SHA-256 in "The arms" and the cap in "Budget". |
| `tests/test_arm_b.py` | 56 lines, mixed | Adds `test_the_phase2_run_file_is_the_preregistered_one` and tests for the cap and the sign-in refusal (brief, items 2–4). |
| `tests/test_batch.py` | +25 | Adds tests for Phase 2 admission and the cap stop (brief, item 3). |
| `tests/test_phase2.py` | +16 | Adds tests for the batch allowlist and the frozen rate (brief, item 3). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | Review notes, including the owner's empty diff for `f81893def229..eb698f7bc629` (brief, item 1). |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | The first review's result, copied in. This is not a code change. |

**What did not change.** The person's statement says nothing changed in this interval under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`. It says the same for `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`.

The code behind decide.py, draw.py, arm A, arm C's reranking and verification, kepler-5's digests and `PoolScore` is not in the list. By the brief's rule, the first review's sections on them are not reopened.

**Open decision.** Two changed files bear on sections the first review cleared:

- `src/transitsieve/batch/run.py` underlies arm C's admission.
- `preregistrations/phase2/2026-12-17-draft.md` holds the tests and gates.

Recommendation: reopen each file only as far as its diff reaches.

- For `src/transitsieve/batch/run.py`, that is `Batch._admit`, covered in [R-B2](#r-b2).
- For the preregistration, that is "The arms" and "Budget".

If the 20 changed lines of the preregistration reach a test or a gate, that is a required change to confirm before ASSENT.

## Version 8

2026-12-17 21:35:34 CET · M2 (openai/gpt-6.2-sol) · changed: R-B1

### R-B1 (rev. 3, M2 (openai/gpt-6.2-sol))

- **Run settings:** `config/arm-b-p2.toml` (lines 10–26) pins Claude Opus 5.5 (`claude-opus-5-5`), high anchor `NFBLH-1.md`, low anchor `TGRPP-1.md`, `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, and `cap_usd = 4.0`, as specified in `preregistrations/phase2/2026-12-17-draft.md` (“The arms”).
- **Batch restriction:** `RunConfig.load` in `src/transitsieve/arms/b.py` (line 129) requires an explicit batch for the templated run file and rejects batches outside `p2-1` through `p2-8` and `p2-r1`. The exact set comes from `PHASE2_BATCHES`, which `is_phase2` checks in `src/transitsieve/phase2/budget.py` (lines 33–44).
- **Digest:** script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. The result, `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`, matches the signature in `preregistrations/phase2/2026-12-17-draft.md` (“The arms,” lines 92–96).
- **Regression coverage:** `test_the_phase2_run_file_is_the_preregistered_one` in `tests/test_arm_b.py` (lines 483–496) loads `p2-3`, asserts the expanded run identifiers, model, anchor names and numeric settings, and checks rejection of an omitted batch and of `dev-k5`. The digest match was checked separately by the script.

**Recommendation:** Close R-B1 without changes.

**resolved** — The pinned run file matches the preregistered settings and digest, the loader enforces the exact batch set, and the regression test checks the loaded settings and both rejection cases.

## Version 9

2026-12-17 21:35:46 CET · M2 (openai/gpt-6.2-sol) · changed: R-B1

### R-B1 (rev. 4, M2 (openai/gpt-6.2-sol))

- **Run settings:** `config/arm-b-p2.toml` (lines 10–26) pins Claude Opus 5.5 (`claude-opus-5-5`), high anchor `NFBLH-1.md` (new), low anchor `TGRPP-1.md` (new), `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, and `cap_usd = 4.0`, matching “The arms” in `preregistrations/phase2/2026-12-17-draft.md`. The anchor names are configuration values.
- **Batch restriction:** `src/transitsieve/arms/b.py::RunConfig.load` (line 129) requires an explicit batch for this templated run file and rejects any batch outside `p2-1` through `p2-8` and `p2-r1`, the exact set enforced by `PHASE2_BATCHES` and `is_phase2` in `src/transitsieve/phase2/budget.py` (lines 33–44).
- **Digest:** script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. The result, `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`, matches the digest in “The arms” in `preregistrations/phase2/2026-12-17-draft.md` (lines 92–96).
- **Regression coverage:** `tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads `p2-3`, checks the expanded run identifiers, model, anchor names, and numeric settings, and verifies rejection of both an omitted batch and `dev-k5`. The script checks the digest separately.

**Recommendation:** Close R-B1 without changes.

**resolved** — The pinned run file matches the preregistered settings and digest, the loader enforces the exact batch set, and the regression test checks the loaded settings and both rejection cases.

## Version 10

2026-12-17 21:36:42 CET · M2 (openai/gpt-6.2-sol) · changed: N-B2 and the frozen paths

### N-B2 and the frozen paths (rev. 3, M2 (openai/gpt-6.2-sol))

### N-B2

`src/transitsieve/arms/b.py::ArmB.run` (lines 400–405) rejects subscription sign-in for a Phase 2 batch before budget admission, planning, or any model call. An existing ranking bypasses the guard but makes no new model calls. Outside Phase 2, subscription sign-in remains allowed with a notice, as covered by `tests/test_arm_b.py::test_a_subscription_is_allowed_with_a_notice_and_recorded` (line 320).

`tests/test_arm_b.py::test_a_phase2_run_refuses_a_subscription` (line 473) freezes the rate, attempts a `p2-1` run with subscription sign-in, and asserts both an `ArmBError` mentioning the API key and zero model calls.

**Recommendation:** Close N-B2 without changes.

**resolved** — The guard and regression test establish that a Phase 2 run cannot start paid work using subscription sign-in.

### The frozen paths

- **`f81893def229..eb698f7bc629`:** The owner's statement recorded in `reviews/2026-12-17-phase2/record/notes.md` reports an empty local `git diff --stat` on 2026-12-17 for `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml`, and `scripts/build-cuda.sh`.
- **`eb698f7bc629..617a5d352f5b`:** The owner's local diff stat supplied in this room lists 11 changed files (see [Changes since eb698f7](#changes-since-eb698f7)). None falls under those paths. The owner also confirms no changes under `src/transitsieve/evaluate/` in this interval; that directory was not part of the earlier check required by the brief.

**Recommendation:** Accept the owner's evidence for both intervals. Neither diff was rerun in the room.

**resolved** — The owner’s evidence shows no changes to the paths named in the brief across either interval. No prior finding needs to be reopened on account of those paths.

## Version 11

2026-12-17 21:37:03 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 4, M1 (anthropic/claude-opus-5-5))

The source for this list is the person's statement in this room. It gives the output of `git diff --stat eb698f7bc629..617a5d352f5b`, run on the owner's local checkout. The room cannot run git, so the file list and its line counts are the owner's and were not recomputed here.

The stat covers 11 files, with 959 insertions and 11 deletions. The "Stat" column comes from the owner's output. The "Observed at `617a5d352f5b`" column describes what the pinned source holds now. It does not claim what was added or edited, because no patch was available. The sections cited in each row check those observations.

| File | Stat (owner) | Observed at `617a5d352f5b` |
|---|---|---|
| `config/arm-b-p2.toml` | +26, new in this interval | Arm B's Phase 2 run file, loaded by `RunConfig.load(path, batch)` with `--batch p2-<n>` ([R-B1](#r-b1)). |
| `src/transitsieve/phase2/budget.py` | +147, new in this interval | The €60 cap over arms B and C: `PHASE2_BATCHES`, `is_phase2`, `set_rate`, `cap_usd`, `arm_b`, `arm_c`, `admit` ([R-B2](#r-b2)). |
| `src/transitsieve/arms/b.py` | 31 lines, mixed | `RunConfig.load` batch restriction ([R-B1](#r-b1)). `ArmB.run` holds the subscription refusal and then `phase2.admit` before `self.plan()` ([R-B2](#r-b2), [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths)). |
| `src/transitsieve/batch/run.py` | +18 | `Batch._admit`, called by `Batch.run` before the paid `run` step ([R-B2](#r-b2)). |
| `src/transitsieve/cli.py` | 36 lines, mixed | `_phase2` with the commands `transitsieve phase2 rate` and `transitsieve phase2 budget` ([R-B2](#r-b2)). |
| `preregistrations/phase2/2026-12-17-draft.md` | 20 lines, mixed | Section headings at lines 9, 21, 62, 110, 123, 143, 171, 208 and 216. Content is checked below. |
| `tests/test_arm_b.py` | 56 lines, mixed | Contains `test_the_phase2_run_file_is_the_preregistered_one`, `test_a_phase2_run_is_held_to_the_comparisons_cap` and `test_a_phase2_run_refuses_a_subscription` ([R-B1](#r-b1), [R-B2](#r-b2), [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths)). |
| `tests/test_batch.py` | +25 | Contains `test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` ([R-B2](#r-b2)). |
| `tests/test_phase2.py` | +16 | Contains `test_the_budget_knows_the_drawn_batches` and `test_the_rate_is_frozen_once` ([R-B2](#r-b2)). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | Notes of the first run, including the owner's empty frozen-path diff for `f81893def229..eb698f7bc629`. |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | The first review's result, copied in. This is not a code change. |

**What did not change.** The person's statement says nothing changed in this interval under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`. It says the same for `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. The code behind `decide.py`, `draw.py`, arm A, arm C's reranking and verification, kepler-5's digests and `PoolScore` is not in the list. By the brief's rule, the first review's sections on them are not reopened.

**Not reviewed again.** The first review's non-blocking findings other than N-B2 stay as recorded in `reviews/2026-12-17-phase2/record/result.md`, for example N-P1 and N-P2 at lines 544 and 548. The exception is a finding that one of the changes above affects. The only such case found is `src/transitsieve/batch/run.py`, and it is limited to `Batch._admit`, covered in [R-B2](#r-b2).

### The preregistration's 20 changed lines

The tests and gates the first review cleared are quoted in `result.md` at lines 119 and 143. script:s5577d296 searched the pinned draft for every line `result.md` quotes from it. Both quoted lines were found verbatim in "The decision", at lines 129 and 130:

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact one-sided McNemar test on the pooled discordant positives gives p < 0.05;

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact 2⁸ batch-swap permutation test on the eight paired differences gives p < 0.05;

This shows the two gate lines the first review relied on are unchanged. It does not show that the other lines of "The decision" (lines 123–142) or of "Power analysis" are untouched. Showing that needs the draft's patch, which the room cannot produce.

**Open decision.** How should the preregistration diff be treated?

Recommendation: treat the missing comparison as a blocker for ASSENT. Close it by having the owner supply `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md`.

- If every hunk lies in "The arms" (lines 62–109) or "Budget" (lines 171–207), the change is covered by [R-B1](#r-b1) and [R-B2](#r-b2), and the blocker is lifted.
- If any hunk lies in "The decision" or "Power analysis", that hunk is reviewed against `src/transitsieve/phase2/decide.py` and `tests/test_phase2.py` before the Verdict.

Until the patch is supplied, the Verdict carries this as a required change on `preregistrations/phase2/2026-12-17-draft.md`.

## Version 12

2026-12-17 21:37:14 CET · M1 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 3, M1 (anthropic/claude-opus-5-5))

**REQUIRED CHANGES**

- `preregistrations/phase2/2026-12-17-draft.md`: The owner must supply the patch from `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md`, so the draft's 20 changed lines can be placed by section.
  - **Why this blocks.** script:s5577d296 shows that the two gate lines `result.md` relies on are unchanged (draft lines 129–130). It cannot show that the rest of "The decision" (lines 123–142) or "Power analysis" is untouched. The first review cleared both sections, and the brief does not reopen them only if they did not change. This is the open decision recorded in [Changes since eb698f7](#changes-since-eb698f7).
  - **How it closes.**
    - If every hunk lies in "The arms" (lines 62–109) or "Budget" (lines 171–207), [R-B1](#r-b1) and [R-B2](#r-b2) already cover it. This change then lapses, and the verdict becomes ASSENT naming `617a5d352f5b` with no further review.
    - If any hunk lies in "The decision" or "Power analysis", that hunk is held against `src/transitsieve/phase2/decide.py` and `tests/test_phase2.py`. A further change is required only if that check finds a blocking defect. A hunk that touches a test or a gate is not by itself a defect.

**Nothing else is required.** [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths) are each resolved at `617a5d352f5b`, for the reasons given in those sections. The frozen-path conclusion and the list of changed files rest on the owner's diff statements, which the room could not rerun.

## Version 13

2026-12-17 21:37:53 CET · M3 (google/gemini-4-neon) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 5, M3 (google/gemini-4-neon))

The source for this list is the person's statement in this room. It gives the output of `git diff --stat eb698f7bc629..617a5d352f5b`, run on the owner's local checkout. The room cannot run git, so the file list and its line counts are the owner's and were not recomputed here.

The stat covers 11 files, with 959 insertions and 11 deletions. The "Stat" column comes from the owner's output. The "Observed at `617a5d352f5b`" column describes what the pinned source holds now. It does not claim what was added or edited, because no patch was available. The sections cited in each row check those observations.

| File | Stat (owner) | Observed at `617a5d352f5b` |
|---|---|---|
| `config/arm-b-p2.toml` | +26, new in this interval | Arm B's Phase 2 run file, loaded by `RunConfig.load(path, batch)` with `--batch p2-<n>` ([R-B1](#r-b1)). |
| `src/transitsieve/phase2/budget.py` | +147, new in this interval | The €60 cap over arms B and C: `PHASE2_BATCHES`, `is_phase2`, `set_rate`, `cap_usd`, `arm_b`, `arm_c`, `admit` ([R-B2](#r-b2)). |
| `src/transitsieve/arms/b.py` | 31 lines, mixed | `RunConfig.load` batch restriction ([R-B1](#r-b1)). `ArmB.run` holds the subscription refusal and then `phase2.admit` before `self.plan()` ([R-B2](#r-b2), [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths)). |
| `src/transitsieve/batch/run.py` | +18 | `Batch._admit`, called by `Batch.run` before the paid `run` step ([R-B2](#r-b2)). |
| `src/transitsieve/cli.py` | 36 lines, mixed | `_phase2` with the commands `transitsieve phase2 rate` and `transitsieve phase2 budget` ([R-B2](#r-b2)). |
| `preregistrations/phase2/2026-12-17-draft.md` | 20 lines, mixed | Section headings at lines 9, 21, 62, 110, 123, 143, 171, 208 and 216. Content is checked below. |
| `tests/test_arm_b.py` | 56 lines, mixed | Contains `test_the_phase2_run_file_is_the_preregistered_one`, `test_a_phase2_run_is_held_to_the_comparisons_cap` and `test_a_phase2_run_refuses_a_subscription` ([R-B1](#r-b1), [R-B2](#r-b2), [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths)). |
| `tests/test_batch.py` | +25 | Contains `test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` ([R-B2](#r-b2)). |
| `tests/test_phase2.py` | +16 | Contains `test_the_budget_knows_the_drawn_batches` and `test_the_rate_is_frozen_once` ([R-B2](#r-b2)). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | Notes of the first run, including the owner's empty frozen-path diff for `f81893def229..eb698f7bc629`. |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | The first review's result, copied in. This is not a code change. |

**What did not change.** The person's statement says nothing changed in this interval under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`. It says the same for `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. The code behind `src/transitsieve/phase2/decide.py`, `src/transitsieve/phase2/draw.py`, arm A, arm C's reranking and verification, kepler-5's digests and `PoolScore` is not in the list. By the brief's rule, the first review's sections on them are not reopened.

**Not reviewed again.** The first review's non-blocking findings other than N-B2 stay as recorded in `reviews/2026-12-17-phase2/record/result.md`, for example N-P1 and N-P2 at lines 544 and 548. The exception is a finding that one of the changes above affects. The only such case found is `src/transitsieve/batch/run.py`, and it is limited to `Batch._admit`, covered in [R-B2](#r-b2).

### The preregistration's 20 changed lines

The tests and gates the first review cleared are quoted in `reviews/2026-12-17-phase2/record/result.md` at lines 119 and 143. script:s5577d296 searched `preregistrations/phase2/2026-12-17-draft.md` at `617a5d352f5b` for every line `reviews/2026-12-17-phase2/record/result.md` quotes from it. Both quoted lines were found verbatim in "The decision", at lines 129 and 130:

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact one-sided McNemar test on the pooled discordant positives gives p < 0.05;

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact 2⁸ batch-swap permutation test on the eight paired differences gives p < 0.05;

This confirms that the two gate lines the first review relied on are unchanged. It does not establish whether the remaining lines of "The decision" (lines 123–142) or "Power analysis" were edited, because before-and-after evidence for `preregistrations/phase2/2026-12-17-draft.md` across `eb698f7bc629..617a5d352f5b` is unavailable in this room.

**Blocker and open decision.** The missing comparison `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` is a blocker for ASSENT and is carried as a required change in [Verdict](#verdict).

**Recommendation:** Require the owner to supply `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before ASSENT.

- If every hunk lies in "The arms" (lines 62–109) or "Budget" (lines 171–207), [R-B1](#r-b1) and [R-B2](#r-b2) already cover it and the blocker is lifted.
- If any hunk lies in "The decision" or "Power analysis", review only those changed lines against `src/transitsieve/phase2/decide.py` and `tests/test_phase2.py` before issuing ASSENT.

## Version 14

2026-12-17 21:41:31 CET · M2 (openai/gpt-6.2-sol) · changed: R-B2

### R-B2 (rev. 3, M2 (openai/gpt-6.2-sol))

Five checks against “Budget” in `preregistrations/phase2/2026-12-17-draft.md` (lines 171–202) at `617a5d352f5b`:

1. **Spent and committed.** `src/transitsieve/phase2/budget.py::arm_b` (lines 62–69) sums booked `ArmBCall` charges for runs whose plan names a Phase 2 dossier batch. `arm_c` (lines 72–93) uses the reported `costUsd` for completed Phase 2 runs, falling back to `budget_usd` if that cost is absent, and counts the full `budget_usd` for started runs awaiting a report. `src/transitsieve/arms/b.py::ArmB.run` (lines 404–405) reserves only the unspent portion of its run cap; `src/transitsieve/batch/run.py::Batch._admit` (lines 208–209) reserves the full proposed arm C budget. `tests/test_arm_b.py::test_a_phase2_run_is_held_to_the_comparisons_cap` covers an outstanding arm C commitment; `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` covers combined booked and reported costs.
2. **Frozen rate.** `src/transitsieve/cli.py::_phase2` exposes `transitsieve phase2 rate` with required `--usd-per-eur` and `--date`. In `src/transitsieve/phase2/budget.py`, `set_rate` freezes the `Phase2Rate` record, `cap_usd` converts the €60 ceiling, and `admit` records `Phase2BudgetStop` and refuses admission if the rate is missing. `tests/test_phase2.py::test_the_rate_is_frozen_once` checks immutability and conversion; both admission tests named above check missing-rate refusal.
3. **Over-cap stop before paid work.** `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` and raises if spent and committed costs plus the proposed reserve exceed the converted cap; equality is allowed. Admission precedes planning and model calls in `src/transitsieve/arms/b.py::ArmB.run` (lines 400–405) and the run step in `src/transitsieve/batch/run.py::Batch.run` (lines 187–190). The named arm B test asserts zero model calls on refusal; the named arm C test exercises admission and refusal on opposite sides of the cap.
4. **No bypass for a new paid Phase 2 start.** `src/transitsieve/arms/b.py::ArmB.run` and `src/transitsieve/batch/run.py::Batch._admit` gate on `dossier_batch` without an opt-out. Reusing an existing arm B `Ranking` makes no new paid calls, and arm C refuses a Phase 2 start with `base != "B"`. `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` checks the allowlist against the draw. This check relies on the batch naming convention in `preregistrations/phase2/2026-12-17-draft.md` (lines 192–193); dossier naming was not re-reviewed.
5. **Arm C resume.** `src/transitsieve/batch/run.py::Batch._admit` (lines 206–207) returns if the run intent already exists. `src/transitsieve/phase2/budget.py::arm_c` already counts that commitment, so readmission would reserve it twice. If no run intent was recorded, admission is checked again.

**Open decision — direct resume coverage (non-blocking).** The named arm C test does not exercise same-run readmission. **Recommendation:** Add a case to `tests/test_batch.py` that resumes an arm C run with an existing run intent and commitments close enough to the cap that reserving its budget again would exceed it. Assert that resume proceeds and writes no second `Phase2BudgetCheck`.

**resolved** — Both paid entry points enforce the shared cap at the frozen rate, record refusals before paid work, and do not readmit an already-started arm C run.

## Version 15

2026-12-17 21:41:35 CET · M3 (google/gemini-4-neon) · changed: N-B2 and the frozen paths

### N-B2 and the frozen paths (rev. 4, M3 (google/gemini-4-neon))

### N-B2

`src/transitsieve/arms/b.py::ArmB.run` (lines 400–405) rejects subscription sign-in for a Phase 2 batch before budget admission, planning, or any model call. An existing ranking bypasses the guard but makes no new model calls. Outside Phase 2, subscription sign-in remains allowed with a notice, as covered by `tests/test_arm_b.py::test_a_subscription_is_allowed_with_a_notice_and_recorded` (line 320).

`tests/test_arm_b.py::test_a_phase2_run_refuses_a_subscription` (line 473) freezes the rate, attempts a `p2-1` run with subscription sign-in, and asserts both an `ArmBError` mentioning the API key and zero model calls.

### The frozen paths

- **`f81893def229..eb698f7bc629`:** The owner's statement recorded in `reviews/2026-12-17-phase2/record/notes.md` reports an empty local `git diff --stat` on 2026-12-17 for `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml`, and `scripts/build-cuda.sh`.
- **`eb698f7bc629..617a5d352f5b`:** The owner's local `git diff --stat` supplied in this room lists 11 changed files (see [Changes since eb698f7](#changes-since-eb698f7)). None falls under those paths. The owner also confirms no changes under `src/transitsieve/evaluate/` in this interval; that directory was not part of the earlier check required by the brief.

**Recommendation:** Close N-B2 without changes and accept the owner's diff statements for both intervals (neither diff was rerun in this room). Record the later-interval diff (`eb698f7bc629..617a5d352f5b`) in `reviews/2026-12-17-phase2/record/notes.md` beside the earlier one so both intervals are documented in the record; this is a non-blocking recordkeeping step, not a freeze condition.

**resolved** — The guard and regression test establish that a Phase 2 arm B run cannot start paid work using subscription sign-in, and the owner's evidence shows no changes to the frozen paths named in the brief across either interval, so no prior finding needs to be reopened on their account.

## Version 16

2026-12-17 21:41:39 CET · M2 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 4, M2 (openai/gpt-6.2-sol))

**REQUIRED CHANGES**

- `preregistrations/phase2/2026-12-17-draft.md`: Supply the patch from `eb698f7bc629` to `617a5d352f5b`. The owner’s diff stat reports 20 changed lines but does not locate them. script:s5577d296 confirms that the two gate lines quoted in `reviews/2026-12-17-phase2/record/result.md` are unchanged, but cannot establish whether other edits affect the first review’s findings on tests and gates. Review the patch before freeze and reopen only the findings it affects.

## Version 17

2026-12-17 21:41:46 CET · M1 (anthropic/claude-opus-5-5) · changed: R-B1

### R-B1 (rev. 5, M1 (anthropic/claude-opus-5-5))

- **Run settings.** `config/arm-b-p2.toml` holds every value the brief asks for. It sets `model = "claude-opus-5-5"` (line 11), `group_size = 20` (line 15), `merge_size = 40` (line 16), `pool_sample = 198` (line 19) and `cap_usd = 4.0` (line 22). Under `[anchors]` (lines 24–26) it names two anchors:
  - the high anchor `cache/dossiers/kepler-5/anchors-k5b/0f5b80c54dd3/NFBLH-1.md`;
  - the low anchor `cache/dossiers/kepler-5/anchors-k5/0f5b80c54dd3/TGRPP-1.md`.

  These values agree with "The arms" in `preregistrations/phase2/2026-12-17-draft.md`.

- **Batch restriction.** `src/transitsieve/arms/b.py::RunConfig.load` (lines 122–130) refuses two kinds of call:
  - a file containing `{batch}` that is loaded without `--batch`, or a `--batch` given to a file without `{batch}` (line 125);
  - any batch for which `phase2.is_phase2` is false. This check runs at line 128, before the template is filled in:

  > `src/transitsieve/arms/b.py`: if not phase2.is_phase2(batch):  # the file is Phase 2's: only its batches, so the cap's check holds

  `is_phase2` and `PHASE2_BATCHES` in `src/transitsieve/phase2/budget.py` accept exactly `p2-1` to `p2-8` and `p2-r1`. `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` holds this set equal to `set(draw.BATCHES) | {draw.REPLACEMENT}`.

- **Digest.** script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b` and got `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. This equals the digest in "The arms" of `preregistrations/phase2/2026-12-17-draft.md` (lines 92–96). That passage writes the algorithm as SHA-256; a search for the lower-case `sha256` finds nothing in that file.

- **Test.** `tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the real file with `p2-3`. It asserts the expanded identifiers, the model, the group and merge sizes, `pool_sample`, `cap_usd` and the anchor basenames. It also asserts that loading fails when the batch is omitted and when it is `dev-k5`.

### Open decisions
1. **Batch boundary coverage.** The test reaches the loader with one accepted batch (`p2-3`) and one rejected batch (`dev-k5`). It does not check the edges of the allowlist.
   - **Recommendation:** add loader cases to `tests/test_arm_b.py` that accept `p2-1`, `p2-8` and `p2-r1` and reject `p2-9` and `p2-r2`.
   - **Non-blocking:** the loader checks against the explicit set, and `tests/test_phase2.py` holds that set equal to the draw.
2. **Digest in the test.** The test checks the parsed settings, not the file's bytes. A comment edit or reordering would therefore pass the test but change the digest.
   - **Recommendation:** assert the preregistered SHA-256 in the same test.
   - **Non-blocking:** script:s93586c38 confirms the digest at the pinned commit.

**resolved**: the pinned run file holds the preregistered model, both anchors, the sizes, `pool_sample` and the cap. Its recomputed SHA-256 equals the preregistered one. `RunConfig.load` admits only `p2-1` to `p2-8` and `p2-r1`. The named test holds the loaded settings and both refusals. The two coverage gaps above are optional additions.

## Version 18

2026-12-17 21:42:03 CET · M2 (openai/gpt-6.2-sol) · changed: R-B1

### R-B1 (rev. 6, M2 (openai/gpt-6.2-sol))

- **Run settings.** `config/arm-b-p2.toml` sets Claude Opus 5.5 (`claude-opus-5-5`, line 11), `group_size = 20` and `merge_size = 40` (lines 15–16), `pool_sample = 198` (line 19), and `cap_usd = 4.0` (line 22), matching “The arms” in `preregistrations/phase2/2026-12-17-draft.md`. The `[anchors]` table (lines 24–26) names `NFBLH-1.md` as the high anchor and `TGRPP-1.md` as the low anchor. These are configured cache references, not files verified in the repository.
- **Batch restriction.** `RunConfig.load` in `src/transitsieve/arms/b.py` (lines 122–130) requires `--batch` for a file containing `{batch}`, rejects `--batch` for a file without that placeholder, and checks `phase2.is_phase2(batch)` before substitution. `PHASE2_BATCHES` in `src/transitsieve/phase2/budget.py` permits only `p2-1` through `p2-8` and `p2-r1`; `test_the_budget_knows_the_drawn_batches` in `tests/test_phase2.py` checks that the set matches the draw and its replacement.
- **Digest.** script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`: `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. It matches “The arms” in `preregistrations/phase2/2026-12-17-draft.md` (lines 92–96).
- **Regression test.** `test_the_phase2_run_file_is_the_preregistered_one` in `tests/test_arm_b.py` (lines 483–496) loads the actual file with `p2-3` and checks the expanded identifiers, model, sizes, sample, cap, and anchor basenames. It also checks refusal when the batch is omitted or is `dev-k5`.

### Open decisions (non-blocking)

1. **Loader boundary coverage:** Add cases to `test_the_phase2_run_file_is_the_preregistered_one` in `tests/test_arm_b.py` that accept `p2-1`, `p2-8`, and `p2-r1`, and reject `p2-9` and `p2-r2`. The current loader enforces the explicit allowlist, whose membership is checked in `tests/test_phase2.py`.
2. **Byte-level regression coverage:** Assert the preregistered SHA-256 in the same `tests/test_arm_b.py` test. Its parsed-value assertions would not catch a comment edit that changes the digest; script:s93586c38 confirms the pinned bytes independently.

**resolved** — The pinned run file matches the preregistered settings and digest, the loader restricts it to the nine allowed batches, and the named test protects the loaded settings and exercises both a missing batch and a disallowed batch.
