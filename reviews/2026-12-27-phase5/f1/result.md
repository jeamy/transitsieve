## Scope and commit

F1 reviews the pre-freeze changes for Phase 5, arm B against arm A+ on 30,000 new TESS stars, at snapshot `30135bece0c1`. The baseline is Run 1 at `1a13e6cfa789`, which ended in **REQUIRED CHANGES** (`reviews/2026-12-27-phase5/run-1/result.md`). The follow-up is limited to S1–S6, R5-1, R5-2, A1–A4, E1, R4-1, R4-2, and P1–P7. The change record is `reviews/2026-12-27-phase5/run-1/changes.diff`; `reviews/2026-12-27-phase5/notes.md` maps responses to items, and `reviews/2026-12-27-phase5/evidence-f1.md` supplies evidence from the owner’s record store. Closure is checked against the pinned files, not inferred from the response notes.

**Left out.** F1 carries forward Run 1’s clearance of the batch rule, the `phase5 decide` label gate, the replacement guard and claim, the true-signal definition, the primary test and confidence interval, the four conclusions, and the withheld-run gate (`reviews/2026-12-27-phase5/run-1/result.md`). It does not revisit the search, evaluator matching, arm B’s prompt, or injections reviewed in `reviews/2026-12-21-phase3/`, except where Phase 5 changes how those components are invoked or configured. The four fixed policies—one primary test, no catalogue enrichment, no fixed model version, and the spending cap—are not reopened; defects in their implementation remain in scope (`reviews/2026-12-27-phase5/run-1/result.md`).

## The sample

### Rows (S1–S6, R5-1, R5-2)

Each row reconciles the Run 1 ask in `reviews/2026-12-27-phase5/run-1/result.md` with the diff hunks in `reviews/2026-12-27-phase5/run-1/changes.diff`, the pinned code at `30135bece0c1`, and the tests in `tests/test_phase5_run.py`. The Run 1 blocker list (`reviews/2026-12-27-phase5/run-1/result.md`:519–523) names S1–S5; S6 is a blocker in the item table (`reviews/2026-12-27-phase5/run-1/result.md`:58) and is treated as blocking here.

