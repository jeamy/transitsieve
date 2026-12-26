# Phase 5 readiness plan

> **Superseded, kept as background.** The plan in force is [phase5-plan-simplified-2026-12-26.md](phase5-plan-simplified-2026-12-26.md).
> Accepted by the owner on 26 December 2026.

26 December 2026. **Preparation may proceed. The open draw and sealed evaluation are both on hold.**

This review covers commits `ab7c254` through `54acc81`. The [Phase 5 design](phase5-plan-2026-12-24.md)
defines the scientific endpoints. This plan specifies the evidence required before each draw. Steps 1–4 cover
preparation without ranking calls or sampling. Step 5 sizes the open comparison before any draw. Step 6 requires a
signed open protocol before sampling. Step 9 requires a separate preregistration before the sealed draw. No spending
or sampling is authorised by this draft.

## Findings

| # | Finding | Evidence | Planned steps |
|---|---|---|---|
| F1 | The 99% chance of meeting the 5C minima is unsupported. The candidate and null rates per stratum in `scripts/phase5_feasibility.py` were set by hand; only the strata's shares were measured. | `STRATA` in the script | 2, 8 |
| F2 | Nulls are modelled wrongly: in Phase 4 they are matched signals on injected curves; the simulator gives injected stars a null rate of 0 and omits the 10% reserve stratum. | `phase4/run.py`, `phase5_feasibility.py` | 8 |
| F3 | The target of 40 judged candidates says little about new signals: 13 of 14 tess-4 candidates were confirmed planets, and the one uncatalogued signal got no judgment. | Phase 4 result | 4, 8 |
| F4 | 625/934 counts all threshold signals over all threshold stars without applying batch eligibility or removing leftovers. It does not replace Phase 3's 0.534 batched signals per star (840/1,574). | open records | 8 |
| F5 | `A+` was chosen and scored on the same eight batches, with tess-0 only, while tess-4 is the primary method. | `t3dev-1` to `t3dev-8` | 6, 7 |
| F6 | The archived grid reaches 126 positives (B 147). A wider search reportedly reached 133 (gain 14, McNemar p = 0.125). | wider grid and discordant counts unverified | 6, 7 |
| F7 | The audit reports catalogue yields of 9 for B, 6 for provisional `A+` and 10 for the wider grid winner. | component counts require reproduction | 7, 9 |
| F8 | The new `PoolScore` fields change the digest of existing keys: rendering an old dossier set again ends in a `DigestConflict`. | `RecordStore.put` | 1 |
| F9 | On old records without diagnostics `A+` silently returns arm A's order. It has no command and no tests, and does not read its configuration file. | `arms/a_plus.py` | 1 |
| F10 | The cost of 179 USD covers one method. A full tess-0 run at equal batch count and price would double it. | Phase 3 costs | 8 |
| F11 | The earlier design treated batch losses as both descriptive and binding. | feasibility section; "Practical decision" | 2, 9 |
| F12 | The Gaia corrections and the centroid correction of the withheld test are described but not implemented. | `phase4/judge.py`, `phase3/withheld.py` | 3 |
| F13 | It is unknown whether enough unused confirmed hosts, TOIs and eclipsing binaries exist, and whether the provider offers a fixed model snapshot. | not checked | 4 |
| F14 | The open comparison lacked a decision rule fixed before seeing outcomes. | original sequence | 5, 6 |
| F15 | Twelve batches may leave natural-signal yield unresolved. | sparse catalogue counts in F7 | 5, 7 |
| F16 | The original sizing step came after the open comparison. | original sequence | 5, 8 |
| F17 | Meeting the 5C count minima does not ensure the false-support criterion passes. | design, sample size and precision | 8 |
| F18 | The open draw needs its own signature and an isolated prior-star exclusion process; several scripts read `SealedLedger` directly and filter in memory. | `scripts/*.py` | 4, 6, 9 |
| F19 | Change detection alone cannot pin a provider model, and FORUM drops the executed model ID (`Reply.model_id = ""`) while warning rather than refusing subscription sign-ins outside Phase 2. | `arms/forum_model.py`, `arms/b.py` | 4, 9 |
| F20 | Direct enumeration requires 2^B swaps for B batches. | [permutation_p](../src/transitsieve/phase2/decide.py) | 5 |
| F21 | `tess-4` has no `dev-pilot` records (`t3dev-1` to `t3dev-5`), so freezing `A+` on stored `t3dev-1` to `t3dev-8` tunes on `tess-0` instead of `tess-4`; `A+`'s binary `_bad` bucket also ranks severe binaries above mildly crowded transits (`crowdsap` just below threshold) when fewer than 20 clean signals exist. | `phase5-open-rates-2026-12-26.json`, `t3dev-6` | 1, 6 |
| F22 | Signal-filled batches (140–198) vary the searched-star denominator in 5B inversely with signal rate, whereas fixed-star batches can exceed FORUM's 198-dossier ceiling (`arms/b.py` subsamples while `A` and `A+` rank the full pool, failing `decide`); sparse 5B outcomes also produce many zero-difference batches ($d_i = 0$) that shrink the sign-flip support $2^{B_{\neq 0}}$. | `arms/b.py`, `phase2/decide.py` | 1, 5, 8 |
| F23 | Requiring at least two timed in-transit Gaia visits drops single-visit outlier hits (1 of 2 `tess-4` null supports in Phase 4) and helps pass the `<10%` false-support gate, but moves single-visit judged stars to `no usable coverage`, reducing Gaia coverage below Phase 4's `4/14` and `33/143`. | [Phase 4 result](../results/phase4-sealed-gaia-dr4.md) | 3, 6, 8 |
| F24 | The analytical variance of the out-of-transit median baseline in `judge.py` lacks an explicit small-sample formula, and dropping `phase3/gaia.py`'s `BTJD 866.0` gate without an interval-minimum pre-gate (`BTJD −137` to `1868`, fixing the design's `−36` typo) would fetch Gaia photometry for untimed ephemerides. | `phase4/judge.py`, `phase3/gaia.py` | 3 |
| F25 | `forum_worst_usd` books worst-case tokens (`max_tokens * 5`) well above ~1.67 USD/batch, and a pre-sizing single 50 USD cap leaves too little margin once open batch counts, optional natural/`tess-0` samples, rehearsal and multi-round FORUM reviews are priced. | `arms/forum_model.py` | 4, 5, 9 |

