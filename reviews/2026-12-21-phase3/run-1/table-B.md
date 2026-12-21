# Table B, version 9 (run `rmxwsikc7cfb3f8cc`, task `review-phase3`, at `36dc9a2940ba`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 2, agent-1_

This is the Phase 3 freeze review of `transitsieve` at commit `36dc9a2940ba`. It covers the two frozen TESS methods, `tess-0` and `tess-4`, against `docs/transitsieve-phase3-tess-plan-2026-12-18.en.md` (§§ 3a, 6, 7 and P3.9) and `preregistrations/phase3/2026-12-20.md`. The review determines, for each method, whether the preregistration may be signed and the evaluation field drawn.

The review brief treats the `kepler-5` assent at `f81893def229` and the Phase 2 comparison assent at `617a5d352f5b` (`reviews/2026-12-17-phase2/followup/notes.md`) as closed. Phase 3 does not run arm C. Arm C, the Phase 2 evaluator `src/transitsieve/phase2/evaluate.py`, the Phase 2 batch deviations in `src/transitsieve/batch/`, and the Phase 2 report scripts are out of scope. The `kepler-5` configuration and behavior are in scope only as compatibility baselines, and `src/transitsieve/evaluate/` is checked for preservation, not reopened for review.

The brief limits this review to repository evidence and the stated owner evidence: the room does not run the analysis or inspect evaluation labels or sealed files. The evaluation field has not been drawn.

## Digests and frozen files

_section s2, revision 2, agent-2_

All five digests were recomputed in one JavaScript run, script:s171a9350, which read the files directly from the repository at `36dc9a2940ba`. An earlier attempt, script:s215e2de2, failed before hashing anything (`ReferenceError: TextEncoder is not defined`) and produced no values. The run is therefore cited only for what it computed, not for how the code computes its own digest.

### Observed against expected

