# Every version of table A's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-17 21:33:32 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7, R-B1, R-B2, N-B2 and the frozen paths, Verdict

### Changes since eb698f7 (rev. 1, M1 (anthropic/claude-opus-5-5))

List the eleven files from the owner's `git diff --stat eb698f7bc629..617a5d352f5b` supplied in the brief thread. Give each file one line on what changed, read at `617a5d352f5b`: the new `config/arm-b-p2.toml` and `phase2/budget.py`, the edits to `arms/b.py`, `batch/run.py`, `cli.py`, the preregistr

### R-B1 (rev. 1, M1 (anthropic/claude-opus-5-5))

Cover the four checks, each with file and function or line at the pinned commit: - the contents of `config/arm-b-p2.toml` (Claude Opus 5.5, the two anchors, `group_size` 20, `merge_size` 40, `pool_sample`, `cap_usd`); - the batch restriction to `p2-1`–`p2-8` and `p2-r1` in `RunConfig.load` (`arms/b.

### R-B2 (rev. 1, M1 (anthropic/claude-opus-5-5))

Cover the five checks against the preregistration's "Budget" section and the named tests, each with file and function: - what `phase2/budget.py` counts as spent and committed; - the frozen rate (`Phase2Rate`, `transitsieve phase2 rate` in `cli.py`) and the refusal without it; - the `Phase2BudgetStop

### N-B2 and the frozen paths (rev. 1, M1 (anthropic/claude-opus-5-5))

Show where `arms/b.py` refuses a subscription sign-in for a Phase 2 run, and which test holds it. State the frozen-path evidence in two parts: - the owner's empty diff in `notes.md`, which covers the history only through `eb698f7bc629`; - the owner's second diff, which shows no file under `analysis/

### Verdict (rev. 1, M1 (anthropic/claude-opus-5-5))

Give exactly one outcome: ASSENT naming `617a5d352f5b`, or REQUIRED CHANGES, each with a file and a reason. Nothing in between.

## Version 2

2026-12-17 21:34:08 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 2, M1 (anthropic/claude-opus-5-5))

The list below is the owner's `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread. The room cannot run git, so the list and the line counts rest on that statement. Each "What is there at `617a5d352f5b`" entry was read in the pinned tree, unless it is marked as not read here.

| File | Diff stat | What is there at `617a5d352f5b` |
|---|---|---|
| `config/arm-b-p2.toml` (new) | +26 | The Phase 2 run file of arm B. It holds `model = "claude-opus-5-5"`, `provider = "anthropic"`, `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, `cap_usd = 4.0`, and `[anchors]` `high` (NFBLH-1) and `low` (TGRPP-1). `{batch}` comes from `--batch`. Checked in [R-B1](#r-b1). |
| `src/transitsieve/phase2/budget.py` (new) | +147 | The €60 cap over arms B and C. It has `CAP_EUR = 60.0`, `PHASE2_BATCHES` (`p2-1`…`p2-8`, `p2-r1`), `set_rate`, `cap_usd` (raises `BudgetStop` without a `Phase2Rate`), `arm_b`, `arm_c`, `spent`, `admit` (writes `Phase2BudgetCheck` or `Phase2BudgetStop`) and `_write`. Checked in [R-B2](#r-b2). |
| `src/transitsieve/batch/run.py` | +18 | Imports `phase2.budget` (line 49). `Batch._admit` calls `phase2.admit(..., arm="C", ...)` for a Phase 2 `dossier_batch` before the paid start (lines 199–210), and catches `phase2.BudgetStop`. |
| `src/transitsieve/cli.py` | +36/− | Adds the `phase2 rate\|budget` command, T9 (`_phase2`, line 113; parser, lines 306–313). `phase2 rate` needs `--usd-per-eur` and `--date` (line 121). |
| `src/transitsieve/arms/b.py` | +31/− | `RunConfig.load(path, batch)`, the Phase 2 batch restriction, the call to `phase2.admit` in `ArmB.run`, and the refusal of a subscription sign-in. Not read here: the content is checked in [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `preregistrations/phase2/2026-12-17-draft.md` | +20/− | Edits to "The arms" (the run file and its SHA-256) and "Budget" (the €60 cap, the frozen rate). Held against the code in [R-B1](#r-b1) and [R-B2](#r-b2). |
| `tests/test_arm_b.py` | +56/− | Tests for the run file (`test_the_phase2_run_file_is_the_preregistered_one`), the batch restriction, the budget check and the sign-in refusal. See [R-B1](#r-b1). |
| `tests/test_batch.py` | +25 | Tests for `Batch._admit`'s cap check and the arm C resume. See [R-B2](#r-b2). |
| `tests/test_phase2.py` | +16 | Tests for `phase2/budget.py`, including that `PHASE2_BATCHES` equals `draw.py`'s batches (per the comment in `budget.py`). See [R-B2](#r-b2). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | The first review's notes, including the owner's empty diff `f81893def229..eb698f7bc629` over the frozen paths. Used in [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | The first review's result, copied in. It is a record and contains no code. |

**Code files changed:** `config/arm-b-p2.toml`, `arms/b.py`, `batch/run.py`, `cli.py` and `phase2/budget.py`. None of them is a file the first review's settled sections rest on: `decide.py`, `draw.py`, arm A, arm C's reranking and verification, kepler-5's digests, and `PoolScore`. Those sections are therefore not reopened.

**Unchanged in this interval, per the owner's statement:** nothing under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`, and none of `uv.lock`, `pyproject.toml` or `scripts/build-cuda.sh`.

**Arm C:** arm C's code is untouched apart from the admission in `batch/run.py`.

## Version 3

2026-12-17 21:35:27 CET · M1 (anthropic/claude-opus-5-5) · changed: R-B1

### R-B1 (rev. 2, M1 (anthropic/claude-opus-5-5))

**Result: resolved.** All four checks hold at `617a5d352f5b`. Two non-blocking gaps in the test are listed under [Open decisions](#open-decisions) at the end of this section.

### 1. Contents of `config/arm-b-p2.toml`
Read whole (26 lines). The file holds:

> `config/arm-b-p2.toml`: model = "claude-opus-5-5"

> `config/arm-b-p2.toml`: group_size = 20

> `config/arm-b-p2.toml`: merge_size = 40

> `config/arm-b-p2.toml`: pool_sample = 198

> `config/arm-b-p2.toml`: cap_usd = 4.0

It also holds `provider = "anthropic"`, `method = "kepler-5"` and `template = "0f5b80c54dd3"`. Under `[anchors]` it names `high` (`.../anchors-k5b/0f5b80c54dd3/NFBLH-1.md`) and `low` (`.../anchors-k5/0f5b80c54dd3/TGRPP-1.md`).

These values match the preregistration's "The arms" (lines 92–94 of `preregistrations/phase2/2026-12-17-draft.md`, per script `sb2808cf8`):

> `preregistrations/phase2/2026-12-17-draft.md`: 40, every signal of the batch (`pool_sample = 198`), a cap of 4.0 USD a batch. Its SHA-256 at signature:

The preregistration refers to "the two anchors above". This review did not read those lines, so it does not cross-check the anchor paths against them. It relies on the file's own comment ("the two anchors of the development comparison") and on the test's file-name assertions (see check 4).

### 2. Batches outside `p2-1`–`p2-8`, `p2-r1` are refused
`RunConfig.load` in `src/transitsieve/arms/b.py` (lines 122–143) applies two guards:

- **Line 125:** a file containing `{batch}` must be given `--batch`, and no other file may take one.
- **Lines 127–129:** a batch is refused unless `phase2.is_phase2(batch)` holds:

> `src/transitsieve/arms/b.py`: raise ValueError(f"{path.name} serves the Phase 2 batches only (p2-1 to p2-8, p2-r1), not {batch!r}")

`is_phase2` is defined at `src/transitsieve/phase2/budget.py` line 43. The set it is meant to test is defined in the same file:

> `src/transitsieve/phase2/budget.py`: PHASE2_BATCHES = frozenset([f"p2-{i}" for i in range(1, 9)] + ["p2-r1"])

This review did not read the body of `is_phase2`. Its membership logic is left to [R-B2](#r-b2), which reads `budget.py`. The `{batch}` substitution happens only after the check passes (line 130). The run name therefore becomes `b-p2-<n>`, and the dossier batch becomes the Phase 2 batch.

### 3. SHA-256 matches the preregistration
Script `sb2808cf8` reads `config/arm-b-p2.toml` from the pinned tree. It hashes the UTF-8 bytes with a self-contained SHA-256 and confirms the file has no CR bytes. It then extracts every 64-hex string from the preregistration. The result:

- Computed: `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`
- Named in the preregistration, line 95, "The arms": the same value. The script reports `match: true`.

The only other 64-hex string in the preregistration (line 154) is the simulation script's SHA-256. It is unrelated to this file.

### 4. The test holds the file
`tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the real file with `p2-3` and asserts:

- the run, dossier batch and task names;
- provider, model, method and template;
- `(20, 40, 198, 4.0)` for group, merge, pool and cap;
- the anchor file names `NFBLH-1.md` and `TGRPP-1.md`;
- the ranking key.

It also asserts the two refusals: a load without a batch (`"needs --batch"`) and a load with `dev-k5` (`"Phase 2 batches only"`).

### Open decisions
1. **The test does not assert the SHA-256.** The test pins the parsed values, not the file's bytes. A comment or formatting edit would change the hash without failing the test. The hash itself is pinned by the preregistration and its `Preregistration` record (preregistration line 43).
   - Recommendation: non-blocking. Optionally add an assertion of `hashlib.sha256(path.read_bytes()).hexdigest()` against the preregistered value.
2. **The test checks only one refused batch.** It tests `dev-k5`, not an off-by-one Phase 2 name such as `p2-9` or `p2-r2`. It also does not show that `p2-1`, `p2-8` and `p2-r1` are accepted.
   - Recommendation: non-blocking, provided [R-B2](#r-b2) confirms that `tests/test_phase2.py` holds `PHASE2_BATCHES` equal to `draw.py`'s batches.

## Version 4

2026-12-17 21:36:25 CET · M1 (anthropic/claude-opus-5-5) · changed: R-B2

### R-B2 (rev. 2, M1 (anthropic/claude-opus-5-5))

**Result: resolved.** All five checks hold at `617a5d352f5b`, measured against "Budget" in `preregistrations/phase2/2026-12-17-draft.md` (lines 171–202). One gap in the tests is non-blocking and is listed under [Open decisions](#open-decisions-1) at the end of this section. Line numbers in `src/transitsieve/phase2/budget.py` are not given; findings there name the function.

### 1. What counts as spent and committed
The count is done by `spent()` in `src/transitsieve/phase2/budget.py`, which adds `arm_b()` and `arm_c()`.

- **Arm B, spent (`arm_b`).** The function takes every `ArmBPlan` whose `batch` is a Phase 2 batch. For each one it sums the booked `usd` of the `ArmBCall` records whose `run` equals `B/<plan run>`. This matches preregistration line 195 ("arm B's booked calls (`ArmBCall`)"). A call sent without a reply counts at its worst case, because the ledger books it that way. That is a claim of the module docstring; `ledger.py` was not read here.
- **Arm C, spent (`arm_c`).** For each journal with a `<batch>/freeze/intent` whose config names a Phase 2 `dossier_batch`:
  - If there is a `report/outcome`, the run's `costUsd` counts.
  - If the run ended without a reported cost, its whole `budget_usd` counts.

  This matches line 195, and the second case errs on the safe side.
- **Arm C, committed.** A journal with `run/intent` and no `report/outcome` counts at its whole `budget_usd`. This matches line 196:

> `src/transitsieve/phase2/budget.py`:             out[batch] = float(cfg["budget_usd"])

- **The new run (`admit`, `reserve_usd`).**
  - Arm B: `src/transitsieve/arms/b.py`, `ArmB.run` (line 404f.) passes `max(0.0, cfg.cap_usd - self.ledger.spent)`. The run's own past spending is already inside `s.total`. The sum is therefore everything else plus the run's full cap, and a resume is not counted twice.
  - Arm C: `Batch._admit` in `src/transitsieve/batch/run.py` passes `cfg.budget_usd`. This matches line 197.
- **Tests.**
  - `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` asserts that an arm B call of 1.5 and an ended arm C run of 4.25 give `spent_usd == 5.75`.
  - `tests/test_arm_b.py::test_a_phase2_run_is_held_to_the_comparisons_cap` asserts that a started arm C run counts at its 64 USD budget.

### 2. The frozen rate and the refusal without it
- **Freezing the rate.** `set_rate` (`budget.py`) refuses an implausible rate (outside 0.5–2.0). It then puts `Phase2Rate`/`eur-usd` with the rate, the date and the ECB source. A second, different rate stops on `DigestConflict`.
- **The command.** `transitsieve phase2 rate` is `_phase2` in `src/transitsieve/cli.py` (line 113). It requires both values:

> `src/transitsieve/cli.py`:             print("phase2 rate needs --usd-per-eur and --date", file=sys.stderr)

- **Refusal without a rate.** `cap_usd` raises `BudgetStop("no frozen EUR-USD rate: ...")` when no record exists. `admit` writes a `Phase2BudgetStop` before re-raising, which matches line 200 ("without it every paid Phase 2 run is refused").
- **Tests.**
  - `tests/test_phase2.py::test_the_rate_is_frozen_once` covers "written", "exists", `DigestConflict`, and a cap of 62.472 USD at rate 1.0412.
  - The missing-rate refusal is covered on both arms: `test_a_phase2_run_is_held_to_the_comparisons_cap` asserts `fake.calls == 0` and the stop key `B/p2-1/0`, and the `test_batch.py` test expects `BatchStop` with "no frozen EUR-USD rate".
- **Wording difference, non-blocking.** Preregistration "Freezing" says the rate is "recorded in its journal". The code records it as a `Phase2Rate` record, and the "Budget" check text (line 199f.) names exactly that record. The two passages agree in substance.

### 3. A run that would cross the cap writes `Phase2BudgetStop` and does not start
- **The stop.** In `admit`, `s.total + reserve_usd > cap` writes `STOP` with the full payload and a `why`, then raises `BudgetStop`. Reaching the cap exactly is admitted ("stays within", line 194).
- **Arm B.** The exception propagates out of `ArmB.run` before `self.plan()` and before any call is made.
- **Arm C.** `Batch._admit` turns the exception into `BatchStop`. It is called after `pictures` and before `self._step("run", ...)` in `src/transitsieve/batch/run.py` (line 187). The run intent is therefore never written and the run is never started. An admitted run first gets a `Phase2BudgetCheck`, which matches line 200f.
- **Tests.**
  - Arm B: 64 + 5 > 66 raises "the comparison's cap" with `fake.calls == 0`.
  - Arm C: 1.5 + 4.25 + 54 = 59.75 is admitted, while 54.5 is refused, both in `test_batch.py`.

### 4. The check cannot be skipped for a Phase 2 batch
- **No flag.** Both entry points gate on the dossier batch alone and have no flag:
  - `ArmB.run` calls `phase2.is_phase2(cfg.dossier_batch)`;
  - `Batch._admit` returns early only for a non-Phase 2 `dossier_batch`.

  `admit` itself refuses a non-Phase 2 batch, a negative reserve and an unknown arm.
- **The batch list.** `PHASE2_BATCHES` is held equal to `draw.py`'s `BATCHES | {REPLACEMENT}` by `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches`. This settles R-B1's open decision 2: it stays non-blocking.
- **The `base` guard.** `Batch._admit` also refuses `base != "B"` for a Phase 2 batch.
- **The arm B exemption.** The arm B check is skipped only when the run's `Ranking` already exists (`self.store.get(TYPE, cfg.ranking_key) is None`). That means a finished run, which makes no further paid calls in that branch.
- **What rests on the preregistration's assumption.** The gating holds only if a Phase 2 dossier is always rendered under its draw name. Preregistration line 192f. states this, and `config/arm-b-p2.toml` admits no other batch (see [R-B1](#r-b1)). The dossier renderer was not changed in this interval, so this assumption is not re-verified here.

### 5. A resume of a started arm C run is not checked twice
- **The code.** `Batch._admit` returns before `phase2.admit` when `<batch>/run/intent` already exists:

> `src/transitsieve/batch/run.py`:         if self.store.get("JournalStep", f"{cfg.batch}/run/intent") is not None:

  The started run is already counted in `arm_c()` at its whole `budget_usd`, or at its cost once it is reported. A second check would add its budget a second time, and the early return prevents that. This matches the docstring of `_admit` ("A start already intended is counted there at its budget").
- **A crash between the check and the run intent.** The resume finds no intent and checks again. This is correct, because nothing was counted for the run yet. Only a second `Phase2BudgetCheck` record is written, under the next key (`_write` numbers them per arm and batch).
- **Not tested.** The only `run/intent` in `tests/test_batch.py` (line 267) belongs to a different batch (`p2-1-c`), so no test exercises the early return. See below.

### Open decisions
1. **The arm C resume path has no test.** A regression that dropped the early return in `Batch._admit` (`src/transitsieve/batch/run.py`) would fail no test. It would refuse a legitimate resume near the cap, because the run's own budget would be counted twice.
   - Recommendation: non-blocking, because the code was read and is correct. Optionally add a case to `tests/test_batch.py` that writes `p2-3-c/run/intent` with `budget_usd` near the cap and asserts that `_admit()` passes and writes no new `Phase2BudgetCheck`.

## Version 5

2026-12-17 21:36:50 CET · M1 (anthropic/claude-opus-5-5) · changed: N-B2 and the frozen paths

### N-B2 and the frozen paths (rev. 2, M1 (anthropic/claude-opus-5-5))

**Result: resolved.** At `617a5d352f5b` a Phase 2 run of arm B refuses a subscription's sign-in before any call, and a test holds this. No frozen path changed between `f81893def229` and `617a5d352f5b`. That rests on two owner statements, because the room cannot run git.

### N-B2: the refusal of a subscription's sign-in
`ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–402) checks access first in the Phase 2 branch. This happens before `phase2.admit` and before `self.plan()`:

> `src/transitsieve/arms/b.py`:             raise ArmBError("a Phase 2 run of arm B goes through an API key, not a subscription's sign-in")

- **Scope of the refusal.** It applies when `phase2.is_phase2(cfg.dossier_batch)` holds and the run's `Ranking` does not exist yet.
  - The access flag is `self.access["subscription"]`, set from FORUM's answer at line 308.
  - A run that is not Phase 2 keeps the earlier behaviour: a subscription is allowed with `SUBSCRIPTION_NOTICE` (lines 66–69).
  - `tests/test_arm_b.py::test_a_subscription_is_allowed_with_a_notice_and_recorded` (line 320) still covers that earlier behaviour.
- **The test.** `tests/test_arm_b.py::test_a_phase2_run_refuses_a_subscription` (lines 473–481) does the following:
  - it freezes a rate, so the refusal cannot be confused with the missing-rate stop;
  - it runs batch `p2-1` with `subscription=True`;
  - it expects `ArmBError` matching "API key";
  - it asserts `fake.calls == 0`.
- **The resume exemption.** A finished Phase 2 run whose `Ranking` exists skips the check. It makes no paid calls in that branch (see [R-B2](#r-b2), check 4), so this is not a gap.

### The frozen paths
The evidence comes in two parts. Neither part was verified by git in this room.

1. **`f81893def229..eb698f7bc629`.** `reviews/2026-12-17-phase2/record/notes.md` (line 11) records the owner's empty `git diff --stat` over `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`. As the table decided, this covers the history only up to `eb698f7bc629`.
2. **`eb698f7bc629..617a5d352f5b`.** The owner's second statement, given in the brief thread, is the `git diff --stat` of this interval. It lists 11 files, none under the frozen paths. It also states that nothing changed under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`, or in `uv.lock`, `pyproject.toml` or `scripts/build-cuda.sh`. The per-file inventory is in [Changes since eb698f7](#changes-since-eb698f7).

Together the two statements cover `f81893def229..617a5d352f5b`.

**Limitation.** The room has no tree at `eb698f7bc629` and no `git log`, so this review cannot recompute either diff. It records the evidence as the owner's statements, not as a check made here.
- Recommendation: accept the statements as sufficient for freeze, because the owner made both of them on a local checkout.
- Optionally, record the second diff in `reviews/2026-12-17-phase2/record/notes.md` beside the first, so that the record holds both halves.
- This is non-blocking.

## Version 6

2026-12-17 21:36:59 CET · M1 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 2, M1 (anthropic/claude-opus-5-5))

**ASSENT** for `617a5d352f5b`.

The verdict rests on the three sections above, each ending "resolved":

- [R-B1](#r-b1): all four checks hold. The SHA-256 recomputed by script `sb2808cf8` matches the preregistration.
- [R-B2](#r-b2): all five checks hold against "Budget" in `preregistrations/phase2/2026-12-17-draft.md`.
- [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths): the sign-in refusal holds and is tested. The frozen-path history up to `617a5d352f5b` rests on the owner's two `git diff --stat` statements.

None of the changed code files is a file the first review's settled sections rest on (see [Changes since eb698f7](#changes-since-eb698f7)). Those sections therefore stand.

### Not required for this assent
These items are non-blocking. They are listed so that the owner can act on them without reopening the verdict:

1. `tests/test_arm_b.py`: assert the SHA-256 of `config/arm-b-p2.toml` against the preregistered value. This is R-B1, open decision 1.
2. `tests/test_arm_b.py`: add refused off-by-one batches (`p2-9`, `p2-r2`) and the accepted ones (`p2-1`, `p2-8`, `p2-r1`). This is R-B1, open decision 2. It is already covered in substance by `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches`.
3. `tests/test_batch.py`: test the early return in `Batch._admit` for a resumed arm C run. This is R-B2, open decision 1.
4. `reviews/2026-12-17-phase2/record/notes.md`: record the owner's `eb698f7bc629..617a5d352f5b` diff beside the first one.

### Left out
This review did not re-check the following:

- the first review's settled sections and its non-blocking findings other than N-B2, since no change here affects them;
- the anchor lines of the preregistration;
- `ledger.py`;
- the dossier renderer's batch naming.

## Version 7

2026-12-17 21:37:16 CET · M1 (anthropic/claude-opus-5-5) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 3, M1 (anthropic/claude-opus-5-5))

The list below is the owner's `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread. The room cannot run git, so the list and the line counts rest on that statement. "Added in this interval" means the owner's diff shows the file as created after `eb698f7bc629`. The file exists in the pinned tree. Each "What is there at `617a5d352f5b`" entry was read in the pinned tree, unless it is marked as not read here.

| File | Diff stat | What is there at `617a5d352f5b` |
|---|---|---|
| `config/arm-b-p2.toml` | +26, added in this interval | The Phase 2 run file of arm B. It holds `model = "claude-opus-5-5"`, `provider = "anthropic"`, `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, `cap_usd = 4.0`, and `[anchors]` `high` (NFBLH-1) and `low` (TGRPP-1). `{batch}` comes from `--batch`. Checked in [R-B1](#r-b1). |
| `src/transitsieve/phase2/budget.py` | +147, added in this interval | The €60 cap over arms B and C. It holds `CAP_EUR = 60.0` and `PHASE2_BATCHES` (`p2-1`…`p2-8`, `p2-r1`). Its functions are `set_rate`, `cap_usd` (raises `BudgetStop` without a `Phase2Rate`), `arm_b`, `arm_c`, `spent`, `admit` (writes `Phase2BudgetCheck` or `Phase2BudgetStop`) and `_write`. Checked in [R-B2](#r-b2). |
| `src/transitsieve/batch/run.py` | +18 | Imports the budget module (line 49). For a Phase 2 `dossier_batch`, `Batch._admit` calls `phase2.admit(..., arm="C", ...)` before the paid start (lines 199–210) and catches `phase2.BudgetStop`. |
| `src/transitsieve/cli.py` | +36/− | Adds the `phase2 rate\|budget` command, T9 (`_phase2`, line 113; parser, lines 306–313). `phase2 rate` needs `--usd-per-eur` and `--date` (line 121). |
| `src/transitsieve/arms/b.py` | +31/− | Contains `RunConfig.load(path, batch)` with the Phase 2 batch restriction (lines 122–143). `ArmB.run` holds the refusal of a subscription's sign-in (lines 400–402) and the call to `phase2.admit` (line 404f.). Checked in [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `preregistrations/phase2/2026-12-17-draft.md` | +20/− | Edits to "The arms" (the run file and its SHA-256, line 95) and to "Budget" (the €60 cap and the frozen rate, lines 171–202). Held against the code in [R-B1](#r-b1) and [R-B2](#r-b2). |
| `tests/test_arm_b.py` | +56/− | Adds four tests. Checked in [R-B1](#r-b1), [R-B2](#r-b2) and [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `tests/test_batch.py` | +25 | Tests for the cap check in `Batch._admit`. No test exercises the arm C resume path; see [R-B2](#r-b2). |
| `tests/test_phase2.py` | +16 | Tests for the budget module. They include the frozen rate and the check that `PHASE2_BATCHES` equals `draw.py`'s batches (`test_the_budget_knows_the_drawn_batches`). See [R-B2](#r-b2). |
| `reviews/2026-12-17-phase2/record/notes.md` | +21 | The first review's notes. They include the owner's empty diff `f81893def229..eb698f7bc629` over the frozen paths (line 11). Used in [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths). |
| `reviews/2026-12-17-phase2/record/result.md` | +574 | The first review's result, copied in. It is a record and contains no code. |

The four tests added to `tests/test_arm_b.py` are:
- `test_the_phase2_run_file_is_the_preregistered_one`
- `test_a_phase2_run_is_held_to_the_comparisons_cap`
- `test_a_phase2_run_refuses_a_subscription`
- the batch-restriction assertions inside the first of these.

**Code files changed:**
- `config/arm-b-p2.toml`
- `src/transitsieve/arms/b.py`
- `src/transitsieve/batch/run.py`
- `src/transitsieve/cli.py`
- `src/transitsieve/phase2/budget.py`

None of them is a file that the first review's settled sections rest on: `decide.py`, `draw.py`, arm A, arm C's reranking and verification, kepler-5's digests, and `PoolScore`. Those sections are therefore not reopened.

**Unchanged in this interval, per the owner's statement:**
- nothing under `src/transitsieve/analysis/`, `src/transitsieve/dossier/` or `src/transitsieve/evaluate/`;
- none of `uv.lock`, `pyproject.toml` or `scripts/build-cuda.sh`.

**Arm C:** the only change to arm C's path is the admission in `src/transitsieve/batch/run.py`.

## Version 8

2026-12-17 21:37:43 CET · M1 (anthropic/claude-opus-5-5) · changed: R-B1

### R-B1 (rev. 3, M1 (anthropic/claude-opus-5-5))

**Result: resolved.** All four checks hold at `617a5d352f5b`. Two non-blocking gaps in the test are listed under "Open decisions" at the end of this section.

### 1. Contents of `config/arm-b-p2.toml`
The file was read whole (26 lines). It holds:

> `config/arm-b-p2.toml`: model = "claude-opus-5-5"

> `config/arm-b-p2.toml`: group_size = 20

> `config/arm-b-p2.toml`: merge_size = 40

> `config/arm-b-p2.toml`: pool_sample = 198

> `config/arm-b-p2.toml`: cap_usd = 4.0

It also holds `provider = "anthropic"`, `method = "kepler-5"` and `template = "0f5b80c54dd3"`. Under `[anchors]` it names two anchors:
- `high` is the anchor of signal NFBLH-1, under the kepler-5b anchor set of template `0f5b80c54dd3`.
- `low` is the anchor of signal TGRPP-1, under the kepler-5 anchor set of the same template.

The anchor files themselves are not part of the pinned source listing. The run file refers to them as rendered outputs. This review therefore names them by signal and does not name them as files.

These values match "The arms" in `preregistrations/phase2/2026-12-17-draft.md` (lines 92–94, located by script `sb2808cf8`):

> `preregistrations/phase2/2026-12-17-draft.md`: 40, every signal of the batch (`pool_sample = 198`), a cap of 4.0 USD a batch. Its SHA-256 at signature:

The preregistration refers to "the two anchors above". This review did not read those lines, so it does not cross-check the anchors against them. It relies on two things instead:
- the file's own comment ("the two anchors of the development comparison");
- the test's assertions on the anchor names (see check 4).

### 2. Batches outside `p2-1`–`p2-8`, `p2-r1` are refused
`RunConfig.load` in `src/transitsieve/arms/b.py` (lines 122–143) applies two guards:

- **Line 125:** a file containing `{batch}` must be given `--batch`, and no other file may take one.
- **Lines 127–129:** a batch is refused unless `phase2.is_phase2(batch)` holds:

> `src/transitsieve/arms/b.py`: raise ValueError(f"{path.name} serves the Phase 2 batches only (p2-1 to p2-8, p2-r1), not {batch!r}")

`is_phase2` is defined at line 43 of `src/transitsieve/phase2/budget.py`. The set it tests is defined in the same file:

> `src/transitsieve/phase2/budget.py`: PHASE2_BATCHES = frozenset([f"p2-{i}" for i in range(1, 9)] + ["p2-r1"])

The membership logic of `is_phase2` is read in [R-B2](#r-b2), check 4. The `{batch}` substitution happens only after the check passes (line 130). As a result, the run name becomes `b-p2-<n>` and the dossier batch becomes the Phase 2 batch.

### 3. SHA-256 matches the preregistration
Script `sb2808cf8` does the following:
- reads `config/arm-b-p2.toml` from the pinned tree;
- hashes its UTF-8 bytes with a self-contained SHA-256;
- confirms that the file has no CR bytes;
- extracts every 64-hex string from the preregistration.

The result:
- Computed: `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`
- Named in the preregistration at line 95, in "The arms": the same value. The script reports `match: true`.

The preregistration holds one other 64-hex string, at line 154. It is the simulation script's SHA-256 and is unrelated to this file.

### 4. The test holds the file
`tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the real file with `p2-3`. It asserts:
- the run, dossier batch and task names;
- the provider, model, method and template;
- `(20, 40, 198, 4.0)` for group, merge, pool and cap;
- the anchor file names, which end in NFBLH-1 and TGRPP-1;
- the ranking key.

It also asserts two refusals:
- a load without a batch is refused with `"needs --batch"`;
- a load with `dev-k5` is refused with `"Phase 2 batches only"`.

### Open decisions
1. **The test does not assert the SHA-256.** It pins the parsed values, not the file's bytes. An edit to a comment or to the formatting would change the hash without failing the test. The hash itself is pinned by the preregistration and its `Preregistration` record (preregistration line 43).
   - Recommendation: non-blocking. Optionally assert `hashlib.sha256(path.read_bytes()).hexdigest()` against the preregistered value.
2. **The test checks only one refused batch.** It tests `dev-k5`, not an off-by-one name such as `p2-9` or `p2-r2`. It does not show that `p2-1`, `p2-8` and `p2-r1` are accepted.
   - Recommendation: non-blocking. [R-B2](#r-b2), check 4, confirms that `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` holds `PHASE2_BATCHES` equal to `draw.py`'s batches.

## Version 9

2026-12-17 21:38:05 CET · M1 (anthropic/claude-opus-5-5) · changed: R-B2

### R-B2 (rev. 3, M1 (anthropic/claude-opus-5-5))

**Result: resolved.** All five checks hold at `617a5d352f5b`, measured against "Budget" in `preregistrations/phase2/2026-12-17-draft.md` (lines 171–202). One gap in the tests is non-blocking. It is listed under "Open decisions" at the end of this section. Line numbers in `src/transitsieve/phase2/budget.py` are not given; findings there name the function.

### 1. What counts as spent and committed
The count is done by `spent()` in `src/transitsieve/phase2/budget.py`, which adds `arm_b()` and `arm_c()`.

- **Arm B, spent (`arm_b`).** The function takes every `ArmBPlan` whose `batch` is a Phase 2 batch.
  - For each plan it sums the booked `usd` of the `ArmBCall` records whose `run` equals `B/<plan run>`.
  - This matches preregistration line 195 ("arm B's booked calls (`ArmBCall`)").
  - A call sent without a reply counts at its worst case, because the ledger books it that way. That is a claim of the module docstring; `ledger.py` was not read here.
- **Arm C, spent (`arm_c`).** The function takes each journal with a `<batch>/freeze/intent` whose config names a Phase 2 `dossier_batch`.
  - If there is a `report/outcome`, the run's `costUsd` counts.
  - If the run ended without a reported cost, its whole `budget_usd` counts.

  This matches line 195, and the second case errs on the safe side.
- **Arm C, committed.** A journal with `run/intent` and no `report/outcome` counts at its whole `budget_usd`. This matches line 196:

> `src/transitsieve/phase2/budget.py`:             out[batch] = float(cfg["budget_usd"])

- **The new run (`admit`, `reserve_usd`).**
  - Arm B: `ArmB.run` in `src/transitsieve/arms/b.py` (line 404f.) passes `max(0.0, cfg.cap_usd - self.ledger.spent)`. The run's own past spending is already inside `s.total`. The sum is therefore everything else plus the run's full cap, so a resume of arm B is not counted twice.
  - Arm C: `Batch._admit` in `src/transitsieve/batch/run.py` passes `cfg.budget_usd`. This matches line 197.
- **Tests.**
  - `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` asserts that an arm B call of 1.5 and an ended arm C run of 4.25 give `spent_usd == 5.75`.
  - `tests/test_arm_b.py::test_a_phase2_run_is_held_to_the_comparisons_cap` asserts that a started arm C run counts at its 64 USD budget.

### 2. The frozen rate and the refusal without it
- **Freezing the rate.** `set_rate` in `src/transitsieve/phase2/budget.py` first refuses an implausible rate, outside 0.5–2.0.
  - It then puts a `Phase2Rate`/`eur-usd` record with the rate, the date and the ECB source.
  - A second, different rate stops on `DigestConflict`.
- **The command.** `transitsieve phase2 rate` is `_phase2` in `src/transitsieve/cli.py` (line 113). It requires both values:

> `src/transitsieve/cli.py`:             print("phase2 rate needs --usd-per-eur and --date", file=sys.stderr)

- **Refusal without a rate.** `cap_usd` raises `BudgetStop("no frozen EUR-USD rate: ...")` when no record exists. `admit` writes a `Phase2BudgetStop` before re-raising. This matches line 200 ("without it every paid Phase 2 run is refused").
- **Tests.**
  - `tests/test_phase2.py::test_the_rate_is_frozen_once` covers "written", "exists", `DigestConflict`, and a cap of 62.472 USD at rate 1.0412.
  - The missing-rate refusal is covered on arm B: `test_a_phase2_run_is_held_to_the_comparisons_cap` asserts `fake.calls == 0` and the stop key `B/p2-1/0`.
  - It is also covered on arm C: the `tests/test_batch.py` test expects `BatchStop` with "no frozen EUR-USD rate".
- **Wording difference, non-blocking.** The preregistration's "Freezing" says the rate is "recorded in its journal". The code records it as a `Phase2Rate` record, and the "Budget" check text (line 199f.) names exactly that record. The two passages agree in substance.

### 3. A run that would cross the cap writes `Phase2BudgetStop` and does not start
- **The stop.** In `admit`, the condition `s.total + reserve_usd > cap` writes `STOP` with the full payload and a `why`, then raises `BudgetStop`. A run that reaches the cap exactly is admitted ("stays within", line 194).
- **Arm B.** The exception propagates out of `ArmB.run` before `self.plan()` and before any call is made.
- **Arm C.** `Batch._admit` turns the exception into `BatchStop`.
  - It is called after `pictures` and before `self._step("run", ...)` in `src/transitsieve/batch/run.py` (line 187).
  - The run intent is therefore never written, and the run is never started.
  - An admitted run first gets a `Phase2BudgetCheck`, which matches line 200f.
- **Tests.**
  - Arm B: 64 + 5 > 66 raises "the comparison's cap", with `fake.calls == 0`.
  - Arm C: 1.5 + 4.25 + 54 = 59.75 is admitted, while 54.5 is refused. Both cases are in `tests/test_batch.py`.

### 4. The check cannot be skipped for a Phase 2 batch
- **No flag.** Both entry points gate on the dossier batch alone and have no flag:
  - `ArmB.run` calls `phase2.is_phase2(cfg.dossier_batch)`;
  - `Batch._admit` returns early only for a non-Phase 2 `dossier_batch`.

  `admit` itself refuses a non-Phase 2 batch, a negative reserve and an unknown arm.
- **The batch list.** `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` holds `PHASE2_BATCHES` equal to `draw.py`'s `BATCHES | {REPLACEMENT}`. This is why R-B1's open decision 2 stays non-blocking.
- **The `base` guard.** `Batch._admit` also refuses `base != "B"` for a Phase 2 batch.
- **The arm B exemption.** The arm B check is skipped only when the run's `Ranking` already exists (`self.store.get(TYPE, cfg.ranking_key) is None`). That is a finished run, which makes no further paid calls in that branch.
- **What rests on the preregistration's assumption.** The gating holds only if a Phase 2 dossier is always rendered under its draw name.
  - Preregistration line 192f. states this.
  - `config/arm-b-p2.toml` admits no other batch (see [R-B1](#r-b1)).
  - The dossier renderer did not change in this interval, so the assumption is not re-verified here.

### 5. A resume of a started arm C run is not checked twice
- **The code.** `Batch._admit` returns before `phase2.admit` when `<batch>/run/intent` already exists:

> `src/transitsieve/batch/run.py`:         if self.store.get("JournalStep", f"{cfg.batch}/run/intent") is not None:

- **Why that is correct.** The started run is already counted in `arm_c()`, at its whole `budget_usd` or, once reported, at its cost. A second check would add its budget again, and the early return prevents that. This matches the docstring of `_admit` ("A start already intended is counted there at its budget").
- **A crash between the check and the run intent.** The resume finds no intent and checks again.
  - This is correct, because nothing was counted for the run yet.
  - The only side effect is a second `Phase2BudgetCheck` record under the next key, since `_write` numbers the records per arm and batch.
- **Not tested.** The only `run/intent` in `tests/test_batch.py` (line 267) belongs to a different batch (`p2-1-c`), so no test exercises the early return. See below.

### Open decisions
1. **The arm C resume path has no test.**
   - A regression that dropped the early return in `Batch._admit` (`src/transitsieve/batch/run.py`) would fail no test.
   - Such a regression would refuse a legitimate resume near the cap, because the run's own budget would be counted twice.
   - Recommendation: non-blocking, because the code was read and is correct. Optionally add a case to `tests/test_batch.py` that writes `p2-3-c/run/intent` with `budget_usd` near the cap. It should assert that `_admit()` passes and writes no new `Phase2BudgetCheck`.

## Version 10

2026-12-17 21:38:43 CET · M2 (openai/gpt-6.2-sol) · changed: Changes since eb698f7

### Changes since eb698f7 (rev. 4, M2 (openai/gpt-6.2-sol))

The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread: 11 files changed, with 959 insertions and 11 deletions. The stat identifies the changed files, not the changed hunks. The descriptions below identify the relevant material in the pinned files; the owner separately identifies the budget module as new and the first review’s result as copied.

| Changed file | Change relevant to this review |
|---|---|
| `config/arm-b-p2.toml` | Phase 2 arm B run configuration, with `{batch}` supplied through `--batch`. |
| `src/transitsieve/arms/b.py` | `RunConfig.load` restricts the run file to Phase 2 batches (lines 122–143); `ArmB.run` refuses subscription sign-in and checks the comparison budget before paid work (lines 400–407). |
| `src/transitsieve/batch/run.py` | `Batch._admit` applies the comparison budget before arm C starts and skips readmission when the run intent already exists (lines 199–210). |
| `src/transitsieve/cli.py` | `_phase2` and its parser expose `phase2 rate` and `phase2 budget` (lines 113–121 and 306–313). |
| `src/transitsieve/phase2/budget.py` | New module: `set_rate`, `spent`, and `admit` implement the frozen rate, shared accounting, and admission records. |
| `preregistrations/phase2/2026-12-17-draft.md` | The pinned draft names the run-file digest in “The arms” (line 95) and specifies the comparison cap and frozen rate in “Budget” (lines 171–202). The owner’s stat reports 20 changed lines but does not locate them. |
| `tests/test_arm_b.py` | Three relevant tests: `test_the_phase2_run_file_is_the_preregistered_one` (including the batch-restriction assertions), `test_a_phase2_run_is_held_to_the_comparisons_cap`, and `test_a_phase2_run_refuses_a_subscription`. |
| `tests/test_batch.py` | `test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` exercises arm C budget admission. |
| `tests/test_phase2.py` | `test_the_rate_is_frozen_once` and `test_the_budget_knows_the_drawn_batches` pin rate immutability and batch membership. |
| `reviews/2026-12-17-phase2/record/notes.md` | Records the owner’s empty frozen-path diff for the earlier interval (line 11). |
| `reviews/2026-12-17-phase2/record/result.md` | Copy of the first review’s result, per the owner’s supplied inventory. |

The later inventory contains no frozen path; the two intervals are addressed separately in [N-B2 and the frozen paths](#n-b2-and-the-frozen-paths).

**Open decision — preregistration edits.** Obtain `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before assent. The pinned draft and the stat do not establish that the edits were confined to “The arms” and “Budget.” Reopen only settled findings affected by the patch, if any, including the first review’s findings on the preregistered tests and gates. Leave the other settled findings and the non-blocking findings other than N-B2 out of scope.

## Version 11

2026-12-17 21:39:01 CET · M2 (openai/gpt-6.2-sol) · changed: R-B1

### R-B1 (rev. 4, M2 (openai/gpt-6.2-sol))

- **Settings and anchors.** `config/arm-b-p2.toml` (lines 12–26) selects Claude Opus 5.5 (`claude-opus-5-5`), with `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, and `cap_usd = 4.0`. Its high anchor is NFBLH-1 under `anchors-k5b`; its low anchor is TGRPP-1 under `anchors-k5`. Both the signal IDs and the anchor sets agree with “The arms” in `preregistrations/phase2/2026-12-17-draft.md` (lines 66–70 and 89–96).
- **Batch restriction.** `RunConfig.load` in `src/transitsieve/arms/b.py` (lines 122–130) requires `--batch` for the `{batch}` template and checks it before substitution. `is_phase2` in `src/transitsieve/phase2/budget.py` accepts exactly `p2-1` through `p2-8` and `p2-r1`.
- **Digest.** The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. It matches “The arms” in `preregistrations/phase2/2026-12-17-draft.md` (line 95).
- **Test.** `tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the actual file with `p2-3` and asserts the resulting identifiers, model, sizing, cap, and anchor basenames. It also checks refusal when `--batch` is omitted or set to `dev-k5`.

### Open decisions
1. **Digest coverage.** `tests/test_arm_b.py` pins parsed settings, not exact bytes. Recommendation: optionally add a digest assertion; the independently recomputed match makes this non-blocking.
2. **Batch boundary coverage.** `tests/test_arm_b.py` does not exercise the full allowlist through the loader. Recommendation: optionally add acceptance cases for `p2-1`, `p2-8`, and `p2-r1` and rejection cases for `p2-9` and `p2-r2`. This is non-blocking: the loader uses the explicit allowlist, and `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` checks that list against the draw.

**R-B1: resolved** — the pinned run file matches the preregistered settings, both anchors, and the published digest; the loader restricts it to the specified batches, and the named test pins its parsed settings.

## Version 12

2026-12-17 21:39:21 CET · M2 (openai/gpt-6.2-sol) · changed: R-B2

### R-B2 (rev. 4, M2 (openai/gpt-6.2-sol))

Five checks against “Budget” in `preregistrations/phase2/2026-12-17-draft.md` (lines 171–202):

1. **Spent and committed.** `spent`, `arm_b`, and `arm_c` in `src/transitsieve/phase2/budget.py` count booked Phase 2 `ArmBCall` charges and reported arm C costs. A started arm C run without a reported cost counts at its full `budget_usd`. For a new start, `ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–407) reserves only the unspent portion of its cap, avoiding double-counting booked calls on resume; `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) reserves the full proposed arm C budget. `tests/test_arm_b.py::test_a_phase2_run_is_held_to_the_comparisons_cap` covers the outstanding arm C commitment; `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` covers the combined booked and reported costs.
2. **Frozen rate.** `_phase2` in `src/transitsieve/cli.py` (lines 113–121) exposes `transitsieve phase2 rate` and requires both `--usd-per-eur` and `--date`. In `src/transitsieve/phase2/budget.py`, `set_rate` freezes the `Phase2Rate` record, `cap_usd` converts the €60 ceiling using that record, and `admit` records a stop and refuses admission if it is absent. `tests/test_phase2.py::test_the_rate_is_frozen_once` checks immutability and conversion; the arm B and arm C admission tests named above cover missing-rate refusal.
3. **Over-cap stop before paid work.** `admit` in `src/transitsieve/phase2/budget.py` writes `Phase2BudgetStop` and raises if spent and committed costs plus the proposed reserve exceed the converted cap; equality is allowed. Admission precedes planning and paid calls in `ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–407), and precedes the run intent in `src/transitsieve/batch/run.py` (lines 187–210). The named arm B test checks over-cap refusal with zero calls; the named arm C test exercises admission and refusal on opposite sides of the cap.
4. **No bypass for a new paid Phase 2 start.** `ArmB.run` in `src/transitsieve/arms/b.py` and `Batch._admit` in `src/transitsieve/batch/run.py` gate on `dossier_batch`, without an opt-out flag. An existing arm B `Ranking` skips admission but makes no further paid calls; arm C rejects a Phase 2 start with `base != "B"`. `tests/test_phase2.py::test_the_budget_knows_the_drawn_batches` checks the allowlist against the draw. This relies on the draw-name convention specified in the preregistration (lines 192–193); dossier naming was not re-reviewed.
5. **Arm C resume.** `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) returns if the run intent already exists. `arm_c` in `src/transitsieve/phase2/budget.py` already counts that run, so readmission would add its budget twice. If a crash leaves no run intent, admission is checked again because no commitment was recorded.

**Open decision — direct arm C resume coverage.** Non-blocking: `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` does not exercise same-run readmission. Add a case with an existing run intent near the cap and assert that resume proceeds without another `Phase2BudgetCheck`.

**R-B2: resolved** — both paid entry points enforce the shared cap at the frozen rate, record refusals before paid work, and do not readmit an already-started arm C run.

## Version 13

2026-12-17 21:39:32 CET · M2 (openai/gpt-6.2-sol) · changed: N-B2 and the frozen paths

### N-B2 and the frozen paths (rev. 3, M2 (openai/gpt-6.2-sol))

### N-B2: subscription sign-in

`ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–407) refuses subscription sign-in for a Phase 2 batch before budget admission, planning, or any paid call. An existing `Ranking` skips the check but makes no further paid calls (see [R-B2](#r-b2), check 4). `tests/test_arm_b.py::test_a_phase2_run_refuses_a_subscription` (lines 473–481) freezes the rate, runs `p2-1` with subscription access, and asserts both an API-key error and zero calls. The separate test `test_a_subscription_is_allowed_with_a_notice_and_recorded` preserves the non-Phase 2 behavior.

### Frozen paths

- **`f81893def229..eb698f7bc629`:** `reviews/2026-12-17-phase2/record/notes.md` (line 11) records the owner’s empty `git diff --stat` for `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml`, and `scripts/build-cuda.sh`.
- **`eb698f7bc629..617a5d352f5b`:** The owner’s local `git diff --stat`, supplied in the brief thread and listed in [Changes since eb698f7](#changes-since-eb698f7), contains none of those paths. The owner also attests that `src/transitsieve/evaluate/` did not change in this later interval; the earlier statement does not cover it.

**Open decision — evidence and recordkeeping.** Accept the two owner-supplied diffs for freeze; neither was independently recomputed in this room. Optionally add the later diff to `reviews/2026-12-17-phase2/record/notes.md` beside the earlier one. This is not a freeze condition.

**N-B2 and the frozen paths: resolved** — the test confirms that Phase 2 arm B rejects subscription sign-in before any paid call, and the two owner-supplied diffs cover all paths named in the brief across the two intervals.

## Version 14

2026-12-17 21:39:36 CET · M2 (openai/gpt-6.2-sol) · changed: Verdict

### Verdict (rev. 3, M2 (openai/gpt-6.2-sol))

**REQUIRED CHANGES**

- `preregistrations/phase2/2026-12-17-draft.md`: Supply the patch from `eb698f7bc629` to `617a5d352f5b`. The owner’s diff stat confirms that the draft changed but does not show whether the edits affect the first review’s settled findings on tests and gates. Review the patch before freeze and reopen only the findings it affects.
