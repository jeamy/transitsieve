# Phase 1: the sealed split of kepler-5

The sealed split of the Phase 1 sample was evaluated once, on 2026-12-15, under the preregistration
`preregistrations/phase1/2026-12-14.md`. This file gives the aggregates only. Per-star rows stay in the sealed ledger
(`cache/sealed`), and no per-star picture or signal list of this split goes anywhere else.

## How it was opened

| | |
|---|---|
| Method | kepler-5, `config/method-kepler-5.toml`, SHA-256 `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| Evaluator digest | `3b2e054370fe`, as the preregistration fixes |
| Preregistration | SHA-256 `ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f` (`Preregistration` record) |
| Review assent | the third review, `reviews/2026-12-14-kepler-5-followup-2/`: ASSENT for `f81893def229049590c9315ec38c0f8bd056fd4f` (`ReviewAssent` record) |
| Running build | `f81893def229`, `git status --porcelain` empty |
| Opening | `SealedOpening` `phase1/sealed`, written 2026-12-15 18:18 CET, before any label was read |
| Command | `transitsieve evaluate --cache cache --method config/method-kepler-5.toml --sample phase1 --split sealed --open --preregistration preregistrations/phase1/2026-12-14.md` |
| Run | 746 curves, 150 controls, 8 workers at 80 % CPU, wall 1,324 s, 0 failed, exit 0 |

The log is `cache/logs/evaluate-phase1-sealed-k5-open.txt` (not committed). Its header records the commit and the
empty status.

The review records are `reviews/2026-12-14-kepler-5/`, `reviews/2026-12-14-kepler-5-followup/` and
`reviews/2026-12-14-kepler-5-followup-2/`.

## The primary measure

Strict recovery of the eligible INJ1 trains:

| | Eligible | Strict | Fraction | Clopper-Pearson 95 % | Wilson 95 % |
|---|---|---|---|---|---|
| **INJ1** | 169 | **152** | **89.9 %** | 84.4–94.0 % | 84.5–93.6 % |

**The target is met.** The pilot plan's Phase 1 exit asks for at least 80 %. The point estimate is 89.9 %, and the
lower Clopper-Pearson bound, 84.4 %, is also above 80 %. With 169 eligible trains, the result is not underpowered
(the preregistration's limit is 30).

INJ1 has 246 trains, 77 of them ineligible. 7 of the ineligible trains were found strictly; they are not counted.

The 17 losses among the eligible INJ1 trains, by stage:

| Stage | Trains |
|---|---|
| preprocessing | 3 |
| search | 13 |
| alias | 1 |

## Reported beside it, not decisive

**The other injection cohorts:**

| | Trains | Eligible | Strict | Fraction | Clopper-Pearson 95 % | Aliases |
|---|---|---|---|---|---|---|
| INJ2 | 50 | 39 | 34 | 87.2 % | 72.6–95.7 % | 1 |
| INJ3 | 100 | 81 | 42 | 51.9 % | 40.5–63.1 % | 35 |

INJ3 loses mostly to aliases (35 of 39 losses), as on the development split.

**The DR25 pipeline's own recovery:**

| Comparison | Eligible | Recovered | Fraction | Clopper-Pearson 95 % |
|---|---|---|---|---|
| `same_trains` (the INJ1 trains eligible here) | 169 | 153 | 90.5 % | 85.1–94.5 % |
| `unfiltered` (NASA's rule) | 174 | 160 | 92.0 % | 86.9–95.5 % |
| `physical` (NASA's rule plus the physical cut) | 174 | 160 | 92.0 % | 86.9–95.5 % |

On the identical population (`same_trains`), kepler-5 finds 152 trains and the DR25 pipeline 153.

**Known signals:**

| | Trains | Strict | Aliases |
|---|---|---|---|
| Catalogue | 86 | 80 | 1 |
| Host | 24 | 11 | 6 |

**The controls:** 71 of 150 controls have at least one signal (149 signals). On the development split, 229 of 449 had
one.

**All signals on the 746 curves:** 1,171, of which 788 match no reference train.

**Beside the development split** (evaluator `3b2e054370fe`, the same numbers as with `6bc46423f52a`):

| | Development | Sealed |
|---|---|---|
| INJ1 strict | 449/514, 87.4 % (84.2–90.1 %) | 152/169, 89.9 % (84.4–94.0 %) |
| DR25 `same_trains` | 464/514 | 153/169 |
| Controls with a signal | 229/449 | 71/150 |

The threshold rule's 85 % is a development criterion and is not the exit target.

## Reproducibility after opening

The preregistration asks for the sealed aggregates to be derived again from the stored `EvaluationRow` records of the
one evaluation (`EvaluationIndex` `kepler-5/phase1/sealed/3b2e054370fe`, 506 rows), without matching again. This was
done with `summarize` over those rows:

- **Equal:** every count and both intervals of INJ1, INJ2 and INJ3, and the counts of the catalogue and host trains.
  The intervals agree to the last digit; they differ only as a tuple against a JSON list.
- **Not derivable this way:** the signal totals (1,171 signals, 788 unmatched, 746 curves). `cmd_evaluate` stores only
  the rows that belong to a train as `EvaluationRow`. The per-curve rows that carry the signal counts are not stored.
  The signal totals are not part of the primary measure. A later version should store them too (compare review
  finding N4-a).

## What does not follow from it

- The sealed split is not evaluated again, by any method or evaluator.
- No threshold, cut or eligibility rule changes because of this result.
- The reserve stays unfetched.