| Digest | Expected (review brief) | Observed (script:s171a9350) | Bytes hashed | Agreement |
|---|---|---|---|---|
| SHA-256 of `config/method-tess-0.toml` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | 4356 | equal |
| SHA-256 of `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | 3977 | equal |
| SHA-256 of `config/sample-tess-eval.toml` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | 1904 | equal |
| Kepler evaluator digest (`src/transitsieve/evaluate/`) | `3b2e054370fe` | `3b2e054370fe` | see below | equal |
| TESS evaluator digest (`src/transitsieve/evaluate/` + `src/transitsieve/evaluate_tess/`) | `55129b31bbb6` | `55129b31bbb6` | see below | equal |

The three config hashes are full SHA-256 values. The two evaluator digests are the first 12 hex digits of SHA-256, as the brief defines them.

### How the two evaluator digests were constructed

Both digests hash one concatenated byte string. Each file contributes a label, then one NUL byte (`0x00`), then the file's bytes. The two constructions differ only in the label:

- **Kepler (`3b2e054370fe`).** The label is the bare file name. The files are those in `src/transitsieve/evaluate/`, in sorted order:
  `__init__.py` (94 B), `eligibility.py` (5674 B), `intervals.py` (929 B), `match.py` (5393 B), `references.py` (3491 B), `run.py` (20656 B).
- **TESS (`55129b31bbb6`).** The label is `<directory>/<name>`. The six `evaluate/` files come first, labelled `evaluate/__init__.py` … `evaluate/run.py`. They are followed by the files in `src/transitsieve/evaluate_tess/`, in sorted order: `evaluate_tess/__init__.py` (116 B), `evaluate_tess/references.py` (3682 B), `evaluate_tess/run.py` (17112 B).

The file sets match the directory listings at the pin: six files in `src/transitsieve/evaluate` and three in `src/transitsieve/evaluate_tess`, with the same byte sizes the script reports. All file names are ASCII, so JavaScript's default sort gives the same order as Python's `sorted`.

Because the Kepler digest still equals `3b2e054370fe`, the bytes of `src/transitsieve/evaluate/*.py` are the ones assented to in Phase 2. The Kepler evaluator is therefore unchanged, as the brief requires.

### Reliability of the computation

- The SHA-256 implementation was written for the sandbox. Its self-test on `"abc"` returned `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`, which is the standard test vector.
- The sandbox's `read()` returns text, so the script re-encodes it as UTF-8 (see #4185). A file with non-UTF-8 bytes, or a lossy decode, would have changed the hash. All five observed values equal the independently stated expected values, so no such loss occurred for these files.

### What this section does not establish

- **The code's own digest.** The repository computes its evaluator digest in `evaluator_digest()`, defined at `src/transitsieve/evaluate_tess/run.py` line 101. It is used at lines 77, 264 and 286. Matching the brief's construction shows that the brief's value is correct. It does not show that the function builds the same string: same file set, sorted order, `<directory>/<name>` label and NUL separator. That check belongs with the `--open` guard in [The evaluator and the sealed opening](#the-evaluator-and-the-sealed-opening).
- **The preregistration's printed values.** Whether `preregistrations/phase3/2026-12-20.md` prints these same five values is checked in [The preregistration](#the-preregistration).
- **`uv.lock`, `pyproject.toml` and `scripts/build-cuda.sh`.** These were not hashed. Their being unchanged since `617a5d352f5b` rests on the owner's statement in the brief.

## The science path of tess-0 and tess-4

_section s3, revision 2, agent-0_

### Method configuration comparisons

#### `config/method-tess-0.toml` against `config/method-kepler-5.toml`

Comparing every section of `config/method-tess-0.toml` (lines 1–73) against `config/method-kepler-5.toml` (lines 1–88) shows that only mission-adapter fields and comments differ:

| Section / Key | `config/method-kepler-5.toml` | `config/method-tess-0.toml` | Assessment |
|---|---|---|---|
| `name` | `"kepler-5"` | `"tess-0"` | Mission / version identifier |
| `mission` | `"Kepler"` | `"TESS"` | Mission adapter |
| `cadence` | `"long"` | `"2-min"` | Mission adapter |
| `[read] segment` | *(absent; defaults to `"quarter"`)* | `"sector"` | Mission adapter |
| `[read] quarters` / `sectors` | `quarters = [1, 17]` | `sectors = [1, 99]` | Mission adapter |
| `[read] quality_column` | *(absent; defaults to `"SAP_QUALITY"`)* | `"QUALITY"` | Mission adapter |
| `[read] quality_bitmask` | `1130799` | `17087` | Mission adapter (TESS default bitmask) |
| `[read] cadence_s` | *(absent)* | `120.0` | Mission adapter (checked against `TIMEDEL`) |
| `[preprocess] normalize` | `"median per quarter"` | `"median per sector"` | Label for per-segment normalization |
| `[measure] pixel_arcsec` | `3.98` | `21.0` | TESS plate scale |

All other keys are identical between the two files: `[read] flux` (`"PDCSAP_FLUX"`), `[preprocess]` (`clip_sigma_upper = 4.0`, `clip_iterations = 3`, `gap_days = 0.5`), `[detrend]` (`method = "biweight"`, `window_factor = 3.0`, `window_min_days = 2.0`, `edge_cutoff_days = 0.0`, `savgol_polyorder = 2`), `[variability]` (`periods_days = [0.1, 10.0]`, `window_fraction = 0.5`, `harmonics = 3`, `max_components = 10`, `min_snr = 20.0`), `[grid]` (`period_min_days = 0.5`, `period_max_days = 100.0`, `oversampling = 2.0`, `bls_oversample = 5`, `duration_min_hours = 1.0`, `duration_max_hours_fallback = 15.0`, `duration_cap_dcirc = 2.0`, `duration_max_duty = 0.25`, `durations_per_octave = 4`), and `[search]` (`objective = "likelihood"`, `k_max = 5`, `max_passes = 10`, `sde_threshold = 9.5`, `mask_buffer = 0.5`, `harmonics = [0.3333333333, 0.5, 2.0, 3.0]`, `harmonic_tolerance = 0.002`, `repeat_tolerance = 0.005`, `spectrum_block = 6667`, `spectrum_mad_floor = 0.5`, `harmonic_epoch_tolerance = 0.5`).

#### `config/method-tess-4.toml` against `config/method-tess-0.toml`

Comparing `config/method-tess-4.toml` (lines 1–68) against `config/method-tess-0.toml` (lines 1–73) shows that only the header comment, `name`, and `[search] sde_threshold` (with its inline comment) differ:

> `config/method-tess-0.toml`: name = "tess-0"
> `config/method-tess-4.toml`: name = "tess-4"
> `config/method-tess-0.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)
> `config/method-tess-4.toml`: sde_threshold = 11.0            # tess-4 (tess-0 and kepler-5: 9.5)

Every other key and value in `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[grid]`, `[search]`, and `[measure]` is byte-for-byte identical.

### Kepler compatibility in the read and search path

In `src/transitsieve/analysis/read.py`, the TESS adapters are gated on the new `[read]` keys so a Kepler method without them executes the unchanged Kepler path:

- `PRODUCT` (lines 25–26) adds `"tess": "tess_spoc_lc"` and `"inj": "tess_inj_lc"` without altering `"dr25"`, `"inj1"`, `"inj2"`, or `"inj3"`.
- `files_of()` (lines 52–55) adds the `"tess"` (`f"tess/lc/{kic}/"`) and `"inj"` (`f"tess/inj/{kic}/"`) key prefixes while keeping `"dr25"` (`f"lc/{kic}/"`) and the fallback `f"{variant}/{kic}/"`.
- `read_star()` (lines 58–114) defaults every new key to its Kepler value when absent:
  - `seg = r.get("segment", "quarter")` (line 61), reading `r["quarters"]` and the FITS header `QUARTER` (lines 62, 73).
  - `quality_col = r.get("quality_column", "SAP_QUALITY")` (line 65).
  - `cadence_s = r.get("cadence_s")` (line 66); the `TIMEDEL` check (`abs(float(hdr["TIMEDEL"]) * 86400 - cadence_s) > 1e-3`, line 75) runs only when `cadence_s is not None`.
  - The cuts record keys `f"{seg}s_dropped"` and `f"{seg}s_used"` remain `"quarters_dropped"` and `"quarters_used"` for Kepler, and `Series.quarter` stores the segment index in both missions.

### CUDA BLS kernel and sieve-trace replay

- **CUDA interface (`src/transitsieve/analysis/cuda.py`):** `library()` (lines 13–33) loads `bls.so` and binds `bls_v2` and `bls_check`. `spectrum()` (lines 40–78) shifts times to `times = t - epoch` in `float64`, computes `weights` and `flux = (y - np.median(y)) * weights`, and sums `total_y = np.cumsum(flux)[-1]` and `total_w = np.cumsum(weights)[-1]` in cadence order to match the reference C routine (lines 55–57). For each block in `plan.blocks`, it computes `step = durations.min() / oversample` and `widths = np.floor(durations / step + 0.5).astype(np.int32)` before calling `lib.bls_v2(...)`.
- **CUDA kernel launch (`src/transitsieve/analysis/bls.cu`):** `bls_span()` (lines 229–287) launches `fit_periods<true>` (likelihood) or `fit_periods<false>` (SNR) with `warps = 4` (`warps * 32` threads per block, one warp per trial period, `grid = (n + warps - 1) / warps`, lines 238, 265, 268–278). Histograms are `double2` (`FP64`) in dynamic shared memory when `4 * per_hist <= blk_shared && 8 * per_hist <= sm_shared` and global memory otherwise, with allocation-retry backoff (`batch = std::max(1, batch / 2)`, line 256). `bls_v2()` (lines 289–363) splits sorted trial periods at the 8-warps/SM shared-memory boundary so short periods stay in shared memory while longer periods use global memory.
- **Sieve trace (`src/transitsieve/analysis/search.py`):** `sieve()` (lines 147–209) accepts an optional `trace: dict | None = None`. When supplied, it records the starting `threshold` (line 155), each accepted or repeat peak's `candidate`, `index`, `repeat`, `count`, and SHA-256 `mask` of packed `keep` bits (lines 193–195), and the stopping `stop_sde`, `stop` reason, and `passes` (lines 185–186, 204–207). Because a higher `sde_threshold` (such as `tess-4`'s `11.0`) stops at the first peak below that threshold while all preceding masks and peaks are identical to the lower-threshold (`tess-0`'s `9.5`) run, recording this trace is consistent with exact threshold replay in `src/transitsieve/analysis/trace.py`.

### Owner-reported parity evidence (not executed by the room)

The room cannot run the analysis or GPU tests. The review brief cites two owner statements as execution evidence:
- Commit `3384b03`: the rewritten `bls.cu` kernel produces records identical to the stored CPU records on the four `kepler-5` stars of `sample-40` and matches Astropy to `2e-13` in the GPU tests.
- Commit `3aa661d`: after the TESS adapters, the same Kepler gate is again 4 of 4 identical and the replay of the injection fixtures is 24 of 24 identical.

Code inspection of `config/method-kepler-5.toml`, `config/method-tess-0.toml`, `config/method-tess-4.toml`, `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/search.py`, `src/transitsieve/analysis/cuda.py`, and `src/transitsieve/analysis/bls.cu` is consistent with those claims.

## The evaluator and the sealed opening

_section s4, revision 2, agent-1_

### Evaluator and reference positives

At `36dc9a2940ba`, I did not obtain the repository contents needed to verify `src/transitsieve/evaluate_tess/run.py` or `src/transitsieve/evaluate_tess/references.py`. The review brief specifies strict and alias matching and eligibility of at least three observed events, expected SNR of at least 10, and duration of at most 30 hours. These are acceptance criteria, not verified behavior. The remaining check is to trace both match paths, verify where the reference positives come from and which enter the evaluation, and confirm that the three eligibility boundaries are inclusive and apply to both match paths as prescribed by `preregistrations/phase3/2026-12-20.md`.

### `--open` on `sealed` and `reserve`

The table separates the requirements in the review brief from observed results. Neither split’s guard has been verified at the pin.

| Condition required for each split | Source to inspect at the pin | Observed result |
|---|---|---|
| A `ReviewAssent` covers the method being opened and the running build. | `src/transitsieve/evaluate_tess/run.py`, `--open` path; `src/transitsieve/evaluate/run.py`, `build_differs` | Not verified for either split. |
| A `Preregistration phase3` record holds the SHA-256 of the actual preregistration file. | `src/transitsieve/evaluate_tess/run.py`, `--open` path; `preregistrations/phase3/2026-12-20.md` | Not verified for either split. |
| The preregistration names the SHA-256 of the method being opened. | `src/transitsieve/evaluate_tess/run.py`, `--open` path; `preregistrations/phase3/2026-12-20.md`; `config/method-tess-0.toml`; `config/method-tess-4.toml` | Not verified for either split. |
| The preregistration’s evaluator digest equals `evaluator_digest()` on the running code. | `src/transitsieve/evaluate_tess/run.py`, `evaluator_digest` and the `--open` path; `preregistrations/phase3/2026-12-20.md` | Not verified for either split. Recomputing the digest alone would not demonstrate that the guard enforces it. |
| The same method and split cannot be opened a second time. | `src/transitsieve/evaluate_tess/run.py`, opening lookup and claim reached from `--open` | Not verified for either split. |
| Every curve is analysed before the opening is claimed, and the claim succeeds before any label is read. | `src/transitsieve/evaluate_tess/run.py`, control flow from analysis-completion checks through the claim to the first label access, including calls to `src/transitsieve/evaluate_tess/references.py` | Not verified for either split. Both ordering boundaries need to be established from the call path. |

**Open review decision — recommendation:** Do not assent for either method on the strength of this section. Complete the source inspection for both splits and record the enforcing function or line and observed behavior for each condition. This is a review-evidence gap, not a finding that either implementation is defective.

## The evaluation field and injections

_section s5, revision 2, agent-2_

### What was read

This section rests on four files read at `36dc9a2940ba`:

- `src/transitsieve/archive/tess_field.py`, whole (267 lines);
- `config/sample-tess-eval.toml`, whole (31 lines);
- `src/transitsieve/controls/tess_inject.py`, lines 1–281 of 290;
- `src/transitsieve/controls/transforms.py`, whole (79 lines).

Two searches support the withheld-sector checks. The word "withheld" occurs in no file under `src/transitsieve/controls/*.py`, and "withhold" occurs in no file under `src/transitsieve/analysis/*.py`.

Two files were not read: `src/transitsieve/controls/run.py` and `src/transitsieve/archive/tess.py`. Where a conclusion depends on them, the text says so.

### The withheld last sector

**The configuration.** `config/sample-tess-eval.toml` turns the rule on and sets the sector bounds:

> `config/sample-tess-eval.toml`: withhold_last = true

> `config/sample-tess-eval.toml`: min_sectors = 3     # decided 19 December 2026; with the last withheld, at least two are searched

> `config/sample-tess-eval.toml`: max_sectors = 6     # the CVZ cap: a star's first six sectors of the year, the withheld one among them

**The cap and the withheld sector.** The cap is applied when the sample is drawn, in `capped_sectors` (`src/transitsieve/archive/tess_field.py`). It keeps the first `max_n` sectors by sector number. The withheld sector is therefore the last of the *capped* sectors, not the last sector the star has in the year. This matches the module docstring and the comment on `max_sectors`.

**The public record.** `searched()` names the withheld sector apart from the searched ones:

> `src/transitsieve/archive/tess_field.py`:     return {"tic": s.tic, "sectors": list(s.sectors[:-1]), "withheld": [s.sectors[-1]]}

`sample_record` applies `searched()` to every drawn star, reserve included. It also copies `withhold_last` into `rules`. The public `Sample` record therefore names each star's withheld sector, as the brief requires.

**Not fetched.** `cmd_field` builds its fetch list from the searched sectors only, and only for non-reserve stars:

> `src/transitsieve/archive/tess_field.py`:         want = {s.tic: set(s.sectors[:-1] if cfg.get("withhold_last") else s.sectors) for s in keep}

> `src/transitsieve/archive/tess_field.py`:         items = [it for it in tess.plan(scripts, set(want)) if it.sector in want[it.tic]]

**Not searched.** The analysis reads `ManifestItem`s; `tess_inject.py` reaches them through `files_of(store, tic, variant)`. The withheld sector's file is never fetched, so it has no `ManifestItem` and the analysis cannot read it. This holds as long as nothing fetches that file before the rankings are frozen. Two facts support that:

- No analysis or controls module mentions withholding, per the two searches above.
- The only fetch path in `cmd_field` is the one quoted above.

The later fetch by `phase3/withheld.py` is checked in [The withheld-sector test and the Gaia gate](#the-withheld-sector-test-and-the-gaia-gate).

**Result:** consistent with plan section 6 and the brief.

### Scrambled controls need four searched sectors

`pools()` subtracts the withheld sector before counting a star's sectors toward the `scr` pool. The subtraction is the `withheld` argument, which `cmd_field` sets to `1 if cfg.get("withhold_last") else 0`:

> `src/transitsieve/archive/tess_field.py`:         "scr": sorted(t for t in free if len(sectors[t]) - withheld >= 4),  # four searched sectors

**Result:** with the cap at 6, an `scr` star has 5 or 6 capped sectors, and so 4 or 5 searched ones.

`tess_order` in `src/transitsieve/controls/transforms.py` permutes only the star's own sectors and leaves no sector in place. It refuses fewer than two sectors (`raise ValueError("a scrambled control needs at least two sectors")`). The four-sector requirement is enforced at the draw, not in the transform. Nothing in the transform could bring back the withheld sector, because `scramble` uses only the quarters present in the `Series`. The call site that draws the order (`controls/run.py`) was not read; see non-blocking item N3 below.

### Exclusions

**The configured list.**

> `config/sample-tess-eval.toml`: exclude = ["tess/dev-pilot", "tess/dev-threshold", "tess/short-inj", "tess/smoke", "tess/inject-fixture",

> `config/sample-tess-eval.toml`:            "tess/inject-fixture-short"]

This covers all three exclusions the brief asks for:

- the development field (`dev-pilot`, `dev-threshold`);
- the short-transit set (`short-inj`);
- the fixtures (`smoke`, `inject-fixture`, `inject-fixture-short`).

**How it is enforced.** `cmd_field` reads each named `Sample` record and aborts if one is missing:

> `src/transitsieve/archive/tess_field.py`:                 raise SystemExit(f"the sample {k} to exclude is not recorded")

`draw()` seeds `taken` with the union of those stars' TICs, so no excluded star can enter any stratum. Because the draw refuses a missing record rather than skipping it, an exclusion cannot silently lapse.

**Not checked here.** Whether these six keys are exactly the samples recorded in development depends on the development records, which the room cannot see. The preregistration's list is compared in [The preregistration](#the-preregistration).

**No magnitude limit.** The configuration states that there is no magnitude limit (decision 10), and no magnitude filter appears in `pools()` or `draw()`.

### Strata

**Fractions.** The `[fractions]` table gives:

| Stratum or share | Fraction |
|---|---|
| `inj` | 0.30 |
| `confirmed` | 0.05 |
| `eb` | 0.10 |
| `field` | 0.30 |
| `toi` | 0.05 |
| `inv` | 0.05 |
| `scr` | 0.05 |
| `reserve` | 0.10 |

These sum to 1.00. `stratum_sizes` enforces the sum to 1e-9 and splits `stars = 1750` with `largest_remainder`.

**Draw order.** The strata are drawn in the order of `STRATA` (`confirmed, toi, eb, inj, scr, inv, field`), each from the stars no earlier stratum took.

**Pool definitions.** These are in `pools()`:

- **`confirmed`:** any TOI row with TFOPWG CP or KP.
- **`toi`:** PC and not confirmed.
- **`eb`:** in the EB catalogue minus `known` (TOI or confirmed host).
- **`inj`, `scr`, `inv`, `field`:** drawn from `free = stars - excluded`, where `excluded` is `tess.excluded_hosts` (`archive/tess.py`, not read). The docstring describes it as no TOI, no confirmed planet, no catalogued EB and no ExoMiner++ candidate.
- **`inj` host requirements:** `host_ok` also requires TIC Teff, logg, rad and mass inside `CLARET_GRID` (Teff 2300–12000 K, logg 2.5–6.0), and a radius below `inj_max_radius` if set. `config/sample-tess-eval.toml` sets no `inj_max_radius`, so no radius cut applies to the evaluation field.

**Shortfalls.**

> `config/sample-tess-eval.toml`: take_all_if_short = ["confirmed", "toi"]  # the shortfall is reported

Any other short pool raises `ValueError` and stops the draw. The shortfall is printed in a terminal line (`say(pools=..., shortfall=short)`). It is not written into the public `Sample` record. See item N1 below.

**Sealed labels.** Stratum, split and catalogue rows go only to the sealed ledger, as `SampleLabel`, `SplitAssignment` and `HostRows` at `tess/eval/<tic>`, written once inside `if held is None`.

**What the public record reveals.** The public record carries the `tasks` list. That list reveals `inj`, `inv` and `scr` membership. It does not separate `confirmed`, `toi`, `eb` and `field`, which all get `tess`. The module docstring accepts this because the file paths (`inj/<tic>/`) show it anyway. The labels that matter for the evaluation (the astrophysical strata) remain sealed.

### Split

**Configuration.**

> `config/sample-tess-eval.toml`: sealed = 1.0

**How the split is drawn.** In `draw()`, each stratum is ordered by its own stream, `eval/split/<stratum>`. The reserve takes `int(round(len(members) * 0.10))` of the stratum, and the rest is sealed. Each stratum's draw uses its own stream, `eval/draw/<stratum>`, from the public `master_seed`.

**The reserve is never fetched.** `keep = [s for s in drawn if s.split != "reserve"]`.

**Write-once.** A second run refuses in two cases:

- a different configuration SHA-256 (`"the sample {name} was drawn with another configuration; a draw is written once"`);
- a differing record from the same configuration.

**Result:** consistent with the brief.

### Injections only on searched sectors

`cmd_inject` (`src/transitsieve/controls/tess_inject.py`) injects into `files_of(store, tic, "tess")`, the `ManifestItem`s of the star's fetched SPOC files. The withheld sector was never fetched, so it is never injected.

The period range is limited by the span of the same files. `period_range` caps the upper end at `period_span_fraction` × (t_end − t_start) of the fetched data. Both the transit train and the "three transits fit" rule therefore refer to searched data only.

The per-host check `len(sectors) < int(cfg.get("min_sectors", 1))` counts fetched sectors only.

**Result:** consistent. One condition: the injection must run before any withheld-sector fetch. If `phase3/withheld.py` later fetches the withheld file under the same `tess` variant, a rerun of `cmd_inject` would hit `"a rerun drew other values than the sealed ones"` and abort. It would not inject silently. This is safe either way.

### No injected value in a public record at full precision

The parameters go only to the sealed ledger, as `Injection` `<sample>/<tic>/inj` with `i_period`, `i_epoch`, `i_dur`, `i_depth`, `i_dor`, `i_ror` and `i_b`, together with the seed (`InjectionSeed`).

The public records contain:

- **`InjectItem`:** `tic`, `variant`, `config_sha256`, `commitment` (the `digest` of the sealed payload, which includes a 16-byte random nonce), and the source and injected file SHA-256s.
- **`InjectDraw`:** `hosts`, `config_sha256`, `seed_commitment` (SHA-256 of seed and nonce), and, if any, `skipped_injected_by_another_sample`.

None of these carries a parameter. The terminal line prints only counts and `config_sha256[:12]`.

`cmd_inject_check` prints eligibility and match tallies "with no parameter shown", per its docstring. Its output lines beyond line 281 were not read.

**One remaining channel: the injected files' bytes.** The injected FITS files can be fetched by the operator, and their bytes encode the transit. This is inherent to flux-level injection and is outside "public record". The `ManifestItem` for `tess/inj/<tic>/<file>` carries only path, SHA-256, size, sector and cadence.

**Result:** consistent with the brief.

### Non-blocking items for the list in [Non-blocking findings](#non-blocking-findings)

- **N1. The shortfall is not in the public record.** In `src/transitsieve/archive/tess_field.py`, `cmd_field` reports the `confirmed`/`toi` shortfall only on stdout. `sample_record` does not store it. The `config/sample-tess-eval.toml` comment says "the shortfall is reported". A count by stratum is not a per-star label.
  - *Recommendation:* the operator keeps the printed `shortfall` line with the draw log, or a later commit adds it to the record. This does not touch the frozen files.
- **N2. Reserve stars' TICs are public.** In `src/transitsieve/archive/tess_field.py`, `sample_record` lists every drawn star, reserve included, with sectors and task. Whether a star is reserve or sealed is not stated (`SplitAssignment` is sealed), but it can be inferred from which files are fetched. This follows the documented design ("the file paths show anyway") and reveals no stratum among the `tess` strata.
- **N3. The four-sector rule is not enforced at the transform.** In `src/transitsieve/controls/transforms.py`, `tess_order` enforces two sectors, not four. The four-sector rule lives only in `pools()`. `controls/run.py`, the call site, was not read.
  - *Recommendation:* a reader of group 7 or the owner confirms that the scramble is drawn on the `Series` of the fetched sectors only. No change is required for the evaluation field, whose `scr` pool already guarantees four searched sectors.

**No blocking finding in this group.**

## The batches and the arms

_section s6, revision 1, agent-1_

Check `phase3/eval_batches.py` for preregistration gating, redraw refusal, star-whole batches of 140–198 signals, the named streams, and sealed star identities versus public counts; check the `tess/` key prefix in `arms/a.py`. Trace `arms/b.py`, `phase3/budget.py` and both evaluation Arm B configs t

## The decision

_section s7, revision 2, agent-1_

### Decision rule and opening order

The decision rule at `36dc9a2940ba` remains unverified. The review brief specifies the checks below; it does not establish that the implementation passes them.

| Check | Pinned sources and evidence needed |
|---|---|
| **Reuse of Phase 2’s decision** | In `src/transitsieve/phase3/decide.py`, identify the imported `decide` and its call site. Trace the inputs and show how the returned decision is combined with the Phase 3 gates. Compare that combination with “Reference positives, the measure and the decision” in `preregistrations/phase3/2026-12-20.md`. This checks the Phase 3 call site without reopening Phase 2. |
| **Minimum gain of 16** | Compare the gain calculation and comparison in `src/transitsieve/phase3/decide.py` with the preregistered measure in `preregistrations/phase3/2026-12-20.md` and the success criterion in `scripts/power_phase3.py`. Verify that all three use the same comparison and unit of gain, and that exactly 16 clears this gate while 15 does not. |
| **Per-batch injection gate** | In `src/transitsieve/phase3/decide.py`, identify the batch iteration, the inputs and threshold for each batch, and how a failing batch affects the final decision. Compare with `preregistrations/phase3/2026-12-20.md`; a pooled result is not evidence that each batch passed. Check whether `scripts/power_phase3.py` models this gate or reports power for a narrower criterion, and distinguish the two if so. |
| **All sixteen rankings recorded as opened before label access** | In `src/transitsieve/phase3/decide.py`, identify where the sixteen rankings are enumerated and where their opening is recorded. Trace the decision entry point through that write to the first label read, including any label access in helpers. Show that the record covers all sixteen expected rankings, not just sixteen entries, and that a failed write cannot lead to a label read. Neither the recording site nor this ordering has been verified. |

**Open review decision — recommendation:** Withhold assent for both methods until the pinned source inspection records the enforcing function or line and the observed result for each check. This is a review-evidence gap, not an identified defect in `src/transitsieve/phase3/decide.py`.

## The withheld-sector test and the Gaia gate

_section s8, revision 2, agent-2_

### What was read

This section rests on three sources read at `36dc9a2940ba`:

- `src/transitsieve/phase3/withheld.py`, whole (181 lines);
- `src/transitsieve/phase3/gaia.py`, whole (149 lines);
- `preregistrations/phase3/2026-12-20.md`, lines 181–210 (sections "The withheld-sector test" and "The Gaia gate").

Five helpers were called but not read:

- `src/transitsieve/analysis/measure.py` (`measure`, which supplies `events`, `single_events[*].cadences`, `depth_ppm`, `depth_err_ppm` and `centroid.significance_sigma`);
- `src/transitsieve/records/sealed.py` (whether `SealedLedger.put` refuses an overwrite);
- `src/transitsieve/archive/tess.py` (`key`, `plan`, `check_lc`);
- `src/transitsieve/archive/fetch.py`;
- `src/transitsieve/cli.py` (the `phase3 withheld` and `phase3 gaia` commands).

Where a conclusion depends on one of these, the text says so. Nothing in this section was executed. It is code inspection only.

### The withheld-sector test (`src/transitsieve/phase3/withheld.py`)

#### The rankings must be frozen, and the opening record comes first

`run()` first loads the `Ranking` records for arm A and arm B of every named batch. It refuses if any is missing:

> `src/transitsieve/phase3/withheld.py`:                 raise PermissionError(f"the ranking {arm}/{name}/{b}/{template} is not frozen: no withheld sector opens")

It then hashes each order. It writes the opening record, or checks it, before the `Sample` record is read and before `client()` opens any connection:

> `src/transitsieve/phase3/withheld.py`:         sealed.put("WithheldOpening", key, {"method": sha, "template": template, "rankings": digests})

> `src/transitsieve/phase3/withheld.py`:         raise PermissionError("the withheld sectors were opened for other rankings")

**Result:** consistent with the preregistration ("an opening record with their digests first", line 184) and with plan section 6. The record is keyed `<sample>/<method>`, so each method has its own opening. A rerun on the same rankings is allowed and proceeds. Whether that rerun overwrites a `WithheldRow` depends on `SealedLedger.put` (not read); see N-W2.

#### The shortlist

`shortlist(orders, top=TOP)` with `TOP = 20` takes `order[:20]` of each arm. It unions the two arms per pseudonym and is applied per batch.

**Result:** consistent with "every signal in the first 20 of arm A or arm B of each evaluation batch" (preregistration line 184).

#### Fetching the withheld sector apart from the searched files

Withheld files are keyed apart from the searched ones:

> `src/transitsieve/phase3/withheld.py`:                     k = tess.key("withheld", tic, it.rel.rsplit("/", 1)[1])

The `"tess"` variant's `files_of()` lists only the prefix `tess/lc/<tic>/` (`src/transitsieve/analysis/read.py`, lines 52–55; see [The science path of tess-0 and tess-4](#the-science-path-of-tess-0-and-tess-4)). A withheld file fetched here therefore never enters a later search or `phase3/gaia.py`'s `refine_signal`, which also uses `files_of`. That holds provided `tess.key("withheld", …)` produces a key outside `tess/lc/` (`archive/tess.py`, not read; the module docstring states `tess/withheld/<tic>/<file>`).

The sectors fetched are restricted to those the public `Sample` names as withheld (`it.sector in withheld.get(it.tic, [])`).

**Injected curves.** For an injected curve, the sealed `Injection` record is applied to the withheld bytes with the same `injected_bytes` used for the searched sectors. The result is written under `withheld/inj/<tic>/`. This matches the preregistration's "positive control of the test itself" (line 186).

#### The four outcomes against the preregistered rule

`outcome()` is pure and uses `DETECT_SIGMA = 3.0`, `CENTROID_SIGMA = 3.0` and `MIN_COVERAGE = 0.5`:

| Preregistration (lines 189–195) | Code in `outcome()` / `covered_events()` | Agreement |
|---|---|---|
| **insufficient coverage**: no predicted event with half its expected in-transit cadences | `covered == 0`, where `covered_events` counts events with `e["cadences"] >= MIN_COVERAGE * expected` and `expected = duration_days / cadence_days` | equal; the boundary at exactly half counts as covered |
| … or the withheld data cannot show the searched depth at 3 sigma | `searched_depth_ppm / depth_err_ppm < DETECT_SIGMA` | equal |
| **plausible neighbouring source**: dip ≥ 3 sigma and centroid shift ≥ 3 sigma | `depth_ppm / depth_err_ppm >= DETECT_SIGMA` and `centroid_sigma >= CENTROID_SIGMA` | equal, both inclusive |
| **reproduced on target**: dip ≥ 3 sigma without such a shift | same dip test; centroid below 3 sigma **or `None`** | equal, apart from the `None` case (N-W1) |
| **covered but missing dip** | every remaining case, including `depth_ppm is None` | equal |

Beyond the preregistration's four outcomes, the code adds a few cases:

- A missing or non-positive depth error is classed as "insufficient coverage", as is a missing searched depth. This is the conservative direction.
- A shortlisted star with no withheld sector is "not applicable". With `min_sectors = 3` in `config/sample-tess-eval.toml`, every evaluation star has one.
- A withheld file that cannot be fetched gives "insufficient coverage" with `reason = "withheld sector not available"`. It is never counted as a miss.

The cadence for the coverage test comes from `method["read"]["cadence_s"]` (120 s for both frozen methods).

#### Sealed rows, public counts

Each row (with `tic`, `variant`, `signal`, `batch` and `arms`) goes to `sealed.put("WithheldRow", …)`. The public `WithheldResult` holds the method SHA-256, the sample key, the template, the batch names, `top`, the three rule constants, and the `counts` keyed `<arm>/<variant>/<outcome>`. It names no TIC, pseudonym or ephemeris.

**Result:** consistent with "Counts by method, arm, curve kind and outcome are reported; the rows stay sealed" (line 196). The method is carried by the record key and the `method` field.

### The Gaia gate (`src/transitsieve/phase3/gaia.py`)

#### The epoch BTJD 866.0

> `src/transitsieve/phase3/gaia.py`: T_GAIA = 866.0  # BTJD of the middle of Gaia DR4's span, 2014-07-25 to 2020-01-20

The value checks out by hand:

- 2014-07-25 0h UT is JD 2456863.5.
- 2020-01-20 0h UT is JD 2458868.5.
- Their mean is JD 2457866.0, which is 2017-04-22 12h UT.
- With BTJD = JD − 2457000, that gives 866.0.

This agrees with the docstring ("2017-04-22.5") and with preregistration line 204. Ignoring the UTC–TDB difference (about a minute) is stated in the docstring and is negligible against a tolerance of half a duration.

#### The local trapezoid fit and its covariance

| Preregistration (lines 200–206) | Code | Agreement |
|---|---|---|
| trapezoid, ingress and egress 15 % of the duration each | `INGRESS = 0.15`; `trapezoid()` ramps over `INGRESS * duration` inside each half-duration | equal |
| on the searched sectors within 1.5 durations of each predicted midpoint | `refine_signal` reads `files_of(…, tic, variant)` (searched files only) prepared by `prepare_series`; `near = … < WINDOW * duration`, `WINDOW = 1.5` | equal |
| four parameters: epoch at the cycle nearest the middle of the data, period, duration, depth | `n_ref = round((mid − t0)/P)`, `x0 = [t_ref, period, duration, depth]`, `scipy.optimize.least_squares` | equal |
| covariance scaled by the reduced chi-square where above 1 | `cov = np.linalg.inv(J.T @ J) * max(red, 1.0)` | equal |
| propagation `sigma_pred² = s_T0² + n² s_P² + 2n cov(T0,P)` | `sigma_pred()`: `c[0,0] + n*n*c[1,1] + 2*n*c[0,1]`, with `n` counted from the fitted (middle) epoch | equal |
| passes when that uncertainty ≤ half the fitted duration | `s <= TOLERANCE * fit["duration"]`, `TOLERANCE = 0.5`, fitted duration | equal, inclusive |
| else "ephemeris too uncertain at Gaia epoch" | `OUTCOMES[1]` | equal |
| "fit singular": not invertible, a non-positive variance, or the period moves by more than half a duration over the span | `LinAlgError`; `var <= 0` or non-finite; `abs(P − period) * span / period > 0.5 * duration` | equal, plus one extra case (N-W3) |

Measuring `n` from the fitted epoch matters, and it is right here. The covariance is that of `T0` at `n_ref`, and `sigma_pred` measures `n` from `fit["t0"]`, so the propagation is about the decorrelated mid-data epoch, as the plan intends.

#### Sealed rows, public counts

Each shortlisted signal's fit and outcome go to `sealed.put("GaiaGateRow", …)`. The public `GaiaGateResult` carries:

- the method SHA-256, the sample and the batches;
- `t_gaia_btjd`, `tolerance_durations`, `ingress` and `window`;
- the counts by arm, variant and outcome.

It names no TIC or ephemeris. The gate uses the same `shortlist` as the withheld test and refuses unfrozen rankings. It writes no opening record of its own. The preregistration does not ask for one, because the gate reads no label: only the pseudonym map and the `Signal` records.

#### Sealed-ledger access only inside the evaluator's commands

In both modules, `from ..records.sealed import SealedLedger` appears only inside `run()`. The module level imports only `numpy`, `hashlib`, `json`, `collections` and `pathlib`. Whether only the evaluator's CLI commands call `run()` is part of [The blinding](#the-blinding).

### Non-blocking items for [Non-blocking findings](#non-blocking-findings)

- **N-W1. A missing centroid counts as "reproduced on target".**
  - *Where:* `src/transitsieve/phase3/withheld.py`, `outcome()`.
  - *Issue:* when `centroid_sigma is None`, a 3-sigma dip is classed "reproduced on target". The preregistration's "without such a shift" can be read either way.
  - *Recommendation:* the report states the number of such rows from the sealed rows (as a count only), or a later analysis commit adds the case. The rule as coded is fixed before the opening, so this does not block.
- **N-W2. A same-rankings rerun rewrites rows.**
  - *Where:* `src/transitsieve/phase3/withheld.py`, `run()`.
  - *Issue:* a rerun on the same rankings fetches again (state `reused`) and calls `sealed.put("WithheldRow", …)` again. Whether this is idempotent or refused depends on `SealedLedger.put` (not read). It cannot change which rankings were opened, so it does not block.
- **N-W3. "Fit singular" covers a case the preregistration does not list.**
  - *Where:* `src/transitsieve/phase3/gaia.py`, `refine()`.
  - *Issue:* fewer than 10 points near the transits also returns `singular: True` ("too few points near the transits"). Separately, an ill-conditioned but invertible `J^T J` gives large variances and so "too uncertain" rather than "fit singular". Both err towards not passing.
  - *Recommendation:* the report names the extra reason beside the preregistered ones.
- **N-W4. A fit at its bounds may understate the uncertainty.**
  - *Where:* `src/transitsieve/phase3/gaia.py`, `refine()`.
  - *Issue:* the fit is bounded to period ±1e-3 relative, duration 0.3–3× and epoch ±0.5 duration. A solution on a bound has a Jacobian column that understates the uncertainty. The period bound is wider than the singularity criterion only for long spans, so in practice the criterion catches a period that runs away.
  - *Recommendation:* the sealed row already carries `fit`, so the report can flag active bounds. No change is needed before the freeze.

**No blocking finding in this group** for `tess-0` or `tess-4`.

## The blinding

_section s9, revision 1, agent-1_

Use `tests/test_import_graph.py` and the imports at the pin to show whether any arm, dossier, analysis, batch or FORUM path reaches `transitsieve.records.sealed` or an evaluator, including the dependency chain from `arms/b.py` through `phase3/budget.py`. Locate the sealed-ledger access in `dev_batch

## The preregistration

_section s10, revision 2, agent-1_

At `36dc9a2940ba`, I did not obtain the text of `preregistrations/phase3/2026-12-20.md` or its cited development evidence. I therefore cannot confirm that its numbers agree with their sources, that the owner’s 20 December decisions are recorded as settled, or that the reviewed commit is the only field left open. These are gaps in the review evidence, not discrepancies found in the document.

### Checks required before signing

| Check | Evidence to record |
|---|---|
| Frozen methods and evaluator | Transcribe the hashes as printed in `preregistrations/phase3/2026-12-20.md` and compare them with the observed results in [Digests and frozen files](#digests-and-frozen-files). The expected values in the review brief are not substitutes for the script results. |
| Numeric rules and limits | Inventory every quantitative statement in `preregistrations/phase3/2026-12-20.md`. For each operative number, record the document line, the enforcing config key or function at the pin, and whether the value, unit, denominator, and boundary agree. Use the preceding review sections for the underlying checks; this check establishes whether the document states the same rules. |
| Development results and power | For each reported development count, rate, or estimate, cite the particular development artifact and reproduce the reported number from its numerator and denominator or stated inputs, as applicable. Compare the power figures and their assumptions with `scripts/power_phase3.py`. Keep development observations and modeled power distinct from fixed evaluation rules; no evaluation labels are needed for this check. |
| Decisions of 20 December and remaining placeholders | Compare the document’s wording with the owner’s recorded decisions of 20 December. Confirm that each choice is stated as settled, not as an option or a decision deferred until after the draw. Inspect the entire document for unresolved alternatives and placeholders; the review brief permits only the reviewed-commit field to remain open. |

### Open decisions and recommendations

- **Reviewed commit.** The review brief identifies this as the only intended open field; that has not been verified in `preregistrations/phase3/2026-12-20.md`. If both methods receive assent, fill that field with the reviewed commit `36dc9a2940ba` before signing. Confirm that the fill-in changes only the preregistration, not code or frozen configuration.
- **Readiness to sign.** Keep signing and the field draw on hold until the checks above are documented. If another substantive choice is still open, or a number disagrees with its source, record the exact preregistration line and the source of the conflict and resolve it before signing; do not treat it as part of the commit fill-in.

## Non-blocking findings

_section s11, revision 1, agent-1_

List only findings that do not prevent signing or drawing the field, each with a file and available line or function at the pin and a reason it does not block; state explicitly if there are none. Attribute owner-reported evidence and do not present it as a repository finding or an independent execut

## Verdict

_section s12, revision 1, agent-1_

Record the verdict explicitly for both `tess-0` and `tess-4` at `36dc9a2940ba`: **ASSENT** authorizes signing the preregistration as written and drawing the field; **REQUIRED CHANGES** lists each blocker with its pinned file, line or function, reason and concrete remedy. End with the applicable verd
