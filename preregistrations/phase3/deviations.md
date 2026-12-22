# Phase 3: deviations from the signed preregistration

The preregistration `preregistrations/phase3/2026-12-20.md` (signed in `1dc3223`, SHA-256 `4ff8d3bc…3234d59`, the
record `Preregistration phase3`) does not change. What the run had to do otherwise is recorded here, each before any
result it could touch, with the owner's word.

## Deviation 1: the injection configuration of the evaluation field (21 December 2026)

**What the preregistration says.** "Injections: `config/tess-inject.toml` (SHA-256 `05b1dee0…f813`) as on the
development field, a secret seed of the evaluation field's own, on the searched sectors." And under "The withheld
sector": "A star of three sectors is searched on two … Eligibility is computed on the sectors searched."

**What happened.** `transitsieve inject --sample tess/eval --split sealed` stopped at its first host: "2 sectors, the
configuration needs 3". `config/tess-inject.toml` has `min_sectors = 3` (plan section 5: hosts with at least three
sectors), and `controls/tess_inject.py` (`cmd_inject`) counts the sectors of a host's *fetched* files. The evaluation
field fetches a star's sectors without the withheld last one, so a three-sector star has two. Of the field's 584
injection hosts (the reserve included; public `Sample` record), 197 have two searched sectors, 109 three, 50 four and
228 five. The code review did not find the conflict.

**State when it was found.** The field was drawn and fetched; nothing was injected, analysed or evaluated, and no
label was read. The only write was the sealed `InjectionSeed tess/eval` (the secret seed, write-once), which stays.

**Decision (owner, 21 December 2026).** The evaluation field's injections use `config/tess-inject-eval.toml`
(SHA-256 `a4f86a96cfdbbe662a9cc8fc0bbc9938abfc058cf243f3232625600b2d6271ea`): `config/tess-inject.toml` with
`min_sectors = 2` and a header comment, nothing else. Plan section 5's three sectors hold for the field's draw
(`config/sample-tess-eval.toml`, `min_sectors = 3`), and the preregistration's own statements (searched on two,
eligibility on the sectors searched, the injection span without the withheld sector) are what the run now does. No
code changes, so the code review's assent for `70f311a6005f` and the `ReviewAssent` records stand.

**Alternatives not taken.** Counting the withheld sector in `tess_inject.py` (a code change: a further review and new
assents); leaving the 197 hosts without an injection (about a third of the injections lost, a field unlike the one
preregistered).

**Effect on the report.** Recovery is reported, as preregistered, on the sectors searched; the report states the
injections by number of searched sectors beside it.

## Deviation 2: seven batches of tess-0 and six of tess-4 instead of eight (22 December 2026)

**What the preregistration says.** Per frozen method eight batches of at least 140 and at most 198 signals.

**What happened.** The sealed split was injected (526 hosts, `config/tess-inject-eval.toml`) and analysed with both
methods by the full search: 1,574 curves and controls each, 0 failed. `phase3 eval-draw` then refused both methods:
the stars run out in `tess-0-e8` (42 of 140 signals) and in `tess-4-e7` (33 of 140). The split holds, controls
excluded, 1,022 signals of tess-0 on 696 stars and 874 of tess-4 on 633; eight batches need at least 1,120. The
field's size was planned from the development field's 0.86 signals a fetched star.

**State when it was found.** No batch is recorded (the draw raises before it writes), no dossier is rendered, no arm
has run and no label was read. Only the total signal counts and the batch sizes that would fill were looked at.

**Power of the ways out**, simulated on the open development field only (`scripts/power_phase3.py` unchanged but for
the number of batches; 2,000 simulations, seed 20261220, minimum net gain 16; pooled gates, mean net gain):

| Batches x signals | Fills for | gain 0.4, loss 0.4 | gain 0.5, loss 0.4 | gain 0.5, loss 0.5 |
|---|---|---|---|---|
| 8 x 140 (preregistered) | neither | 0.86 (37.7) | 0.96 (51.0) | 0.90 (45.1) |
| 7 x 140 | tess-0 | 0.84 (32.7) | 0.96 (44.3) | 0.89 (38.9) |
| 6 x 140 | tess-0, tess-4 | 0.81 (28.1) | 0.96 (38.1) | 0.89 (33.5) |
| 8 x 125 | tess-0 | 0.71 (28.6) | 0.91 (42.3) | 0.77 (35.0) |
| 8 x 105 | tess-0, tess-4 | 0.35 (16.9) | 0.73 (28.9) | 0.41 (20.9) |

The simulation uses tess-0's development signals for every row; tess-4's higher threshold is not modelled.

**Decision (owner, 22 December 2026).** Seven evaluation batches of tess-0 (`tess-0-e1` to `-e7`) and six of tess-4
(`tess-4-e1` to `-e6`), each still of 140 to 198 signals, by the same rule from the same streams; what is left is the
spare and is not used. Every gate stays: the exact McNemar test, the exact batch-swap test (now over 2^7 and 2^6 sign
flips), a net gain of at least 16, no batch with B 3 or more reference positives or 3 or more injection positives below
A. The minimum gain is not lowered in proportion, so it is slightly harder to reach than with eight. The caps stay (4
USD a batch, 40 USD a method). Where the preregistration says eight batches and sixteen rankings, read seven and
fourteen for tess-0, six and twelve for tess-4.

