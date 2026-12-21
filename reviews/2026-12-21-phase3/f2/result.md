# Follow-up F2, table B, version 17 (run `rmxwtl53b6629caaf`, task `review-phase3-f2`, at `4c50eb3dd74d`)

As FORUM returned it (`forum_result`); written by the room's models.

## Scope and commit

_section s1, revision 2, agent-1_

F2 uses `4c50eb3dd74d` as the working review pin, subject to confirmation against `reviews/2026-12-21-phase3/brief.md` before voting. For `tess-0` and `tess-4`, F2 reviews the changes since run 1 and closes only the open checks in groups 3, 4, 5, 6, and 8. Groups 1, 2, and 7 belong to F1.

Use `reviews/2026-12-21-phase3/run-1/table-A.md`, open checks 1–2, to scope the review of the withheld-file boundary and preregistration enforcement. Cite the settled checks in “The evaluation field and injections” and “The withheld-sector test and the Gaia gate” in `reviews/2026-12-21-phase3/run-1/table-B.md` rather than repeating them. Each new code finding must cite a file and line or function inspected at the confirmed pin.

This is a pre-draw review: do not draw the evaluation field or access its labels.

## The change since run 1

_section s2, revision 3, agent-2_

Run 1 left two open checks in table A (`reviews/2026-12-21-phase3/run-1/table-A.md`, open checks 1–2). This section traces both through the code at `4c50eb3dd74d`. It then checks the draft's four revised statements in `preregistrations/phase3/2026-12-20.md` against that code. The brief's short paths resolve under `src/transitsieve/`, which is where the code sits at the pin.

### Open check 2: the evaluation field is refused without the preregistration

**The CLI passes the argument through.** The `fetch tess-field` stage hands `--preregistration` to `cmd_field`:

> `src/transitsieve/cli.py`: return tess_field.cmd_field(a.cache, a.config, a.max_gb, a.draw_only, a.preregistration)

The parser declares the argument with default `None`, so it stays `None` when the flag is absent:

