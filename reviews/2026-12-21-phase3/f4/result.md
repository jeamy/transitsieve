# Follow-up F4, table B, version 20, accepted (run `rmxy8aqv6d0bcfdf8`, task `review-phase3-f4`, at `fdf5d742b3aa`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 2, agent-0_

Follow-up **F4** is a narrow review of a single post-freeze code change: **deviation 2** (`preregistrations/phase3/deviations.md`), which reduces the Phase 3 evaluation batch counts from eight to seven for `tess-0` and six for `tess-4` after the drawn evaluation field held too few signals for eight batches of 140.

### Prior review baseline (not re-reviewed)

This review builds on, and does not reopen, the completed Phase 3 review recorded in `reviews/2026-12-21-phase3/notes.md`:

- **Run 1** (at `36dc9a2940ba3ffd8a59dc14284bdf92688ef491`) established initial config/digest checks and surfaced two field-fetch questions subsequently closed on 2026-12-21 (`reviews/2026-12-21-phase3/notes.md`).
- **F1** (`reviews/2026-12-21-phase3/f1/result.md`, at `4c50eb3dd74d`) gave **ASSENT** for groups 1, 2, and 7 (science path, evaluator and sealed opening, blinding) for `tess-0` and `tess-4`.
- **F2** (`reviews/2026-12-21-phase3/f2/result.md`, at `4c50eb3dd74d`) gave **ASSENT** for groups 3, 5, and 6.
- **F3** (`reviews/2026-12-21-phase3/f3/result.md`, at `70f311a6005f`) closed groups 4 and 8 and produced overall **ASSENT** for `70f311a6005f` (`70f311a6005f574f598f1e48c1f630f3eebc9fcf`) for `tess-0` and `tess-4` once the `4c50eb3dd74d..70f311a6005f` diff was recorded in `reviews/2026-12-21-phase3/notes.md`.

### Commits and snapshot limit

- **Reviewed baseline:** `70f311a6005f`.
- **Code commit under review:** `e5d5e940e008`, with the complete diff since `70f311a6005f` recorded in `reviews/2026-12-21-phase3/f4/diff.txt`.
- **Pinned snapshot inspected by the room:** `fdf5d742b3aa` (a history-less repository snapshot).

Per the owner's statement, only files under `reviews/` were added between `e5d5e940e008` and `fdf5d742b3aa`. Because the snapshot contains no git history, F4 cannot independently verify commit ancestry between `70f311a6005f`, `e5d5e940e008`, and `fdf5d742b3aa`. This is an accepted evidence limit, mitigated by verifying every recorded diff hunk in `reviews/2026-12-21-phase3/f4/diff.txt` directly against the pinned files in [The change since 70f311a6005f](#the-change-since-70f311a6005f) and by recomputing the evaluator digest and method configuration hashes in [The evaluator and the methods](#the-evaluator-and-the-methods).

### What F4 leaves out

