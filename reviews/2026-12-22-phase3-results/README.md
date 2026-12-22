# Phase 3, the evaluation field: results (22 December 2026)

Aggregates only, as the commands returned them (`evaluate-<method>.json`, `decide-<method>.json`). Preregistration
`preregistrations/phase3/2026-12-20.md` with deviations 1 to 4 (`preregistrations/phase3/deviations.md`). The sealed split
was opened once per method, after all 26 rankings were frozen, by evaluator `55129b31bbb6` from a checkout at
`70f311a6005f`; `decide` ran on the build F4 reviewed. The Gaia gate ran on the same build
(`gaia-<method>.json`). The withheld-sector test
(`withheld-<method>.json`) ran with deviations 3 and 4, two fixes no review has read.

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

The four singular fits: the normal matrix is not invertible. Distinct signals: 237 of tess-0, 214 of tess-4.

## The withheld-sector test

The same signals, measured with their frozen ephemeris on the sector kept back.

| | tess-0: A | B | tess-4: A | B |
|---|---|---|---|---|
| **Own curves** | 65 | 22 | 51 | 15 |
| Reproduced on target | 19 | 19 | 13 | 12 |
| Plausible neighbouring source | 39 | 3 | 35 | 2 |
| Covered but missing dip | 3 | 0 | 1 | 0 |
| Insufficient coverage | 4 | 0 | 2 | 1 |
| **Injected curves** (the test's control) | 75 | 118 | 69 | 105 |
| Reproduced on target | 72 | 106 | 67 | 93 |
| Plausible neighbouring source | 3 | 6 | 2 | 5 |
| Covered but missing dip | 0 | 1 | 0 | 1 |
| Insufficient coverage | 0 | 5 | 0 | 6 |

- The injection multiplies only the flux; the centroid columns stay unchanged, so a shift at an injected transit is noise or
  drift of the star's own data. Among strictly recovered injections with a dip of 3 sigma or more and a measurable shift,
  each counted once, the rule called 6 of 136 (tess-0) and 5 of 131 (tess-4) a neighbouring source, about 4 %
  (`secondary.json`). The per-arm counts above count a signal in both arms twice.
- "Reproduced on target" includes dips whose centroid shift cannot be measured: 12 of arm B's (10 injected) for tess-0, 13
  (10 injected) for tess-4, none of arm A's.
- The outcome says that a dip repeats, not that it is a planet: an eclipsing binary repeats as well.

## What the own-curve signals are (descriptive, not preregistered as a comparison)

| By the star's stratum | tess-0: A | B | tess-4: A | B |
|---|---|---|---|---|
| Confirmed planet systems | 7 | 17 | 3 | 15 |
| Planet candidates (PC TOI) | 0 | 5 | 0 | 0 |
| Catalogued eclipsing binaries | 48 | 0 | 42 | 0 |
| Field stars | 10 | 0 | 6 | 0 |

**ExoMiner++ v1.0.0** as a second reference, not ground truth (`exominer.json`, `scripts/exominer_reference_tess.py`; its
labels come partly from TOI dispositions, so it is not independent of them): the highest score of the star's TCEs with the
same period to 0.5 %.

| | tess-0: A | B | tess-4: A | B |
|---|---|---|---|---|
| Score 0.5 or more | 7 | 22 | 3 | 14 |
| Score below 0.5 | 28 | 0 | 24 | 0 |
| No TCE at this period | 30 | 0 | 24 | 1 |

## Cost

Search: 6.3 and 6.0 CPU seconds a curve on average (CUDA), 3 h 36 min and 3 h 5 min wall for 1,574 curves and controls;
download 10.69 GB. Arm B 21.65 USD, 105 calls. FORUM code reviews 19.23 USD.

## Limits

- The injections are most of the reference positives, and arm B is compared with a ranking by SDE and SNR only, not with a
  classifier or an expert.
- Both methods and all batches use one field: 2-minute targets of year 2, which are not a random sample of stars.
- The preregistered number of batches was not reached (deviation 2). Transits shorter than 1 h are outside the search.
- Whether a model has met a known planet system before cannot be excluded; the dossiers are pseudonymous, and the gain
  holds on injections alone.
