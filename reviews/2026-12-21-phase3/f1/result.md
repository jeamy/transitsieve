# Follow-up F1, table B, version 23 (run `rmxwt9j0rcf469fee`, task `review-phase3-f1`, at `4c50eb3dd74d`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 3, agent-2_

This is follow-up F1 of the pre-freeze code review of transitsieve Phase 3. It reviews the repository at the pinned commit `4c50eb3dd74d` and covers only the method files tess-0 (`config/method-tess-0.toml`) and tess-4 (`config/method-tess-4.toml`). Every code citation in this document refers to that commit. Paths are given from the top of the repository.

### What F1 closes

F1 closes only the checks that run 1 left open in three groups.

- **Group 1: the science path.**
  - tess-0 against kepler-5, and tess-4 against tess-0, shown as text.
  - The Kepler fallbacks in `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py` and `src/transitsieve/analysis/run.py`.
  - The kernel `src/transitsieve/analysis/bls.cu`, judged by inspection only.
  - The threshold replay in `src/transitsieve/analysis/trace.py`.
- **Group 2: the evaluator and the sealed opening.**
  - The evaluator files `src/transitsieve/evaluate_tess/run.py`, `src/transitsieve/evaluate/run.py`, `src/transitsieve/evaluate/match.py` and `src/transitsieve/evaluate/eligibility.py`.
  - The write-once store `src/transitsieve/records/store.py`.
  - The reference positive in `src/transitsieve/phase3/decide.py`.
- **Group 7: the blinding.**
  - The test `tests/test_import_graph.py`.
  - The import chain `src/transitsieve/arms/b.py` → `src/transitsieve/phase3/budget.py`.
  - The callers in `src/transitsieve/cli.py` of the `src/transitsieve/phase3/` modules that read the sealed ledger.

### What F1 takes from run 1 without repeating it

According to the supplied brief, run 1 established three results:

- The five digests were equal in both tables (`script:sd8908bb0`, `script:s171a9350`).
- It found no code defect.
- Table B (`reviews/2026-12-21-phase3/run-1/table-B.md`) compared tess-0 and kepler-5 key by key.

F1 cites these results and does not derive them again. The brief requires two exceptions:

- The digests are recomputed once. See [Digests](#digests).
- Table B is confirmed against the files in one pass. See [The method files](#the-method-files).

The brief says the evaluator directories did not change between `36dc9a2940ba` and the pin. F1 relies on that statement and does not review those directories again beyond the checks run 1 left open. The brief lists the changes since run 1 as:

- the archive module's `preregistered` (`src/transitsieve/archive/tess_field.py`);
- `--preregistration` in `src/transitsieve/cli.py`;
- `tests/test_tess_field.py`;
- the draft preregistration `preregistrations/phase3/2026-12-20.md`;
- the review files under `reviews/`.

### Run-1 paths as found at the pin

The brief places run 1's notes in a `notes.md` inside `reviews/2026-12-21-phase3/run-1/`. That directory holds only the two table files at `4c50eb3dd74d`. The notes file (3247 bytes) is one level up, at `reviews/2026-12-21-phase3/notes.md`.

This document treats that file as run 1's notes. It does not assume that the file lists the five run-1 digest values until they have been read there.

The mismatch is recorded under [Non-blocking findings](#non-blocking-findings), with the recommendation to correct the path in `reviews/2026-12-21-phase3/brief-f1.md`. It blocks nothing as long as the digests can be taken from the existing file.

### What F1 leaves out

- **F2's groups.** All open checks outside groups 1, 2 and 7 belong to F2, a separate task with its own brief (`reviews/2026-12-21-phase3/brief-f2.md`). F1 neither closes nor judges them.
- **Empirical GPU parity.** No logs are supplied. `src/transitsieve/analysis/bls.cu` is therefore judged only for consistency with the owner's parity statements, and F1 claims no measured agreement.
- **Evaluation-field labels.** No label of the evaluation field is drawn or read, and the room never sees one.
- **Method files other than tess-0 and tess-4.** They enter only through the SHA-256 occurrence check against the draft.

## Digests

_section s2, revision 5, agent-0_

At `4c50eb3dd74d`, one run (`script:s314425a8`) recomputed all five frozen digests. Each matches the corresponding run-1 value in `reviews/2026-12-21-phase3/run-1/table-B.md` (lines 23–31, `script:s171a9350`). The run-1 summary, `reviews/2026-12-21-phase3/notes.md` (lines 15–24), also records Table A’s agreement (`script:sd8908bb0`).

| Input | F1 result (`script:s314425a8`) | Run-1 value | Agreement |
|---|---|---|---|
| `config/method-tess-0.toml` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | Equal |
| `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | Equal |
| `config/sample-tess-eval.toml` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | Equal |
| Kepler evaluator: `src/transitsieve/evaluate/` | `3b2e054370fe` | `3b2e054370fe` | Equal |
| TESS evaluator: `src/transitsieve/evaluate/` and `src/transitsieve/evaluate_tess/` | `55129b31bbb6` | `55129b31bbb6` | Equal |

`script:s314425a8` used full SHA-256 for the three configuration files. For the evaluators it took the first 12 hex digits of SHA-256 over the ordered file inputs, using a bare filename for Kepler and a directory-qualified filename for TESS, followed in each case by a NUL and the file contents. Those are the two formats specified in `reviews/2026-12-21-phase3/brief.md` (lines 17–26).

### Closure and sandbox read-limit note

- **Five-digest check — closed.** All five digests match run 1 at `4c50eb3dd74d` (`script:s314425a8`). The recomputed Kepler evaluator digest (`3b2e054370fe`) also matches the Phase 2 baseline in `reviews/2026-12-21-phase3/brief.md` (lines 17–19), closing the Phase 2 continuity check in [Matching and eligibility](#matching-and-eligibility). Neither check requires a code change.
- **Why two scripts are cited.** The table initially preferred one combined script for both the five digests and the all-method SHA-256 occurrence check. However, reading all twelve `config/method-*.toml` files, `preregistrations/phase3/2026-12-20.md`, `config/sample-tess-eval.toml`, and the Python files in `src/transitsieve/evaluate/` and `src/transitsieve/evaluate_tess/` in one run exceeds the sandbox’s 20-file read limit (`script:s49f8e67c`). To respect both that hard limit and the brief’s requirement to recompute the five digests once, F1 cites one authoritative run for each check without duplicating either: `script:s314425a8` for the five digests above, and `script:s24383231` for the all-method SHA-256 occurrence check in [The method files](#the-method-files). Both scripts agree on the SHA-256 values of `config/method-tess-0.toml` and `config/method-tess-4.toml`.

## The method files

_section s3, revision 2, agent-0_

### `config/method-tess-0.toml` against `config/method-kepler-5.toml`

One pass over `config/method-tess-0.toml` (lines 1–73) and `config/method-kepler-5.toml` (lines 1–88) at `4c50eb3dd74d` confirms the key-by-key comparison in `reviews/2026-12-21-phase3/run-1/table-B.md` (lines 70–85): only the header/inline comments, `name`, and the mission-adapter keys differ.

As text, the differing key lines are:

> `config/method-kepler-5.toml`: name = "kepler-5"
> `config/method-tess-0.toml`: name = "tess-0"

> `config/method-kepler-5.toml`: mission = "Kepler"
> `config/method-tess-0.toml`: mission = "TESS"

> `config/method-kepler-5.toml`: cadence = "long"
> `config/method-tess-0.toml`: cadence = "2-min"

> `config/method-tess-0.toml`: segment = "sector"              # the header that names a file's segment (Kepler: QUARTER)

> `config/method-kepler-5.toml`: quarters = [1, 17]              # Q0 is dropped: the DR25 runs and the SCR orders use Q1-Q17
> `config/method-tess-0.toml`: sectors = [1, 99]               # every sector a star has

> `config/method-tess-0.toml`: quality_column = "QUALITY"

> `config/method-kepler-5.toml`: quality_bitmask = 1130799
> `config/method-tess-0.toml`: quality_bitmask = 17087

> `config/method-tess-0.toml`: cadence_s = 120.0

> `config/method-kepler-5.toml`: normalize = "median per quarter"
> `config/method-tess-0.toml`: normalize = "median per sector"

> `config/method-kepler-5.toml`: pixel_arcsec = 3.98
> `config/method-tess-0.toml`: pixel_arcsec = 21.0

`segment`, `quality_column`, and `cadence_s` are absent from `config/method-kepler-5.toml` (their Kepler defaults are cited in [The Kepler path, the kernel and the replay](#the-kepler-path-the-kernel-and-the-replay)). Every other key and value in `[read]` (`flux`), `[preprocess]` (`clip_sigma_upper`, `clip_iterations`, `gap_days`), `[detrend]`, `[variability]`, `[grid]`, and `[search]` is identical between `config/method-kepler-5.toml` (lines 33, 42–85) and `config/method-tess-0.toml` (lines 16, 28–70).

### `config/method-tess-4.toml` against `config/method-tess-0.toml`

Comparing `config/method-tess-4.toml` (lines 1–68) against `config/method-tess-0.toml` (lines 1–73) shows that only the header comment (lines 1–5 vs. lines 1–9 and blank line 10), `name` (line 6 vs. line 11), and `[search] sde_threshold` with its inline comment (line 57 vs. line 62) differ:

> `config/method-tess-0.toml`: name = "tess-0"
> `config/method-tess-4.toml`: name = "tess-4"

> `config/method-tess-0.toml`: sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)
> `config/method-tess-4.toml`: sde_threshold = 11.0            # tess-4 (tess-0 and kepler-5: 9.5)

Every other line in `[read]`, `[preprocess]`, `[detrend]`, `[variability]`, `[grid]`, `[search]`, and `[measure]` is byte-for-byte identical.

### Method-file SHA-256 occurrences in `preregistrations/phase3/2026-12-20.md`

`script:s24383231` (SHA-256 self-test on `"abc"`: `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`) hashed all twelve `config/method-*.toml` files at `4c50eb3dd74d` and checked whether each 64-hex-digit digest occurs in `preregistrations/phase3/2026-12-20.md`. (A single combined run with the evaluator directories hit the sandbox's 20-file read limit in `script:s49f8e67c`, so the five-digest recomputation is tracked separately in [Digests](#digests).)

| Method file | Bytes | SHA-256 (`script:s24383231`) | Occurs in `preregistrations/phase3/2026-12-20.md` |
|---|---|---|---|
| `config/method-kepler-0.toml` | 2533 | `875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38` | No |
| `config/method-kepler-1.toml` | 2956 | `7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6` | No |
| `config/method-kepler-2.toml` | 4535 | `dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82` | No |
| `config/method-kepler-3.toml` | 5320 | `4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875` | No |
| `config/method-kepler-4.toml` | 5776 | `3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081` | No |
| `config/method-kepler-5.toml` | 6233 | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | No |
| `config/method-kepler-6.toml` | 6564 | `d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61` | No |
| `config/method-tess-0.toml` | 4356 | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | **Yes** |
| `config/method-tess-1.toml` | 4160 | `02654d50103b40686252863a89a20682d826f89016ab8859fc6acd633009f88c` | No |
| `config/method-tess-2.toml` | 3977 | `e3c8ee8a38b3562ca9ae93b05d15ae92b4478746e5a4376e6c1fa7bb0d53c5cf` | No |
| `config/method-tess-3.toml` | 3977 | `4a1c30d2c035c0c292f297338ad03957adf6c657af4837a983632d18ace87fe6` | No |
| `config/method-tess-4.toml` | 3977 | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | **Yes** |

Only `config/method-tess-0.toml` and `config/method-tess-4.toml` have their SHA-256 digests present in `preregistrations/phase3/2026-12-20.md`; no other method file's SHA-256 occurs there.

## The Kepler path, the kernel and the replay

_section s4, revision 4, agent-2_

### Kepler fallbacks: an absent key takes the Kepler value

Each fallback is a single `dict.get` default or an `is not None` branch. A Kepler method without the Phase 3 keys therefore follows the Phase 2 path.

**`read_star` in `src/transitsieve/analysis/read.py`, from line 62:**

> `src/transitsieve/analysis/read.py`:     seg = r.get("segment", "quarter")  # Kepler: quarter; TESS: sector

- Line 65 defaults the segment name to `"quarter"`.
- That name sets the range key, `r[seg + "s"]` at line 66.
- It also sets the FITS header keyword, `h[0].header[seg.upper()]` at line 78.
- For a Kepler method these are `quarters` and `QUARTER`.

> `src/transitsieve/analysis/read.py`:     quality_col = r.get("quality_column", "SAP_QUALITY")

- Line 69 defaults the quality column to `SAP_QUALITY`.

> `src/transitsieve/analysis/read.py`:     cadence_s = r.get("cadence_s")

- Line 70 defaults the cadence to `None`.
- Line 80 skips the cadence guard `if cadence_s is not None and abs(...) > 1e-3` when the cadence is `None`. A Kepler method is therefore read without a cadence check, as in Phase 2.

**`detrend` in `src/transitsieve/analysis/prep.py`, line 73:**

> `src/transitsieve/analysis/prep.py`:             n = int(round(w / (method["read"].get("cadence_s", CADENCE_DAYS * 86400) / 86400))) | 1

- This fallback is reached only in the `savgol` branch (line 72).
- Without `cadence_s`, the window in cadences uses the module constant `CADENCE_DAYS`, which is Kepler's cadence.
- The `biweight` and `median` branches (lines 69–71) work in days and have no cadence fallback.

**`src/transitsieve/analysis/run.py`:**

- **`load_method`, line 37.** It returns the parsed TOML and the SHA-256 of the raw bytes (lines 38–39). The check in [The method files](#the-method-files) therefore hashes exactly what is analysed.
- **`prepare_series`, line 74.**
  - The TESS-only `scr` branch (lines 84–87) is entered only when `control == "scr"`.
  - The Kepler orders `scr1`–`scr3` take the `transforms.ORDERS` branch (lines 82–83).
  - `variability` is applied only `if "variability" in method` (line 96).
  - This function has no other mission switch.
- **`analyse_star`, line 141.**
  - The mission switch is `base = "tess" if method.get("mission") == "TESS" else "dr25"` (line 148). A method without `mission` reads `dr25` curves.
  - The injection-provenance check (lines 162–165) applies only when `variant == "inj"` and `mission == "TESS"`.
  - `record_key` (line 46) adds the `tess/` prefix only for a TESS method.

**Judgement:** at every branch cited, the Kepler path without the new keys reduces to the Phase 2 behaviour.

### `src/transitsieve/analysis/bls.cu`: source consistency with the owner's parity statements

By the table's decision, F1 judges the kernel by inspection only. Measured agreement is the owner's result, not F1's. See the GPU-parity entry under [Non-blocking findings](#non-blocking-findings).

**Trial-period mapping: one warp per period.**

- `fit_periods` (lines 61–64) maps one warp to one trial period:
  - `warp = threadIdx.x >> 5`
  - `pid = blockIdx.x * (blockDim.x >> 5) + warp`
  - `if (pid >= count) return;`
- Each warp has its own histogram, either `workspace + pid * stride` or a slice of shared memory (line 72).
- The kernel uses only `__syncwarp` and `*_sync(0xffffffff, …)` collectives, with no `__syncthreads`.
- This matches the header comment at line 31: "one trial period with zero inter-warp barriers".

**FP64 accumulation order.**

- **Binning (lines 79–109).** Each pass folds 32 successive cadences.
  - Lanes with the same bin are grouped by `__match_any_sync`.
  - The lowest lane in a group loads `hist[bin]`.
  - That lane adds its peers' values in ascending lane order, which is ascending cadence index (`__ffs` loop, lines 101–106).
  - Successive passes run in cadence order, so each bin receives its addends in the order of a sequential loop over cadences.
- **Fast bin index (lines 82–92).** The reciprocal-multiplication index is used only away from bin boundaries. Near a boundary the code falls back to the reference expression `1 + int((time - period*floor(time/period))/step)`.
- **Prefix sum (lines 117–132).** It is a running `sum` over bins 1…`bins`, added strictly left to right. Each lane takes its snapshot at `k == lane`. The additions are never reassociated.

**Tie rule.**

- **Per lane (lines 138–156).**
  - Durations form the outer loop and phases the inner loop.
  - The comparison is strict, `score > best_power`, with `order = k*stride + phase`.
  - Each lane therefore keeps its first maximum in (duration, phase) order.
- **Warp reduction (lines 158–171).**
  - It takes the higher power. On equal power it takes the lower `order` (`op == best_power && oord < order`).
  - The result is the global first maximum, whatever the lane split.
- This equals a sequential first-maximum scan, provided `phase < stride`. That condition holds if the workspace stride is at least `bins + 1`.

**Judgement:** the period mapping, the accumulation order and the tie rule are consistent with the owner's parity statements.

**Non-blocking reservation: FMA contraction.**

- Bit-identical parity also requires that the compiler does not fuse multiply-adds in:
  - `time - period * q` (line 84);
  - the `depth` expression (line 145);
  - `0.5 * win * depth * depth` (line 147).
- nvcc contracts by default (`-fmad=true`), and F1 did not read the build flags.
- **Recommendation:** confirm `-fmad=false` or explicit `__dmul_rn`/`__dadd_rn`.
- This bears on exact parity only, not on correctness.

### The threshold replay in `src/transitsieve/analysis/trace.py`

**Scope.** The evaluation field is analysed by the full search without `--traces`. The replay matters only for the development-field threshold choice that selected tess-4.

**`--traces` is off by default.**

> `src/transitsieve/cli.py`: an.add_argument("--traces", action="store_true", help="save or replay compact sieve traces across thresholds")

- `store_true` defaults to `False` (`src/transitsieve/cli.py`, line 335).
- `analyse_star` defaults to `traces: bool = False` (`src/transitsieve/analysis/run.py`, line 142).
- Without the flag, `trace_root` and `trace_id` stay `None` (`src/transitsieve/analysis/run.py`, lines 170–176).
- `analyse_series` then calls `search.sieve` directly (line 121) and writes no `trace_replayed` key (lines 125–126).

**When a replay happens.**

- `run` (line 74) replays only when a stored trace with the same identity has `saved["trace"]["threshold"] <= method["search"]["sde_threshold"]` (line 85). This is the case of tess-4 at 11.0 served from tess-0's trace at 9.5.
- `identity` (line 35) hashes everything except `name` and `search.sde_threshold` (lines 37–41). Any other difference forces a fresh search.
- `prefix` (line 53) works as follows:
  - It walks the stored peaks in pass order.
  - At the first peak with `c.sde < threshold` it stops with `passes = c.pass_` (lines 59–63).
  - It folds repeats into aliases of their pass (lines 66–70).
  - It applies `merge_aliases` with the replayed method (line 71).
  - It refuses a lower threshold (lines 55–56).

**`sieve` in `src/transitsieve/analysis/search.py` (line 150), read at the pin. Its trajectory does not depend on `sde_threshold`.**

`sde_threshold` occurs in the file only twice:

> `src/transitsieve/analysis/search.py`:         trace.update(peaks=[], threshold=s["sde_threshold"])

> `src/transitsieve/analysis/search.py`:         if not np.isfinite(level) or level < s["sde_threshold"]:

Line 159 only records the threshold in the trace. Line 183 is the stopping test. The three points left open in the previous revision are closed as follows.

1. **The threshold acts only as the stopping test.**
   - Each pass computes the spectrum on `keep` (lines 165–167).
   - It then computes `level` (normalized at lines 169–179, or raw at lines 180–182).
   - None of this reads the threshold.
2. **The pass count matches.**
   - `passes` is incremented at line 164, before the test at line 183.
   - A full run at threshold T therefore breaks with `passes` equal to the number of the first pass whose `level < T`.
   - That pass is the one whose `Candidate` would carry `pass_ = passes` (line 186) and `sde = level`.
   - At the lower stored threshold that peak passed the test and was traced (lines 193–196). So `prefix`'s `c.sde < threshold` with `passes = c.pass_` reproduces the same stop.
3. **Sub-threshold peaks change no mask.**
   - Masking (`keep &= ~in_transit(...)`, line 189) and the repeat/alias bookkeeping (lines 190–202) run only after the test at line 183 has passed.
   - Every peak before the stop is above both thresholds. The full run at T and the stored run therefore share `keep`, `found` and the aliases up to the stop.
   - The other stops are reached identically when no stored peak falls below T:
     - `empty_mask` (line 162) and `invalid_spectrum` (line 177) do not depend on the threshold.
     - A stored `below_threshold` stop has `stop_sde` below the stored threshold, which is at most T, so T stops there too.
     - The `k_max` and `max_passes` caps (line 160) depend only on `found` and `passes`, which are shared.
   - `merge_aliases` (line 211) reads `harmonics`, `harmonic_tolerance` and `harmonic_epoch_tolerance`, not the threshold. Re-applying it with the replayed method (`trace.py`, line 71) gives the full run's result.

**Judgement — closed.** A higher threshold replayed from the lowest threshold's trace yields the same candidates and pass count as a full run at that threshold. The development-field numbers that chose tess-4 are valid on this point. The replay never touches the evaluation field, since `--traces` is off by default. This closes the replay row in the closure table under [Verdict](#verdict), and the sieve item among the open checks there is withdrawn.

## Matching and eligibility

_section s5, revision 3, agent-1_

- **Matching — verified at `4c50eb3dd74d`.** In `src/transitsieve/evaluate/match.py`, `RATIOS`, `RATIO_TOLERANCE`, and `judge` (line 62) define the strict, half-period alias, and double-period alias tests at period ratios of 1, ½, and 2, respectively. The period error must be **at most 2% of the target period** for the tested ratio. The worst midpoint offset must be **at most half the reference duration**, or half the signal duration if the reference supplies none. Within the observed span, strict and half-period matches require a corresponding signal midpoint for every reference midpoint; double-period aliases require a corresponding reference midpoint for every signal midpoint. `assign` (line 82) assigns signals to train groups globally and one-to-one: it maximizes strict matches first, then alias matches, then minimizes the sum of the worst midpoint offsets. Remaining ties use stable group and signal keys.
- **Eligibility — verified at `4c50eb3dd74d`.** In `src/transitsieve/evaluate/eligibility.py`, `assess` (line 78), with `physical` and `observed_events`, requires **at least 3 observed events**, **expected SNR at least 10**, and **reference duration at most 30 h**. All three bounds are inclusive. An event counts as observed when at least half its expected in-transit cadences survive the quality cuts. A missing duration makes the train ineligible; when `a/R*` is supplied, the physical cut additionally requires `a/R* > 1 + Rp/R*`.
- **Phase 2 continuity — closed.** The recomputation in [Digests](#digests) (`script:s314425a8`) gives `3b2e054370fe` for `src/transitsieve/evaluate/`, matching the Phase 2 baseline in `reviews/2026-12-21-phase3/brief.md` (lines 17–19). The matching and eligibility implementations are unchanged from that baseline.

## The sealed opening

_section s6, revision 3, agent-0_

### `splits_of` and `SplitAssignment`: membership, not a label

In `src/transitsieve/evaluate_tess/run.py`, `cmd_evaluate` calls `splits_of` (line 250) before `claim_opening` (line 261). `splits_of` (`src/transitsieve/evaluate/run.py`, line 64) reads `SplitAssignment` records from the sealed ledger to map each star to its split (`development`, `threshold`, `sealed`, or `reserve`).

The draft preregistration states under "What does not happen":

> `preregistrations/phase3/2026-12-20.md`: - No label of the evaluation field is read before its curves are analysed with every frozen method and, for the arm
> `preregistrations/phase3/2026-12-20.md`:   decision, before all sixteen rankings of a method are frozen.

**Judgement:** reading `SplitAssignment` is split membership, not a label in the draft's sense. It identifies which stars belong to the requested split so `cmd_evaluate` can filter `tasks` (line 251) and verify via `signal_index` (line 256) that every curve in that split has already been analysed with the method file before claiming the opening. The actual labels—`HostRows` (catalogue trains), `SampleLabel` (strata), and `Injection` (sealed injection parameters)—are read only after `claim_opening` succeeds (`src/transitsieve/evaluate_tess/run.py`, lines 266–277).

### Write-once opening claim

`claim_opening` (`src/transitsieve/evaluate_tess/run.py`, line 83) writes a `SealedOpening` record keyed `f"{sample_key}/{split}/{method_name}"` with a fresh random nonce and timestamp:

> `src/transitsieve/evaluate_tess/run.py`:     payload = info | {"sample": sample_key, "split": split, "method_name": method_name,
> `src/transitsieve/evaluate_tess/run.py`:                       "nonce": secrets.token_hex(16), "ts": time.time()}

`SealedLedger` (`src/transitsieve/records/sealed.py`, line 17) subclasses `RecordStore` and inherits `RecordStore.put` (`src/transitsieve/records/store.py`, line 146). `RecordStore.put` acquires both an in-process mutex (`self._mutex`) and an exclusive file lock (`fcntl.flock(fd, fcntl.LOCK_EX)` in `_locked`, lines 141–144), catches up to the end of the append-only file (`f.catch_up(fd)`, line 153), and compares the new payload's SHA-256 against any existing digest for that key (`held = f.digests.get(key)`, line 156). Because each call generates a fresh 16-byte nonce, any second claim for the same `(sample, split, method)` has a different payload digest and raises `DigestConflict` (lines 159–160), which `claim_opening` converts to `Refused` (lines 95–97). A second claim—whether sequential or concurrent across threads or processes—therefore fails.

### Build check, evaluator regex, and method SHA-256 check

- **`build_differs`** (`src/transitsieve/evaluate/run.py`, line 83), called from `guard` (`src/transitsieve/evaluate_tess/run.py`, line 63), verifies that `.git` exists, that the assented commit is an ancestor of `HEAD`, that no tracked changes exist since that commit in `BUILD_PATHS` (`"src/transitsieve"`, `"uv.lock"`, `"pyproject.toml"`, `"scripts/build-cuda.sh"`, line 75) or the optional `method_file`, and that no untracked Python files exist under `src/transitsieve` (lines 90–104).
- **`preregistered_evaluator`** (`src/transitsieve/evaluate/run.py`, line 107) searches the preregistration text with:

> `src/transitsieve/evaluate/run.py`: PREREG_EVALUATOR = re.compile(r"^\|\s*Evaluator digest\s*\|\s*`([0-9a-f]{12})`", re.MULTILINE)

  In `preregistrations/phase3/2026-12-20.md` (line 55), this matches only the table row `| Evaluator digest | `55129b31bbb6` …`, which is the TESS evaluator digest (`evaluate_tess.run.evaluator_digest`, line 100). The Kepler digest (`3b2e054370fe`) appears only in the explanatory prose of that same row, not in a row of its own, so `preregistered_evaluator` captures only the TESS value (see also [Non-blocking findings](#non-blocking-findings)).
- **Method SHA-256 check:** `guard` (`src/transitsieve/evaluate_tess/run.py`, lines 72–73) refuses any method whose file SHA-256 does not occur in the preregistration text (`if sha not in text:`). As shown in [The method files](#the-method-files) (`script:s24383231`), only `config/method-tess-0.toml` and `config/method-tess-4.toml` have their SHA-256 digests in `preregistrations/phase3/2026-12-20.md`; no other `config/method-*.toml` file's digest occurs there.

### Reference positive classification for the decision

In `src/transitsieve/phase3/decide.py` (`run`, lines 83–115), after recording `Phase3ArmOpening` (lines 77–81), the decision reads `SampleLabel` strata (lines 84–85) and `EvaluationRow` records matching `tess/<method>/<sample>/<split>/<evaluator>/…` (lines 88–90). Only strict matches (`p.get("match") == "strict"`, line 96) are classified into `kind`:

- `p.get("kind") == "injected" and p.get("variant") == "inj"` → `"inj"` (lines 98–99);
- `p.get("kind") == "catalogue" and strata.get(int(p["tic"])) == "confirmed"` → `"catalogue"` (lines 100–101).

For each batch, `p_set = {s for s in a if sig_of(s) in kind}` (line 113) forms the reference positives and `i_set = {s for s in p_set if kind[sig_of(s)] == "inj"}` (line 114) forms the injection positives. `p_set` is passed to `decide` imported from `src/transitsieve/phase2/decide.py` (line 30; called at line 121 with `top=20`, `min_gain=16`, `max_batch_loss=3`). `src/transitsieve/phase2/decide.py` (`decide`, lines 42–64) applies the four Phase 2 gates (exact one-sided McNemar `p < 0.05`, exact $2^8$ batch-swap permutation `p < 0.05`, net gain $\ge 16$, no batch loss $\le -3$) on those reference positives, and `src/transitsieve/phase3/decide.py` combines that result with `injection_gate` (lines 38–41, 123: no batch with B 3 or more injection positives below A) in `outcome` (lines 44–45).

## The blinding

_section s7, revision 4, agent-0_

### Guarded roots

`tests/test_import_graph.py` names the sealed ledger and the guarded roots at lines 8 and 10–11:

> `tests/test_import_graph.py`: SEALED = "transitsieve.records.sealed"

> `tests/test_import_graph.py`: GUARDED = ("transitsieve.dossier", "transitsieve.forum", "transitsieve.batch", "transitsieve.analysis",

> `tests/test_import_graph.py`:            "transitsieve.arms")

These five roots are the ones the brief names: `dossier`, `forum`, `batch`, `analysis` and `arms`. Line 12 also guards the evaluator as a whole (`EVALUATOR = "transitsieve.evaluate"`).

`test_no_guarded_module_reaches_the_sealed_ledger` (line 67) makes three assertions:

- The list of guarded modules is not empty (line 68).
- No guarded module reaches `SEALED` (line 70).
- No guarded module reaches any `transitsieve.evaluate*` module (line 71).

### The transitive walk

**`imports_of` (line 23) parses the whole module and walks every node:**

> `tests/test_import_graph.py`:     for node in ast.walk(ast.parse(path.read_text())):

- `ast.walk` visits every node, including the bodies of functions.
  - An `import` inside a function therefore counts the same as a top-level import.
  - Hiding an import inside a function does not get it past the test.
- Absolute imports are collected at lines 30–31.
- Relative imports are resolved against the package at lines 32–37.
- Every `from x import y` also adds the dotted name `x.y` (line 39). A submodule imported by name is therefore caught.

**Parent packages are added (lines 41–44).** Importing a dotted module name also runs the `__init__` of each enclosing package, and the test includes those packages.

**Only `transitsieve` modules that exist as files are kept (line 45).**

**`reach` (line 48) closes the graph.** It is a worklist walk with a `seen` set (lines 49–56).

**The walk is self-tested.** `test_the_walk_sees_through_packages` (line 74) asserts two things at lines 76–77:

- `transitsieve.records` reaches `transitsieve.records.store`.
- `transitsieve.records` does not reach `SEALED`.

### `src/transitsieve/arms/b.py` → `src/transitsieve/phase3/budget.py` reaches only `records`

The new import is at the top of `src/transitsieve/arms/b.py`:

> `src/transitsieve/arms/b.py`: from ..phase3 import budget as phase3

Lines 33–37 of the test resolve this import as follows:

- The import level is 2 and the package is `transitsieve.arms`, so the base is `transitsieve`.
- The walk adds `transitsieve.phase3` and `transitsieve.phase3.budget`.

The chain from there:

1. `src/transitsieve/phase3/__init__.py` contains no import.
2. `src/transitsieve/phase3/budget.py` imports only stdlib modules (`re`, `secrets`, `time`, `typing`) and one project module:

   > `src/transitsieve/phase3/budget.py`: from ..records import RecordStore

3. `src/transitsieve/records/__init__.py` imports only `.store` (line 6). Its docstring says it does not import `records.sealed` (line 3).
4. `src/transitsieve/records/store.py` imports only stdlib modules (lines 16–30).

The closure of `transitsieve.phase3.budget` is therefore `{phase3, phase3.budget, records, records.store}`. It contains neither `records.sealed` nor any `evaluate` module.

The neighbouring import `from ..phase2 import budget as phase2` follows the same pattern. `src/transitsieve/phase2/budget.py` imports only `..records` (line 30).

Arm B's only `phase3` import is `budget`. It therefore reaches none of the sealed-ledger readers in `phase3`: `decide`, `dev_batches`, `eval_batches`, `gaia` and `withheld`.

### The `phase3` modules that read the sealed ledger, and their callers

All imports of `records.sealed` in `src/transitsieve/phase3/` sit inside function bodies.

| Module | Function holding `from ..records.sealed import SealedLedger` | Caller in `src/transitsieve/cli.py` (`_phase3`, line 146) |
|---|---|---|
| `src/transitsieve/phase3/dev_batches.py` | `run` (def line 75; import line 77) | `dev_batches.run`, action `dev-draw`, line 151 |
| | `batch_stars` (def 115; import 117) | `dev_batches.dossiers`, action `dev-dossiers`, line 157 (not read: whether `dossiers` calls `batch_stars`) |
| `src/transitsieve/phase3/eval_batches.py` | `_counts` (54; 55), `run` (64; 66), `run_replacement` (102; 104) | `eval_batches.run` / `run_replacement`, actions `eval-draw` / `eval-replace`, line 168 (both require `--preregistration`, line 164) |
| | `batch_stars` (125; 126) | `eval_batches.dossiers`, action `eval-dossiers`, line 174 (not read: the call to `batch_stars`) |
| `src/transitsieve/phase3/decide.py` | `run` (51; 52) | `decide.run`, action `decide`, line 184 (requires `--evaluator`, line 181) |
| `src/transitsieve/phase3/gaia.py` | `run` (115; 121) | `gaia.run`, action `gaia`, line 190 |
| `src/transitsieve/phase3/withheld.py` | `run` (100; 108) | `withheld.run`, the remaining action, line 192 |

`src/transitsieve/cli.py` imports these modules lazily, inside `_phase3` (lines 148, 158, 179, 188). `cli` is not a guarded root.

Placing these imports inside functions does not exempt the modules from the test, because `ast.walk` sees function bodies (see above). Under `tests/test_import_graph.py`, any guarded root that imported one of these modules would fail `test_no_guarded_module_reaches_the_sealed_ledger`. For the `arms` root, `src/transitsieve/arms/b.py`'s only `phase3` import is `budget`, as traced above; F1 did not manually trace the full static closure of the other four guarded roots.

### Limits and non-blocking points

- **The test was not executed, and only Arm B's chain was traced manually.** F1 read `tests/test_import_graph.py`, traced the `src/transitsieve/arms/b.py` → `src/transitsieve/phase3/budget.py` chain by hand, and identified the `src/transitsieve/cli.py` callers of the `phase3` sealed-ledger modules. F1 did not run `pytest` or manually compute the full static closure of `dossier`, `forum`, `batch`, and `analysis`.
- **Only the top-level files of each root are start points.** `guarded_modules` (line 59) starts the walk from `d.glob("*.py")`, which is not recursive. Modules in sub-packages of a guarded root are walked only if something imports them.
  - **Recommendation (non-blocking):** use `rglob("*.py")` so that any future sub-package is also a start point.
- **Dynamic imports are not seen.** The AST walk does not see `importlib` or `__import__`. No such use was found in the files read, but no repository-wide search was made.

**Group 7 judgement:** at `4c50eb3dd74d`, `tests/test_import_graph.py`'s five guarded roots and transitive `ast.walk` coverage are confirmed, the traced chain `src/transitsieve/arms/b.py` → `src/transitsieve/phase3/budget.py` reaches only `records` (not `records.sealed`), and the `src/transitsieve/cli.py` callers of the `phase3` sealed-ledger readers are identified in `_phase3` (lines 146–192). No change is required.

## Non-blocking findings

_section s8, revision 3, agent-1_

- **Run-1 notes link (editorial).** In the opening paragraph of `reviews/2026-12-21-phase3/brief-f1.md`, point the notes reference to `reviews/2026-12-21-phase3/notes.md`. The stale link does not block freeze; the fresh recomputation remains a separate requirement under [Digests](#digests).

### Open decisions

- **GPU parity evidence.** `reviews/2026-12-21-phase3/brief.md` (lines 50–55) reports the owner’s measurements and asks F1 to judge source consistency without requesting logs. **Recommendation:** do not make logs a freeze condition. Attribute the measured results to the owner and limit F1’s conclusion to the source inspection in [The Kepler path, the kernel and the replay](#the-kepler-path-the-kernel-and-the-replay).
- **Placement of the Kepler evaluator digest.** In `preregistrations/phase3/2026-12-20.md` (line 55), the Kepler digest appears in explanatory text. `preregistered_evaluator` in `src/transitsieve/evaluate/run.py` (lines 107–110) captures only the leading TESS digest. **Recommendation:** retain the single row with the TESS digest first. Do not treat the Kepler value’s placement as a defect or claim the parser checks both values; verify Kepler continuity separately through the recomputation in [Digests](#digests).

## Verdict

_section s9, revision 4, agent-2_

### Closure table at `4c50eb3dd74d` (`tess-0`, `tess-4`)

| Group | Check | Section | Disposition |
|---|---|---|---|
| Cross-cutting | Recompute the five digests once at `4c50eb3dd74d` and compare them with run 1 (`reviews/2026-12-21-phase3/run-1/table-B.md`, `reviews/2026-12-21-phase3/notes.md`) | [Digests](#digests) | Closed. All five are equal (`script:s314425a8`). |
| 1 | `config/method-tess-0.toml` vs. `config/method-kepler-5.toml` (confirms run-1 table B) | [The method files](#the-method-files) | Closed |
| 1 | `config/method-tess-4.toml` vs. `config/method-tess-0.toml` (text diff) | [The method files](#the-method-files) | Closed |
| 1 | Kepler fallbacks in `src/transitsieve/analysis/read.py`, `src/transitsieve/analysis/prep.py` and `src/transitsieve/analysis/run.py` | [The Kepler path, the kernel and the replay](#the-kepler-path-the-kernel-and-the-replay) | Closed |
| 1 | `src/transitsieve/analysis/bls.cu`: source consistency with the owner's parity statements | [The Kepler path, the kernel and the replay](#the-kepler-path-the-kernel-and-the-replay) | Closed by inspection only (non-blocking FMA note) |
| 1 | Threshold replay (`src/transitsieve/analysis/trace.py`, `src/transitsieve/analysis/run.py`, `src/transitsieve/cli.py`) | [The Kepler path, the kernel and the replay](#the-kepler-path-the-kernel-and-the-replay) | Closed. In `sieve` in `src/transitsieve/analysis/search.py`, `sde_threshold` is used only at line 159 (trace record) and line 183 (stopping test). `--traces` is off by default. |
| 2 | Matching and eligibility (`src/transitsieve/evaluate/match.py`, `src/transitsieve/evaluate/eligibility.py`), with Phase 2 continuity | [Matching and eligibility](#matching-and-eligibility), [Digests](#digests) | Closed. The rules are verified, and the Kepler evaluator digest `3b2e054370fe` is recomputed equal (`script:s314425a8`). |
| 2 | `splits_of` / `SplitAssignment`: membership or label (`src/transitsieve/evaluate/run.py`, `src/transitsieve/evaluate_tess/run.py`) | [The sealed opening](#the-sealed-opening) | Closed. It is membership. |
| 2 | Write-once opening claim (`claim_opening`, and `RecordStore.put` in `src/transitsieve/records/store.py`) | [The sealed opening](#the-sealed-opening) | Closed |
| 2 | `build_differs` and `preregistered_evaluator` (`src/transitsieve/evaluate/run.py`) | [The sealed opening](#the-sealed-opening) | Closed |
| 2 | Method SHA-256 occurrences in `preregistrations/phase3/2026-12-20.md` (`script:s24383231`) | [The method files](#the-method-files), [The sealed opening](#the-sealed-opening) | Closed |
| 2 | Reference-positive classification (`src/transitsieve/phase3/decide.py`, `src/transitsieve/phase2/decide.py`) | [The sealed opening](#the-sealed-opening) | Closed |
| 7 | Import-graph guard (`tests/test_import_graph.py`), the `src/transitsieve/arms/b.py` → `src/transitsieve/phase3/budget.py` chain, and the `src/transitsieve/cli.py` callers | [The blinding](#the-blinding) | Closed |

**Correction to the earlier text.** The bullet "Phase 2 continuity — pending the shared digest result" in [Matching and eligibility](#matching-and-eligibility) is superseded by the row above. That check is closed by `script:s314425a8`.

### Verdict

**ASSENT** for groups 1, 2 and 7 at commit `4c50eb3dd74d`, for `tess-0` (`config/method-tess-0.toml`) and `tess-4` (`config/method-tess-4.toml`).

Every open check of groups 1, 2 and 7 is now closed, and none of them found a code defect.

Two limits apply to this assent:

- **GPU parity.** The assent rests on source inspection of `src/transitsieve/analysis/bls.cu`, not on measured parity. That parity is the owner's result.
- **Import-graph test.** `tests/test_import_graph.py` was read but not executed.

The items under [Non-blocking findings](#non-blocking-findings) do not block freeze:

- the FMA contraction note;
- `rglob` in `guarded_modules`;
- the run-1 notes path;
- the placement of the Kepler digest.

The checks outside groups 1, 2 and 7 belong to F2 and are not judged here.