| Item | Run 1 ask | Change at `30135bece0c1` | Status |
|---|---|---|---|
| S1 composition printed | Stop printing the drawn stratum counts before the rankings are frozen, or seal them; check stdout on an open fixture (`reviews/2026-12-27-phase5/run-1/result.md`:53, 519). | `reviews/2026-12-27-phase5/run-1/changes.diff`:508–516 (`src/transitsieve/archive/tess_natural.py`:135–137) drops `"drawn"` and `"without_tic_row"` from `select`'s summary dict, returning only pool-level counts: `pool`, `hosts_in_pool`, `left_out_kepler`, and `pool_sha256`. `test_the_selection_on_a_small_sky` (`reviews/2026-12-27-phase5/run-1/changes.diff`:670–706; `tests/test_phase5_run.py`:152–188) asserts `"drawn" not in said and "inj" not in str(said)` on an open fixture. | **closed** |
| S2 public record | Show that the public serializer `sample_record` cannot carry `stratum` or `split`, that each star names its withheld sector, and that the range covers both years (`reviews/2026-12-27-phase5/run-1/result.md`:54, 520). | `src/transitsieve/archive/tess_field.py`:138–156 (`sample_record` and `searched`) writes only `tic`, `sectors` (`list(s.sectors[:-1])`), `withheld` (`[s.sectors[-1]]`), and `tasks` (`[s.task]`) per star, with no `stratum` or `split`. `src/transitsieve/archive/tess_natural.py`:140–148 (`record_of`) sets `rules.sectors` to `[min(y[0] for y in years), max(y[1] for y in years)]`, and `reviews/2026-12-27-phase5/run-1/changes.diff`:518–523 (`src/transitsieve/archive/tess_natural.py`:163–164) enforces `withhold_last = true` in `cmd_natural`. `test_labels_and_the_public_record` (`tests/test_phase5_run.py`:40) checks the pinned `config/sample-tess-phase5.toml` record (`rules.sectors == [1, 26]`, no `"eb"`). | **closed** (see the note below on `tasks`) |
| S3 hosts | Trace catalogue vetoes and required TIC parameters through the exclusions and `host_ok`; test TOI, planet and EB stars and a row missing parameters (`reviews/2026-12-27-phase5/run-1/result.md`:55, 521). | `src/transitsieve/archive/tess_natural.py`:127–133 builds `hosts` by excluding `tess.excluded_hosts` (TOI, planets, binaries, ExoMiner++) and requiring `host_ok(rows.get(t))`. `src/transitsieve/archive/tess_field.py`:68–75 (`host_ok`) requires non-null `Teff`, `logg`, `rad`, `mass` and `Teff`/`logg` inside `CLARET_GRID` (`2300–12000 K`, `2.5–6.0`). `test_the_selection_on_a_small_sky` (`reviews/2026-12-27-phase5/run-1/changes.diff`:670–706; `tests/test_phase5_run.py`:152–188) tests TICs 101–104 (`confirmed`, `toi`, `eb`, `candidate`), TIC 124 (`rad = None`, kept as `field`), and TIC 123 (no row, left out). `tests/test_phase5_run.py`:23 checks every `inj` star is in `hosts` and a short host pool raises. | **closed** |
| S4 reserves | Reconcile the exclusion union with the complete earlier roster, reserves included (`reviews/2026-12-27-phase5/run-1/result.md`:56, 522). | `src/transitsieve/archive/tess_natural.py`:106–114 unions all TICs from every `Sample` in `cfg["exclude"]` and stops with `SystemExit` if any unlisted `Sample` exists in the store. `test_the_selection_on_a_small_sky` (`reviews/2026-12-27-phase5/run-1/changes.diff`:686, 703–706; `tests/test_phase5_run.py`:168, 185–188) verifies exclusion of reserve TICs 110–119 in `Sample tess/old` and refusal on an unlisted `Sample tess/forgotten` ("neither excluded"). `reviews/2026-12-27-phase5/evidence-f1.md` ("Rosters (S4, S5)") reports that the public `Sample` records contain every reserve and that no star has fetched, injected, or withheld files outside them. | **closed** (machine evidence) |
| S5 Kepler | Prove the KIC list is complete; do not equate "no TIC row" with "not Kepler"; resolve unclassifiable stars by a preregistered rule (`reviews/2026-12-27-phase5/run-1/result.md`:57, 523). | `reviews/2026-12-27-phase5/run-1/changes.diff`:444–478, 495–502 (`src/transitsieve/archive/tess_natural.py`:32, 45–53, 125–126) adds `KEPLER_FIELD = {"ra": (279.0, 303.0), "dec": (35.5, 53.0)}` and `kepler_status(row, kics)`, returning `"unknown"` when `row is None` or when `KIC` is absent inside `KEPLER_FIELD`, `"used"` when `int(row["KIC"]) in kics`, and `"clear"` otherwise; `select` keeps only `"clear"`. `test_the_selection_on_a_small_sky` (`reviews/2026-12-27-phase5/run-1/changes.diff`:688–703; `tests/test_phase5_run.py`:170–185) tests KIC 7 (TIC 120, used), KIC 8 (TIC 121, clear), TIC 122 (in Kepler field, no KIC, unknown), and TIC 123 (no row, unknown), asserting `left_out_kepler == {"unknown": 2, "used": 1}`. `reviews/2026-12-27-phase5/evidence-f1.md` confirms `config/phase5-exclude-kic.txt` equals the 5,040-star Kepler union, matches `exclude_kic_sha256`, and leaves out 20 unknown and 1 used star from a pool of 36,658. | **closed** |
| S6 order of sectors | Cite the ordering of `capped_sectors`; test unsorted input, more than six sectors, and a TIC that qualifies in both years (`reviews/2026-12-27-phase5/run-1/result.md`:58). | `src/transitsieve/archive/tess_field.py`:63–65 defines `capped_sectors` as `{t: tuple(sorted(s)[:max_n]) for t, s in by_tic.items() if len(s) >= min_n}`, and `src/transitsieve/archive/tess_natural.py`:35–42 (`pool_of`) uses `out.setdefault(t, s)` across `by_year` so the first qualifying year wins. `test_the_selection_on_a_small_sky` (`reviews/2026-12-27-phase5/run-1/changes.diff`:678, 699; `tests/test_phase5_run.py`:160, 181) supplies sectors `(13, 2, 5, 7, 1, 9, 4)` and asserts `got[121].sectors == (1, 2, 4, 5, 7, 9)`. `test_the_pool_takes_the_first_year_with_enough_sectors_and_caps_it` (`tests/test_phase5_run.py`:17) tests a star qualifying in both years and a star capped at six. | **closed** |
| R5-1 sector range | `rules.sectors` may be absent from the Phase 5 record or cover year 1 only (`reviews/2026-12-27-phase5/run-1/result.md`:351, 380, 544). | `src/transitsieve/archive/tess_natural.py`:140–148 (`record_of`) spans all configured years (`[1, 26]`), asserted in `tests/test_phase5_run.py`:40. `reviews/2026-12-27-phase5/run-1/changes.diff`:632–643 (`src/transitsieve/phase5/withheld.py`:26–33) refuses before opening if any star's withheld sector lies outside `sample.payload["rules"]["sectors"]`. `test_the_withheld_run_wants_a_withheld_sector_of_every_star` (`reviews/2026-12-27-phase5/run-1/changes.diff`:765–774; `tests/test_phase5_run.py`:247–256) tests withheld sector 20 against range `[1, 13]` and expects "nothing opens". | **closed** |
| R5-2 `withheld` field | A missing `withheld` field would make the withheld test pass with no data (`reviews/2026-12-27-phase5/run-1/result.md`:361, 381, 545). | `reviews/2026-12-27-phase5/run-1/changes.diff`:518–523 (`src/transitsieve/archive/tess_natural.py`:163–164) refuses `cmd_natural` unless `withhold_last = true`. `reviews/2026-12-27-phase5/run-1/changes.diff`:632–643 (`src/transitsieve/phase5/withheld.py`:31–32) requires a non-empty `withheld` list on every star, and `test_the_withheld_run_wants_a_withheld_sector_of_every_star` (`reviews/2026-12-27-phase5/run-1/changes.diff`:765–774; `tests/test_phase5_run.py`:247–256) verifies refusal on `tess/b`, where star 2 has no `withheld`. | **closed** |

