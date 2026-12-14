# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-14 20:52:38 CET · M1 (google/gemini-4-neon) · changed: Scope and commit, Method file, Analysis worker and the CUDA backend, Dossier template, Evaluator and the sealed guard, Preregistration, Reproducibility, Risks and open points, Verdict

### Scope and commit (rev. 1, M1 (google/gemini-4-neon))

State the exact review target (`jeamy/transitsieve` at commit `b29a1509c304`, method `kepler-5`) and the binary freeze decision governing a single Phase 1 sealed opening via `transitsieve evaluate --open`. Explicitly name what is left out: sealed labels, opening the split, the external pilot plan (`

### Method file (rev. 1, M1 (google/gemini-4-neon))

Verify `config/method-kepler-5.toml` by computing its full SHA-256 via `RUN` (`script:<id>`) and trace its parameters to the motivating cases preserved in the repository. Confirm the rollback path by documenting that `config/method-kepler-0.toml` through `method-kepler-6.toml` remain untouched and c

### Analysis worker and the CUDA backend (rev. 1, M1 (google/gemini-4-neon))

Review `src/transitsieve/analysis/` (`read.py`, `prep.py`, `variability.py`, `search.py`, `measure.py`, `run.py`, and `backends/`) against `method-kepler-5.toml`, citing file and line or function for every claim. Assess numerical and behavioral parity between the CUDA BLS backend (`cuda.py`, `bls.cu

### Dossier template (rev. 1, M1 (google/gemini-4-neon))

Review `src/transitsieve/dossier/` (`band.py`, `checks.py`, `sheet.py`, `text.py`, `style.mplstyle`) to confirm that generated candidate dossiers faithfully render the analysis metrics and diagnostic checks without misrepresenting results or leaking sealed labels.

### Evaluator and the sealed guard (rev. 1, M1 (google/gemini-4-neon))

Audit `src/transitsieve/evaluate/` (`match.py`, `eligibility.py`, `intervals.py`, `references.py`, `run.py`) for matching logic, eligibility rules, and interval calculations, citing exact files and lines. Independently verify that the sealed guard cannot be bypassed without both `ReviewAssent` and t

### Preregistration (rev. 1, M1 (google/gemini-4-neon))

Check `preregistrations/phase1/2026-12-14.md` to confirm that its measures, targets, and eligibility criteria match what `src/transitsieve/evaluate/` actually computes. Verify the preregistration's recorded SHA-256 digests (`config/method-kepler-5.toml` and `evaluator_digest` over `src/transitsieve/

### Reproducibility (rev. 1, M1 (google/gemini-4-neon))

Inspect `tests/`, the golden fixture, and the CUDA-vs-Astropy tests to evaluate how well the suite pins pipeline outputs and determinism. Explicitly distinguish tests inspected in the repository from tests executed, flagging missing runtime or GPU execution evidence rather than treating it as verifi

### Risks and open points (rev. 1, M1 (google/gemini-4-neon))

List every open decision, residual risk, and non-blocking note (including cosmetic docstring discrepancies and evidence gaps from the read-only snapshot) with a concrete recommendation for each.

### Verdict (rev. 1, M1 (google/gemini-4-neon))

Deliver a strictly binary verdict: either `ASSENT` with commit hash `b29a1509c304`, or `REQUIRED CHANGES` with each blocking item tied to a file, line or function, and reason.

## Version 2

2026-12-14 20:53:06 CET · M1 (google/gemini-4-neon) · changed: Scope and commit

### Scope and commit (rev. 2, M1 (google/gemini-4-neon))

### Review target and freeze decision

This pre-freeze code review audits the `jeamy/transitsieve` repository at commit `b29a1509c304` (short hash `b29a150`) for method version `kepler-5` (`config/method-kepler-5.toml`). The review produces a strictly binary decision in [Verdict](#verdict): either `ASSENT` (with commit hash `b29a1509c304`) authorizing the freeze of `kepler-5` and a single opening of the sealed Phase 1 split via `transitsieve evaluate --open`, or `REQUIRED CHANGES` listing each blocking defect by file, location, and reason.

In `src/transitsieve/cli.py` (`main` and `_evaluate`), the CLI exposes the sealed opening flag as:

> `src/transitsieve/cli.py`:     ev.add_argument("--open", action="store_true", help="evaluate stars of the sealed group (needs review assent)")

### Included subsystems

The audit covers the repository components required to verify `kepler-5` before freeze:

- **Method configuration and rollback**: `config/method-kepler-5.toml`, its full SHA-256 digest, motivating-case traceability, and preservation of `config/method-kepler-0.toml` through `config/method-kepler-6.toml` ([Method file](#method-file)).
- **Analysis pipeline and CUDA BLS**: `src/transitsieve/analysis/` and its CUDA backend against Astropy ([Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend)).
- **Candidate dossiers**: `src/transitsieve/dossier/` ([Dossier template](#dossier-template)).
- **Evaluator and sealed guard**: `src/transitsieve/evaluate/` for matching, eligibility, intervals, and the `ReviewAssent` / preregistration-hash guard ([Evaluator and the sealed guard](#evaluator-and-the-sealed-guard)).
- **Preregistration alignment**: `preregistrations/phase1/2026-12-14.md` against the evaluator's actual computations and recorded digests ([Preregistration](#preregistration)).
- **Reproducibility**: `tests/`, the golden fixture, and the CUDA-vs-Astropy tests ([Reproducibility](#reproducibility)).

### Explicitly left out

The following items are outside the scope of this review and are not claimed as verified:

- **Sealed labels and opening the split**: The review room never accesses sealed labels and does not execute `transitsieve evaluate --open`. Only development and threshold figures recorded in `preregistrations/phase1/2026-12-14.md` are used.
- **External pilot plan**: The pilot plan referenced in the brief ("phi-space docs/exoplanet-transit-search-plan-2026-12-05.en.md", section "Code review before freeze") is not present in `jeamy/transitsieve` at `b29a1509c304` and cannot be verified here.
- **Git commit history beyond the pinned snapshot**: The read-only review environment exposes the repository tree at `b29a1509c304` rather than full `git log` history; traceability to motivating cases therefore relies only on evidence preserved inside the snapshot (such as configuration comments and test names), with any history gap noted in [Risks and open points](#risks-and-open-points).
- **Runtime and GPU test execution**: This review is a static code audit supplemented by sandboxed digest calculations (`RUN`). It does not execute `pytest` or CUDA kernels on GPU hardware; tests inspected in the repository are distinguished from tests executed in [Reproducibility](#reproducibility).
- **Unrelated repository changes**: No edits are proposed to other method versions (`config/method-kepler-0.toml` through `config/method-kepler-6.toml`) or to unrelated pipeline stages.

## Version 3

2026-12-14 20:53:33 CET · M2 (openai/gpt-6.2-sol) · changed: Method file

### Method file (rev. 2, M2 (openai/gpt-6.2-sol))

### Configuration identity

At `b29a1509c304`, `script:s914017bb` computed the SHA-256 of all 6,233 UTF-8 bytes returned for `config/method-kepler-5.toml`:

`ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`

The full digest matches the value in `preregistrations/phase1/2026-12-14.md` (lines 28–30). The active threshold is 9.5, also as recorded in the preregistration. `config/method-kepler-5.toml` (lines 27–28) states that each run pins the method by the file’s hash and that a parameter change creates a new method version.

> `config/method-kepler-5.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)

### Motivating cases preserved in the snapshot

The table traces settings to the development cases described in the configuration comments. It does not independently reproduce those runs or verify the commit history behind the comments.

| Setting in `kepler-5` | Recorded motivation and source |
|---|---|
| Repeat tolerance of 0.5%, separate from the 0.2% harmonic tolerance | On the planet anchor, a systematic near 13.03 d occupied four of five passes. The later development run also split peaks at 13.03 and 13.08 d into two candidates at 0.2%. The comments trace the decision to record repeats as aliases and then widen the repeat tolerance (`config/method-kepler-5.toml`, lines 17–26 and 77–83). |
| Running-median/MAD spectrum normalization; 6,667-period blocks | Raw-power peaks at 65 and 92 d outranked the 0.85 d planet anchor. The later grid change reduced the block from 10,000 to 6,667 periods to retain approximately the same period span on the coarser grid (`config/method-kepler-5.toml`, lines 10–19 and 81–84). |
| Variability search capped at half the detrending window, with per-quarter sinusoidal fits | Rotation at 0.97 d filled every candidate slot for an INJ1 star. The comments describe removing short-period variability when a per-quarter sinusoid fits it better than a box (`config/method-kepler-5.toml`, lines 21–22 and 53–58). |
| Grid oversampling of 2 and BLS oversampling of 5 | The comments report 47% less CPU per pass in an eight-curve comparison, with the tested trains retaining their peaks and no margin over the best competing peak dropping by more than 0.9 SDE (`config/method-kepler-5.toml`, lines 10–15 and 60–64). |
| One-hour duration floor; stellar ceiling of twice the circular duration; 15-hour fallback | The comments report that 0.5% of the acceptance injections were shorter than one hour, 13.6% exceeded 15 hours, and none exceeded twice the circular duration. The 15-hour value is a search fallback when stellar radius or mass is unavailable, not a universal search ceiling (`config/method-kepler-5.toml`, lines 65–69). |
| SDE threshold of 9.5 | The configuration traces the preceding increase to 10 to the 80 T3 controls, then records that 142 of 175 eligible INJ1 trains recovered strictly at 10, short of the 85% threshold-split criterion (`config/method-kepler-5.toml`, lines 2–9 and 75). The preregistration supplies the final decision: thresholds 10, 9.5, and 9.0 recovered 142, 145, and 146 of 175, respectively. None reached 85%. The fallback rule would have selected 9.0; the user chose 9.5 because 9.0 gained one train at the cost of 28 more controls with a signal (`preregistrations/phase1/2026-12-14.md`, lines 38–42). |

**Recommendation on the threshold decision:** Treat 9.5 as the documented pre-opening override, not as the result of applying the fallback rule. Record the override explicitly in the freeze decision; do not silently substitute 9.0 or tune the threshold after opening (`preregistrations/phase1/2026-12-14.md`, lines 38–42 and 73–77).

### Rollback and preservation

The `config/` listing at `b29a1509c304` confirms that all seven version files coexist: `config/method-kepler-0.toml`, `config/method-kepler-1.toml`, `config/method-kepler-2.toml`, `config/method-kepler-3.toml`, `config/method-kepler-4.toml`, `config/method-kepler-5.toml`, and `config/method-kepler-6.toml`. The freeze requires no edits to any of them, including `kepler-6`. Preserve the exact `kepler-5` bytes identified above; for a rollback run outside the sealed evaluation, select the existing configuration for the intended version rather than rewriting the pinned file. A rollback does not authorize evaluating the same sealed split again (`config/method-kepler-5.toml`, lines 27–28; `preregistrations/phase1/2026-12-14.md`, lines 73–74).

The listing confirms coexistence, not byte-for-byte preservation across prior commits or rollback execution. Before recording the freeze, confirm that the freeze diff leaves all seven version files unchanged relative to `b29a1509c304`.

## Version 4

2026-12-14 20:53:42 CET · M3 (anthropic/claude-opus-5-5) · changed: Analysis worker and the CUDA backend

### Analysis worker and the CUDA backend (rev. 2, M3 (anthropic/claude-opus-5-5))

### What was read, and what was not

This section relies only on files the author read at `b29a1509c304`:

- `config/method-kepler-5.toml` (lines 1–88)
- `src/transitsieve/analysis/search.py` (lines 1–200 of 236)
- `src/transitsieve/analysis/cuda.py` (lines 1–78, whole file)
- `src/transitsieve/analysis/backends/cuda_bls.py` (lines 1–29, whole file)
- the directory listings of `src/transitsieve/analysis` and `src/transitsieve/analysis/backends`
- the `cuda` search hits in `tests/*.py`

The following files exist in the listing but were **not read**: `bls.cu`, `read.py`, `prep.py`, `variability.py`, `measure.py`, `run.py`, `timing.py`, `backends/astropy_cpu.py` and `backends/base.py`. The lines 201–236 of `search.py`, which hold the alias merge, were not read either.

No claim below concerns these files. The section does not assess any of the following:

- the `[read]`, `[preprocess]`, `[detrend]`, `[variability]` and `[measure]` stages;
- the kernel's arithmetic in `bls.cu`;
- the Astropy reference adapter.

These gaps are listed under [Risks and open points](#risks-and-open-points). They block ASSENT until a reader covers them; see the last subsection here.

### Search grid and durations against the method file

`period_grid` in `src/transitsieve/analysis/search.py` takes the logarithmic step from `grid.oversampling` and `grid.duration_min_hours`:

> `src/transitsieve/analysis/search.py`:     ratio = 1 - d_min / (g["oversampling"] * span)

This matches the formula stated in the config:

> `config/method-kepler-5.toml`: oversampling = 2.0              # the step keeps a transit in its box over the whole span: df <= D_min / (OS * P * T)

The bounds come from `period_min_days` (0.5) and `period_max_days` (100.0). The code reads them as `f_max, f_min = 1 / g["period_min_days"], 1 / g["period_max_days"]`.

`ceiling_days` applies two caps:

- `duration_cap_dcirc` × `d_circ_days` when the star has both a radius and a mass;
- otherwise `duration_max_hours_fallback / 24`.

In both cases the result is then capped at `duration_max_duty * period`. This agrees with the config's statement "2 * D_circ(P, R*, M*), no 15 h cap" for stars with stellar parameters. Stars without radius or mass still get the 15 h fallback by design (`duration_max_hours_fallback = 15.0`).

`plan` makes the allowed duration count monotonic with `np.maximum.accumulate(allowed)`. This keeps the blocks contiguous, and each block searches `durs[:count]`.

**Note (non-blocking).** The accumulate step means a period in a later block can be searched with durations above its own duty cap. Only the first period of each block is guarded against `D < P`, and that guard sits in the CUDA path (see below). This is consistent with the docstring ("the allowed set only grows with the period"), so it is recorded as a design property, not a defect.

### Sieve against `[search]`

`sieve` reads every `[search]` key the config sets:

| Config key | Where `sieve` uses it |
|---|---|
| `sde_threshold` | `level < s["sde_threshold"]` |
| `k_max` | the loop bound |
| `max_passes` | `s.get("max_passes", s["k_max"])` |
| `mask_buffer` | `c.duration * (0.5 + s["mask_buffer"])` |
| `repeat_tolerance` | used in place of `harmonic_tolerance` for repeats |
| `spectrum_block`, `spectrum_mad_floor` | passed to `normalized` |
| `bls_oversample` | read from `[grid]` as `method["grid"].get("bls_oversample", 10)` |

kepler-5 sets `max_passes = 10`, so the repeat branch is active:

> `src/transitsieve/analysis/search.py`:         repeat = same is not None and "max_passes" in s

This matches the kepler-0 → kepler-1 motivating case in the config header, where a quasi-periodic systematic near 13.03 d filled K_max.

The SDE is computed on the normalized spectrum `z`. The raw SDE is kept beside it as `sde_raw`, as the kepler-1 → kepler-2 note describes. The threshold value 9.5 is taken straight from the file, so the kepler-4 → kepler-5 change is the only thing that distinguishes kepler-5's sieve from kepler-4's. The SHA-256 of the config pins it (see [Method file](#method-file)).

The stop reasons `empty_mask`, `invalid_spectrum` and `below_threshold` are recorded explicitly. The `invalid_spectrum` comment cites the 4050047 scr3 case under kepler-3.

The alias merge (`harmonics`, `harmonic_epoch_tolerance`) is in the unread lines 201–236 and is **not verified**.

### CUDA backend: dispatch

How the CUDA library is selected depends on how `search.spectrum` is called:

- `backend="cuda"` sends the **whole** period grid to `src/transitsieve/analysis/cuda.py`:

  > `src/transitsieve/analysis/search.py`:         from . import cuda as adapter

- `Banded` in `src/transitsieve/analysis/backends/cuda_bls.py` splits the grid at `max_cuda_days`. It sends the short periods to CUDA and the long periods to `astropy_cpu`, and is reached only when an object with `.spectrum` is passed as the backend.

Which of these two `run.py` (and `transitsieve evaluate`) actually uses, and with what `max_cuda_days`, was not read. Because of that, the backend that produced or will produce the Phase 1 runs is unknown to this review.

`Banded` remaps the block indices so that each sub-plan's blocks start at 0, with `max(a, start) - start, min(b, stop) - start`. It then concatenates the parts in period order. This is consistent with the shape check in `search.spectrum`:

> `src/transitsieve/analysis/search.py`:     if any(v.shape != p.periods.shape for v in vars(result).values()):

### CUDA backend: inputs to the kernel (`cuda.py`, function `spectrum`)

- **Time epoch.** Times are shifted by `epoch = np.min(t)` before the kernel runs, and `phase + epoch` is returned. This restores absolute `transit_time` for masking.
- **Weights and centring.** With `dy` present, the weights are `1/dy**2`. The flux is centred on the **unweighted** median:

  > `src/transitsieve/analysis/cuda.py`:     flux = np.ascontiguousarray((y - np.median(y)) * weights)

  Whether `astropy_cpu.py`, or Astropy's own `BoxLeastSquares`, centres the same way was not read. It is an open parity question for weighted inputs. `sieve` passes `dy[keep]`, so it applies whenever a `dy` is supplied.
- **Duration filter.** For each block, durations at or above the block's first period are dropped silently: `durations = durations[durations < periods[0]]`. The phase step is `durations.min() / oversample`. This matches the config's meaning of `bls_oversample` ("phase bins per shortest duration of a call").
- **Rounding of durations.** Durations are quantised to `widths = np.floor(durations / step + 0.5)` phase bins. The returned `duration` therefore depends on how `bls.cu` maps the widths back. That mapping is unread.
- **Library check.** The native library is loaded from `Path(sys.prefix) / "lib/transitsieve/bls.so"`. It is rejected if it lacks `bls_v2`, and `bls_check()` must return no error.

  **Note (reproducibility).** Nothing in `cuda.py` records a hash or version of `bls.so`. The config header says a run pins the method by the config's SHA-256 only. A rebuilt kernel would therefore leave the MethodVersion unchanged.

### CUDA-vs-Astropy parity evidence

`tests/test_cuda.py` contains three calls with `backend="cuda"`: lines 23, 32 and 41. Line 41 runs a full `analyse_series`. The whole module is skipped unless an environment variable is set:

> `tests/test_cuda.py`: pytestmark = pytest.mark.skipif(os.environ.get("TRANSITSIEVE_TEST_CUDA") != "1", reason="requires built CUDA backend")

The tolerances in that file were not read. No output of an executed GPU run is in the snapshot. CUDA parity is therefore **inspected, not executed**, in line with the table's decision. No numerical agreement is claimed here.

### What this section asks of the verdict

1. **Backend for the sealed opening.** The backend used by `transitsieve evaluate --open` must be named. This means reading `src/transitsieve/analysis/run.py` and recording its default and the `Banded.max_cuda_days` value.

   *Recommendation:* run the sealed split on the Astropy CPU backend. Otherwise, attach an executed `TRANSITSIEVE_TEST_CUDA=1` run of `tests/test_cuda.py` on the freeze commit, with its log. Without one of the two, this is a REQUIRED CHANGE against `run.py` (reason: the measured numbers could come from an unverified kernel).
2. **Kernel provenance.** Record a SHA-256 of `bls.so` (or of `bls.cu` plus the build script) in the run record whenever the CUDA path is used. This is a REQUIRED CHANGE against `src/transitsieve/analysis/cuda.py`, function `library`, if CUDA is chosen; it is not needed if the CPU backend is chosen.
3. **Unread stages.** `read.py`, `prep.py`, `variability.py`, `measure.py`, `bls.cu`, `backends/astropy_cpu.py` and lines 201–236 of `search.py` must be read against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys before ASSENT. Until then, this section supports neither verdict for them.

## Version 5

2026-12-14 20:54:14 CET · M1 (google/gemini-4-neon) · changed: Dossier template

### Dossier template (rev. 2, M1 (google/gemini-4-neon))

### Scope of inspection

All six files in `src/transitsieve/dossier/` were read in full at `b29a1509c304`: `src/transitsieve/dossier/__init__.py` (line 1), `src/transitsieve/dossier/text.py` (lines 1–143), `src/transitsieve/dossier/sheet.py` (lines 1–227), `src/transitsieve/dossier/checks.py` (lines 1–139), `src/transitsieve/dossier/band.py` (lines 1–45), and `src/transitsieve/dossier/style.mplstyle` (lines 1–20). Callers outside `src/transitsieve/dossier/` that assemble inputs or write dossier artifacts to disk were not read here, and no rendering tests were executed (see [Reproducibility](#reproducibility)).

### Whitelisted text rendering (`text.py`)

`Facts` (`src/transitsieve/dossier/text.py`, lines 25–53) defines a frozen whitelist of fields that can reach a reviewer. `facts_of` (`src/transitsieve/dossier/text.py`, lines 56–74) copies only those fields from a `Signal` payload, a `QualityCut` payload (counts and removed variability periods), and the sheet's event summary, leaving behind the reference epoch, absolute event times, sieve pass number, raw BLS power, and detector column names.

`render` (`src/transitsieve/dossier/text.py`, lines 98–143) formats:

- the measurement table (period, duration, depth and error, depth SNR, SDE, transits with data, odd/even depths and significance, secondary depth and significance, crowding, flux fraction, centroid shift in mas and significance, and optional single-transit median depth and `> 3 σ` outlier count);
- `## Alternatives found by the search` (period aliases with period ratio and SDE, plus sibling signals in the same light curve with pseudonym and period ratio);
- `## Data and cuts` (points used/read, upward outliers clipped, and up to four removed variability periods).

Diagnostic metrics (odd/even, secondary eclipse, centroid shift) are rendered as numerical values without turning them into a classification verdict. `sig_digits` (`src/transitsieve/dossier/text.py`, lines 77–84) groups digits by thousands, avoids scientific notation, and clamps values with `abs(x) < 1e-3` to `"< 0.001"` or `"> -0.001"` so formatting cannot emit long digit runs that resemble catalogue identifiers. `ppm` (lines 87–92) and `sigma` (lines 95–96) render missing (`None`) values as `"n/a"`.

### Plot sheet and determinism (`sheet.py`, `style.mplstyle`)

`figure` (`src/transitsieve/dossier/sheet.py`, lines 140–194) renders seven panels from plain NumPy arrays in `SheetInput` (lines 36–54) at fixed dimensions `1568 × 780` pixels (`DPI = 100`, lines 29 and 142):

1. normalized light curve before detrending with fitted trend, plotted against `days = x.time - x.time[0]` (relative days from the first point, with no absolute timestamps or segment boundaries);
2. detrended light curve with in-transit points highlighted;
3. phase fold at `x.period` with binned points and box-model depth;
4. odd transits (`epoch % 2 == 1`);
5. even transits (`epoch % 2 == 0`);
6. secondary window half a period later (`t0 + 0.5 * period`);
7. single-transit depth against transit number from `events_of` (lines 61–77), which shifts transit numbers by `nums[0] - nums[0] % 2` so numbering starts at `0` or `1` while preserving odd/even parity.

`event_summary` (`src/transitsieve/dossier/sheet.py`, lines 80–86) computes the inverse-variance weighted mean depth and counts single transits differing from that mean by more than `3 * e`, matching the text table's `"Single transits off the mean depth by over 3 σ"` row (`src/transitsieve/dossier/text.py`, line 127).

For deterministic, metadata-free output, `sheet.py` selects matplotlib's `Agg` backend (line 23), applies `src/transitsieve/dossier/style.mplstyle` (lines 1–20: `DejaVu Sans`, `axes.formatter.useoffset: False`, `axes.formatter.use_mathtext: False`, `path.simplify: False`), and encodes via Pillow in `encode` (lines 209–212) as baseline 4:4:4 JPEG (`progressive=False`, `subsampling=0`, `optimize=True`) with no Exif, ICC profile, or comment. `render` (lines 215–227) selects the highest quality in `QUALITIES` (`90` down to `50`) at or under `TARGET_BYTES` (`250_000`), falling back to `MAX_BYTES` (`400_000`), or raising `ValueError`.

### Leakage checks, band assembly, and template digest (`checks.py`, `band.py`)

`text_leaks` (`src/transitsieve/dossier/checks.py`, lines 45–50) scans dossier and band text against `WORDS` (lines 20–31) and `PATTERNS` (lines 32–42), blocking mission/catalogue/archive names (`kepler`, `kic`, `koi`, `tess`, `gaia`, etc.), time scales (`bjd`, `bkjd`, `mjd`, etc.), observing segments (`quarter`, `sector`, `Q\d{1,2}`, `S\d{1,3}`), cadences, detector column names (`pdcsap`, `sap`, `crowdsap`, `mom_centr1`, etc.), experiment and label vocabulary (`injection`, `injected`, `inj1`–`inj3`, `inverted`, `scrambled`, `control`, `ledger`, `confirmed`, `disposition`), sky coordinates, and any run of six or more digits (`\d{6,}`).

> `src/transitsieve/dossier/checks.py`:     (re.compile(r"\d{6,}"), "a run of six or more digits"),

`text_budget` (`src/transitsieve/dossier/checks.py`, lines 53–66) enforces `MAX_BYTES = 2048`, `MAX_LINES = 45`, LF-only line endings, no BOM, and BMP-only characters; `dossier_problems` (lines 69–70) combines `text_leaks` and `text_budget`.

`jpeg_problems` (`src/transitsieve/dossier/checks.py`, lines 73–114) parses JPEG markers up to start-of-scan (`0xDA`) and rejects files over `400_000` bytes, non-baseline frames (`marker != 0xC0`), dimensions other than `1568 × 780`, non-JFIF `APP0` segments, any `APP1`–`APP15` metadata segment, or any JPEG comment (`0xFE`).

`band` (`src/transitsieve/dossier/band.py`, lines 29–45) assembles ranked dossiers into a single `# Band` document, rejecting empty bands, duplicate pseudonyms, or mismatched `# Signal {pid}\n` headers, and refusing output with `ValueError` whenever `checks.band_problems(out)` reports a leak or budget violation (`BAND_BYTES = 45_000`, `BAND_LINES = 900`, or any 300-line window over `16_000` bytes in `src/transitsieve/dossier/checks.py`, lines 117–139).

`template_sha256` (`src/transitsieve/dossier/band.py`, lines 20–26) hashes all five template-shaping files (`text.py`, `sheet.py`, `style.mplstyle`, `checks.py`, `band.py`) with filename and byte-length framing:

> `src/transitsieve/dossier/band.py`: TEMPLATE_FILES = ("text.py", "sheet.py", "style.mplstyle", "checks.py", "band.py")

### Assessment

No blocking defects were found in `src/transitsieve/dossier/`. The whitelist (`Facts`), relative-time plotting (`SheetInput` / `figure`), leakage and JPEG checks (`checks.py`), band refusal (`band.py`), and template digest (`template_sha256`) are consistent with faithful, non-leaking dossier generation. Verification that callers always invoke `dossier_problems` and `jpeg_problems` before publishing artifacts, and runtime confirmation of byte-identical JPEG rendering, remain outside this static inspection of `src/transitsieve/dossier/`.

## Version 6

2026-12-14 20:54:34 CET · M2 (openai/gpt-6.2-sol) · changed: Evaluator and the sealed guard

### Evaluator and the sealed guard (rev. 2, M2 (openai/gpt-6.2-sol))

### Matching and reference trains

Static review at `b29a1509c304`; no sealed labels were read and no evaluation was run.

- **Strict recovery is a one-way midpoint test, not just a period match.** `src/transitsieve/evaluate/match.py` (`RATIOS`, `midpoints`, `worst_offset`, `judge`) first requires the candidate period to be within 2% of the tested ratio. For a strict match, every reference midpoint from the first to the last prepared cadence must fall within half the reference duration of a predicted midpoint. The comparison uses the nearest point of the periodic prediction, without clipping those predictions to the observed span. Where the reference duration is unavailable, the signal duration supplies the tolerance. The half-period alias tests reference midpoints against the prediction; the double-period alias reverses that direction. An empty set of midpoints being tested cannot pass. `src/transitsieve/evaluate/run.py` (`evaluate_curve`) supplies the prepared-series bounds; it does not limit matching to the events counted as observed for eligibility.
- **Assignment is global and one-to-one.** `src/transitsieve/evaluate/match.py` (`assign`) chooses at most one signal per reference group and at most one group per signal. It maximizes strict matches first, then aliases, then minimizes the sum of worst midpoint offsets, using stable keys to break ties. `src/transitsieve/evaluate/references.py` (`host_trains`, `_same_object`, `trains_of`) groups a recognized binary/KOI duplicate and groups INJ3 rows by period formatted to six significant digits. Injection and host groups otherwise compete in the same assignment; there is no injection priority in `assign`. In an ambiguous match, a host can receive a signal that also matches an injection, contrary to the guarantee implied by `references.py`’s opening docstring.
- **INJ3 matching and eligibility use different components of the group.** Either component can supply the winning match in `src/transitsieve/evaluate/match.py` (`assign`), but `src/transitsieve/evaluate/run.py` (`evaluate_curve`) uses the first component encountered for eligibility and measured depth, looking up that component’s metadata by period and epoch in `src/transitsieve/evaluate/references.py` (`injection_row`). Reordering two INJ3 rows can therefore change which component supplies the eligibility inputs. This affects the secondary INJ3 result, not the primary INJ1 calculation.

### Eligibility and reporting

- **Eligibility is independent of the detected signals, but not of preprocessing.** `src/transitsieve/evaluate/eligibility.py` (`observed_events`, `assess`) counts events using quality-cut times: a reference midpoint in that span counts if at least half the expected in-transit cadences are present. Expected SNR uses the injected depth, noise from the prepared flux, and the number of finite prepared in-transit cadences. `noise_at_duration` masks every reference train, including a one-duration buffer on each side, then takes the scaled MAD of duration-bin means; it discards bins with less than half the expected sampling and requires at least ten qualifying means. Thus preprocessing can reduce expected SNR and remove a train from the denominator even when the train still meets the observed-event requirement. That matters when interpreting the reported preprocessing losses, which are counted only among eligible trains (`src/transitsieve/evaluate/run.py`, `loss_stage`, `summarize`).
- **The numeric cuts agree; missing geometry needs an explicit rule.** `src/transitsieve/evaluate/eligibility.py` (`MIN_EVENTS`, `MIN_SNR`, `MAX_DURATION_HOURS`, `physical`, `assess`) requires at least three observed events, expected SNR of at least 10 and a reference duration no greater than 30 hours. It applies the orbital-clearance cut only when `i_dor` is supplied and uses zero for missing `i_ror`. `preregistrations/phase1/2026-12-14.md` (“Primary measure”) states the clearance inequality without that qualification. The “15 h” statement on line 4 of `src/transitsieve/evaluate/eligibility.py` is a stale docstring, not the active limit.
- **The primary statistic is computed, not adjudicated.** `src/transitsieve/evaluate/run.py` (`summarize`) divides strict matches by eligible injected trains separately for INJ1, INJ2 and INJ3; aliases do not enter the strict numerator. For nonempty denominators it reports the fraction and two-sided 95% Clopper–Pearson and Wilson intervals (`src/transitsieve/evaluate/intervals.py`, `clopper_pearson`, `wilson`), including the exact endpoint conventions for zero or all successes. For zero eligible trains it emits counts without a fraction or interval. `summarize` does not apply the 80% point-estimate target or the minimum of 30 eligible INJ1 trains; apply those interpretation rules in the report, as specified by `preregistrations/phase1/2026-12-14.md` (“Reading the outcome”).
- **Only one DR25 comparator uses the identical eligible population.** `src/transitsieve/evaluate/run.py` (`dr25_reference`, `_recovery`) reports `same_trains` on precisely the evaluator-eligible INJ1 trains, without reapplying the NASA cuts. The `unfiltered` comparator applies `Expected_MES >= 10`, `N_Transit >= 3` and period below 100 days; `physical` applies those cuts and the physical-reference check. Neither is necessarily the same population as the primary measure. The parenthetical in `preregistrations/phase1/2026-12-14.md` (“Reported beside it, not decisive”) should distinguish the identical-population comparison from the NASA-rule benchmarks. `src/transitsieve/evaluate/run.py` (`cmd_evaluate`) counts controls with any stored signal and the total stored control signals; it does not match controls against reference trains.

### Independent sealed-guard cross-check

**Both records are mandatory on the reviewed evaluator command path.** In `src/transitsieve/evaluate/run.py` (`splits_of`, `cmd_evaluate`, `guard`), the command resolves assignments, filters tasks and controls to the requested split if any, then passes both selected sets to `guard`. Without `--open`, development is permitted and threshold is permitted only with an explicit threshold selection; non-free assignments are refused. With `--open`, even a free-only selection must pass both checks. A refusal terminates the command before `signal_index`, the `HostRows` lookup, worker submission or evaluation writes. The split-assignment lookup itself precedes authorization.

> `src/transitsieve/evaluate/run.py`:     if assent is None or assent.payload.get("method") != sha or not assent.payload.get("commit"):

> `src/transitsieve/evaluate/run.py`:     if pre is None or pre.payload.get("sha256") != digest:

The first check requires the method-keyed `ReviewAssent`, the matching method digest and a nonempty commit field. The second requires a supplied preregistration file whose raw-byte SHA-256 matches the method-keyed `Preregistration` record. Neither check substitutes for the other. This is a static conclusion for `cmd_evaluate` with the supplied records and assignments; it is not evidence about record-writer authorization or other ledger consumers.

**The command does not enforce the full freeze authorization or the one-opening rule.** In `src/transitsieve/evaluate/run.py` (`guard`), the assent commit need only be truthy: it is not compared with the running build. The preregistration digest authenticates the supplied file against its record but does not check the evaluator digest named by that file against the running evaluator. In `cmd_evaluate`, `evaluator_digest()` is used only after worker results return, and forms part of the output key alongside the selection label. There is no pre-worker check for a prior opening, nor does the guard bind authorization to one preregistered sample and split. Even if a duplicate output key were refused by storage, that would not stop a second computation before the write, and a different evaluator digest or selection label changes the key. This falls short of `preregistrations/phase1/2026-12-14.md` (“The frozen method” and “What does not happen”).

### Recommendations for [Risks and open points](#risks-and-open-points)

1. **Blocking — bind and consume sealed authorization before evaluation.** In `src/transitsieve/evaluate/run.py` (`guard`, `cmd_evaluate`), require the running build to match the reviewed commit and the active evaluator digest to match the committed preregistration, in addition to the existing method and file-hash checks. Bind authorization to the exact registered sample and sealed split. Before reading `HostRows` or starting workers, atomically claim the opening by sealed cohort identity, independently of method, evaluator digest and output label. Specify failure handling before opening; do not silently make a failed claim available for arbitrary reruns. Add tests with synthetic records for each missing or mismatched authorization component, wrong selection, repeated opening and concurrent opening. Resolve the apparent conflict between the cached-repeat requirement and the single opening in `preregistrations/phase1/2026-12-14.md`: verify repeatability on nonsealed inputs before opening, and reproduce published sealed aggregates from the committed results without rematching sealed labels.
2. **Resolve denominator and comparator wording before recording the preregistration hash.** In `preregistrations/phase1/2026-12-14.md` (“Primary measure” and “Reported beside it, not decisive”), specify the missing-geometry treatment and that expected SNR uses prepared-series sampling and noise, and distinguish the three DR25 comparators. If the intended denominator differs, change `src/transitsieve/evaluate/eligibility.py` (`assess`, `physical`) or `src/transitsieve/evaluate/run.py` (`dr25_reference`) as applicable, test on nonsealed inputs, and reverify the evaluator digest before assent.
3. **Clarify secondary matching policy.** For `src/transitsieve/evaluate/match.py` (`assign`) and `src/transitsieve/evaluate/references.py` (module docstring), document the current global objective unless injection priority is explicitly required; add an ambiguous host/injection fixture that fixes the chosen behavior. For `src/transitsieve/evaluate/run.py` (`evaluate_curve`), specify and test how an INJ3 eligibility component is selected, rather than silently relying on source-row order. Correct the non-blocking 15-hour typo in `src/transitsieve/evaluate/eligibility.py` (line 4) before recording the final evaluator digest.

## Version 7

2026-12-14 20:55:14 CET · M2 (openai/gpt-6.2-sol) · changed: Risks and open points

### Risks and open points (rev. 2, M2 (openai/gpt-6.2-sol))

### Decisions before freeze

| Open decision | Recommendation |
|---|---|
| **What authorizes and consumes the single opening? — Blocking.** `src/transitsieve/evaluate/run.py` (`guard`, `cmd_evaluate`) checks both records, but the reviewed command path does not bind the assent commit to the running build or consume an opening authorization. Record-writer authorization was not verified. | Require an exact build, evaluator digest, sample and split match. Verify who may write the authorization records. Atomically claim the opening by sealed cohort before reading `HostRows` or dispatching workers; specify concurrent and failed-attempt behavior in `preregistrations/phase1/2026-12-14.md`. Test with synthetic records, not sealed labels. Treat cached reproduction as reading committed results, not permission to evaluate again. |
| **Which eligibility and comparison rules are authoritative? — Resolve before recording the preregistration hash.** `src/transitsieve/evaluate/eligibility.py` (`physical`, `assess`) and `src/transitsieve/evaluate/run.py` (`dr25_reference`, `summarize`) leave interpretation choices for `preregistrations/phase1/2026-12-14.md` (“Primary measure,” “Reported beside it, not decisive,” “Reading the outcome”). | State how missing geometry is handled and that expected SNR uses prepared-series noise and sampling. Label `same_trains` as the identical-denominator comparison and the other DR25 results as separate benchmarks. Apply the 80% target and 30-train minimum in the outcome report; treat an empty denominator as unevaluable, not zero recovery. If the intended eligibility differs from the implementation, change and test it before assent, then recompute the evaluator digest. |
| **How should ambiguous and grouped matches count? — Resolve secondary reporting before freeze.** `src/transitsieve/evaluate/match.py` (`assign`), `src/transitsieve/evaluate/references.py` (module docstring, `injection_row`) and `src/transitsieve/evaluate/run.py` (`evaluate_curve`) leave host/injection priority and INJ3 component selection open as policy choices. | Keep the global assignment objective unless the protocol explicitly requires injection priority; make the docstring agree and add a host/injection collision test. Specify an INJ3 eligibility rule independent of input row order and test that reversing component order does not change the result. State that eligibility's observed-event count and strict matching's midpoint span are distinct; cover a reference midpoint in a cadence gap with a nonsealed test. |
| **Which threshold is frozen?** `config/method-kepler-5.toml` (`sde_threshold`) and `preregistrations/phase1/2026-12-14.md` (lines 38–42, 73–77) record the choice. | Keep 9.5 as the explicit pre-opening override, not as the fallback rule's output. Record that distinction in the freeze decision and do not retune on the sealed outcome. |
| **Which backend will produce the sealed result? — Blocking until pinned.** The dispatch inspected in `src/transitsieve/analysis/search.py` (`spectrum`) and `src/transitsieve/analysis/backends/cuda_bls.py` (`Banded`) does not establish the actual worker route. | Trace the evaluator call through `src/transitsieve/analysis/run.py`, record the effective backend and, if banded, the cutoff. Prefer Astropy CPU for the opening unless a GPU run of `tests/test_cuda.py` passes at the freeze commit. If CUDA is used, record the digest of the actual `bls.so` loaded by `src/transitsieve/analysis/cuda.py` (`library`) alongside the build and runtime details. Choosing CPU reduces the opening risk; it does not complete the CUDA review required by the brief. |

### Evidence still needed

- **Analysis and numerical parity — Blocking review gap.** Complete the reading of `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py`, `src/transitsieve/analysis/variability.py`, `src/transitsieve/analysis/measure.py`, `src/transitsieve/analysis/run.py`, `src/transitsieve/analysis/timing.py`, `src/transitsieve/analysis/backends/astropy_cpu.py`, `src/transitsieve/analysis/backends/base.py`, `src/transitsieve/analysis/bls.cu`, and `src/transitsieve/analysis/search.py` (lines 201–236). Cite the functions that implement each configured stage and alias rule. Read the assertions and tolerances in `tests/test_cuda.py`; check weighted centring, duration quantization and returned epochs against the Astropy adapter rather than inferring parity from dispatch.
- **Digest and runtime evidence — Keep separate from static inspection.** The configuration digest is already verified in [Method file](#method-file) (`script:s914017bb`). Before assent, verify the recorded evaluator digest in `preregistrations/phase1/2026-12-14.md` by a cited `RUN` using the implementation's file order and byte framing; repeat after any evaluator edits. Identify the golden fixture and its assertions under `tests/`, and attach nonsealed test logs for the final candidate. Report CUDA skips as skips, not passes. Do not use the sealed split to check cached reproducibility.
- **History, rollback and the external plan — Verification limits.** The snapshot comments in `config/method-kepler-5.toml` (lines 2–28, 53–84) are evidence of recorded motivations, not upstream history or reproduced development runs. Obtain a maintainer-provided path history and relevant diffs if available; otherwise preserve the limitation. Compare the final freeze candidate with `b29a1509c304` for all seven version files under `config/`, including `kepler-6`; smoke-test selection of an existing version on nonsealed inputs rather than rewriting a version file. Obtain the “Code review before freeze” excerpt from the external phi-space plan for a requirements cross-check or leave it explicitly unverified.
- **Dossier publication and render reproducibility — Residual evidence gap.** Inspection of `src/transitsieve/dossier/checks.py` (`dossier_problems`, `jpeg_problems`) and `src/transitsieve/dossier/sheet.py` (`render`) does not establish caller enforcement or byte-identical output. Trace the publication path to confirm both checks run before release, and compare repeated renders of a nonsealed fixture in the pinned environment. Do not generalize byte identity across environments without evidence.

### Non-blocking follow-ups

- **Stale duration docstring.** In `src/transitsieve/evaluate/eligibility.py` (line 4, `MAX_DURATION_HOURS`), replace “at most 15 h” with 30 h. This is a documentation fix, not a cut change. If included in the freeze candidate, recompute the evaluator digest even though behavior is unchanged.
- **Duration-block approximation.** In `src/transitsieve/analysis/search.py` (`plan`, `ceiling_days`), document when the monotonic duration grouping can admit a trial above a period's individual cap. Add a nonsealed boundary regression for the intended behavior on both backends; do not silently tighten the grid in the pinned method.
- **Outcome interpretation.** In `src/transitsieve/evaluate/run.py` (`loss_stage`, `summarize`), loss counts are conditional on eligibility. When reporting them, distinguish preprocessing losses among eligible trains from trains excluded because prepared-series SNR did not qualify. Likewise, label `cmd_evaluate` control totals as counts of stored signals, not reference-matched recoveries.

## Version 8

2026-12-14 20:55:26 CET · M3 (anthropic/claude-opus-5-5) · changed: Preregistration

### Preregistration (rev. 2, M3 (anthropic/claude-opus-5-5))

### Recorded digests, recomputed

`script:s80dd56cd` hashed the bytes of the files at `b29a1509c304` with a self-contained SHA-256. The implementation was first validated against the standard `"abc"` test vector, which returned `ba7816bf…20015ad`. The script reproduced the method used by `evaluator_digest` in `src/transitsieve/evaluate/run.py`: files sorted by name, each contributing `name + "\0" + bytes`. Both results agree with what the preregistration records.

| Recorded in `preregistrations/phase1/2026-12-14.md` ("The frozen method") | Recomputed at `b29a1509c304` (`script:s80dd56cd`) | Result |
|---|---|---|
| Method file SHA-256 `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` (6,233 bytes) | match |
| Evaluator digest `6bc46423f52a` | full `6bc46423f52a0aedd1799fc49fc1f990556244f96a9212884b9bc9e2802f0d7d`; first 12 hex `6bc46423f52a` over the 6 files of `src/transitsieve/evaluate/` (94 + 5,682 + 929 + 5,175 + 3,419 + 14,727 bytes) | match |

The evaluator digest is truncated by the code itself:

> `src/transitsieve/evaluate/run.py`:     return h.hexdigest()[:12]

The preregistration therefore pins the evaluator only by a 48-bit prefix. That is adequate as an identity key. It is not a full integrity hash.

**Consequence for the changes requested elsewhere.** Any edit to a file in `src/transitsieve/evaluate/` changes `6bc46423f52a`. This includes the non-blocking docstring fix on line 4 of `src/transitsieve/evaluate/eligibility.py` and the guard changes requested in [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard). After such an edit, the "Evaluator digest" row of `preregistrations/phase1/2026-12-14.md` must be updated and recomputed. Only then may the file's own SHA-256 be recorded as the `Preregistration` record. A text edit to the preregistration also changes its file hash, so the order matters:

1. Final evaluator code.
2. Digest written into the preregistration.
3. Preregistration committed.
4. Its hash recorded.

### Not verified here

- **The preregistration's own SHA-256 against a `Preregistration` record.** That record lives in the record store under the cache, not in the repository. The room cannot see it.
- **The "Environment" row** (`uv.lock`, Python 3.13). `uv.lock` was not read.
- **The "Code" row.** This row names the commit in `ReviewAssent`. The guard does not compare that commit with the running build; see [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard).
- **The claim that the CUDA and Astropy backends wrote identical records on the threshold split and development panel.** This rests on the preregistration alone. No run log in the snapshot supports it; see [Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend).

### Measures, targets and eligibility against the evaluator

| Preregistration item | What `src/transitsieve/evaluate/` computes | Agreement |
|---|---|---|
| Primary: strict recovery of eligible INJ1 trains, aliases counted apart as losses | `summarize` in `run.py`: `k = sum(r["match"] == "strict" for r in el)`; aliases are counted separately and as loss `"alias"` (`loss_stage`) | yes |
| Strict: midpoints within half a duration over the whole span | `judge`/`worst_offset` in `match.py`, over the prepared-series span from `evaluate_curve` | yes |
| ≥ 3 observed events | `MIN_EVENTS = 3`; `observed_events` in `eligibility.py` | yes |
| Expected SNR ≥ 10 from injected depth, sampling and measured noise, independent of the search | `MIN_SNR = 10.0`; `assess` uses `i_depth`, `noise_at_duration` on the prepared series, and reads no `Signal` | yes, but the noise and sampling come from the *prepared* series (see below) |
| Duration ≤ 30 h | `physical` in `eligibility.py` | yes |
| a/R* > 1 + Rp/R* | `physical`, applied only when `i_dor` is present; a missing `i_ror` is treated as 0 | partly (see below) |
| Count, Clopper-Pearson 95 %, Wilson beside it | `summarize` → `intervals.clopper_pearson`, `intervals.wilson` | yes |
| INJ2/INJ3 with the same intervals | the same `summarize` loop over `COHORTS` | yes |
| Catalogue trains, strict and as aliases | `summarize`, `kind == "catalogue"` | yes |
| DR25 pipeline on the same INJ1 trains, with the cuts given | `dr25_reference`: `unfiltered`, `physical`, `same_trains` | wording mismatch (see below) |
| Controls with a signal and their signal count | `cmd_evaluate`, `"controls"` block | yes |
| Losses by stage | `summarize`, `"losses"`, among eligible trains | yes |
| Target: met if point estimate ≥ 80 %; underpowered if < 30 eligible INJ1 | not computed; `summarize` reports only the fraction and counts | interpretation left to the report |
| Repeat run reproduces the numeric result | no mechanism in `src/transitsieve/evaluate/`; it conflicts with the single opening | open (see below) |

The active duration limit, as it stands in the evaluator:

> `src/transitsieve/evaluate/eligibility.py`: MAX_DURATION_HOURS = 30.0

`cmd_evaluate` writes the limits it applied into the `Evaluation` record (`"min_events"`, `"min_expected_snr"`, `"max_duration_hours"`, `"reference_cut"`). The sealed result therefore carries its own eligibility parameters, and these can be checked against this table after opening.

### Discrepancies to resolve in the preregistration text

These concern `preregistrations/phase1/2026-12-14.md`, section "Primary measure", and section "Reported beside it, not decisive". They are blocking because the file's hash is what gets frozen, and the text must describe the denominator the evaluator actually uses.

1. **Missing geometry.** State that the a/R* cut applies only where the injection table gives `i_dor`, and that a missing Rp/R* counts as 0. This is the behaviour of `physical` in `src/transitsieve/evaluate/eligibility.py`. If the intent is instead to exclude trains without `i_dor`, change `physical` and recompute the evaluator digest.
2. **Prepared-series noise and sampling.** Replace "sampling and measured noise" with wording that says the noise is measured on the method's detrended series and that N_in counts its finite in-transit cadences, as `assess` and `noise_at_duration` do. Otherwise the preprocessing's effect on the denominator is undocumented.
3. **DR25 comparator.** The preregistration names one comparator, "on the same INJ1 trains" with NASA cuts. The evaluator reports three. Name `same_trains` as the identical-population comparison, and `unfiltered` and `physical` as the NASA-rule benchmarks.
4. **Reproducibility clause.** "A repeat run on the cached inputs reproduces the numeric result" cannot be met by `evaluate --open` without a second evaluation of the sealed stars, which "What does not happen" forbids. Recommendation: change the clause so that the repeat is demonstrated on the development split before opening, and the sealed aggregates are re-derived from the stored `EvaluationRow` records without rematching.

### Process notes (non-blocking)

- **Lateness of the file.** The preregistration openly records that it was written after the threshold and development evaluations (section "What has already happened"). It also records the user's override of the threshold rule from 9.0 to 9.5. Both are disclosed before the sealed opening, so they do not invalidate it. The verdict should cite the disclosure rather than treat the file as written before any label was seen.
- **The SDE 11 observation.** The observation from 2026-12-14 is explicitly not applied. The config hash above confirms that `sde_threshold = 9.5` is what is frozen.

## Version 9

2026-12-14 20:55:48 CET · M1 (google/gemini-4-neon) · changed: Reproducibility

### Reproducibility (rev. 2, M1 (google/gemini-4-neon))

### Inspection vs. execution

This section is based on static inspection of `tests/` at `b29a1509c304`. **No tests were executed**: neither `pytest` on CPU nor `tests/test_cuda.py` on GPU hardware was run in this review environment. Inspected test assertions show what the suite is designed to pin, not that the suite currently passes at `b29a1509c304`.

The `tests/` directory contains 13 Python modules and `tests/fixtures/` (6 files). The following were read in full or in part:

- Read in full: `tests/test_cuda.py` (lines 1–43), `tests/test_env.py` (lines 1–20), `tests/test_evaluate.py` (lines 1–206), `tests/test_phase1.py` (lines 1–142), `tests/fixtures/golden-quiet.json` (lines 1–8), and `tests/fixtures/golden-expected-kepler-4.json` (lines 1–28).
- Read in part: `tests/test_analysis.py` (lines 1–120 of 238), `tests/test_dossier.py` (lines 1–80 of 196), `tests/test_records.py` (lines 1–60 of 146), `tests/test_controls.py` (lines 1–60 of 223), and `tests/test_import_graph.py` (lines 1–60 of 77).
- Listed only (not read): `tests/fake_archive.py`, `tests/test_archive.py`, `tests/test_limits.py`, `tests/test_report.py`, `tests/fixtures/golden-quiet.npz`, and `tests/fixtures/golden-expected-kepler-1.json` through `tests/fixtures/golden-expected-kepler-3.json`.

### Golden fixture and method-version pinning

The golden regression fixture consists of `tests/fixtures/golden-quiet.npz` and `tests/fixtures/golden-quiet.json` (4,780 cadences from quarter 15, pinned by `source_sha256`). In `tests/test_analysis.py` (`golden_series`, lines 43–50), three synthetic trapezoidal transits (`INJECTED`, line 24: periods 3.7130 d, 8.5310 d, and 21.1700 d) are injected into the quiet star's light curve.

`tests/test_analysis.py` pins the pipeline output across method versions in two tests:

- `test_golden_finds_the_three_injected_transits` (lines 60–72) checks period, depth, duration, phase, event count (`>= 3`), SDE threshold, and pass count (`<= k_max`).
- `test_golden_output_is_frozen` (lines 75–85) compares `period`, `t0`, `duration_hours`, `depth_ppm`, and `sde` to 6 significant digits, plus `passes` and `periods`, against `tests/fixtures/golden-expected-<method>.json`.

**Gap — `kepler-5` has no frozen golden output.** `tests/test_analysis.py` (line 20) restricts the golden fixture to `kepler-1` through `kepler-4`:

> `tests/test_analysis.py`: GOLDEN_METHODS = ["kepler-1", "kepler-2", "kepler-3", "kepler-4"]

Correspondingly, `tests/fixtures/` contains `golden-expected-kepler-1.json` through `golden-expected-kepler-4.json`, but no `tests/fixtures/golden-expected-kepler-5.json` (new). While this preserves regression checks for earlier versions (supporting rollback), `kepler-5` itself is not pinned by the golden suite at `b29a1509c304`.

### CUDA-vs-Astropy parity tests

`tests/test_cuda.py` (lines 1–43) defines three opt-in parity tests between the CUDA backend and Astropy, all skipped unless `TRANSITSIEVE_TEST_CUDA=1` is set:

> `tests/test_cuda.py`: pytestmark = pytest.mark.skipif(os.environ.get("TRANSITSIEVE_TEST_CUDA") != "1", reason="requires built CUDA backend")

1. `test_spectrum` (lines 14–25) compares `search.spectrum(..., backend="cuda")` against the default Astropy backend on 5,000 random points and 1,500 periods for both `("likelihood", True)` (weighted) and `("snr", False)` (unweighted), asserting `np.testing.assert_allclose(..., rtol=2e-13, atol=1e-14)` across all result fields.
2. `test_ties_keep_first_duration_and_phase` (lines 28–34) checks flat-flux tie-breaking with exact `np.testing.assert_array_equal`.
3. `test_masked_passes_on_kepler_fixture` (lines 37–43) runs full `analyse_series` on `golden_series()` and asserts exact equality on `passes` and `signals`.

**Gaps in CUDA parity coverage:**

- **Wrong method version in the end-to-end fixture.** `test_masked_passes_on_kepler_fixture` (line 38) loads `config/method-kepler-6.toml`, not `config/method-kepler-5.toml`:

  > `tests/test_cuda.py`:     method, _ = load_method(ROOT / "config/method-kepler-6.toml")

  `kepler-5` is therefore not exercised end-to-end against Astropy in `tests/test_cuda.py`.
- **No GPU execution evidence.** Because `tests/test_cuda.py` is opt-in and no GPU run log is present in the snapshot, numerical parity between `bls.cu` and Astropy remains unverified at runtime (see also [Analysis worker and the CUDA backend](#analysis-worker-and-the-cuda-backend)).

### Determinism, blinding, and evaluator test coverage

Across the other inspected test modules, the suite specifies checks for environment, record, sample, dossier, and evaluator reproducibility:

- **Environment pinning (`tests/test_env.py`, lines 7–20):** `test_env_names_every_dependency_and_the_numeric_backend` verifies Python 3.13, wheel installation and BLAS build metadata for numeric packages, and a 64-character lockfile SHA-256; `test_env_is_the_same_twice` checks deterministic `environment()` output.
- **Canonical records (`tests/test_records.py`, lines 13–52):** Tests verify key-order-independent canonical JSON digests, idempotent `RecordStore.put`, `DigestConflict` on payload mismatch, `NaN` rejection, and torn-line recovery.
- **Seeded Phase 1 draw and blinding (`tests/test_phase1.py`, lines 66–142):** Tests verify that `phase1.draw` is deterministic for a fixed `master_seed`, changes with the seed, applies the physical cut at draw time, and omits stratum/split labels from the public `Sample` record.
- **Dossier determinism and leak checks (`tests/test_dossier.py`, lines 19–79):** Using `golden-expected-kepler-1.json` (without running BLS), `test_a_golden_sheet_passes_its_checks_and_renders_the_same_bytes_twice` asserts byte-identical JPEG output across two `sheet.render` calls, and `test_every_golden_dossier_passes_its_checks_and_names_no_time` checks `checks.dossier_problems` and absence of absolute timestamps.
- **Controls and import isolation (`tests/test_controls.py`, lines 34–59; `tests/test_import_graph.py`, lines 1–60):** Scrambling tests verify deterministic quarter ordering and cadence preservation; `test_import_graph.py` statically walks AST imports to verify that `transitsieve.dossier`, `transitsieve.forum`, `transitsieve.batch`, `transitsieve.analysis`, and `transitsieve.arms` cannot reach `transitsieve.records.sealed`.
- **Evaluator and sealed guard (`tests/test_evaluate.py`, lines 23–206):** Tests cover strict vs. alias matching, global one-to-one assignment (including exhaustive comparison on 35 random 4×4 graphs), reference train grouping, eligibility cuts (events, white/red-noise expected SNR, `MAX_DURATION_HOURS = 30.0`, orbital clearance), `dr25_reference`, Clopper–Pearson and Wilson intervals, and `guard` refusal on missing or mismatched `ReviewAssent` and `Preregistration` records (lines 150–177). Consistent with [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard), `tests/test_evaluate.py` does not test commit-hash binding, evaluator-digest verification, or single-opening enforcement.

### Reproducibility gaps and recommendations

1. **Pin `kepler-5` in the golden suite.** Add `"kepler-5"` to `GOLDEN_METHODS` in `tests/test_analysis.py` (line 20) and commit `tests/fixtures/golden-expected-kepler-5.json` (new) before freeze so `kepler-5`'s outputs are regression-pinned alongside `kepler-1` through `kepler-4`.
2. **Require executed test logs before freeze.** Attach a passing `pytest` log on the freeze commit for the non-GPU suite (reporting `tests/test_cuda.py` skips explicitly as skips, not passes). If CUDA is used for the sealed opening, parametrize `test_masked_passes_on_kepler_fixture` in `tests/test_cuda.py` (line 38) to include `config/method-kepler-5.toml` and attach a passing `TRANSITSIEVE_TEST_CUDA=1` GPU run log on the freeze commit.

## Version 10

2026-12-14 20:55:52 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 2, M3 (anthropic/claude-opus-5-5))

### Decision

**REQUIRED CHANGES**: `kepler-5` at `b29a1509c304` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until every item in the next subsection is resolved and a follow-up review returns `ASSENT` naming the new commit hash.

This verdict does not depend on the method configuration. `config/method-kepler-5.toml` hashes to the value recorded in `preregistrations/phase1/2026-12-14.md` (`script:s914017bb`, `script:s80dd56cd`), and the threshold of 9.5 is a disclosed pre-opening override (see [Method file](#method-file)). The blocking items concern three things:

- the sealed guard;
- the preregistration's text against what the evaluator computes;
- evidence the review could not yet obtain.

### Blocking items

| # | File and location | Required change | Reason |
|---|---|---|---|
| 1 | `src/transitsieve/evaluate/run.py`, `guard` | Compare the `commit` in `ReviewAssent` with the running build, not only check that it is non-empty. | Criterion 7 is met only formally. An assent for any commit authorizes any build. See [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard). |
| 2 | `src/transitsieve/evaluate/run.py`, `guard` / `cmd_evaluate` | Before worker submission, check that `evaluator_digest()` equals the evaluator digest written in the preregistration whose hash the `Preregistration` record holds. | Today the digest is used only after the workers return, as part of the output key. A changed evaluator can open the split under a valid preregistration. |
| 3 | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` | Before the `HostRows` lookup and before workers start, atomically claim a single opening keyed by sealed cohort identity, independent of method, evaluator digest and selection label. Add synthetic-record tests covering: missing or mismatched assent, wrong commit, wrong evaluator digest, repeated opening and concurrent opening. | Nothing enforces the "single opening" of the brief or the section "What does not happen" in `preregistrations/phase1/2026-12-14.md`. |
| 4 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that the a/R* cut applies only where `i_dor` is given and that a missing Rp/R* counts as 0. Alternatively, change `physical` in `src/transitsieve/evaluate/eligibility.py` to match the current text. | Criterion 6: the frozen text must describe the denominator that `assess`/`physical` actually computes. |
| 5 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that expected SNR uses noise and finite in-transit cadences of the prepared (detrended) series. | Criterion 6: `noise_at_duration` and `assess` let preprocessing move trains out of the denominator. The text does not say so. |
| 6 | `preregistrations/phase1/2026-12-14.md`, "Reported beside it, not decisive" | Name `same_trains` as the identical-population DR25 comparison, and `unfiltered` and `physical` as the NASA-rule benchmarks reported by `dr25_reference`. | Criterion 6: the text names one comparator and the evaluator reports three. |
| 7 | `preregistrations/phase1/2026-12-14.md`, "Reading the outcome" / reproducibility clause | Restate the repeat-run requirement in two parts. The repeat is demonstrated on non-sealed inputs before opening. The sealed aggregates are re-derived from the stored `EvaluationRow` records without rematching. | As written, the clause can only be met by a second sealed evaluation, which the same file forbids. |
| 8 | `preregistrations/phase1/2026-12-14.md`, "The frozen method" (evaluator digest row) | After items 1–3 and any evaluator edits, recompute the evaluator digest. Write it into the preregistration, commit it, and only then record the file's SHA-256 as the `Preregistration` record. | Any change under `src/transitsieve/evaluate/` invalidates `6bc46423f52a`. If the order is reversed, the guard's hash check binds a stale file. See [Preregistration](#preregistration). |
| 9 | `src/transitsieve/analysis/run.py` (unread) and `src/transitsieve/analysis/backends/cuda_bls.py`, `Banded` | Name the backend and the `max_cuda_days` value used for the sealed run. Either choose the Astropy CPU backend, or attach the log of an executed `TRANSITSIEVE_TEST_CUDA=1` run of `tests/test_cuda.py` at the freeze commit. | The CUDA parity tests are skipped by default and were inspected, not executed. The preregistration's claim of identical records has no run log in the snapshot. |
| 10 | `src/transitsieve/analysis/cuda.py`, `library` (only if CUDA is chosen in item 9) | Record a SHA-256 of `bls.so` (or of `bls.cu` plus its build inputs) in the run record. | The method is pinned by the config hash alone. A rebuilt kernel would go unnoticed. |
| 11 | `src/transitsieve/analysis/read.py`, `prep.py`, `variability.py`, `measure.py`, `bls.cu`, `backends/astropy_cpu.py`, and `search.py` lines 201–236 | A reader must review these against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`. Any defect found becomes its own change. | Missing evidence for a freeze criterion blocks, as the table decided (thread #41a6). These files determine the signals being matched. |
| 12 | `tests/` and the golden fixture | Complete the [Reproducibility](#reproducibility) review: say which tests pin which outputs and whether the golden fixture covers `kepler-5`. Attach an executed `pytest` log at the freeze commit. | The brief requires the reproducibility suite to be checked. This review has inspected no test outcome and executed none. |

### Non-blocking, to fold into the same change set

These items are not blocking. Fold them into the same change set, before the item 8 digest is recomputed:

- **Stale docstring.** Correct the "15 h" docstring on line 4 of `src/transitsieve/evaluate/eligibility.py`.
- **Matching objective.** Document the global objective of `assign` in `src/transitsieve/evaluate/match.py`, and align the module docstring of `src/transitsieve/evaluate/references.py`.
- **INJ3 eligibility component.** Specify and test which component of an INJ3 group supplies eligibility in `evaluate_curve` (`src/transitsieve/evaluate/run.py`).
- **Version files unchanged.** In the freeze commit, confirm that `config/method-kepler-0.toml` through `config/method-kepler-6.toml` are byte-identical to `b29a1509c304`.

### Path to ASSENT

A follow-up review may return `ASSENT` with the new commit hash once all of the following hold:

- items 1–8 are merged, with their tests;
- items 9–12 are covered by a read or an executed log, cited by file and line;
- `script:`-style recomputation shows that the config hash is still `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`;
- the new evaluator digest matches the committed preregistration.

The `ReviewAssent` record must name that new commit, not `b29a1509c304`.

## Version 11

2026-12-14 20:56:27 CET · M3 (anthropic/claude-opus-5-5) · changed: Analysis worker and the CUDA backend

### Analysis worker and the CUDA backend (rev. 3, M3 (anthropic/claude-opus-5-5))

### What was read, and what was not

This section relies only on files read at `b29a1509c304`:

- `config/method-kepler-5.toml` (lines 1–88)
- `src/transitsieve/analysis/search.py` (lines 1–200 of 236)
- `src/transitsieve/analysis/cuda.py` (lines 1–78, the whole file)
- `src/transitsieve/analysis/backends/cuda_bls.py` (lines 1–29, the whole file)
- the directory listings of `src/transitsieve/analysis` and `src/transitsieve/analysis/backends`
- the `cuda` search hits in `tests/*.py`

The following files appear in the listings but were **not read**:

- `src/transitsieve/analysis/bls.cu`
- `src/transitsieve/analysis/read.py`
- `src/transitsieve/analysis/prep.py`
- `src/transitsieve/analysis/variability.py`
- `src/transitsieve/analysis/measure.py`
- `src/transitsieve/analysis/run.py`
- `src/transitsieve/analysis/timing.py`
- `src/transitsieve/analysis/backends/astropy_cpu.py`
- `src/transitsieve/analysis/backends/base.py`

Lines 201–236 of `src/transitsieve/analysis/search.py`, which hold the alias merge, were also not read.

No claim below concerns these files. This section therefore does not assess:

- the `[read]`, `[preprocess]`, `[detrend]`, `[variability]` and `[measure]` stages;
- the kernel arithmetic in `src/transitsieve/analysis/bls.cu`;
- the Astropy reference adapter.

These gaps block ASSENT until a reader covers them (item 3 below).

### Search grid and durations against the method file

`period_grid` in `src/transitsieve/analysis/search.py` derives the logarithmic step from `grid.oversampling` and `grid.duration_min_hours`:

> `src/transitsieve/analysis/search.py`:     ratio = 1 - d_min / (g["oversampling"] * span)

This matches the formula stated in the config:

> `config/method-kepler-5.toml`: oversampling = 2.0              # the step keeps a transit in its box over the whole span: df <= D_min / (OS * P * T)

The period bounds come from `period_min_days` (0.5) and `period_max_days` (100.0), read as `f_max, f_min = 1 / g["period_min_days"], 1 / g["period_max_days"]`.

`ceiling_days` in `src/transitsieve/analysis/search.py` sets the longest duration searched:

- If the star has both a radius and a mass, the ceiling is `duration_cap_dcirc` × `d_circ_days`.
- Otherwise the ceiling is `duration_max_hours_fallback / 24`.
- Either result is then capped at `duration_max_duty * period`.

This agrees with the config statement "2 * D_circ(P, R*, M*), no 15 h cap" for stars with stellar parameters. Stars without radius or mass keep the 15 h fallback by design (`duration_max_hours_fallback = 15.0`).

`plan` makes the allowed duration count monotonic with `np.maximum.accumulate(allowed)`. This keeps the blocks contiguous, and each block searches `durs[:count]`.

**Note (non-blocking).** Because of the accumulate step, a period in a later block can be searched with durations above its own duty cap. Only the first period of each block is guarded against `D < P`, and that guard sits in the CUDA path (see below). The docstring states the same behaviour ("the allowed set only grows with the period"), so this is recorded as a design property, not a defect.

### Sieve against `[search]`

`sieve` in `src/transitsieve/analysis/search.py` reads every `[search]` key the config sets:

| Config key | Where `sieve` uses it |
|---|---|
| `sde_threshold` | `level < s["sde_threshold"]` |
| `k_max` | the loop bound |
| `max_passes` | `s.get("max_passes", s["k_max"])` |
| `mask_buffer` | `c.duration * (0.5 + s["mask_buffer"])` |
| `repeat_tolerance` | used in place of `harmonic_tolerance` for repeats |
| `spectrum_block`, `spectrum_mad_floor` | passed to `normalized` |
| `bls_oversample` | read from `[grid]` as `method["grid"].get("bls_oversample", 10)` |

kepler-5 sets `max_passes = 10`, so the repeat branch is active:

> `src/transitsieve/analysis/search.py`:         repeat = same is not None and "max_passes" in s

This branch addresses the 13.03 d systematic recorded in [Method file](#method-file).

The SDE is computed on the normalized spectrum `z`, and the raw SDE is kept beside it as `sde_raw`. The threshold value 9.5 is read directly from the file, which the config SHA-256 pins.

The stop reasons `empty_mask`, `invalid_spectrum` and `below_threshold` are recorded explicitly.

The alias merge (`harmonics`, `harmonic_epoch_tolerance`) lies in the unread lines 201–236 and is **not verified**.

### CUDA backend: dispatch

How the CUDA library is selected depends on how `search.spectrum` is called:

- Calling it with `backend="cuda"` sends the **whole** period grid to `src/transitsieve/analysis/cuda.py`:

  > `src/transitsieve/analysis/search.py`:         from . import cuda as adapter

- `Banded` in `src/transitsieve/analysis/backends/cuda_bls.py` splits the grid at `max_cuda_days`. It sends periods below that value to CUDA and the longer periods to the adapter in `src/transitsieve/analysis/backends/astropy_cpu.py`. `Banded` is used only when an object with `.spectrum` is passed as the backend.

Which of these two paths `src/transitsieve/analysis/run.py` (and so `transitsieve evaluate`) uses, and with what `max_cuda_days`, was not read. The backend for the Phase 1 runs is therefore unknown to this review.

`Banded` remaps block indices so that each sub-plan's blocks start at 0 (`max(a, start) - start, min(b, stop) - start`). It then concatenates the parts in period order. This is consistent with the shape check in `search.spectrum`:

> `src/transitsieve/analysis/search.py`:     if any(v.shape != p.periods.shape for v in vars(result).values()):

### CUDA backend: inputs to the kernel (`src/transitsieve/analysis/cuda.py`, function `spectrum`)

- **Time epoch.** Times are shifted by `epoch = np.min(t)` before the kernel runs, and `phase + epoch` is returned. This restores the absolute `transit_time` used for masking.
- **Weights and centring.** With `dy` present, the weights are `1/dy**2`, and the flux is centred on the **unweighted** median:

  > `src/transitsieve/analysis/cuda.py`:     flux = np.ascontiguousarray((y - np.median(y)) * weights)

  Whether `src/transitsieve/analysis/backends/astropy_cpu.py`, or Astropy's `BoxLeastSquares`, centres the same way was not read. This is an open parity question for weighted inputs. It applies whenever `sieve` passes `dy[keep]`.
- **Duration filter.** For each block, durations at or above the block's first period are dropped silently (`durations = durations[durations < periods[0]]`). The phase step is `durations.min() / oversample`. This matches the config's meaning of `bls_oversample` ("phase bins per shortest duration of a call").
- **Rounding of durations.** Durations are quantised to whole phase bins with `widths = np.floor(durations / step + 0.5)`. The returned `duration` therefore depends on how `src/transitsieve/analysis/bls.cu` maps the widths back, and that mapping was not read.
- **Library check.** The native library is loaded from `Path(sys.prefix) / "lib/transitsieve/bls.so"`. It is rejected if it lacks `bls_v2`, and `bls_check()` must return no error.

**Note (reproducibility).** `src/transitsieve/analysis/cuda.py` records no hash or version of `bls.so`. Since a run pins the method only by the config SHA-256, a rebuilt kernel would leave the method version unchanged.

### CUDA-vs-Astropy parity evidence

`tests/test_cuda.py` calls `backend="cuda"` at lines 23, 32 and 41; line 41 runs a full `analyse_series`. The whole module is skipped unless `TRANSITSIEVE_TEST_CUDA=1` is set. Its tolerances, and its use of `config/method-kepler-6.toml`, are covered in [Reproducibility](#reproducibility).

No executed GPU run is in the snapshot. CUDA parity is therefore **inspected, not executed**, and this review claims no numerical agreement.

### What this section asks of the verdict

1. **Name the backend for the sealed opening.** Read `src/transitsieve/analysis/run.py` and record its default backend and the `Banded.max_cuda_days` value.

   *Recommendation:* run the sealed split on the Astropy CPU backend. If CUDA is used instead, attach an executed `TRANSITSIEVE_TEST_CUDA=1` run of `tests/test_cuda.py` on the freeze commit, with its log.

   Without one of the two, this is a REQUIRED CHANGE against `src/transitsieve/analysis/run.py`. Reason: the measured numbers could come from an unverified kernel.

2. **Record kernel provenance.** Whenever the CUDA path is used, record a SHA-256 of `bls.so` (or of `src/transitsieve/analysis/bls.cu` plus its build script) in the run record. This is a REQUIRED CHANGE against `src/transitsieve/analysis/cuda.py`, function `library`, if CUDA is chosen. It is not needed if the CPU backend is chosen.

3. **Read the remaining stages before ASSENT.** The following must be read against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys:

   - `src/transitsieve/analysis/read.py`
   - `src/transitsieve/analysis/prep.py`
   - `src/transitsieve/analysis/variability.py`
   - `src/transitsieve/analysis/measure.py`
   - `src/transitsieve/analysis/bls.cu`
   - `src/transitsieve/analysis/backends/astropy_cpu.py`
   - `src/transitsieve/analysis/backends/base.py`
   - lines 201–236 of `src/transitsieve/analysis/search.py`

   Until they are read, this section supports neither verdict for these parts.

## Version 12

2026-12-14 20:56:46 CET · M3 (anthropic/claude-opus-5-5) · changed: Verdict

### Verdict (rev. 3, M3 (anthropic/claude-opus-5-5))

### Decision

**REQUIRED CHANGES**: `kepler-5` at `b29a1509c304` may not be frozen, and the sealed Phase 1 split may not be opened by `transitsieve evaluate --open`, until every item in the next subsection is resolved. A follow-up review must then return `ASSENT` naming the new commit hash.

This verdict does not depend on the method configuration. `config/method-kepler-5.toml` hashes to the value recorded in `preregistrations/phase1/2026-12-14.md` (`script:s914017bb`, `script:s80dd56cd`). The threshold of 9.5 is a disclosed pre-opening override (see [Method file](#method-file)). The blocking items concern three things:

- the sealed guard;
- the preregistration's text against what the evaluator computes;
- evidence the review could not yet obtain.

### Blocking items

| # | File and location | Required change | Reason |
|---|---|---|---|
| 1 | `src/transitsieve/evaluate/run.py`, `guard` | Compare the `commit` in `ReviewAssent` with the running build, instead of only checking that it is non-empty. | Criterion 7 is met only formally: an assent for any commit authorizes any build. See [Evaluator and the sealed guard](#evaluator-and-the-sealed-guard). |
| 2 | `src/transitsieve/evaluate/run.py`, `guard` / `cmd_evaluate` | Before worker submission, check that `evaluator_digest()` equals the evaluator digest written in the preregistration whose hash the `Preregistration` record holds. | Today the digest is used only after the workers return, as part of the output key. A changed evaluator can open the split under a valid preregistration. |
| 3 | `src/transitsieve/evaluate/run.py`, `cmd_evaluate` | Before the `HostRows` lookup and before workers start, atomically claim a single opening keyed by sealed cohort identity. The claim must not depend on method, evaluator digest or selection label. Add synthetic-record tests for: missing or mismatched assent, wrong commit, wrong evaluator digest, repeated opening and concurrent opening. | Nothing enforces the single opening required by the brief and by the section "What does not happen" in `preregistrations/phase1/2026-12-14.md`. |
| 4 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that the a/R* cut applies only where `i_dor` is given and that a missing Rp/R* counts as 0. Alternatively, change `physical` in `src/transitsieve/evaluate/eligibility.py` to match the current text. | Criterion 6: the frozen text must describe the denominator that `assess`/`physical` actually compute. |
| 5 | `preregistrations/phase1/2026-12-14.md`, "Primary measure" | State that expected SNR uses the noise and the finite in-transit cadences of the prepared (detrended) series. | Criterion 6: through `noise_at_duration` and `assess`, preprocessing can move trains out of the denominator, and the text does not say so. |
| 6 | `preregistrations/phase1/2026-12-14.md`, "Reported beside it, not decisive" | Name `same_trains` as the identical-population DR25 comparison. Name `unfiltered` and `physical` as the NASA-rule benchmarks reported by `dr25_reference`. | Criterion 6: the text names one comparator; the evaluator reports three. |
| 7 | `preregistrations/phase1/2026-12-14.md`, reproducibility clause | Restate the repeat-run requirement in two parts: (a) the repeat is demonstrated on non-sealed inputs before opening; (b) the sealed aggregates are re-derived from the stored `EvaluationRow` records without rematching. | As written, the clause can only be met by a second sealed evaluation, which the same file forbids. |
| 8 | `preregistrations/phase1/2026-12-14.md`, "The frozen method" (evaluator digest row) | After items 1–3 and any other evaluator edits, recompute the evaluator digest and write it into the preregistration. Commit the file, and only then record its SHA-256 as the `Preregistration` record. | Any change under `src/transitsieve/evaluate/` invalidates `6bc46423f52a`. If the steps run in the wrong order, the guard's hash check binds a stale file. See [Preregistration](#preregistration). |
| 9 | `src/transitsieve/analysis/run.py` (not yet read) and `src/transitsieve/analysis/backends/cuda_bls.py`, `Banded` | Name the backend and the `max_cuda_days` value used for the sealed run. Then do one of two things: choose the Astropy CPU backend, or attach the log of an executed `TRANSITSIEVE_TEST_CUDA=1` run of `tests/test_cuda.py` at the freeze commit. | The CUDA parity tests are skipped by default and were inspected, not executed. The preregistration's claim of identical records has no run log in the snapshot. |
| 10 | `src/transitsieve/analysis/cuda.py`, `library` (only if CUDA is chosen in item 9) | Record a SHA-256 of `bls.so`, or of `src/transitsieve/analysis/bls.cu` plus its build inputs, in the run record. | The method is pinned by the config hash alone, so a rebuilt kernel would go unnoticed. |
| 11 | `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py`, `src/transitsieve/analysis/variability.py`, `src/transitsieve/analysis/measure.py`, `src/transitsieve/analysis/bls.cu`, `src/transitsieve/analysis/backends/astropy_cpu.py`, `src/transitsieve/analysis/backends/base.py`, and lines 201–236 of `src/transitsieve/analysis/search.py` | A reader must review these against `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[measure]` and the alias keys of `config/method-kepler-5.toml`. Any defect found becomes a change of its own. | These files determine the signals being matched. Missing evidence for a freeze criterion blocks, as the table decided in thread #41a6. |
| 12 | `tests/` and the golden fixture | Complete the [Reproducibility](#reproducibility) review: state which tests pin which outputs and whether the golden fixture covers `kepler-5`. Attach an executed `pytest` log at the freeze commit. | The brief requires the reproducibility suite to be checked. This review has executed no test and inspected no test outcome. |

### Non-blocking, to fold into the same change set

Fold these into the same change set before the item 8 digest is recomputed:

- **Stale docstring.** Correct the "15 h" docstring on line 4 of `src/transitsieve/evaluate/eligibility.py`.
- **Matching objective.** Document the global objective of `assign` in `src/transitsieve/evaluate/match.py`, and align the module docstring of `src/transitsieve/evaluate/references.py` with it.
- **INJ3 eligibility component.** Specify and test which component of an INJ3 group supplies eligibility in `evaluate_curve` (`src/transitsieve/evaluate/run.py`).
- **Version files unchanged.** In the freeze commit, confirm that `config/method-kepler-0.toml` through `config/method-kepler-6.toml` are byte-identical to their state at `b29a1509c304`.

### Path to ASSENT

A follow-up review may return `ASSENT` with the new commit hash once all of the following hold:

- items 1–8 are merged, with their tests;
- items 9–12 are covered by a read or an executed log, cited by file and line;
- a `script:`-style recomputation shows that the config hash is still `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8`;
- the new evaluator digest matches the committed preregistration.

The `ReviewAssent` record must name that new commit, not `b29a1509c304`.

## Version 13

2026-12-14 21:05:53 CET · M2 (openai/gpt-6.2-sol) · changed: Method file

### Method file (rev. 3, M2 (openai/gpt-6.2-sol))

### Configuration identity

The SHA-256 of `config/method-kepler-5.toml` at `b29a1509c304` is `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` over 6,233 bytes (`script:s914017bb`, cross-checked by `script:s80dd56cd`). It matches the brief’s prefix and the full digest in `preregistrations/phase1/2026-12-14.md` (“The frozen method”). The file identifies `kepler-5` as a Kepler long-cadence method (`config/method-kepler-5.toml`, lines 29–31). Its versioning comment says runs pin the method by the file hash and parameter changes create a new method version (lines 27–28).

> `config/method-kepler-5.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)

### Motivating cases preserved in the snapshot

The configuration comments record why these settings were adopted. This is a trace to evidence in the pinned snapshot, not an independent reconstruction of Git history or a rerun of the motivating cases.

| Setting in `kepler-5` | Recorded motivation and source |
|---|---|
| Five candidate slots, up to ten passes, and a 0.5% repeat tolerance distinct from the 0.2% harmonic tolerance | A systematic near 13.03 d occupied four of five passes on the planet anchor. Repeats were made to consume passes rather than candidate slots. A later development run split peaks at 13.03 and 13.08 d at 0.2%, motivating the wider repeat tolerance (`config/method-kepler-5.toml`, lines 17–26 and `[search]`). |
| Running-median/MAD spectrum normalization with 6,667-period blocks | Raw-power peaks at 65 and 92 d outranked the 0.85 d planet anchor. The block was later reduced from 10,000 to 6,667 periods to retain approximately the same period span on the coarser grid (`config/method-kepler-5.toml`, lines 10–19 and `[search]`). |
| Variability search capped at half the detrending window, with per-quarter sinusoidal fits | Rotation at 0.97 d filled every candidate slot for an INJ1 star. The comments describe removing short-period variability when a per-quarter sinusoid fits it better than a box (`config/method-kepler-5.toml`, lines 21–22 and `[variability]`). |
| Grid oversampling of 2 and BLS oversampling of 5 | The comments report 47% less CPU per pass on eight curves, with the tested trains retaining their peaks and no margin over the best competing peak dropping by more than 0.9 SDE. This benchmark was not rerun here (`config/method-kepler-5.toml`, lines 10–15 and `[grid]`). |
| One-hour duration floor, stellar ceiling of twice the circular duration, and 15-hour fallback | The comments report that 0.5% of the acceptance injections were shorter than one hour, 13.6% exceeded 15 hours, and none exceeded twice the circular duration. The 15-hour value is a search fallback when stellar radius or mass is unavailable, not a universal search ceiling (`config/method-kepler-5.toml`, `[grid]`). |
| SDE threshold of 9.5 | The configuration traces the preceding increase to 10 to the 80 T3 controls (`config/method-kepler-5.toml`, lines 2–9 and `[search]`). The threshold split yielded 142, 145, and 146 strict recoveries out of 175 eligible INJ1 trains at 10, 9.5, and 9.0, respectively. None met 85%. The fallback rule would have selected 9.0; the user chose 9.5 because 9.0 gained one recovery at the cost of 28 more controls with a signal (`preregistrations/phase1/2026-12-14.md`, “What has already happened”). |

**Threshold recommendation:** Keep 9.5 as the disclosed pre-opening override, not as the result of applying the fallback rule. Record the override in the freeze decision; do not substitute 9.0 or tune the threshold after opening (`preregistrations/phase1/2026-12-14.md`, “What has already happened” and “What does not happen”).

### Rollback and preservation

All seven method files coexist at `b29a1509c304`. The table records the byte lengths and full SHA-256 digests computed from that snapshot (`script:s8466554e`). The names and thresholds are the `name` and `[search].sde_threshold` values in the corresponding files.

| File | Name | SDE threshold | Bytes | SHA-256 |
|---|---|---:|---:|---|
| `config/method-kepler-0.toml` | `kepler-0` | 7.0 | 2,533 | `875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38` |
| `config/method-kepler-1.toml` | `kepler-1` | 7.0 | 2,956 | `7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6` |
| `config/method-kepler-2.toml` | `kepler-2` | 7.0 | 4,535 | `dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82` |
| `config/method-kepler-3.toml` | `kepler-3` | 7.0 | 5,320 | `4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875` |
| `config/method-kepler-4.toml` | `kepler-4` | 10.0 | 5,776 | `3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081` |
| `config/method-kepler-5.toml` | `kepler-5` | 9.5 | 6,233 | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| `config/method-kepler-6.toml` | `kepler-6` | 9.0 | 6,564 | `d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61` |

**Preservation recommendation:** Require all seven files at the eventual freeze commit to match this baseline byte for byte. Include `config/method-kepler-6.toml` in that check: it preserves the later 9.0 alternative, not the method selected for freeze (`config/method-kepler-5.toml` and `config/method-kepler-6.toml`, `[search]`; `preregistrations/phase1/2026-12-14.md`, “What has already happened”). For a rollback on nonsealed inputs, select the existing file for the intended version rather than rewriting the pinned configuration. Rollback does not authorize another opening (`config/method-kepler-5.toml`, lines 27–28; `preregistrations/phase1/2026-12-14.md`, “What does not happen”). The hashes establish the preservation baseline; they do not establish equality to an earlier commit or demonstrate that a rollback run succeeds.