**The code.** `phase3/eval_batches.py` `BATCHES` and `names`; the texts of `decide.py`, `budget.py` and `cli.py`;
tests in `tests/test_phase3_dev_batches.py` and `tests/test_phase3_decide.py`. The evaluator digest stays
`55129b31bbb6`. `src/transitsieve` changes, so the assent for `70f311a6005f` no longer covers the running build: a
FORUM follow-up (F4) reviews the change before any batch is drawn or label read. The draw
was rehearsed on a throwaway copy of the records: both methods fill, the first batch of each renders without a failure;
its output (counts only) was not used for the choice.

**The review and the records** (22 December 2026). F4 ended in ASSENT for `fdf5d742b3aa` (code commit `e5d5e940e008`)
for both methods, without a condition (`reviews/2026-12-21-phase3/f4/result.md`). `ReviewAssent` records are written once,
and those of tess-0 and tess-4 name `70f311a6005f`; they stay. F4's assent is recorded beside them as
`ReviewAssentFollowup`. So the steps run on two reviewed builds: the draw, the dossiers, the arms, `decide`, `withheld`
and `gaia` on F4's; `evaluate --open`, whose guard demands the commit of `ReviewAssent`, from a checkout at
`70f311a6005f`. No file the evaluator uses differs between the two (only `cli.py` and `phase3/`), and its digest is
`55129b31bbb6` in both. The guard was tried without opening anything: it passes both methods at `70f311a6005f` and refuses
them on the later build.

**The power table's command.** `reviews/2026-12-21-phase3/f4/power-eval-short.py <batches> --batch-signals <n> --min-gain
16`, which loads `scripts/power_phase3.py` and sets only the number of batches. The rehearsal copy, with the dossiers
rendered in it, was deleted on 22 December before the real draw; no dossier in it was looked at.

**The replacement batch.** It needs 140 signals from the reserve split, 176 stars that are not fetched. At the sealed
split's rate that is about 115 signals of tess-0 and 98 of tess-4, so a replacement probably cannot be drawn. The
rule for that case, fixed now: a batch whose run stops for an outside reason is resumed; if a batch fails for good
and the replacement does not fill, there is no decision for that method and arm A is kept.

**Alternatives not taken.** Smaller batches (the power falls to 0.77 at 8 x 125 and 0.41 at 8 x 105); a second field of
further stars (a new sample, download and analysis, and more code to review).

**Effect on the report.** The report names both deviations beside the decision, with the number of batches.

## Deviation 3: the withheld-sector test runs with a corrected file list (22 December 2026)

**What happened.** `phase3 withheld` for tess-0 stopped at its first star with `KeyError: 'sha256'`:
`phase3/withheld.py` `run` hands the withheld files to `analysis/read.py` `read_star` without the SHA-256 that function
lists as provenance. The smoke check on the two anchors had measured with files that carry it, so neither it nor the
code review met the error.

**State.** The sealed `WithheldOpening tess/eval/tess-0` (the rankings' digests) is written and stays valid. No
`WithheldRow` and no `WithheldResult` exist and nothing was measured or shown. The withheld test of tess-4 was not started.
The arms' decision and the evaluation were finished before and do not depend on it.

**The fix** (`a853001`). `run` adds each file's SHA-256 to the list; no rule, threshold or measured value changes. A new test
(`tests/test_phase3_withheld.py`, `test_the_whole_run_on_synthetic_stars`) runs the whole command on synthetic stars: an
injected transit comes back on target, a flat star is covered without a dip, a missing sector is insufficient coverage,
and a repeat gives the same. The full test suite passes.

**Decision (owner, 22 December 2026).** The withheld-sector test runs for both methods with this fix, without a further
FORUM review. So this one step runs on code no review has read; the report says so. The Gaia gate, `decide` and the
sealed opening ran on reviewed builds.

## Deviation 4: a withheld sector without a cadence in a predicted event (22 December 2026)

**What happened.** With deviation 3 the withheld test of tess-0 measured 138 of its 237 shortlisted signals and then
stopped: for one signal no cadence of the withheld sector lies in a predicted event, and Astropy's `compute_stats`, which
`analysis/measure.py` calls, fails on an empty transit. The 138 sealed rows are written; the public counts come only at
the end, so no outcome was shown or looked at. The test of tess-4 has not started.

**What the preregistration says.** "**insufficient coverage:** no predicted event with half its expected in-transit
cadences". A sector with no cadence in any predicted event is that case, without a choice.

**The fix** (`89a803a`). `phase3/withheld.py` `measure_withheld` asks before the measurement, by the same mask Astropy uses,
whether any cadence is in transit, and returns "insufficient coverage" with the reason if none is, or if no cadence passes
the quality cuts. Every other signal is measured as before, so the 138 rows stay as they are (a repeat writes the same
payload or stops on a conflict). Checked: the end-to-end test holds both cases; a rehearsal on the open development field
(`tess-0`'s 1,464 signals, each on its star's last searched sector alone) ended without a crash, 29 of them this case.

**Decision (owner, 22 December 2026).** The withheld-sector test runs to its end for both methods with this fix, again
without a FORUM review.

**Result** (22 December 2026). The test ran to its end for both methods at `c5eae44`; the 138 earlier rows came out the
same. "No cadence in a predicted event" applied to 5 of tess-0's 237 signals and 7 of tess-4's 214.
