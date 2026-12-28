## Scope and commit

This review audits the pre-freeze state of transitsieve Phase 5 (arm B against arm A+ on 30,000 new TESS stars) at pinned commit `1a13e6cfa789`, governed by the draft preregistration `preregistrations/phase5/2026-12-27.md` (which supersedes `docs/phase5-plan-simplified-2026-12-26.md` where they differ; `preregistrations/phase5/2026-12-27.md`:3–5). No star has been drawn; after this review's assent, the preregistration is signed and the run executes once (`preregistrations/phase5/2026-12-27.md`:3–4). All Python modules referenced in the review live under `src/transitsieve/`.

### In scope

The review covers the six areas required before freeze:
1. [The sample](#the-sample): the 30,000-star pool, TESS and Kepler exclusions, uniform draw, injection-host selection, withheld sector, and public-versus-sealed boundary.
2. [The arms](#the-arms): A+ blinding, missing-diagnostic handling, rule-selection fairness, and Arm B's Phase 5 cap and batch-range configuration.
3. [The evaluation](#the-evaluation): batching and the fewer-than-50 rule, ranking-freeze gating before any label read, the replacement guard and claim, true-signal definition, exact test, confidence interval, and the four conclusions.
4. [The faster reading and the withheld sector](#the-faster-reading-and-the-withheld-sector): `files_of` and per-process caches (ensuring no star receives another star's files, radius, mass, or a stale record) and the Phase 5 withheld-sector path.
5. [The preregistration](#the-preregistration): independent verification of every number, SHA-256 digest, and command against the pinned code and result files, sample-size and power-table checks against Phase 3 rates, saturation risk, and open decisions.

### Out of scope and fixed policies

- **Phase 3-reviewed components:** The search, the evaluator's matching, arm B's prompt, and the injections were reviewed in Phase 3 (`reviews/2026-12-21-phase3/`) and are excluded from this review, except where Phase 5 changes how they are reached or configured.
- **Non-negotiable design policies:** Four policies are fixed and not up for a vote: (1) one primary test, (2) no enrichment by catalogue, (3) no fixed model version, and (4) the spending cap. We do not re-litigate these choices, though any defect in their implementation or any unaddressed consequence that threatens the primary result is recorded as a finding.

### Verdict rule

Because the Phase 5 run cannot be repeated once stars are drawn, any unverified claim or unresolved decision that could change the primary result is treated as a freeze blocker (**REQUIRED CHANGES**), with its file, consequence, and recommended resolution stated explicitly. Observations that cannot affect blinding, reproducibility, or the primary test outcome are separated into [Non-blocking findings](#non-blocking-findings), and the single final decision for commit `1a13e6cfa789` is given in [Verdict](#verdict).

## The sample

### Audit boundary

The sample is configured for 30,000 distinct TESS stars, with a minimum of three sectors in either sectors 1–13 or sectors 14–26 and a cap of six sectors per star. `pool_of` processes those windows in configuration order and keeps the first qualifying entry for each TIC. A star qualifying in both windows therefore uses year 1, not a combination of the two windows. The call site establishes the cap but not which six sectors survive it: the implementation of `capped_sectors` in `src/transitsieve/archive/tess_field.py` is not present in the review evidence available here. Verify its ordering before treating “last” as the latest sector. (`config/sample-tess-phase5.toml`:9–14; `src/transitsieve/archive/tess_natural.py`:32–39, 196)

### Exclusions and uniform draw

`select` takes the TICs in `payload["stars"]` from each configured exclusion sample and stops if it finds another recorded `Sample` that is neither excluded nor the current sample. This protects against omitting a recorded sample from the configuration. It does not show that Phase 3 reserves appear in the public star lists being read, despite the configuration’s “reserves included” comment. (`src/transitsieve/archive/tess_natural.py`:91–99; `config/sample-tess-phase5.toml`:4)

The KIC file is checked against its configured digest before use. The crossmatch excludes a TIC only if its TIC row supplies a KIC found in that file. A missing TIC row is counted, not excluded; a missing KIC value also does not produce a match. The digest establishes file identity, not that the file contains the complete Phase 1 and pilot exclusion set. (`src/transitsieve/archive/tess_natural.py`:80–84, 110, 120–122; `config/sample-tess-phase5.toml`:17–18)

The draw selects indices uniformly without replacement from the sorted eligible pool using the configured seed and the `phase5/draw` stream. Uniformity is conditional on that pool: TIC rows retrieved at run time feed the exclusion logic. A later selection that differs from the recorded draw is refused; this does not establish that the inputs to the first draw are the intended ones. Preserve the pool-building inputs and eligible TIC list used for that draw so that the selection can be checked without drawing again. (`src/transitsieve/archive/tess_natural.py`:52–64, 110, 159–178; `config/sample-tess-phase5.toml`:7)

### Injection hosts

The separate `phase5/inject` stream selects 2,100 hosts—`round(30,000 × 0.07)`—uniformly from the drawn stars that meet the host eligibility predicate, not from all 30,000 stars. The predicate combines an explicit exclusion set with `host_ok(row)`. The module describes the intended host restrictions, but the call site alone does not establish which catalogue classes the exclusion set covers or whether `host_ok` performs any catalogue veto. Trace both before assigning those checks to either one. Report injection recall for the eligible host population, not as recall for all drawn TESS stars. (`src/transitsieve/archive/tess_natural.py`:7–8, 52–64, 118; `config/sample-tess-phase5.toml`:13–14)

### Withholding and the public record

The natural fetch requests `s.sectors[:-1]` for each drawn star. This omits the final entry of the capped list unconditionally; the declared `withhold_last = true` is not read. That establishes what this fetch requests, not what the analysis will read from a pre-existing manifest. See [The faster reading and the withheld sector](#the-faster-reading-and-the-withheld-sector) for that distinction. (`config/sample-tess-phase5.toml`:12; `src/transitsieve/archive/tess_natural.py`:196)

The draw requires a recorded preregistration whose digest matches the supplied file and whose text contains the sample-config digest. It writes `SplitAssignment`, `SampleLabel`, and `HostRows` to the sealed ledger before writing the public `Sample`. However, `record_of` passes the star objects to `sample_record`; the call site does not establish which fields are serialized. The same serializer evidence is needed to settle the withheld-path questions: whether the public record contains each star’s `withheld` list and a `rules.sectors` range covering both years. These are unresolved checks, not findings that the fields are present or absent. (`src/transitsieve/archive/tess_natural.py`:67–77, 125–133, 151, 189–195; `src/transitsieve/phase3/withheld.py`:143, 152–155)

There is a confirmed disclosure independent of serialization: the draw prints aggregate counts by `stratum` before rankings are frozen. Those counts disclose sample composition, not individual labels or the number of true signals: that number also depends on strict signal matching. Suppress the aggregate disclosure before freeze. (`src/transitsieve/archive/tess_natural.py`:120–122, 173; `src/transitsieve/phase5/run.py`:166–176)

### Required changes before freeze

| ID | File and consequence | Recommended resolution |
|---|---|---|
| S1 | `src/transitsieve/archive/tess_natural.py`:120–122, 173 — stdout discloses the drawn sample’s stratum counts before ranking freeze. | Remove `drawn` from public output or record it only in the sealed ledger. Check stdout on an open fixture. |
| S2 | `src/transitsieve/archive/tess_natural.py`:125–133 and `src/transitsieve/archive/tess_field.py` (`sample_record`) — the public serialization boundary is unverified. The same record feeds `src/transitsieve/phase3/withheld.py`:143, 152–155. | Inspect the pinned serializer and cite its field construction. On an open two-year fixture, verify that the public record contains no per-star stratum or host-label payload, that each applicable star explicitly names its withheld sector, and that the range read by the withheld fetch covers both years. Correct the producer or consumer if those checks fail. Use this evidence to resolve R5-1 and R5-2 rather than treating them as independently confirmed defects. |
| S3 | `src/transitsieve/archive/tess_natural.py`:110–118 and `src/transitsieve/archive/tess_field.py` (`host_ok`) — the actual injection-host population has not been reconciled with the stated exclusions. | Trace the catalogue vetoes and required TIC parameters through the explicit exclusion set and `host_ok`. Test known TOI, planet, and EB cases and a row missing required parameters on open inputs. If an intended veto is absent, enforce it before host selection. |
| S4 | `src/transitsieve/archive/tess_natural.py`:91–99 and `config/sample-tess-phase5.toml`:4 — a reserve absent from the exclusion samples’ `stars` fields can enter the pool. | Reconcile the exclusion union against the complete earlier-sample roster, including reserves, and record the coverage check. Add any omitted reserve TICs through the exclusion path without publishing sealed membership. |
| S5 | `src/transitsieve/archive/tess_natural.py`:80–84, 110, 120–122 and `config/phase5-exclude-kic.txt` — neither KIC-list completeness nor crossmatch coverage is established. | Rebuild and compare the list against the Phase 1 and pilot rosters. Before the draw, verify crossmatch coverage on the eligible pool; resolve unclassifiable candidates with a pinned crosswalk or explicitly exclude them under a preregistered rule. Do not equate “no TIC row” with “not a Kepler star.” |
| S6 | `src/transitsieve/archive/tess_natural.py`:32–39, 196 and `src/transitsieve/archive/tess_field.py` (`capped_sectors`) — the ordering of the capped list determines which sectors are searched and which one is withheld. | Cite the helper’s ordering and verify it on an open fixture with unsorted sectors, more than six sectors, and a TIC qualifying in both years. Reconcile the observed rule with the draft before signing. |

### Non-blocking clarifications

Document the year-1 preference and the eligible-host denominator for injection recall. Remove the unused `withhold_last` setting or reject any value other than `true`; the pinned `true` setting already agrees with the fetch behavior. (`src/transitsieve/archive/tess_natural.py`:4–8, 32–39, 118, 196; `config/sample-tess-phase5.toml`:12)

## The arms

### A+: blinding and missing diagnostics

A+ ranks the public `PoolScore` and `PoolDiagnostics` records. It checks that the diagnostics carry the same method digest as the pool and records the rule, score, and diagnostic digests with its ranking. The ranking function does not read labels or the sealed ledger. That establishes what A+ consumes, not how the diagnostics were produced. (`src/transitsieve/arms/a_plus.py`:89–113)

The checked-in rule uses `sde` order and enables five limits: odd/even significance 5.0, secondary significance 3.0, centroid significance 5.0, crowding 0.7, and depth 25,000 ppm. Crossing any enabled limit moves a signal behind all clean signals; Arm A’s ordering is preserved within each group. A missing diagnostic record or field stops ranking. A present but unmeasured, non-finite, or non-numeric value does not itself make the signal suspicious and is counted as unmeasured for an enabled field. (`config/a-plus-1.toml`:4–13; `src/transitsieve/arms/a_plus.py`:28–39, 62–104)

**A1 — Required change: verify the diagnostic producer and document the missing-value rule.** The supplied search did not return `diagnostics_of` in `src/transitsieve/blinding/run.py`; that search is not evidence that the function is absent. Read the file and trace the actual Phase 5 `PoolDiagnostics` writer. Show, with source lines, that each field is derived from the corresponding signal’s search output without label or catalogue-status inputs and that unavailable measurements are emitted as present fields. Add the distinction between an absent field and a present unmeasured value to the draft. Until the producer is verified, neither blinding nor the effective treatment of missing measurements is established; either can change the top 20. (`src/transitsieve/arms/a_plus.py`:62–113; `preregistrations/phase5/2026-12-27.md`:7–10, 22–34, 52–57)

### A+: development-only rule selection

The chooser enumerates 432 rules on the development split of `tess/dev-pilot` and the threshold split of `tess/dev-threshold`. The truth filter accepts strict matches to injected transits with variant `inj`; the scoring path does not consume B rankings. The objective is mean strict-injection count in the top 20, breaking ties by fewer limits and then grid order. The code supports a development-only choice, but the comment in the final rule does not independently establish the provenance of the run that selected it. (`scripts/phase5_choose_a_plus.py`:31–80, 104–155; `config/a-plus-1.toml`:1–4)

**A2 — Required change: verify the truth join and reproduce the winner.** The truth set is keyed by `(tic, signal)`, while the scoring loop admits both `tess` and `inj` and looks up that same pair for both. If a natural and an injected signal share a TIC and signal number, the natural signal can inherit the injected signal’s truth flag. Show that no such collision affected the development inputs, or make the join variant-aware and rerun selection on those same open inputs. Reconcile the winner with `results/phase5-a-plus-choice-2026-12-26.json` and `config/a-plus-1.toml`, and record the input identities and selection command. A misassigned truth flag can change the frozen comparator even though A+ itself reads no labels when ranking. (`scripts/phase5_choose_a_plus.py`:62–80, 125–138, 146–155; `config/a-plus-1.toml`:1–13; `preregistrations/phase5/2026-12-27.md`:12–16)

### Arm B: batch ranges and spending cap

`RunConfig.load` requires a batch argument exactly when the config contains `{batch}`. It validates the supplied batch against the recognized phase patterns, substitutes it into the config, and, **if** the config declares `serves`, rejects numeric suffixes outside that inclusive range. The Phase 5 matcher itself recognizes `p5-1` through `p5-99` and their `p5dev-` counterparts; it does not enforce the evaluation split at 25/26 or the maximum of 50. The loader therefore supplies a range check, but the split depends on the actual config declarations and the call path. The draft names both files; the attempted read of the first had an extraneous `READ` suffix and verified neither its presence nor its contents. (`src/transitsieve/arms/b.py`:107–134; `src/transitsieve/phase5/budget.py`:20–29; `preregistrations/phase5/2026-12-27.md`:32–34)

The Phase 5 budget module sets the aggregate cap to USD 110. It identifies Phase 5 evaluation and rehearsal runs from `ArmBPlan` records and sums their booked `ArmBCall` costs. Admission rejects subscription access and stops if booked spend plus the supplied reserve exceeds USD 110. This is a check on the supplied reserve and the records visible at admission, not a reservation against concurrent admissions; the module states that batches run sequentially. The module does not establish that the caller computes the correct reserve, charges every retry, preserves spend on resume, or covers drift calls. Nor does it verify the draft’s USD 4 per-batch limit or USD 3.80 starting spend. (`src/transitsieve/phase5/budget.py`:1–8, 20–58; `preregistrations/phase5/2026-12-27.md`:97–109)

**A3 — Required change: verify the config boundaries and the cap end to end.** Read `config/arm-b-p5-01-25.toml` and `config/arm-b-p5-26-50.toml`, and verify their `serves`, batch substitution, and per-run cap settings. Exercise the loader on an open fixture: the first config should accept 25 and reject 26; the second should reject 25, accept 26 through the last preselected batch on a shortened run, and reject 51. Then trace the execution path in the unread portion of `src/transitsieve/arms/b.py` from admission through calls, retries, and resume. Show that every billed Phase 5 call, including drift calls through their actual entry point, is accounted for; that restarting does not reset either cap; and that the prescribed launcher serializes calls that share the aggregate cap. Reconcile the starting spend against the records used by `spent`. Keep both cap amounts fixed. Without these checks, the generic matcher and admission function do not establish which config ranks a batch or whether the ranking sequence can finish under the cap. (`src/transitsieve/arms/b.py`:107–134, 298–518 as the remaining audit target; `src/transitsieve/phase5/budget.py`:20–58; `preregistrations/phase5/2026-12-27.md`:32–34, 47–50, 97–109)

### Open decisions to close before freeze

| Draft provision | Consequence | Recommended resolution |
|---|---|---|
| Reported model-name change (`preregistrations/phase5/2026-12-27.md`:97–109) | Owner discretion can determine whether rankings from before and after the change enter the comparison. | Prespecify that a reported model-name mismatch ends the run without a primary result. This does not pin the provider’s model version. |
| Irrecoverably incomplete preselected batch, including cap exhaustion (`preregistrations/phase5/2026-12-27.md`:47–57, 97–109) | Dropping or replacing a batch after ranking has begun can change the paired comparison. | Apply the fixed retry and resume rules. If any preselected batch still cannot be completed within the cap, report no primary result; do not drop or replace it. Distinguish this from the preregistered choice of 40–49 batches **before** ranking. |

## The evaluation

This audit covers five sources at `1a13e6cfa789`:

- `src/transitsieve/phase5/run.py` (247 lines)
- `src/transitsieve/phase5/decide.py` (57 lines)
- the shared batch packer `src/transitsieve/phase2/draw.py` (lines 39–59)
- the TESS evaluator `src/transitsieve/evaluate_tess/run.py` (lines 46–98, 231–317)
- the CLI dispatch in `src/transitsieve/cli.py` (lines 123, 206–237)

Phase 5's own evaluation and decision code showed no blocking defect. One blocking gap was found: the Phase 3 evaluator's direct CLI path can open Phase 5 labels without the frozen-rankings gate (**E1**). The record that would be needed to read the ledger contents was not read: the `ReviewAssent` record keyed `tess-4` in the record store.

### Batches and the fewer-than-50 rule

`batches_of` (`src/transitsieve/phase5/run.py`:55–70) implements the preregistered batching rule (`preregistrations/phase5/2026-12-27.md`:47–50). Its constants are set at `src/transitsieve/phase5/run.py`:33–35:

- `MIN_SIGNALS, MAX_SIGNALS = 140, 198`
- `MIN_BATCHES, MAX_BATCHES = 40, 50`
- `STREAM = "phase5/batches"`

It iterates `n` from 50 down to 40 and calls `phase2.draw.draw` (`src/transitsieve/phase2/draw.py`:39–59). That function sorts the star IDs, permutes them with the named stream `phase5/batches` of `master_seed`, and packs whole stars into `p5-1` through `p5-{n}` until each batch holds at least 140 signals.

> `src/transitsieve/phase5/run.py`:     for n in range(MAX_BATCHES, MIN_BATCHES - 1, -1):

- **Fewer than 50.** If `draw` raises `ValueError` with `"run out"` in its message, `batches_of` tries `n - 1` (`src/transitsieve/phase5/run.py`:61–65). If fewer than 40 batches fill, it raises `ValueError`. This matches the preregistration's statement that below 40 batches there is no Phase 5 result.
- **Upper bound and leftovers.** A batch above 198 signals raises `ValueError`; the code does not re-pack (`src/transitsieve/phase5/run.py`:66–68). Stars left in `SPARE` are discarded, because only `{b: out[b] for b in names}` is returned (line 69).
- **Freeze before ranking.** `draw_batches` (`src/transitsieve/phase5/run.py`:73–97) does four things:
  - It requires a recorded preregistration (`preregistered`, lines 40–52).
  - It refuses to run if a `Phase5Draw` record `"phase5"` already exists (lines 80–81).
  - It checks that every curve of `tess/phase5` was analysed with `config/method-tess-4.toml` (lines 82–85).
  - It writes the star lists to the sealed ledger (`Phase5Batch`) and only aggregate counts to the public `Phase5Draw` record (lines 90–96).

### Label-access paths and ranking-freeze gating

Every path to `SealedLedger` was traced across `src/transitsieve/phase5/*.py`, `src/transitsieve/evaluate_tess/run.py` and `src/transitsieve/cli.py`:

| Path | Location | Sealed records touched | Gate before label read |
|---|---|---|---|
| `phase5 draw` | `src/transitsieve/phase5/run.py`:73–97 | Writes `Phase5Batch` only | No labels read. Requires a recorded preregistration and complete analysis |
| `phase5 dossiers` | `src/transitsieve/phase5/run.py`:107–115 | Reads `Phase5Batch` (star IDs for pseudonymized dossiers) | No labels read |
| `phase5 decide` | `src/transitsieve/phase5/run.py`:207–247 | Writes `Phase5Opening`; runs `cmd_evaluate`; reads `SampleLabel`, `EvaluationRow`, `Pseudonym` | Gated on `preregistered`, `frozen_rankings` over all drawn batches, `guard`, and the `Phase5Opening` write (lines 213–225) |
| `phase5 dev-*` | `src/transitsieve/phase5/dev.py`:58–104 | `Phase5DevBatch` (open development stars only) | Does not touch `tess/phase5` |
| Direct `evaluate` CLI | `src/transitsieve/cli.py`:123 → `src/transitsieve/evaluate_tess/run.py`:231–317 | Reads `HostRows`, `SampleLabel`, `Injection` | Gated only on the Phase 3 `guard` (`ReviewAssent` `tess-4`, `Preregistration` `phase3`), **not** on `frozen_rankings`. See **E1** |

**The `phase5 decide` path.** In `open_and_decide` (`src/transitsieve/phase5/run.py`:207–247), no label is read until `frozen_rankings` (lines 118–140) succeeds for every batch that `names(store)` returns. That set covers all 40–50 drawn batches, including a shortened run.

> `src/transitsieve/phase5/run.py`:             if p is None:
> `src/transitsieve/phase5/run.py`:                 raise PermissionError(f"the ranking {arm} of {b} is missing: no label is read")

`frozen_rankings` checks three things:

- All three arms (`A`, `A+`, `B`) have a `Ranking` for every drawn batch under `tess-4` and template `b4421eecc379`.
- `A+` carries a `rule_sha256` equal to that of `config/a-plus-1.toml` on disk (lines 133–134).
- Every arm ranked exactly the batch's set of `PoolScore` pseudonyms (lines 136–137).

It then digests all rankings and writes `Phase5Opening` before it calls `cmd_evaluate` or reads any `SampleLabel`, `EvaluationRow` or `Pseudonym` (lines 221–245).

**E1: the direct evaluator path bypasses the freeze (blocking).** The `guard` in `src/transitsieve/evaluate_tess/run.py`:49–79 does not check `sample_key`. A call to `evaluate --sample tess/phase5 --split sealed --open` therefore reaches label reads without `frozen_rankings` and without the `Phase5Opening` claim.

The earlier draft of this section called this non-blocking. It assumed that Phase 3's `ReviewAssent` `tess-4` names the Phase 3 commit and so fails `build_differs` (lines 61–63). That citation shows only how the guard behaves. It does not show what the pinned assent record contains, and this review did not read that record.

The safety of the path would also depend on mutable ledger state, not on code. A later `ReviewAssent` written for the pinned build, for example for a re-run of Phase 3 tooling, would open the path. The run cannot be repeated, so under the table's verdict rule this is a freeze blocker.

**Required change E1.** In `src/transitsieve/evaluate_tess/run.py` (`guard`, lines 49–79, or `cmd_evaluate` at line 231), refuse any sample other than Phase 3's samples. As a minimum, refuse `tess/phase5` unconditionally, unless the call comes from `open_and_decide`.

The swap of `tess_run.guard` at `src/transitsieve/phase5/run.py`:230–237 already gives a clean hook for this. Phase 5's replacement guard can admit `tess/phase5`, while the module's own guard rejects it.

Add a test with an open fixture: a direct `evaluate --sample tess/phase5 --open` must raise before any `SealedLedger` read.

Consequence if this is not done: labels could be read before the rankings freeze, and the primary comparison would lose its blinding.

The entry "Direct `evaluate` CLI path does not check `sample_key`" in [Non-blocking findings](#non-blocking-findings) should move to the required changes in [Verdict](#verdict).

### Replacement guard and opening claim

Phase 5 replaces Phase 3's guard and opening claim inside `open_and_decide` (`src/transitsieve/phase5/run.py`:143–163, 227–237).

**Guard.** `phase5.run.guard` requires all of the following:

- `method_name == "tess-4"`.
- A `ReviewAssent` keyed `"phase5/tess-4"` that matches the SHA-256 of `config/method-tess-4.toml` and the running commit (`build_differs`).
- A recorded `Preregistration` `"phase5"` whose text contains the SHA-256s of `config/sample-tess-phase5.toml`, `config/method-tess-4.toml` and `config/a-plus-1.toml` (`preregistered`, lines 40–52).
- An evaluator digest equal to `evaluator_digest()`.

**Claim.** Before `cmd_evaluate` runs, `Phase5Opening` `"phase5"` is written as `{"rankings": digests, "evaluator": ev}` (lines 221–225). If the record already exists with other rankings or another evaluator, the code raises `PermissionError`.

During the call, `tess_run.guard` is swapped for Phase 5's guard and `tess_run.claim_opening` for a no-op. Both are restored in a `finally` block (lines 230–237). This binds the single opening to the frozen rankings. It also lets an interrupted evaluation resume while `EvaluationIndex` is not yet written.

### True-signal definition

`kinds_of` (`src/transitsieve/phase5/run.py`:166–176) defines the true signals from `EvaluationRow` records:

> `src/transitsieve/phase5/run.py`:         if p["kind"] == "injected" and p["variant"] == "inj":
> `src/transitsieve/phase5/run.py`:             kind[sig] = "injected"
> `src/transitsieve/phase5/run.py`:         elif p["kind"] == "catalogue" and strata.get(sig[0]) == "confirmed":
> `src/transitsieve/phase5/run.py`:             kind[sig] = "confirmed planet"

Only rows with a non-null `signal` and `match == "strict"` are admitted (lines 169–170). This matches `preregistrations/phase5/2026-12-27.md`:61.

`summarize` (lines 179–204) computes the primary test `decide(by["B"], by["A+"], true)`. It also computes the preregistered descriptive outputs:

- `B_against_A`
- `A+_against_A`
- `B_against_A+_injected_only`
- `top20`
- `batches_full_of_true`

### Exact test, confidence interval, and four conclusions

`src/transitsieve/phase5/decide.py` sets `TOP = 20`, `ALPHA = 0.05`, `WORTHWHILE = 1.0`, `BOOT = 20_000` and `SEED = 5` (lines 15–16). These match `preregistrations/phase5/2026-12-27.md`:61–72.

- **Input validation.** `decide` (lines 37–57) rejects:
  - empty inputs;
  - mismatched batch counts;
  - duplicate or mismatched signal sets between the arms;
  - positives outside the batch;
  - batches with fewer than 20 signals.
- **Exact sign-flip test.** `sign_flip_p` (lines 19–28) computes the exact upper-tail p-value over all 2^n sign assignments. It uses dynamic programming over integer sums, branches on both `+x` and `-x` even when `x == 0`, and returns a `Fraction`. The test is `p < Fraction(5, 100)` (line 53), so a value at the boundary cannot be misjudged through floating-point error.
- **Interval.** The interval is a 95% percentile bootstrap (`[2.5, 97.5]`) of the mean batch difference. It uses 20,000 whole-batch resamples drawn with `np.random.default_rng(5)` (lines 51–52).
- **Four conclusions.** `conclusion` (lines 31–34) maps `(significant, mean >= 1.0, upper < 1.0)` to one of four results: `"worthwhile gain"`, `"small gain"`, `"no worthwhile gain"` and `"undecided"`. These match the table at `preregistrations/phase5/2026-12-27.md`:67–72.

### Required changes from this section

| # | File | Consequence | Recommended resolution |
|---|---|---|---|
| E1 | `src/transitsieve/evaluate_tess/run.py` (`guard`, lines 49–79; `cmd_evaluate`, line 231); `src/transitsieve/cli.py`:123 | A direct `evaluate` call can read Phase 5 labels before every ranking is frozen. Its safety now rests on unverified ledger contents | Reject `tess/phase5` in the Phase 3 guard and admit it only through Phase 5's swapped guard. Add a fixture test showing that the direct call raises before any sealed read |

## The faster reading and the withheld sector

### What was read

This section rests on four files at `1a13e6cfa789`. Line numbers come from a line-by-line scan of each file (script:se9e917e0).

- `src/transitsieve/analysis/read.py` (144 lines)
- `src/transitsieve/analysis/run.py` (290 lines)
- `src/transitsieve/phase5/withheld.py` (26 lines)
- `src/transitsieve/phase3/withheld.py` (197 lines)

The following were **not read**. Every claim that depends on them is marked *unverified*:

- `src/transitsieve/records/store.py` (`RecordStore`, `Record`)
- `src/transitsieve/records/sealed.py`
- `src/transitsieve/archive/tess.py`
- `src/transitsieve/archive/tess_field.py` (`sample_record`)

### `files_of`: can a star get other files?

`files_of` (`src/transitsieve/analysis/read.py`:83) maps the variant to a key prefix. It returns every manifest item under exactly that prefix whose product matches the variant (lines 84 and 88):

> `src/transitsieve/analysis/read.py`: prefix = {"dr25": f"lc/{kic}", "tess": f"tess/lc/{kic}", "inj": f"tess/inj/{kic}"}.get(variant, f"{variant}/{k

> `src/transitsieve/analysis/read.py`: return sorted((p | {"key": k} for k, p in m.by_star.get(prefix, []) if p["product"] == PRODUCT[variant]),

The per-process index groups items by the key with its last component removed (line 77):

> `src/transitsieve/analysis/read.py`: self.by_star.setdefault(r.key.rpartition("/")[0], []).append((r.key, r.payload))

**Findings**

- **No crossing between stars.** `by_star.get(prefix)` is an exact dictionary match on `tess/lc/<tic>`, not a prefix scan (lines 77, 88). TIC 12 therefore cannot receive the files of TIC 123.
- **The withheld sector cannot enter the search through `files_of`.**
  - Withheld files are keyed `tess/withheld/<tic>/<file>` (`src/transitsieve/phase3/withheld.py`:11, module docstring).
  - That key is a different dictionary entry from `tess/lc/<tic>`.
- **Injected files are checked against the injection record.** For TESS `inj`, `analyse_star` (`src/transitsieve/analysis/run.py`:149) refuses files that differ from the sample's own injection (line 173):

  > `src/transitsieve/analysis/run.py`: raise ValueError(f"the injected files of {kic} are not those of {sample_key}'s injection")

  Controls are checked against their recorded source in the `CONTROL_VARIANTS` branch (`src/transitsieve/analysis/run.py`:34, 157).
- **The plain `tess` variant has no such check.**
  - It gets every matching item under `tess/lc/<tic>` (`src/transitsieve/analysis/read.py`:84, 88).
  - The only further filter is the method's sector range in `read_star` (`qlo <= q <= qhi`). The scan did not locate that line in `src/transitsieve/analysis/run.py`, so its line is *unverified*.
  - That filter is not the star's capped sector list from its `Sample` entry.
  - The searched set is correct only if no other run ever fetched another sector of that TIC under `tess/lc/`.
  - If one did, the withheld sector or a sector beyond the cap would be searched without any error. The withheld test would then no longer be independent.
  - This is **R4-1**.
- **The manifest cache can go stale in one case.** `catch_up` (`src/transitsieve/analysis/read.py`:65) resets only when the file has shrunk (line 68):

  > `src/transitsieve/analysis/read.py`: if path.stat().st_size < self.offset:  # not the file that was read

  - The design assumes "The store only ever appends" (line 59).
  - A manifest rewritten to the same or a larger size would be read from a wrong offset.
  - An incomplete last line is deferred correctly (line 73: `if not line.endswith(b"\n"):`).
- **Two items for one key would both be returned.**
  - If a second `ManifestItem` for the same key were appended, line 77 would list both, and the star would be read twice.
  - Whether `RecordStore.put` refuses a changed payload under an existing key is *unverified*. The `DigestConflict` named in the docstring of `src/transitsieve/analysis/run.py`:6 suggests that it does.
  - This is **R4-2**.

### Per-process caches: another radius or mass, or a stale record?

**`_TIC` (TESS radius and mass), `stellar_row` (`src/transitsieve/analysis/run.py`:59–73)**

- **Invalidation.** The cache key is the resolved path, `st_mtime_ns` and `st_size` of every `catalogs/tic-*.json` (lines 64–65). The rows are rebuilt whenever that tuple changes (line 66):

  > `src/transitsieve/analysis/run.py`: if _TIC is None or _TIC[0] != seen:  # read once a process, again when a chunk was added

- **Lookup by ID.** Rows are keyed on `int(r["ID"])` (line 69), and the cache is looked up with the requested ID (line 72).
- **No shared mutation.** A row is returned as a copy (line 73: `return None if row is None else dict(row)`), so a caller cannot alter the cache. A star without a row gets `None`.
- **Duplicates.** Chunks are merged in sorted file order with `rows |= …` (lines 64, 69). A later chunk silently overrides an earlier one for the same ID. This is deterministic and keyed on the ID, so it cannot move one star's values to another.
- **Verdict:** no star can receive another star's radius or mass from this cache.

**Which star's parameters a control or injection receives**

- `analyse_star` calls `stellar_row(cache, kic, base if control else variant)` (`src/transitsieve/analysis/run.py`:177).
- `tess` and `inj` both belong to `TESS_VARIANTS` (line 45) and take the TIC branch (line 62).
- An injected curve therefore gets its own host's row. This is correct.

**`_STELLAR` (Kepler), `src/transitsieve/analysis/run.py`:42, 75–79**

- This cache is keyed on the cache root only (line 77), with no staleness check.
- It is not on the Phase 5 path, so this finding is non-blocking.

**`_STORES` (one `RecordStore` per worker), `src/transitsieve/analysis/run.py`:44, 153**

- The comment at line 44 says a new store "would read every record again", so each worker's store is long-lived (line 153, `setdefault`).
- A long-lived store can miss records appended after it was built. These include `InjectItem`, control records, and earlier analysis records that `put` must compare against.
- Whether `RecordStore` catches up on appends is *unverified*.
- A stale `get` of `InjectItem` raises an error at line 173, which is fail-safe.
- A stale index in `put` could append a duplicate or a conflicting record, which is not fail-safe. This is **R4-2**.

### The withheld sector in Phase 5

**`src/transitsieve/phase5/withheld.py`**

- `ARMS = ("A", "A+", "B")` (line 14) is passed to Phase 3's `run` together with `reclassify=outcome` (line 26).
- `outcome` (line 18) moves "reproduced on target" to "centroid unavailable" when the centroid significance is missing (line 20):

  > `src/transitsieve/phase5/withheld.py`: if row["outcome"] == "reproduced on target" and row["centroid_sigma"] is None:

**The two new arguments of `phase3/withheld.run` (`src/transitsieve/phase3/withheld.py`:111–112)**

> `src/transitsieve/phase3/withheld.py`: arms_of: tuple[str, ...] = ("A", "B"), reclassify=None) -> dict[str, Any]:

- **The defaults keep Phase 3 unchanged.** With `("A", "B")` and `None`, Phase 3 loops over two arms (line 129) and never calls `reclassify` (line 189).
- **Every arm must be frozen before anything opens.** For each arm in `arms_of` (line 129), a missing ranking raises the following before any fetch (line 132):

  > `src/transitsieve/phase3/withheld.py`: raise PermissionError(f"the ranking {arm}/{name}/{b}/{template} is not frozen: no withheld sector opens")

- **The opening is recorded before any fetch.**
  - `WithheldOpening` is looked up (line 137) and, if absent, written with the rankings' digests (line 139).
  - An existing opening with other rankings is refused (line 141).
  - With `arms_of=ARMS`, the A+ order is part of those digests.
  - The ordering "before any withheld file is fetched" is stated at line 8. The fetch itself comes later, at line 155.
- **`reclassify` applies only to measured rows.**
  - It is called at line 189, after `measure_withheld` (line 187). "Not applicable" (line 162) is left as it is.
  - The public counts use the reclassified outcome, because `counts[(arm, …)]` is incremented at line 192.
- **The shortlist is the union of the three arms' first 20 per batch.** `shortlist` is defined at line 69. A signal that several arms rank is measured once and counted under each of those arms (line 192).
- **"centroid unavailable" is not in `OUTCOMES`** (lines 45–46).
  - The counts accept any string key, so nothing breaks.
  - A report that iterates over `OUTCOMES` would drop the new outcome. This is non-blocking.
- **The docstring is narrower than the code.**
  - The docstring (`src/transitsieve/phase5/withheld.py`:3) ties the missing error bar to a single transit.
  - `centroid_sigma` is `None` whenever `measure` returns no `centroid` entry (`src/transitsieve/phase3/withheld.py`:106, 108).
  - The code is the more conservative of the two. This is non-blocking.

**Two blockers in how Phase 5 reaches Phase 3's code**

1. **R5-1: the sector range may be missing from a Phase 5 sample record.**

   > `src/transitsieve/phase3/withheld.py`: first, last = sample.payload["rules"]["sectors"]

   - This line (152) feeds `fetch_scripts` (line 155).
   - Phase 5 defines two year ranges, `years = [[1, 13], [14, 26]]` (`config/sample-tess-phase5.toml`, quoted in [The sample](#the-sample)).
   - Whether `sample_record` writes `rules.sectors` is *unverified*.
   - If the key is absent, the run raises `KeyError` after the opening has been sealed at line 139.
   - If the range covers year 1 only, the withheld sectors of year-2 stars are never fetched.

2. **R5-2: the per-star `withheld` field may be missing.**

   > `src/transitsieve/phase3/withheld.py`: withheld = {int(s["tic"]): s.get("withheld", []) for s in sample.payload["stars"]}

   - A missing key (line 143) reads as a single-sector star, which becomes "not applicable" (line 162). Such stars count as "not misses" (line 24).
   - The test would therefore pass silently with no data.
   - Whether the public `Sample` names each star's withheld sector is *unverified*. S2 in [The sample](#the-sample) concerns the same function.

**Effect on the primary test**

- The withheld test is descriptive. It is gated on frozen rankings (lines 129–141), so it does not break the label gate of [The evaluation](#the-evaluation).
- R5-1 and R5-2 are blocking all the same. The preregistered secondary description must run on the pinned code, and the run is once-only.

### Required changes from this section

| # | File | Consequence | Recommended resolution |
|---|---|---|---|
| R4-1 | `src/transitsieve/analysis/run.py` (`analyse_star`, line 149 ff.) | A `tess` star could be searched on a sector outside its capped list, including its withheld sector, without any error | For `variant == "tess"`, refuse unless the sectors of `files` equal the star's `Sample` sectors minus its `withheld` sectors. This mirrors the check at line 173 |
| R4-2 | `src/transitsieve/records/store.py` (*unverified*), `src/transitsieve/analysis/read.py`:65–77, `src/transitsieve/analysis/run.py`:44, 153 | A long-lived store could miss appended records, and duplicate manifest items would be read twice | Cite the lines of `RecordStore` that refuse a changed payload and catch up on appends, or add a test that runs two `analyse_star` calls in one process with an append between them |
| R5-1 | `src/transitsieve/phase3/withheld.py`:152, `src/transitsieve/archive/tess_field.py` (`sample_record`) | `KeyError` after the opening is sealed, or year-2 withheld sectors are never fetched | Show that the Phase 5 `Sample` carries `rules.sectors` covering 1–26. Otherwise compute the range from the stars' `withheld` sectors in `src/transitsieve/phase5/withheld.py` and pass it in |
| R5-2 | `src/transitsieve/archive/tess_field.py` (`sample_record`), `src/transitsieve/phase3/withheld.py`:143 | All rows become "not applicable" and the test passes with no data | Show that every multi-sector star lists `withheld`, and make `src/transitsieve/phase5/withheld.py` refuse a sample in which no star has a `withheld` entry |

### Non-blocking findings from this section

- "centroid unavailable" is missing from `OUTCOMES` (`src/transitsieve/phase3/withheld.py`:45–46).
- The docstring at `src/transitsieve/phase5/withheld.py`:3 is narrower than the code at line 20.
- Duplicate TIC IDs are resolved silently by file order (`src/transitsieve/analysis/run.py`:64, 69).
- `_STELLAR` has no staleness check (`src/transitsieve/analysis/run.py`:77). It is not used on the Phase 5 path.

## The preregistration

### Freeze manifest and SHA-256 verification

All seven configuration SHA-256 digests listed in `preregistrations/phase5/2026-12-27.md`:24–33 were recomputed from the repository blobs at commit `1a13e6cfa789` (`script:s0a5f614e`). Every configuration digest matches:

| Pinned file | Draft SHA-256 | Verification (`script:s0a5f614e`) |
|---|---|---|
| `config/sample-tess-phase5.toml` | `c44947b0970c3d164cecc9e57d59c8d3e8252fe72f7843908f66660bdb5f3772` | Match |
| `config/tess-catalogs.toml` | `932ca3aa68b6ac1da581a1dede4053c8fb09f5a7f80057c23d9a308921b9c18b` | Match |
| `config/tess-inject-eval.toml` | `a4f86a96cfdbbe662a9cc8fc0bbc9938abfc058cf243f3232625600b2d6271ea` | Match |
| `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | Match |
| `config/a-plus-1.toml` | `c96139e2d0195a2bf978548ec58e32471fd6a0f87f7f34bbd465973e60f11b52` | Match |
| `config/arm-b-p5-01-25.toml` | `81b91d5d8537103dce38c49bb0e08273816184d1d6461fd1d84dfe90b933e7a6` | Match |
| `config/arm-b-p5-26-50.toml` | `b4db4694b8c1042b7eb42fbe16b5a1d2bd2f82079d8b2be0e5090dd7baf0f054` | Match |

Three items in the freeze table remain outside this script verification:

- **Evaluator digest `55129b31bbb6`** (`preregistrations/phase5/2026-12-27.md`:34): defined by `evaluator_digest()` in `src/transitsieve/evaluate_tess/run.py`:101–107 as the first 12 hex digits of SHA-256 over sorted `*.py` files in `src/transitsieve/evaluate/` and `src/transitsieve/evaluate_tess/`. The combined script that attempted to recompute it and `exclude_kic_sha256` (`config/sample-tess-phase5.toml`:18) alongside the power simulation timed out at the 2,000 ms sandbox limit (`script:sdc59427e`). Both digests are therefore **unverified** in this review (**P1**).
- **External catalogue tables** (`preregistrations/phase5/2026-12-27.md`:25): `config/tess-catalogs.toml`:13–42 pins Zenodo MD5 sums for ExoMiner++ (`c79f3651d556e71f7878a46f960d09b4`, `0bad0922ea704cf429fd69bacb13b0c9`) and VizieR URLs for the EB and Claret tables, whereas the TOI and planet tables pinned on 18 December 2026 reside in the external cache manifest rather than in git.
- **Future records** (`preregistrations/phase5/2026-12-27.md`:35, 55–56): `ReviewAssent phase5/tess-4` and the ranking digests written to `Phase5Opening` are created at signing and opening; their enforcement is audited in [The evaluation](#the-evaluation).

### Command sequence

`scripts/phase5-run.sh`:1–28 implements the operational sequence described in `preregistrations/phase5/2026-12-27.md`:52–57:

| Draft step | `scripts/phase5-run.sh` stage and invocation |
|---|---|
| 1. `fetch tess-natural`, `inject`, `analyse` | `fetch` (line 11): `fetch tess-natural --cache cache-tess --config config/sample-tess-phase5.toml --preregistration $PRE`; `search` (lines 12–14): `inject --config config/tess-inject-eval.toml --sample tess/phase5 --split sealed` and `analyse --method config/method-tess-4.toml --sample tess/phase5 --split sealed --backend cuda` |
| 2. `phase5 draw`, `phase5 dossiers`, A, A+, B | `batches` (line 15): `phase5 draw --cache cache-tess --preregistration $PRE`; `rank <from> <to>` (lines 17–24): per batch `p5-$i`, runs `phase5 dossiers --batch $b --workers 4`, `rank-a --method tess-4 --batch $b --template b4421eecc379`, `rank-a-plus --method tess-4 --batch $b --template b4421eecc379 --config config/a-plus-1.toml`, and `rank-b --config $f --batch $b` (selecting `config/arm-b-p5-01-25.toml` for `i <= 25` and `config/arm-b-p5-26-50.toml` for `i > 25`) |
| Drift checks | `drift <1\|2\|3>` (line 16): `rank-b --cache cache-tess --config config/arm-b-p5-drift-$2.toml` |
| 3. `phase5 decide` | `decide` (line 25): `phase5 decide --cache cache-tess --preregistration $PRE` |
| 4. `phase5 withheld` | `withheld` (line 26): `phase5 withheld --cache cache-tess` |

The runner matches the draft's order, config files, and batch split. Two minor omissions are non-blocking: `scripts/phase5-run.sh` does not cover the manual signing and `ReviewAssent` recording step, and `preregistrations/phase5/2026-12-27.md` does not name `scripts/phase5-run.sh` or the dossier template ID `b4421eecc379`.

### Numbers reconciled against code and result files

Every preregistered figure that resides in the repository was checked against the pinned configs and `results/phase5-*-2026-12-26.json` (`script:s0a5f614e` and direct reads):

- **A+ selection** (`preregistrations/phase5/2026-12-27.md`:14): `results/phase5-a-plus-choice-2026-12-26.json` records `rules: 432` and `stars: {inj: 600, eb: 200, toi: 91, field: 600}` (sum `1,491`), with winner `sde` order and limits matching `config/a-plus-1.toml` (`script:s0a5f614e`).
- **Rehearsal and drift baseline** (`preregistrations/phase5/2026-12-27.md`:16, 102): `results/phase5-rehearsal-2026-12-26.json` records `p5dev-1` top-20 true counts `A: 14, A+: 20, B: 20, B again: 20` with `b_top20_shared_by_both_runs: 16`, and `p5dev-2` top-20 true counts `A: 12, A+: 12, B: 20` (`script:s0a5f614e`). All match the draft.
- **Exclusions and confirmed-planet count** (`preregistrations/phase5/2026-12-27.md`:40–41, 88): `results/phase5-stock-2026-12-26.json`:11 gives `excluded_stars: 3891`, and `config/phase5-exclude-kic.txt` has `5,040` lines (`script:s0a5f614e`). The unused pool (`at least 3 sectors, either year`) has `36,679` stars and `21` confirmed-planet hosts (`results/phase5-stock-2026-12-26.json`:60–68), giving an expected `21 × 30,000 / 36,679 = 17.2` hosts in the draw (draft: "about 18").
- **Sample, injection, and Arm B settings** (`preregistrations/phase5/2026-12-27.md`:32–34, 39–44, 99–113): `config/sample-tess-phase5.toml`:9–14 matches `years = [[1, 13], [14, 26]]`, `min_sectors = 3`, `max_sectors = 6`, `stars = 30000`, `injected = 0.07` (2,100 hosts); `config/tess-inject-eval.toml`:16 matches `ror = [0.01, 0.1]`; `config/arm-b-p5-01-25.toml`:4–19, `config/arm-b-p5-26-50.toml`:4–19, and `config/arm-b-p5-drift-1.toml`:2–17 match `serves = [1, 25]` / `[26, 50]`, `model = "claude-opus-5-5"`, `group_size = 20`, `merge_size = 40`, `pool_sample = 198`, `cap_usd = 4.0`, and `dossier_batch = "p5dev-2"`.
- **Starting spend (`3.80 USD`)** (`preregistrations/phase5/2026-12-27.md`:108): depends on `ArmBCall` records in the external cache ledger and cannot be verified from git alone (tracked under **A3** in [The arms](#the-arms)).

### Sample size, power table, and saturation

- **Size arithmetic against Phase 3 rates** (`preregistrations/phase5/2026-12-27.md`:18–19, 45; `docs/phase5-plan-simplified-2026-12-26.md`:28): Applying the stated rates (`0.215` signals per field star and `0.72` per injected star) to 27,900 natural stars and 2,100 injected stars gives `27,900 × 0.215 + 2,100 × 0.72 = 7,510.5` expected signals (not 8,000), `7,510.5 / 140 = 53.6` batch minima (not 57, which equals `8,000 / 140`), and `1,512 / 53.6 = 28.2` injected-star signals per 140-signal batch (draft: 26). Even at 7,510.5 signals, the draw comfortably exceeds the 40-batch floor and targets 50 batches, so this arithmetic discrepancy is non-blocking; however, the draft should reconcile 7,510.5 vs. 8,000 and 53.6 vs. 57 before signing.
- **Power table** (`preregistrations/phase5/2026-12-27.md`:76–83): The primary test parameters (`TOP = 20`, `ALPHA = 0.05`, `WORTHWHILE = 1.0`, `BOOT = 20_000`, `SEED = 5`) match `src/transitsieve/phase5/decide.py`:15–16, 31–57. However, the nine power-table cells for spreads 2.0, 2.5, and 3.0 remain **unverified**: `script:sdc59427e` timed out before completing the simulation, and the draft omits the simulation script, seed, replication count, rounding rule, null-column batch count, and whether the cells report rejection (`p < 0.05`) or the "worthwhile gain" conclusion (`p < 0.05` and `mean >= 1`) (**P2**).
- **Saturation** (`preregistrations/phase5/2026-12-27.md`:16–17, 45; `results/phase5-ceiling-2026-12-26.json`, `script:s0a5f614e`): The ceiling imitation on open development stars shows that at 20% injected stars, B fills all 20 places in 99.9% of batches (`B_fills_every_place = 0.999`, `true_per_batch = 29.40`). Lowering the share to 7% reduces `B_fills_every_place` to `0.003` (0.3%), with `true_per_batch = 12.06`, `A+ = 7.53`, and `B = 11.32` (mean headroom `4.53` signals above A+), though B still finds every true signal in 54.3% of batches (`B_finds_every_true_signal = 0.543`). If the withheld-sector evaluation field yields the draft's projected ~17 true signals per batch, saturation is better approximated by the 10% share row (`true_per_batch = 16.77`, `A+ = 10.14`, `B = 15.20`, `B_fills_every_place = 0.050`). Saturation risk at 7% is therefore low (~0.3%–5% of batches) and does not invalidate the design, provided the draft prespecifies that any observed saturation is reported descriptively and does not trigger a redraw or analysis change.

### Required changes and open decisions from this section

| ID | File and consequence | Recommended resolution |
|---|---|---|
| P1 | `preregistrations/phase5/2026-12-27.md`:34, `config/sample-tess-phase5.toml`:18 — `evaluator_digest()` (`55129b31bbb6`) and `exclude_kic_sha256` were not verified because `script:sdc59427e` timed out. A mismatch in `evaluator_digest()` halts `phase5 decide` (`src/transitsieve/phase5/run.py`:163–164). | Run `python -c "from transitsieve.evaluate_tess.run import evaluator_digest; print(evaluator_digest())"` and `sha256sum config/phase5-exclude-kic.txt` at commit `1a13e6cfa789`, confirm exact matches, and record the output before signing. |
| P2 | `preregistrations/phase5/2026-12-27.md`:76–83 — the nine power-table cells are unverified and their simulation parameters and event definition are unspecified. | Record the exact simulation command, seed, replication count, rounding rule, null-column batch count, and event definition (`p < 0.05` vs. worthwhile gain), recompute all nine cells against `src/transitsieve/phase5/decide.py`, and update any cell that differs. |

**Open decision — final drift checkpoint on a shortened run** (`preregistrations/phase5/2026-12-27.md`:47–50, 100–109): The draft specifies running `config/arm-b-p5-drift-3.toml` "after the last" batch without stating whether that means the last preselected batch when 40–49 batches fill, or what happens if the aggregate cap is exhausted before that descriptive call. **Recommendation:** Prespecify that "after the last" means after the last preselected batch (40–50), reserve the drift-call allowance before evaluation calls, and state that if the final drift check cannot be completed it is reported as missing without affecting primary-result eligibility. (The two other open decisions—model-name mismatch and incomplete preselected batches—are tracked in [The arms](#the-arms).)

## Non-blocking findings

The items below are documentation mismatches, defensive-coding gaps, and cleanup items identified during the audit. None of them can leak labels before rankings freeze, alter reproducibility, or change the primary test outcome at commit `1a13e6cfa789`. They are separated from the freeze blockers in [Verdict](#verdict) and may be addressed either before signing (if trivial) or in a post-Phase-5 cleanup.

### Sample and configuration

- **Unused `withhold_last` key** (`config/sample-tess-phase5.toml:12`; `src/transitsieve/archive/tess_natural.py:196`). `withhold_last = true` is declared in the configuration but never read; `src/transitsieve/archive/tess_natural.py` unconditionally drops the last capped sector when fetching.
  - *Why non-blocking:* Runtime behaviour matches the intended `true` setting.
  - *Action:* Read `withhold_last` and refuse any value other than `true`, or remove the unused key.
- **Injection recall scope** (`src/transitsieve/archive/tess_natural.py:7–8`, `118`; `preregistrations/phase5/2026-12-27.md`). Injected stars are drawn only from eligible hosts with complete TIC parameters, not from all 30,000 drawn stars.
  - *Why non-blocking:* This is a property of the host-selection rule and does not affect blinding or the primary test.
  - *Action:* State explicitly in `preregistrations/phase5/2026-12-27.md` that injection recall applies to stars with complete TIC parameters.
- **Year-1 preference for multi-year stars** (`src/transitsieve/archive/tess_natural.py:4–5`, `32–39`; `config/sample-tess-phase5.toml:9`). A star qualifying in both year 1 and year 2 is searched on its year-1 sectors only.
  - *Why non-blocking:* Deterministic and already documented in the module docstring.
  - *Action:* Note this rule in `preregistrations/phase5/2026-12-27.md`.

### Evaluation isolation

- **Direct `evaluate` CLI path does not check `sample_key`** (`src/transitsieve/cli.py:123`; `src/transitsieve/evaluate_tess/run.py:49–79`, `231–317`). Phase 3's `guard` does not reject `tess/phase5`, so a direct CLI call to `evaluate --sample tess/phase5 --split sealed --open` bypasses `frozen_rankings`.
  - *Why non-blocking:* At commit `1a13e6cfa789`, Phase 3's `ReviewAssent` `tess-4` points to the Phase 3 commit and is rejected by `build_differs` (`src/transitsieve/evaluate_tess/run.py:61–63`), preventing accidental execution on the pinned build.
  - *Action:* Restrict `src/transitsieve/evaluate_tess/run.py` to Phase 3 samples (or explicitly reject `tess/phase5`) so Phase 5 evaluation is reachable only through `src/transitsieve/phase5/run.py`.

### Faster reading and withheld sector

- **`"centroid unavailable"` omitted from `OUTCOMES`** (`src/transitsieve/phase3/withheld.py`; `src/transitsieve/phase5/withheld.py`). The Phase 5 reclassification introduces `"centroid unavailable"`, which is not listed in Phase 3's `OUTCOMES` tuple.
  - *Why non-blocking:* Outcome tallies accept arbitrary string keys, so the withheld run records the count accurately; only downstream reporting that iterates over `OUTCOMES` would omit it.
  - *Action:* Define a Phase 5 `OUTCOMES` tuple including `"centroid unavailable"` in `src/transitsieve/phase5/withheld.py` for reporting.
- **Narrower docstring than implementation in `src/transitsieve/phase5/withheld.py`**. The docstring attributes `"centroid unavailable"` to single transits, whereas the code reclassifies any `"reproduced on target"` row whose `centroid_sigma` is `None` (including a missing `centroid` entry).
  - *Why non-blocking:* The code is strictly more conservative and the withheld sector is descriptive.
  - *Action:* Update the docstring in `src/transitsieve/phase5/withheld.py` to state that any missing centroid significance is reclassified.
- **Silent duplicate TIC override in `stellar_row`** (`src/transitsieve/analysis/run.py`). If the same TIC ID appears in multiple `catalogs/tic-*.json` chunks, the later file in sorted order overwrites the earlier entry without logging.
  - *Why non-blocking:* Resolution is deterministic and cannot cross-contaminate distinct stars.
  - *Action:* Log a warning when a duplicate TIC ID is overwritten.
- **No staleness check on Kepler `_STELLAR` cache** (`src/transitsieve/analysis/run.py`). Unlike `_TIC`, `_STELLAR` is keyed only on the cache root.
  - *Why non-blocking:* Not used on the Phase 5 TESS path.

### Fixed design policies

The four fixed policies named in the brief—one primary test, no catalogue enrichment, no fixed model version, and the spending cap—are not re-litigated here. Where their operational edge cases could affect which rankings enter the primary comparison (model-name mismatch, incomplete batches, cap exhaustion, and the final drift checkpoint on a shortened run), those open decisions are tracked as freeze blockers in [The arms](#the-arms) and [The preregistration](#the-preregistration).

## Verdict

### Basis of the verdict

The verdict rule is stated in [Scope and commit](#scope-and-commit). The run happens once, so any unverified claim or unresolved choice that could change the primary result blocks the freeze. Each blocker below can be closed in one of two ways:

- a cited file:line demonstration, or a `script:<id>` run, at the pinned code; or
- a change to code or text.

A code change produces a new commit. That commit needs a new review of the changed files before assent. Each blocker's full consequence and recommended resolution are given in the section it comes from. They are repeated here only so that the list is complete.

### What is cleared at this commit

[The evaluation](#the-evaluation) found no defect in Phase 5's own evaluation and decision code. The following items are cleared:

- **Batches and the short-run rule:** whole-star batch packing, and the 40–49 batch rule, which is fixed in code before the draw (`src/transitsieve/phase5/run.py`:55–70).
- **Label gate on `phase5 decide`:** every label read is gated on `frozen_rankings` over all drawn batches (`src/transitsieve/phase5/run.py`:118–140, 213–225).
- **Guard and claim:** the replacement guard and the opening claim (`src/transitsieve/phase5/run.py`:143–163, 221–237).
- **True signals:** the true-signal definition (`src/transitsieve/phase5/run.py`:166–176).
- **Primary test:** the exact test, the interval and the four conclusions (`src/transitsieve/phase5/decide.py`:15–57).
- **Withheld-sector gate:** every arm in `arms_of` must have a frozen ranking, and the opening is recorded before any fetch (`src/transitsieve/phase3/withheld.py`:129–141).

The direct `evaluate` CLI path is **not** cleared. It is blocker E1 below. An earlier text recorded it as non-blocking because the pinned assent record would stop it. That record was not read, so that reasoning is withdrawn.

### Blockers

**[The sample](#the-sample)**

- **S1** `src/transitsieve/archive/tess_natural.py` (lines 120–122, 173): the stratum counts are printed before the rankings are frozen. Drop them from the printed counts, or seal them.
- **S2** `src/transitsieve/archive/tess_field.py` (`sample_record`): the strata could become public. Show that they cannot, or add a test that `stratum` and `split` are absent from the public record.
- **S3** `src/transitsieve/archive/tess_field.py` (`host_ok`): an injection could land on a TOI, planet or EB star. Show that `host_ok` excludes them, or add the exclusion at line 118 of `src/transitsieve/archive/tess_natural.py`.
- **S4** `src/transitsieve/archive/tess_natural.py` (line 96): Phase 3's reserve stars could enter the pool. Show that they are in `payload["stars"]`, or exclude them explicitly.
- **S5** `src/transitsieve/archive/tess_natural.py` (line 110) and `config/phase5-exclude-kic.txt`: Kepler stars could leak into the pool, either because they have no TIC row or because the KIC list is unproven.

**[The arms](#the-arms)**

- **A1** `diagnostics_of` in `src/transitsieve/blinding/run.py`: the diagnostic producer is not traced. The draft also does not state when a missing diagnostic stops the ranking and when it is counted as unmeasured.
- **A2** `scripts/phase5_choose_a_plus.py`: the truth join uses `(tic, signal)` and ignores the variant. Prove that no collision affected the selection, or fix the join and rerun. Then reconcile the result with `results/phase5-a-plus-choice-2026-12-26.json` and `config/a-plus-1.toml`.
- **A3** `src/transitsieve/arms/b.py` and `src/transitsieve/phase5/budget.py`: verify four things:
  - how `config/arm-b-p5-01-25.toml` and `config/arm-b-p5-26-50.toml` are bound to their ranges;
  - the boundary at batches 25 and 26;
  - the handling of a run of 40–49 batches;
  - the cap accounting across retries, resumes and drift calls.
- **A4** `preregistrations/phase5/2026-12-27.md`: the owner still has discretion over a model-name change and over an incomplete batch. Replace that discretion with fixed stop rules.

**[The evaluation](#the-evaluation)**

- **E1** `src/transitsieve/evaluate_tess/run.py` (`guard`, lines 49–79; `cmd_evaluate`, line 231) and `src/transitsieve/cli.py`:123: a direct `evaluate --sample tess/phase5 --open` call can read sealed labels without `frozen_rankings` or `Phase5Opening`. Its safety rests on unread ledger state. Reject `tess/phase5` in the Phase 3 guard, and admit it only through the guard that `open_and_decide` swaps in. Add a fixture test showing that the direct call raises before any sealed read.

**[The faster reading and the withheld sector](#the-faster-reading-and-the-withheld-sector)**

- **R4-1** `src/transitsieve/analysis/run.py` (`analyse_star`): `tess` files are not checked against the star's capped, non-withheld sectors.
- **R4-2** `src/transitsieve/records/store.py` and `src/transitsieve/analysis/read.py`: a long-lived store could go stale, and duplicate manifest items for one key would both be read.
- **R5-1** `src/transitsieve/phase3/withheld.py`:152: `rules.sectors` may be absent from the Phase 5 sample record, or may cover year 1 only.
- **R5-2** `src/transitsieve/archive/tess_field.py` (`sample_record`) and `src/transitsieve/phase3/withheld.py`:143: a missing `withheld` field would turn the withheld test into one with no data that still passes.

**[The preregistration](#the-preregistration)**

- **P1**: recompute the seven SHA-256 values, the identities of the catalogue tables, and the evaluator id `55129b31bbb6`.
- **P2**: reconcile the command sequence against `scripts/phase5-run.sh`. Include signing, both B ranges, drift calls and resume.
- **P3**: reproduce the sizing basis (0.215, 0.72, 8,000, 57, 26, 17, about 18 planet hosts) and the probability of reaching 40 and 50 batches.
- **P4**: reproduce the power table, with its seed, replication count, rounding rule, batch count, and the event it counts.
- **P5**: substantiate the ceiling at a 7% injection share from `results/phase5-rehearsal-2026-12-26.json` and `results/phase5-ceiling-2026-12-26.json`. Fix in advance that saturation is reported descriptively only.
- **P6**: reconcile the development, rehearsal and operational figures with their artifacts. Check the starting spend against the budget state.
- **P7**: define the final drift checkpoint for a run of 40 to 49 batches, and reserve its budget before evaluation calls begin.

### Decisions the owner must close before signing

| Decision | File | Recommendation |
|---|---|---|
| Model-name change during B (A4) | `preregistrations/phase5/2026-12-27.md` | Stop. No primary result is reported. |
| Batch incomplete after the fixed retries, or cap exhausted (A3, A4) | `preregistrations/phase5/2026-12-27.md` | Stop. No primary result is reported, and no batch is dropped or replaced. |
| Final drift check on a run of 40–49 batches (P7) | `preregistrations/phase5/2026-12-27.md` | Hold it after the last preselected batch, with its allowance reserved. If it is missed, report it as missing; primary eligibility is unchanged. |
| Saturation observed (P5) | `preregistrations/phase5/2026-12-27.md` | Report it descriptively. There is no redraw and no alternative analysis. |
| Ambiguous true-signal set (S3, A2) | `src/transitsieve/archive/tess_field.py`, `scripts/phase5_choose_a_plus.py` | Enforce disjoint injection hosts, and use a join that takes the variant into account. |
| Who may open labels (E1) | `src/transitsieve/evaluate_tess/run.py` | Only `open_and_decide`. Enforce this in code, not through ledger state. |

### Conditions for assent

All of the following are needed:

- each blocker above is closed by a cited file:line demonstration, a `script:<id>` run, or a change the table has reviewed;
- the decisions above are written into the draft as fixed rules;
- the draft names the new commit and the recomputed SHA-256 values.

Findings that cannot affect the result are listed in [Non-blocking findings](#non-blocking-findings). They do not hold up the freeze.

### Verdict

**REQUIRED CHANGES** for commit `1a13e6cfa789`. The table does not assent, and `preregistrations/phase5/2026-12-27.md` may not be signed at this commit.
