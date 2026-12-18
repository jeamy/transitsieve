# Phase 3, P3.3: tess-0 on the five TESS smoke systems

18 December 2026. Smoke checks of the archive worker and of the frozen-transfer method tess-0 (phi-spaces
`docs/transitsieve-phase3-tess-plan-2026-12-18.en.md`, P3.2 and P3.3). These five systems are public, well-known and
part of no denominator; nothing here is a result of Phase 3.

## How it ran

| | |
|---|---|
| Method | tess-0, `config/method-tess-0.toml`: kepler-5's values, with the mission adapters only |
| Build | c39fa29 (the reader adapters), on the kernel of 3384b03 |
| Input | `transitsieve fetch tess-smoke`: SPOC 2-minute light curves of sectors 1-13, 37 files |
| Runs | `analyse --cache cache-tess --method config/method-tess-0.toml --sample tess/smoke`, first `--backend cuda`, then `--backend cpu --replay` |
| Logs | `cache/logs/p33-smoke.log`, `cache/logs/p33-smoke-match.txt` (not committed) |

Before tess-0 ran, the Kepler gate was run again after the reader change: the four sample-40 stars with kepler-5
records (7826620, 8129189, 8678594, 11348997) on CUDA gave records identical to the stored CPU ones, 0 failed.

## CPU against CUDA

The CPU replay wrote nothing new: every record of the five systems is identical on both backends.

| TOI | Sectors | Cadences kept | Span (d) | Periods in the grid | Passes | CUDA wall (s) | CPU (s) |
|---|---|---|---|---|---|---|---|
| 125 | 2 | 36,564 | 56 | 14,295 | 3 | 2.0 | 18.0 |
| 270 | 3 | 44,553 | 78 | 19,768 | 4 | 4.1 | 33.1 |
| 1338 | 9 | 124,528 | 242 | 61,540 | 6 | 20.0 | 208.2 |
| 700 | 11 | 168,709 | 357 | 90,805 | 4 | 31.6 | 459.5 |
| 216 | 12 | 173,331 | 355 | 90,292 | 9 | 46.8 | 607.9 |

The CPU column is the process CPU time of one worker at 80 % of a core (`limits.py`); the five ran four at a time,
772 s wall. A year of sectors gives a quarter of the periods of a Kepler star (371,174 at a span of four years), so
the grid is no obstacle for fields within one year (plan, section 5).

## What was found

Matched by period (within 1 %) and epoch against the TOI table (`cache-tess/catalogs/toi.csv`); strict means every
predicted midpoint within half a transit duration over the observed span, as in Phase 1.

| TOI | Known periodic signals | Strict | Not found | Remark |
|---|---|---|---|---|
| 270 | 3 planets (3.36, 5.66, 11.38 d) | 3 | – | |
| 125 | 3 planets (4.65, 9.15, 19.98 d) | 2 | 19.98 d | 56 days of data hold at most three transits of 19.98 d |
| 700 | 4 planets (9.98, 16.05, 27.81, 37.42 d) | 3 | 27.81 d (407 ppm) | the shallowest of the four |
| 216 | 2 planets (17.39, 34.51 d) | 0 | – | strong transit-timing variations: 34.51 d found at half its period (17.28 d), 17.39 d at 17.07 d; a linear ephemeris cannot hold either |
| 1338 | an eclipsing binary (14.61 d), a circumbinary planet (95.17 d) | binary at 14.609 d, SDE 19.9 | the planet | circumbinary transits are not strictly periodic |

In the three systems without timing variations, 8 of 10 periodic planets are recovered strictly.

**Further signals** (no catalogued counterpart): on TOI 1338 two at 0.664 and 1.328 d (twice the first; about
1,500 ppm, SNR 80-90), on TOI 216 three near 0.73-0.74 d (60-150 ppm, SNR 2-7, SDE 14-19). They look like stellar
variability or systematics that the variability step did not remove; they are a question for the development
field's controls (plan section 3b: the SDE threshold and the variability settings), not a change here.