The [archived grid](../results/phase5-a-plus-open-2026-12-26.json) ties at 126 for sigma thresholds 3 and 4
with crowding threshold 0.8. Both searches used the same eight tess-0 batches. If the wider audit counts hold,
B gains 15 injection matches and loses one catalogue match against that winner. This motivates an independent
comparison. It cannot establish performance on natural signals. McNemar is diagnostic only.

## Steps

### 1. Repair `A+` and pool parity (F8, F9, F21, F22)

- Restore the original `PoolScore` payload (`pid`, `method`, `sde`, `snr`). Write the blinded diagnostics
  (`odd_even_sigma`, `secondary_sigma`, `centroid_sigma`, `crowdsap`, `flfrcsap`) to a dedicated public
  `PoolDiagnostics` record under the same `<prefix><method>/<batch>/<template>/<pid>` key.
- `A+` stops with an error if `PoolDiagnostics` is missing. A single diagnostic that could not be measured follows a
  configured rule and is counted in the output.
- Read the rule family (supporting tiered penalties so mild field crowding does not tie with strong odd/even,
  secondary or centroid vetoes) and thresholds from the configuration file, put its digest into the ranking and add a
  `rank-a-plus` command.
- Enforce identical candidate pools across `A`, `A+` and `B`: enforce FORUM's 198-dossier ceiling (`POOL_MAX`) in the
  batch draw itself rather than allowing `arms/b.py` to subsample alone, and fail closed if any batch exceeds 198
  dossiers or if arm pool sets differ.
- **Done when** tests cover the order, tiered/binary rules, ties, missing records, unmeasured diagnostics, pool-size
  parity and the unchanged `PoolScore` digest, `A+` stays unable to read the sealed ledger, and the full suite passes.

### 2. Correct the record (F1, F11)

