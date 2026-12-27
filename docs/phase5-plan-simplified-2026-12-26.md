# Phase 5: one question, one run

26 December 2026. **Accepted by the owner with a cap of 130 USD. Not yet preregistered; no Phase 5 star has been drawn.**

This plan replaces the [long design](phase5-plan-2026-12-24.md) and the
[readiness plan](phase5-readiness-plan-2026-12-26.md). Both stay as background.

## Question

On new TESS stars, does the language model (arm B) place more true transit signals in a 20-signal shortlist than a good
simple rule (`A+`) that uses the diagnostics the search already computes?

Phase 3 showed that B beats a ranking by signal strength alone (arm A). That is a weak opponent. `A+` is the fair one.

## Design

| Item | Choice |
|---|---|
| Search | tess-4 only, unchanged |
| Stars | One random draw from eligible 2-minute targets, none used before, no enrichment by catalogue |
| Injections | Blind injected transits on a random 10% of the stars, with Phase 3's recipe (20% before the rehearsal) |
| Batches | 50 batches of at least 140 and at most 198 signals; all signals of a star in one batch |
| Arms | A, `A+` and B rank the same signals; the first 20 of each count |
| Last sector of each star | Withheld from the search, opened after all rankings are frozen |

Draw about 17,500 stars. The open stars gave about 0.39 tess-4 signals per natural star and 0.97 per injected star,
so 50 batches need about 15,800; the rest is a margin. The number is fixed at signing, together with the rule that
unfilled batches are dropped before any ranking.

**Stock** ([count](../results/phase5-stock-2026-12-26.json), `scripts/phase5_stock.py`): 36,679 unused stars have at least
three sectors within year 1 or year 2 of TESS, so the draw is possible. Only 21 of them host a confirmed planet; a
random draw of 17,500 holds about 10. The primary test therefore rests almost entirely on injected transits, and nothing
will be concluded about confirmed planets.

## Primary test

- **True signal:** a strict match to an injected transit or to a confirmed planet, as in Phase 3.
- **Measure:** B's count minus `A+`'s count in the first 20, per batch.
- **Test:** the exact sign-flip test over batches, one-sided, 5%. It is computed from the distribution of the sum,
  because listing all 2^50 swaps is impossible.
- **Report:** the mean gain with a 95% interval, and every batch's difference.

There is one confirmatory test and no other gate. A gain of 1 signal per batch (5% of the places) counts as worthwhile.
The simulated chance of detecting it with 50 batches is 96% if the differences spread by 2 per batch, 86% at 2.5 and 73%
at 3. The eight open batches showed a spread of about 2, on tess-0 and a different mix of stars.

| Result | Conclusion |
|---|---|
| Significant, mean gain at least 1 | B adds a worthwhile gain over a simple rule |
| Significant, mean gain below 1 | B adds something, but little |
| Not significant, interval below 1 | No worthwhile gain: use `A+` |
| Not significant, interval reaches 1 | Undecided |

All four are published. No stars or batches are added afterwards.

## Described, not tested

- B against A, to compare with Phase 3.
- Confirmed planets, listed only: about 10 are expected. The claim is about injected transits and says so.
- **Signals without a catalogue entry:** for each arm, how many it selects and how many recur in the withheld sector.
  This is no score: an unlisted eclipsing binary recurs as well, so a higher count is not automatically better.

## Left out, and why

| Left out | Reason |
|---|---|
| tess-0 | Shares its stars with tess-4 and is no independent evidence |
| Gaia as a test | It could judge only 4 of 14 candidates in Phase 4. It remains a tool for single candidates |
| A separate natural sample | 80% of the draw is already natural |
| ExoMiner++, a FORUM arm, a human arm | Different questions |
| A veto on batch losses | With 50 batches a single bad one is expected by chance |

This drops claims about new planets and about Gaia's error rate. It does not weaken the primary test.

## Safeguards

1. `A+` is chosen on open data and frozen before the draw. The strongest rule of a small, listed family is taken.
2. Stars of all earlier phases, reserves included, are excluded by a hashed list. Ambiguous matches are excluded too.
3. Rankings are frozen and hashed before any label or withheld sector is read.
4. Failed calls follow one written retry rule. The first valid ranking counts.
5. The model's name and the version the provider reports are recorded. If a fixed version exists, it is used. If not,
   the run is kept short and one open batch is ranked at the start, middle and end to show drift. The result then holds
   for the model as served on those days.
6. An API key billed per token, and a hard spending cap.

## Steps

Steps 1 and 2 were finished on 26 December 2026. Step 3's count is done; matches with the Kepler stars are resolved at
the draw. Of step 4, the three rankings are rehearsed; the draw of the new stars and the withheld-sector run are not.

