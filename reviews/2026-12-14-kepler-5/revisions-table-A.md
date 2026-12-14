# Every version of table A's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-14 20:57:18 CET · M1 (google/gemini-4-neon) · changed: Scope and commit, Method file, Analysis worker and the CUDA backend, Dossier template, Evaluator and the sealed guard, Preregistration, Reproducibility, Risks and open points, Verdict

### Scope and commit (rev. 1, M1 (google/gemini-4-neon))

Identify the review target (`jeamy/transitsieve` commit `b29a1509c304`, method `kepler-5`), state the review bar distinguishing blocking `REQUIRED CHANGES` from non-blocking notes, and name what is left out (sealed Phase 1 labels, unexecuted GPU runs, and any sources unavailable in the repository ma

### Method file (rev. 1, M1 (google/gemini-4-neon))

Verify `config/method-kepler-5.toml` and its SHA-256 prefix (`ec929fbd...`), trace its parameters against the motivating cases in the method history, and confirm the rollback path keeps earlier `config/method-kepler-*.toml` versions intact using the `file:function/line` finding format.

### Analysis worker and the CUDA backend (rev. 1, M1 (google/gemini-4-neon))

Review `src/transitsieve/analysis/` (read, preprocess, detrend, variability, search, measure) and the CUDA BLS implementation (`cuda.py`/`bls.cu`) against Astropy, recording each finding with `file:function/line`, source read, and blocking status.

### Dossier template (rev. 1, M1 (google/gemini-4-neon))

Review `src/transitsieve/dossier/` to verify that candidate dossiers faithfully render the analysis outputs and metadata required for inspection without leaking sealed labels or misrepresenting method parameters.

### Evaluator and the sealed guard (rev. 1, M1 (google/gemini-4-neon))

Trace `src/transitsieve/evaluate/` (matching, eligibility, intervals, and the sealed guard) with `file:function/line` citations, proving whether `transitsieve evaluate --open` cannot bypass the sealed guard without both `ReviewAssent` and the recorded preregistration hash.

### Preregistration (rev. 1, M1 (google/gemini-4-neon))

Cross-check `preregistrations/phase1/2026-12-14.md` against the evaluator code to verify that all preregistered measures, targets, eligibility rules, and recorded hashes match what the evaluator actually computes.

### Reproducibility (rev. 1, M1 (google/gemini-4-neon))

Inspect `tests/`, the golden fixture, and the CUDA-vs-Astropy parity tests, explicitly distinguishing tests inspected from tests executed and stating the assumption for assessing CUDA parity without a GPU in this review environment.

### Risks and open points (rev. 1, M1 (google/gemini-4-neon))

List all open decisions, evidence gaps ("not verified" items such as unavailable external pilot-plan docs or method history), non-blocking notes, and the `kepler-0..6` rollback wording question, each with an explicit recommendation.

### Verdict (rev. 1, M1 (google/gemini-4-neon))

Deliver a single binding verdict—either `ASSENT` with commit `b29a1509c304` or `REQUIRED CHANGES` with concrete files, lines/functions, and reasons—based strictly on verified findings that meet the blocking bar.

## Version 2

2026-12-14 20:57:53 CET · M1 (google/gemini-4-neon) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (google/gemini-4-neon))

This document is the pre-freeze code review of method `kepler-5` in `jeamy/transitsieve` at commit `b29a1509c304` (short hash `b29a150`). It decides whether `kepler-5` may be frozen and whether its sealed Phase 1 split may be opened once via `transitsieve evaluate --open`.

### Review target and scope

The review covers the following repository components at `b29a1509c304`:

- **Method configuration and rollback path**: `config/method-kepler-5.toml` (expected SHA-256 prefix `ec929fbd...`) and the sibling method files in `config/` (`config/method-kepler-0.toml` through `config/method-kepler-6.toml`), reviewed in [Method file](#method-file).
- **Analysis worker and CUDA backend**: `src/transitsieve/analysis/` (reading, preprocessing, detrending, variability, search, measurement, and the CUDA BLS implementation against Astropy), reviewed in [Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend).
- **Dossier template**: `src/transitsieve/dossier/`, reviewed in [Dossier template](#dossier-template).
- **Evaluator and sealed guard**: `src/transitsieve/evaluate/` (matching, eligibility, intervals, references, and the sealed-split guard), reviewed in [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard).
- **Preregistration**: `preregistrations/phase1/2026-12-14.md`, cross-checked against the evaluator in [Preregistration](#preregistration).
- **Reproducibility suite**: `tests/`, including the golden fixture and CUDA-vs-Astropy parity tests, reviewed in [Reproducibility](#reproducibility).

### Review bar and finding convention

The review ends in [Verdict](#verdict) with exactly one binding outcome: `ASSENT` (naming commit `b29a1509c304`) or `REQUIRED CHANGES` (listing concrete changes with file, function or line, and reason).

- **Blocking bar (`REQUIRED CHANGES`)**: Only correctness bugs, preregistration-to-evaluator mismatches, sealed-guard bypasses, CUDA-vs-Astropy numerical divergences, or broken reproducibility block `ASSENT`.
- **Non-blocking notes**: Documentation drift, minor style issues, or wording ambiguities that do not affect runtime behavior, evaluation integrity, or reproducibility are recorded as non-blocking notes in [Risks and open points](#risks-and-open-points).
- **Finding format**: Every finding row uses the form `file:function/line`, followed by the observation, the source read, and either a required change or `ok`. Any claim not backed by a direct read of the repository at `b29a1509c304` is marked `not verified` and does not count toward the verdict.

### Exclusions and assumptions

The following are explicitly left out of this review:

- **Sealed Phase 1 labels**: No sealed labels are inspected or referenced; only the development and threshold numbers recorded in `preregistrations/phase1/2026-12-14.md` are used.
- **GPU execution of the CUDA backend (assumption)**: This review environment has no GPU, so the CUDA BLS backend and CUDA-vs-Astropy tests cannot be executed here. *Assumption*: the inability to run GPU tests in this environment is not treated as an automatic blocker, provided that the CUDA implementation, Astropy reference path, and parity test code/tolerances are directly inspected and reveal no correctness or numerical-divergence defect. Throughout the review, tests inspected are distinguished from tests executed; this assumption is also tracked in [Risks and open points](#risks-and-open-points).
- **External documents and repository history**: The pilot plan document referenced in the brief (phi-space, "Code review before freeze", 2026-12-05) is outside `jeamy/transitsieve` and is not available in the readable sources. Likewise, git commit history beyond the `b29a1509c304` tree snapshot is not directly readable unless reflected in repository files. Any motivating-case or policy claim that cannot be verified from the repository at `b29a1509c304` is marked `not verified` and excluded from supporting the verdict.

## Version 3

2026-12-14 20:59:13 CET · M1 (google/gemini-4-neon) · changed: Method file

### Method file (rev. 2, M1 (google/gemini-4-neon))

### Digest and configuration verification

`config/method-kepler-5.toml` (88 lines, 6,233 UTF-8 bytes) was hashed directly from the repository snapshot at `b29a1509c304` (`script:s8466554e`). Its SHA-256 digest is `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, which matches both the brief's prefix (`ec929fbd...`) and the full digest recorded in `preregistrations/phase1/2026-12-14.md` (line 26):

> `preregistrations/phase1/2026-12-14.md`: | Method file SHA-256 | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |

The method file pins `name = "kepler-5"`, `mission = "Kepler"`, `cadence = "long"` (`config/method-kepler-5.toml`, lines 29–31), and `sde_threshold = 9.5` (line 76), matching the frozen method table in `preregistrations/phase1/2026-12-14.md` (lines 25–27).

### Parameter trace against motivating cases

The repository snapshot does not expose git commit history or the external pilot-plan document; motivating cases are therefore verified from the inline version changelog in `config/method-kepler-0.toml` through `config/method-kepler-6.toml`, `config/sample-phase1.toml`, and `preregistrations/phase1/2026-12-14.md`.

| Location | Observation | Source read | Status |
|---|---|---|---|
| `config/method-kepler-5.toml:1-88` | Full SHA-256 is `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` (`script:s8466554e`), matching the brief (`ec929fbd...`) and `preregistrations/phase1/2026-12-14.md` line 26. | `config/method-kepler-5.toml`, `preregistrations/phase1/2026-12-14.md`, `script:s8466554e` | ok |
| `config/method-kepler-5.toml:74-75` | `k_max = 5` and `max_passes = 10` carry forward the `kepler-0 -> kepler-1` change (2026-12-06) motivated by the 13.03 d systematic filling four of five passes on the planet anchor; repeats consume passes rather than candidate slots. | `config/method-kepler-0.toml`, `config/method-kepler-1.toml`, `config/method-kepler-5.toml` | ok |
| `config/method-kepler-5.toml:54-59,80-83` | `[variability]` (`periods_days = [0.1, 10.0]`, `window_fraction = 0.5`, `harmonics = 3`, `max_components = 10`, `min_snr = 20.0`), `repeat_tolerance = 0.005`, and running-median/MAD spectrum normalization (`spectrum_block`, `spectrum_mad_floor = 0.5`) carry forward the `kepler-1 -> kepler-2` changes (2026-12-06) motivated by long-period power rise (65 d / 92 d peaks outranking a 0.85 d planet anchor), split repeats at 13.03/13.08 d, and 0.97 d rotation filling all slots of an INJ1 star. | `config/method-kepler-1.toml`, `config/method-kepler-2.toml`, `config/method-kepler-5.toml` | ok |
| `config/method-kepler-5.toml:64-65,81` | `oversampling = 2.0`, `bls_oversample = 5`, and `spectrum_block = 6667` carry forward the `kepler-2 -> kepler-3` cost reduction (2026-12-07; 47 % less CPU per pass on eight test curves). The empirical CPU/margin claim in the comment was not re-executed here (`not verified`). | `config/method-kepler-2.toml`, `config/method-kepler-3.toml`, `config/method-kepler-5.toml` | ok (runtime benchmark `not verified`) |
| `config/method-kepler-5.toml:76` | `sde_threshold = 9.5` reflects `kepler-3 -> kepler-4` (7.0 -> 10.0 on 80 T3 controls) followed by `kepler-4 -> kepler-5` (10.0 -> 9.5 under `config/sample-phase1.toml` lines 31–39 after `kepler-4` recovered 142/175 eligible INJ1 trains on the threshold split). Choosing 9.5 over `kepler-6`'s 9.0 (145 vs. 146 trains, +28 controls with a signal) is explicitly disclosed in `preregistrations/phase1/2026-12-14.md` lines 33–36. | `config/method-kepler-3.toml`, `config/method-kepler-4.toml`, `config/method-kepler-5.toml`, `config/method-kepler-6.toml`, `config/sample-phase1.toml`, `preregistrations/phase1/2026-12-14.md` | ok |
| `config/method-kepler-5.toml:59` | Comment on `min_snr = 20.0` still carries the word `provisional` even though `kepler-5` is being frozen. Non-blocking documentation nit; runtime value is fixed by the file hash. | `config/method-kepler-5.toml` | ok (non-blocking note) |

### Rollback path (`config/method-kepler-0.toml` through `config/method-kepler-6.toml`)

All seven method configuration files are present and intact in `config/` at `b29a1509c304`, each with a distinct `name` and SHA-256 digest (`script:s8466554e`):

| File | `name` | `sde_threshold` | Bytes | SHA-256 (`script:s8466554e`) | Status |
|---|---|---|---|---|---|
| `config/method-kepler-0.toml` | `kepler-0` | `7.0` | 2,533 | `875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38` | ok |
| `config/method-kepler-1.toml` | `kepler-1` | `7.0` | 2,956 | `7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6` | ok |
| `config/method-kepler-2.toml` | `kepler-2` | `7.0` | 4,535 | `dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82` | ok |
| `config/method-kepler-3.toml` | `kepler-3` | `7.0` | 5,320 | `4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875` | ok |
| `config/method-kepler-4.toml` | `kepler-4` | `10.0` | 5,776 | `3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081` | ok |
| `config/method-kepler-5.toml` | `kepler-5` | `9.5` | 6,233 | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | ok |
| `config/method-kepler-6.toml` | `kepler-6` | `9.0` | 6,564 | `d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61` | ok |

`config/method-kepler-6.toml` (dated 2026-12-10, `sde_threshold = 9.0`) is chronologically *later* than `config/method-kepler-5.toml` (dated 2026-12-09), representing the final step of the threshold rule that was not selected for freeze. Keeping all seven files untouched preserves rollback to any prior version (`kepler-0` through `kepler-4`) as well as reproducibility of the `kepler-6` threshold-split run; the brief's phrasing ("earlier method versions kepler-0..6") is logged as an open decision in [Risks and open points](#risks-and-open-points).

## Version 4

2026-12-14 21:00:18 CET · M1 (google/gemini-4-neon) · changed: Analysis worker and the CUDA backend

### Analysis worker and the CUDA backend (rev. 2, M1 (google/gemini-4-neon))

### Analysis pipeline (`read`, `prep`, `variability`, `search`, `measure`, `run`)

All modules under `src/transitsieve/analysis/` were read at commit `b29a1509c304`. The pipeline stages execute in a deterministic order shared between `src/transitsieve/analysis/run.py` (`prepare_series`, lines 54–74) and dossier rendering, and scientific outputs are rounded to 12 significant digits (`_round`, lines 89–96) before storage so replay checks detect numerical drift via `DigestConflict`.

| Location | Observation | Source read | Status |
|---|---|---|---|
| `src/transitsieve/analysis/read.py:read_star` (lines 55–103) | Filters quarters to `[qlo, qhi]`, applies `quality_bitmask` via `keep_mask` (lines 42–46), records per-bit counts and missing-value cuts, sorts cadences stably by `TIME`, and converts non-finite `CROWDSAP`/`FLFRCSAP` headers to `None` for JSON safety. | `src/transitsieve/analysis/read.py` | ok |
| `src/transitsieve/analysis/prep.py:normalize,clip_upward,detrend` (lines 23–81) | Normalizes each quarter by its median flux (scaling `flux_err` by the same factor), clips upward-only outliers against a 25-cadence running median so transits are preserved, splits on `gap_days`, and detrends via `wotan.flatten` (`biweight`/`median`) or `savgol_filter` using `max(window_min_days, window_factor * d_max_days)`. | `src/transitsieve/analysis/prep.py` | ok |
| `src/transitsieve/analysis/variability.py:harmonic_model,box_gain,remove` (lines 22–86) | Fits per-quarter harmonic models (`2 * n` parameters per quarter) to the strongest Lomb-Scargle peak in `[lo, min(hi, window_fraction * window_days)]`, enforces `min_snr`, and guards removal against Astropy BLS `box_gain` at `P` and `2P` (charging `2 * k` vs. `2 * 3` parameters on the chi-square gain) so transits and detached binaries are not subtracted. | `src/transitsieve/analysis/variability.py` | ok |
| `src/transitsieve/analysis/search.py:plan,normalized,sieve,merge_aliases` (lines 68–236) | Builds the logarithmic period grid and monotonic duration blocks; normalizes power by interpolated block medians and floored MADs (`1.4826 * MAD`); masks detected transits with `duration * (0.5 + mask_buffer)`; handles `empty_mask`, `invalid_spectrum`, and `below_threshold` stops; routes period repeats (`repeat_tolerance`) to aliases without consuming `k_max` slots; and merges harmonic aliases sharing epochs. | `src/transitsieve/analysis/search.py` | ok |
| `src/transitsieve/analysis/measure.py:measure,centroid_shift` (lines 41–119) | Computes Astropy `compute_stats` with other signals masked (falling back to earlier-pass masks with `masked_by_later = True` if a later mask covers all transits), reports odd/even and secondary-eclipse significance, and computes per-event, quarter-averaged centroid differences in arcseconds without exposing raw sky or detector coordinates. | `src/transitsieve/analysis/measure.py` | ok |
| `src/transitsieve/analysis/run.py:prepare_series,analyse_star,cmd_analyse` (lines 54–222) | Enforces `scr1`–`scr3` scrambling after normalization and `inv` inversion after detrending (before variability removal), verifies control inputs against DR25 manifest hashes, pins CUDA runs to 1 worker with `check_device()` preflight, and isolates runtime/backend metadata in provenance outside the scientific digest. | `src/transitsieve/analysis/run.py`, `src/transitsieve/analysis/timing.py` | ok |

### CUDA BLS backend vs. Astropy

The CPU reference adapter (`src/transitsieve/analysis/backends/astropy_cpu.py`) and the CUDA backend (`src/transitsieve/analysis/cuda.py`, `src/transitsieve/analysis/bls.cu`, and `src/transitsieve/analysis/backends/cuda_bls.py`) were inspected side by side against the `Spectrum` contract in `src/transitsieve/analysis/backends/base.py`. Because this review environment has no GPU, CUDA parity is verified here by static code inspection; runtime GPU execution is `not verified` (see [Reproducibility](#reproducibility) and [Risks and open points](#risks-and-open-points)).

| Location | Observation | Source read | Status |
|---|---|---|---|
| `src/transitsieve/analysis/backends/astropy_cpu.py:spectrum` (lines 6–14) | Iterates over `p.blocks`, filters `durs < p.periods[a]`, invokes `BoxLeastSquares(t, y, dy).power(...)` with `objective` and `oversample`, and concatenates `(power, duration, transit_time, depth)`. | `src/transitsieve/analysis/backends/astropy_cpu.py`, `src/transitsieve/analysis/backends/base.py` | ok |
| `src/transitsieve/analysis/cuda.py:spectrum` (lines 38–78) | Validates inputs and `int32` index/grid bounds, shifts times by `epoch = np.min(t)`, computes `weights = 1 / dy**2` and `flux = (y - np.median(y)) * weights`, sums `total_y` and `total_w` in cadence order (`np.cumsum(...)[-1]`) to match Astropy's C reference, computes `step = durations.min() / oversample` and `widths = floor(durations / step + 0.5)`, invokes `lib.bls_v2`, and restores `phase + epoch`. | `src/transitsieve/analysis/cuda.py` | ok |
| `src/transitsieve/analysis/bls.cu:fit_periods` (lines 41–120) | Runs in FP64 with one block per trial period (`blockDim.x = 64`). Uses warp-level `__match_any_sync` / `__ffs` / `__shfl_sync` to accumulate colliding phase bins in cadence order, wraps `oversample` tail bins, builds prefix sums, scores `likelihood` (`0.5 * win * depth * depth`) or `snr` (`depth / sqrt(1/win + 1/wout)`) for `depth >= 0` and `win, wout >= DBL_EPSILON`, and breaks ties deterministically by `(k * stride + phase)`. | `src/transitsieve/analysis/bls.cu` | ok (GPU execution `not verified`) |
| `src/transitsieve/analysis/bls.cu:bls_v2` (lines 139–198) | Uses shared memory when `stride * sizeof(double2) <= 24 * 1024` and global memory otherwise, caps device allocation to `min(free_bytes / 2, limit_mib << 20)`, halves `batch` on `cudaErrorMemoryAllocation`, and frees buffers/events via RAII destructors. | `src/transitsieve/analysis/bls.cu` | ok (GPU execution `not verified`) |
| `src/transitsieve/analysis/backends/cuda_bls.py:Banded.spectrum` (lines 14–29) | Splits `p.periods` at `max_cuda_days` so short periods run on `cuda.spectrum` and long periods on `astropy_cpu.spectrum`, remapping block indices and concatenating into a single `Spectrum` before normalization. | `src/transitsieve/analysis/backends/cuda_bls.py` | ok |

No correctness bugs or numerical divergences were found in `src/transitsieve/analysis/` by code inspection.

## Version 5

2026-12-14 21:00:55 CET · M1 (google/gemini-4-neon) · changed: Dossier template

### Dossier template (rev. 2, M1 (google/gemini-4-neon))

All six files under `src/transitsieve/dossier/` (`__init__.py`, `text.py`, `sheet.py`, `style.mplstyle`, `checks.py`, and `band.py`) were read at commit `b29a1509c304`. The dossier subsystem enforces a strict whitelist on rendered analysis outputs, strips absolute time and detector identifiers from plot sheets, and gates both individual dossiers and combined band files behind automated leakage and format checks.

### Findings

| Location | Observation | Source read | Status |
|---|---|---|---|
| `src/transitsieve/dossier/text.py:Facts,facts_of` (lines 25–75) | Whitelists only the allowed fields from `Signal`, `QualityCut` counts, and `sheet.event_summary`; omits reference epoch `t0`, absolute event times, sieve pass number, raw BLS power, and detector column names. Maps `crowdsap`/`flfrcsap` to neutral fields (`crowding`, `flux_fraction`) and retains only removed `variability_periods`. | `src/transitsieve/dossier/text.py` | ok |
| `src/transitsieve/dossier/text.py:sig_digits,ppm,sigma,render` (lines 78–143) | Renders period, duration, depth, SNR, SDE, event count, odd/even and secondary metrics, crowding/flux fraction, centroid shift, aliases, siblings, and data cuts as plain numbers without classification verdicts or method-parameter misrepresentation. Rounds and groups digits by thousands (`< 0.001` for `abs(x) < 1e-3`) so catalogue-like digit runs are avoided. | `src/transitsieve/dossier/text.py` | ok |
| `src/transitsieve/dossier/sheet.py:events_of,figure` (lines 58–74, 129–188) | Subtracts `x.time[0]` (`days = x.time - x.time[0]`, line 133) so no absolute time or mission epoch appears on any axis, and shifts single-transit numbers to start at `0` or `1` while preserving odd/even parity (`shift = int(nums[0] - nums[0] % 2)`, line 73). Draws raw/trend, detrended, phase-fold, odd/even, secondary, and per-transit-depth panels from `SheetInput` arrays only. | `src/transitsieve/dossier/sheet.py` | ok |
| `src/transitsieve/dossier/sheet.py:pixels,encode,render` (lines 191–227) | Uses matplotlib's `Agg` backend with `src/transitsieve/dossier/style.mplstyle`, verifies exact `1568 × 780` RGB output, and encodes a baseline 4:4:4 JPEG (`progressive=False`, `subsampling=0`) with no Exif, ICC profile, or comments, choosing the highest quality in `QUALITIES` under `TARGET_BYTES` (250 kB) or `MAX_BYTES` (400 kB). | `src/transitsieve/dossier/sheet.py`, `src/transitsieve/dossier/style.mplstyle` | ok |
| `src/transitsieve/dossier/style.mplstyle:1-20` | Pins `DejaVu Sans`, fixed font/grid/line styling, `axes.formatter.useoffset: False`, `axes.formatter.use_mathtext: False`, and `path.simplify: False` so sheets render deterministically in a locked environment. | `src/transitsieve/dossier/style.mplstyle` | ok |
| `src/transitsieve/dossier/checks.py:WORDS,PATTERNS,text_leaks,text_budget` (lines 18–65) | Blocks mission/catalogue/archive names (`kepler`, `kic`, `koi`, `dr25`, etc.), time scales (`bjd`, `bkjd`, `mjd`, etc.), segment labels (`Q\d{1,2}`, `S\d{1,3}`), cadences, detector columns (`pdcsap`, `crowdsap`, `mom_centr1`, etc.), experiment/control/label terms (`injection`, `inj1`–`inj3`, `inverted`, `scrambled`, `control`, `ledger`, `confirmed`, `disposition`), coordinates, and 6+ digit runs. Enforces `<= 2048` bytes, `<= 45` lines, LF-only, no BOM, and BMP-only text. | `src/transitsieve/dossier/checks.py` | ok |
| `src/transitsieve/dossier/checks.py:jpeg_problems,band_problems` (lines 72–139) | Parses JPEG segments up to SOS (`0xDA`) to enforce baseline SOF0 (`0xC0`), `1568 × 780` size, `<= 400_000` bytes, JFIF-only APP0, and absence of APP1–APP15 metadata or comments. Enforces band limits (`<= 45_000` bytes, `<= 900` lines, any 300 consecutive lines `<= 16_000` bytes) plus `text_leaks`. | `src/transitsieve/dossier/checks.py` | ok |
| `src/transitsieve/dossier/band.py:template_sha256,band` (lines 17–45) | Computes a length-prefixed SHA-256 digest over `TEMPLATE_FILES = ("text.py", "sheet.py", "style.mplstyle", "checks.py", "band.py")` so frozen dossiers pin their template version. Validates non-empty input, unique pseudonyms, and matching `# Signal {pid}\n` headers, and raises `ValueError` if `checks.band_problems` reports any failure. | `src/transitsieve/dossier/band.py` | ok |

No correctness bugs or leakage paths were found in `src/transitsieve/dossier/` by code inspection. Runtime rendering and byte-determinism tests for dossiers are covered in [Reproducibility](#reproducibility).

## Version 6

2026-12-14 21:01:36 CET · M1 (google/gemini-4-neon) · changed: Evaluator and the sealed guard

### Evaluator and the sealed guard (rev. 2, M1 (google/gemini-4-neon))

All six files under `src/transitsieve/evaluate/` (`__init__.py`, `match.py`, `references.py`, `eligibility.py`, `intervals.py`, and `run.py`) and the CLI entry point in `src/transitsieve/cli.py` were read at commit `b29a1509c304`.

### Matching, references, eligibility, and intervals

The evaluator replays each curve's reading and preparation (`read_star` and `prepare_series`) from the method file, matches `Signal` records against reference event trains from `HostRows` in the sealed ledger, assesses injection eligibility independently of the search, and writes per-star `EvaluationRow` and `EvaluationIndex` records to `SealedLedger` while publishing only aggregate counts and intervals to the public `Evaluation` record.

| Location | Observation | Source read | Status |
|---|---|---|---|
| `src/transitsieve/evaluate/match.py:midpoints,worst_offset,judge` (lines 41–74) | Tests `strict` (`ratio = 1.0`), `alias-half` (`0.5`), and `alias-double` (`2.0`) within `RATIO_TOLERANCE = 0.02`. Requires every reference midpoint in `[first, last]` (or every signal midpoint for `alias-double`) to fall within half the reference duration (`0.5 * train.duration`, falling back to `sig.duration` when the catalogue has none). | `src/transitsieve/evaluate/match.py` | ok |
| `src/transitsieve/evaluate/match.py:assign` (lines 77–114) | Solves exact one-to-one assignment between train groups and signals via bitmask dynamic programming, maximizing strict matches, then alias matches, then minimizing total offset, with deterministic tie-breaking by sorted group and signal keys. Rejects duplicate signal indices. | `src/transitsieve/evaluate/match.py` | ok |
| `src/transitsieve/evaluate/references.py:_same_object,host_trains,trains_of,injection_row` (lines 25–70) | Builds `catalogue` trains for `dr25`, and `injected` plus `host` (KOI/EB) trains for `inj1`–`inj3` so real host signals neither count as false alarms nor steal an injection's match. Groups `inj3` primary/secondary rows into one train, converts Villanova EB epochs (`bjd0 + 2_400_000.0 - 2_454_833.0`) to BKJD, and merges an EB into a matching KOI group when period (`1x`/`2x` within `1e-3`) and epoch align. | `src/transitsieve/evaluate/references.py` | ok |
| `src/transitsieve/evaluate/eligibility.py:physical,observed_events,noise_at_duration,assess` (lines 32–103) | Evaluates eligibility without reading `Signal` records: requires `events >= 3` (`MIN_EVENTS`, counting midpoints with at least half their expected cadences in `t_cut`), `expected_snr >= 10.0` (`MIN_SNR`, using `depth / sigma_D * sqrt(N_in / (duration / cadence))` with `sigma_D` as scaled MAD of duration-binned means after masking all trains with a 1-duration buffer each side), and `physical()` (`duration_hours <= 30.0`, `MAX_DURATION_HOURS`, and `dor > 1.0 + (ror or 0.0)` when `dor` is given). | `src/transitsieve/evaluate/eligibility.py` | ok |
| `src/transitsieve/evaluate/eligibility.py:4` | Module docstring line 4 still states "a reference duration of at most 15 h", whereas line 7 and `MAX_DURATION_HOURS = 30.0` (line 34) enforce 30 h. Non-blocking documentation drift; runtime behavior uses 30 h. | `src/transitsieve/evaluate/eligibility.py` | ok (non-blocking note) |
| `src/transitsieve/evaluate/intervals.py:clopper_pearson,wilson` (lines 10–26) | Computes exact Clopper–Pearson (`scipy.stats.beta.ppf`, handling `k == 0` and `k == n` boundary cases) and Wilson score (`scipy.stats.norm.ppf`, clamped to `[0.0, 1.0]`) 95 % intervals, validating `n > 0` and `0 <= k <= n`. | `src/transitsieve/evaluate/intervals.py` | ok |
| `src/transitsieve/evaluate/run.py:evaluator_digest,signal_index,evaluate_curve,loss_stage,dr25_reference,summarize` (lines 41–204) | Keys evaluations by the 12-hex-digit SHA-256 over all `src/transitsieve/evaluate/*.py` files. Verifies every task has a `StarAnalysis` matching `sha` and contiguous `1..N` `Signal` records matching `sha`. Classifies non-strict misses into `alias`, `preprocessing` (`measured_depth_ppm` missing or `< 0.5 * depth`), or `search`. Computes DR25 pipeline reference recovery (`unfiltered`, `physical`, and `same_trains`) and aggregates `inj1`–`inj3`, `catalogue`, `host`, and unmatched signal totals. | `src/transitsieve/evaluate/run.py` | ok |

### Sealed-split guard and CLI path

The CLI command `transitsieve evaluate` (`src/transitsieve/cli.py:_evaluate,main`, lines 68–72 and 139–148) forwards `--open`, `--preregistration`, and `--split` directly to `src/transitsieve/evaluate/run.py:cmd_evaluate` (lines 207–271). Before reading any `HostRows` from `SealedLedger` (lines 234–235), launching workers, or writing records, `cmd_evaluate` resolves each star's split via `splits_of` (lines 54–59, preferring `SealedLedger`'s `SplitAssignment` `<sample>/<kic>` over the public record and defaulting to `"unassigned"`) and calls `guard` (lines 62–79):

> `src/transitsieve/evaluate/run.py`:     free = {"development"} | ({"threshold"} if chosen == "threshold" else set())
> `src/transitsieve/evaluate/run.py`:     assent = store.get("ReviewAssent", method_name)
> `src/transitsieve/evaluate/run.py`:     if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):
> `src/transitsieve/evaluate/run.py`:     if pre is None or pre.payload.get("sha256") != digest:

Tracing every branch of `guard` (`src/transitsieve/evaluate/run.py`, lines 62–79):

1. **Open splits without `--open`**: `development` is always in `free`; `threshold` is in `free` only when `--split threshold` is explicitly chosen (`chosen == "threshold"`). If `closed` is empty and `open_` is `False`, `guard` returns.
2. **Closed splits without `--open`**: Any star in `sealed`, `reserve`, `unassigned`, or `threshold` (when `--split threshold` was not passed) makes `closed` non-empty. If `open_` is `False`, `guard` raises `Refused`, which `cmd_evaluate` turns into `SystemExit` (lines 225–228).
3. **Any invocation with `--open`**: Even if `closed` is empty, `open_ == True` skips the early return and unconditionally enforces both gates:
   - **`ReviewAssent` gate (lines 72–74)**: Requires a `ReviewAssent` record keyed by `method_name` whose `payload["method"]` equals the loaded method file's SHA-256 (`sha`) and whose `payload["commit"]` is truthy.
   - **`Preregistration` gate (lines 75–79)**: Requires `--preregistration` to point to an existing file, computes its SHA-256 (`digest`), and requires a `Preregistration` record keyed by `method_name` whose `payload["sha256"]` equals `digest`.

| Location | Observation | Source read | Status |
|---|---|---|---|
| `src/transitsieve/cli.py:_evaluate,main` (lines 68–72, 139–148) | Wires `--split`, `--open`, and `--preregistration` directly into `evaluate.run.cmd_evaluate` with no alternate bypass flag. | `src/transitsieve/cli.py` | ok |
| `src/transitsieve/evaluate/run.py:splits_of,guard` (lines 54–79) | Refuses any non-`development` star (except `--split threshold`) without `--open`, and refuses `--open` unless both `ReviewAssent` (matching `method_name`, method SHA-256, and non-empty `commit`) and `Preregistration` (matching `method_name` and the SHA-256 of the supplied preregistration file) are present in `RecordStore`. | `src/transitsieve/evaluate/run.py` | ok |
| `src/transitsieve/evaluate/run.py:cmd_evaluate` (lines 225–254) | Enforces `guard` before reading `HostRows` from `SealedLedger` or running workers, and suppresses star KIC numbers in worker error logs (`{"error": repr(e)}`, line 254). | `src/transitsieve/evaluate/run.py` | ok |

No correctness bugs or sealed-guard bypasses were found in `src/transitsieve/evaluate/`. Cross-checking these evaluator rules and hashes against `preregistrations/phase1/2026-12-14.md` follows in [Preregistration](#preregistration).

## Version 7

2026-12-14 21:02:44 CET · M1 (google/gemini-4-neon) · changed: Preregistration

### Preregistration (rev. 2, M1 (google/gemini-4-neon))

`preregistrations/phase1/2026-12-14.md` (85 lines) was cross-checked against `src/transitsieve/evaluate/` at commit `b29a1509c304`. All recorded hashes, primary and secondary measures, eligibility criteria, and output-isolation constraints match what the evaluator computes.

### Recorded hashes and frozen parameters

The evaluator digest recorded in `preregistrations/phase1/2026-12-14.md` (line 28) was independently recomputed from all six Python files in `src/transitsieve/evaluate/` using the exact `name + b"\0" + bytes` SHA-256 construction in `src/transitsieve/evaluate/run.py:evaluator_digest` (lines 41–47):

> `preregistrations/phase1/2026-12-14.md`: | Evaluator digest | `6bc46423f52a` (SHA-256 over `src/transitsieve/evaluate/*.py`) |

- **Evaluator digest**: `script:seb44cf3c` returned `6bc46423f52a` (full SHA-256 `6bc46423f52a0aedd1799fc49fc1f990556244f96a9212884b9bc9e2802f0d7d`), matching line 28 of `preregistrations/phase1/2026-12-14.md`.
- **Method version, file hash, and threshold**: `kepler-5`, `config/method-kepler-5.toml` SHA-256 `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, and `sde_threshold = 9.5` (lines 25–27) match the verified method file in [Method file](#method-file).
- **Preregistration file digest**: `script:seb44cf3c` computed the SHA-256 of `preregistrations/phase1/2026-12-14.md` at `b29a1509c304` as `238a626b5f18e9952388531f01ac313a9a81b3dc6a29182a5e2c5f4cf0bb9eb8`. This is the exact digest that must be stored in the `Preregistration` record for `kepler-5` before `transitsieve evaluate --open --preregistration preregistrations/phase1/2026-12-14.md` can pass `src/transitsieve/evaluate/run.py:guard` (lines 75–79).

### Preregistration-to-evaluator cross-check

| Location | Observation | Source read | Status |
|---|---|---|---|
| `preregistrations/phase1/2026-12-14.md:25-28` vs. `src/transitsieve/evaluate/run.py:evaluator_digest` (lines 41–47) | Evaluator digest `6bc46423f52a` matches `script:seb44cf3c` over `src/transitsieve/evaluate/*.py`; method name `kepler-5`, file SHA-256, and SDE threshold `9.5` match `config/method-kepler-5.toml`. | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py`, `script:seb44cf3c` | ok |
| `preregistrations/phase1/2026-12-14.md:40-47` vs. `src/transitsieve/evaluate/run.py:summarize` (lines 183–196) | Primary measure (strict recovery of eligible `inj1` trains) is computed directly in `summarize`, emitting `eligible`, `strict`, `fraction`, `clopper_pearson` (95 %), and `wilson` (95 %). Strict matching within half a duration over the full span and counting aliases apart as losses match `src/transitsieve/evaluate/match.py:judge` and `src/transitsieve/evaluate/run.py:loss_stage`. | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py` | ok |
| `preregistrations/phase1/2026-12-14.md:44-45` vs. `src/transitsieve/evaluate/run.py:cmd_evaluate` (lines 265–268) | All four eligibility rules—`>= 3` observed events (`MIN_EVENTS`), `expected_snr >= 10` (`MIN_SNR`, independent of the search), `duration <= 30 h` (`MAX_DURATION_HOURS`), and `a/R* > 1 + Rp/R*`—match `src/transitsieve/evaluate/eligibility.py` (verified in [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard)) and are recorded in the public `Evaluation` payload under `"eligibility"`. | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py` | ok |
| `preregistrations/phase1/2026-12-14.md:49-59` vs. `src/transitsieve/evaluate/run.py:summarize` (lines 183–196) | Outcome-reading rules—80 % exit target (point estimate with Clopper–Pearson lower bound reported), underpowered threshold (`< 30` eligible INJ1 trains), and 85 % development criterion—are interpretation rules applied to the `Evaluation` output rather than hard-coded evaluator flags; `summarize` emits all fields (`eligible`, `strict`, `fraction`, `clopper_pearson`, `wilson`) required to apply them without ambiguity. | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py` | ok |
| `preregistrations/phase1/2026-12-14.md:61-68` vs. `src/transitsieve/evaluate/run.py:dr25_reference,summarize,cmd_evaluate` (lines 167–204, 261–264) | All five secondary items are computed and emitted in the public `Evaluation` record: `inj2`/`inj3` strict recovery with intervals (`COHORTS`), catalogue/host strict and alias counts (`"catalogue"`, `"host"`), DR25 pipeline recovery on `Expected_MES >= 10`, `N_Transit >= 3`, `period < 100 d` (`dr25_reference`), controls with a signal and total control signals (`"controls"`), and losses by stage (`"preprocessing"`, `"search"`, `"alias"`). | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py` | ok |
| `preregistrations/phase1/2026-12-14.md:70-84` vs. `src/transitsieve/evaluate/run.py:guard,cmd_evaluate` (lines 62–79, 257–269) | Public output isolation holds: per-star `EvaluationRow` and `EvaluationIndex` records go only to `SealedLedger`, while `RecordStore` receives only aggregate counts and intervals in `Evaluation`. `guard` enforces both `ReviewAssent` (method SHA-256 and commit) and `Preregistration` (file SHA-256) before `evaluate --open` can run. | `preregistrations/phase1/2026-12-14.md`, `src/transitsieve/evaluate/run.py` | ok |

### Procedural disclosures

`preregistrations/phase1/2026-12-14.md` explicitly records two procedural deviations from the pilot plan's ideal sequence: (1) the preregistration was written after the `threshold` (905 stars) and `development` (2,697 stars) splits were evaluated, though before any sealed label, match, or count was seen (lines 8–19); and (2) `sde_threshold = 9.5` was chosen over the threshold rule's literal `9.0` (145 vs. 146 of 175 eligible INJ1 trains, avoiding 28 additional controls with a signal), while a post-development observation about SDE 11 is explicitly excluded from the sealed evaluation (lines 19–22, 33–36). Both disclosures are transparent and do not introduce any mismatch between the preregistration and the evaluator.

## Version 8

2026-12-14 21:03:36 CET · M1 (google/gemini-4-neon) · changed: Reproducibility

### Reproducibility (rev. 2, M1 (google/gemini-4-neon))

### Inspection vs. execution status

This review environment provides read-only access to the repository snapshot at commit `b29a1509c304` with no Python test runner and no GPU. Accordingly, **no tests were executed** during this review; all reproducibility findings below are based on **static inspection** of the test suite and fixtures.

- **Tests inspected (7 of 13 files in `tests/`)**: `tests/test_analysis.py`, `tests/test_cuda.py`, `tests/test_evaluate.py`, `tests/test_dossier.py`, `tests/test_phase1.py`, `tests/test_env.py`, plus the fixtures `tests/fixtures/golden-quiet.json` and `tests/fixtures/golden-expected-kepler-4.json`.
- **Tests not read (`not verified`)**: `tests/test_archive.py`, `tests/test_controls.py`, `tests/test_import_graph.py`, `tests/test_limits.py`, `tests/test_records.py`, `tests/test_report.py`, and `tests/fake_archive.py`. None of these unread files are used to support the verdict.
- **Assumption on CUDA parity without a GPU**: Consistent with [Scope and commit](#scope-and-commit), the inability to execute `tests/test_cuda.py` on a physical GPU in this environment is not treated as an automatic blocker, provided that direct inspection of the CUDA implementation ([Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend)) and the parity test code and tolerances reveals no correctness or numerical-divergence defect. Live GPU execution remains `not verified` and is tracked in [Risks and open points](#risks-and-open-points).

### Golden fixture and regression suite

The golden regression fixture in `tests/fixtures/golden-quiet.npz` and `tests/fixtures/golden-quiet.json` is a single real Kepler quarter (quarter 15, 4,780 cadences, pinned by `source_sha256` `237887e117490b385412f5ff9d249a65850a514c80947bbb4a610f5e34941a44`) into which `tests/test_analysis.py:golden_series` (lines 44–50) injects three deterministic trapezoid transits (`INJECTED`, line 25).

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4"]

`tests/test_analysis.py:test_golden_output_is_frozen` (lines 74–83) compares `period`, `t0`, `duration_hours`, `depth_ppm`, `sde`, `passes`, and `grid.periods` to 6 significant digits against `tests/fixtures/golden-expected-kepler-1.json` through `tests/fixtures/golden-expected-kepler-4.json`. Notably, `kepler-5` is not listed in `GOLDEN_METHODS` and there is no `tests/fixtures/golden-expected-kepler-5.json` (new) file in `tests/fixtures/`. Because `config/method-kepler-5.toml` differs from `config/method-kepler-4.toml` only in `sde_threshold` (`9.5` vs. `10.0`), and all three injected golden signals in `tests/fixtures/golden-expected-kepler-4.json` have SDE values between `16.4018` and `22.8806`, this does not indicate broken reproducibility, but adding a frozen golden snapshot for `kepler-5` is recorded as a non-blocking note in [Risks and open points](#risks-and-open-points).

### CUDA-vs-Astropy parity tests

`tests/test_cuda.py` (43 lines) is gated behind `TRANSITSIEVE_TEST_CUDA=1` so CPU-only CI runs skip it cleanly:

> `tests/test_cuda.py`: pytestmark = pytest.mark.skipif(os.environ.get("TRANSITSIEVE_TEST_CUDA") != "1", reason="requires built CUDA backend")

Its three tests cover the full numerical contract between `src/transitsieve/analysis/cuda.py`/`src/transitsieve/analysis/bls.cu` and `src/transitsieve/analysis/backends/astropy_cpu.py`:

1. **`test_spectrum` (lines 14–25)**: Compares CUDA and Astropy CPU spectra across 1,500 trial periods, 3 durations, 2 duration blocks, and both `("likelihood", True)` (weighted) and `("snr", False)` (unweighted) objectives, asserting `np.testing.assert_allclose` with `rtol=2e-13, atol=1e-14` on every `Spectrum` field (`power`, `duration`, `transit_time`, `depth`).
2. **`test_ties_keep_first_duration_and_phase` (lines 28–34)**: Runs both backends on a constant flux array (`np.ones_like(t)`) and asserts exact bitwise equality (`np.testing.assert_array_equal`) on all `Spectrum` fields to verify deterministic tie-breaking.
3. **`test_masked_passes_on_kepler_fixture` (lines 37–43)**: Runs full `analyse_series` on `golden_series()` using `config/method-kepler-6.toml` on both CPU and CUDA backends and asserts exact equality of `passes` and `signals`.

### Findings

| Location | Observation | Source read | Status |
|---|---|---|---|
| `tests/test_cuda.py:test_spectrum,test_ties_keep_first_duration_and_phase,test_masked_passes_on_kepler_fixture` (lines 11–43) | Opt-in GPU parity suite checks FP64 spectrum agreement (`rtol=2e-13, atol=1e-14`) for both `likelihood` and `snr`, exact tie-breaking equality, and end-to-end `analyse_series` equality on the golden fixture. Test code and tolerances are sound; GPU execution is `not verified`. | `tests/test_cuda.py` | ok (GPU execution `not verified`) |
| `tests/test_analysis.py:GOLDEN_METHODS,test_golden_finds_the_three_injected_transits,test_golden_output_is_frozen` (lines 20, 59–83) | Freezes golden outputs to 6 significant digits for `kepler-1` through `kepler-4` and verifies period, depth, duration, phase, event count, and SDE recovery. `kepler-5` is not in `GOLDEN_METHODS` (no `tests/fixtures/golden-expected-kepler-5.json` (new)), though `kepler-5` only changes `sde_threshold` from `10.0` to `9.5` below all three golden SDEs (`16.4`–`22.9`). Execution `not verified`. | `tests/test_analysis.py`, `tests/fixtures/golden-quiet.json`, `tests/fixtures/golden-expected-kepler-4.json` | ok (non-blocking note; execution `not verified`) |
| `tests/test_analysis.py:test_the_grid_keeps_every_transit_in_its_box_and_every_duration_under_its_ceiling` through `test_variability_is_removed_and_a_transit_stays` (lines 86–238) | Covers grid phase-step bounds, harmonic alias merging, binary odd/even and secondary-eclipse diagnostics, empty-mask termination, null-safe secondary errors, `masked_by_later` measurement, repeat-period aliasing, running-median/MAD normalization, and per-quarter variability removal. Execution `not verified`. | `tests/test_analysis.py` | ok (execution `not verified`) |
| `tests/test_evaluate.py:test_a_period_error_the_loose_check_accepts_fails_at_the_far_end_of_the_span` through `test_assignment_matches_exhaustive_small_graphs` (lines 24–206) | Covers full-span strict matching, half/double alias classification, exhaustive one-to-one assignment optimality, `inj3` grouping and KOI/EB deduplication, white- and red-noise eligibility, physicality cuts (`30 h` and `a/R* > 1 + Rp/R*`), DR25 reference cohorts, loss-stage attribution, published Clopper–Pearson/Wilson intervals, and every refusal/acceptance branch of `guard`. Execution `not verified`. | `tests/test_evaluate.py` | ok (execution `not verified`) |
| `tests/test_dossier.py:test_every_golden_dossier_passes_its_checks_and_names_no_time` through `test_a_repeat_at_the_same_period_is_named_as_such_and_an_alias_by_its_ratio` (lines 48–196) | Verifies deterministic JPEG rendering (`a == b`), baseline/size/metadata JPEG checks, leak-pattern rejection across 21 forbidden strings, byte/line/encoding budgets, band ordering and limits, `template_sha256` sensitivity, pseudonym stability/collision handling, and dossier import isolation. Execution `not verified`. | `tests/test_dossier.py` | ok (execution `not verified`) |
| `tests/test_phase1.py:test_the_sample_has_its_sizes_and_is_drawn_by_its_seed` through `test_the_public_record_names_no_stratum_and_no_split_and_analysis_runs_each_stars_one_task` (lines 67–142) | Verifies deterministic seeded Phase 1 sampling, stratum sizes, physicality cut at draw time, per-cell split ratios, and absence of stratum/split leakage in the public `Sample` record. Execution `not verified`. | `tests/test_phase1.py` | ok (execution `not verified`) |
| `tests/test_env.py:test_env_names_every_dependency_and_the_numeric_backend,test_env_is_the_same_twice` (lines 7–20) | Verifies reproducible environment reporting (`python 3.13.*`, wheel-installed numeric packages with named BLAS, 64-hex lock SHA-256, and idempotent `environment()` output). Execution `not verified`. | `tests/test_env.py` | ok (execution `not verified`) |

No reproducibility defects were found in the inspected tests or fixtures. Before running `transitsieve evaluate --open`, the operator should execute `pytest` (with `TRANSITSIEVE_TEST_CUDA=1` on the target GPU host if CUDA is used) to close the execution gap noted in [Risks and open points](#risks-and-open-points).

## Version 9

2026-12-14 21:04:00 CET · M1 (google/gemini-4-neon) · changed: Risks and open points

### Risks and open points (rev. 2, M1 (google/gemini-4-neon))

### Open decisions

1. **Accepting static inspection of CUDA parity without GPU execution (assumption)**
   - *Context*: This review environment has no GPU and no Python test runner, so `tests/test_cuda.py` and the CUDA backend (`src/transitsieve/analysis/cuda.py`, `src/transitsieve/analysis/bls.cu`, `src/transitsieve/analysis/backends/cuda_bls.py`) could not be executed. Static inspection found no correctness or numerical-divergence defects (see [Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend) and [Reproducibility](#reproducibility)).
   - *Recommendation*: Accept static inspection for pre-freeze assent, and require the operator to run `pytest`—including `TRANSITSIEVE_TEST_CUDA=1 pytest tests/test_cuda.py` on the target GPU host if CUDA is used—at commit `b29a1509c304` before invoking `transitsieve evaluate --open`.

2. **Rollback wording for `kepler-0..6`**
   - *Context*: The brief refers to keeping "the earlier method versions kepler-0..6", whereas `config/method-kepler-6.toml` (dated 2026-12-10, `sde_threshold = 9.0`) is chronologically later than `config/method-kepler-5.toml` (dated 2026-12-09, `sde_threshold = 9.5`) and represents the unselected threshold-split variant (see [Method file](#method-file)).
   - *Recommendation*: Leave all seven files (`config/method-kepler-0.toml` through `config/method-kepler-6.toml`) untouched in `config/` so both rollback to `kepler-0`..`kepler-4` and reproducibility of the `kepler-6` threshold-split run remain intact, and clarify the wording in future freeze briefs.

3. **Adding a frozen golden snapshot for `kepler-5`**
   - *Context*: `tests/test_analysis.py` (`GOLDEN_METHODS`, line 20) freezes `kepler-1` through `kepler-4`, with no `tests/fixtures/golden-expected-kepler-5.json` (new). Because `config/method-kepler-5.toml` differs from `config/method-kepler-4.toml` only in `sde_threshold` (`9.5` vs. `10.0`), well below the three golden SDEs (`16.4018`–`22.8806` in `tests/fixtures/golden-expected-kepler-4.json`), reproducibility is unaffected.
   - *Recommendation*: Do not block `kepler-5` freeze on this; add `kepler-5` to `GOLDEN_METHODS` and commit `tests/fixtures/golden-expected-kepler-5.json` (new) in a post-freeze housekeeping commit.

### Evidence gaps (`not verified`)

None of the items below are used to support [Verdict](#verdict):

| Item | Why `not verified` | Recommendation |
|---|---|---|
| External pilot-plan section (`phi-space`, `docs/exoplanet-transit-search-plan-2026-12-05.en.md`, "Code review before freeze") | Outside `jeamy/transitsieve` and unavailable in the readable sources. | Operator confirms before opening that no extra policy requirement in that document falls outside the scope reviewed here. |
| Git commit history beyond `b29a1509c304` | Only the tree snapshot at `b29a1509c304` is readable; motivating cases were verified from inline changelogs in `config/method-kepler-0.toml`..`config/method-kepler-6.toml`, `config/sample-phase1.toml`, and `preregistrations/phase1/2026-12-14.md`. | Rely on the inline changelogs and preregistration disclosures; no repository change needed. |
| Runtime execution of `tests/` and `kepler-3` CPU benchmark | No Python runner or GPU is available in this review environment; the 47 % CPU-reduction note in `config/method-kepler-3.toml` and `config/method-kepler-5.toml` was not re-measured. | Execute the full `pytest` suite (with `TRANSITSIEVE_TEST_CUDA=1` on the GPU host) at `b29a1509c304` before `transitsieve evaluate --open`. |
| Unread auxiliary test files (`tests/test_archive.py`, `tests/test_controls.py`, `tests/test_import_graph.py`, `tests/test_limits.py`, `tests/test_records.py`, `tests/test_report.py`, `tests/fake_archive.py`) | Outside the deep-dive reading split; not inspected. | Cover them via the operator's full `pytest` run prior to opening the sealed split. |
| Runtime `RecordStore` state for `ReviewAssent` and `Preregistration` | Stored outside the git repository; only the guard code in `src/transitsieve/evaluate/run.py:guard` was inspected. | Record `ReviewAssent` (`method = ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, `commit = b29a1509c304`) and `Preregistration` (`sha256 = 238a626b5f18e9952388531f01ac313a9a81b3dc6a29182a5e2c5f4cf0bb9eb8`) for `kepler-5` before running `transitsieve evaluate --open --preregistration preregistrations/phase1/2026-12-14.md`. |

### Non-blocking notes

These documentation nits do not affect runtime behavior, evaluation integrity, or reproducibility, and should **not** be edited before freeze because doing so would invalidate hashes already pinned in `preregistrations/phase1/2026-12-14.md`:

- `src/transitsieve/evaluate/eligibility.py:4`: Module docstring still states "a reference duration of at most 15 h", whereas line 7 and `MAX_DURATION_HOURS = 30.0` (line 34) enforce 30 h. *Recommendation*: Fix in a post-freeze commit (editing `src/transitsieve/evaluate/eligibility.py` now would change `evaluator_digest` `6bc46423f52a`).
- `config/method-kepler-5.toml:59`: Inline comment on `min_snr = 20.0` still contains the word `provisional`. *Recommendation*: Leave `config/method-kepler-5.toml` untouched so its SHA-256 (`ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`) remains unchanged.

## Version 10

2026-12-14 21:04:16 CET · M1 (google/gemini-4-neon) · changed: Verdict

### Verdict (rev. 2, M1 (google/gemini-4-neon))

**ASSENT** — commit `b29a1509c304` (`b29a150`).

Method `kepler-5` in `jeamy/transitsieve` at commit `b29a1509c304` passes pre-freeze code review and is approved for freeze and a single sealed Phase 1 evaluation via `transitsieve evaluate --open`.

### Basis for assent

No verified finding across the reviewed components meets the blocking bar defined in [Scope and commit](#scope-and-commit):

- **Method file and rollback**: `config/method-kepler-5.toml` matches its pinned SHA-256 (`ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`, `script:s8466554e`), traces cleanly to its motivating cases, and leaves `config/method-kepler-0.toml` through `config/method-kepler-6.toml` intact ([Method file](#method-file)).
- **Analysis worker and CUDA backend**: Static inspection of `src/transitsieve/analysis/`—including `src/transitsieve/analysis/cuda.py`, `src/transitsieve/analysis/bls.cu`, and `src/transitsieve/analysis/backends/cuda_bls.py` against `src/transitsieve/analysis/backends/astropy_cpu.py`—found no correctness bugs or numerical divergences ([Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend)).
- **Dossier template**: Static inspection of `src/transitsieve/dossier/` found no leakage paths or rendering-contract violations ([Dossier template](#dossier-template)).
- **Evaluator and sealed guard**: `src/transitsieve/evaluate/run.py:guard` and `src/transitsieve/cli.py` enforce both `ReviewAssent` (matching `kepler-5`, the method file SHA-256, and a non-empty commit) and `Preregistration` (matching `kepler-5` and the preregistration file SHA-256) before `SealedLedger` rows are read or workers are started ([Evaluator and the sealed guard](#evaluator-and-the-sealed-guard)).
- **Preregistration alignment**: All measures, targets, eligibility criteria, secondary items, output-isolation rules, and the evaluator digest (`6bc46423f52a`, `script:seb44cf3c`) in `preregistrations/phase1/2026-12-14.md` match `src/transitsieve/evaluate/` ([Preregistration](#preregistration)).
- **Reproducibility**: Inspection of the core test suite (`tests/test_analysis.py`, `tests/test_cuda.py`, `tests/test_evaluate.py`, `tests/test_dossier.py`, `tests/test_phase1.py`, `tests/test_env.py`) and golden fixtures found no broken reproducibility ([Reproducibility](#reproducibility)).

### Pinned records for `transitsieve evaluate --open`

To satisfy `src/transitsieve/evaluate/run.py:guard` when opening the sealed Phase 1 split for `kepler-5`, record the following exact values in `RecordStore`:

- **`ReviewAssent` (`kepler-5`)**:
  - `commit`: `b29a1509c304`
  - `method`: `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` (`config/method-kepler-5.toml`, `script:s8466554e`)
- **`Preregistration` (`kepler-5`)**:
  - `sha256`: `238a626b5f18e9952388531f01ac313a9a81b3dc6a29182a5e2c5f4cf0bb9eb8` (`preregistrations/phase1/2026-12-14.md`, `script:seb44cf3c`)
- **Evaluator digest**: `6bc46423f52a` (`src/transitsieve/evaluate/*.py`, `script:seb44cf3c`)

Non-blocking documentation nits, the test-execution and GPU-execution gap, and open operational choices are tracked separately in [Risks and open points](#risks-and-open-points) and do not block this `ASSENT`.
