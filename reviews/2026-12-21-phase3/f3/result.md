# Follow-up F3, table B, version 14, accepted (run `rmxwtzsi53c41f88d`, task `review-phase3-f3`, at `70f311a6005f`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 2, agent-2_

F3 is the third and last follow-up of the Phase 3 code review of transitsieve before freeze. The brief is `reviews/2026-12-21-phase3/brief.md`. The records are `reviews/2026-12-21-phase3/notes.md`, `reviews/2026-12-21-phase3/run-1/`, `reviews/2026-12-21-phase3/f1/` and `reviews/2026-12-21-phase3/f2/`.

The pinned commit is `70f311a6005f`. The table agreed this pin 3 of 3. Every file, line number and function named in this document is read at that commit. Any line number that differs from the one the brief gives is reported as a finding, with its file and line.

### What F3 covers

F3 covers only the four items the brief lists:

1. **The diff since `4c50eb3dd74d`.** It must touch only `preregistrations/phase3/2026-12-20.md` and `reviews/`, so that F1's and F2's results hold at the pin. See [Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2).
   - The one draft change expected is the serial execution of arm B's evaluation runs within each method (F2, N-B1).
2. **Group 4.** This closes F2's conditional assent on the condition stated in "The arms". See [Group 4](#group-4).
3. **Group 8, the four open numbers.** These are the clip window, the Python version, the simulation count and seed, and the 97/97/195 stratum sizes. The stratum sizes are recomputed by a script. See [Group 8: the four numbers](#group-8-the-four-numbers).
4. **The four draft statements added after run 1.** Each is checked against the code. See [The new draft statements](#the-new-draft-statements).

It ends with one overall verdict for `preregistrations/phase3/2026-12-20.md` and the methods tess-0 and tess-4. See [Verdict](#verdict).

### What F3 cites and does not re-review

| Record | Result taken as given | Source |
|---|---|---|
| Run 1 | Findings and non-blocking items as listed there | `reviews/2026-12-21-phase3/run-1/` |
| F1 | ASSENT for groups 1, 2 and 7 at `4c50eb3dd74d` | `reviews/2026-12-21-phase3/f1/result.md` |
| F2 | ASSENT for groups 3, 5 and 6 | `reviews/2026-12-21-phase3/f2/result.md`, Verdict |
| F2 | Every SHA-256 and the threshold rule of the preregistration verified | `reviews/2026-12-21-phase3/f2/result.md`, section "The preregistration" |
| F2 | Group 4 conclusion (198 bound unreachable, 139 + 10; caps traced to the first call and on resume), conditional on serial execution within each method | `reviews/2026-12-21-phase3/f2/result.md`, section "The batches and the arms" |

None of these checks is repeated here. They hold at `70f311a6005f` only to the extent that the diff check in [Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2) succeeds.

### What F3 leaves out

- **The catalogue pool counts.** The counts 118 (confirmed), 168 (PC) and 542 (EB) come from the public catalogues without a draw. F3 does not fetch the catalogues. These counts are taken as the owner stated them in commit `4f3a104`, and they are kept apart from the script-recomputed 97/97/195.
- **The draw itself.** The evaluation field is not drawn in F3. Drawing it is what an ASSENT permits after signing.
- **Re-execution of tess-0 or tess-4.** F3 does not run either method, and it does not repeat the timing or batching work behind group 4.
- **The git history.** The source F3 reads is a single snapshot at `70f311a6005f` and carries no git history. The diff since `4c50eb3dd74d` therefore cannot be computed directly here. It rests on what the review records hold. If no changed-path list or set of digests is recorded, this is listed as an open decision with a recommendation. It is not assumed.

## Code unchanged since F1 and F2

_section s2, revision 3, agent-0_

The pinned source at `70f311a6005f` is a single-commit snapshot without git history, so it cannot run `git diff 4c50eb3dd74d..70f311a6005f`, and `reviews/2026-12-21-phase3/notes.md` does not record a complete changed-path list since `4c50eb3dd74d`. What can be verified directly in this snapshot is the set of five frozen digests recorded at `4c50eb3dd74d` in `reviews/2026-12-21-phase3/f1/result.md` ("Digests", lines 65–80, `script:s314425a8`).

### Recomputed F1 digests at `70f311a6005f`

`script:s58e18a83` (SHA-256 self-test on `"abc"`: `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`) recomputed all five digests at `70f311a6005f` using the same formats specified in `reviews/2026-12-21-phase3/brief.md` (full SHA-256 for the three configuration files; 12-hex-digit SHA-256 over ordered filename + NUL + contents for the two evaluator trees):

| Input | At `70f311a6005f` (`script:s58e18a83`) | F1 at `4c50eb3dd74d` (`script:s314425a8`) | Status |
|---|---|---|---|
| `config/method-tess-0.toml` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | Match |
| `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | Match |
| `config/sample-tess-eval.toml` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | Match |
| Kepler evaluator (`src/transitsieve/evaluate/`) | `3b2e054370fe` | `3b2e054370fe` | Match |
| TESS evaluator (`src/transitsieve/evaluate/` and `src/transitsieve/evaluate_tess/`) | `55129b31bbb6` | `55129b31bbb6` | Match |

All five digests match. This confirms at `70f311a6005f` that `config/method-tess-0.toml`, `config/method-tess-4.toml`, `config/sample-tess-eval.toml`, `src/transitsieve/evaluate/`, and `src/transitsieve/evaluate_tess/` are unchanged since `4c50eb3dd74d`.

### Paths not covered by digests

The F1 digests do not cover the remaining protected paths named in the brief:

- `src/transitsieve` outside `src/transitsieve/evaluate/` and `src/transitsieve/evaluate_tess/`;
- `config/` outside the three hashed files above;
- `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh`, and `scripts/power_phase3.py`.

Because this snapshot has no git history, F3 cannot attach the actual `4c50eb3dd74d..70f311a6005f` changed-path list or draft diff here. Closing that gap requires running `git diff` in a clone that holds both commits; see [Verdict](#verdict).

### Expected draft edit at the pin

The expected draft edit is present at `70f311a6005f`. `reviews/2026-12-21-phase3/notes.md` ("Follow-ups F1 and F2") attributes it to F2 finding N-B1. Under "The arms", `preregistrations/phase3/2026-12-20.md` lines 145–147 say:

> `preregistrations/phase3/2026-12-20.md`:   runs of arm B run one at a time: the 40 USD check counts what is booked and the starting run's remaining cap, not

That verifies the serial-execution wording at the pin, not that it was the only edit to `preregistrations/phase3/2026-12-20.md` since `4c50eb3dd74d`.

### Open decision — carry F1 and F2 forward to the pin

Before signing, attach the output of the following commands to `reviews/2026-12-21-phase3/notes.md` under an F3 entry, using a clone with both commits:

```sh
git diff --name-status 4c50eb3dd74d..70f311a6005f
git diff 4c50eb3dd74d..70f311a6005f -- preregistrations/phase3/2026-12-20.md
```

Accept the carry-forward only if the first output lists changes solely to `preregistrations/phase3/2026-12-20.md` and paths under `reviews/` (none in `src/transitsieve`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh`, `config/`, or `scripts/power_phase3.py`), and the second output shows only the arm B serial-execution edit. Until then, the carry-forward for the paths not covered by `script:s58e18a83` remains unverified: the gap is in the review evidence, not a demonstrated code change. See [Non-blocking findings](#non-blocking-findings) and [Verdict](#verdict).

## Group 4

_section s3, revision 4, agent-1_

### F2 conclusion

In `reviews/2026-12-21-phase3/f2/result.md`, “The batches and the arms” (lines 249–277), F2 established that the 198-signal rejection bound cannot be reached: the subtotal before the closing star is at most 139, and that star adds at most 10, for a maximum of 149. Both methods use batches formed from the `tess-0` counts. F2 also traced the USD 4 per-batch and USD 40 per-method caps to the first paid model call and through resume. F3 cites those checks rather than repeating them.

F2’s conclusion at line 277 is the operative group 4 result:

> `reviews/2026-12-21-phase3/f2/result.md`: **Verdict input: ASSENT for group 4, `tess-0` and `tess-4`, under serial execution within each method.**

The stale Verdict entry is tracked separately under [Non-blocking findings](#non-blocking-findings).

### Serial-execution condition

At `70f311a6005f`, “The arms” in `preregistrations/phase3/2026-12-20.md` (lines 145–147) states:

> `preregistrations/phase3/2026-12-20.md`:   `config/prices-arm-b.toml`. Measured on the development batches: 1.66–1.71 USD a batch. A method's evaluation
> `preregistrations/phase3/2026-12-20.md`:   runs of arm B run one at a time: the 40 USD check counts what is booked and the starting run's remaining cap, not
> `preregistrations/phase3/2026-12-20.md`:   the allowance of another run in flight (review F2, N-B1).

This matches F2’s condition: arm B evaluation runs within a method run one at a time.

### Group 4 verdict

**ASSENT for group 4, tess-0 and tess-4.** The pinned draft satisfies F2’s serial-execution condition. Carrying F2’s code findings forward to `70f311a6005f` still requires the diff evidence specified in [Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2).

## Group 8: the four numbers

_section s4, revision 3, agent-2_

All four numbers match the code at `70f311a6005f`. Every line number the brief gives matches the pin, so this section raises no mismatch finding. Two kinds of source are kept apart below:

- The stratum sizes 97/97/195 were recomputed by script:s5b534cb7.
- The pool counts 118/168/542 are owner-reported and were not checked.

### The clip window of 25 cadences

`clip_upward` takes the window as a keyword with default 25:

> `src/transitsieve/analysis/prep.py`: def clip_upward(s: Series, sigma: float, iterations: int, window_cadences: int = 25) -> tuple[Series, int]:

Line 39 uses the window as the running-median width:

> `src/transitsieve/analysis/prep.py`: base = median_filter(y, size=window_cadences, mode="nearest")

The only call in the analysis path passes sigma and iterations from the method's `[preprocess]` table. It leaves out `window_cadences`, so the default of 25 applies to both tess-0 and tess-4:

> `src/transitsieve/analysis/run.py`: s, clipped = prep.clip_upward(s, method["preprocess"]["clip_sigma_upper"], method["preprocess"]["clip_iterations"])

That call is line 88 of `src/transitsieve/analysis/run.py`. **Verified.**

The window is a code constant, not a method key. That is the known non-blocking N11-b of the Kepler-5 review (`reviews/2026-12-14-kepler-5-followup/record/result.md`, line 561). It is cited here, not raised again. The window stays fixed only because F1's and F2's code results are carried to the pin (see [Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2)). The method SHA-256 does not pin it.

### Python 3.13

> `pyproject.toml`: requires-python = "==3.13.*"

This is line 8 of `pyproject.toml`. **Verified.** The constraint fixes the minor version 3.13, not a patch release. The draft's "Python 3.13" means the same thing.

### 2,000 simulations and seed 20261220

> `scripts/power_phase3.py`: ap.add_argument("--sims", type=int, default=2000)

> `scripts/power_phase3.py`: ap.add_argument("--seed", type=int, default=20261220)

These are lines 109 and 110 of `scripts/power_phase3.py`. They are **verified as the command-line defaults** of the power script. A run without `--sims` or `--seed` uses 2,000 simulations and seed 20261220.

F3 does not establish which arguments produced the recorded power result. F2 ("The preregistration") verified that result's SHA-256. That check identifies the recorded artifact, but it does not show the count and seed used to make it. F3 found no run record of the invocation and draws no inference about it.

### 97 confirmed, 97 PC, 195 EB

The code path is `stratum_sizes` in `src/transitsieve/archive/tess_field.py`:

> `src/transitsieve/archive/tess_field.py`: def stratum_sizes(n: int, fractions: dict[str, float]) -> dict[str, int]:

That function starts at line 104. At line 107 it calls `largest_remainder` over the seven non-reserve strata in `STRATA` order. `largest_remainder` is imported from `src/transitsieve/archive/phase1.py` (line 40):

> `src/transitsieve/archive/tess_field.py`: STRATA = ("confirmed", "toi", "eb", "inj", "scr", "inv", "field")  # the order of the draw: scarce pools first

`largest_remainder` normalises the weights by their sum, which is 0.90. Each stratum's size therefore includes its share of the reserve, which is drawn inside each stratum. The inputs come from `config/sample-tess-eval.toml`:

| Key | Value |
|---|---|
| `stars` | 1750 |
| `confirmed` | 0.05 |
| `toi` | 0.05 |
| `eb` | 0.10 |
| `inj` | 0.30 |
| `field` | 0.30 |
| `inv` | 0.05 |
| `scr` | 0.05 |
| `reserve` | 0.10 |

script:s5b534cb7 read `src/transitsieve/archive/tess_field.py`, `src/transitsieve/archive/phase1.py` and `config/sample-tess-eval.toml`. It reimplemented the rule in two steps:

1. Floor each quota.
2. Give the remaining seats to the largest remainders, using a stable tie order.

It returned:

| Stratum | Quota 1750·f/0.9 | Size |
|---|---|---|
| confirmed | 97.22 | **97** |
| toi (PC) | 97.22 | **97** |
| eb | 194.44 | **195** |
| inj | 583.33 | 584 |
| scr | 97.22 | 97 |
| inv | 97.22 | 97 |
| field | 583.33 | 583 |
| total | | 1750 |

The floors sum to 1748, which leaves two seats:

- The first goes to eb, which has the largest remainder, 0.444.
- The second goes to inj rather than field. Both have remainder 0.333, and inj comes first in `STRATA` under the stable sort.

The order of the remaining strata does not change confirmed, PC or EB. The fractions sum to 1 within the 1e-9 tolerance checked at line 105. **Verified: 97, 97, 195.**

**Pool counts, not checked.** The counts 118 (confirmed), 168 (PC) and 542 (EB) are owner-reported in commit `4f3a104` and taken as stated. All three exceed the sizes above. If they hold, `draw` takes no shortfall in these strata, although `take_all_if_short = ["confirmed", "toi"]` would allow one. This dependence on the counts is recorded as an open decision under [Non-blocking findings](#non-blocking-findings).

### Group 8 status

All four open numbers of F2 ("The preregistration", "Open decision") are verified at the pin. For the simulation count and seed, what is verified is the script defaults. F2 had already verified every SHA-256 and the threshold rule. This section requires no change.

## The new draft statements

_section s5, revision 3, agent-2_

At `70f311a6005f`, the four statements left open in `reviews/2026-12-21-phase3/f2/result.md` ("The preregistration") match the code. Each recommendation below concerns the wording in `preregistrations/phase3/2026-12-20.md`.

### 1. Record the preregistration before drawing the evaluation field

**ASSENT; retain.**

- For `fetch tess-field`, `src/transitsieve/cli.py` line 318 declares `--preregistration`.
- In `src/transitsieve/archive/tess_field.py`, `cmd_field` calls `preregistered` before it opens the HTTP client or draws the sample.
- For a configuration with `withhold_last`, `preregistered` (line 181) does three things:
  - it requires the supplied file;
  - it verifies the file's SHA-256 against the `Preregistration phase3` record;
  - it checks that the file contains the configuration's SHA-256.

This enforces the recorded-file prerequisite for the draw. It is not a separate signature check.

### 2. Use the full search without sieve-trace replay

**ASSENT; retain.**

The flag is opt-in:

> `src/transitsieve/cli.py`: an.add_argument("--traces", action="store_true", help="save or replay compact sieve traces across thresholds")

That is line 335. `_analyse` passes the flag unchanged to `run.cmd_analyse`:

> `src/transitsieve/cli.py`: sample_key=a.sample, backend=a.backend, traces=a.traces)

That is line 69. `cmd_analyse` (`src/transitsieve/analysis/run.py`, line 243, `traces: bool = False`) forwards the flag to `analyse_star` at line 272.

In `analyse_star`, the trace parameters start empty and are set only under the flag:

> `src/transitsieve/analysis/run.py`: trace_root = trace_id = None

> `src/transitsieve/analysis/run.py`: if traces:

Those are lines 170 and 171. The search itself is then called as follows:

> `src/transitsieve/analysis/run.py`: out = analyse_series(s, method, star, control, backend=backend, trace_root=trace_root, trace_id=trace_id,

That is line 177. Without `--traces`, `analyse_series` therefore receives `trace_root=None` and `trace_id=None`. No trace is saved or replayed, and the sieve runs in full.

F3 read the dispatch only as far as this call. It did not read inside `analyse_series`. The claim that a `None` trace root means a plain full search rests on run 1, F1 and F2, which reviewed that function. It is not re-reviewed here.

### 3. Classify a qualifying dip with no measurable centroid as "reproduced on target"

**ASSENT; retain.**

In `src/transitsieve/phase3/withheld.py`, `outcome` (lines 62–65) reaches the "plausible neighbouring source" branch only if two conditions hold:

- `centroid_sigma` is present;
- it meets the shift threshold.

Once the coverage, sensitivity and dip-detection checks pass, `centroid_sigma=None` therefore returns "reproduced on target". This is an outcome label. It is not a measured confirmation of where the source lies.

### 4. Classify too few usable points in the Gaia fit windows as "fit singular"

**ASSENT; retain.**

`refine` in `src/transitsieve/phase3/gaia.py` stops before the fit when fewer than 10 points pass the fit-window and validity cuts:

> `src/transitsieve/phase3/gaia.py`: return out | {"singular": True, "why": "too few points near the transits"}

That is line 58. The label comes from `gate` (line 93), which maps any fit with `singular` set to the reported outcome:

> `src/transitsieve/phase3/gaia.py`: if fit.get("singular"):

> `src/transitsieve/phase3/gaia.py`: return {"outcome": "fit singular"}

Those are lines 94 and 95. The label is one of the three in `OUTCOMES` (line 33). The module docstring (line 19) states the same mapping: "a singular fit as \"fit singular\"".

F3 did not trace the call site that passes `refine`'s result to `gate`. A search of `src/transitsieve/*.py` finds no other emitter of "fit singular". The mapping therefore rests on `gate` together with the docstring at line 19. This statement needs no change.

## Non-blocking findings

_section s6, revision 3, agent-0_

### Carried-forward non-blocking findings

All non-blocking findings from earlier review runs stay as recorded there and are not repeated here:

- **Run 1, table A:** `reviews/2026-12-21-phase3/run-1/table-A.md` (line 221, "Non-blocking findings"; no verified non-blocking findings recorded at `36dc9a2940ba`).
- **Run 1, table B:** `reviews/2026-12-21-phase3/run-1/table-B.md` (line 511, "Non-blocking findings").
- **F1:** `reviews/2026-12-21-phase3/f1/result.md` (line 459, "Non-blocking findings").
- **F2:** `reviews/2026-12-21-phase3/f2/result.md` (line 491, "Non-blocking findings").

### New non-blocking findings (F3)

- **F3-N1 — Stale group-4 Verdict entry in F2 (`reviews/2026-12-21-phase3/f2/result.md`, lines 516 and 524):** The Verdict table (line 516) and Required changes list (line 524) still mark group 4 as `REQUIRED CHANGES` (stating that it is unverified in F2's "The batches and the arms" section), even though F2's own section "The batches and the arms" (line 277) had already concluded `ASSENT for group 4, tess-0 and tess-4, under serial execution within each method`. This is a documentation discrepancy in the F2 record, not a code defect. No edit to `reviews/2026-12-21-phase3/f2/result.md` is needed; [Group 4](#group-4) supersedes it.

### Open decisions

- **Recorded diff for `4c50eb3dd74d..70f311a6005f`** ([Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2)): The single-commit snapshot at `70f311a6005f` cannot compute `git diff`, and `reviews/2026-12-21-phase3/notes.md` does not record a complete changed-path list since `4c50eb3dd74d`.
  - *Recommendation:* Before signing `preregistrations/phase3/2026-12-20.md`, run `git diff --name-status 4c50eb3dd74d..70f311a6005f` and `git diff 4c50eb3dd74d..70f311a6005f -- preregistrations/phase3/2026-12-20.md` in a clone with both commits and append the output to `reviews/2026-12-21-phase3/notes.md` under an F3 entry. Carry F1 and F2 forward only if the changed paths are limited to `preregistrations/phase3/2026-12-20.md` and `reviews/`, and the draft diff shows only the arm B serial-execution edit.
- **Owner-reported catalogue pool counts (118 confirmed, 168 PC, 542 EB)** ([Group 8: the four numbers](#group-8-the-four-numbers)): Distinct from the script-recomputed stratum allocations (97, 97, 195 via `script:s5b534cb7`), the pool counts in `preregistrations/phase3/2026-12-20.md` rest on the owner's statement in commit `4f3a104` and are not checked against the public catalogues. Whether `draw` avoids a shortfall in `confirmed` and `toi` (`take_all_if_short = ["confirmed", "toi"]` in `config/sample-tess-eval.toml`) depends on those counts holding.
  - *Recommendation:* Sign the preregistration as written and confirm the counts after the draw from the shortfall report written by `draw`.
- **Closure of the eight F2 open checks** ([Group 8: the four numbers](#group-8-the-four-numbers) and [The new draft statements](#the-new-draft-statements)): All eight checks left open by F2 are verified at `70f311a6005f` with no code or wording defect; each is recommended for retention as written:
  1. Clip window of 25 cadences (`src/transitsieve/analysis/prep.py`, line 34; `src/transitsieve/analysis/run.py`, line 88) — *Recommendation:* Retain.
  2. Python 3.13 (`pyproject.toml`, line 8) — *Recommendation:* Retain.
  3. 2,000 simulations and seed 20261220 (`scripts/power_phase3.py`, lines 109–110) — *Recommendation:* Retain.
  4. Stratum allocations 97 confirmed, 97 PC, 195 EB (`src/transitsieve/archive/tess_field.py`, line 104; `config/sample-tess-eval.toml`; `script:s5b534cb7`) — *Recommendation:* Retain (separate from the owner-reported pool counts above).
  5. Order with `--preregistration` (`src/transitsieve/cli.py`, line 318; `src/transitsieve/archive/tess_field.py`, `preregistered`, line 181) — *Recommendation:* Retain.
  6. Full search without `--traces` (`src/transitsieve/cli.py`, line 335) — *Recommendation:* Retain.
  7. Dip without measurable centroid as "reproduced on target" (`src/transitsieve/phase3/withheld.py`, `outcome`, lines 62–65) — *Recommendation:* Retain.
  8. Too few points in Gaia fit windows as "fit singular" (`src/transitsieve/phase3/gaia.py`, `refine`, lines 57–58) — *Recommendation:* Retain.

## Verdict

_section s7, revision 2, agent-2_

**REQUIRED CHANGES** for `preregistrations/phase3/2026-12-20.md` and the methods tess-0 and tess-4 at `70f311a6005f`.

The draft may not yet be signed with `70f311a6005f` filled in, and the evaluation field may not yet be drawn.

### Why not ASSENT

The verdict rests on F1's results (groups 1, 2, 7) and F2's results (groups 3, 4, 5, 6). Both were established at `4c50eb3dd74d`. They carry to `70f311a6005f` only if the changes between the two commits touch nothing but the draft and `reviews/`.

F3 could not show that. The source it read is a single snapshot without history. No review record holds a changed-path list for `4c50eb3dd74d..70f311a6005f`. `reviews/2026-12-21-phase3/f1/result.md` "Digests" covers only three configurations and two evaluator trees. See [Code unchanged since F1 and F2](#code-unchanged-since-f1-and-f2).

The group 4 assent in [Group 4](#group-4) carries the same dependency. An overall ASSENT would therefore assume what criterion 5 requires F3 to show.

Everything else F3 checked passes at the pin:

- the serial-execution wording in "The arms" (lines 145–147);
- the four numbers in [Group 8: the four numbers](#group-8-the-four-numbers), with 97/97/195 by script:s5b534cb7;
- the four statements in [The new draft statements](#the-new-draft-statements).

No change to code, configuration or draft wording is required.

### Required change

1. **File:** `reviews/2026-12-21-phase3/notes.md`, a new F3 entry.

   **Change:** Record the output of `git diff --name-status 4c50eb3dd74d..70f311a6005f` and of `git diff 4c50eb3dd74d..70f311a6005f -- preregistrations/phase3/2026-12-20.md`, run on a clone that holds both commits.

   **Reason:** Without this record, F1's and F2's results are not shown to hold at the pin. That is item 1 of the brief and criterion 5.

   **Pass condition:** Both of the following must hold.
   - The first output lists only `preregistrations/phase3/2026-12-20.md` and paths under `reviews/`. It must list nothing under `src/transitsieve`, `config/`, `uv.lock`, `pyproject.toml`, `scripts/build-cuda.sh` or `scripts/power_phase3.py`.
   - The second output shows only the arm B serial-execution edit (F2, N-B1).

   **If the condition fails:** Any other path in the output reopens the group whose files it touches. That group must then be reviewed before signing.

### After the change

Once the record is attached and meets the pass condition, a reviewer confirms it against this document. That reviewer issues ASSENT naming `70f311a6005f` without re-reviewing anything else.

The open decisions and non-blocking findings in [Non-blocking findings](#non-blocking-findings) do not block, and that includes the stale group 4 line in F2's Verdict. The non-blocking findings of run 1, F1 and F2 stay as listed there.