**The frozen `A+`** is [config/a-plus-1.toml](../config/a-plus-1.toml), SHA-256
`c96139e2d0195a2bf978548ec58e32471fd6a0f87f7f34bbd465973e60f11b52`. A signal goes behind the others if its odd and
even depths differ by 5 sigma, it has a secondary eclipse at 3 sigma, its centroid moves at 5 sigma, less than 70% of the
aperture's light is the star's, or it is deeper than 2.5%. It was the best of 432 rules on the open tess-4 signals of
1,491 stars, and the same rule won with 10%, 15% and 20% injected stars
([result](../results/phase5-a-plus-choice-2026-12-26.json)).

| Simulated batches, 20% injected | True signals in the first 20 |
|---|---:|
| Arm A | 11.5 |
| `A+` | 14.9 |
| `A+` chosen on half of the stars, scored on the other half | 14.5 |

About 30 of 140 signals in a batch are true, and `A+` fills 19 or 20 places in 5% of the batches. So B has room to be
better. Arm B was not read. The first rehearsal's grid on tess-0, with its 126 and 133
positives, played no part in the choice and is not used further.

**The rehearsal of the rankings** ([result](../results/phase5-rehearsal-2026-12-26.json), `transitsieve phase5`) ran on two
open batches of 140 signals with 20% injected stars; the open samples do not fill a third.

| True signals in the first 20 | A | `A+` | B |
|---|---:|---:|---:|
| p5dev-1 (37 true) | 14 | 20 | 20, and 20 when repeated |
| p5dev-2 (28 true) | 12 | 12 | 20 |

- **The measure saturates.** B filled all 20 places each time, so the count could not show how much better it is. With
  fewer injected stars there is room. Imitated on the same rankings
  ([estimate](../results/phase5-ceiling-2026-12-26.json), `scripts/phase5_ceiling.py`), B fills every place in 38% of the
  batches at 15% injected stars and in 5% at 10%; below that the true signals themselves become scarce. The share is
  therefore 10%. The frozen `A+` was also the best rule at that share.
- **These two batches do not show that B is better.** They are open, few, and `A+` was chosen on their stars.
- **Repeatability:** two runs of B on p5dev-1 share 16 of their first 20 signals.
- **Cost:** 1.67 USD a batch as planned, 3.80 USD in all; FORUM reported claude-opus-5-5 for all 24 calls. That is a
  name, not a fixed version, so the drift checks stay.
- **Rooms:** a FORUM room holds 30 tasks and a batch needs one, so the run needs two rooms, set up before it starts.

| Step | Work | Done when |
|---|---|---|
| 1 | Repair `A+`: old `PoolScore` format back, diagnostics in their own record, stop if they are missing, a command and tests. In the withheld test, a dip without a measurable centroid becomes `centroid unavailable`. | The test suite passes and old digests are unchanged |
| 2 | Choose `A+` on the open tess-4 signals. Archive the comparison. | The rule is frozen by digest |
| 3 | Build the exclusion list and count eligible stars and sectors. | At least 17,500 are available, or the size is revised |
| 4 | Rehearse the whole chain on about three open batches in the planned mix. | The chain runs; yield, spread and cost are known |
| 5 | Set the final size, write the preregistration, review it in FORUM, sign. | ASSENT and signature |
| 6 | Draw, search, rank, freeze, evaluate once. | The result is recorded |
| 7 | Publish the result, whatever it is, with deviations. | Paper and website |

Step 4 may raise the number of batches before signing, never after. If more than 60 were needed to detect a gain of 1,
the plan goes back to the owner. Two batches do not measure the spread; the number of batches rests on the
assumed spreads above.

## Effort

| Item | Estimate | Basis |
|---|---:|---|
| Download | about 119 GB | 6.8 MB per star in Phase 3 |
| Search | about 34 hours | Phase 3's rate, one GPU worker |
| Arm B, 50 batches | about 84 USD | 1.67 USD per batch |
| Rehearsal, drift checks, retries | about 15 USD | same price |
| Review | about 10 to 20 USD | 8.95 USD in Phase 4 |
| **Cap** | **130 USD** | |

## New candidates

A signal without a catalogue entry is a candidate, never a planet. After the result is published, the owner may open the
shortlisted ones. Each gets the same checks: odd and even transits, secondary eclipse, centroid, neighbours, the
withheld sector, current catalogues and Gaia where it has data. All are listed with their result, including those that
fail. Opening them ends the use of this star sample for blind tests.

## Limits of the result

- Nearly all true signals will be simulated transits.
- 2-minute targets were selected by TESS and are not a random sample of the sky.
- The result holds for one search method, one model and a shortlist of 20.
- `A+` is a simple rule, not a trained classifier or an expert.