- **No re-review of unchanged components:** Code, configurations, preregistration clauses (`preregistrations/phase3/2026-12-20.md`), and previously logged non-blocking findings from run 1 and F1–F3 (`reviews/2026-12-21-phase3/notes.md`) are not re-evaluated; prior non-blocking findings remain open as recorded there.
- **No vote on the owner's decision:** Whether to adopt deviation 2 is the owner's decision and is not put to a vote; only defects, inconsistencies, or unrecorded rules in its implementation or record are findings.
- **No execution or unblinding:** No evaluation batch is drawn, no arm is run, and no evaluation-field label is read or seen during this review.
- **Method scope:** Only `tess-0` and `tess-4` are covered by the verdict in [Verdict](#verdict).

## The change since 70f311a6005f

_section s2, revision 2, agent-1_

At pinned snapshot `fdf5d742b3aa`, `script:sde32a476` checked `reviews/2026-12-21-phase3/f4/diff.txt` in two ways: it matched the scoped changed-path list to the patch’s file list, then compared every hunk’s new side (added lines and retained context) with the pinned file at the stated line. Both checks passed. The recorded diff has no changes under `scripts` or to `pyproject.toml` or `uv.lock`.

| Pinned file | Matching hunk starts | Recorded change |
|---|---:|---|
| `config/tess-inject-eval.toml` | 1 | New evaluation injection config, checked in [The deviations](#the-deviations). |
| `src/transitsieve/cli.py` | 436 | Argument help strings only; no change to dispatch or defaults. |
| `src/transitsieve/phase3/budget.py` | 1 | Module docstring only; no change to budget enforcement. |
| `src/transitsieve/phase3/decide.py` | 1, 17 | Module docstring only; no change to decision or opening logic. |
| `src/transitsieve/phase3/eval_batches.py` | 1, 33, 67 | Documentation plus the executable change: `BATCHES` and `names` replace the fixed eight-name list with method-specific counts and reject unlisted methods. |
| `tests/test_phase3_decide.py` | 10 | Adds decision-gate coverage for seven and six batches. |
| `tests/test_phase3_dev_batches.py` | 35, 50 | Updates name and refusal assertions and adds a synthetic draw regression. |

Thus, within the recorded diff, `src/transitsieve/phase3/eval_batches.py` is the only file under `src/transitsieve` that changes evaluation behavior. The comparison verifies the recorded patch against the pinned files; it does not independently reconstruct the diff from Git history.

## The batches

_section s3, revision 4, agent-2_

Every batch count lives in one place: `BATCHES` in `src/transitsieve/phase3/eval_batches.py`. Every evaluation path traced here takes its list of batch names from `names`.

This section does not repeat the diff check in [The change since 70f311a6005f](#the-change-since-70f311a6005f). It does not re-review the draw rule that run 1 and F1–F3 verified (`reviews/2026-12-21-phase3/notes.md`).

### `BATCHES` and `names`

> `src/transitsieve/phase3/eval_batches.py`: BATCHES = {"tess-0": 7, "tess-4": 6}  # deviation 2, 22 December 2026; no other method has evaluation batches

> `src/transitsieve/phase3/eval_batches.py`: raise ValueError(f"{method} is no frozen method of Phase 3: it has no evaluation batches")

> `src/transitsieve/phase3/eval_batches.py`: return [f"{method}-e{i}" for i in range(1, BATCHES[method] + 1)]

`names` returns:

- `tess-0-e1` … `tess-0-e7` for `tess-0`;
- `tess-4-e1` … `tess-4-e6` for `tess-4`;
- a `ValueError` for any other method, before anything is drawn or read.

This matches deviation 2 as the brief states it.

### Consumers of `names`

A search for `names(` in `src/transitsieve/*.py` finds three consumers.

1. **`run` in `src/transitsieve/phase3/eval_batches.py`**
   - It passes `names(method)` to `_draw`.
   - It writes one sealed `Phase3EvalBatch phase3/<name>` record for each name.
   - It writes the public `Phase3EvalDraw` record with `batches` taken from `names(method)`.
   - No constant, loop bound or count of eight appears in the function.
   - The draw guard and the preregistration guard `_preregistered` are as previously reviewed.
2. **`run` in `src/transitsieve/phase3/decide.py`** sets `batches = names(method)`. Its requirement for complete rankings from both arms is checked in [The decision](#the-decision).
3. **The `withheld` and `gaia` actions in `src/transitsieve/cli.py`** use this line:

   > `src/transitsieve/cli.py`: batches = a.batches.split(",") if a.batches else eval_batches.names(name)

   - Without `--batches`, both actions get seven or six names from `names`.
   - With `--batches`, they use the operator's list. This path existed before, and the diff leaves it unchanged.

### Draw: `_draw` and the Phase 2 `draw`

`_draw` in `src/transitsieve/phase3/eval_batches.py` hands the name list straight to the Phase 2 `draw`:

> `src/transitsieve/phase3/eval_batches.py`: def _draw(counts: dict[int, int], master: int, batch_names: list[str], stream_name: str) -> dict[str, list[int]]:

> `src/transitsieve/phase3/eval_batches.py`: out = draw(counts, master, min_signals=MIN_SIGNALS, names=batch_names, stream_name=stream_name)

> `src/transitsieve/phase2/draw.py`: def draw(signals_by_star: Mapping[int, int], master_seed: int, *, min_signals: int = 140,

- `_draw` then refuses any batch above `MAX_SIGNALS`.
- `draw` in `src/transitsieve/phase2/draw.py` loops over `names` and adds whole stars until a batch holds at least `min_signals`.
- It raises when the stars run out, and it puts the remaining stars in the spare.
- The number of batches is therefore the length of the list passed in. A star's signals never split across batches.
- `MIN_SIGNALS` and `MAX_SIGNALS` are imported from `src/transitsieve/phase3/dev_batches.py`. Their values were not reread here; 140 and 198 are taken from the brief and the earlier reviews.
- The Phase 2 default names `p2-1` … `p2-8` are overridden by the `names` argument, so they do not reach the evaluation.
- Neither `_draw` nor `draw` is in the recorded diff.
- The diff test `test_the_evaluation_draw_fills_the_methods_own_number_of_batches` exercises seven batches (see [The decision](#the-decision)).

### Replacement

`run_replacement` in `src/transitsieve/phase3/eval_batches.py` draws `_draw(counts, master, [name], stream_name)[name]` on the `reserve` split, with `name = replacement(method)` (`<method>-r1`).

- It uses neither `BATCHES` nor `names`, so it does not depend on the number of batches.
- A replacement that does not fill raises in `draw` and cannot become a short batch.

### Residual eights

- A search for `range(1, 9)` in the Phase 3 code finds nothing that bounds the evaluation.
- A search for `e8` in the Phase 3 code finds only the budget parser:

  > `src/transitsieve/phase3/budget.py`: PATTERN = re.compile(r"^(?P<method>tess-\d+)-(e[1-8]|r1)$")

- `PATTERN` admits `tess-0-e8`, `tess-4-e7` and `tess-4-e8`. The brief mentions only `e8`, but `tess-4-e7` is also out of range.
- None of these names can reach the evaluation:
  - `run` draws only `names(method)`.
  - `batch_stars` raises `PermissionError` for a batch that was not drawn.
  - The decision iterates only over `names(method)`.
- A cost could be booked under such a name only if someone fabricated it by hand. It would then count conservatively, against the cap.
- This is listed under [Non-blocking findings](#non-blocking-findings).

### Result for §2

- `tess-0` has seven batches and `tess-4` has six. `names` refuses any other method.
- The draw, the decision and the default CLI list all take their names from `names`.
- `_draw`, `draw` in `src/transitsieve/phase2/draw.py` and `run_replacement` carry no batch count of their own.

**No blocking finding in this section.**

## The decision

_section s4, revision 3, agent-0_

### Batch-count independence and reachable p-values

`src/transitsieve/phase2/decide.py` places no fixed count of eight on the evaluation batches:

> `src/transitsieve/phase2/decide.py`: hits = sum(1 for signs in product((1, -1), repeat=len(d)) if sum(s * x for s, x in zip(signs, d)) >= observed)

> `src/transitsieve/phase2/decide.py`: return hits / 2 ** len(d)

- `permutation_p` enumerates all $2^n$ sign assignments for any non-empty sequence `d` of length $n$. When every batch has $d_j > 0$, only the all-positive assignment reaches `observed = sum(d)`, giving a minimum reachable one-sided p-value of:
  - $1 / 2^7 = 1/128 \approx 0.00781 < 0.05$ for `tess-0` ($n = 7$),
  - $1 / 2^6 = 1/64 = 0.015625 < 0.05$ for `tess-4` ($n = 6$).
- `decide` validates only that `challenger`, `incumbent`, and `positives` are non-empty and of equal length (`src/transitsieve/phase2/decide.py`, lines 45–46), then evaluates `mcnemar_p` on pooled `(b, c)` and `permutation_p` on per-batch `d`.

### Unchanged gates

All preregistered decision thresholds in `src/transitsieve/phase3/decide.py` are unchanged from `70f311a6005f` (only the module docstring changed in the recorded diff; see [The change since 70f311a6005f](#the-change-since-70f311a6005f)):

> `src/transitsieve/phase3/decide.py`: MIN_GAIN = 16

> `src/transitsieve/phase3/decide.py`: MAX_BATCH_LOSS = 3

> `src/transitsieve/phase3/decide.py`: TOP = 20

- `decide` (`src/transitsieve/phase2/decide.py`, lines 41–63) applies `alpha = 0.05`, `p_mc < alpha`, `p_perm < alpha`, `sum(d) >= min_gain`, and `min(d) > -max_batch_loss`.
- `src/transitsieve/phase3/decide.py` `run` (lines 122–125) calls `decide` with `top=TOP`, `min_gain=MIN_GAIN` (`16`), and `max_batch_loss=MAX_BATCH_LOSS` (`3`) for both `pooled` and `injection_only`, and evaluates `injection_gate` (`min(d) > -MAX_BATCH_LOSS` across all batches in `zip(orders_a, orders_b, inj)`, lines 41–44).
- `outcome` (`src/transitsieve/phase3/decide.py`, lines 47–48) returns `"adopt B"` only when both `pooled["passed"]` and `gate["passed"]` hold, otherwise `"keep A"`.

### Pre-opening completeness in `src/transitsieve/phase3/decide.py` `run`

In `src/transitsieve/phase3/decide.py` `run` (lines 51–77):

1. `batches = names(method)` (line 55) selects the seven batches of `tess-0` or six batches of `tess-4`. If `replaced` is supplied (lines 56–59), it must be in `batches` and is substituted with `replacement(method)` (`<method>-r1`).
2. Before any label is read, the loop at lines 61–69 requires both `A/<method>/<b>/<template>` and `B/<method>/<b>/<template>` `Ranking` records for every `b` in `batches` (raising `PermissionError` if any ranking is missing and `ValueError` if the two arms do not rank the exact same signals).
3. Lines 70–77 hash all $2n$ rankings (14 for `tess-0`, 12 for `tess-4`) and seal them in `Phase3ArmOpening <method>` (along with `evaluator`, `template`, and `batches`) before line 78 (`# the labels`), where `SampleLabel`, `EvaluationRow`, and `Pseudonym` records are read. A subsequent call with different rankings or a different evaluator raises `PermissionError`.

### Tests

Code inspection of the two test files updated in the recorded diff confirms direct coverage for seven and six batches (the read-only snapshot has no Python test runner, so these are verified by inspection rather than pytest execution):

- `tests/test_phase3_decide.py`:
  - `test_the_injection_gate_and_the_outcome` (lines 4–12) checks that `injection_gate` fails at `d = -3` and that `outcome` requires both `pooled` and `gate` to pass.
  - `test_the_gates_hold_for_seven_and_six_batches` (lines 15–29) exercises `phase2.decide.decide` with `min_gain=d.MIN_GAIN` (`16`) and `max_batch_loss=d.MAX_BATCH_LOSS` (`3`) for `n in (7, 6)`: with per-batch gain `3` (`net_gain` of `21` and `18`), it asserts `p_permutation == 1 / 2 ** n` and `passed` is `True`; with per-batch gain `2` (`net_gain` of `14` and `12`, below `16`), it asserts `gates["net_gain"]` and `passed` are `False`.
- `tests/test_phase3_dev_batches.py`:
  - `test_evaluation_batches_are_named_by_method_and_need_the_preregistration` (lines 32–49) asserts the seven-name list for `tess-0`, the six-name list for `tess-4`, `ValueError` for unlisted methods (`tess-2`), `replacement("tess-0") == "tess-0-r1"`, and the preregistration digest checks.
  - `test_the_evaluation_draw_fills_the_methods_own_number_of_batches` (lines 52–64) asserts that `_draw` fills seven batches of `140`–`198` signals on a synthetic `1,039`-signal pool for `tess-0` (placing leftover stars in `"spare"`) and raises `ValueError` (`"run out"`) when eight batches are requested from the same pool.

### Result for §3

- `src/transitsieve/phase2/decide.py` (`decide`, `permutation_p`) and `src/transitsieve/phase3/decide.py` (`injection_gate`, `run`) operate cleanly on seven and six batches, with reachable minimum permutation p-values of `1/128` and `1/64` (both `< 0.05`) and all preregistered gates (`MIN_GAIN = 16`, `MAX_BATCH_LOSS = 3`, `TOP = 20`, `alpha = 0.05`) preserved.
- `src/transitsieve/phase3/decide.py` `run` enforces complete A and B rankings for every batch in `names(method)` before writing `Phase3ArmOpening` and reading any label.
- `tests/test_phase3_decide.py` and `tests/test_phase3_dev_batches.py` cover the seven- and six-batch counts, gates, and refusal paths.

**No blocking finding in this section.**

## The evaluator and the methods

_section s5, revision 4, agent-1_

At pinned snapshot `fdf5d742b3aa`, `script:seddbf886` recomputed the TESS evaluator digest and both method configuration SHA-256s. The script checked its SHA-256 implementation against the standard `"abc"` test vector (`ba7816bf…15ad`). The signed comparison values come from “The frozen methods” in `preregistrations/phase3/2026-12-20.md`.

For the evaluator digest, the script followed the preregistered construction: it processed the nine files in `src/transitsieve/evaluate` and `src/transitsieve/evaluate_tess` in sorted order, appending each `<directory>/<name>`, a NUL byte, and the file’s bytes, then took the first 12 hexadecimal characters of the SHA-256.

| Check | Recomputed by `script:seddbf886` | Signed value | Match |
|---|---|---|---|
| TESS evaluator digest | `55129b31bbb6` | `55129b31bbb6` | Yes |
| `config/method-tess-0.toml` SHA-256 | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | Yes |
| `config/method-tess-4.toml` SHA-256 | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | Yes |

The same run hashed and compared `config/tess-inject-eval.toml` and `config/tess-inject.toml` for deviation 1. [The deviations](#the-deviations) records the injection-config results from `script:sf6d604d2`.

**No blocking finding in this section.**

## The deviations

_section s6, revision 6, agent-2_

### Evidence used

`script:sf6d604d2` was run against pinned snapshot `fdf5d742b3aa`. It read five files:

- `config/tess-inject.toml`
- `config/tess-inject-eval.toml`
- `preregistrations/phase3/2026-12-20.md`
- `config/method-tess-0.toml`
- `config/method-tess-4.toml`

It hashed them with a self-contained SHA-256, first checked on `"abc"` (standard `ba7816bf…15ad`). It compared the two injection configurations line by line. It also listed the preregistration lines that mention batches, the replacement, the injections and hashes. No other script was run for this section. The method hashes are reported in [The evaluator and the methods](#the-evaluator-and-the-methods), not here.

### Consistency of the record with the preregistration

- **Recorded hash.** `preregistrations/phase3/deviations.md` states that the preregistration does not change. It gives the preregistration's SHA-256 as `4ff8d3bc…3234d59`.
- **Recomputed hash.** `script:sf6d604d2` recomputed `4ff8d3bcd5a398f2ce3af3a0fc1135a554764e4c0926ecf74b7caa2dc3234d59` for the pinned `preregistrations/phase3/2026-12-20.md`.
- **Conclusion.** The signed file is unchanged at the pinned commit. Both deviations are recorded outside it, as the record says.

### Deviation 1: `config/tess-inject-eval.toml`

**Hashes**, recomputed by `script:sf6d604d2`:

| File | Recomputed SHA-256 | Recorded value | Source of record | Match |
|---|---|---|---|---|
| `config/tess-inject.toml` | `05b1dee070bbf2b88996debaf64129507ee967ea5a54d98fab38c0c28c48f813` | `05b1dee0…f813` | `preregistrations/phase3/2026-12-20.md` line 105; full value in the header of `config/tess-inject-eval.toml` | yes |
| `config/tess-inject-eval.toml` | `a4f86a96cfdbbe662a9cc8fc0bbc9938abfc058cf243f3232625600b2d6271ea` | same, in full | `preregistrations/phase3/deviations.md`, "Deviation 1", Decision | yes |

**Content.** The script removed the five leading `#` header lines of `config/tess-inject-eval.toml`, which cite deviation 1. The remaining text is identical to `config/tess-inject.toml` except for line 11:

> `config/tess-inject.toml`: min_sectors = 3  # hosts with at least three sectors (plan section 5)

> `config/tess-inject-eval.toml`: min_sectors = 2  # the searched sectors of a three-sector star of the evaluation field (deviation 1)

These keys are unchanged: `kind`, `period`, `period_span_fraction`, `ror`, `b_max`, `supersample`, `limb_darkening_table`, `claret_model` and `claret_type`. This bears out the record's claim of "`min_sectors = 2` and a header comment, nothing else".

**Code.** `cmd_inject` in `src/transitsieve/controls/tess_inject.py` reads the key in one place only:

> `src/transitsieve/controls/tess_inject.py`: if len(sectors) < int(cfg.get("min_sectors", 1)):

- **The quoted message.** Line 187 holds the message the record quotes ("… the configuration needs 3").
- **Why three-sector stars failed.** The check counts the host's fetched sectors. On the evaluation field the withheld last sector is not fetched, so a three-sector star counts as two. The record explains the stop exactly this way.
- **The fix needs no code.** Lowering the configured threshold to 2 makes those hosts eligible.
- **No code changed.** [The change since 70f311a6005f](#the-change-since-70f311a6005f) shows no change to `src/transitsieve/controls/tess_inject.py`, as the record states.

**Against the preregistration.**

- **Departure from the signed wording.** Line 105 names `config/tess-inject.toml` "as on the development field". Deviation 1 departs from that wording and says so.
- **Justification.** The deviation rests on the preregistration's own lines, which the record quotes: "A star of three sectors is searched on two … Eligibility is computed on the sectors searched."
- **The draw still requires three sectors.** The field's draw requires three sectors through `config/sample-tess-eval.toml` (`min_sectors = 3`). That file was not reread here, so this point rests on the record and on F1–F3 (`reviews/2026-12-21-phase3/notes.md`).
- **State at the time of decision.** The record states that nothing had been injected and only the sealed `InjectionSeed tess/eval` existed.
- **Alternatives and report.** It lists the alternatives not taken, and recovery is reported per number of searched sectors.
- **Host breakdown.** The record's figures, 197 + 109 + 50 + 228 = 584, match the stated total.

**Result.** Deviation 1 is complete and consistent with the configuration files and the code. No finding.

### Deviation 2: seven and six batches

**Counts.** The arithmetic in `preregistrations/phase3/deviations.md`, "Deviation 2", is consistent:

- **Eight batches are impossible.** They need at least 8 × 140 = 1,120 signals; `tess-0` has 1,022 and `tess-4` has 874.
- **Seven fit for `tess-0`.** 7 × 140 = 980 ≤ 1,022.
- **Six fit for `tess-4`, seven do not.** 6 × 140 = 840 ≤ 874; seven would need 980 > 874.

This explains the two refusals the record reports: `tess-0-e8` with 42 of 140, and `tess-4-e7` with 33 of 140. Each method gets the largest number of full batches of the preregistered size it can fill.

The remainders 1,022 − 42 = 980 and 874 − 33 = 841 imply that the earlier batches overshot 140 by at most one signal in total, which whole-star filling allows. This cannot be checked without drawing; it is noted as unverified, not as a finding.

The counts match `BATCHES = {"tess-0": 7, "tess-4": 6}` in `src/transitsieve/phase3/eval_batches.py`, as [The batches](#the-batches) shows.

**Counts only, no labels.** The record grounds the choice in three things, none of which needs a label:

1. **Signal totals** of the sealed split, controls excluded.
2. **Fill sizes** from the refusal of `phase3 eval-draw`, which raises before any batch record is written.
3. **Power simulation** run "on the open development field only", using `scripts/power_phase3.py` "unchanged but for the number of batches".

The record's table favours 7 × 140 and 6 × 140 over smaller batches (0.84/0.81 against 0.71 and 0.35 at the 0.4/0.4 row). That reason does not depend on any evaluation outcome. The record also states that no label was read and that the rehearsal output was "counts only" and "not used for the choice".

**Provenance of the power table.** The recorded diff (`reviews/2026-12-21-phase3/f4/diff.txt`) shows no change under `scripts`, so the exact edit or invocation that produced the table is not preserved, and this review cannot recompute it. The table is supporting material only; the ground of the decision is the fill arithmetic above, reproducible from the counts. Not blocking; open decision 3 in the list under [Non-blocking findings](#non-blocking-findings).

**Gates.** Deviation 2 keeps every gate: the exact McNemar test; the exact batch-swap test, now over 2^7 and 2^6 sign flips; a net gain of at least 16; the per-batch loss limits; the caps of 4 USD per batch and 40 USD per method (lines 157–161 and 144 of `preregistrations/phase3/2026-12-20.md`).

The record's reading rule ("read seven and fourteen for tess-0, six and twelve for tess-4") covers every place `script:sf6d604d2` found: the "eight" on lines 129, 160 and 161 (including line 160's "2⁸ batch-swap permutation test") and the "sixteen rankings" on lines 157 and 218. Line 43 ("eight development batches", `t3dev-1` to `t3dev-8`) concerns the development field and correctly stays untouched. Whether the code holds the gates is checked in [The decision](#the-decision).

**The code list.** The record names `src/transitsieve/phase3/eval_batches.py`, the texts of `src/transitsieve/phase3/decide.py`, `src/transitsieve/phase3/budget.py` and `src/transitsieve/cli.py`, and the two test files. All exist at the pinned commit and are exactly the `src` and `tests` paths in the recorded diff. The record does not mention that `PATTERN` in `src/transitsieve/phase3/budget.py` still admits `e[1-8]`; see [Non-blocking findings](#non-blocking-findings). The record says F4's assent is recorded per method before any label is read, which agrees with the preregistration's ordering of assent records.

**The rehearsal.** The draw was rehearsed on a throwaway copy of the records, and the first batch of each method was rendered.

- **It saw the real composition**, since the draw is deterministic in the stream `phase3/eval/<method>`.
- **No label was exposed**: a rendered dossier carries signals, not labels.
- **Disposal is not recorded.** Not blocking; open decision 4 under [Non-blocking findings](#non-blocking-findings).

**The new replacement rule.** "A batch whose run stops for an outside reason is resumed; if a batch fails for good and the replacement does not fill, there is no decision for that method and arm A is kept."

- **Fixed in advance**, before any draw.
- **Only keeps arm A**: it adds no path to adopting B and cannot raise the false-adoption rate.
- **Likely to apply**: the record expects 176 reserve stars to give about 115 and 98 signals, fewer than 140.
- **Within the cap**: consistent with line 144, which counts the replacement within the 40 USD cap.

**The rule in the code.** `run_replacement` in `src/transitsieve/phase3/eval_batches.py` draws `<method>-r1` through `_draw`, which raises when the stars run out, so no short batch can result. `run` in `src/transitsieve/phase3/decide.py` writes no explicit "no decision" record but requires every name in `names(method)`, so it cannot open with a batch missing; the rule's outcome is reached by refusal. That is correct, but the report must state the outcome. Not blocking; open decision 5 under [Non-blocking findings](#non-blocking-findings).

**Result.** Deviation 2 is complete, rests on signal counts and fill sizes, not on labels, and is consistent with the preregistration's gates and with `BATCHES`. No blocking finding. The three open points raised here (power-table provenance, the rehearsal copy, recording "no decision") carry their recommendations only in the "Open decisions" list under [Non-blocking findings](#non-blocking-findings).

## Non-blocking findings

_section s7, revision 3, agent-0_

1. **`src/transitsieve/phase3/budget.py`, line 22 (`PATTERN`) and lines 29–68 (`method_of`, `spent`, `admit`):**

   > `src/transitsieve/phase3/budget.py`: PATTERN = re.compile(r"^(?P<method>tess-\d+)-(e[1-8]|r1)$")

   `PATTERN` still admits batch names that deviation 2 removed—`tess-0-e8`, `tess-4-e7`, and `tess-4-e8`—as well as non-frozen `tess-\d+` methods. Because `method_of` (lines 29–32) relies solely on `PATTERN`, `admit` (lines 45–68) would not reject those names if invoked directly, and `spent` (lines 35–42) would include any `ArmBPlan`/`ArmBCall` records booked under them in the method's `CAP_USD` (`40.0`) total.

   **Why this is non-blocking:** As established in [The batches](#the-batches), `src/transitsieve/phase3/eval_batches.py` (`run`, `names`) draws only `tess-0-e1`–`e7` and `tess-4-e1`–`e6`, `batch_stars` refuses undrawn batches with `PermissionError`, and `src/transitsieve/phase3/decide.py` (`run`) scores only `names(method)`. Out-of-range batch names therefore cannot be drawn, run through dossiers, or enter the decision; at worst, a manually fabricated budget call would count conservatively against the 40 USD cap.

   **Action (optional, post-evaluation):** Replace the static `e[1-8]` match in `method_of` with a check against `eval_batches.names(method)` and `eval_batches.replacement(method)`.

### Open decisions

This single list consolidates all open decisions across F4 (including the three items raised in [The deviations](#the-deviations)). None is a precondition for drawing evaluation batches.

1. **Whether to tighten `PATTERN` in `src/transitsieve/phase3/budget.py` before drawing evaluation batches.**
   - **Recommendation:** Defer until after Phase 3 evaluation. The regex is harmless on the evaluation path, and leaving it untouched avoids creating a new commit after `e5d5e940e008`.
2. **Whether to accept the history-less snapshot limit between `e5d5e940e008` and `fdf5d742b3aa`** (see [Scope and commit](#scope-and-commit)).
   - **Recommendation:** Accept the owner's statement that only files under `reviews/` changed between `e5d5e940e008` and `fdf5d742b3aa`, backed by the hunk-by-hunk match of `reviews/2026-12-21-phase3/f4/diff.txt` against the pinned files in [The change since 70f311a6005f](#the-change-since-70f311a6005f).
3. **Provenance of the power table in `preregistrations/phase3/deviations.md`** (see [The deviations](#the-deviations)).
   - **Recommendation:** Record the exact edit of `scripts/power_phase3.py`, or the command with its batch count, under `reviews/` or in `preregistrations/phase3/deviations.md`.
4. **Disposal of the rehearsal copy** (see [The deviations](#the-deviations)).
   - **Recommendation:** Add one sentence to `preregistrations/phase3/deviations.md` ("Deviation 2") stating that the throwaway copy of the records and its rendered dossiers were deleted before the real draw.
5. **Recording "no decision" if a replacement fails to fill** (see [The deviations](#the-deviations)).
   - **Recommendation:** If the replacement rule applies, state "no decision, arm A kept" explicitly in the report rather than leaving it implicit in the refusal of `run` in `src/transitsieve/phase3/decide.py`. No code change is needed for F4.

## Verdict

_section s8, revision 3, agent-2_

**ASSENT** for the build at pinned commit `fdf5d742b3aa`, whose code commit is `e5d5e940e008`, for `tess-0` and `tess-4`. The evaluation batches may be drawn, both arms run and the labels opened as preregistered in `preregistrations/phase3/2026-12-20.md`, with deviations 1 and 2 as recorded in `preregistrations/phase3/deviations.md`. This means seven batches for `tess-0` and six for `tess-4`.

### Grounds

1. **The change.** [The change since 70f311a6005f](#the-change-since-70f311a6005f) matches every hunk of `reviews/2026-12-21-phase3/f4/diff.txt` against the pinned files (`script:sde32a476`).
   - Under `src/transitsieve`, only `src/transitsieve/phase3/eval_batches.py` changes behaviour.
   - In `src/transitsieve/phase3/decide.py`, `src/transitsieve/phase3/budget.py` and `src/transitsieve/cli.py`, only comments and help texts change.
2. **The batches.** [The batches](#the-batches) shows that `BATCHES` and `names` in `src/transitsieve/phase3/eval_batches.py` give seven and six batches and refuse any other method.
   - The draw, the decision and the default CLI list all take their names from `names`.
   - No evaluation path still assumes eight batches.
3. **The decision.** [The decision](#the-decision) shows that `permutation_p` and `decide` in `src/transitsieve/phase2/decide.py` reach p = 1/128 and p = 1/64, both below 0.05.
   - The gates are unchanged (`MIN_GAIN = 16`, `MAX_BATCH_LOSS = 3`, `TOP = 20`, `alpha = 0.05`).
   - `run` in `src/transitsieve/phase3/decide.py` requires both arms' rankings of every batch before the opening.
   - `tests/test_phase3_decide.py` and `tests/test_phase3_dev_batches.py` cover seven and six batches. They were checked by inspection, not executed.
4. **The evaluator and the methods.** `script:seddbf886` was run at `fdf5d742b3aa`. Its SHA-256 was self-checked on `"abc"` → `ba7816bf…15ad`. It recomputed the following:

   | Item | Recomputed | Signed value ("The frozen methods", `preregistrations/phase3/2026-12-20.md`) | Match |
   |---|---|---|---|
   | TESS evaluator digest | `55129b31bbb6` | `55129b31bbb6` | yes |
   | `config/method-tess-0.toml` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | same | yes |
   | `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | same | yes |

   - The digest follows the preregistration's construction: the nine files of `src/transitsieve/evaluate` and `src/transitsieve/evaluate_tess` in sorted order, each as `<directory>/<name>` + NUL + its bytes.
   - The injection-config hashes are in `script:sf6d604d2` (see [The deviations](#the-deviations)).
5. **The record.** [The deviations](#the-deviations) finds both deviations complete and consistent.
   - Deviation 1 changes only `min_sectors = 2` and is consistent with `cmd_inject` in `src/transitsieve/controls/tess_inject.py`.
   - Deviation 2 rests on signal counts and fill sizes, not on labels.
   - The new replacement rule can only lead to keeping arm A.

### Not blocking

- The `PATTERN` finding in `src/transitsieve/phase3/budget.py` is listed under [Non-blocking findings](#non-blocking-findings).
- Items 1–5 under "Open decisions" carry recommendations. None of them is a precondition for drawing.
- The assent rests on the owner's statement that only files under `reviews/` changed between `e5d5e940e008` and `fdf5d742b3aa`. This is the accepted snapshot limit described in [Scope and commit](#scope-and-commit).
