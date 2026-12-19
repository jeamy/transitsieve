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

## P3.5: dossiers, sheets and leakage on the smoke systems (19 December 2026)

- `dossier/checks.py`: the cadence pattern also catches 10 min, 120 s, 200 s, 600 s and 1800 s, with the word forms
  min, minute(s), sec, second(s) and s. The banned words already covered TESS, TIC, TOI, BTJD, sector and FFI. Tests in
  `tests/test_tess.py`; `batch/verify.py` refuses `TIC 150428135`, `TIC150428135`, `TOI-700` and `toi 700.01`.
- `dossier/sheet.py`: a gap longer than 20 d is cut out of the two light-curve panels and marked by a dashed line.
  The axis then reads "days of data from the first point, gaps over 20 d cut out (dashed)". A curve without such a
  gap is drawn as before, to the byte: the three golden sheets have the same SHA-256 before and after the change.
- `blinding/run.py` reads and writes TESS keys (`tess/<method>/<tic>/tess`; `Dossier` and `PoolScore` under
  `tess/<method>/<batch>/<template>/<pid>`). The star's number check covers the TIC as it covers the KIC.
- The dossier template digest changes from `0f5b80c54dd3` (Phase 2) to `b4421eecc379`. The Phase 2 dossiers stay under
  the old digest. tess-0's preregistration freezes the new one.
- Run: `transitsieve dossiers --cache cache-tess --method config/method-tess-0.toml --config config/tess-smoke.toml
  --batch smoke --sample tess/smoke` (the smoke seed drawn for it is in `config/tess-smoke.toml`).
  16 dossiers of 5 curves, 0 refused by a check, 16 s wall; text at most 1,407 bytes, sheets median 232,708 bytes,
  at most 244,858, JPEG quality at least 70. Log: `cache/logs/p35-smoke-dossiers.log` (not in the repository).

## P3.4: blind injections, the fixture (19 December 2026)

**How the injection stays blind.** The search may not reach the sealed ledger (`tests/test_import_graph.py` guards
`transitsieve.analysis`, function-level imports included). So the injection is made before the analysis, as Kepler's
INJ1 curves were made by NASA. `transitsieve inject` (`controls/tess_inject.py`) writes a copy of each SPOC light
curve with `PDCSAP_FLUX` multiplied by the transit model:
- the model is supersampled 5× over the file's TIMEDEL;
- the headers are kept, without checksum keywords, so the same draw gives the same bytes.

The analysis, the dossiers and the evaluator read these copies as the variant `inj` (`ManifestItem`
`tess/inj/<tic>/…`, product `tess_inj_lc`).

**The seed and the records.**
- The parameters come from a seed of their own. It is drawn once per sample with `secrets.randbits(63)`, not from
  the public master seed.
- The seed and the parameters are only in `cache-tess/sealed`: `InjectionSeed`, and `Injection` with the fields
  `i_period`, `i_epoch` (BTJD), `i_dur` (h), `i_depth` (ppm, the model at mid-transit), `i_dor`, `i_ror`, `i_b` and a
  nonce.
- The public `InjectItem` lists the source and injected files, the configuration's SHA-256 and the commitment, which
  is the SHA-256 of the sealed payload. `InjectDraw` holds the seed's commitment. The seed is published when a field
  is unsealed.
- Records are keyed by the method's mission (`analysis.run.record_key`), so an `inj` curve is `tess/tess-0/<tic>/inj`.

**Hosts.** Hosts have no TOI (any disposition) and no confirmed planet. A sample that is not of kind
`tess-inject-fixture` is refused until the EB catalogue and ExoMiner++ are pinned (plan decision 5).

**Limb darkening.** The pair in `config/tess-inject.toml` is provisional: an approximate pair for a Sun-like star,
marked to be replaced from Claret (2017, J/A+A/600/A30) before the preregistration.

**The two fixtures.** Hosts are chosen by a fixed rule (`archive.tess.fixture_tics`): 2-minute data in each of
sectors 1–3, no TOI and no confirmed planet, the first 6 by SHA-256 of `<name>/<tic>`. Each fixture fetched 18
files, 0 failed. Both are fixtures, not cohorts.

| Fixture | Injection config | Hosts | Eligible (≥ 3 events, expected SNR ≥ 10) | Strict among eligible | Strict among ineligible |
|---|---|---|---|---|---|
| `inject-fixture` | `tess-inject.toml` (the cohort's 0.5–100 d, Rp/R* 0.005–0.1) | 6 | 0 | – | 0 |
| `inject-fixture-short` | `tess-inject-short.toml` (0.5–10 d, Rp/R* 0.02–0.1) | 6 | 5 | 5 | 1 (expected SNR 8.4) |

**What the cohort distribution gives on three sectors.**
- Of the 6 draws, 4 have one or two transits in about 80 days, and 2 are too shallow (expected SNR 0.4 and 1.0).
- So with these ranges on one to three sectors, most draws are ineligible. Which period and radius ranges to use,
  and on which data span, is a preregistration choice (plan section 9). It is reported here, not changed.

**A single deep event hides the periodic signals.** On one host of the first fixture, tess-0 finds 3 signals in
the curve without the injection and none in the curve with it. The injection there is one transit with an expected
SNR of 51. A likely cause, not yet shown: a lone deep event raises the periodogram's spread, which lowers the SDE of
the real signals. It is a question for tess-1 on the development field, not for tess-0.

**Replay.**
- `analyse --replay` of both fixtures on CUDA: 24 of 24 records identical (`"new": false`).
- A rerun of `inject` refuses to write values different from the sealed ones. In the tests, a rerun gives the same
  commitments.

**Leak scan.**
- 254 printed forms of the 72 sealed values and the 2 seeds were searched for in every public record of
  `cache-tess/records` and in the P3.4 logs: 7 fields of 12 injections, 3 forms each (full precision, 6 and 5
  significant digits).
- No full-precision value and no field name is found.
- The 23 short-form hits (4–7 characters) are either coincidences inside hashes and byte counts, or the search's own
  measurements in `Signal` records (a recovered period and epoch agree with the injected ones).

**Not yet done.**
- The evaluator's TESS path: host references from the TOI table, the cohort `inj` in `COHORTS`, `signal_index` on
  `tess/` keys. The evaluator is left unchanged so its digest stays the Phase 1 one. The fixture's recovery comes
  from `transitsieve inject --check`, which prints counts and categories only.
- The scrambled controls in sector-block orders.

Logs (not in the repository): `cache/logs/p34-*.log`.
