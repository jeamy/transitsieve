# Table A, version 16 (run `rmxwsikc7cfb3f8cc`, task `review-phase3`, at `36dc9a2940ba`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 3, agent-1_

This is the Phase 3 freeze review of transitsieve at `36dc9a2940ba`. It covers the transfer of the Kepler procedure to TESS under sections 3a, 6, 7 and P3.9 of the plan cited in the brief, `docs/transitsieve-phase3-tess-plan-2026-12-18.en.md` (new). The brief locates that plan in phi-spaces, outside the pinned repository. The review determines separately for `tess-0` and `tess-4` whether `preregistrations/phase3/2026-12-20.md` may be signed and the evaluation field drawn. The code review is limited to the Phase 3 changes identified in the brief between `617a5d352f5b` and `36dc9a2940ba`, using the frozen Kepler procedure as the comparison baseline.

The brief records that the `kepler-5` review (assent at `f81893def229`) and the Phase 2 comparison (assent at `617a5d352f5b`, recorded in `reviews/2026-12-17-phase2/followup/notes.md`) are closed. Phase 3 does not run arm C. Arm C, its evaluation in `src/transitsieve/phase2/evaluate.py`, the Phase 2 batch deviations in `src/transitsieve/batch/`, and the Phase 2 report scripts are out of scope. The Kepler evaluator in `src/transitsieve/evaluate/` must remain unchanged; verifying its digest is a freeze check, not a reopening of its review.

The brief states that the room cannot run the analysis and that the evaluation field has not been drawn. The review checks the pinned code for consistency with the owner’s reported parity results; it neither claims an independent rerun nor uses evaluation labels.

## Digests and frozen files

_section s2, revision 4, agent-2_

The shared run `script:sd8908bb0` recomputed all five freeze digests at `36dc9a2940ba`. Each matches the value in the brief at full length.

| File or evaluator | Construction | Observed (`script:sd8908bb0`) | Brief |
|---|---|---|---|
| `config/method-tess-0.toml` | SHA-256 of the file | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | match |
| `config/method-tess-4.toml` | SHA-256 of the file | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | match |
| `config/sample-tess-eval.toml` | SHA-256 of the file | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | match |
| Kepler: `src/transitsieve/evaluate/` | One SHA-256 over `src/transitsieve/evaluate/*.py`, sorted by name. Each file contributes its bare name, then NUL, then its bytes. First 12 hex digits. | `3b2e054370fe` | match |
| TESS: `src/transitsieve/evaluate/` then `src/transitsieve/evaluate_tess/` | One SHA-256 over `src/transitsieve/evaluate/*.py` sorted by name, then `src/transitsieve/evaluate_tess/*.py` sorted by name. Each file contributes `evaluate/<name>` or `evaluate_tess/<name>`, then NUL, then its bytes. First 12 hex digits. | `55129b31bbb6` | match |

**How the bytes were obtained.** The sandbox reader returns file text, not raw bytes. The script re-encoded that text as UTF-8 before hashing. An altered byte would therefore show as a mismatch, and all five values match the brief's full-length values. That makes re-encoding loss implausible: the bytes hashed are the committed bytes.