- The [design](phase5-plan-2026-12-24.md#initial-feasibility-run-not-a-power-claim) lists the superseded
  simulations and withdraws their launch estimates. Preserve the original outputs and hashes.
- Record the provisional status of the historical `config/phase5-a-plus.toml` in the release inventory.
  Preserve the original file for replay. Version the new rule separately.
- **Done when** every planning estimate has a denominator, source and status, and both plans agree on how
  batch losses enter the decision.

### 3. Implement the measurement corrections (F12, F23, F24)

- Gaia: normalise visit errors by the star's median flux across positive finite visits; propagate the asymptotic
  heteroscedastic median-baseline variance $\sigma_{\text{base}}^2 = \frac{\pi N_{\text{out}}}{2 (\sum_{j \in \text{out}} 1/\sigma_j)^2}$
  (with scaled relative errors $\sigma_j = \text{scale} \cdot \text{err}_j / \text{level}$) in quadrature as
  `depth_err` $= \sqrt{1/\sum_{i \in \text{in}} w_i + \sigma_{\text{base}}^2}$ and verify unit-normal behaviour on
  synthetic Gaussian nulls; record dimming significance, depth consistency (accounting for `CROWDSAP`/dilution) and
  neighbour/blend status (including DR4 epoch photometry of bright neighbours where available) as orthogonal dimensions;
  require at least two timed in-transit visits for main judgments while tallying single-visit cases separately; mask
  sibling detected signals in `refine_signal`; replace `phase3/gaia.py`'s midpoint gate (`BTJD 866.0`) with the
  necessary interval-minimum pre-gate $\min_{t \in [-137,\, 1868]} \sigma_{\text{pred}}(\text{fit}, t) \le 0.5 D$ before
  archive queries and enforce exact per-visit timing in `judge.py`; match `gaia_exoplanet_candidates`,
  `vari_planetary_transit` and `vari_eclipsing_binary` by period and epoch alongside star-only matches.
- Withheld test: route dips whose centroid significance cannot be measured (`centroid_sigma is None`) strictly to
  `centroid unavailable` (unless a validated intra-event cadence-scatter error bar is frozen on open data), never
  silently to `reproduced on target`.
- Keep the Phase 3 and Phase 4 code paths reproducible: the corrections live under a new version.
- **Done when** each correction has a fixture that fails under the old rule, Gaussian null simulations confirm the
  analytical `depth_err` formula, and the open Phase 4 development cases have been judged again with old and new counts
  (including $\ge 2$-visit coverage loss and false-support reduction) side by side.

### 4. Count available stars and check the provider and FORUM bridge (F3, F13, F18, F19, F25)

- Use an existing signed exclusion manifest or have an authorised evaluator build it in isolation. Cover all
  Phase 1–4 development, threshold, fixture, reserve and evaluation stars. Resolve KIC/TIC aliases via versioned
  Gaia matches and propagated positions. Quarantine ambiguous overlaps. Keep identities inside the sampler.
  Release counts and a digest only. If isolation cannot be guaranteed, stop before sampling.
- Extend static and runtime isolation tests so development, sizing and grid scripts (including
  [the grid script](../scripts/a_plus_dev_yield_tess.py), [the rate scan](../scripts/phase5_open_rates.py) and
  [the depth-error script](../scripts/phase4-depth-error-sim.py)) cannot enumerate sealed evaluation or reserve rows,
  including through helpers that filter after reading. Supply only an authorised open export to development.
- Count eligible stars by sector, baseline, brightness and stratum after withholding the validation sector.
  Estimate Gaia coverage (both $\ge 1$ and $\ge 2$ timed in-transit visits) from the scanning law without requesting
  photometry.
- Verify an immutable provider model snapshot ID, list price and metered API-key credentials, **and** verify/extend
  `arms/forum_model.py` (`forum_model_info` and `forum_model_result`) so FORUM accepts the pinned snapshot ID, returns
  the provider-reported executed `model_id` in `Reply` (replacing the current empty string and aborting on mismatch or
  deprecation), reconciles `forum_worst_usd` worst-case call reservations to actual `costUsd` upon completion, and
  refuses subscription sign-ins (`access["subscription"]`) fail-closed in Phase 5 budget checks. Without an immutable
  snapshot and executed-ID passthrough, pause the confirmatory path; a floating-model study requires a separate
  exploratory design.
- **Done when** the inventory identifies limiting strata, exclusion and isolation tests pass, and the provider and
  FORUM passthrough/billing guards are verified and documented.

### 5. Size the open comparison and specify its decision rule (F14–F16, F20, F22, F25)

Specify the minimum worthwhile gain per batch, the planning alternative, one-sided alpha, power target, interval
method and separate natural-signal precision goal before the open draw. Simulate the complete rule, including ties,
sparse outcomes, sector effects and failed batches. Check null calibration. Keep the open B versus `A+` decision
separate from the sealed 5A hierarchy.

Resolve the 5B batching and tie rules explicitly before drawing: fix whether batches are bounded by signal count
(140–198, reporting both per-batch and per-1,000-searched-star rates because star counts per batch vary inversely with
signal rate) or by star count (sized safely below 198 with a deterministic pre-ranking overflow rule that preserves
identical pools across `A`, `A+` and `B`), and specify how frequent zero-difference batches ($d_i = 0$, which halve the
sign-flip support $2^{B_{\neq 0}}$ per tie) are handled—either framing 5B around paired cluster-bootstrap intervals or
requiring a minimum count of non-zero discordant batches for hypothesis testing.

For orientation only, a one-sided normal approximation at alpha 0.05, 90% power and assumed paired SD 2 gives
`ceil(((1.645 + 1.282) × 2 / gain)^2)` batches against zero. Gains of 1.75 and 1 require about 12 and 35
batches respectively. Because this continuous formula ignores discrete sign-flip granularity, zero-difference ties,
practical gain gates and spread uncertainty, set the actual open batch count and separate budget caps (open ranking
calls vs. rehearsal and FORUM review) from the discrete simulations rather than fixing 12 batches in advance. Catalogue
recovery and reproduced uncatalogued stars answer different questions.

For integer paired top-20 differences, start with one count at sum zero. For each difference d, send each
count at s to both s+d and s−d, adding both contributions even for zero. Divide the count at or above the observed
sum by 2^B. Use arbitrary-precision counts. Compare against exhaustive swaps on small fixtures including zeros,
ties and negative sums, then test 40 and 107 batches. Forty batches already imply 1,099,511,627,776 direct swaps.

**Done when** the convolution test is verified, simulated operating characteristics (including 5B tie inflation) and
cost ranges are archived, and the owner has selected the numerical thresholds, batching unit, separate spend caps and
action for each outcome.

### 6. Freeze the comparator, sign and draw open samples (F5, F6, F14, F18, F21, F23)

1. Run the frozen `tess-4` search and measurement on the already-open `dev-pilot` stars (`t3dev-1` to `t3dev-5`)
   alongside `dev-threshold` (`t3dev-6` to `t3dev-8`). Archive the historical `tess-0` wider grid, code revision,
   per-batch component counts and discordant pairs, or withdraw unverifiable figures in F6–F7. Specify the `A+` rule
   family (evaluating tiered penalties versus a single binary `_bad` bucket), objective and deterministic tie break, and
   select `A+` on open `tess-4` `t3dev-1` through `t3dev-8` only. Freeze the winning configuration, code and historical
   ranking digests.
2. Sign and hash the open protocol **before drawing**. Include step 5's sizing and decision rules, sector and catalogue
   choices, sampling frames, batching unit, allocation and reserve rules, pinned model snapshot ID and FORUM executed-ID
   verification, prompt versions, repeat batches, retry policy and separate spend caps for open model calls versus
   rehearsal/review. Define disjoint open splits for Gaia calibration, a one-time calibration check and an independent
   `tess-4` ranking comparison. Separate any natural sample from the enriched benchmark.
3. Allocate by physical star. Keep all variants, sectors and signals together. Check disjointness inside the
   evaluator, update the exclusion digest with all open stars and reserves, and recompute remaining stock.
4. Fit residual Gaia error calibration (after analytical baseline-error propagation) on open development nulls under
   the $\ge 2$-visit rule only. Freeze it and check once on the held-out calibration-check split, recording both the
   empirical $\ge 2$-visit coverage and $\ge 2$-visit false-support rate as mandatory inputs to step 8. A failed check
   requires a new version and fresh check data.

### 7. Compare once on independent open data (F5–F7, F14, F15)

Run A, `A+` and B on identical pools with 20 slots each. Report paired gains and intervals by batch, injection
and catalogue status. Report the natural endpoint separately (both per batch and per 1,000 searched stars). Use the
first valid ranking under the signed retry rule. Repeat B on two preselected batches for top-20 overlap and yield
variability only. Never select the better run.

Apply the following proposed decisions in order, with thresholds signed in step 6.

| Open result | Action |
|---|---|
| Invalid comparison or inadequate precision for the overall decision | Report inconclusive and pause. Any new comparison needs a new protocol and fresh data. |
| Adequate comparison fails the overall gain rule | Publish the result and stop this design. Report whether the interval excludes a worthwhile gain. |
| Overall gain passes, natural evidence is too sparse | Leave the natural claim undecided. Size a separate open comparison before pursuing it. |
| Overall gain passes, only injections meet the component rule | Limit any revised claim to injections and reassess its value before proceeding. |
| Overall and natural rules pass | Proceed to final sizing (step 8) for the supported endpoints. |

No retuning or outcome-driven extension. An inconclusive natural result cannot be classified as injection-only.

### 8. Recompute sealed sample sizes, power and cost (F1–F4, F10, F16, F17, F22, F23)

- Archive inputs with sources, denominators, seeds, uncertainty and adverse scenarios. Separate drawn, eligible,
  searched and batched stars from signals. Model the 10% reserve stratum, the 198-dossier batch ceiling, leftovers,
  incomplete batches, shared sectors, failures, retries, withholding and remaining stock. Propagate uncertainty in open
  gains and Gaia rates.
- **5A:** simulate the paired B versus A test followed, only on success, by B versus `A+`. Report null rejection,
  individual and joint power including the practical gain rule. Report batch losses descriptively under the proposal.
- **5B:** size the natural population under the frozen batching unit for the paired difference in distinct uncatalogued
  stars reproduced on target (per complete batch and per 1,000 searched stars). Account for missing centroids, coverage
  and zero-difference ($d_i = 0$) batch ties. State the target interval width and any discordant-batch floor.
- **5C:** derive the deduplicated tess-4 union of all three arms from 5A and 5B. Model identity, interval-minimum
  pre-gate, per-visit timing and the $\ge 2$ usable in-transit visit rule using the empirical $\ge 2$-visit coverage
  and false-support rates measured in step 6.4. Keep one eligible matched injection ephemeris per independent null star,
  selected without Gaia flux. Exclude unrelated signals on injected curves. Report aliases and single-visit cases
  separately. Simulate three distinct quantities:
  1. Joint probability of at least 40 judged natural candidate stars and 200 judged null stars (proposed ≥90%),
     accounting for the lower per-star judgment coverage induced by requiring $\ge 2$ in-transit visits.
  2. Probability that the upper two-sided 95% Clopper–Pearson limit for false support is below 10%. At 200 null stars,
     passing requires at most 11 supports: a hypothetical Phase 4 rate of 2/33 gives only **44.38%** probability,
     whereas a $\ge 2$-visit rate of $\le 3\%$ (after removing single-visit outlier hits) gives **~98%**. Propagate
     uncertainty around step 6.4's measured $\ge 2$-visit rate and either size well above 200 judged nulls or revise the
     threshold before signing if the calibrated rate exceeds ~3.5%.
  3. Precision for uncatalogued candidates alone. Known planets measure sensitivity and cannot fill this target.
- Price both methods at their signed coverage, including repeats, failures, external validation and review.
  Publish point estimates, worst-case reservation headroom and hard expenditure caps separately.

**Done when** each planned claim meets its signed power or precision target in simulation, the joint count
criterion is checked separately, and the full design fits the available stars and budget. Propose at least
90% power for confirmatory tests. Revise or drop unsupported claims before signing.

### 9. Rehearse, review and sign the sealed protocol (F7, F11, F18, F19, F25)

Rehearse the [full design checklist](phase5-plan-2026-12-24.md#deliverables-and-decisions-before-launch) on
open data, including interrupted runs, concurrent budget exhaustion with `forum_worst_usd` reconciliation, subscription
refusal, FORUM `model_id` snapshot mismatch abort, 198-dossier pool parity across `A`/`A+`/`B`, analytical Gaia
interval pre-gating, incomplete caches and changed opening digests. Obtain FORUM review of code and preregistration.
Resolve findings, record ASSENT and sign before the sealed draw. After drawing, recheck exclusions and lock the exact
manifest before evaluation. Commit rankings and ephemerides before external outcomes or label joins. Preserve the
two-stage disclosure rule for 5D.

## Launch criteria

### Before the open draw

- [ ] Steps 1–4 verified, historical estimates labelled, grid claims reproduced or withdrawn, FORUM `model_id` passthrough and subscription refusal tested
- [ ] Step 5 complete, 5B batching/tie rules, natural precision goal and all decision branches fixed
- [ ] `tess-4` `A+` comparator frozen on open `t3dev-1..8`, model snapshot, exclusion manifest, disjoint splits and separate open/review budgets locked in the signed open protocol (step 6)

### Before the sealed draw

- [ ] Open comparison (step 7) supports the intended scope under the signed rule
- [ ] Independent Gaia calibration check passed under $\ge 2$ visits, empirical coverage/false-support rates recorded and updated exclusion digest verified
- [ ] Step 8 complete: 5A hierarchy, 5B precision/ties, 5C joint counts under $\ge 2$-visit attrition, false-support power and uncatalogued precision assessed separately
- [ ] Remaining stock, method coverage, provider snapshot passthrough, abort rules and expenditure caps verified
- [ ] End-to-end rehearsal passed, FORUM ASSENT recorded and sealed preregistration signed (step 9)

## Order and cost

Run 1 and 2 first, then 3 and 4 in parallel, followed by **5 → 6 → 7 → 8 → 9**. Steps 1–4 require no ranking
calls. For orientation only, twelve batches cost roughly USD 20 for B plus USD 3 for repeats, while a single historical
FORUM review cost USD 8.95; however, step 5 may require more than twelve batches for `B` versus `A+`, and optional
natural/`tess-0` samples, end-to-end CLI rehearsals and multi-round FORUM reviews require separate headroom. Set
separate hard caps for (a) open ranking/repeat calls and (b) rehearsal and FORUM reviews after step 5's sizing rather
than relying on an unpriced single USD 50 pool. Reserve worst-case costs atomically before each paid call, reconcile
`forum_worst_usd` reservations to actual `costUsd` as calls complete, and stop fail-closed at the cap.

## Decisions for the owner

| Decision | Proposal | Deadline |
|---|---|---|
| Batch losses | Report without veto. Specify the minimum worthwhile paired gain and statistical rule. | Step 5 (open), before step 9 (sealed 5A) |
| `A+` comparator | Run `tess-4` on open `dev-pilot` (`t3dev-1..5`), test tiered vs. binary penalties and freeze on `tess-4` `t3dev-1..8`. | Step 6 |
| 5B batching and ties | Enforce 198-dossier pool parity in the draw; report per-batch and per-1,000-star rates and handle $d_i = 0$ ties via prespecified intervals or a discordant-batch floor. | Step 5 |
| tess-0 | Use a fixed subset of the same stars for robustness. Price the selected fraction. | Before sizing the respective run (steps 5 and 8) |
| Natural evidence | Set separate catalogue and uncatalogued precision goals and define inconclusive outcomes. | Step 5 |
| Failed open comparison | Publish the result and stop this design under the step 7 rule. | Before open draw (step 6) |
| Preparation budgets | Set separate hard caps for open ranking runs vs. CLI rehearsal and multi-round FORUM review after step 5 sizing, reconciling worst-case reservations on completion. | Before any paid work |