Guard line verified for R5-1 and R5-2:

> `src/transitsieve/phase5/withheld.py`:     if not all(s.get("withheld") and all(first <= n <= last for n in s["withheld"]) for s in sample.payload["stars"]):

### Note, not a blocker

The public `tasks` field is `["inj"]` for an injected star (`tests/test_phase5_run.py`:46). This marks injection membership, not a catalogue stratum, and Run 1 asked only about `stratum`/`split` (`reviews/2026-12-27-phase5/run-1/result.md`:520). Injection has to be public to the injection step, and the arms see pseudonymised signals (`src/transitsieve/blinding/run.py`, see [The arms and the cap](#the-arms-and-the-cap)). This is recorded as N3 in [Non-blocking findings](#non-blocking-findings).

### Not read (Section 1)

None; all Section 1 items (S1–S6, R5-1, R5-2) were verified against `reviews/2026-12-27-phase5/run-1/changes.diff`, `src/transitsieve/archive/tess_natural.py`, `src/transitsieve/archive/tess_field.py`, `src/transitsieve/phase5/withheld.py`, `tests/test_phase5_run.py`, and `reviews/2026-12-27-phase5/evidence-f1.md`.

## The arms and the cap

### Rows

| Item | Run 1 ask | Change at `30135bece0c1` | Status |
|---|---|---|---|
| A1 diagnostics | Trace the producer of `diagnostics_of`. State in the draft when a missing diagnostic stops the ranking and when it counts as unmeasured (`reviews/2026-12-27-phase5/run-1/result.md`:527). | `src/transitsieve/blinding/run.py`:50–55 builds `PoolDiagnostics` from the public `Signal` payload only: `method`, `odd_even_sigma`, `secondary_sigma`, `centroid.significance_sigma`, `crowdsap`, `depth_ppm`, under the pseudonym. Plain indexing makes a missing key raise `KeyError`; a `None` value passes through as "could not measure", as the docstring says. Its input comes from `signals_of` (`src/transitsieve/blinding/run.py`:40–47), which reads `Signal` records from the public `RecordStore` and skips control variants without touching the sealed ledger. The draft wording is closed in `preregistrations/phase5/2026-12-27.md`:113–114 (see [The draft](#the-draft)). | **closed** |
| A2 truth join | Prove that no `(tic, signal)` collision affected the selection, or fix the join and rerun. Reconcile with `results/phase5-a-plus-choice-2026-12-26.json` and `config/a-plus-1.toml` (`reviews/2026-12-27-phase5/run-1/result.md`:528). | `scripts/phase5_choose_a_plus.py`:60–72 keys `true` by `(tic, "inj", signal)` for strict, injected `EvaluationRow` records of variant `inj`, and joins each `Signal` record on `(t, k[3], n) in true`, so `tess` and `inj` variants cannot collide. `reviews/2026-12-27-phase5/evidence-f1.md` ("The choice of A+") reports one task per star across the open samples and that all three choices were rerun with identical outputs except for the script digest. The `config/a-plus-1.toml` digest is verified under P1 in [The draft](#the-draft). | **closed** |
| A3 ranges and cap | Verify the range binding of `config/arm-b-p5-01-25.toml` and `config/arm-b-p5-26-50.toml`, the 25/26 boundary, a run of 40–49 batches, and cap accounting across retries, resumes and drift calls (`reviews/2026-12-27-phase5/run-1/result.md`:529–533). | **Range binding:** `config/arm-b-p5-01-25.toml`:4 sets `serves = [1, 25]` and `config/arm-b-p5-26-50.toml`:4 sets `serves = [26, 50]` (both with `cap_usd = 4.0`). `RunConfig.load` (`src/transitsieve/arms/b.py`:135–136) rejects any batch whose index falls outside `serves`. `test_the_first_and_last_batch_of_the_run_files` (`tests/test_phase5_run.py`:258–264) verifies `p5-1` and `p5-25` on the first config (rejecting `26, 50`) and `p5-26`, `p5-43`, and `p5-50` on the second (rejecting `25, 51`), and `tests/test_phase5_run.py`:67–69 exercises a 43-batch draw. **Cap accounting:** `src/transitsieve/phase5/budget.py` sets `CAP_USD = 110.0` (line 18); `spent` sums `ArmBCall.usd` over every run whose `ArmBPlan` batch matches `^p5(dev)?-[1-9][0-9]?$`. `admit` adds the run's remaining own cap and, for evaluation batches, `DRIFT_USD` (4.0) for each of `B/p5-drift-1..3` not yet booked, writing `Phase5BudgetStop` and raising if `total + reserve > CAP_USD` or if access is by subscription. `src/transitsieve/arms/b.py` calls `phase5.admit` before a run's first call whenever the ranking record is absent (including on resume). `src/transitsieve/arms/ledger.py` books one `ArmBCall` per call id, books calls that failed after sending at their worst case (`_ask` in `src/transitsieve/arms/b.py`:377–402), and reloads prior calls on resume, offsetting retries by `ledger.spoilt(what)` and reusing `held(cid)`. | **closed** |
| A4 owner's discretion | Replace discretion over a model-name change and an incomplete batch with fixed stop rules (`reviews/2026-12-27-phase5/run-1/result.md`:529). | `src/transitsieve/arms/b.py` `_ask`: on a Phase 5 batch a reply whose `model` differs from `provider/model` raises `ArmBError` ("Phase 5 stops") after the call is booked. `src/transitsieve/phase5/run.py`:36 pins `MODEL = "anthropic/claude-opus-5-5"` (matching both `config/arm-b-p5-01-25.toml` and `config/arm-b-p5-26-50.toml`), and `frozen_rankings` (`src/transitsieve/phase5/run.py`:119–150) refuses if any arm's ranking of any batch is missing, if A+ carries another rule digest than `A_PLUS_FILE`, if any arm's order is not exactly the batch's `PoolScore` signals, or if any non-estimated `ArmBCall` of the batches answered as another model than `MODEL`. All checks run before any label read. The draft stop rules are closed in `preregistrations/phase5/2026-12-27.md`:115–117, 125–127 (see [The draft](#the-draft)). | **closed** |

The two code lines that carry A4:

> `src/transitsieve/arms/b.py`:                raise ArmBError(f"{what}: FORUM reports the model {reply.model or 'without a name'}, not {label}: Phase 5 stops")

> `src/transitsieve/phase5/run.py`:        raise PermissionError(f"arm B was answered by {sorted(other)}, not by {MODEL} alone: no primary result")

### Cap and blinding

- **Cap.** The fixed policy is enforced as a hard pre-run check over all Phase 5 runs, development runs included. `reviews/2026-12-27-phase5/evidence-f1.md` reports 3.796506 USD booked so far over four `p5dev` runs, all 24 calls answered as `anthropic/claude-opus-5-5`. That leaves about 106.2 USD under `CAP_USD` before the 12 USD drift reserve.
- **Blinding.** A+ reads only public `Signal` fields (A1). Rankings are checked complete and frozen in `frozen_rankings` before evaluation. Nothing in the files read here opens sealed records before that point.

### Findings (non-blocking, for [Non-blocking findings](#non-blocking-findings))

- `src/transitsieve/phase5/budget.py` reserves drift money for a drift run only while its name is absent from `spent`. `spent` lists a run once its `ArmBPlan` exists, so a drift run that has planned but not finished drops its 4 USD reserve. Its later calls are still checked against its own cap at its next `admit`, so the 110 USD cap holds. Only the early allowance is weaker.
- `frozen_rankings` ignores calls marked `estimated` when checking the model name. Such calls carry no answering model, so this is consistent. The rule should be stated in the draft.

### Not read (Section 2)

None; all Section 2 items (A1–A4) were verified against `30135bece0c1`, `reviews/2026-12-27-phase5/evidence-f1.md`, and [The draft](#the-draft).

## The labels and the records

| Item | Run 1 ask | Change at `30135bece0c1` | Status |
|---|---|---|---|
| E1 | Reject direct Phase 5 evaluation before any sealed read, leaving the replacement guard used by `open_and_decide` as the only authorized route; test the rejection (`reviews/2026-12-27-phase5/run-1/result.md`:538). | `_evaluate` rejects the Phase 5 sample with exit code 2 before loading the method or dispatching to an evaluator (`src/transitsieve/cli.py`:116–132). The full regression test invokes `cli.main` both with and without `--open --split sealed` and fails if `SealedLedger` is constructed; it does not call `cmd_evaluate` directly (`tests/test_phase5_run.py`:224–233). In the TESS evaluator, `cmd_evaluate` checks the `tess/` prefix and split flags but does not exclude `tess/phase5`; it constructs `SealedLedger` and calls the Phase 3 `guard` for sealed splits. That guard takes no sample key. After the ordinary checks, `cmd_evaluate` reads sealed `HostRows` and `SampleLabel` for the supplied sample (`src/transitsieve/evaluate_tess/run.py`, `guard` and `cmd_evaluate`). | **Open** — add a sample-specific rejection at the start of TESS `cmd_evaluate`, before constructing `SealedLedger`, and add a direct-call regression test. The CLI test establishes rejection only at dispatch. The owner's current assent evidence does not establish a sample-level rejection, and no early label read is claimed (`reviews/2026-12-27-phase5/evidence-f1.md`, “Phase 3’s assent (E1)”). |
| R4-1 | Check that TESS inputs match the star’s capped, non-withheld sectors (`reviews/2026-12-27-phase5/run-1/result.md`:542). | `searched_sectors` maps stars carrying `withheld` to their searched sectors in the `Sample` record. When the star has an entry, `analyse_star` compares the sorted file-sector list with that list before `read_star`, rejecting missing, extra, or duplicate inputs (`src/transitsieve/analysis/run.py`:150–157, 184–189). The test rejects a missing sector, reaches the reader with the exact set, and rejects an added withheld sector (`tests/test_phase5_run.py`:200–206). The owner’s record-store check found no out-of-scope files for the 1,574 fetched Phase 3 evaluation stars (`reviews/2026-12-27-phase5/evidence-f1.md`, “The searched sectors”). | **Closed** for the sector comparison. The check is conditional on the row carrying `withheld`; the missing-field case is R5-2 in [The sample](#the-sample). |
| R4-2 | Prevent a stale store from appending a duplicate manifest key that the reader would then consume twice (`reviews/2026-12-27-phase5/run-1/result.md`:543). | `put` catches up on complete records under the file lock before looking up the key. An identical payload returns `exists`; a different payload raises `DigestConflict`. Neither path appends a record (`src/transitsieve/records/store.py`:91–112, 134–169). The two-store regression test exercises both cases and asserts that the key appears once in the manifest (`tests/test_phase5_run.py`:209–221). | **Closed** for prevention of new duplicates by already-open stores. This does not claim that the reader deduplicates existing data. |

The distinction at the evaluator boundary is the sample check: the CLI excludes Phase 5 by name, whereas the direct TESS evaluator accepts the broader namespace before proceeding to its ordinary guards (`src/transitsieve/cli.py`:116–132; `src/transitsieve/evaluate_tess/run.py`, `cmd_evaluate`):

> `src/transitsieve/evaluate_tess/run.py`:     if not sample_key.startswith("tess/"):

### Not read

The E1 and R4 hunks in `reviews/2026-12-27-phase5/run-1/changes.diff`, `src/transitsieve/analysis/read.py`, and the setup preceding line 200 of the R4-1 regression test in `tests/test_phase5_run.py`. These are reading omissions, not findings.

## The draft

### P1–P7 against the pinned draft, scripts, and evidence

All seven preregistration items in `reviews/2026-12-27-phase5/run-1/result.md`:549–555 were checked against these pinned files:

- the draft `preregistrations/phase5/2026-12-27.md`
- the scripts `scripts/phase5_size.py`, `scripts/phase5_power.py` and `scripts/phase5-run.sh`
- the results `results/phase5-size-2026-12-27.json`, `results/phase5-power-2026-12-27.json`, `results/phase5-ceiling-2026-12-26.json` and `results/phase5-rehearsal-2026-12-26.json`
- the owner's machine evidence `reviews/2026-12-27-phase5/evidence-f1.md`

| Item | Run 1 ask | Change at `30135bece0c1` | Status |
| --- | --- | --- | --- |
| P1 digests | Recompute the seven SHA-256 values, the catalogue table identities, and evaluator digest `55129b31bbb6` (`reviews/2026-12-27-phase5/run-1/result.md`:549). | `reviews/2026-12-27-phase5/evidence-f1.md` ("Digests (P1)") reports `evaluator_digest()` = `55129b31bbb6`. It reports `config/phase5-exclude-kic.txt` = `145342d920b07e385e11cc2fbf53f83b932be5595083f0e655af0b2d0a6a44dc`, which matches `exclude_kic_sha256` in `config/sample-tess-phase5.toml`. It also reports all seven config digests. Every value matches `preregistrations/phase5/2026-12-27.md`:28–35. Line 29 pins the TOI and planet tables to 18 December 2026 through `config/tess-catalogs.toml`. | **closed** |
| P2 commands | Reconcile the command sequence with `scripts/phase5-run.sh`, including signing, both B ranges, drift calls and resume (`result.md`:550). | `preregistrations/phase5/2026-12-27.md`:58–67 names `scripts/phase5-run.sh` and dossier template `b4421eecc379`. It names signing (`ReviewAssent phase5/tess-4`, `Preregistration phase5`) and the steps `fetch tess-natural`, `inject`, `analyse`, `phase5 draw`, `phase5 dossiers`, the A/A+/B rankings, `phase5 decide` and `phase5 withheld`. Line 34 names both B range configs (`config/arm-b-p5-01-25.toml`, `config/arm-b-p5-26-50.toml`). Lines 118–120 name the drift configs (`config/arm-b-p5-drift-1.toml` to `config/arm-b-p5-drift-3.toml`). Lines 123–124 cover resume. All of these match `scripts/phase5-run.sh`:10–27. | **closed** |
| P3 sizing | Reproduce the sizing basis and the probability of reaching 40 and 50 batches (`result.md`:551). | `scripts/phase5_size.py` runs 2,000 simulations with seed `20261227` and writes `results/phase5-size-2026-12-27.json`. The file gives `signals_per_star` `0.215` for field stars, `1.57` for eb and `0.72` for inj. It gives `expected_signals` `8008.6` (draft: 8,009) and `batches_p05_p50_p95` `[48, 56, 66]`. It gives `injected_star_signals_per_140` `26.4` (draft: 26) and `true_signals_per_140` `17.3` (draft: about 17). It gives `planet_hosts_in_natural_stars` `16.0` (draft: about 16). It gives `chance_of_50` `0.9045` and `chance_of_40` `0.9995`. These match `preregistrations/phase5/2026-12-27.md`:19–21, 49–51 and 102. | **closed** |
| P4 power | Reproduce the power table with seed, replication count, rounding rule, batch count and event definition (`result.md`:552). | `scripts/phase5_power.py` runs 4,000 simulations per cell with seed `20261227`, rounds with `np.rint`, and counts an event when `phase5.decide.sign_flip_p(d) < Fraction(5, 100)`. It writes `results/phase5-power-2026-12-27.json`. All nine cells in `preregistrations/phase5/2026-12-27.md`:87–94 match the JSON at two decimals (`0.04, 0.96, 0.91`; `0.05, 0.85, 0.78`; `0.04, 0.74, 0.63`). Lines 95–96 say the observed mean reaches 1 about half the time at true gain 1. The JSON `worthwhile` values are `0.499`–`0.521`. | **closed** |
| P5 saturation | Substantiate the ceiling from the rehearsal and ceiling JSONs, and fix that saturation is descriptive only (`result.md`:553). | This item has two parts. **(a) The rule.** Line 100 fixes the rule: "Its frequency is reported; it leads to no redraw and no other analysis." **(b) The figure.** See *The basis of the 5% figure* below this table. | **closed** for (a). **(b)** rests on an approximation and is non-blocking (N4 in [Non-blocking findings](#non-blocking-findings)). |
| P6 figures and spend | Reconcile the development, rehearsal and operational figures with their artifacts, and check the starting spend (`result.md`:554). | The rehearsal counts in `preregistrations/phase5/2026-12-27.md`:16–18 (A 14/12, A+ 20/12, B 20/20) match `results/phase5-rehearsal-2026-12-26.json`:6–50. So does the same-day overlap (`16` of `20`, line 121). The starting spend at line 129 (`3.80 USD`) matches `reviews/2026-12-27-phase5/evidence-f1.md` ("Arm B's bookings": `3.796506 USD` over four `p5dev` runs). | **closed** |
| P7 drift checkpoint | Define the final drift checkpoint for 40–49 batches and reserve its budget before evaluation calls (`result.md`:555). | `preregistrations/phase5/2026-12-27.md`:118–122 places the third drift check "after the last drawn batch, be it 50 or fewer". The draft states that a missed check is reported as missing and does not change the primary result. Line 130 reserves 4 USD for each remaining drift check before each batch. This matches `src/transitsieve/phase5/budget.py` (see [The arms and the cap](#the-arms-and-the-cap)). | **closed** |

### The basis of the 5% figure (P5, part b)

The draft chooses the ceiling row by the number of true signals per batch, not by the injection share:

> `preregistrations/phase5/2026-12-27.md`: (`results/phase5-ceiling-2026-12-26.json`, the row of 16.8 true signals; the shares in that file are those of the

The evidence for the figure runs as follows:

1. **Phase 5 batch.** `results/phase5-size-2026-12-27.json` gives `true_signals_per_140` = `17.3` (P3).
2. **Development mix.** In `results/phase5-ceiling-2026-12-26.json`, development stars at share `0.1` give `true_per_batch` = `16.77` and `B_fills_every_place` = `0.04975`.
3. **The 0.07 row does not apply.** At share `0.07` there are only `12.06` true signals per batch (fill rate `0.003`). That row does not describe a Phase 5 batch.
4. **The mapping.** The natural stars add true signals of their own (about 16 planet hosts, P3). For that reason the draft maps Phase 5 onto the development row with a similar number of true signals.

This mapping is reasonable, but no artifact tests it. It assumes that the chance of filling all 20 places depends on the number of true signals per batch and not on the mix of signals. The JSON has no row at 17.3. The next row up, at share `0.15`, has `23.7` true signals and a fill rate of `0.384`. So 5% probably understates the Phase 5 frequency somewhat. The JSON column also measures arm B only, while the draft says "an arm".

This does not block, for three reasons:

- Saturation enters no test.
- Line 100 makes saturation descriptive only.
- The draft says saturation can only make a gain look smaller.

An error in the 5% figure therefore cannot change or unblind the primary result. The finding and its recommendation stand as N4 in [Non-blocking findings](#non-blocking-findings).

### Draft wording for A1 and A4

This closes the draft-wording gaps left in [The arms and the cap](#the-arms-and-the-cap).

- **A1** (`preregistrations/phase5/2026-12-27.md`:113–114). A missing diagnostics record or a missing field stops the ranking. An unmeasured value is left empty, does not mark a signal as suspicious, and is counted.
- **A4** (lines 115–117 and 125–127). A call answered under another model name, or under no name, stops the run with no primary result. A drawn batch that is incomplete for any reason, including the cap, also yields no primary result. No batch is dropped or replaced once ranking has begun.

### Open decisions across all sections

`reviews/2026-12-27-phase5/run-1/result.md`:559–567 lists six owner decisions. All six are now fixed in `preregistrations/phase5/2026-12-27.md`:

- A4: a change of model name
- A3/A4: an incomplete batch or an exhausted cap
- P7: the final drift check on 40–49 batches
- P5: saturation
- S3/A2: the set of true signals
- E1: the path for opening labels

Section 4 finds no open choice in the draft that can change or unblind the primary result. Whether E1 is enforced is a question about the code. It is handled in [The labels and the records](#the-labels-and-the-records) and [Verdict](#verdict).

| Open decision | Source | Can it change or unblind the primary result? | Recommendation |
| --- | --- | --- | --- |
| Record the assent commit and the owner's signature at freeze | `preregistrations/phase5/2026-12-27.md`:35, 147–148 | **No.** This is the freeze step itself, and it happens before any star is drawn. | Fill these in, and write `ReviewAssent phase5/tess-4` and `Preregistration phase5`, only after an ASSENT. |
| Drift-reserve timing (N1) | `src/transitsieve/phase5/budget.py` | **No.** The 110 USD cap is checked at every `admit`. | Accept it, or state the weaker early allowance at line 130 of the draft. |
| Excluding `estimated` calls from the model-name check (N2) | `src/transitsieve/phase5/run.py`:119–150 | **No.** Every answered call is still checked. | Add one sentence to lines 115–117 of the draft. |
| Basis of the 5% saturation figure (N4) | `preregistrations/phase5/2026-12-27.md`:98–100; `results/phase5-ceiling-2026-12-26.json` | **No.** Saturation is descriptive only (line 100). | At line 98, add that the row is chosen by true signals per batch (17.3 against 16.8), that the figure is for arm B on development stars, and that it may be somewhat low. Alternatively, rerun the ceiling simulation with the Phase 5 mix. |

Section 4 adds no blocking finding.

## Non-blocking findings

### Findings

| # | Finding and source | Why it does not block | Recommendation |
|---|---|---|---|
| N1 | `src/transitsieve/phase5/budget.py` stops reserving 4 USD for a drift run once its `ArmBPlan` puts it in `spent`, even if the run has not finished. | This weakens only the advance allowance for drift. The 110 USD limit is still checked at every `admit`. A missed drift check is reported as missing and does not change the primary result (`preregistrations/phase5/2026-12-27.md`:118–130). | State at line 130 of the draft that the reserve covers only drift runs that have not yet been planned. Alternatively, keep the reserve until a drift run has finished. |
| N2 | `frozen_rankings` leaves calls marked `estimated` out of its model-name check (`src/transitsieve/phase5/run.py`:119–150). | Estimated charges for failed calls name no answering model. Every answered call is still checked ([The arms and the cap](#the-arms-and-the-cap)). | State this distinction beside the model-name stop rule in `preregistrations/phase5/2026-12-27.md`:115–117. |
| N3 | The public sample record shows injection membership through `tasks: ["inj"]` (`tests/test_phase5_run.py`:46). | This field is an operational tag, not a catalogue stratum. Run 1 asked only about `stratum` and `split` (`reviews/2026-12-27-phase5/run-1/result.md`:520). The arms see pseudonymised signals ([The sample](#the-sample); [The arms and the cap](#the-arms-and-the-cap)). | State in `preregistrations/phase5/2026-12-27.md` that `tasks` is public and that arm dossiers carry no TIC. |
| N4 | The 5% saturation figure rests on an untested mapping. Phase 5's 17.3 true signals per batch (`results/phase5-size-2026-12-27.json`) are matched to the development row with 16.77 true signals at share 0.1, whose fill rate is 0.04975 (`results/phase5-ceiling-2026-12-26.json`). The next row up, at 23.7 true signals, fills 0.384 of the time, so 5% is probably somewhat low. The figure also measures arm B only, while the draft says "an arm" (`preregistrations/phase5/2026-12-27.md`:98–100). | Saturation enters no test and is descriptive only (line 100). A wrong figure cannot change or unblind the primary result ([The draft](#the-draft), P5 part b). | At line 98 of the draft, state that the row is chosen by true signals per batch (17.3 against 16.8), that the figure is for arm B on development stars, and that it may be somewhat low. Alternatively, rerun the ceiling simulation with the Phase 5 mix. |

E1 is the one blocking item. It is recorded in [The labels and the records](#the-labels-and-the-records) and [Verdict](#verdict), not here. N1, N2 and N4 also appear as open decisions in [The draft](#the-draft).

### Not read

These are reading omissions, not findings.

- **Sample:** We did not read the S1–S6 and R5-1/R5-2 hunks in `reviews/2026-12-27-phase5/run-1/changes.diff`. We read the body of `kepler_status` in `src/transitsieve/archive/tess_natural.py` only as far as the tests exercise it.
- **Arms and cap:** None.
- **Labels and records:** We did not read the following:
  - the E1 and R4 hunks in `reviews/2026-12-27-phase5/run-1/changes.diff`
  - the evaluator guard in `src/transitsieve/evaluate_tess/run.py`
  - the reader in `src/transitsieve/analysis/read.py`
  - the full E1 fixture, beyond the CLI assertion at `tests/test_phase5_run.py`:230
  - the R4-1 and R4-2 regression tests

  The E1 row marks the limit of the demonstrated CLI fix. It does not report an observed sealed read.
- **Draft:** None.

## Verdict

**REQUIRED CHANGES** — `30135bece0c1`.

Do not sign `preregistrations/phase5/2026-12-27.md` or start the run until E1 is closed in the TESS evaluator. All other Run 1 items (S1–S6, R5-1, R5-2, A1–A4, R4-1, R4-2, P1–P7) are closed ([The sample](#the-sample), [The arms and the cap](#the-arms-and-the-cap), [The labels and the records](#the-labels-and-the-records), [The draft](#the-draft)); non-blocking items N1–N4 stand apart in [Non-blocking findings](#non-blocking-findings).

### Required change

- **E1 — reject `tess/phase5` at the evaluator boundary before any sealed read (`src/transitsieve/evaluate_tess/run.py`, `tests/test_phase5_run.py`, `preregistrations/phase5/2026-12-27.md`).**
  - **Defect and blinding effect:** `src/transitsieve/cli.py`:116–132 rejects `tess/phase5` at CLI dispatch, but `cmd_evaluate` in `src/transitsieve/evaluate_tess/run.py`:225–317 checks only `sample_key.startswith("tess/")` (line 229), constructs `SealedLedger(cache / "sealed")` (line 237), calls `guard` only for sealed splits (lines 238–244; `guard` at lines 48–77 takes no `sample_key`), and reads sealed `HostRows` and `SampleLabel` for `sample_key` (lines 260–264). A direct call to `cmd_evaluate` with `sample_key="tess/phase5"` therefore bypasses the CLI check and can reach sealed labels without passing through the Phase 5 replacement guard (`phase5 decide` / `open_and_decide`). The owner's evidence (`reviews/2026-12-27-phase5/evidence-f1.md`, "Phase 3's assent (E1)") relies on the existing `ReviewAssent tess-4` commit (`70f311a6005f574f598f1e48c1f630f3eebc9fcf`) rather than a sample-level rejection in `cmd_evaluate`.
  - **Fix:**
    1. In `src/transitsieve/evaluate_tess/run.py`:225–237, reject `tess/phase5` at the start of `cmd_evaluate`, before `SealedLedger` is constructed.
    2. In `tests/test_phase5_run.py`:224–233 (`test_the_general_evaluator_refuses_the_phase5_sample`), add a direct call to `evaluate_tess.run.cmd_evaluate` for `tess/phase5` asserting that it refuses before `SealedLedger` is constructed.
    3. Recompute `evaluator_digest()` (`src/transitsieve/evaluate_tess/run.py`:97–102 hashes all `*.py` files in `evaluate/` and `evaluate_tess/`) and update the pinned evaluator digest in `preregistrations/phase5/2026-12-27.md`:35.