> `src/transitsieve/cli.py`: p.add_argument("--preregistration", type=Path, default=None,

On the phase 3 subcommands, `src/transitsieve/cli.py` lines 164–165 also refuse `eval-draw` and `eval-replace` without `--preregistration`.

**The guard runs before any draw or fetch.** `src/transitsieve/archive/tess_field.py` `cmd_field` (line 199) runs these steps in order:

1. It reads and parses the config bytes.
2. It computes `config_sha = hashlib.sha256(raw).hexdigest()` over the same bytes.
3. It opens the stores:

   > `src/transitsieve/archive/tess_field.py`: store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")

4. It runs the guard:

   > `src/transitsieve/archive/tess_field.py`: preregistered(store, cfg, config_sha, preregistration)

The guard therefore precedes the `Sample` lookup, `client()`, the sector-script fetch, the TIC chunks and the draw. It also runs whether or not `--draw-only` is given. No network call, no record and no light-curve file precedes the refusal.

**The no-write claim is narrowed.** Opening the stores is not free of side effects. `RecordStore.__init__` creates its directory:

> `src/transitsieve/records/store.py`:         self.root.mkdir(parents=True, exist_ok=True)

So a refused run can leave an empty `records/` directory in the cache. `SealedLedger.__init__` (`src/transitsieve/records/sealed.py`, line 18) was not read at the pin, so this section does not claim what it does on construction. The constructor shown above writes no record and opens no type file. `_file` opens a type file lazily, only when a type is first used. This side effect is harmless.

**What `preregistered` checks.** The function sits at `src/transitsieve/archive/tess_field.py` lines 181–196 and checks four things in turn:

1. **It applies only to an evaluation field.** It returns at once unless `cfg.get("withhold_last")` is set, so development samples are exempt.
2. **The file must be named.** A missing `--preregistration` raises `SystemExit`.
3. **The record must exist.** `store.get("Preregistration", "phase3")` must be present, otherwise the run fails with "not recorded".
4. **The file must match the record and name this configuration.**
   - The record's `sha256` must equal the SHA-256 of the named file's bytes, otherwise the run fails with "not the recorded preregistration".
   - The configuration's SHA-256 must occur in the file's text:

   > `src/transitsieve/archive/tess_field.py`: if config_sha not in raw.decode():

This meets table A open check 2 as the brief states it.

**Test coverage is separate from call order.** `tests/test_tess_field.py` `test_the_evaluation_field_is_drawn_only_after_the_preregistration_pins_its_configuration` (lines 97–118) exercises six cases:

- no file;
- no record;
- a wrong record digest;
- the accepting case;
- a configuration SHA-256 the file does not name;
- the development exemption.

The test calls `preregistered` directly, not `cmd_field`. The test therefore establishes the guard's branches. The guard's position before the draw is established only by reading `cmd_field` above.

### Open check 1: withheld files never reach the searched files

`src/transitsieve/analysis/read.py` `files_of` (line 56) selects TESS files by the prefix `tess/lc/<tic>/`:

> `src/transitsieve/analysis/read.py`: prefix = {"dr25": f"lc/{kic}/", "tess": f"tess/lc/{kic}/", "inj": f"tess/inj/{kic}/"}.get(variant, f"{variant}/{kic}/")

The prefix ends in a slash. A key under `tess/withheld/<tic>/` therefore cannot match it, and TIC `7` does not pick up TIC `70`.

`tests/test_tess_field.py` `test_a_withheld_sector_never_reaches_the_searched_files` (lines 121–130) stores one `tess/lc/7/` item and one `tess/withheld/7/` item. It asserts that only the first is returned.

That withheld files are actually written under `tess/withheld/` is the producer side, in `src/transitsieve/phase3/withheld.py`. It is traced in [The withheld test and the Gaia gate](#the-withheld-test-and-the-gaia-gate).

### The draft's four revised statements against the code

**1. The order with `--preregistration`.** The draft states:

> `preregistrations/phase3/2026-12-20.md`: (`fetch tess-field --config config/sample-tess-eval.toml --preregistration <this file>`, which refuses the

> `preregistrations/phase3/2026-12-20.md`: evaluation field unless `Preregistration phase3` holds this file's SHA-256 and this file names the configuration's

This matches `preregistered` condition by condition:

- The record holds the file's digest (check 4, first bullet).
- The file names the configuration's SHA-256 (check 4, second bullet).
- The check runs before the draw and fetch (`cmd_field`, above).

The draft's signature section adds that the file's "SHA-256 goes into the `Preregistration phase3` record and is passed as `--preregistration`" (line 227–228). That is the record and argument the guard reads. **Agrees.**

**2. The full search without `--traces`.** The draft states:

> `preregistrations/phase3/2026-12-20.md`: SHA-256), injected, analysed with each frozen method by the full search (curves and controls; no sieve-trace replay, `analyse` without `--traces`), its dossiers rendered and

`--traces` is opt-in:

> `src/transitsieve/cli.py`: an.add_argument("--traces", action="store_true", help="save or replay compact sieve traces across thresholds")

The flag defaults to false and is passed through unchanged:

> `src/transitsieve/cli.py`:                            sample_key=a.sample, backend=a.backend, traces=a.traces)

A command run as the draft prescribes therefore passes `traces=False`. `cmd_analyse` in `src/transitsieve/analysis/run.py` was not read at the pin. This section therefore does not claim what `traces=False` does inside it, beyond the help text's "save or replay".

Nothing in the code refuses `--traces` (or `--replay`, also passed at `src/transitsieve/cli.py` line 68) on an evaluation sample. The statement is an operating instruction, not an enforced rule. **Agrees as an instruction.** The missing guard is listed below as non-blocking N-C2.

**3. N-W1, "reproduced on target".** The draft states:

> `preregistrations/phase3/2026-12-20.md`: - **reproduced on target:** a dip at 3 sigma or more without such a shift, including a dip whose centroid shift cannot

The code is `src/transitsieve/phase3/withheld.py` `outcome`:

> `src/transitsieve/phase3/withheld.py`:     if depth_ppm is not None and depth_ppm / depth_err_ppm >= DETECT_SIGMA:

> `src/transitsieve/phase3/withheld.py`:         if centroid_sigma is not None and centroid_sigma >= CENTROID_SIGMA:

> `src/transitsieve/phase3/withheld.py`:             return "plausible neighbouring source"

> `src/transitsieve/phase3/withheld.py`:         return "reproduced on target"

A detected dip with `centroid_sigma` of `None` falls through to "reproduced on target". `CENTROID_SIGMA = 3.0` (line 44) matches the draft's 3 sigma shift. **Agrees on the outcome.**

The draft also says "the number of these is reported beside the outcome" (line 196). Line 95 carries `centroid_sigma` into the row. It was not verified at the pin that `run` counts the unmeasurable-centroid cases in `WithheldResult`. See the open decision below.

**4. N-W3, "fit singular".** The draft states:

> `preregistrations/phase3/2026-12-20.md`: has fewer than 10 points within the fitting windows is "fit singular" (the reason is recorded per row and reported). Candidates that pass go on to Phase 4.

The code is `src/transitsieve/phase3/gaia.py`:

> `src/transitsieve/phase3/gaia.py`:     if ok.sum() < 10:

> `src/transitsieve/phase3/gaia.py`:         return out | {"singular": True, "why": "too few points near the transits"}

The window is `np.abs(...) < WINDOW * duration` (line 52). `gate` maps `singular` to "fit singular", as [The withheld test and the Gaia gate](#the-withheld-test-and-the-gaia-gate) quotes. The reason is carried in `why`. **Agrees.** Run 1 checked the draft's "within 1.5 durations" against `WINDOW` (`reviews/2026-12-21-phase3/run-1/table-B.md`, "The withheld-sector test and the Gaia gate"); that check is cited, not repeated.

### Findings

- **Blocking: none** for the change since run 1.
- **Non-blocking N-C1:** `preregistered` accepts the configuration's SHA-256 anywhere in the file text (`src/transitsieve/archive/tess_field.py`, line 195), for example in a line marked as superseded.
  - *Recommendation:* accept as is. The record digest fixes the whole file, so a reviewer of the preregistration sees every SHA-256 it contains.
- **Non-blocking N-C2:** the code does not prevent `analyse --traces` or `--replay` on the evaluation field (`src/transitsieve/cli.py` `_analyse`, lines 61–69). The draft's "without `--traces`" rests on the operator.
  - *Recommendation:* accept for freeze, since the draft fixes the command. Optionally refuse `traces`/`replay` in `_analyse` when the sample's config sets `withhold_last`.

### Open decision

- **The unmeasurable-centroid count (draft line 196).** It is not yet verified that `src/transitsieve/phase3/withheld.py` `run` reports the count of reproduced-on-target rows without a measurable centroid.
  - *Recommendation:* M2 reads `run` up to the `WithheldResult` payload (around line 178) while closing group 6. If the count is absent, list it as a required change to `src/transitsieve/phase3/withheld.py`, because the draft promises the count.
  - The outcome rule itself agrees either way.

## The evaluation field

_section s3, revision 4, agent-2_

Run 1 (`reviews/2026-12-21-phase3/run-1/table-B.md`, "The evaluation field and injections") already verified several items:

- `withhold_last`;
- sector capping (`capped_sectors`);
- that withheld sectors and reserve stars are not fetched;
- the four-searched-sector `scr` filter;
- the `exclude` list;
- the absence of a magnitude limit;
- the `inj` host requirements (`host_ok`);
- sealed-ledger routing.

These are cited here, not repeated. Run 1 did not read `src/transitsieve/archive/tess.py`. The checks below close that boundary and the `draw` mechanics at `4c50eb3dd74d`.

### Catalogue exclusions at the `pools` boundary

**`known_hosts`** (`src/transitsieve/archive/tess.py`, lines 237–244) returns the union of two sets:

- every TIC in the cached TOI table, for all TFOPWG dispositions, false positives included;
- every host TIC in the cached confirmed-planets table.

It reads both CSV files from the catalogs directory of the runtime cache.

**`excluded_hosts`** (`src/transitsieve/archive/tess.py`, lines 382–396) starts from `known_hosts(cache)` (line 389) and adds two more sets:

- every TIC in the Prsa et al. (2022) TESS EB catalogue. This comes via `catalog_files(cfg)[-1]` (`catalogs/tess-ebs-prsa2022.tsv`, lines 330–335 and 391).
- every TIC with an ExoMiner++ TCE at or above `score_min`, across both ExoMiner++ files. The threshold is `0.5` (`config/tess-catalogs.toml`, line 10). The two files are `labeled` and `unk` (`config/tess-catalogs.toml`, lines 12–24; `src/transitsieve/archive/tess.py`, lines 392–395).

**`pools`** (`src/transitsieve/archive/tess_field.py`, lines 82–101) is called from `cmd_field` (lines 246–253). It applies these sets at the stratum boundary:

> `src/transitsieve/archive/tess_field.py`:         "eb": sorted(stars & (eb - known)),

> `src/transitsieve/archive/tess_field.py`:     free = stars - excluded

What this gives each pool:

- **`eb`** holds only TESS EB stars that are not in `known_hosts`. Such a star has no TOI of any disposition and no confirmed planet. This matches the brief's "EBs without a TOI".
- **`inj`, `scr`, `inv` and `field`** are all subsets of `free` (lines 95–98). None of them can contain a TOI, a confirmed-planet host, a catalogued EB or an ExoMiner++ candidate (`score >= 0.5`). This matches "free stars without any catalogue host".

### Parity with the development field (plan P3.7)

The claim is narrowed to what was compared. The following configs all name the same catalogue configuration, and so the same `known_hosts`/`excluded_hosts` sets:

- `config/sample-tess-eval.toml`
- `config/sample-tess-dev-pilot.toml`
- `config/sample-tess-dev-threshold.toml`

All three have `kind = "tess-field"` and `catalogs = "config/tess-catalogs.toml"`. They also run the same `cmd_field` → `pools` → `draw` code path. The exclusion rules at the `pools` boundary are therefore identical on the evaluation and development fields.

One input was verified to differ: `withhold_last = true` in `config/sample-tess-eval.toml` (line 14). It passes `withheld = 1` into `pools` (`cmd_field`, line 253). With that value, `scr` still requires four *searched* sectors (`len(sectors[t]) - withheld >= 4`, line 96).

Other configuration inputs that reach `pools` or `draw` were not compared line by line across the three configs. These include the sector selection, the `exclude` list, the stratum fractions and `stars`. This review therefore does not claim they are equal. Such differences would change which stars are drawn or how many, not which catalogue hosts are excluded, and the brief's P3.7 question concerns only the latter.

### `draw`: star-whole strata, reserve, and `take_all_if_short`

In `src/transitsieve/archive/tess_field.py`, `draw` (lines 110–139) enforces all three properties.

**Star-whole strata.** No star can enter more than one stratum:

1. `taken` starts as `set(exclude)` (line 115).
2. `draw` iterates over `STRATA = ("confirmed", "toi", "eb", "inj", "scr", "inv", "field")` (line 42).
3. Each stratum filters `pool = [t for t in p.members[s] if t not in taken]` (line 119).
4. It samples without replacement (`rng.choice(len(pool), size=k, replace=False)`, line 127) from `stream(master, f"{name}/draw/{s}")` (line 126).
5. It adds each selected TIC to `taken` (line 129), as a single `Star` with one task (`Star.task`, lines 55–57).

**`take_all_if_short`.**

- `short_ok = set(cfg.get("take_all_if_short", []))` (line 114). It is `["confirmed", "toi"]` in `config/sample-tess-eval.toml`, line 16.
- When `len(pool) < k`, any stratum outside `short_ok` raises `ValueError` and aborts the draw (lines 121–123).
- A stratum in `short_ok` records `short[s] = k - len(pool)` and takes its whole eligible pool (`k = len(pool)`, lines 124–125). The shortfall is not redistributed to other strata.

**Reserve.** The reserve is star-whole and stratified:

1. `stratum_sizes` (lines 104–107) checks that the seven stratum fractions plus `reserve` sum to `1` within `1e-9`.
2. It allocates all `stars = 1750` across the seven strata via `largest_remainder` (`src/transitsieve/archive/phase1.py`, lines 55–59, which normalizes by `w.sum()`).
3. Inside each stratum independently (`draw`, lines 134–138), the drawn stars are permuted by `stream(master, f"{name}/split/{s}")`.
4. The first `int(round(len(members) * reserve))` are assigned `"reserve"`. Here `reserve = 0.10` (`config/sample-tess-eval.toml`, line 27).
5. The remainder go to `split` (`sealed = 1.0`, line 30) via `largest_remainder`.

No defect was found in group 3 for `tess-0` or `tess-4`.

## The batches and the arms

_section s4, revision 4, agent-1_

### Batch draw and replacement

At `4c50eb3dd74d`, `src/transitsieve/phase3/eval_batches.py` (`run`, `_preregistered`) checks that the supplied preregistration file matches the recorded `Preregistration phase3` digest, then refuses a second draw if `Phase3EvalDraw phase3/<method>` already exists. Both checks precede the read of sealed split membership and the draw. The eight batch names are method-specific. The sealed `Phase3EvalBatch` records hold the star IDs; the public `Phase3EvalDraw` record holds counts and draw metadata, not IDs (`run`, lines 64–88).

The bounds imported by `src/transitsieve/phase3/eval_batches.py` (`_draw`) are 140 and 198 (`src/transitsieve/phase3/dev_batches.py`, `MIN_SIGNALS, MAX_SIGNALS`). The shared draw permutes the stars once and adds each star’s entire signal count to the current batch. It closes the batch at 140 or more, raises if the stars run out first, and leaves unused stars in the spare (`src/transitsieve/phase2/draw.py`, `draw`, lines 39–59). The Phase 3 wrapper raises if any named batch exceeds 198, before `run` writes either ledger.

**The 198 rejection cannot occur for the prescribed evaluation draw.** The subtotal before the closing star is at most 139. The field draw assigns one task per star (`src/transitsieve/archive/tess_field.py`, `Star.task`, lines 55–57); `tasks_of` uses the listed tasks and can skip an `inj` task if its `InjectItem` is absent, but does not add another task (`src/transitsieve/analysis/run.py`, lines 199–223). `_counts` passes the tasks to `counts_of`, which sums the lengths of the signal lists for the eligible `(star, variant)` pairs (`src/transitsieve/phase3/eval_batches.py`, `_counts`; `src/transitsieve/phase3/dev_batches.py`, `counts_of`). The one-task rule is what turns a per-curve bound into a per-star bound. The evaluation draw counts tess-0 signals; tess-0 allows at most 10 search passes (`config/method-tess-0.toml`, `[search]`; `src/transitsieve/analysis/search.py`, line 160). A pass can add at most one candidate, and repeats do not add candidates; the loop also stops at `k_max = 5`. Even using the looser 10-pass bound gives at most **139 + 10 = 149 signals**, below 198. This bound applies to the tess-4 batches as well because the draw uses tess-0 counts (`src/transitsieve/phase3/eval_batches.py`, `_counts`); it is not a bound on a subsequent tess-4 ranking’s size.

`src/transitsieve/phase3/eval_batches.py` (`run_replacement`, lines 102–122) repeats the preregistration check, refuses an already recorded replacement under `phase3/<method>-r1`, and uses the same bounded draw for one named batch. It draws from the reserve split, not from the unused sealed stars, using `phase3/eval-spare/<method>`. Star IDs again go to the sealed ledger; the public record contains the method, stream, and counts.

### Arm B run file and budget

`src/transitsieve/arms/b.py` (`RunConfig.load`) requires `--batch` exactly when the run file contains `{batch}`. Before substitution it checks that the supplied name is recognized as a Phase 2 or Phase 3 batch. After parsing the substituted file it rejects a recognized Phase 3 batch belonging to another method. The pinned run files set `cap_usd = 4.0` (`config/arm-b-t3eval-tess-0.toml`, line 20; `config/arm-b-t3eval-tess-4.toml`, line 21).

**Before the first paid model call.** `ArmB.__init__` passes the configured cap to `Ledger`. In `ArmB.run`, an evaluation batch with no saved ranking must pass `phase3.admit` before planning and before any group or merge call. The amount submitted for admission is `max(0, cap_usd - ledger.spent)` (`src/transitsieve/arms/b.py`, `ArmB.__init__`, `ArmB.run`). In `src/transitsieve/phase3/budget.py`, `method_of` recognizes the method’s `e1`–`e8` and `r1`; `spent` finds the corresponding `ArmBPlan` runs and sums their booked `ArmBCall` amounts. `admit` refuses subscription access or a method total plus the run’s remaining allowance above USD 40, writing `Phase3BudgetStop` before raising. Otherwise it writes `Phase3BudgetCheck` and returns. The replacement therefore uses the same method budget as the eight original batches.

Passing the method check does not authorize an individual call. For a fresh call ID, `ArmB._ask` invokes `Ledger.admit` before `model.send`; the ledger raises `CapReached` if booked spend plus the next call’s estimated worst-case cost exceeds USD 4. The estimate uses the input-token bound, the configured output-token limit and the run’s price (`src/transitsieve/arms/b.py`, `ArmB._ask`; `src/transitsieve/arms/ledger.py`, `tokens_in_bound`, `Ledger.worst`, `Ledger.admit`). Only then can `ForumModel.send` reach `forum_model_call`, with the same call ID and output-token limit (`src/transitsieve/arms/forum_model.py`, `ForumModel.send`, lines 102–134).

**On resume.** `Ledger.__init__` reloads the run’s booked calls; `ArmB.__init__` reuses the price from the saved plan. While the ranking is absent, `ArmB.run` repeats the method check: prior bookings are already in the method total, and the resumed run adds only its remaining allowance. Existing group and merge records skip their calls. For missing work, `_ask` distinguishes a fresh attempt ID, which must pass the per-call check against reloaded spend, from an already booked ID, which reuses its recorded `worst_usd`. The latter is sent with the same ID through FORUM’s same-ID replay path, and `Ledger.book` returns the existing booking rather than charging the ledger twice. A sent failure without a reply is booked at the estimated worst case; an unusable answer is marked so a subsequent attempt gets a fresh ID (`src/transitsieve/arms/b.py`, `ArmB.__init__`, `ArmB.run`, `ArmB._ask`; `src/transitsieve/arms/ledger.py`, `Ledger.__init__`, `Ledger.held`, `Ledger.spoilt`, `Ledger.book`; `src/transitsieve/arms/forum_model.py`, `ForumModel.send`).

### Operational recommendation

Run Arm B evaluations serially within each method. `src/transitsieve/phase3/budget.py` (`spent`, `admit`) checks booked calls plus the current run’s allowance; it does not reserve the allowances of other in-flight runs. This is a scope limit of the USD 40 check, not a defect in the prescribed serial execution. If concurrent runs are to be supported, require atomic method-level reservation before relying on that ceiling.

**Verdict input: ASSENT for group 4, `tess-0` and `tess-4`, under serial execution within each method.**

## The decision

_section s5, revision 2, agent-2_

### Sources read at `4c50eb3dd74d`

- `src/transitsieve/phase3/decide.py`, whole file: `injection_gate` (line 41), `outcome` (line 47) and `run` (line 51).
- `src/transitsieve/phase2/decide.py`, whole file: `mcnemar_p` (line 27), `permutation_p` (line 35) and `decide` (line 42).
- `scripts/power_phase3.py`, whole file.
- `preregistrations/phase3/2026-12-20.md`, lines 148–207, which cover "Reference positives, the measure and the decision" and "Power analysis".
- A search for tests, giving `tests/test_phase3_decide.py` lines 4 and 8. I did not read the rest of that file.

Run 1's description of what `run` counts is cited, not repeated (`reviews/2026-12-21-phase3/run-1/table-A.md`, "What counts"). Its reuse of Phase 2's `decide` is cited from `reviews/2026-12-21-phase3/run-1/table-B.md`, "Reuse of Phase 2's decision". This section closes the three checks the brief leaves open:

- the order of the opening against the label reads;
- the mapping of the gates;
- whether the test matches the power script.

### Where the reference positives come from

`run` takes the positives only from the sealed ledger, and only after the opening is written:

- **Stratum source.** The strata come from `SampleLabel` records of `SAMPLE` (imported from `src/transitsieve/phase3/eval_batches.py`). The stratum of a catalogue match is taken from that record, not from the row's own payload.
- **Row filter.** The evaluation rows are `EvaluationRow` records whose eight-part key has all of the following: `tess`, the method, the sample name and `--evaluator`. Rows without a signal are skipped.
- **Positive definition.** A signal is a positive only on a strict match:
  > `src/transitsieve/phase3/decide.py`: if p.get("kind") == "injected" and p.get("variant") == "inj":
  > `src/transitsieve/phase3/decide.py`: elif p.get("kind") == "catalogue" and strata.get(int(p["tic"])) == "confirmed":

  This is the draft's definition (`preregistrations/phase3/2026-12-20.md`, line 150 onward): a strict match of an injected train, or of a catalogue train on a confirmed-stratum star. The injection positives are the `inj` subset.
- **Batch membership.** A batch's positives are the signals of arm A's ranking whose pseudonym resolves to a positive. The pseudonym is resolved through `Pseudonym` records under the prefix `<batch>/`, and the payload's `kic` field carries the TIC. Phase 2's `decide` then refuses any positive that is not in the batch:
  > `src/transitsieve/phase2/decide.py`: if not pos <= set(ch):
- **Unclassified signals.** These are `tess`-variant signals of `field`-stratum stars that are taken by no strict or alias match. They are counted only and never enter `pos`. This agrees with the draft ("reported beside it").

### The opening binds the sixteen rankings before the first label read

The order inside `run`:

1. **Rankings are loaded first.** The eight batch names come from `names(method)`. Where `--replaced` names an evaluation batch, that batch is swapped for `replacement(method)`; any other name is refused. For each batch `run` loads the `Ranking` records `A/…` and `B/…`. A missing ranking raises `PermissionError`, and two rankings of the same batch with different signals raise `ValueError`.
2. **Digests are computed over all sixteen orders.** The digest key is `f"{arm}/{b}"`, so the batch names, including a replacement, are part of the bound content:
   > `src/transitsieve/phase3/decide.py`: digests = {f"{arm}/{b}": hashlib.sha256(json.dumps(o).encode()).hexdigest()
3. **The opening is written once.** `sealed.get("Phase3ArmOpening", method)` is checked first. If no opening exists, `sealed.put` writes the rankings, the evaluator, the template and the batches. If one exists, a different ranking set or a different evaluator is refused:
   > `src/transitsieve/phase3/decide.py`: raise PermissionError("the labels were opened for other rankings or another evaluator")
4. **The labels are read only after that.** The first label access is `sealed.records("SampleLabel")`, after the comment `# the labels`. It is followed by `EvaluationRow` and `Pseudonym`. Nothing in steps 1–3 reads a label, a pseudonym or an evaluation row.

The draft's requirement holds in the code: the decision "records the opening of the sixteen rankings before it reads a label".

### Gates 1–5 and the minimum gain against the code

`run` calls Phase 2's function with B as the challenger and A as the incumbent:
> `src/transitsieve/phase3/decide.py`: pooled = decide(orders_b, orders_a, pos, top=TOP, min_gain=MIN_GAIN, max_batch_loss=MAX_BATCH_LOSS)

| Draft gate (`preregistrations/phase3/2026-12-20.md`) | Code | Agrees |
|---|---|---|
| 1. Exact one-sided McNemar on pooled discordant positives, p < 0.05 | `mcnemar_p(b, c)`: P(X ≥ b), X ~ Bin(b+c, ½), with 1.0 when b+c = 0; gate `p_mc < alpha`, alpha 0.05 by default | yes |
| 2. Exact 2⁸ batch-swap test, p < 0.05 | `permutation_p(d)`: share of the 2^n sign flips with sum ≥ the observed sum; eight batches give 2⁸ | yes |
| 3. Net gain ≥ 16 | `MIN_GAIN = 16`, passed explicitly (Phase 2's default of 8 is overridden); gate `sum(d) >= min_gain` | yes |
| 4. No batch with B 3 or more reference positives below A | `MAX_BATCH_LOSS = 3`; gate `min(d) > -max_batch_loss` | yes |
| 5. No batch with B 3 or more injection positives below A | `injection_gate`: `d` over the injection positives in the first 20, `min(d) > -MAX_BATCH_LOSS` | yes |
| Measure: yield at 20 | `TOP = 20` in both modules | yes |
| Adopt B only if all gates hold | `outcome`: `"adopt B" if pooled["passed"] and gate["passed"] else "keep A"` | yes |
| Injection-only test reported beside | `injection_only = decide(…, inj, …)`, stored in the result but not used by `outcome` | yes |

`run` uses the method only as a key prefix (`names(method)`, the ranking keys, the opening key), so the same gates apply unchanged to tess-0 and tess-4. The result is written as public aggregates (`store.put("Phase3Result", method, public)`). Per-batch counts are included, but no pseudonym is.

### The power script runs the same test

`scripts/power_phase3.py` simulates the same decision:

- **McNemar.** Its `mcnemar_p` is identical in formula to `src/transitsieve/phase2/decide.py` line 27.
- **Permutation test.** Its `permutation_p` uses a 256 × 8 sign matrix and `np.mean(SIGNS @ d >= d.sum())`. This is the same exact test as `product((1, -1), repeat=8)` with `>=`, because the matrix enumerates all 2⁸ sign assignments.
- **Pass condition.** The gates are joined as follows:
  > `scripts/power_phase3.py`: p_ok = mcnemar_p(b, c) < 0.05 and permutation_p(d) < 0.05 and d.min() > -3 and di.min() > -3

  together with `d.sum() >= m` for `m` in the default `[8, 16, 24, 32]`. This covers gates 1–5 and the 16 in the draft's table.
- **Injection-only arm.** `i_ok` omits the pooled per-batch gate, as `decide(…, inj, …)` does when it is run on the injection positives alone.
- **Batch size.** Batches have 140 signals (`--batch-signals` default), consistent with the draft's "eight batches of 140".
- **Positive definition.** It is the same strict definition, applied to the open development splits only.

### Findings

- **Blocking: none** for group 5.
- **Non-blocking N-D1 (no test of the opening).** No test names `Phase3ArmOpening`, according to a search of `tests/*.py`. `tests/test_phase3_decide.py` tests `injection_gate` and `outcome` (lines 4–8). The order "opening before label" and the refusal of a second run with other rankings or another evaluator therefore rest on the code of `run`, not on a test.
  - *Recommendation:* add a test in `tests/test_phase3_decide.py` that calls `run` on a fixture ledger twice. The second call should use one changed ranking and expect `PermissionError`.
- **Non-blocking N-D2 (re-run check omits template and batches).** The re-run check compares `rankings` and `evaluator`, but not `template` or `batches` (`run`, the `elif held.payload[...]` line).
  - This is harmless: a different template loads different `Ranking` keys, whose orders would have to be byte-identical to pass, and the batch names are already inside the digest keys.
  - *Recommendation:* accept as is, or add `template` to the comparison for clarity.
- **Non-blocking N-D3 (power script functions not held equal).** The power script carries its own copies of the two tests. Unlike Phase 2 ("`tests/test_phase2.py` holds them equal", `src/transitsieve/phase2/decide.py` docstring), nothing ties the copies in `scripts/power_phase3.py` to `src/transitsieve/phase2/decide.py`. The script also takes the confirmed stratum from the row's payload `stratum`, while `run` takes it from `SampleLabel`.
  - Both agree on the formulas checked above.
  - *Recommendation:* accept for freeze, since the script ran on the open development field only. List the difference in the result's report.

### Verdict input for group 5

For both tess-0 and tess-4, `src/transitsieve/phase3/decide.py` implements the draft's five gates, the minimum gain of 16 and the opening-before-label order. It is the test `scripts/power_phase3.py` simulated. **ASSENT** for group 5, tess-0 and tess-4. N-D1 to N-D3 go to [Non-blocking findings](#non-blocking-findings).

## The withheld test and the Gaia gate

_section s6, revision 2, agent-0_

Run 1 (`reviews/2026-12-21-phase3/run-1/table-B.md`, "The withheld-sector test and the Gaia gate") already verified the withheld-sector outcome rules, the injection positive control, shortlist construction, the trapezoid refinement in `src/transitsieve/phase3/gaia.py`, and notes N-W1 to N-W4. The checks below close the remaining open items at `4c50eb3dd74d` and complete the withheld-key boundary referenced in [The change since run 1](#the-change-since-run-1).

### Order of `WithheldOpening` and withheld-key isolation

In `src/transitsieve/phase3/withheld.py` `run`, the opening record is written or verified before any withheld sector is planned, fetched, or read:

1. `run` loads the method and reads every `Ranking` record (`f"{arm}/{name}/{b}/{template}"`) for arms `"A"` and `"B"` across all `batches`, raising `PermissionError` if any ranking is missing.
2. It hashes each ranking's `order` into `digests` and checks `sealed.get("WithheldOpening", key)` (`key = f"{sample_key}/{name}"`):

> `src/transitsieve/phase3/withheld.py`:     held = sealed.get("WithheldOpening", key)

> `src/transitsieve/phase3/withheld.py`:     if held is None:

> `src/transitsieve/phase3/withheld.py`:         sealed.put("WithheldOpening", key, {"method": sha, "template": template, "rankings": digests})

> `src/transitsieve/phase3/withheld.py`:     elif held.payload["rankings"] != digests:

> `src/transitsieve/phase3/withheld.py`:         raise PermissionError("the withheld sectors were opened for other rankings")

3. Only after this gate passes does `run` read the `Sample` record, resolve pseudonyms, open `client()`, fetch sector scripts, fetch withheld light curves (`f.fetch(...)`), or call `measure_withheld(...)`.

When `run` fetches a withheld sector, it constructs the `ManifestItem` key with `tess.key("withheld", ...)`:

> `src/transitsieve/phase3/withheld.py`:                     k = tess.key("withheld", tic, it.rel.rsplit("/", 1)[1])

Because `tess.key` (`src/transitsieve/archive/tess.py`, line 51) joins `NS = "tess"` with `"/"`, every withheld file is stored under `tess/withheld/<tic>/`. This confirms the producer side of open check 1: `files_of` (`src/transitsieve/analysis/read.py`, line 56, prefix `tess/lc/<tic>/`) cannot match any withheld file.

### Repeat-run behavior under `RecordStore.put`

`RecordStore.put` (`src/transitsieve/records/store.py`, line 146) is write-once per `(type_, key)`. Under `self._mutex` and an exclusive `fcntl.flock`, it catches up the append-only `.jsonl` file, compares `digest(payload)` against `f.digests.get(key)`, returns `"exists"` when the digest matches, and raises `DigestConflict` when the key already holds a different payload:

> `src/transitsieve/records/store.py`:             if held == sha:

> `src/transitsieve/records/store.py`:                 return "exists"

> `src/transitsieve/records/store.py`:             if held is not None:

> `src/transitsieve/records/store.py`:                 raise DigestConflict(f"{type_} {key!r} holds {held[:12]}…, not {sha[:12]}…")

`SealedLedger` (`src/transitsieve/records/sealed.py`) subclasses `RecordStore` without overriding `put`, so `WithheldOpening`, `WithheldRow`, and `WithheldResult` all inherit this behavior:

- **Identical rerun:** `WithheldOpening` already exists with matching `rankings`, so `run` proceeds past the check without writing it again; cached withheld files are reused (`r.state == "reused"`); `sealed.put("WithheldRow", ...)` and `store.put("WithheldResult", key, public)` both return `"exists"`.
- **Conflicting rerun:** If the rankings differ, `run` stops at `PermissionError("the withheld sectors were opened for other rankings")` before any withheld file is fetched or read. If the rankings match but any `WithheldRow` or `WithheldResult` payload differs (for example, from a changed method or withheld file), `RecordStore.put` raises `DigestConflict` and refuses to overwrite the existing record.

### Gaia gate cutoff at BTJD 866.0

In `src/transitsieve/phase3/gaia.py`, the constants are `T_GAIA = 866.0` (BTJD of 2017-04-22.5, midpoint of Gaia DR4's 2014-07-25 to 2020-01-20 span) and `TOLERANCE = 0.5`. `sigma_pred` propagates the fitted `(t0, period)` covariance to `n = np.round((t - fit["t0"]) / fit["period"])` cycles, and `gate` (line 93) applies the half-duration cutoff at `T_GAIA = 866.0`:

> `src/transitsieve/phase3/gaia.py`: def gate(fit: dict[str, Any], t_gaia: float = T_GAIA) -> dict[str, Any]:

> `src/transitsieve/phase3/gaia.py`:     if fit.get("singular"):

> `src/transitsieve/phase3/gaia.py`:         return {"outcome": "fit singular"}

> `src/transitsieve/phase3/gaia.py`:     s = sigma_pred(fit, t_gaia)

> `src/transitsieve/phase3/gaia.py`:     return {"outcome": "passes" if s <= TOLERANCE * fit["duration"] else OUTCOMES[1],

`run` calls `gate(fit)` with the default `t_gaia = T_GAIA` (`866.0`), so a non-singular fit passes if and only if `sigma_pred <= 0.5 * D` (where `fit["duration"]` is the fitted duration `D` from `refine`), and otherwise receives `"ephemeris too uncertain at Gaia epoch"` (`OUTCOMES[1]`).

No blocking defect was found in group 6 for `tess-0` or `tess-4`.

## The preregistration

_section s7, revision 3, agent-1_

### File identities

The draft at `preregistrations/phase3/2026-12-20.md` was read at the pin. The sandbox recomputation (script:s9658ce88) matches all current-file SHA-256 values printed in the draft, comparing both displayed ends where the draft abbreviates the hash.

| Pinned source | Recomputed value | Comparison with the draft |
|---|---|---|
| `config/method-tess-0.toml` | `69ab6b5ed61e6c297146ac8407af4400fef8c78b5c86eab3f3a6265d9c3aaf59` | Full match |
| `config/method-tess-4.toml` | `beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6` | Full match |
| `config/sample-tess-eval.toml` | `e95b0eb9a52695c1e114d5e157afbdfc17e695770e1c772f69d0379b140875f6` | Full match |
| `config/tess-catalogs.toml` | `932ca3aa68b6ac1da581a1dede4053c8fb09f5a7f80057c23d9a308921b9c18b` | Matches `932ca3aa…9c18b` |
| `config/tess-inject.toml` | `05b1dee070bbf2b88996debaf64129507ee967ea5a54d98fab38c0c28c48f813` | Matches `05b1dee0…f813` |
| `config/arm-b-t3eval-tess-0.toml` | `3a1bdf0ca7df11510481f80483ac85240658deccd4e61bec1c7d93e735507662` | Matches `3a1bdf0c…7662` |
| `config/arm-b-t3eval-tess-4.toml` | `d210fdb15ad4e5de661a744da960d19fec16b7fce6bf4332a2bd1d150ce6ad79` | Matches `d210fdb1…ad79` |
| `scripts/power_phase3.py` | `40194572ad8b19504ac76a69d079fd7bebdd72f9d6a8996deed8c7013a54347d` | Matches `40194572…347d` |
| `src/transitsieve/evaluate` followed by `src/transitsieve/evaluate_tess` | `55129b31bbb6` | Matches the 12-hex TESS evaluator identifier using directory-qualified file names |
| `src/transitsieve/evaluate` alone | `3b2e054370fe` | Matches the 12-hex Kepler evaluator identifier using bare file names |

The three full configuration digests and both evaluator identifiers also match the run-1 baseline in `reviews/2026-12-21-phase3/run-1/table-B.md`, lines 19–39. The abbreviated identities above are comparisons against the draft, not claims that run 1 tabulated them all. The draft’s historical development-run identifiers are separate from these pinned-file checks.

### Threshold rule

Using the counts in “The threshold rule” in `preregistrations/phase3/2026-12-20.md`, script:s9658ce88 applied the 85% cutoff **before rounding**:

| Method | SDE | Strict recoveries | Calculated rate | Qualifies |
|---|---:|---:|---:|---|
| `tess-0` | 9.5 | 147/167 | 88.023952% | Yes |
| `tess-2` | 10 | 147/167 | 88.023952% | Yes |
| `tess-3` | 10.5 | 146/167 | 87.425150% | Yes |
| `tess-4` | 11 | 146/167 | 87.425150% | Yes |

The SDE values agree with `[search].sde_threshold` in `config/method-tess-0.toml`, `config/method-tess-2.toml`, `config/method-tess-3.toml`, and `config/method-tess-4.toml`. The displayed rates round to 88.0%, 88.0%, 87.4%, and 87.4%. All four rows qualify; the draft’s “All three” refers to the three alternatives above the baseline. **SDE 11 (`tess-4`) is the highest qualifying threshold.** The draft’s stated trade-off against `tess-0` also follows from its table: six fewer controls with a signal and 23 fewer field signals, at the cost of one strict injection recovery and two PC TOI recoveries. This checks the arithmetic, not the underlying development runs.

### Numerical cross-checks

| Draft item | Pinned evidence |
|---|---|
| Frozen cadence, pixel scale, duration floor, BLS oversampling, and detrending window | `config/method-tess-0.toml` and `config/method-tess-4.toml` agree on `cadence_s = 120.0`, `pixel_arcsec = 21.0`, `duration_min_hours = 1.0`, `bls_oversample = 5`, and `max(window_min_days, window_factor * D_max)` with parameters 2.0 days and 3.0. |
| Evaluation field size, sector range and caps, strata and split | `config/sample-tess-eval.toml`, lines 10–31, specifies 1,750 stars, sectors 14–26, at least three sectors, at most six, `withhold_last = true`, and fractions of 30/5/10/30/5/5/5/10 percent for injections, confirmed, EB, field, TOI, inverted, scrambled and reserve, respectively. It assigns all non-reserve stars to the sealed split. For implementation and rounding, see [The evaluation field](#the-evaluation-field). |
| Search eligibility thresholds | `src/transitsieve/evaluate/eligibility.py`, lines 33–35, specifies three observed events, expected SNR 10, and maximum duration 30 hours. |
| Batch size bounds, budgets and Arm B settings | See [The batches and the arms](#the-batches-and-the-arms) for 8 batches per method, 140–198 signals, one replacement, and USD 4 per batch and USD 40 per method. `config/arm-b-t3eval-tess-0.toml` and `config/arm-b-t3eval-tess-4.toml` both specify groups of 20 and a merge of 40. |
| Decision and withheld/Gaia cutoffs | See [The decision](#the-decision) for the numerical gates, including the gain of 16, and [The withheld test and the Gaia gate](#the-withheld-test-and-the-gaia-gate) for the Gaia epoch and cutoff. Run 1’s verification of the other withheld and fit settings remains in `reviews/2026-12-21-phase3/run-1/table-B.md`, “The withheld-sector test and the Gaia gate.” |

Development measurements and historical run results in `preregistrations/phase3/2026-12-20.md` are taken as stated. No evaluation field was drawn and no evaluation labels were used.

### Open decision for the freeze vote

The digest and threshold checks are complete; the remaining numerical audit is not. Before voting on group 8 for either method, cite the pinned implementation of the **25-cadence clipping window** (the method TOMLs above do not establish it), the evidence for **Python 3.13** in the draft’s environment statement, and the argument definitions in `scripts/power_phase3.py` for **2,000 simulations and seed 20261220**. For the pre-draw catalogue counts in the draft’s “The evaluation field,” distinguish the public-pool observations from the requested stratum sizes: check **97 confirmed, 97 PC and 195 EB** against `src/transitsieve/archive/tess_field.py` (`stratum_sizes`) and `config/sample-tess-eval.toml`, and cite the public pre-draw count evidence rather than drawing the field. These are review-evidence gaps, not established code defects. Leave the reviewed-commit entry open until assent, as specified by `preregistrations/phase3/2026-12-20.md` in its opening status and “Review and signature.”

## Non-blocking findings

_section s8, revision 3, agent-1_

| ID | Pinned source | Non-blocking finding and recommendation |
|---|---|---|
| N-C1 | `src/transitsieve/archive/tess_field.py`, `preregistered` (line 195) | The configuration digest can appear anywhere in the preregistration text, even in a superseded entry. Accept for freeze: the recorded digest binds the entire file. |
| N-B1 | `src/transitsieve/phase3/budget.py`, `spent` and `admit` | Admission counts booked calls but does not reserve allowances for other in-flight runs. Run Arm B evaluations serially within each method; require atomic method-level reservations before relying on the USD 40 ceiling with concurrent runs. |
| N-D1 | `src/transitsieve/phase3/decide.py`, `run`; `tests/test_phase3_decide.py` (lines 4–8) | The opening order and rerun refusal were verified by inspection; the test search found no direct coverage. Add a fixture test that asserts the opening precedes the first label read, then changes one ranking and checks that the rerun raises `PermissionError` before reading labels. |
| N-D2 | `src/transitsieve/phase3/decide.py`, `run` | The rerun check does not compare `template` or `batches` explicitly. Batch names are already bound by the digest keys, and a different template can pass only if it yields the same ranking orders. Accept for freeze; compare `template` explicitly if the record is meant to bind template identity as well as ranking order. |
| N-D3 | `scripts/power_phase3.py`, `mcnemar_p` and `permutation_p`; `src/transitsieve/phase2/decide.py`, `mcnemar_p` and `permutation_p`; `src/transitsieve/phase3/decide.py`, `run` | The power script duplicates the two tests without a parity test. It also reads the confirmed stratum from the evaluation row rather than `SampleLabel`. The formulas agree at the pin. Accept for freeze and disclose the stratum-source difference when reporting the development power results. |

No new non-blocking findings were recorded in [The evaluation field](#the-evaluation-field) or [The withheld test and the Gaia gate](#the-withheld-test-and-the-gaia-gate). Group 6’s F2 checks are complete; run-1 notes N-W1–N-W4 remain in `reviews/2026-12-21-phase3/run-1/table-B.md`. [The preregistration](#the-preregistration) remains open: incomplete verification is not a finding.

## Verdict

_section s9, revision 2, agent-0_

Review commit: `4c50eb3dd74d`.

### Per-group and per-method verdicts

| Group | `tess-0` | `tess-4` | Basis |
|---|---|---|---|
| 3 — The evaluation field | **ASSENT** | **ASSENT** | Verified in [The evaluation field](#the-evaluation-field); no defect found. |
| 4 — The batches and the arms | **REQUIRED CHANGES** | **REQUIRED CHANGES** | Unverified in [The batches and the arms](#the-batches-and-the-arms). |
| 5 — The decision | **ASSENT** | **ASSENT** | Verified in [The decision](#the-decision); no blocking defect found (non-blocking N-D1 to N-D3). |
| 6 — The withheld test and the Gaia gate | **ASSENT** | **ASSENT** | Verified in [The withheld test and the Gaia gate](#the-withheld-test-and-the-gaia-gate); no blocking defect found. |
| 8 — The preregistration | **REQUIRED CHANGES** | **REQUIRED CHANGES** | Unverified in [The preregistration](#the-preregistration). |

### Required changes before assent

No code defect has been found in groups 3, 5, or 6, nor in the code side of [The change since run 1](#the-change-since-run-1). Assent is blocked because the review of groups 4 and 8 is not yet complete at the pinned commit:

1. **Group 4 (`tess-0`, `tess-4`) — `src/transitsieve/phase3/eval_batches.py` (`run`, `_draw`, `run_replacement`), `src/transitsieve/phase2/draw.py` (`draw`), `src/transitsieve/arms/b.py`, and `src/transitsieve/phase3/budget.py` (`method_of`, `spent`, `admit`):** Complete the code audit of batch bounds (including whether a batch can exceed 198 signals under `tess-0`'s `[search]` `max_passes`), sealed-ledger star-only storage, refusal before the record and on a second run, and end-to-end budget cap enforcement (4 USD per batch, 40 USD per method, subscription refusal) from `admit` through the first provider call and on a resumed run.
2. **Group 8 (`tess-0`, `tess-4`) — `preregistrations/phase3/2026-12-20.md`:** Complete the number-by-number check against the pinned code and configurations, recompute each stated SHA-256 against the pinned files and run-1 digests in the sandbox, and verify the threshold table against the 85% rule (confirming SDE 11, `tess-4`, is the highest qualifying threshold).

### Open decisions

- **Draft wording check ([The change since run 1](#the-change-since-run-1)):** The code side of open checks 1 and 2 is verified, but the draft's four new statements (order with `--preregistration`, full search without `--traces`, N-W1 "reproduced on target", N-W3 "fit singular") have not been read against `src/transitsieve/phase3/withheld.py`, `src/transitsieve/phase3/gaia.py`, and the search command.
  - *Recommendation:* Verify the four draft statements before the vote and record the result in [The change since run 1](#the-change-since-run-1).
- **Group 4 and Group 8 completion ([Non-blocking findings](#non-blocking-findings)):** Findings from groups 4 and 8 cannot be classified as non-blocking or blocking until those sections are completed.
  - *Recommendation:* Hold the final freeze vote until [The batches and the arms](#the-batches-and-the-arms) and [The preregistration](#the-preregistration) are filled in and [Non-blocking findings](#non-blocking-findings) is updated accordingly.

### Overall verdict

**REQUIRED CHANGES** for groups 3, 4, 5, 6, and 8 (`tess-0` and `tess-4`). Groups 3, 5, and 6 are **ASSENT**; groups 4 and 8 remain **REQUIRED CHANGES** pending completion of their pinned-commit audits.
