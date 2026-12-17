# This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces

## Scope and commit

This is the code review held before freeze of the transitsieve Phase 2 comparison. The pilot plan calls for it in its sections "Code review before freeze" and "Phase 2". That plan lives in the phi-spaces repository, not in this one. The review reads the repository `github.com/jeamy/transitsieve` at the pinned commit **`eb698f7bc629`** (184 files). Every finding, quoted line and recomputed digest in this document refers to that commit and to no other.

### What this review decides

It decides two things:

- whether the preregistration `preregistrations/phase2/2026-12-17-draft.md` may be signed as it stands;
- whether the eight Phase 2 batches may then be drawn by `src/transitsieve/phase2/draw.py`.

The document ends in the [Verdict](#verdict) with exactly one of two outcomes:

- **ASSENT** naming `eb698f7bc629`;
- **REQUIRED CHANGES**, each with a file and a reason.

Findings that do not withhold assent are kept apart in [Non-blocking findings](#non-blocking-findings).

### What is reviewed

The review follows the brief's order, and each part has its own section:

- the frozen base and the `PoolScore` record of `src/transitsieve/blinding/run.py`, in [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent);
- the five owner decisions of 2026-12-17, the measure, the gates, the power analysis and the budget, in [The preregistration](#the-preregistration);
- `src/transitsieve/phase2/decide.py` checked against `scripts/power_phase2.py` and `tests/test_phase2.py`, in [The decision: tests and gates](#the-decision-tests-and-gates);
- the draw and the replacement batch, in [The draw of the batches](#the-draw-of-the-batches);
- arms A, B and C, including the cost ledger, in [Arm A](#arm-a), [Arm B and the cost ledger](#arm-b-and-the-cost-ledger) and [Arm C](#arm-c);
- the import isolation from the sealed ledger, in [The blinding of the arms](#the-blinding-of-the-arms).

### What is left out, and why

- **kepler-5 is not reopened.** The method holds ASSENT for `f81893def229` in `reviews/2026-12-14-kepler-5-followup-2/record/result.md`. This review only checks that nothing that assent rests on has changed since then.
- **Sealed labels and sealed files.** The room never sees sealed labels, and no sealed file is in the repository. Claims about blinding therefore rest on the code paths and their imports, not on inspecting the ledger's contents.
- **The development runs of arm B on `dev-k5`.** These are held in the implementation plan's T7, not in `reviews/`. Their numbers are used as the preregistration states them, as the brief permits. They are not re-derived or validated here.
- **The commit history of the frozen paths.** The tools of this review read file text at `eb698f7bc629`. They cannot run `git log`, and no `.git` directory or commit log was found among the 184 files. This affects the check that the following are unchanged since `f81893def229`:
  - `src/transitsieve/analysis/`
  - `src/transitsieve/dossier/`
  - `uv.lock`
  - `pyproject.toml`
  - `scripts/build-cuda.sh`

  That check therefore cannot be completed from inside the room. [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent) states exactly what could be shown. The [Verdict](#verdict) either resolves this gap through an owner `git log` check or lists it among the required changes.
- **Execution of code.** No test suite, draw or arm was run. Statements about the code rest on reading the files at the pinned commit. The two digests are the exception: they are recomputed by a script that is cited by its id.

## kepler-5 unchanged since its assent

The method `kepler-5` holds **ASSENT** at `f81893def229` (`reviews/2026-12-14-kepler-5-followup-2/record/result.md`, "Verdict") and is not reopened here. The checks below verify what can be shown at `eb698f7bc629` from the repository files and state where commit history is required outside the room.

### Recomputed digests at `eb698f7bc629`

`script:s49c64c7f` recomputed the SHA-256 hashes of `config/method-kepler-5.toml`, `src/transitsieve/analysis/bls.cu`, `scripts/build-cuda.sh`, and `uv.lock`, together with the 12-hex-digit evaluator digest over the six files in `src/transitsieve/evaluate/` in sorted order (`__init__.py`, `eligibility.py`, `intervals.py`, `match.py`, `references.py`, `run.py`), each hashed as `name + NUL + bytes`. Every value matches the brief and the values recorded at `f81893def229` in `reviews/2026-12-14-kepler-5-followup-2/record/result.md`:

| Artifact | Recomputed at `eb698f7bc629` (`script:s49c64c7f`) | Expected / recorded at `f81893def229` | Status |
|---|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | Prefix `ec929fbda170` (full hash matches) | Match |
| `src/transitsieve/evaluate/*.py` (evaluator digest) | `3b2e054370fe` (full: `3b2e054370fef301b47a0680aa6023e7ad4059cb29160d1727fdcdde8cc4976f`) | `3b2e054370fe` | Match |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | Matches `reviews/2026-12-14-kepler-5-followup-2/record/result.md` | Match |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | Matches `reviews/2026-12-14-kepler-5-followup-2/record/result.md` | Match |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | Matches `reviews/2026-12-14-kepler-5-followup-2/record/result.md` | Match |

**Text-encoding caveat.** The sandbox returns repository files as text rather than raw Git blob bytes, so `script:s49c64c7f` hashed UTF-8-encoded file text. Because all four full SHA-256 digests and the 12-hex-digit evaluator digest match the values recorded at `f81893def229`, no encoding mismatch occurred.

### Frozen paths and the `git log` limitation

Of the paths listed in the brief as unchanged since `f81893def229`, `uv.lock`, `scripts/build-cuda.sh`, and `src/transitsieve/analysis/bls.cu` are confirmed unchanged by their recomputed SHA-256 hashes above.

The remaining paths—the other modules in `src/transitsieve/analysis/`, all of `src/transitsieve/dossier/`, and `pyproject.toml`—cannot be verified as unchanged from inside the room because the review tools cannot run `git log` or `git diff` and no commit log is present in the repository tree (see [Scope and commit](#scope-and-commit)). Before signing the preregistration, the owner must confirm from a local checkout that `git diff f81893def229..eb698f7bc629 -- src/transitsieve/analysis/ src/transitsieve/dossier/ uv.lock pyproject.toml scripts/build-cuda.sh` is empty. How this gap is dispositioned is addressed in [Verdict](#verdict).

### The `PoolScore` addition in `src/transitsieve/blinding/run.py`

In `src/transitsieve/blinding/run.py`, `render_curve` (lines 103–104) writes the public `PoolScore` record immediately after writing the public `Dossier` record:

> `src/transitsieve/blinding/run.py`: store.put("PoolScore", f"{name}/{batch}/{tsha[:12]}/{spid}",
> `src/transitsieve/blinding/run.py`:           {"pid": spid, "method": sha, "sde": sig["sde"], "snr": sig.get("snr")})

- **Key:** `f"{name}/{batch}/{tsha[:12]}/{spid}"`, where `spid = f"{pid}-{n}"` (line 75), `pid` is the curve's pseudonym assigned by `assign(master, batch, curves)` in `cmd_dossiers` (line 122), and `n` is the signal index within the curve. It is the same pseudonymous key used for the public `Dossier` record (line 100) and contains no KIC number, variant, or signal key.
- **Payload:** `{"pid": spid, "method": sha, "sde": sig["sde"], "snr": sig.get("snr")}`. It holds only the pseudonym, the method SHA-256, and the full-precision SDE and SNR values. No star identifier and no signal key are written.

**Result:** No blocking finding on the recomputed digests or `PoolScore`. The unverifiable history of `src/transitsieve/analysis/` (excluding `bls.cu`), `src/transitsieve/dossier/`, and `pyproject.toml` is carried to [Verdict](#verdict).

## The preregistration

The owner made all five decisions on **2026-12-17**. The table distinguishes those settled design choices from checks that remain open before signature. “Retain” recommends keeping the choice; it does not certify the implementation.

### Decisions and recommendations before signature

| Entry | What the draft fixes or what remains open | Recommendation |
|---|---|---|
| **1. Source of the eight batches** | Use the **sealed split**, drawing whole stars. Its labels were opened for the Phase 1 exit; the draft says they were not used to choose an arm, prompt, anchor or band rule. Source: `preregistrations/phase2/2026-12-17-draft.md`, “What has already happened” and “The batches,” Decision 1. | Retain. Describe the split as previously opened for Phase 1, not as never opened, and preserve the prohibition on reading Phase 2 labels before all eight batches’ rankings for all three arms are frozen. |
| **2. Arm B model** | Use **Claude Opus 5.5** (`claude-opus-5-5`) through the installation’s API key. In the 198-signal development comparison, Opus tied A at top 20 (12 positives each), placed more positives in the wider ranking (20 versus 15 at top 30; 28 versus 19 at top 40), and had no unusable answers. The draft explicitly departs from the pilot plan’s “one inexpensive model” wording. Source: `preregistrations/phase2/2026-12-17-draft.md`, “The arms,” Decision 2. | Retain the explicit departure. Do not treat the development results as evidence of a top-20 gain. Freeze the actual Phase 2 invocation, including the model and both anchors: `config/arm-b-dev-k5-1.toml:2–12` is a Haiku development configuration, not the Opus Phase 2 configuration. The difference is not itself a code defect, but that file must not be used unchanged to launch Phase 2. |
| **3. Arm C table** | Use **Gemini 4 Neon, GPT-6.2 Sol and Claude Opus 5.5** in view mode, with **two rounds** per batch. If those rounds yield no verified report, retain B’s order and record a failure; do not add a third round. Source: `preregistrations/phase2/2026-12-17-draft.md`, “The arms,” Decision 3. | Retain. Freeze the roster and two-round limit in the run settings, and verify that the failure and fallback are recorded separately from an ordinary B–C tie. |
| **4. Comparison cap** | Raise the pilot plan’s proposed **€40** cap to **€60** for the whole comparison, without changing C’s table. Stop and record a run that would cross the cap. Source: `preregistrations/phase2/2026-12-17-draft.md`, “Budget,” Decision 4. | Retain the explicit increase. Before signature, make the allocation rule reproducible: state the USD amount or calculation for B’s retry allowance and the redraw buffer, so C’s eight equal `budgetUsd` values can be derived once the exchange rate is recorded. Confirm how the combined B and C spend is checked before additional paid work. |
| **5. Replacement batch** | Draw one replacement, `p2-r1`, from the **reserve split**, analysed with frozen kepler-5 only if needed. Use `phase2/spare` and the same minimum of 140 signals. The sealed leftovers recorded as `p2-spare` are not used. Source: `preregistrations/phase2/2026-12-17-draft.md`, “The batches,” Decision 5, which names `draw_replacement` in `src/transitsieve/phase2/draw.py`. | Retain the reserve policy. Clarify the replacement trigger before signature: “What does not happen” says a failed batch is redrawn “into the spare,” while Decision 5 rules out using `p2-spare`, and Decision 3 specifies a B-order fallback that also counts as a failure. Name `p2-r1` explicitly and state whether a C verification failure triggers replacement or leaves the fallback ranking in the original batch. |

The pilot-plan departures above are those disclosed by the draft; they are not independently verified against the phi-spaces plan here. The Haiku/Opus difference is a distinction between the checked-in development configuration and the preregistered run, not evidence that the runner selects the wrong model.

### Measure and gates

The endpoint is **review yield at 20**: count the reference positives among each arm’s first 20 candidates, separately for each batch and summed across the eight. A reference positive must strictly match an INJ1 train or a catalogue train on a star in the confirmed stratum, using the Phase 1 evaluator’s strict match (`src/transitsieve/evaluate/match.py`, evaluator digest named by the draft: `3b2e054370fe`). Report INJ1-only counts alongside. Exclude unclassified signals on KOI-free field stars from the McNemar denominator; report them separately with the bounds obtained by treating them as positives and as false. Source: `preregistrations/phase2/2026-12-17-draft.md`, “Reference positives and the measure.”

The sequence is **B against A first**, at one-sided α = 0.05. Passing requires both the pooled exact one-sided McNemar test and the exact eight-batch swap test to give **p < 0.05**, a net gain of **at least eight** reference positives, and **no batch deficit of three or more**. Only if B passes can C be considered for adoption against B, under the same gates and within the cap. If B fails, keep A and report C against B and A diagnostically; if B passes but C does not, adopt B. A non-pass is reported as “no measured difference,” not as equivalence. Source: `preregistrations/phase2/2026-12-17-draft.md`, “The decision.” Implementation equivalence is addressed in [The decision: tests and gates](#the-decision-tests-and-gates).

### Power analysis

The draft reports **2,000 simulations**, seed **20261217**, using only the threshold and development splits: **4,723 signals, 869 reference positives (18.4%)**, and eight simulated batches of 146 signals drawn by star. It describes A as simulated exactly and B as a gain/loss perturbation: outside-top-20 positives enter with probability *gain*, and inside-top-20 positives leave with probability *loss*. A places an average of 8.3 of the 27.1 positives per batch in its top 20. At 5% loss, the reported probability of passing all gates is **0.71** at 10% gain (mean net gain **11.8**) and **0.96** at 15% gain (mean net gain **19.3**). The draft estimates about **80% power at a mean net gain of 13** under that loss scenario; the eight-positive gate is a decision threshold, not an 80%-power target. Zero passes in the simulated zero-gain scenarios is not a general type-I error estimate. These are draft-reported results, not a rerun or a power estimate for C. Source: `preregistrations/phase2/2026-12-17-draft.md`, “Power analysis,” which identifies `scripts/power_phase2.py` and records its SHA-256 as `72058a1c19a6e304631eb70a17f38b5e65b9dc0334d0ce089e7a2a11987ebc26`.

### Budget

The draft estimates **$1.65 per batch for B** and **$2.19 per round for C**. Two C rounds put the combined estimate at about **$48 for eight batches**, before an approximately **$6** redraw buffer; these are forecasts, not enforceable limits. The **€60** cap is converted at the ECB reference rate on the day batch 1 starts, with that rate recorded in the batch journal. The allocation sets aside eight B runs plus one retry per group, then one redraw buffer, then splits the remainder equally across the eight C `budgetUsd` amounts. B is accounted for using the cache-aware ledger and C using FORUM run costs, with both reconciled against the provider console at the end. The reconciliation is distinct from stopping before the cap is crossed. Source: `preregistrations/phase2/2026-12-17-draft.md`, “Budget,” including “Freezing,” “Allocation” and “Cost ledger.”

## The decision: tests and gates

The check reads `src/transitsieve/phase2/decide.py` (74 lines), `scripts/power_phase2.py`, `tests/test_phase2.py` and the draft's section "The decision" (`preregistrations/phase2/2026-12-17-draft.md`, lines 117 to 135). Line numbers refer to `decide.py` at `eb698f7bc629` unless another file is named. No test was run; the equalities below come from reading the code.

### The exact one-sided McNemar test

The draft fixes it as:

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact one-sided McNemar test on the pooled discordant positives gives p < 0.05;

`decide.py`, `mcnemar_p` (lines 27–32):

> `src/transitsieve/phase2/decide.py`: return sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n

- This is P(X ≥ b) for X ~ Binomial(b + c, ½).
- It returns 1.0 when b + c = 0.
- `scripts/power_phase2.py`, `mcnemar_p`, has the same body, line for line.

**Pooling.** In `decide` (lines 54–58), b and c are counted per batch over the top 20 (`TOP = 20`, line 24). The sets are intersected with the batch's reference positives, and the counts are then summed over the batches:

> `src/transitsieve/phase2/decide.py`: b = sum(x["b"] for x in per_batch)

This is the draft's "pooled discordant positives" and its measure, "review yield at 20".

**Reference positives only.** Signals that are not positives enter nothing, because of the intersection `& pos` (line 54). This matches the draft's exclusion of unclassified signals from the McNemar denominator.

**Agreement.** The p-value is compared as `p_mc < alpha` with `alpha = 0.05` (lines 43 and 61). The power script uses `mcnemar_p(b, c) < 0.05`. They agree.

### The exact 2^8 batch-swap permutation test

The draft fixes it as:

> `preregistrations/phase2/2026-12-17-draft.md`: - the exact 2⁸ batch-swap permutation test on the eight paired differences gives p < 0.05;

`decide.py`, `permutation_p` (lines 35–39):
- It enumerates every sign vector in `product((1, -1), repeat=len(d))`.
- It counts those whose signed sum is ≥ the observed sum, and divides by 2^len(d).

`scripts/power_phase2.py`, `permutation_p`:
- It builds the same 256 sign vectors by bitmask.
- It takes `np.mean(signs @ d >= d.sum())`.

Both are one-sided and count ties as hits ("reaches"). Both compute the same share whenever len(d) = 8. The differences d_j = b_j − c_j (line 59) are the draft's "eight paired differences".

### The net-gain gate (at least 8)

> `src/transitsieve/phase2/decide.py`: gates = {"mcnemar": p_mc < alpha, "permutation": p_perm < alpha, "net_gain": sum(d) >= min_gain,

- `min_gain = 8` is the default in the signature (line 43).
- This matches the draft: "at least **8** reference positives".
- It also matches the power script: `d.sum() >= a.min_gain`, with `--min-gain` defaulting to 8.

### The per-batch loss gate (no batch 3 or more below)

> `src/transitsieve/phase2/decide.py`: "no_batch_loss": min(d) > -max_batch_loss}

- With `max_batch_loss = 3` (line 43), a batch with d ≤ −3 fails the gate. That is the draft's "no batch has B 3 or more below A".
- The power script uses the same `d.min() > -3`.
- The test `test_the_decision_and_its_gates` exercises a batch at d = −7 and shows the gate failing.

**Combining the gates.** `passed` is `all(gates.values())` (line 65), so all four gates must hold. This is the draft's "all of these hold" and the power script's conjunction `ok = (... and ... and ... and ...)`.

### The fixed sequence

`outcome` (lines 68–74):

> `src/transitsieve/phase2/decide.py`: return "adopt C" if c_vs_b["passed"] else "adopt B"

- If B fails against A, it returns `"keep A"` and never reads C.
- If B passes, it requires the C-against-B result and raises without it.
- The outcome set {keep A, adopt B, adopt C} is the draft's.
- The draft's step 3 also applies: C is scored only diagnostically when B fails, and that scoring cannot change the outcome.
- The draft's step 2 applies "the same tests and gates" to C against B. In the code this is the same `decide` function with the arms swapped in.

### What `tests/test_phase2.py` establishes

`test_the_tests_are_the_ones_the_power_analysis_simulated` imports the power script by path and checks two things:
- `mcnemar_p` is exactly equal for all b, c in 0..14;
- `permutation_p` is equal (`pytest.approx`) on 50 random 8-vectors in −4..5.

It also checks three fixed values: `permutation_p([1] * 8) == 1 / 256`, `mcnemar_p(0, 0) == 1.0` and `mcnemar_p(5, 0) == 1 / 32`.

`test_the_decision_and_its_gates` covers:
- a pass (b = 24, c = 0);
- a failure of net gain at 6;
- a failure of the per-batch loss gate;
- both `outcome` branches;
- the refusal of rankings that are not the same signals.

The test samples the McNemar range (b + c ≤ 28). Sealed batches may give larger counts, but equality outside that range rests on the two function bodies being textually identical, which they are.

### Result

`decide.py` implements the draft's "The decision" and the power analysis's two tests and gates without divergence. **No blocking finding.**

Two points do not block. Both go to [Non-blocking findings](#non-blocking-findings):

1. **`decide.py`, `decide` (line 46), does not check the number of batches.** It accepts any number of batches, while the draft and the power script fix 2^8. Wrong input would silently change the permutation null.
   - Recommendation: add `len(challenger) == 8` to the check on line 46. This is cheap.
   - It does not block, because the draw produces exactly `BATCHES`.
2. **The draft's step 2, "and within the cap", is not enforced in `decide.py` or `outcome`.** It must be enforced where arm C runs.
   - That check belongs to [Arm C](#arm-c) and [Arm B and the cost ledger](#arm-b-and-the-cost-ledger).
   - If it is enforced nowhere, it becomes a required change there, not here.

## The draw of the batches

The check reads `src/transitsieve/phase2/draw.py` (112 lines), `src/transitsieve/records/seeds.py` (24 lines), `config/sample-phase1.toml` (39 lines), `src/transitsieve/analysis/run.py` (line 36), and `tests/test_phase2.py` (lines 45–83 and 106–113) at `eb698f7bc629`. No draw or test was executed.

### Star-whole draw without replacement from the named stream

In `src/transitsieve/phase2/draw.py`, `draw` (lines 40–60) assigns stars to `BATCHES` (`p2-1` through `p2-8`, line 35) and `SPARE` (`p2-spare`, line 36):

- **Fixed input order and validation.** Line 44 sorts `signals_by_star` before shuffling so dictionary insertion order cannot alter the draw, and lines 45–46 reject any star with fewer than one signal.
- **Without replacement, whole stars.** Line 48 permutes the star list once via `rng.permutation(len(stars))`, and line 50 iterates through `it = iter(order)`. Each batch consumes whole stars from `it` until its signal count reaches `min_signals` (lines 51–58), raising `ValueError` if the stars run out (line 56). Remaining stars go to `out[SPARE]` (line 59). No star can appear in more than one batch.
- **Named stream and master seed.** `run` (lines 85–112) reads `master_seed` from `sample_config` (default `config/sample-phase1.toml`, line 85; `master_seed = 1933679765075077685` at line 6 of `config/sample-phase1.toml`) and calls `draw` with the default `STREAM = "phase2/batches"` (line 32). In `src/transitsieve/records/seeds.py`, `stream_entropy` (lines 16–19) derives a 256-bit integer from `SHA-256(f"{master}\n{name}")`, and `stream` (lines 22–24) seeds `np.random.Generator(np.random.PCG64(np.random.SeedSequence(...)))`:

> `src/transitsieve/records/seeds.py`: return int.from_bytes(hashlib.sha256(f"{master}\n{name}".encode()).digest(), "big")

### Minimum 140 signals per batch, controls excluded

- **Threshold.** `min_signals: int = 140` is the default in `draw` (line 40), `draw_replacement` (line 63), and `run` (line 86). The loop `while n < min_signals:` (line 53) stops at the first star that reaches or exceeds 140 signals.
- **Controls excluded.** `sealed_signal_counts` (lines 69–82) reads `SplitAssignment` records from the sealed ledger for `SAMPLE = "phase1"` and `SPLIT = "sealed"` (lines 71–72), then scans public `Signal` records for `METHOD = "kepler-5"` (line 76). It skips any record whose variant is in `CONTROL_VARIANTS` (`("inv", "scr1", "scr2", "scr3")` in `src/transitsieve/analysis/run.py`, line 36) and counts only finite numeric `sde` values on sealed-split stars (lines 78–81):

> `src/transitsieve/phase2/draw.py`: if len(k) != 4 or k[0] != METHOD or k[2] in CONTROL_VARIANTS:

### Refusal without the preregistration record and on a second draw

`run` (lines 90–99) enforces three `PermissionError` guards before drawing:

1. **Missing record.** `store.get("Preregistration", "phase2")` is `None` (lines 93–94).
2. **Digest mismatch.** `pre.payload.get("sha256") != sha`, where `sha` is `hashlib.sha256(preregistration.read_bytes()).hexdigest()` (lines 92, 95–97).
3. **Second draw.** `store.get("Phase2Draw", "phase2") is not None` (lines 98–99).

> `src/transitsieve/phase2/draw.py`: if store.get("Phase2Draw", "phase2") is not None:

### Stars in the sealed ledger, counts only in public

In `run` (lines 105–111), star lists are written only to `SealedLedger(cache / "sealed")` as `Phase2Batch` records (`phase2/<name>`), each holding `stars`, `signals`, `stream`, and `entropy` (lines 105–107). The public `RecordStore(cache / "records")` receives only `Phase2Draw` keyed `"phase2"`, whose `batches` mapping holds star and signal counts—no KIC numbers:

> `src/transitsieve/phase2/draw.py`: "batches": {name: {"stars": len(stars), "signals": sum(counts[s] for s in stars)}

### Replacement batch from the reserve split

`draw_replacement` (lines 63–66) delegates to `draw` with `names=[REPLACEMENT]` (`"p2-r1"`, line 34), `stream_name=REPLACEMENT_STREAM` (`"phase2/spare"`, line 33), and `min_signals=140`, returning the star list for `p2-r1`. No `run_replacement` persistence wrapper exists yet, consistent with Decision 5 of the preregistration (the reserve split is fetched and analysed with frozen `kepler-5` only if a replacement is needed).

### Test coverage in `tests/test_phase2.py`

Three tests exercise these properties on synthetic counts:
- `test_the_draw_is_by_star_whole_repeatable_and_leaves_the_rest_to_the_spare` (lines 45–56) checks input-order invariance, star-whole disjointness, the 140-signal stop condition, seed sensitivity, and `ValueError` on star exhaustion.
- `test_the_draw_is_refused_without_the_recorded_preregistration` (lines 59–83) checks refusal on missing record, mismatched SHA-256, and second draw; control exclusion; nine `Phase2Batch` records in sealed storage; and counts-only in public `Phase2Draw`.
- `test_the_replacement_is_one_batch_from_its_own_stream` (lines 106–113) checks `draw_replacement` for ≥ 140 signals, repeatability, and independence from `phase2/batches`.

### Result

`src/transitsieve/phase2/draw.py` and `src/transitsieve/records/seeds.py` satisfy every draw requirement in the brief. **No blocking finding.**

One non-blocking item is carried to [Non-blocking findings](#non-blocking-findings):

- **`src/transitsieve/phase2/draw.py`, `run` (line 99).** The second-draw `PermissionError` message reads `"the Phase 2 batches are drawn already; a failed batch is redrawn into the spare"`, which conflicts with Decision 5 of the preregistration (a failed batch is replaced by `p2-r1` from the reserve split, not `p2-spare`; see [The preregistration](#the-preregistration)). Recommendation: update the message to reference `p2-r1` from the reserve split.

## Arm A

At `eb698f7bc629`, Arm A uses only public `PoolScore` records as ranking inputs. In `src/transitsieve/arms/a.py`, `pool` (lines 42–45) selects records by the requested method, batch, and template; `ranking` (lines 48–57) uses those payloads and refuses an empty pool or a pool with mixed method digests.

> `src/transitsieve/arms/a.py`:     return [r.payload for r in store.records("PoolScore") if r.key.startswith(prefix)]

`order_key` (lines 26–31) sorts by SDE descending, then, within equal SDE, by SNR descending with missing or non-finite SNR last, then by pseudonym ascending. It rejects non-finite SDE. `rank` (lines 34–39) rejects duplicate pseudonyms, so the final tie-break gives accepted candidates a total order.

> `src/transitsieve/arms/a.py`:     return (-sde, 0 if has_snr else 1, -snr if has_snr else 0.0, score["pid"])

**Result:** Arm A matches the required input and ordering rule. No blocking finding.

## Arm B and the cost ledger

The check reads `src/transitsieve/arms/b.py` (483 lines), `src/transitsieve/arms/ledger.py` (161 lines), `src/transitsieve/arms/model.py` (54 lines), the import lines of `src/transitsieve/arms/forum_model.py`, `config/arm-b-dev-k5-1.toml` and `config/prices-arm-b.toml`, all at `eb698f7bc629`. The rest of `forum_model.py` was not read beyond its imports and a search for "history". No arm B run was executed.

### Groups of 20 with the two anchors, one merge over the top 40

**Group size.** `RunConfig` defaults to `group_size: int = 20`. `config/arm-b-dev-k5-1.toml` does not override it.

**Group sending.** `ArmB.run` sends each group together with both anchors. The shown order comes from `shown_order` over `sorted(members) + sorted(anchors)`, permuted by the stream `arm-b/<run>/order/<g>`:

> `src/transitsieve/arms/b.py`: order = shown_order(members, [hi.pid, lo.pid], cfg.master_seed, cfg.seeds, g)

**Group shape.** `groups_of` cuts the seeded shuffle (`arm-b/<run>/groups`) into `ceil(n / size)` groups. The last groups are one smaller rather than leaving a remnant group. The groups are fixed in the `ArmBPlan` record on the first start (`plan`).

**Anchor calibration.**
- `calibrate` maps each score to `(s - lo) / (hi - lo)`.
- It raises `ValueError` when the high anchor does not score above the low anchor.
- It is called inside the `parse` closure, so that case is handled as an unparsable answer.
- `plan` refuses an anchor that is among the batch's dossiers (`"an anchor is among the batch's dossiers"`).

**Merge.**
- `merge_size` defaults to 40, and `check` restricts it to 30–40.
- `run` takes `first[:min(cfg.merge_size, len(first))]`, ordered by calibrated score, then rank in the group, then pseudonym.
- It sends one `merge` call and builds the order as `merged + [p for p in first if p not in set(merged)]`.
- Ranks 1–40, which contain the band 11–30 that arm C reranks, therefore come from one model ordering.
- This matches the rule recorded in `RULE`.

### Calls without history; the model

**No conversation history.**
- Every call is `self.model.send(self.cfg.model, SYSTEM, parts, self.cfg.max_tokens, provider=..., call_id=cid)` in `ArmB._ask`.
- The `Model.send` signature in `src/transitsieve/arms/model.py` takes a system text and the parts of this one call only. There is no message list or prior turn.
- `forum_model.py` has no line containing "history". This was a search, not a full read.
- The `call_id` (`call_id`, a SHA-256 over run, group/merge and attempt) is used only so that FORUM returns an answer it already holds. It does not add context.

**Model.** The model is the configured `cfg.model`. The only arm B run file at the pinned commit read here is the development one:

> `config/arm-b-dev-k5-1.toml`: model = "claude-haiku-5-5"

**Price check.**
- `config/prices-arm-b.toml` holds an entry for `claude-opus-5-5`: 4.0 in, 20.0 out, cache write 5.0, cache read 0.2 USD per Mtok, `as_of = "2026-12-17"`.
- `ArmB.__init__` refuses a table that blends more than 0.0006 away from FORUM's list price.
- So an Opus run is supported by the code and the price table.

**What is missing for Phase 2.** None of the files read is a Phase 2 run file naming `claude-opus-5-5`, its cap, its anchors and its `dossier_batch`. Whether one exists elsewhere in `config/` was not checked, so the finding is conditional:

- **R-B1 (required if no such file exists at `eb698f7bc629`).** Commit the Phase 2 arm B run file before signature (for example `config/arm-b-p2.toml` (new)) and name its SHA-256 in the preregistration. It must hold:
  - `model = "claude-opus-5-5"`;
  - the two anchors;
  - `group_size = 20` and `merge_size = 40`;
  - `pool_sample`;
  - `cap_usd`.

  Reason: the preregistration's Decision 2 and the frozen anchors are otherwise not tied to code. Running `config/arm-b-dev-k5-1.toml` unchanged would rank with Haiku.

**Access type.** Decision 2 fixes the installation's API key. The code still accepts a subscription sign-in: `ArmB.notice` only warns (`SUBSCRIPTION_NOTICE`). The plan records `access`, so a resume on another kind of access stops, but nothing refuses a subscription at the first start. See the non-blocking item N-B2 below.

### What a prompt holds

**Group prompt.** `group_prompt` sends:
- one fixed instruction naming the two anchor pseudonyms;
- for each signal, `Text(f"Signal {s.pid}:" ...)` and `Image(s.jpeg, s.pid)`;
- the JSON format line.

**Merge prompt.** `merge_prompt` sends the same per-signal parts, without anchors.

**Dossier text is refused.** `RunConfig.check` refuses dossier text outright:

> `src/transitsieve/arms/b.py`: raise ValueError("dossier_text: FORUM takes at most 40,000 characters a call, fewer than 40 dossiers")

So in every run that passes `check`, a prompt holds only:
- pseudonyms that must match `PID = ^[A-Z]{5}-\d{1,2}$` (`read_signal` refuses anything else);
- their JPEG sheets;
- fixed instruction text.

`SYSTEM` also tells the model not to name or guess a star, catalogue, survey or mission.

**Inputs read.** Arm B's only inputs are `cache/dossiers/<method>/<batch>/<template>/*.md|.jpg` (`ArmB.dir`, `dossiers`, `signal`) and the two anchor files. Whether a sheet itself shows a star key was settled with the dossier writer in kepler-5's review and is not reopened here.

### An unusable answer: retried and recorded

`ArmB._ask` makes at most two attempts (`for attempt in (0, 1)`).

**When the answer parses badly.** An answer fails to parse when:
- it is not the JSON asked for;
- it names a signal outside the group, or one twice;
- it leaves one out;
- it gives a score outside 0–100;
- it gives a non-positive or non-integer rank;
- the anchors are inverted.

In each case the call is booked (`Ledger.book`), an `ArmBUnusable` record keyed `<run>/<call_id>` is written with the reason (`Ledger.unusable`), and the next attempt is made.

**When the call is sent but no reply comes.** The call is booked at its worst case (`estimated: True`) and the next attempt is made.

**When the call is never sent.** A `ProviderError` with `sent=False` raises at once and books nothing.

**After the second failure.** The run stops with `ArmBError("... no usable answer after two attempts ...")`.

**On resume.** Groups that already have an `ArmBGroup` record are skipped. `Ledger.spoilt` counts the earlier unusable calls of that group, so new call ids follow on (`base + attempt`).

This meets the brief, and all attempts stay visible in `ArmBCall`/`ArmBUnusable`. The caveat follows. Each resume grants two further attempts, so the number of attempts per group is bounded only by the cap. The preregistration's allocation reserves exactly one retry per group (see [The preregistration](#the-preregistration), "Budget"). See the non-blocking item N-B1.

### The cost ledger, cache rates and the stop at the cap

**What each call records.** `Ledger.book` writes one `ArmBCall` per call id. It records:
- tag `arm-b`, provider and model;
- the token counts;
- the image count;
- the frozen `price`;
- `usd` and `worst_usd`;
- `subscription`;
- FORUM's own `forum_usd`.

A second fetch of the same id is booked once (`held`).

**Cache rates.**
- `Price.cost_of` prices plain input, `cacheWrite` and `cacheRead` separately when the usage reports them.
- Otherwise it prices every input token at the input rate.
- A plan frozen before 2026-12-17 without cache rates falls back to the input rate.
- The Opus entry's rates are write 5.0 (1.25 × input) and read 0.2, as the file's header states.

**The stop at the cap.**
- Before every new call, `Ledger.admit` raises `CapReached` if `spent + worst > cap_usd`.
- `worst` = `Price.cost` over `tokens_in_bound`: characters / 3, plus 1,700 per picture, plus 64.
- Input is charged at the dearer of the input and cache-write rates, and output at the full `max_tokens`.
- A reply can therefore never take the spend past the cap. `cmd_rank_b` reports the stop and exits with code 2.
- The price is frozen in `ArmBPlan` at the first start. A resume uses `Price.from_record`.

**Scope of the cap.** The cap is per run. `Ledger.calls` filters on the key prefix `B/<run>/`. The comparison-wide €60 cap and the combined B + C spend check required by the preregistration ("Budget", Decision 4; and the decision step 2's "within the cap", see [The decision: tests and gates](#the-decision-tests-and-gates)) are not enforced in any arm B file.

- **R-B2 (required unless shown in [Arm C](#arm-c)).** Arm B can hold only its own run under the cap. The preregistration must name the code or the manual step (with the record it writes) that checks the combined spend of B and C against the €60 cap, converted at the recorded ECB rate, before each paid run. If no file at `eb698f7bc629` does this, add it. A candidate home is `src/transitsieve/batch/run.py`. Reason: Decision 4 says "stop and record a run that would cross the cap", and per-run caps alone cannot guarantee that.

### Non-blocking findings for arm B (to be carried into [Non-blocking findings](#non-blocking-findings))

- **N-B1 — `src/transitsieve/arms/b.py`, `ArmB._ask` / `Ledger.spoilt`.** Retries are unbounded across resumes; the cap still holds.
  - Recommendation: for Phase 2, refuse a third attempt on a group, or record a resumed group as a deviation in the batch journal.
- **N-B2 — `src/transitsieve/arms/b.py`, `ArmB.__init__` / `notice`.** A subscription sign-in is warned about but accepted, while Decision 2 fixes the API key.
  - Recommendation: a run-file flag (e.g. `require_api_key = true`) that raises on `subscription`.
- **N-B3 — `src/transitsieve/arms/b.py`, `sample_of` / `RunConfig.pool_sample` (at most 198).** If a Phase 2 batch holds more than 198 dossiers, arm B ranks a sample, and the `Ranking` order lacks the remaining signals. `decide` would then refuse the pair, because it refuses rankings that are not the same signals (see [The decision: tests and gates](#the-decision-tests-and-gates)).
  - The draw fixes a minimum of 140, not a maximum.
  - Recommendation: `draw.py` or the Phase 2 run file should guarantee batch size ≤ 198, or arm B should refuse `pool < dossiers` for Phase 2.
- **N-B4 — `src/transitsieve/arms/b.py`, `ArmB.estimate`.** The estimate is made "without retries". The preregistration's B allowance of eight runs plus one retry per group must be computed by doubling the group calls. The number used should be written into the allocation (see Decision 4 in [The preregistration](#the-preregistration)).

## Arm C

The check reads `src/transitsieve/batch/run.py` (463 lines), `src/transitsieve/batch/verify.py` (154 lines), and `tests/test_batch.py` (lines 1–200) at `eb698f7bc629`. No batch or test was executed.

### Band selection and preservation of ranks 1–10 and 31 onward

`BatchConfig` (`src/transitsieve/batch/run.py`, lines 68–86) defaults to `band_first: int = 11` (line 83) and `band_last: int = 30` (line 84).

- **Freezing the band.** In `Batch._freeze` (lines 193–223), the runner loads the base `Ranking` record (`f"{cfg.base}/{cfg.method}/{cfg.dossier_batch}/{cfg.template}"`, line 195), verifies that the base order has at least `cfg.band_last` candidates (lines 200–201), and slices the 20-signal band:

> `src/transitsieve/batch/run.py`:         band = order[cfg.band_first - 1:cfg.band_last]

  Only the dossiers and JPEG plot sheets for `pid in band` are packaged into `band.md`, `index.md`, and per-signal `<pid>.md` files (lines 204–219), uploaded to the FILES read folder (`_files`, lines 242–250), verified in the task workspace copy (`_copy`, lines 296–311), and attached as `view`-mode pictures (`_pictures`, lines 313–320). The FORUM table never receives signals outside ranks 11–30.
- **Rebuilding the full ranking.** In `Batch._close` (lines 415–425), the final order splices the reranked band back into the base order:

> `src/transitsieve/batch/run.py`:         final = order[:cfg.band_first - 1] + band + order[cfg.band_last:]

  With `band_first = 11` and `band_last = 30`, `order[:10]` (ranks 1–10) and `order[30:]` (ranks 31 onward) are kept verbatim from the base ranking. Line 420 asserts `sorted(final) == sorted(order)`.
- **Replay check.** `replay` (lines 428–462) re-verifies the saved `report.md` and frozen inputs against their journaled SHA-256 digests, re-runs `verify.verify`, reconstructs `final = order[:cfg.band_first - 1] + band + order[cfg.band_last:]` (line 458), and raises `BatchStop` if it differs from the stored `Ranking` record `C/<batch>` (lines 459–461).

### Report verification

`verify` in `src/transitsieve/batch/verify.py` (lines 132–154) checks four conditions on the FORUM report:

1. **Block parsing (`parse_block`, lines 68–81).** Exactly one fenced ` ```transit-ranking ` block must appear, and every non-empty line must parse as a rank and a pseudonym matching `LINE`.
2. **Contiguous ranks and exact band membership (lines 136–149).** The ranks must equal `range(first_rank, first_rank + len(band))` (11 to 30) without gaps, and the pseudonyms must match `band` with no missing, extra, or duplicate entries.
3. **Leak check (`leaks`, lines 84–89).** Rejects mission or catalogue names (`REPORT_WORDS`), catalogue identifiers (`KIC`, `KOI`, `TIC`, `TOI`, `EPIC`, `Kepler`, `K2`), runs of six or more digits, and sexagesimal or degree coordinates.
4. **Measurement grounding (`cited_problems`, lines 114–129).** Every measurement cited with a dossier unit (`ppm`, `d`, `h`, `σ`, `mas`) in a sentence that names a band member—or stands under a heading naming one band member—must match a value shown in that member's dossier, allowing rounding to the written decimal places (`_shown`, lines 107–111).

Which band members' plot sheets were viewed in the run is recorded in `Verdict.viewed` (line 153) but does not fail the report. `Verdict.ok` is `not problems`, and `Verdict.order` is populated only when `ok` is true (line 154).

### Fallback to arm B's order and failure accounting

- **Missing or unverified report.** In `Batch._report` (`src/transitsieve/batch/run.py`, lines 359–387), if `forum_result` raises `ToolError` (the run ended without a document) or returns `which` outside `("result", "accepted")`, `_no_report` (lines 389–395) records a failing verdict (`Verdict(ok=False, problems=[why])`). Otherwise `verify.verify` checks the fetched report text.
- **No acceptance on failure.** `Batch._accept` (lines 397–402) calls `forum_accept` only when `report["verdict"]["ok"]` is true; a failing report is left unaccepted.
- **Exported fallback record.** `Batch._export` (lines 404–413) writes `transit-ranking-report.md` when `ok` is true, and `transit-ranking-fallback.json` containing `"fallback": True`, `problems`, `table`, `version`, `report_sha256`, and `band` when `ok` is false.
- **Fallback order and failure flag.** In `Batch._close` (lines 415–425):

> `src/transitsieve/batch/run.py`:         band = report["verdict"]["order"] if ok else frozen["band"]

  When `ok` is false, `band` reverts to `frozen["band"]`, so `final` equals the base arm's order (arm B's order when `base = "B"`). The `Ranking` record `C/<batch>` stores `"fallback": not ok` (line 422), and `_close` returns `{"ranking": f"C/{cfg.batch}", "fallback": not ok}` (line 425), recording the failure separately from a verified report that happens to keep B's order.

### Budget enforcement and configuration

- **Comparison-wide cap not enforced here.** `Batch._start` (`src/transitsieve/batch/run.py`, lines 324–334) passes only the per-batch `"budgetUsd": self.cfg.budget_usd` to `forum_run_start`. Nothing in `src/transitsieve/batch/run.py` checks cumulative B + C spend against the €60 cap in Decision 4. **R-B2** from [Arm B and the cost ledger](#arm-b-and-the-cost-ledger) is therefore not resolved by arm C.
- **Default `rounds = 1`.** `BatchConfig.rounds` defaults to `1` (`src/transitsieve/batch/run.py`, line 81), whereas Decision 3 in [The preregistration](#the-preregistration) fixes **two rounds** per batch and `base = "B"`. This is a configuration parameter rather than a code defect, provided the Phase 2 batch configs set `rounds = 2` and `base = "B"`.

### Test coverage in `tests/test_batch.py`

The unit tests exercise end-to-end reranking of ranks 11–30 with ranks 1–10 and 31 onward preserved (`test_one_batch_end_to_end`, lines 66–81), fallback to the base order with `fallback: True`, no `forum_accept`, and a written `transit-ranking-fallback.json` (`test_a_failed_report_falls_back_to_the_base_and_is_not_accepted`, lines 129–139), the verification rules (`test_the_check_of_a_report`, lines 155–183), and deterministic reconstruction (`test_replay_rebuilds_the_ranking_and_notices_a_changed_report`, lines 186–194).

### Result

`src/transitsieve/batch/run.py` and `src/transitsieve/batch/verify.py` implement the 11–30 band reranking, preservation of ranks 1–10 and 31 onward, verification checks, and fallback-with-failure accounting as specified. **No blocking finding in arm C's reranking or verification logic; R-B2 (the combined €60 cap check) remains open and is carried to [Verdict](#verdict).**

One non-blocking item is noted for [Non-blocking findings](#non-blocking-findings):

- **`src/transitsieve/batch/run.py`, `BatchConfig` (lines 74, 81).** `rounds` defaults to `1` and `base` accepts `"A"` as a stand-in. Recommendation: verify before launch that every Phase 2 batch configuration file sets `base = "B"`, `rounds = 2`, and the Decision 3 model roster.

## The blinding of the arms

### Static import guard

At `eb698f7bc629`, `tests/test_import_graph.py:12–14` defines the guarded packages: `src/transitsieve/arms/`, `src/transitsieve/batch/`, `src/transitsieve/forum/`, `src/transitsieve/dossier/`, and `src/transitsieve/analysis/`. The scope is broader than an entry-point smoke test: `guarded_modules` (lines 58–63) takes every immediate `*.py` file in those directories, including package initializers, as a starting point. Thus it includes Arm A (`src/transitsieve/arms/a.py`), Arm B and its prompt and model adapters (`src/transitsieve/arms/b.py`, `src/transitsieve/arms/model.py`, `src/transitsieve/arms/forum_model.py`), and Arm C’s batch and verification modules (`src/transitsieve/batch/run.py`, `src/transitsieve/batch/verify.py`). Top-level FORUM modules are starting points in their own right.

`imports_of` (lines 25–45) reads explicit `import` and `from` statements from the AST, resolves relative imports, and includes parent packages so their `__init__.py` imports are not missed. `reach` (lines 48–55) follows those edges transitively. `test_no_guarded_module_reaches_the_sealed_ledger` (lines 66–70) then checks both the direct ledger route and the indirect evaluator route:

> `tests/test_import_graph.py`:         assert SEALED not in reach(m), f"{m} reaches {SEALED}"
> `tests/test_import_graph.py`:         assert not any(r.startswith(EVALUATOR) for r in reach(m)), f"{m} reaches the evaluator"

`test_the_walk_sees_through_packages` (lines 73–77) checks that starting at `src/transitsieve/records/__init__.py` reaches `src/transitsieve/records/store.py` without reaching `src/transitsieve/records/sealed.py`. This is a description of the assertions, not a report that the tests passed.

### Entry-point trace and coverage gaps

| Entry point | Evidence and remaining check |
|---|---|
| Arm A: `src/transitsieve/arms/a.py`, `pool` and `ranking` | The input read in `pool` (lines 42–45) is `store.records("PoolScore")`; `ranking` (lines 48–57) uses those payloads. This establishes the ranking input, not the complete transitive import closure of the store and its package initializers. |
| Arm B: `src/transitsieve/arms/b.py`, `group_prompt`, `merge_prompt`, and `ArmB._ask` | The prompt builders use pseudonyms and sheets; `_ask` hands the current prompt to the `Model.send` interface in `src/transitsieve/arms/model.py`. The static guard starts at both modules and at the FORUM adapter, `src/transitsieve/arms/forum_model.py`. The adapter’s imports were inspected, but its complete send path and downstream FORUM imports were not traced for this section. |
| Arm C and FORUM: `src/transitsieve/batch/run.py`, `src/transitsieve/batch/verify.py`, and `src/transitsieve/forum/` | These modules are in the guard’s starting set as described above. That establishes coverage of their explicit import edges if the test is run; it does not substitute for tracing the actual batch-to-FORUM prompt construction and dispatch. That trace is not established by the evidence here. |

Two limits matter for the freeze. First, `tests/test_import_graph.py`, `test_no_guarded_module_reaches_the_sealed_ledger`, does **not** forbid `src/transitsieve/records/space_import.py` or `src/transitsieve/records/spaces.py` as destinations. Either could enter an arm’s closure without violating that assertion, provided it did not lead to the ledger or evaluator. Neither module’s absence from all arm paths has been independently established here. Second, `imports_of` follows only explicit imports to local `transitsieve` modules. It does not check dynamic imports, direct filesystem reads, or external provider behavior. `guarded_modules` also does not independently start at nested modules or modules outside the listed packages, including the upstream writer `src/transitsieve/blinding/run.py`; a module outside that starting set is checked only if a followed import reaches it. The public writer’s output is reviewed separately in [kepler-5 unchanged since its assent](#kepler-5-unchanged-since-its-assent).

**Open freeze check — `tests/test_import_graph.py`, `guarded_modules` and `test_no_guarded_module_reaches_the_sealed_ledger`.** Before signature, record the pinned-commit import trace from Arm A, Arm B’s prompt builders and FORUM adapter, and Arm C’s batch and FORUM dispatch. Verify that none reaches `src/transitsieve/records/sealed.py`, `src/transitsieve/evaluate/`, `src/transitsieve/records/space_import.py`, or `src/transitsieve/records/spaces.py`; inspect the actual prompt and dispatch code for reads outside that static graph. Add an explicit regression assertion for the two T11 modules on arm and FORUM paths and record the test result. This is a missing verification, not evidence that a path reads sealed data.

## Non-blocking findings

Each item below names its file and function or line at `eb698f7bc629`. None withholds assent. Each item records its source section. The full reasoning stays in that section and is not repeated here.

### From [The decision: tests and gates](#the-decision-tests-and-gates)

- **N-D1: `src/transitsieve/phase2/decide.py`, `decide` (line 46).**
  - **What happens:** The function accepts any number of batches. The draft and `scripts/power_phase2.py` fix the null at 2^8.
  - **Recommendation:** Add `len(challenger) == 8` to the input check.
  - **Why it does not block:** `src/transitsieve/phase2/draw.py` produces exactly `BATCHES`.
- **N-D2: `src/transitsieve/phase2/decide.py`, `outcome` (lines 68–74).**
  - **What happens:** The draft's step 2, "within the cap", is not checked here.
  - **Recommendation:** Keep this file free of budget logic. Enforce the cap where the paid runs happen.
  - **Why it does not block here:** This item does not block on its own. The enforcement gap is carried as R-B2 in [Arm B and the cost ledger](#arm-b-and-the-cost-ledger) and is decided in the [Verdict](#verdict).

### From [Arm B and the cost ledger](#arm-b-and-the-cost-ledger)

- **N-B1: `src/transitsieve/arms/b.py`, `ArmB._ask`, and `src/transitsieve/arms/ledger.py`, `Ledger.spoilt`.**
  - **What happens:** Each resume grants two more attempts. Attempts per group are therefore bounded only by the run cap, which still holds. The preregistration's allocation reserves one retry per group.
  - **Recommendation:** Refuse a third attempt in Phase 2, or log every resumed group as a deviation in the batch journal.
- **N-B2: `src/transitsieve/arms/b.py`, `ArmB.__init__` and `notice`.**
  - **What happens:** A subscription sign-in is warned about but accepted. Decision 2 fixes the installation's API key.
  - **Recommendation:** Add a run-file flag that raises on `subscription`.
- **N-B3: `src/transitsieve/arms/b.py`, `sample_of` and `RunConfig.pool_sample` (at most 198).**
  - **What happens:** A batch with more than 198 dossiers would be ranked only as a sample. `decide` would then refuse the pair as rankings of different signals.
  - **Effect:** The comparison fails safe and does not silently bias the result.
  - **Recommendation:** Bound the batch size in `src/transitsieve/phase2/draw.py`, or make arm B refuse `pool < dossiers` in Phase 2.
- **N-B4: `src/transitsieve/arms/b.py`, `ArmB.estimate`.**
  - **What happens:** The estimate excludes retries.
  - **Recommendation:** Compute the B allowance in the preregistration's "Allocation" with the group calls doubled, and write that number down. This item is the same point as the Decision 4 recommendation in [The preregistration](#the-preregistration).

### From [The preregistration](#the-preregistration)

- **N-P1: `preregistrations/phase2/2026-12-17-draft.md`, Decision 1.**
  - **What happens:** The sealed split was opened for the Phase 1 exit.
  - **Recommendation:** Word the text as "previously opened for Phase 1".
  - **Why it does not block:** This is wording only. The draft already states that those labels chose no arm, prompt, anchor or band rule.
- **N-P2: `preregistrations/phase2/2026-12-17-draft.md`, "Power analysis".**
  - **What happens:** Zero passes in the zero-gain simulations is not a general type-I estimate. No power is computed for arm C.
  - **Recommendation:** Say both things in the draft's text.
  - **Why it does not block:** The exact tests carry the error control. The power analysis only sizes the gate.

### From [The blinding of the arms](#the-blinding-of-the-arms)

- **N-I1: `tests/test_import_graph.py`, `imports_of` (lines 25–45).**
  - **What happens:** Only explicit local imports are followed. Dynamic imports and direct file reads are not seen.
  - **Recommendation:** Add a grep-style assertion that no guarded module names `sealed`, `importlib` or the ledger path.
  - **Why it does not block on its own:** The two T11 modules and the full arm and FORUM trace are carried as an open freeze check in that section. Its disposition is decided in the [Verdict](#verdict).

### Not included here

The following items are not listed here because they may block. They are disposed of in the [Verdict](#verdict):

- R-B1, the Phase 2 Opus run file;
- R-B2, the combined €60 check;
- the replacement-trigger wording under Decision 5;
- the `git log` check of the frozen paths;
- the open import-trace check.

The sections on [The draw of the batches](#the-draw-of-the-batches) and [Arm C](#arm-c) are not yet written. Any non-blocking findings they produce must be added to this list under the same scheme.

## Verdict

End with exactly one of two outcomes. Either ASSENT naming `eb698f7bc629`, or REQUIRED CHANGES, each given with file and reason; the unverifiable frozen-path history is either among those changes or resolved by an owner `git log` check.

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-17 from the entries of the run. No model wrote this appendix.

### Brief

> This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces
> `docs/exoplanet-transit-search-plan-2026-12-05.en.md`, sections "Code review before freeze" and "Phase 2"), at the
> commit pinned in this room. It decides whether the preregistration `preregistrations/phase2/2026-12-17-draft.md`
> may be signed and the eight Phase 2 batches drawn.
>
> **What is frozen already.** The method kepler-5 passed its review: ASSENT for `f81893def229`
> (`reviews/2026-12-14-kepler-5-followup-2/record/result.md`, "Verdict"). This review does not reopen it. Show at the
> pinned commit that nothing it rests on changed since `f81893def229`:
> - the SHA-256 of `config/method-kepler-5.toml` begins `ec929fbda170`;
> - the evaluator digest is `3b2e054370fe`: the first 12 hex digits of SHA-256 over each
>   `src/transitsieve/evaluate/*.py`, in sorted order, each as name + NUL + bytes;
> - `src/transitsieve/analysis/`, `src/transitsieve/dossier/`, `uv.lock`, `pyproject.toml` and
>   `scripts/build-cuda.sh` are as they were at `f81893def229` (the commit history of the pinned tree shows it).
>
> The one change since then in the dossier writer is `src/transitsieve/blinding/run.py`: it also writes a public
> `PoolScore` record (a pseudonym's SDE and SNR, arm A's input). Check that it holds no star and no signal key.
>
> **What is new and is reviewed here.**
> 1. **The preregistration** `preregistrations/phase2/2026-12-17-draft.md`: its five decisions (all made by the owner
>    on 2026-12-17), the measure, the gates, the power analysis and the budget.
> 2. **The decision** `src/transitsieve/phase2/decide.py`: the exact one-sided McNemar test, the exact 2^8
>    batch-swap permutation test, the gates (net gain at least 8, no batch 3 or more below), the fixed sequence.
>    Check them against the preregistration's section "The decision", and against `scripts/power_phase2.py`, whose
>    tests they must equal (`tests/test_phase2.py`).
> 3. **The draw** `src/transitsieve/phase2/draw.py`: by star, without replacement, from the named stream
>    `phase2/batches` of `config/sample-phase1.toml`'s master seed (`records/seeds.py`), at least 140 signals a batch,
>    controls excluded; refused until the `Preregistration` record `phase2` holds the file's SHA-256, and a second
>    time; the stars only in the sealed ledger, counts only in the public `Phase2Draw`; the replacement batch from the
>    reserve split (`draw_replacement`, stream `phase2/spare`).
> 4. **Arm A** `src/transitsieve/arms/a.py`: SDE descending, then SNR descending (none last), then pseudonym, from
>    `PoolScore` only.
> 5. **Arm B** `src/transitsieve/arms/b.py`, `arms/forum_model.py`, `arms/model.py`, `arms/ledger.py`,
>    `config/arm-b-dev-k5-1.toml`, `config/prices-arm-b.toml`: groups of 20 with the two anchors, one merge pass over
>    the top 40, calls without history, the model Claude Opus 5.5; what a prompt holds (pseudonymous dossiers and
>    sheets only); how an unusable answer is retried and recorded; the cost ledger with its cache rates and the stop
>    at the cap.
> 6. **Arm C** `src/transitsieve/batch/run.py`, `batch/verify.py`: ranks 11 to 30 of arm B reranked by a FORUM table,
>    1 to 10 and 31 onward kept; a report that fails verification falls back to arm B's order and counts as a failure.
> 7. **The blinding of the arms.** No arm, prompt or FORUM path can read the sealed ledger: `tests/test_import_graph.py`
>    and the modules' imports. `records/space_import.py` and `records/spaces.py` (the copy of the records in
>    phi-spaces, T11) are not on any arm's path: confirm it.
>
> The development runs of arm B on `dev-k5` (`reviews/` does not hold them; the implementation plan's T7 does) informed
> the preregistration and are development data. The development and threshold numbers in the preregistration may be
> used. The room never sees sealed labels, and no sealed file is in the repository.
>
> **What the result is.** A review document that ends with one of:
> - **ASSENT**, naming the pinned commit: the preregistration may be signed as it stands, and the batches drawn;
> - **REQUIRED CHANGES**, each concrete, with file and reason.
>
> A finding that does not block is listed apart and does not withhold assent.

Criteria the document was held against:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
5. No claim about the code without having read it in the repository
6. The method file's SHA-256 and the evaluator digest are recomputed at the pinned commit by a script whose result is cited
7. The gates and tests of decide.py are checked against the preregistration's "The decision" and the power script
8. The draw is checked for star-whole batches, the named stream, the refusal without the record, and counts-only in public
9. No arm, prompt or FORUM path can read the sealed ledger, shown from the imports and the import-graph test
10. Each of the five decisions is stated as the preregistration fixes it, with any inconsistency named
11. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

### Sources

- Repository `github.com/jeamy/transitsieve` at commit `eb698f7bc6296348c3e0b1dbbbe509a22e13c0ae` (eb698f7bc6296348c3e0b1dbbbe509a22e13c0ae), 184 files, read-only

### Models

- M1: anthropic/claude-opus-5-5
- M2: google/gemini-4-neon
- M3: openai/gpt-6.2-sol

### Result

Table B, version 11: not accepted by anybody: this is the newest draft.

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Divide the reading. M1 takes the hashes, the frozen-base history and decide.py against the preregistration and the power script. M2 takes the draw, the blinding and the import graph. M3 takes arms A, B and C, PoolScore, prices and the ledger. Each finding gets a file and a function or line. (agreed: M1, M3, M2; of 3)
- Draft one table of open decisions with a recommendation each, built from the five owner decisions plus any gaps we find. That way nothing gets buried in the prose. (agreed: M1, M3, M2; of 3)
- Trace imports from each arm and FORUM entry point as well as reading `tests/test_import_graph.py`; the test alone establishes only the paths it covers. (agreed: M3, M2, M1; of 3)
- Structure the review in the brief's exact order (Frozen baseline, Preregistration, Decision, Draw, Arms A/B/C, Blinding, Non-blocking findings, Verdict) so every criterion maps cleanly to a section. (agreed: M2, M3, M1; of 3)

### Assumptions

None.

### Ballots

None.

### Objections still standing

None.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- https://github.com/jeamy/transitsieve at eb698f7bc629 (proposed, not decided): cited in "Scope and commit", "kepler-5 unchanged since its assent", "The preregistration", "The decision: tests and gates", "The draw of the batches", "Arm A", "Arm B and the cost ledger", "Arm C", "The blinding of the arms", "Non-blocking findings"

### Cost

Not recorded for this version.
