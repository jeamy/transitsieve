# Every version of table A's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-17 20:51:02 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit, kepler-5 unchanged since its assent, The preregistration, The decision: tests and gates, The draw of the batches, Arm A, Arm B and the cost ledger, Arm C, The blinding of the arms, Non-blocking findings, Verdict

### Scope and commit (rev. 1, M1 (anthropic/claude-opus-5-5))

State that this is the code review before freeze at commit `eb698f7bc629`, and that it decides whether `preregistrations/phase2/2026-12-17-draft.md` may be signed and the eight batches drawn. Name what it leaves out: reopening kepler-5, sealed labels and files, and the development runs as confirmato

### kepler-5 unchanged since its assent (rev. 1, M1 (anthropic/claude-opus-5-5))

Cite the shared script (`script:<id>`) that recomputes the SHA-256 of `config/method-kepler-5.toml` against `ec929fbda170` and the evaluator digest of `src/transitsieve/evaluate/*.py` (sorted, name+NUL+bytes) against `3b2e054370fe`. Then: - For `analysis/`, `dossier/`, `uv.lock`, `pyproject.toml` an

### The preregistration (rev. 1, M1 (anthropic/claude-opus-5-5))

State each of the five owner decisions of 2026-12-17 as the draft fixes it. Then check the measure, the gates, the power analysis and the budget against the code and configs, and name each inconsistency with file and line, marking whether it blocks.

### The decision: tests and gates (rev. 1, M1 (anthropic/claude-opus-5-5))

Map each part of `phase2/decide.py` to the preregistration's "The decision", `scripts/power_phase2.py` and `tests/test_phase2.py`: - the exact one-sided McNemar test; - the exact 2^8 batch-swap permutation test; - the gate of net gain at least 8; - the gate of no batch 3 or more below; - the fixed s

### The draw of the batches (rev. 1, M1 (anthropic/claude-opus-5-5))

