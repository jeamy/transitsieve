# Phase 3, the evaluation field: results (22 December 2026)

Aggregates only, as the commands returned them (`evaluate-<method>.json`, `decide-<method>.json`). Preregistration
`preregistrations/phase3/2026-12-20.md` with deviations 1 and 2 (`preregistrations/phase3/deviations.md`). The sealed split
was opened once per method, after all 26 rankings were frozen, by evaluator `55129b31bbb6` from a checkout at
`70f311a6005f`; `decide` ran on the build F4 reviewed. The Gaia gate ran on the same build
(`gaia-<method>.json`). The withheld-sector test is not in here yet.

## The search

| | tess-0 (SDE 9.5) | tess-4 (SDE 11) |
|---|---|---|
| Eligible injections recovered strictly (primary) | 241 of 280, 86.1 % (Wilson 81.5-89.6) | 237 of 280, 84.6 % (80.0-88.4) |
| Losses: search, alias, preprocessing | 29, 9, 1 | 34, 8, 1 |
| Confirmed planets, eligible, strict | 50 of 67, 74.6 % (63.1-83.5) | 49 of 67, 73.1 % (61.5-82.3) |
| PC TOIs, eligible, strict (outside every denominator) | 17 of 27 | 16 of 27 |
| Controls with a signal: inverted, scrambled | 15, 14 of 87 each | 10, 8 of 87 each |
| Signals on the 525 field stars | 159 (303 per 1,000 stars) | 113 (215 per 1,000 stars) |

Paired on the same 280 injections tess-0 recovers 4 that tess-4 loses, tess-4 none that tess-0 loses. Of 526 injections
246 are not eligible. Strict recovery of the eligible ones by searched sectors (deviation 1):

| Searched sectors | Eligible | tess-0 | tess-4 |
|---|---|---|---|
| 2 | 98 | 82 (83.7 %) | 80 (81.6 %) |
| 3 | 47 | 40 (85.1 %) | 39 (83.0 %) |
| 4 | 28 | 23 (82.1 %) | 23 (82.1 %) |
| 5 | 107 | 96 (89.7 %) | 95 (88.8 %) |

## Arm B against arm A: adopt B, for both methods

Reference positives in each arm's first 20 of a batch.

| | tess-0, 7 batches | tess-4, 6 batches |
|---|---|---|
| A, B (of the places) | 81, 131 of 140 | 71, 115 of 120 |
| Only B, only A | 88, 38 | 89, 45 |
| Net gain (at least 16) | 50 | 44 |
| B - A by batch (none -3 or below) | 7, 6, 8, 9, 7, 9, 4 | 6, 8, 7, 8, 8, 7 |
| Injection positives B - A by batch | 8, 4, 5, 6, 6, 7, 4 | 3, 5, 7, 9, 5, 4 |
| Exact McNemar, one-sided | 4.9e-6 | 9.0e-5 |
| Exact batch-swap test | 0.0078 (its floor, 1/128) | 0.0156 (its floor, 1/64) |
| Injections only: net gain, McNemar | 40, 7.5e-5 | 33, 0.0016 |
| Unclassified field signals in the first 20: A, B | 10, 0 | 6, 0 |
| Arm B's cost | 11.64 USD | 10.01 USD |

The decision on tess-0 answers the preregistration's question 3; tess-4's is reported beside it. The two rest on the same
stars and are not independent of each other. B's gain is measured against arm A, the ranking by SDE and SNR, and mostly
on injected signals.

## The Gaia gate

The signals in each arm's first 20 (a signal in both counts in both), by curve; passing means the transit time is known
at Gaia DR4's middle epoch to half a duration, not that the signal is a planet.

| | tess-0: A | B | tess-4: A | B |
|---|---|---|---|---|
| Passes, own curves | 61 | 21 | 50 | 14 |
| Passes, injected curves | 75 | 117 | 69 | 103 |
| Ephemeris too uncertain | 1 | 2 | 0 | 3 |
| Fit singular | 3 | 0 | 1 | 0 |