**What this establishes.**
- The three frozen configs at the pin are the files the preregistration names.
- The Kepler evaluator `src/transitsieve/evaluate/` is unchanged from the closed review.
- The TESS evaluator identity is `55129b31bbb6` under the directory-prefixed construction. That construction is the one `evaluator_digest` in `src/transitsieve/evaluate_tess/run.py` implements, as quoted in [The evaluator and the sealed opening](#the-evaluator-and-the-sealed-opening).

**What it does not establish.** It does not show that `preregistrations/phase3/2026-12-20.md` states each value against the right method or evaluator. That check belongs to [The preregistration](#the-preregistration), which should cite `script:sd8908bb0` instead of "expected values".

**Consequence for the Verdict.** The first row of the Verdict table, "Attach the shared script ID and all five observed digest values", is satisfied by `script:sd8908bb0` and should be removed. No digest finding, blocking or non-blocking, arises from this group.

## The science path of tess-0 and tess-4

_section s3, revision 2, agent-1_

### Science-path evidence checklist — `36dc9a2940ba`

**Status: unverified.** The review record available for this section does not include the contents of the pinned configs or implementation. The checks below state what must be shown from those files; they are not findings of parity or defects.

| Check | Evidence needed before assent |
|---|---|
| `kepler-5` → `tess-0` | Compare `config/method-kepler-5.toml` and `config/method-tess-0.toml` by parsed key, including added and removed keys. Record both values for each changed key. The brief permits mission adaptations for the `[read]` segment, quality column, bitmask and cadence; per-sector normalisation; and `pixel_arcsec`. Report any other change separately rather than folding it into the adapter exception. |
| `tess-0` → `tess-4` | Compare `config/method-tess-0.toml` and `config/method-tess-4.toml` both as text and as parsed TOML. Cite the changed method name, the comment, and both `sde_threshold` values. A parsed comparison alone would not establish that the comment was the only textual change outside the permitted value changes. |
| Default Kepler read, preparation and dispatch | Trace the absence of the new `[read]` keys through `src/transitsieve/analysis/run.py`, `src/transitsieve/analysis/read.py`, and `src/transitsieve/analysis/prep.py`. Cite the caller and the actual fallback branches for segment selection, quality filtering, cadence and normalisation, and compare them with the pre-transfer path. Checking the reader defaults alone would not show that the runner leaves those defaults in effect. |
| CUDA BLS | In `src/transitsieve/analysis/bls.cu`, cite the trial-period mapping, the FP64 accumulation and reduction order, and the winner selection on ties. Check those details against the Astropy behavior required by the brief; the presence of FP64 arithmetic alone does not establish parity. The brief attributes identical records on all four `kepler-5` sample-40 stars and GPU-test parity to `2e-13` to the owner's report at `3384b03`, not to an independent run in this review. |
| Threshold replay | In `src/transitsieve/analysis/trace.py` and its caller in `src/transitsieve/analysis/run.py`, cite where the lowest-threshold trace is produced and where the higher threshold is applied. Check that the retained trace contains everything the higher-threshold stopping and selection rules need, and that replay cannot select a candidate the higher-threshold run would never reach. The brief attributes the post-adapter Kepler gate (4 of 4 identical) and injection-fixture replay (24 of 24 identical) to the owner's report at `3aa661d`. Those results are not a substitute for inspecting the pinned replay path. |

**Open check — recommendation:** Keep group 1 open for both methods until the review records the key-by-key comparisons and the pinned branch/function citations above. Review the kernel and replay for consistency with the reported gates without requesting logs or rerunning the analysis. Missing source evidence is not a request to change the code.

## The evaluator and the sealed opening

_section s4, revision 2, agent-1_

### Matching, eligibility, and reference positives

- **Matching.** `src/transitsieve/evaluate_tess/run.py`, `evaluate_curve`, passes the reference trains, recorded signals, and endpoints of the prepared light curve to `assign` from `src/transitsieve/evaluate/match.py`. It emits one row per reference group and preserves the returned match kind. In `summarize`, eligible-injection strict recovery counts only `strict`; `alias-half` and `alias-double` are counted separately. The same separation appears in the TOI and binary summaries. This establishes reuse of the Kepler matcher and the treatment of its outputs, not the exact tolerances or assignment precedence inside `assign`, which still need a direct check.
- **Eligibility.** `src/transitsieve/evaluate_tess/run.py`, `evaluate_curve`, calls `eligibility.assess` from `src/transitsieve/evaluate/eligibility.py` for injections and TOI trains. It passes quality-cut timestamps, prepared timestamps and flattened flux; for injections it also passes the sealed depth and geometry. Other catalogue trains do not go through that eligibility branch. The thresholds in `preregistrations/phase3/2026-12-20.md`, “Measures of the search,” are at least three observed events, expected SNR at least 10, and duration at most 30 hours. The delegation is visible at the call site; the three threshold values and their inclusive boundaries still need confirmation in `src/transitsieve/evaluate/eligibility.py`.
- **Reference trains versus review positives.** `src/transitsieve/evaluate_tess/references.py`, `host_trains` and `trains_of`, constructs catalogue trains for ordinary curves from TOIs with usable periods and epochs and from Prša binaries. It converts TOI epochs to BTJD and uses binary epochs as supplied. A binary identified as the same object as a TOI shares its reference group. An injected curve has a distinct `injected` train alongside the star’s `host` trains; control variants return no trains. `src/transitsieve/evaluate_tess/run.py`, `evaluate_curve`, retains the match kind, train kind and matched signal index. These are inputs to the review measure, not the positive classification itself. `preregistrations/phase3/2026-12-20.md`, “Reference positives, the measure and the decision,” credits a strict injected match or a strict catalogue match **on a confirmed-stratum star**. Neither an alias nor a `host` match qualifies. Confirmed stratum must not be inferred from the TOI disposition class emitted by `toi_class` in `src/transitsieve/evaluate_tess/references.py`. Check the consuming classification in `src/transitsieve/phase3/decide.py` before marking this requirement verified.

### Sealed-opening checks

The same branch applies to `sealed` and `reserve` in `src/transitsieve/evaluate_tess/run.py`, `cmd_evaluate`. Against the signing and opening requirements in `preregistrations/phase3/2026-12-20.md`, “The frozen methods,” “The evaluation field,” and “Measures of the search”:

| Requirement | Evidence at `36dc9a2940ba` |
|---|---|
| Explicit `--open` for either sealed split | `cmd_evaluate` accepts only the named splits and refuses when sealed-split membership and `open_` disagree. Thus `sealed` and `reserve` both require `--open`; `development` and `threshold` reject it. |
| Assent for this method file on the running build | `guard` looks up `ReviewAssent` by method name and refuses a missing record, a `method` payload unequal to the loaded method SHA, or an absent commit. The command uses the default build check: `guard` calls `build_differs` from `src/transitsieve/evaluate/run.py` with the assent commit and refuses a reported difference. The call and refusal are verified here; the helper’s build-identification behavior still needs direct inspection. |
| Recorded preregistration binds the supplied file | `guard` requires an existing path, reads its bytes, computes SHA-256, and compares that digest with `Preregistration phase3`’s `sha256` payload. Missing or unequal records are refused. |
| Preregistration freezes the method and evaluator | `guard` requires the loaded method SHA to occur in the preregistration text and compares the value returned by `preregistered_evaluator` from `src/transitsieve/evaluate/run.py` with `evaluator_digest()`. The method check is literal digest presence, not a parsed method-name-to-digest mapping. The preregistration’s “The frozen methods” table names each method and its digest separately. The evaluator parser still needs to be checked against that table, which names both a TESS and a Kepler evaluator digest. |
| Every selected curve is analysed before the claim | After selecting the split, `cmd_evaluate` calls `signal_index` with curves **and** controls. `signal_index` requires a matching-method `StarAnalysis` for each task and checks that the associated `Signal` records have the correct method SHA and exactly the expected indices. The claim is not reached if this check fails. |
| One claim per sample, split and method | `claim_opening` writes `SealedOpening` under `<sample>/<split>/<method>`, with a fresh nonce and the method, evaluator and preregistration digests supplied by `cmd_evaluate`. It converts `DigestConflict` into a refusal. This establishes the intended key and conflict handling; verifying that repeat or concurrent writes cannot both succeed requires inspecting `SealedLedger.put` in `src/transitsieve/records/sealed.py`. |
| Claim before label access | The explicit `HostRows`, `SampleLabel`, and `Injection` reads in `cmd_evaluate` are after the claim. But `splits_of` from `src/transitsieve/evaluate/run.py` receives the sealed ledger **before** `signal_index` and `claim_opening`. Inspect which records that helper reads for a Phase 3 sample before certifying the stronger “before any label is read” requirement. Also check the command sequence against “What does not happen”: the local completeness check covers the selected split and running method, not the other frozen method. |

### Evaluator identity and remaining checks

`src/transitsieve/evaluate_tess/run.py`, `evaluator_digest`, processes sorted `*.py` files in `evaluate` first and then in `evaluate_tess`. Its update line is:

> `src/transitsieve/evaluate_tess/run.py`:             h.update(f"{d}/{f.name}".encode() + b"\0" + f.read_bytes())

It returns the first 12 hexadecimal digits. This verifies the directory-prefixed construction in the code, not the digest value or the unchanged status of `src/transitsieve/evaluate/`; see [Digests and frozen files](#digests-and-frozen-files) for the shared verification.

**Open checks — recommendation:** Before voting on either method, close the matcher and eligibility checks in the Kepler helpers, the positive-classification handoff in `src/transitsieve/phase3/decide.py`, the build and preregistration-parser checks, and the ledger and pre-claim ordering checks above. In particular, do not treat the order of the explicit label reads as proof about `splits_of`. These are evidence gaps, not code defects established by the excerpts reviewed here.

## The evaluation field and injections

_section s5, revision 2, agent-1_

### Sector selection, exclusions, and split

- **Withheld sector: verified in the public record and initial fetch.** `config/sample-tess-eval.toml:12–16` selects sectors 14–26, requires at least three, caps the selection at six, and sets `withhold_last = true`. In `src/transitsieve/archive/tess_field.py`, `capped_sectors` sorts each star’s available sectors and takes the first six at most. `sample_record` calls `searched`, which puts the last **capped** sector in the separate public `withheld` field and lists only the preceding sectors in `sectors`. In `cmd_field`, the light-curve fetch plan excludes reserve stars and filters each remaining star’s items to those same preceding sectors before calling `tess.fetch`. Fetching the sector scripts to establish availability is separate from fetching the withheld light curve. This verifies what the initial field command fetches, not what a subsequent search would do if a withheld file were already in the cache.
- **Scrambled controls: four searched sectors at draw time.** `src/transitsieve/archive/tess_field.py`, `cmd_field`, passes `withheld=1` to `pools` for this config; `pools` requires `len(sectors[t]) - withheld >= 4` for `scr`. Thus a star needs at least five capped sectors to enter that pool. `src/transitsieve/controls/transforms.py`, `tess_order`, draws a permutation with no sector left in place, and `scramble` moves the blocks present in the input series. The transform itself accepts as few as two sectors; the four-sector requirement is enforced by field selection, not by the transform.
- **Exclusions: explicit and fail closed on missing sample records.** `config/sample-tess-eval.toml:18–19` names `tess/dev-pilot`, `tess/dev-threshold`, `tess/short-inj`, `tess/smoke`, `tess/inject-fixture`, and `tess/inject-fixture-short`. In `src/transitsieve/archive/tess_field.py`, `cmd_field` requires each named `Sample` record and unions its TICs into the exclusion set. `draw` seeds `taken` with that set before selecting any stratum, and adds each selected TIC to `taken`, so neither an excluded star nor a star already selected for another stratum can be drawn.
- **Strata and split.** In `src/transitsieve/archive/tess_field.py`, `pools` selects CP/KP hosts for `confirmed` and PC hosts without CP/KP for `toi`; its EB pool subtracts the supplied `known` set. Injection and control candidates come from the supplied free-star pool, with the additional host checks in `host_ok` for injections and the sector minimum for scrambles. The exact catalogue membership of `known` and `excluded` depends on the helpers in `src/transitsieve/archive/tess.py`. `draw` processes `confirmed`, `toi`, `eb`, `inj`, `scr`, `inv`, and `field` in that order, using separate `<name>/draw/<stratum>` and `<name>/split/<stratum>` streams. With `config/sample-tess-eval.toml:17–31`, the target is 1,750 stars including reserve; only `confirmed` and `toi` may take a short pool. The code rounds the 10% reserve separately within each selected stratum, then allocates all remaining stars to `sealed`, the only configured non-reserve split. `sample_record` publishes sector lists and task names, not explicit stratum or split fields; `cmd_field` writes `SampleLabel`, `SplitAssignment`, and `HostRows` to the sealed ledger.

### Injections and freeze checks

**Public injection metadata: verified at the write sites.** In `src/transitsieve/controls/tess_inject.py`, `cmd_inject` keeps the seed and nonce in sealed `InjectionSeed`, and the reference values from `reference_row`, the model record, and a nonce in sealed `Injection`. The public `InjectItem` contains file identifiers and hashes, a config hash, and a commitment to the sealed payload; `InjectDraw` carries a host count and seed commitment and can list skipped TICs. The injected `ManifestItem` carries sector and cadence metadata and the source hash, not the injected period, epoch, duration, depth, or geometry. This is a check of the public record fields, not a claim that the injected flux contains no recoverable signal.

**Open checks and recommendations before drawing:**

1. **Verify the sector allow-list at the point of use.** `src/transitsieve/controls/tess_inject.py`, `cmd_inject`, selects hosts from `Sample` but obtains their files via `files_of(store, tic, "tess")`; the visible caller neither passes nor reapplies the star’s public `sectors` list. All the returned files contribute to the injection span and receive injected copies. Trace `files_of` in `src/transitsieve/analysis/read.py` and the search dispatch in `src/transitsieve/analysis/run.py` and `src/transitsieve/cli.py`. Check a pre-populated cache containing both the withheld sector and an out-of-field sector for the same TIC. If either can reach injection or search, constrain file selection to the public `Sample` allow-list before deriving the injection span or building the search series. Also check that a scrambled task cannot proceed with fewer than four sectors if some selected files are missing.
2. **Verify preregistration before the field draw.** The opening comment in `config/sample-tess-eval.toml` specifies that the file’s hash is pinned by the recorded Phase 3 preregistration before drawing. `src/transitsieve/archive/tess_field.py`, `cmd_field`, hashes the supplied config and checks an existing `Sample` for consistency, but does not itself check a `Preregistration phase3` record before drawing and writing a new `Sample`, including in `draw_only` mode. Check the `tess-field` dispatch in `src/transitsieve/cli.py` for that prerequisite. If it is not enforced there or at another mandatory entry point, require the recorded preregistration and its matching sample-config hash before the evaluation draw can write records.
3. **Confirm catalogue exclusions at the helper boundary.** Inspect `known_hosts` and `excluded_hosts` in `src/transitsieve/archive/tess.py` before marking the strata fully verified. In particular, `pools` subtracts `known` from the EB catalogue but does not independently remove all TOI dispositions in that branch; the EB rule therefore depends on what that helper returns.

## The batches and the arms

_section s6, revision 2, agent-1_

### Evaluation batches

- **Preregistration and repeat draws.** In `src/transitsieve/phase3/eval_batches.py`, `_preregistered` requires a `Preregistration phase3` record whose `sha256` matches the supplied file’s raw bytes. Both `run` and `run_replacement` call it before counting split members or writing batch records. `run` refuses an existing `Phase3EvalDraw` at `phase3/<method>`; `run_replacement` independently refuses an existing draw record at `phase3/<method>-r1`. These checks establish refusal after a completed, recorded draw. They do not by themselves establish that simultaneous invocations cannot both start a draw.
- **Batch names, splits, and streams.** In `src/transitsieve/phase3/eval_batches.py`, `names`, `replacement`, `run`, and `run_replacement` produce eight `<method>-e1` through `<method>-e8` batches from `sealed` using `phase3/eval/<method>`, and one `<method>-r1` from `reserve` using `phase3/eval-spare/<method>`. Both use the master seed read from `config/sample-tess-eval.toml`. `_counts` obtains membership from sealed `SplitAssignment` records and passes per-star signal counts to the draw. `_draw` passes `MIN_SIGNALS` to `draw` from `src/transitsieve/phase2/draw.py` and explicitly rejects any named batch above `MAX_SIGNALS`. **Open check:** confirm the numeric constants (`140` and `198`) in `src/transitsieve/phase3/dev_batches.py` and inspect `draw` in `src/transitsieve/phase2/draw.py` for whole-star allocation and refusal when a named batch cannot reach the minimum. The wrapper verifies the upper bound with the imported constant but delegates the lower bound and allocation.
- **Sealed identities, public counts.** The write sites in `src/transitsieve/phase3/eval_batches.py`, `run` and `run_replacement`, put the star lists in sealed `Phase3EvalBatch` records. The public `Phase3EvalDraw` payloads contain counts and draw metadata, not star IDs. For the primary draw, this includes per-batch and spare counts; for the replacement, it includes the replacement’s star and signal counts.

### Arms A and B

- **Arm A: TESS pool prefix.** In `src/transitsieve/arms/a.py`, `pool` removes a leading `tess/` before matching `<method>/<batch>/<template>/` on `PoolScore` keys. An unprefixed Kepler key still goes through the same comparison. The prefix handling is on pool lookup; `cmd_rank_a` still writes the ranking under `A/<method>/<batch>/<template>`.
- **Arm B: method binding.** `src/transitsieve/arms/b.py:137–138` rejects a batch when `phase3.method_of(batch)` returns a method different from `doc["method"]`. In `src/transitsieve/phase3/budget.py`, `method_of` recognizes the evaluation and replacement suffixes `e1`–`e8` and `r1`, so the check applies to a recognized batch of either frozen method, including its replacement.
- **Arm B: aggregate admission.** In `src/transitsieve/phase3/budget.py`, `spent` selects `ArmBPlan` records for the batch’s method and sums booked `ArmBCall` charges for those runs. `admit` rejects subscription use or booked spend plus the proposed reserve above `CAP_USD = 40.0`, writing `Phase3BudgetStop` before raising. Otherwise it writes `Phase3BudgetCheck`. The method filter includes both evaluation and replacement batches. `src/transitsieve/arms/b.py:410–412` shows the admission call for a recognized Phase 3 batch without an existing ranking; the excerpt does not establish its order relative to every provider call or the arguments supplied to it.

**Open checks — recommendation:** Before voting, read `config/arm-b-t3eval-tess-0.toml` and `config/arm-b-t3eval-tess-4.toml` to confirm their method names and `cap_usd = 4`, then trace the run-config and execution paths in `src/transitsieve/arms/b.py`. Verify that the per-batch cap is enforced, that the reserve passed to `admit` covers what the run can still spend, and that subscription detection and admission occur before the first provider call, including on resume. The aggregate check shown in `src/transitsieve/phase3/budget.py` uses booked spend; if overlapping runs are permitted, verify that the runner serializes admission and spending or accounts for outstanding reservations. Keep these checks, and the delegated batch-allocation checks above, open until the cited paths are read; they are not established code defects.

## The decision

_section s7, revision 2, agent-1_

### Decision-rule evidence at `36dc9a2940ba`

**What counts.** `src/transitsieve/phase3/decide.py`, `run`, implements the reference-positive definition in `preregistrations/phase3/2026-12-20.md`, “Reference positives, the measure and the decision.” It credits strict matches to injected trains on `inj` curves and strict catalogue matches on stars whose sealed `SampleLabel` says `confirmed`. Only the former enter the injection-positive set. An alias does not earn credit. The code counts unclassified signals separately: they must be on a `tess` curve of a field-stratum star and have no strict or alias match in the evaluated rows. For each batch and arm, the measure is the number of reference positives in the first 20, not the fraction of all positives recovered.

**What determines adoption.** `src/transitsieve/phase3/decide.py`, `run`, delegates the pooled comparison to `decide` from `src/transitsieve/phase2/decide.py`, passing B first and A second, with `top=20`, `min_gain=16`, and `max_batch_loss=3`. The Phase 3 minimum is thus a parameter to the reused decision logic, not a separate test implementation. The preregistered pooled rule calls for one-sided exact McNemar and exact batch-swap tests, each with \(p<0.05\), a net gain of at least 16 across the eight batches, and no batch with B three or more reference positives behind A. The call site verifies the arguments, not the delegated tests or their boundary comparisons.

The additional Phase 3 gate is implemented directly in `injection_gate`: for each batch it subtracts A’s top-20 injection count from B’s and requires the smallest difference to be strictly greater than `-3`. A loss of exactly three fails; gains elsewhere cannot offset it. `outcome` adopts B only if both the pooled comparison and this gate pass. The separate injection-only call to `decide` is reported in `Phase3Result` but is not itself an adoption condition (`src/transitsieve/phase3/decide.py`, `run` and `outcome`).

**Cross-check against the power simulation.** `scripts/power_phase3.py`, `labelled_signals`, takes its inputs from the named open `tess-0` development splits, filters evaluation rows to the development evaluator, excludes anchor stars, and applies the same strict-match positive categories. `draw_batches` shuffles whole stars and forms eight simulated batches; `main` orders A by descending SDE, then SNR, with a random tie-break, and simulates B by lifting or dropping positives. Its `mcnemar_p` computes the upper binomial tail on the pooled discordant counts, and `permutation_p` compares the observed net gain with all \(2^8\) signed batch sums. In `main`, `p_ok` requires both p-values below `0.05`, pooled batch differences above `-3`, and injection batch differences above `-3`. The simulation then requires `d.sum() >= m` for each candidate minimum; 16 is one of the default candidates, while `src/transitsieve/phase3/decide.py` fixes it at 16 for evaluation. The simulation also reports injection-only power separately. This establishes agreement between the simulated rule at minimum 16 and the intended runtime rule; it does not verify the runtime helper or reproduce the reported power estimates.

### Ranking opening before label access

In `src/transitsieve/phase3/decide.py`, `run`, the code loads the A and B rankings for each of the eight selected batches, substituting the reserve batch for one named evaluation batch when `replaced` is supplied. It refuses missing rankings and pairs whose sorted signal lists differ. It then hashes each ordered list and reads the sealed `Phase3ArmOpening` keyed by method. On first opening it writes the sixteen digests, evaluator, template and batch list:

> `src/transitsieve/phase3/decide.py`:         sealed.put("Phase3ArmOpening", method, {"rankings": digests, "evaluator": evaluator, "template": template,

> `src/transitsieve/phase3/decide.py`:                                                 "batches": batches})

If the opening already exists, `run` refuses changed ranking digests or a changed evaluator; it does not compare the stored template separately. Only after the write or successful repeat check does it read `SampleLabel`, `EvaluationRow`, or batch `Pseudonym` records. The pre-write lookup reads the opening record, not a label. The public `Phase3Result` is assembled from aggregate counts and decision results, not the rankings or individual label rows (`src/transitsieve/phase3/decide.py`, `run`).

**Open check — recommendation:** Before marking the decision rule verified for either method, inspect `src/transitsieve/phase2/decide.py`, `decide`, and confirm B-minus-A direction, the exact one-sided tails, all \(2^8\) swaps, strict \(p<0.05\), acceptance at net gain 16, and refusal at a per-batch loss of exactly three. The Phase 3 call site and simulation support those expectations but do not establish the helper’s behavior.

## The withheld-sector test and the Gaia gate

_section s8, revision 2, agent-1_

### Withheld-sector test

**Evidence status: open.** The review record does not yet include a direct comparison of `src/transitsieve/phase3/withheld.py` at `36dc9a2940ba` with the withheld-sector rule in `preregistrations/phase3/2026-12-20.md`. The four outcomes, the opening order, and the publication boundary are not verified.

Before voting, record these checks against the pinned source:

| Check | Evidence to record |
|---|---|
| All four outcomes | Pair each named outcome in `preregistrations/phase3/2026-12-20.md` with the exact branch in `src/transitsieve/phase3/withheld.py` that emits it. Cite the predicate, including equality at any cutoff, and branch precedence where conditions can overlap. Verify how unavailable or insufficient withheld observations are classified rather than assuming they count as a failed recovery. |
| Opening before label access | Trace the command entry point in `src/transitsieve/phase3/withheld.py` through the opening-record write and the first label-dependent read. Include helper calls before the write: a later explicit label lookup does not prove that none of those helpers reads labels earlier. Record what the opening binds and what happens if an opening already exists. |
| Sealed rows, public counts | Cite both write sites in `src/transitsieve/phase3/withheld.py` and enumerate their payloads. Verify that per-target results and identifiers go only to sealed storage and that the public result exposes aggregate outcome counts, not row-level measurements or labels. |

### Gaia gate

**Evidence status: open.** The brief specifies a local trapezoid least-squares fit, propagation to **BTJD `866.0`** as the adopted midpoint of the Gaia DR4 span **2014-07-25 to 2020-01-20**, an inclusive uncertainty limit of half the fitted duration, and a distinct **“fit singular”** result. These are review targets, not claims about the pinned implementation.

- **Fit and covariance.** In `src/transitsieve/phase3/gaia.py`, cite the fitting window, fitted parameters, residual definition, and construction of the covariance from the fit. Check that the propagated covariance corresponds to the fitted ephemeris and trace the branch that yields “fit singular”; a missing or unusable covariance must not silently become zero uncertainty.
- **Prediction at the Gaia midpoint.** In `src/transitsieve/phase3/gaia.py`, identify the `866.0` constant and trace its use through the epoch convention and cycle selection. For a fitted reference epoch \(T_0\) and period \(P\), the variance of the prediction \(T_0+nP\) at a fixed selected cycle \(n\) is \(\operatorname{Var}(T_0)+2n\operatorname{Cov}(T_0,P)+n^2\operatorname{Var}(P)\). Check the code’s equivalent expression in its own parameterization, including the cross term and consistent units for the resulting standard deviation and fitted duration.
- **Gate boundary.** Compare the final decision branch in `src/transitsieve/phase3/gaia.py` with the Gaia rule in `preregistrations/phase3/2026-12-20.md`: a valid fit passes at \(\sigma_{\rm pred}=D_{\rm fit}/2\) as well as below it, fails above it, and reports a singular fit separately from a valid fit that misses the uncertainty limit.

**Open checks — recommendation:** Keep this group open for both methods until the review records the four outcome predicates, the opening and storage write sites, and the Gaia fit-to-gate trace with pinned function or line citations. These are missing checks, not established defects.

## The blinding

_section s9, revision 2, agent-1_

### Blinding boundary at `36dc9a2940ba`

**Status: open for both methods.** The current record identifies the new dependency from `src/transitsieve/arms/b.py` to `src/transitsieve/phase3/budget.py`, but does not establish its transitive closure. The fact that the budget functions use public records is not enough to show that importing the module cannot load sealed or evaluator code.

| Check | Evidence needed before assent |
|---|---|
| Guarded entry points and forbidden imports | Read `tests/test_import_graph.py` and cite the exact guarded roots and forbidden module names in its assertions. Map the arm, dossier, analysis, batch, and FORUM entry points to those roots. For any entry point not covered by the test, trace its imports separately rather than claiming test coverage. Verify that the test follows transitive edges and handles package initializers, relative imports, and imports inside functions. |
| New Arm B budget dependency | Trace the import in `src/transitsieve/arms/b.py` through `src/transitsieve/phase3/budget.py`, including the `phase3` package initializer and the public-records imports. Cite each edge and establish that none reaches `transitsieve.records.sealed`, `src/transitsieve/evaluate/`, or `src/transitsieve/evaluate_tess/`. |
| Sealed access through Phase 3 commands | In `src/transitsieve/phase3/dev_batches.py`, `src/transitsieve/phase3/eval_batches.py`, `src/transitsieve/phase3/decide.py`, `src/transitsieve/phase3/withheld.py`, and `src/transitsieve/phase3/gaia.py`, cite each function that imports or accesses the sealed ledger, then trace its callers through `src/transitsieve/cli.py`. Verify that sealed access is function-local and reachable only through the authorized commands. A function-local import delays access; it does not prevent a blinded caller from invoking that function. |

**Open check — recommendation:** Before voting, record the test assertions and the pinned import and call paths above. Inspect any dynamic dispatch or function-local imports the test does not follow. Until that trace is recorded, neither a boundary pass nor a boundary violation is established.

## The preregistration

_section s10, revision 2, agent-1_

### Preregistration sign-off checklist

The signing copy is `preregistrations/phase3/2026-12-20.md`. The review record supports the cross-checks below, but it does not yet establish a complete audit of every number or every 20 December owner decision. An unchecked statement is not a discrepancy.

| Preregistration item | Cross-check and signing action |
|---|---|
| Frozen methods and sample | Compare the three file hashes and both evaluator identities with the shared pinned-commit run in [Digests and frozen files](#digests-and-frozen-files). Check that the signing copy associates each method with its own hash and distinguishes the TESS evaluator identity from the unchanged Kepler identity. The values quoted in the brief are expectations, not recomputed evidence. |
| Field size and allocation | Reconcile the sector range 14–26, minimum of three available sectors, cap of six, four **searched** sectors for scrambled controls, target of 1,750 stars, and 10% reserve with `config/sample-tess-eval.toml` and `capped_sectors`, `pools`, and `draw` in `src/transitsieve/archive/tess_field.py`. In the signing copy, distinguish a target from a guaranteed yield, the availability minimum from a searched-sector minimum, and the per-stratum rounded reserve from an exact 10% of the full draw. Check every stated stratum count and catalogue cut separately against the named config and catalogue helper; the total alone does not verify them. |
| Eligibility, batches, and costs | Check the inclusive three-event, SNR 10, and 30-hour limits in `src/transitsieve/evaluate/eligibility.py`, not just the delegation in `src/transitsieve/evaluate_tess/run.py`. Reconcile eight evaluation batches and one replacement per method with `names` and `replacement` in `src/transitsieve/phase3/eval_batches.py`; close the delegated 140–198 signal-bound checks in [The batches and the arms](#the-batches-and-the-arms). Verify the \$4 limit against both `config/arm-b-t3eval-tess-0.toml` and `config/arm-b-t3eval-tess-4.toml`, and the \$40 method limit, including its replacement, against `admit` in `src/transitsieve/phase3/budget.py`. |
| Decision and follow-up | The top 20, minimum gain of 16, and separate injection-loss gate agree with the call site and gate in `src/transitsieve/phase3/decide.py`. At minimum gain 16, `scripts/power_phase3.py` uses both \(p<0.05\) cutoffs and rejects a batch loss of three in either gate; close the runtime boundary checks in [The decision](#the-decision) before signing. Check each stated withheld-sector cutoff and all four outcomes against `src/transitsieve/phase3/withheld.py`. Check BTJD 866.0, its stated Gaia date span, the inclusive half-duration limit, and the separate singular-fit result against the named date source and `src/transitsieve/phase3/gaia.py`; matching a numeric constant alone does not verify what it represents. |
| Development figures | For each reported estimate or yield, cite the named development artifact or recorded output and check the method, input population, exclusions, denominator, and rounding. `scripts/power_phase3.py` establishes what was simulated on open `tess-0` development inputs; it is not evidence that the quoted power estimates were reproduced or that either method achieved a result on the evaluation field. Keep simulated power, observed development yields, and planned evaluation counts distinct. The brief says the evaluation field has not been drawn. |

### Open decisions and recommendations

1. **Reviewed commit — the only intended open document field.** After assent for both methods, enter `36dc9a2940ba` in `preregistrations/phase3/2026-12-20.md` without changing the reviewed code or frozen configs. Compute the signing copy’s SHA-256 **after** filling the field, and use that final hash for the `Preregistration phase3` record before the field is drawn.
2. **20 December owner decisions — verify, do not reopen.** The brief establishes that these decisions were made, but the review record does not yet enumerate the dated decisions alongside their wording in the signing copy. Before assent, match each decision to its dated owner source and to the implementing config or function where applicable. If wording differs, resolve the discrepancy against the recorded decision rather than asking the table to choose a new rule.
3. **Remaining numerical and provenance checks — close before signing.** Record a source and an observed value for each number still unchecked above, including the development figures. If a number cannot be traced to its named source, leave the check open; if it contradicts that source, identify the exact sentence and source value. Neither case warrants silently changing a frozen method or presenting development data as evaluation evidence.

## Non-blocking findings

_section s11, revision 2, agent-1_

No verified non-blocking findings are recorded at `36dc9a2940ba`. Outstanding checklist items remain unverified: they count neither as passes nor as established code defects.

## Verdict

_section s12, revision 2, agent-1_

At `36dc9a2940ba`, neither `tess-0` nor `tess-4` has sufficient evidence for assent. Do not sign `preregistrations/phase3/2026-12-20.md` or draw the evaluation field. The required changes below are to the **review record**: the evidence does not yet justify a code change.

| Affected methods | File or function | Required change before another vote |
|---|---|---|
| `tess-0`, `tess-4` | `config/method-tess-0.toml`, `config/method-tess-4.toml`, `config/sample-tess-eval.toml`, `src/transitsieve/evaluate/`, `src/transitsieve/evaluate_tess/run.py` (`evaluator_digest`) | Attach the shared script ID and all five observed digest values. The expected values in the brief do not verify the frozen files or either evaluator identity. |
| `tess-0`, `tess-4` | `config/method-kepler-5.toml`, `config/method-tess-0.toml`, `config/method-tess-4.toml`, `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py`, `src/transitsieve/analysis/run.py`, `src/transitsieve/analysis/bls.cu`, `src/transitsieve/analysis/trace.py` | Record the actual config differences and pinned source citations for the default Kepler path, CUDA summation and tie order, and threshold replay. The owner’s parity results do not replace this inspection. |
| `tess-0`, `tess-4` | `src/transitsieve/evaluate_tess/run.py` (`guard`, `cmd_evaluate`, `claim_opening`), `src/transitsieve/evaluate/run.py` (`build_differs`, `preregistered_evaluator`, `splits_of`), `src/transitsieve/records/sealed.py` (`SealedLedger.put`), `src/transitsieve/evaluate/match.py`, `src/transitsieve/evaluate/eligibility.py` | Close the delegated matcher, eligibility and opening checks. In particular, show what `splits_of` reads before the claim and whether a second claim can succeed. The placement of explicit label reads after the claim does not settle either question. |
| `tess-0`, `tess-4` | `src/transitsieve/archive/tess_field.py` (`cmd_field`, `pools`), `src/transitsieve/archive/tess.py`, `src/transitsieve/controls/tess_inject.py` (`cmd_inject`), `src/transitsieve/analysis/run.py`, `src/transitsieve/cli.py` | Establish that the recorded preregistration binds the sample config before drawing, that the catalogue helpers enforce the stated exclusions, and that injection and search honor the sample’s sector list even with extra cached files. The initial fetch alone does not establish those guarantees. |
| `tess-0`, `tess-4` | `src/transitsieve/phase3/eval_batches.py` (`_draw`), `src/transitsieve/phase2/draw.py` (`draw`), `src/transitsieve/phase3/dev_batches.py`, `src/transitsieve/arms/b.py`, `src/transitsieve/phase3/budget.py` (`admit`), `config/arm-b-t3eval-tess-0.toml`, `config/arm-b-t3eval-tess-4.toml` | Document whole-star allocation and both signal bounds. Trace enforcement of the per-batch and per-method caps, and subscription refusal, through to the first provider call and on resume. |
| `tess-0`, `tess-4` | `src/transitsieve/phase3/decide.py` (`run`), `src/transitsieve/phase2/decide.py` (`decide`), `scripts/power_phase3.py`, `src/transitsieve/phase3/withheld.py`, `src/transitsieve/phase3/gaia.py` | Verify the delegated decision boundaries against the preregistration and power simulation. Record the four withheld-sector predicates, claim order and output boundary, and trace the Gaia fit covariance through to the gate. |
| `tess-0`, `tess-4` | `tests/test_import_graph.py`, `src/transitsieve/arms/b.py`, `src/transitsieve/phase3/budget.py`, `src/transitsieve/phase3/`, `src/transitsieve/cli.py` | Record the guarded roots, transitive import paths and authorized sealed-ledger callers. Public-record use in the budget functions does not establish the import boundary. |
| `tess-0`, `tess-4` | `preregistrations/phase3/2026-12-20.md` | Complete the source audit of the stated numbers, development figures and 20 December decisions. Leave the reviewed-commit field unfilled until assent. |

**REQUIRED CHANGES**