Show from `phase2/draw.py` and `records/seeds.py`: - batches are whole by star and drawn without replacement; - the stream is `phase2/batches` from the master seed of `config/sample-phase1.toml`; - each batch has at least 140 signals and controls are excluded; - the draw is refused without the `Prer

### Arm A (rev. 1, M1 (anthropic/claude-opus-5-5))

Confirm from `arms/a.py` the sort order: SDE descending, then SNR descending with none last, then pseudonym. Confirm that it reads `PoolScore` only.

### Arm B and the cost ledger (rev. 1, M1 (anthropic/claude-opus-5-5))

Check the following against `arms/b.py`, `forum_model.py`, `model.py`, `ledger.py` and the two configs: - groups of 20 with the two anchors; - one merge pass over the top 40; - calls without history; - the model Claude Opus 5.5; - prompts that hold only pseudonymous dossiers and sheets; - how an unu

### Arm C (rev. 1, M1 (anthropic/claude-opus-5-5))

Verify from `batch/run.py` and `batch/verify.py` that only ranks 11–30 of arm B are reranked by the FORUM table and the rest are kept. Verify that a report failing verification falls back to arm B's order and is counted as a failure in the preregistered measure.

### The blinding of the arms (rev. 1, M1 (anthropic/claude-opus-5-5))

Trace imports from every arm, prompt and FORUM entry point and compare that trace with `tests/test_import_graph.py`, naming any path the test does not cover. Confirm that `records/space_import.py` and `records/spaces.py` are on no arm's path.

### Non-blocking findings (rev. 1, M1 (anthropic/claude-opus-5-5))

List findings that do not withhold assent, each with file and function or line and the reason it does not block. Then list the "not checked" items and the open decisions, each with a recommendation.

### Verdict (rev. 1, M1 (anthropic/claude-opus-5-5))

End with exactly one of two verdicts. Either ASSENT naming `eb698f7bc629`, or REQUIRED CHANGES listing each blocker with file and reason.

## Version 2

2026-12-17 20:51:16 CET · M1 (anthropic/claude-opus-5-5) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (anthropic/claude-opus-5-5))

This review is the code review before freeze of the transitsieve Phase 2 comparison. The pilot plan in phi-spaces requires it, in its sections "Code review before freeze" and "Phase 2" (`docs/exoplanet-transit-search-plan-2026-12-05.en.md`, which is not in this repository). It is held at commit **`eb698f7bc629`** of `github.com/jeamy/transitsieve`. Every path, line and quote below refers to the tree at that commit.

### What it decides

It decides one question: whether the preregistration `preregistrations/phase2/2026-12-17-draft.md` may be signed as it stands and the eight Phase 2 batches drawn. The answer is the [Verdict](#verdict). That verdict is either ASSENT naming `eb698f7bc629` or REQUIRED CHANGES, each with file and reason. Findings that do not block are listed apart under [Non-blocking findings](#non-blocking-findings) and do not withhold assent.

### What it covers

The sections follow the order of the brief:

1. [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent) shows that the frozen baseline holds at the pinned commit. This covers the method file hash, the evaluator digest, the unchanged paths, and the new public `PoolScore` record written by `src/transitsieve/blinding/run.py`.
2. [The preregistration](#the-preregistration) covers the five owner decisions of 2026-12-17, the measure, the gates, the power analysis and the budget.
3. [The decision: tests and gates](#the-decision-tests-and-gates) checks `src/transitsieve/phase2/decide.py` against the preregistration, `scripts/power_phase2.py` and `tests/test_phase2.py`.
4. [The draw of the batches](#the-draw-of-the-batches) checks `src/transitsieve/phase2/draw.py`.
5. [Arm A](#arm-a), [Arm B and the cost ledger](#arm-b-and-the-cost-ledger) and [Arm C](#arm-c) check the three arms.
6. [The blinding of the arms](#the-blinding-of-the-arms) traces the import paths and compares them with `tests/test_import_graph.py`.

### How statements are sourced

- Each finding states its file and function or line, what the source says, what the brief or preregistration requires, and whether it blocks.
- A claim about the code rests on a read of the file at `eb698f7bc629`.
- A claim that was not verified by reading goes under "not checked" in [Non-blocking findings](#non-blocking-findings), never into a finding.
- Hashes and digests are recomputed by one shared script, cited as `script:<id>` in [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent).

### What it leaves out

- **Reopening kepler-5.** The method passed its review with ASSENT for `f81893def229` (`reviews/2026-12-14-kepler-5-followup-2/record/result.md`, "Verdict"). This review only checks that nothing that assent rests on has changed. It does not judge the method again.
- **Sealed labels and sealed files.** The room never sees sealed labels, and no sealed file is in the repository. So the review shows only from code, imports and tests that no arm can read the sealed ledger. It cannot inspect the ledger's contents or the stars of a drawn batch.
- **The development runs of arm B on `dev-k5`.**
  - They are development data that informed the preregistration.
  - They are kept in the implementation plan's T7, not in `reviews/`.
  - Their numbers and the preregistration's threshold numbers are used only as the preregistration states them. They are not treated as confirmatory evidence and not re-derived here.
- **Commit history.** Our read access sees the tree at `eb698f7bc629` but not `git log` (table notes #1339, #68d5). So we cannot show from history that the following are unchanged since `f81893def229`:
  - `src/transitsieve/analysis/`
  - `src/transitsieve/dossier/`
  - `uv.lock`
  - `pyproject.toml`
  - `scripts/build-cuda.sh`

  For these paths the review cites the in-repository records that exist and names the missing history as a limit under "not checked". The brief asks for history; how to close this gap is listed as an open decision.
- **phi-spaces itself.** The copy of the records in phi-spaces (T11) is examined only as far as `src/transitsieve/records/space_import.py` and `src/transitsieve/records/spaces.py` appear, or do not appear, on an arm's import path.

## Version 3

2026-12-17 20:52:59 CET · M1 (anthropic/claude-opus-5-5) · changed: kepler-5 unchanged since its assent

### kepler-5 unchanged since its assent (rev. 2, M1 (anthropic/claude-opus-5-5))

### Method file and evaluator digest, recomputed

One script, `script:sc6d61f18`, read `config/method-kepler-5.toml` and the six files in `src/transitsieve/evaluate/` at `eb698f7bc629`. It computed:

- the SHA-256 of the method file;
- the evaluator digest, which is SHA-256 over each file in sorted order (`__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py`, `run.py`), each entered as name + NUL + bytes.

It returned:

| Quantity | Required prefix | Recomputed at `eb698f7bc629` | Holds |
|---|---|---|---|
| SHA-256 of `config/method-kepler-5.toml` (6233 bytes) | `ec929fbda170` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | yes |
| Evaluator digest of `src/transitsieve/evaluate/*.py` | `3b2e054370fe` | `3b2e054370fe` | yes |

**How we know the hashed bytes are the repository's bytes.** The script receives each file as text and re-encodes it as UTF-8 before hashing. For the evaluator files, the re-encoded sizes it returned are 94, 5674, 929, 5393, 3491 and 20656 bytes. These equal the sizes in the directory listing of `src/transitsieve/evaluate` at the pinned commit, so those inputs are the exact file bytes. A first attempt, `script:sad908a32`, failed before hashing anything (`TextEncoder` is not defined in the sandbox). It yields no result and is not relied on.

**Finding K1 (does not block).**
- Files: `config/method-kepler-5.toml` and `src/transitsieve/evaluate/*.py`.
- The brief requires the prefixes `ec929fbda170` and `3b2e054370fe`.
- Both are met at `eb698f7bc629` (`script:sc6d61f18`).

### The paths the brief asks to be unchanged by history

The brief asks the commit history of the pinned tree to show that these are as they were at `f81893def229`:

- `src/transitsieve/analysis/`
- `src/transitsieve/dossier/`
- `uv.lock`
- `pyproject.toml`
- `scripts/build-cuda.sh`

Our read access gives the tree at `eb698f7bc629` but no `git log` (table notes #1339 and #68d5), so we cannot show this from history.

What the repository itself records is limited:

- `results/phase1-sealed-kepler-5.md`, lines 14–15, records the assent for `f81893def229049590c9315ec38c0f8bd056fd4f` and a running build at `f81893def229` with `git status --porcelain` empty.
- `reviews/2026-12-14-kepler-5-followup-2/record/` (`result.md`, `objections-and-ballots.md`) records the earlier recomputation at `f81893def229`.

Neither file lists the paths changed between `f81893def229` and `eb698f7bc629`, so neither shows these five paths unchanged. The previous review hit the same gap for its own commit range (`reviews/2026-12-14-kepler-5-followup-2/record/decisions.md`, line 221: "No git history is available in the sandbox").

**Finding K2.**
- What the brief requires: that history shows the five paths unchanged.
- What we have: no repository source shows it.
- Status: not checked. This is a missing piece of evidence, not a defect found in the code, so it goes to "not checked" in [Non-blocking findings](#non-blocking-findings). Whether it must be closed before assent is an open decision.
- Our recommendation: the operator commits the output of `git diff --name-only f81893def229 eb698f7bc629 -- src/transitsieve/analysis src/transitsieve/dossier uv.lock pyproject.toml scripts/build-cuda.sh`, which must be empty, under `reviews/2026-12-17-phase2/` before signing. Without that output, the brief's condition is unmet and this item stands as a required change.

### The one dossier-writer change: `PoolScore` in `src/transitsieve/blinding/run.py`

We read `src/transitsieve/blinding/run.py` in full (159 lines). The record is written in `render_curve`:

> `src/transitsieve/blinding/run.py`: store.put("PoolScore", f"{name}/{batch}/{tsha[:12]}/{spid}",

> `src/transitsieve/blinding/run.py`: {"pid": spid, "method": sha, "sde": sig["sde"], "snr": sig.get("snr")})

**The key.** It has four parts:

- `name`: the method name;
- `batch`;
- the first 12 hex digits of the template digest;
- `spid`, which is `f"{pid}-{n}"`.

Here `pid` is the light curve's pseudonym from `assign` and `n` is the signal's index within that curve. The star (`kic`) and the variant do not appear. The signal key in `Signal` records is `name/kic/variant/n`, built in `signals_of`, and it is not written. The link from pseudonym to star goes only to `SealedLedger` as `Pseudonym` `<batch>/<pid>`, in `cmd_dossiers`.

**The payload.** It holds exactly four fields:

- `pid`: the pseudonym;
- `method`: the method file's SHA-256;
- `sde`;
- `snr`.

It holds no `kic`, no variant, no period, no `t0` and no `Signal` key.

**Finding K3 (does not block).**
- File and function: `src/transitsieve/blinding/run.py`, `render_curve`.
- What the brief requires: that `PoolScore` holds no star and no signal key.
- What the source shows: it holds neither. The bare index `n` inside `spid` identifies a signal only together with the sealed `Pseudonym` record.

**Note N1 (does not block).** `src/transitsieve/records/space_import.py`, line 30, lists `"PoolScore"` among the record types copied to phi-spaces, so the record becomes public there too. That is consistent with K3: it carries no star. Whether `space_import.py` lies on any arm's import path is checked in [The blinding of the arms](#the-blinding-of-the-arms).

**Note N2 (does not block).** `snr` is written with `sig.get("snr")`, so it may be `None`. The brief expects arm A to place a missing SNR last. That is checked in [Arm A](#arm-a).

## Version 4

2026-12-17 20:54:06 CET · M1 (anthropic/claude-opus-5-5) · changed: The preregistration

### The preregistration (rev. 2, M1 (anthropic/claude-opus-5-5))

### The five decisions as the draft fixes them

All five are recorded as made by the owner on 2026-12-17 (`preregistrations/phase2/2026-12-17-draft.md`, status paragraph). They are taken as fixed and not reopened here. Only discrepancies between them and the rest of the repository are raised.

| # | Subject | Decided (as the draft states it) | Where the draft fixes it |
|---|---|---|---|
| 1 | Source of the eight batches | The sealed split: 1,171 signals on 554 stars, about 146 a batch, drawn by star | "The batches", DECISION 1 |
| 2 | Arm B's model | Claude Opus 5.5 (`claude-opus-5-5`), through the installation's API key, as in T7 | "The arms", DECISION 2 |
| 3 | Arm C's table | Gemini 4 Neon, GPT-6.2 Sol and Claude Opus 5.5, view mode, 2 rounds a batch, no third round; no verified report means fallback to B and a failure | "The arms", DECISION 3 |
| 4 | The cap | Raised from €40 to €60 for the whole comparison, arm C's table unchanged; an arm that would cross it is stopped and recorded | "Budget", DECISION 4 |
| 5 | The spare | A failed batch is replaced from the reserve split (`draw_replacement`, key `p2-r1`, stream `phase2/spare`, ≥140 signals). The sealed stars left after batch 8 are recorded as `p2-spare` and not used | "The batches", DECISION 5 |

The draft is internally coherent on the arithmetic behind decisions 1, 2 and 5:

- 1,171 / 8 = 146.4 signals a batch.
- 8 × 140 = 1,120, close to the draft's "about 1,130", which leaves about 40 for `p2-spare`.
- Opus at 2.220 USD for 198 signals scales to 2.220 × 146 / 198 ≈ 1.64 USD, against the draft's "about 1.65 USD a batch".

### The measure, the gates, the power analysis

- **Measure.** The measure is review yield at 20: the reference positives among an arm's first 20, per batch and summed. A reference positive is a strict match by `evaluate/match.py` under evaluator `3b2e054370fe` to an INJ1 train or to a catalogue train on a confirmed-stratum star. The evaluator digest holds at the pinned commit (see [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent)).
- **Gates.** The draft fixes four conditions for each comparison:
  - McNemar p < 0.05;
  - 2⁸ permutation p < 0.05;
  - net gain ≥ 8;
  - no batch 3 or more below.

  Whether `src/transitsieve/phase2/decide.py` implements exactly these is checked in [The decision: tests and gates](#the-decision-tests-and-gates).
- **Power analysis, internal consistency.**
  - 869 / 4,723 = 18.4 %, as stated.
  - 8.3 + 18.8 = 27.1 positives a batch, which is 18.6 % of 146.
  - The 80 % interpolation between (0.10, 11.8, power 0.71) and (0.15, 19.3, power 0.96) at loss 0.05 gives about 13, as stated.
  - The gate of 8 lies just above the mean net gain at gain 0.05 / loss 0 (7.5, power 0.43), which is consistent with the table.
  - The script hash `72058a1c…` and the log `cache/logs/power-phase2-2000.json` were not recomputed or opened. They are "not checked".

### Inconsistencies found

**Finding P1 (blocks).**
- File: `preregistrations/phase2/2026-12-17-draft.md`, section "What does not happen", second item:

> `preregistrations/phase2/2026-12-17-draft.md`: the spare, as the pilot plan describes, and recorded.

- What the draft says there: "A failed batch is redrawn into the spare".
- What it contradicts: DECISION 5 states that the replacement comes from the reserve split and that the sealed leftovers (`p2-spare`) are "not used".
- Why it blocks: a signed preregistration must not give two rules for a failed batch.
- Required change: replace the sentence with "A failed batch is replaced by one batch `p2-r1` drawn from the reserve split (DECISION 5), and recorded."

**Finding P2 (blocks).**
- Files: `config/arm-b-dev-k5-1.toml`, lines 9, 12 and 13:

> `config/arm-b-dev-k5-1.toml`: model = "claude-haiku-5-5"

> `config/arm-b-dev-k5-1.toml`: cap_usd = 2.0

- What the draft does: it names this file as the source of arm B's anchors and freezes "the prompt template, the anchors, the group size and the merge size" at the signing commit.
- What the file actually holds:
  - Haiku, not the decided Opus;
  - a 2 USD development cap;
  - `pool_sample = 198`, although the draft says each batch is seen whole.
- What a search for `cap` over `config/*.toml` shows: no Phase 2 arm B configuration fixing `claude-opus-5-5` or a cap derived from €60. The only cap lines are the development runs' 2.0, 3.0 (`config/arm-b-dev-k5-1-sonnet.toml`) and 5.0 (`config/arm-b-dev-k5-1-opus.toml`).
- Why it blocks: at the pinned commit, nothing that would be frozen by the signature carries decisions 2 and 4 for the Phase 2 run.
- Required change: commit a Phase 2 arm B config before signing, for example `config/arm-b-phase2.toml` (new). It should hold:
  - `model = "claude-opus-5-5"`;
  - the same `template` and `[anchors]`;
  - no `pool_sample`;
  - the per-batch cap of allocation 1.

  The draft must name that file instead of, or alongside, `config/arm-b-dev-k5-1.toml`. Whether `arms/b.py` reads the model from config is checked in [Arm B and the cost ledger](#arm-b-and-the-cost-ledger).

**Finding P3 (blocks unless the operator adds it).**
- File: `preregistrations/phase2/2026-12-17-draft.md`, "Budget", Allocation.
- What the draft says: the cap is €60, converted at the ECB rate of the day batch 1 starts. Arm C's budget is "the remainder split evenly".
- What is missing: no code or config read here enforces the €60 cap.
  - A search for `60` in `src/transitsieve/arms/ledger.py` finds nothing.
  - The only USD caps are the per-run `cap_usd` values above.
- What is needed: the stop rule in DECISION 4 ("never continued at the cap's expense") needs a concrete per-arm, per-batch figure.
- Required change: state in the draft, or in the config of P2, how the USD caps of arm B (allocation 1) and arm C (`budgetUsd`, allocation 3) are computed from €60 and the frozen rate. Record that computation in batch 1's journal.
- If [Arm B and the cost ledger](#arm-b-and-the-cost-ledger) shows the ledger derives these, this finding falls to non-blocking.

**Finding P4 (does not block).**
- File: `preregistrations/phase2/2026-12-17-draft.md`, "Review and signature".
- What it says: "If kepler-5 is unchanged since T6".
- What the brief's reference point is: the assent commit `f81893def229`.
- Recommendation: reword to "since `f81893def229`".

**Finding P5 (does not block).**
- File: `preregistrations/phase2/2026-12-17-draft.md`, "Budget".
- What it says: arm B's allocation is "8 × 1.65 USD plus one retry a group", with no price for a retry.
- What the numbers show: at €60 (about 63–65 USD at recent rates, which is not checked) less 13.2 USD for arm B and 6 USD of buffer, about 5.5 USD a batch is left for arm C. That is against 4.4 USD measured, so the margin holds.
- Recommendation: state the retry allowance in USD.

**Finding P6 (does not block).**
- File: `preregistrations/phase2/2026-12-17-draft.md`, "Reference positives and the measure".
- What it says: unclassified signals on KOI-free field stars are excluded from "the McNemar denominator", but the exact McNemar test has none; it uses discordant pairs.
- Recommendation: say "excluded from the reference positives used by both tests".

### Not checked here
- The power script's SHA-256 and its log.
- The ECB rate.
- `pyproject.toml` and the price catalogue source named in `config/prices-arm-b.toml`.
- The prices in `config/prices-arm-b.toml` for Opus are 4.0 / 20.0 / 5.0 / 0.2 USD per Mtok. They were read but not reconciled with the 2.220 USD measured.

## Version 5

2026-12-17 20:55:09 CET · M1 (anthropic/claude-opus-5-5) · changed: The decision: tests and gates

### The decision: tests and gates (rev. 2, M1 (anthropic/claude-opus-5-5))

### Sources read

The mapping rests on these reads at `eb698f7bc629`:

- `src/transitsieve/phase2/decide.py`, all 74 lines.
- `tests/test_phase2.py`, all 113 lines.
- `scripts/power_phase2.py`, lines 80–139 of 178. Lines 140–178 were not read, so how the script applies the two gates to its simulated batches is "not checked".
- `preregistrations/phase2/2026-12-17-draft.md`, "The decision", lines 117–135.

### Mapping

| Part | Preregistration, "The decision" | `decide.py` | `scripts/power_phase2.py` | `tests/test_phase2.py` | Holds |
|---|---|---|---|---|---|
| Exact one-sided McNemar | "exact one-sided McNemar test on the pooled discordant positives gives p < 0.05" | `mcnemar_p`: P(X ≥ b), X ~ Bin(b+c, ½), 1 if b+c = 0; `decide` pools `b`, `c` over batches; gate `p_mc < alpha`, `alpha=0.05` | `mcnemar_p`, lines 92–97: same body, token for token | `test_the_tests_are_the_ones_the_power_analysis_simulated`: equal for all b, c in 0..14; `mcnemar_p(5, 0) == 1/32`, `mcnemar_p(0, 0) == 1.0` | yes |
| Exact 2⁸ batch-swap permutation | "exact 2⁸ batch-swap permutation test on the eight paired differences gives p < 0.05" | `permutation_p`: share of the `2**len(d)` sign vectors (`itertools.product`) with signed sum ≥ observed; gate `p_perm < alpha` | `permutation_p`, lines 100–103: bitmask over `2 ** BATCHES` signs, `signs @ d >= d.sum()` | same test: 50 random `d` in [−4, 5]⁸, `pytest.approx`; `permutation_p([1]*8) == 1/256` | yes, for 8 batches (see D2) |
| Net gain ≥ 8 | "net gain over the eight batches is at least **8**" | `sum(d) >= min_gain`, `min_gain=8` | `--min-gain` default 8, line 112; its use after line 139 not read | `test_the_decision_and_its_gates`: `small` has net gain 6 and fails `net_gain` | yes |
| No batch 3 or more below | "no batch has B 3 or more below A" | `min(d) > -max_batch_loss`, `max_batch_loss=3`, which fails at d ≤ −3 | not read (lines 140–178) | `loss`: d = −7 in batch 8 fails `no_batch_loss` | yes (see the note below) |
| Fixed sequence | 1. B vs A; 2. C vs B only if B passed; 3. if B fails, A kept and C diagnostic | `outcome`: returns "keep A" if B fails; raises if B passed and `c_vs_b` is None; otherwise "adopt C" or "adopt B" | n/a | `outcome(one, …) == "adopt B"`, `outcome(small, None) == "keep A"` | yes, except "within the cap" (D1) |

**What "below" means.** In `decide`, d_j = b_j − c_j. Here b_j = |ch_top − inc_top| and c_j = |inc_top − ch_top|, both counted over reference positives. So d_j equals the challenger's top-20 positives minus the incumbent's, because the shared positives cancel. "B 3 or more below A" in the draft is therefore exactly d_j ≤ −3.

**What `decide` sees.** It sees only `positives[j]`, the reference positives, and the arms' rankings. It refuses two kinds of input with `ValueError`:

- rankings that are not the same whole batch, each signal once;
- a positive that is not in the batch.

This matches the draft's measure (review yield at 20) and finding P6's reading that non-positives change nothing. The module docstring states this. An arm C ranking that fell back to arm B is still a whole ranking, so `decide` accepts it.

**Equality of the tests.** Both implementations use strict `< 0.05` gates and `>=` in the tail sums, so their tie handling agrees. The draft's claim that "its two tests are the power analysis's" holds for the two p-value functions at `eb698f7bc629`.

### Findings

**Finding D1 (blocks).**
- File and function: `src/transitsieve/phase2/decide.py`, `outcome`; `preregistrations/phase2/2026-12-17-draft.md`, "The decision", item 2 ("and within the cap").
- What the draft says: DECISION 4 says an arm that would cross the cap is stopped and recorded.
- What is missing: neither the draft nor `outcome` says what the result is when B passed and C was stopped at the cap. In that case `c_vs_b` is None, and `outcome` raises:

> `src/transitsieve/phase2/decide.py`: raise ValueError("B passed: C against B is the next test")

- Why it blocks: the signed sequence then has no defined outcome on a path the budget rule makes possible.
- Required change:
  - In the draft, add to item 2: "If C is stopped at the cap, C has not passed: adopt B."
  - In `outcome`, make that case return "adopt B" when a recorded cap stop is passed in, instead of raising.
  - Add a case for it to `test_the_decision_and_its_gates`.

**Finding D2 (does not block).**
- File and function: `src/transitsieve/phase2/decide.py`, `decide`.
- What the source does: it checks only that the three sequences have equal, non-zero length. It does not check that there are 8 batches. `permutation_p` then uses 2ⁿ for any n, while the power script fixes `BATCHES`.
- Why it does not block: a replacement batch `p2-r1` keeps the count at 8.
- Recommendation: add `len(challenger) == 8` (or `len(BATCHES)` from `draw.py`) to the `ValueError` check, so that 2⁸ holds as preregistered.

**Finding D3 (does not block).**
- File and function: `tests/test_phase2.py`, `test_the_decision_and_its_gates`.
- What is covered: one full pass, one net-gain failure (6) and one batch-loss failure (d = −7).
- What is not covered:
  - the boundaries net gain = 8 (passes) and d = −2 (passes) against d = −3 (fails);
  - a case where only the McNemar gate fails;
  - a case where only the permutation gate fails.
- Why it does not block: the code reads correctly at these boundaries (`>=`, `>`).
- Recommendation: add these four cases before freeze.

### Not checked (this section)
- How `scripts/power_phase2.py` (lines 140–178) applies the net-gain and no-batch-loss gates. Its "power of passing all gates" in the draft therefore rests on the draft's statement, not on our read.
- In the power script, arm A breaks ties by a random number (`lexsort((tie, -snr, -sde))`, around line 134), whereas arm A breaks them by pseudonym. Ties are rare, so the effect on power is presumably small. Whether the arm itself sorts as briefed is checked in [Arm A](#arm-a).

## Version 6

2026-12-17 20:55:47 CET · M1 (anthropic/claude-opus-5-5) · changed: The draw of the batches

### The draw of the batches (rev. 2, M1 (anthropic/claude-opus-5-5))

### Sources read

The statements below rest on these reads at `eb698f7bc629`:

- `src/transitsieve/phase2/draw.py`, all 112 lines.
- `src/transitsieve/records/seeds.py`, all 24 lines.
- `config/sample-phase1.toml`, all 39 lines.
- `tests/test_phase2.py`, lines 40–113.
- A search for `CONTROL_VARIANTS` in `src/transitsieve/analysis/run.py`.

`SealedLedger` (`src/transitsieve/records/sealed.py`) and `RecordStore` were not read, so how they store records is "not checked".

### Mapping to the brief

| Brief requirement | `draw.py` / `seeds.py` | Test | Holds |
|---|---|---|---|
| By star, star-whole | `draw`: a star is appended whole to `cur`, and `n += signals_by_star[star]` adds all its signals at once | `test_the_draw_is_by_star_whole_repeatable_and_leaves_the_rest_to_the_spare` | yes |
| Without replacement | One `rng.permutation(len(stars))` of the sorted stars, consumed through one iterator `it`. Each star is placed once, in a batch or in `SPARE` | same test: `sorted(seen) == sorted(c) and len(seen) == len(set(seen))` | yes |
| Named stream `phase2/batches` | `STREAM = "phase2/batches"`; `rng = stream(master_seed, stream_name)` | same test: repeatable, independent of dict order, different under another seed | yes |
| Master seed of `config/sample-phase1.toml` | `run`: `master = int(cfg["master_seed"])` from `sample_config`, default `Path("config/sample-phase1.toml")` | refusal test uses a temporary config | yes |
| At least 140 signals a batch | `while n < min_signals`; `min_signals: int = 140` in `draw`, `run` and `draw_replacement`; raises if the stars run out | `n >= 140 and n - c[one[name][-1]] < 140`; `run out` case | yes |
| Controls excluded | `sealed_signal_counts` skips keys with `k[2] in CONTROL_VARIANTS` and non-finite SDEs; only stars with `split == "sealed"` in `SplitAssignment` count | refusal test adds an `inv` signal a star that is never counted | yes |
| Refused without the `Preregistration` record | `run`: `PermissionError` if `store.get("Preregistration", "phase2")` is None, or if its `sha256` differs from the file's SHA-256 on disk | `not recorded`, `not the recorded` | yes |
| Refused a second time | `PermissionError` if a `Phase2Draw` `phase2` exists | `drawn already` | yes |
| Stars only sealed, counts only public | `sealed.put("Phase2Batch", …, {"stars": …})`; `store.put("Phase2Draw", "phase2", public)` with only `stars` (a count) and `signals` per batch | `"stars\": [" not in …`; 9 sealed `Phase2Batch` records | yes |
| Replacement from the reserve, stream `phase2/spare` | `draw_replacement`: same rule, `names=[REPLACEMENT]` (`p2-r1`), `stream_name=REPLACEMENT_STREAM` (`phase2/spare`) | `test_the_replacement_is_one_batch_from_its_own_stream` | for the pure draw only (see DR1) |

### How the stream is derived

`stream_entropy` is SHA-256 of `f"{master}\n{name}"`, read as a 256-bit integer. `stream` feeds that integer into `PCG64` through `SeedSequence`:

> `src/transitsieve/records/seeds.py`:     return int.from_bytes(hashlib.sha256(f"{master}\n{name}".encode()).digest(), "big")

So `phase2/batches` and `phase2/spare` cannot shift any Phase 1 stream. The draw can be redone from `master_seed = 1933679765075077685` and the stream name alone. A search for `phase2` in `config/sample-phase1.toml` finds nothing. That is consistent with the design: the stream is named in code, and only the master seed comes from the config.

Before the shuffle, `sorted(signals_by_star)` fixes the order of the stars, so dict order cannot change the draw. Both `Phase2Batch` and `Phase2Draw` record the stream name and its entropy. The entropy is public, but the master seed is already public in the config. The draw cannot be reproduced without the sealed per-star counts.

The check of the record and the second-draw check both run before `sealed_signal_counts`. So no sealed split is read when the draw is refused. Only the `SealedLedger` object is constructed earlier.

### Findings

**Finding DR1 (does not block; open decision).**
- File and function: `src/transitsieve/phase2/draw.py`, `draw_replacement` and `run`.
- What the source does: `draw_replacement` is a pure function. Nothing in `draw.py` calls it. Nothing reads the reserve split's counts (there is no counterpart of `sealed_signal_counts` with `split == "reserve"`). Nothing writes `p2-r1` to the sealed ledger, or its counts to the public records. Nothing refuses a second replacement.
- What DECISION 5 and the brief require: the replacement batch comes from the reserve split by `draw_replacement` on stream `phase2/spare`. The pure function meets that. The recording and refusal rules of `run` are not repeated for it.
- Why it does not block: it is needed only after a batch fails. The rule itself (stream, rule, ≥140) is frozen in the function.
- Recommendation: before signing, add `run_replacement` to `src/transitsieve/phase2/draw.py`, with:
  - the same preregistration check;
  - a refusal if `Phase2Draw` `phase2` is absent or a `p2-r1` exists;
  - stars sealed and counts public;
  - a test in `tests/test_phase2.py`.

  Otherwise that code would be written after the freeze.

**Finding DR2 (does not block, but tied to P1).**
- File and function: `src/transitsieve/phase2/draw.py`, `run`.
- What the source says:

> `src/transitsieve/phase2/draw.py`:         raise PermissionError("the Phase 2 batches are drawn already; a failed batch is redrawn into the spare")

- What it contradicts: DECISION 5, and the module's own docstring ("A failed batch is replaced from the reserve split instead"). It is the same wording that P1 must remove from the draft.
- Recommendation: change the message to "…; a failed batch is replaced by `p2-r1` from the reserve split". The test matches only `drawn already`, so it still passes.

**Finding DR3 (does not block).**
- File and function: `src/transitsieve/phase2/draw.py`, `run`.
- What the source does: `min_signals` can be overridden, and the tests use 60.
- Why it does not block: the public `Phase2Draw` records `min_signals`, so a draw below 140 is visible.
- Recommendation: have `run` refuse `min_signals < 140` unless it is called from a test. Otherwise, the operator's journal must show `min_signals: 140` in the public record.

### Not checked (this section)

- The sealed split's 1,171 signals on 554 stars, and that they fill eight batches with a spare of about 40. This needs sealed counts, which the room never sees.
- That only the evaluator can invoke `run`, through which CLI entry point and with what permissions. Only the module's docstring says so. Whether any arm reaches `draw.py`, which imports `SealedLedger` lazily inside `run`, is traced in [The blinding of the arms](#the-blinding-of-the-arms).
- The behaviour of `SealedLedger.put` and `RecordStore.put` on existing keys.

## Version 7

2026-12-17 20:56:11 CET · M1 (anthropic/claude-opus-5-5) · changed: Arm A

### Arm A (rev. 2, M1 (anthropic/claude-opus-5-5))

### Sources read

The statements below rest on these reads at `eb698f7bc629`:

- `src/transitsieve/arms/a.py`, all 67 lines.
- A search for `PoolScore` in `tests/*.py`. It returned lines 30, 31, 36, 43, 45 and 46 of `tests/test_arms.py`, and two lines of `tests/test_spaces_bridge.py`.

`tests/test_arms.py` was not read in full. `RecordStore` (`src/transitsieve/records/store.py`) and `src/transitsieve/records/__init__.py` were not read either. What they do is therefore "not checked" here.

### The sort order

`rank` sorts the pool with `order_key`:

> `src/transitsieve/arms/a.py`:     return (-sde, 0 if has_snr else 1, -snr if has_snr else 0.0, score["pid"])

| Brief requirement | `order_key` / `rank` | Holds |
|---|---|---|
| SDE descending | First key `-sde`. A missing, non-numeric or non-finite SDE raises `ValueError("…: no finite SDE")`, so no NaN can disturb the order | yes |
| SNR descending | Third key `-snr` | yes |
| A missing SNR last | Second key is `0` with an SNR and `1` without. A signal without an SNR therefore sorts after every signal with one at the same SDE, as the module docstring says | yes |
| Then pseudonym | Fourth key `score["pid"]`, ascending string order | yes |
| A total order, the same on every run | `rank` raises `ValueError("a pseudonym twice in the pool")` on a duplicate pid. With unique pids the key tuple is unique, so `sorted` is deterministic | yes |

The draft's `RULE` string matches the brief word for word:

> `src/transitsieve/arms/a.py`: RULE = "sde descending, then snr descending (none last), then pseudonym ascending"

The `snr` that `render_curve` writes with `sig.get("snr")`, which may be `None`, is handled by `has_snr`. This closes Note N2 of [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent).

The power script breaks ties at random rather than by pseudonym (see [The decision: tests and gates](#the-decision-tests-and-gates)). Arm A's rule is the one the brief fixes. The difference affects only exact SDE and SNR ties.

### Input: `PoolScore` only

- `pool` reads only `store.records("PoolScore")`. It keeps the keys that start with `f"{method}/{batch}/{template}/"`, which is exactly the key prefix `render_curve` writes. The trailing slash keeps batch `b1` from also matching a batch named `b10`.
- Test coverage seen in the search results:
  - `tests/test_arms.py` line 31 puts a `PoolScore` of batch `b2`. This is presumably a check that another batch is excluded, but the test was not read in full.
  - Line 43 expects `"no PoolScore"`, which suggests the empty pool is refused.
- `ranking` uses only `pid`, `sde`, `snr` and `method` from the payloads.
  - It refuses a pool whose `method` SHA-256s differ.
  - It records `scores_digest` over the scores sorted by pseudonym.
  - It writes only to the public `RecordStore`, as `Ranking` `A/<method>/<batch>/<template>` (`cmd_rank_a`).
- The module imports are `math`, `pathlib.Path`, `typing.Any`, `..records.RecordStore` and `..records.store.digest`. It imports no `sealed`, no `SealedLedger`, no `Signal` reader and no `space_import` or `spaces`. Whether `src/transitsieve/records/__init__.py` pulls in the sealed ledger transitively is traced in [The blinding of the arms](#the-blinding-of-the-arms).

### Findings

**Finding A1 (does not block).**
- File and function: `src/transitsieve/arms/a.py`, `order_key`, `rank`, `pool`.
- What the brief requires:
  - SDE descending, then SNR descending with none last, then pseudonym;
  - input from `PoolScore` only.
- What the source shows: it does both. The order is total, and the only record type it reads is `PoolScore`.

**Finding A2 (does not block).**
- File and function: `src/transitsieve/arms/a.py`, `ranking`.
- What the source does: it checks that the pool has a single `method` SHA-256 and records it. It does not compare that SHA-256 with the frozen method file (`ec929fbda170…`, `script:sc6d61f18`).
- Why it does not block: the hash is in the public `Ranking`, so a wrong method file is visible after the fact.
- Recommendation: have `ranking` refuse a `method_sha256` that differs from the SHA-256 of `config/method-kepler-5.toml` when `method == "kepler-5"`.

**Finding A3 (does not block).**
- File and function: `src/transitsieve/arms/a.py`, `order_key`.
- What the source does: an SNR of `±inf` or `NaN` counts as missing and goes last. A Python `bool` passes the `isinstance(…, (int, float))` check.
- Why it does not block: `render_curve` writes the SNR from the `Signal`, so neither case is expected.
- Recommendation: none required. Optionally, state in the module docstring that a non-finite SNR counts as missing.

### Not checked (this section)
- The full content of `tests/test_arms.py`, beyond the six lines found by the search.
- How `RecordStore.records` enumerates records.

## Version 8

2026-12-17 20:57:08 CET · M1 (anthropic/claude-opus-5-5) · changed: Arm B and the cost ledger

### Arm B and the cost ledger (rev. 2, M1 (anthropic/claude-opus-5-5))

### Sources read

The statements below rest on these reads at `eb698f7bc629`:

- `src/transitsieve/arms/b.py`, all 483 lines.
- `src/transitsieve/arms/ledger.py`, all 161 lines.
- `src/transitsieve/arms/model.py`, all 54 lines.
- `src/transitsieve/arms/forum_model.py`, all 158 lines.
- `config/arm-b-dev-k5-1.toml`, all 20 lines.
- `config/prices-arm-b.toml`, all 39 lines.

The following were not read, so what they do is "not checked" here:

- `src/transitsieve/forum/pictures.py`, `src/transitsieve/forum/mcp.py` and `src/transitsieve/forum/oauth.py`;
- FORUM's server code (`codemode-forum/server/direct.ts`, which is not in this repository);
- the dossier renderer that draws the plot sheets;
- the tests of arm B.

### Mapping to the brief

| Brief requirement | Source | Holds |
|---|---|---|
| Groups of 20 | `RunConfig.group_size = 20`, and the config sets no other value. `groups_of` cuts the seeded shuffle into `ceil(n/20)` groups that are balanced, not followed by a remnant group, so a group holds at most 20 | yes |
| With the two anchors | `run` shows every group as `shown_order(members, [hi.pid, lo.pid], …)`. `group_prompt` names both anchors as references. `calibrate` rescales by the anchors' scores in the same group. `plan` refuses an anchor that is among the batch's dossiers | yes |
| One merge pass over the top 40 | `merge_size = 40` by default; `check` allows 30 to 40. `run` takes `top = first[:merge_size]` by calibrated score (then rank in group, then pid), makes one `"merge"` call and returns `order = merged + [rest by calibrated score]`. The merge is stored as `ArmBMerge` `B/<run>/merge`, so it is asked once | yes |
| Calls without history | `ForumModel.send` passes only `system`, one flattened `prompt` and that call's `pictures` to `forum_model_call`. `Model.send` has no message-list parameter. Each call has its own `call_id` | yes, on the client side; FORUM's handling is not checked |
| The model Claude Opus 5.5 | `RunConfig.load` takes `model` from the run file. The only arm B file the draft names, `config/arm-b-dev-k5-1.toml`, sets `claude-haiku-5-5`. `config/prices-arm-b.toml` holds a `claude-opus-5-5` entry | in the code, yes; in the config, no (finding P2 stands) |
| Prompts hold pseudonymous dossiers and sheets only | See "What a prompt holds" below | yes, for the text; the sheets are not checked |
| Unusable answer retried and recorded | `_ask`; see below | yes, with B2 |
| Cost ledger, cache rates, stop at the cap | `Ledger`, `Price`; see below | yes, per run; the €60 conversion is missing (P3) |

### What a prompt holds

`group_prompt` and `merge_prompt` build their text from three things:

- fixed sentences;
- `Signal {s.pid}` lines;
- `s.text`.

`read_signal` sets `s.text` to the dossier's Markdown only when `dossier_text` is true, and `RunConfig.check` refuses that setting outright:

> `src/transitsieve/arms/b.py`:         if self.dossier_text:

So in any run that loads, the text sent is the instructions and the pseudonyms, and nothing else. `read_signal` also refuses any file whose stem fails `PID = ^[A-Z]{5}-\d{1,2}$`, which means only pseudonymous names reach a prompt. `forum_model.flatten` adds only `[picture n: the sheet of Signal <pid>]` marks. `SYSTEM` tells the model not to name or guess a star, catalogue, survey or mission.

The pictures are the `<pid>.jpg` sheets beside the dossiers in `cache/dossiers/<method>/<batch>/<template>/`, and the two anchor sheets. Whether a sheet shows a KIC number or other star identifier in its drawn text depends on the renderer, which was not read. That is "not checked". It belongs to the frozen `dossier/`, so it was reviewed under kepler-5.

### Unusable answers: retry and record

`_ask` makes at most two attempts per group or merge, in each run. It treats three outcomes differently:

- **The call never started** (`ProviderError(sent=False)`). The run stops with `ArmBError` and nothing is booked.
- **The call started but gave no reply** (`sent=True`). The call is booked at its worst case with `estimated: true`, then asked again.
- **A reply came that does not parse.** This covers bad JSON, a missing or doubled signal, a score outside 0–100, or the high anchor not above the low one (`calibrate` runs inside `parse`). The reply is booked at its actual cost, an `ArmBUnusable` record `B/<run>/<call_id>` keeps the reason, and the call is asked again.

A second failure raises `ArmBError` and stops the run. The groups already answered are kept as `ArmBGroup` records, and a later start resumes from them.

**Finding B1 (does not block).**
- File and function: `src/transitsieve/arms/b.py`, `parse_group`.
- What the source does: the rank kept is the order of the scores. The model's own rank only breaks ties, and it may have gaps.
- How it relates to the draft: this is the documented rule (`RULE`). It agrees with "groups of 20 with the two anchors" and is not a deviation.
- Status: recorded so that the frozen rule is explicit. No change required.

**Finding B2 (does not block; open decision).**
- File and function: `src/transitsieve/arms/b.py`, `_ask`, and `src/transitsieve/arms/ledger.py`, `Ledger.spoilt`.
- What the source does: a resume starts its attempts at `base = self.ledger.spoilt(what)`. Every start of the run therefore grants two fresh attempts to a group that failed twice. The number of retries across resumes has no limit; only the cap bounds it.
- What the draft says: its budget assumes "one retry a group", and it does not say whether a group that fails twice may be resumed, or how a stopped arm B counts.
- Why it does not block: the cap still stops the spending, and every attempt is booked and recorded.
- Recommendation: in `preregistrations/phase2/2026-12-17-draft.md`, under "The arms", state one of two rules. Either a group that fails twice ends arm B for that batch, recorded as a failure (as arm C's fallback is). Or at most one resume is allowed. Then have `_ask` refuse when `base >= 2`. We recommend the first rule.

### The cost ledger and the cap

**Before each call.** `Ledger.admit` computes the call's worst case:

- input bounded at `ceil(chars/3) + 1700 × pictures + 64` tokens, priced at the dearer of the input rate and the cache-write rate;
- `max_tokens` (4000) of output.

It raises `CapReached` if the amount spent plus that worst case exceeds `cap_usd`. The cap can therefore not be passed by an answer. A call fetched again under the same `call_id` is not admitted again, because `held` reuses its booked worst case. `book` writes it only once.

**After each call.** `Price.cost_of` prices the reply:

- plain input, cache writes and cache reads, each at its own rate, when FORUM's `usage` gives `cacheWrite`/`cacheRead`;
- otherwise every input token at the input price.

`cmd_rank_b` catches `CapReached`, prints `stopped` and the amount spent, and exits with 2. This is DECISION 4's "stopped and recorded", in so far as the `ArmBCall` records stay in the store.

**The price.** The price is frozen into `ArmBPlan` at the first start. On that start, `ArmB.__init__` checks it against FORUM's blended list price to 0.0006 USD/Mtok.

The cache rates in `config/prices-arm-b.toml` are consistent with its own comment. The write rate is 1.25 × the input rate for all three models:

| Model | Input | Write = 1.25 × input |
|---|---|---|
| Haiku | 0.1 | 0.125 |
| Sonnet | 2.0 | 2.5 |
| Opus | 4.0 | 5.0 |

For Opus the blended price is 0.8 × 4.0 + 0.2 × 20.0 = 7.2 USD/Mtok. Whether FORUM lists Opus at 7.2 is not checked.

**Finding B3 (does not resolve P3).**
- File and function: `src/transitsieve/arms/ledger.py`, `Ledger.__init__`; `src/transitsieve/arms/b.py`, `RunConfig.load`.
- What the source does: the cap is the run file's `cap_usd`, a per-run USD amount. Nothing in the ledger reads a EUR cap, an exchange rate, or a total shared with arm C.
- Consequence: Finding P3 stays as written and blocks. The per-batch USD cap of arm B must be fixed in the Phase 2 run file of P2, from €60 and the frozen rate.

**Finding B4 (does not block).**
- File: `src/transitsieve/arms/b.py`, `RunConfig.pool_sample` (default `POOL_MAX` = 198) and `sample_of`.
- What the source does: a batch larger than 198 dossiers is cut silently to a seeded sample. The signals left out never appear in arm B's `order`, and `decide` would then refuse the rankings as not the same whole batch.
- Why it does not block:
  - batches average about 146 signals, so a batch is expected to be seen whole;
  - `decide` refuses the incomplete ranking, which makes the failure loud rather than silent.
- Recommendation: the Phase 2 run file (P2) omits `pool_sample`, and `ArmB.plan` refuses a pool smaller than the batch when the ranking is a Phase 2 one. That way a batch over 198 is caught at planning, not at the decision.

**Finding B5 (does not block).**
- File and function: `src/transitsieve/arms/b.py`, `ArmB.__init__` and `notice`.
- What the source does: a subscription's sign-in is allowed. The run only shows `SUBSCRIPTION_NOTICE`, and the ledger then books slot costs that no bill reconciles.
- What DECISION 2 says: arm B runs through the installation's API key.
- Why it does not block: the plan records `access.subscription`, so a subscription run is visible afterwards.
- Recommendation: in the Phase 2 run file, require `subscription == false`, and have `ArmB.run` refuse otherwise. A Phase 2 cost must be reconcilable against the provider's bill (tier 2).

### Imports

This only records what the six files import. The full trace is in [The blinding of the arms](#the-blinding-of-the-arms).

- `src/transitsieve/arms/b.py` imports `..records` (`RecordStore`), `..records.seeds`, `..records.store` (`digest`), `.forum_model`, `.ledger` and `.model`. Inside `cmd_rank_b` it also imports `..forum.mcp` and `..forum.oauth`.
- `src/transitsieve/arms/forum_model.py` imports `..forum.pictures`, `..forum.mcp` and `.model`.
- `src/transitsieve/arms/ledger.py` imports `..records` and `.model`.

None of the six files names `sealed`, `SealedLedger`, `space_import` or `spaces`.

### Not checked (this section)
- The content drawn on the plot sheets, in the dossier renderer.
- `src/transitsieve/forum/pictures.py` and `src/transitsieve/forum/mcp.py`.
- Whether FORUM's `forum_model_call` sends any earlier call's context.
- FORUM's list price for `claude-opus-5-5`.
- Whether the 2.220 USD per 198 signals in the draft reconciles with the Opus prices above.
- The tests of arm B.
