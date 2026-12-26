# transitsieve

> **Pre-alpha, a test project.** Under active development: commands, records and results change without notice.
> The results below are those of a pilot on one method version and one mission, and no signal it finds is a planet
> claim.

A calibrated exoplanet transit search with Kepler, TESS and Gaia. It fetches light curves from the archives, sieves
them for periodic dips, writes a pseudonymous dossier with plot sheets for every signal, and measures whether a
language model, alone or at a FORUM table, improves the shortlist a person inspects. A separate evaluator holds the
answers (planets, eclipsing binaries, injected signals) and scores the rankings against them.

**Every step explained in detail, with the FORUM rooms as replays: [transitsieve.eibrain.org](https://transitsieve.eibrain.org)** (English and German).

The plans are in the [phi-spaces repository](https://github.com/jeamy/phi-space):

- the pilot: what is measured and why, [docs/exoplanet-transit-search-plan-2026-12-05.en.md](https://github.com/jeamy/phi-space/blob/master/docs/exoplanet-transit-search-plan-2026-12-05.en.md);
- the implementation plan: milestones T0 to T11 of this repository, [docs/transitsieve-implementation-plan-2026-12-05.en.md](https://github.com/jeamy/phi-space/blob/master/docs/transitsieve-implementation-plan-2026-12-05.en.md).

Where the two disagree, the pilot plan's science wins.

**State** (2026-12-24; pilot closed):

- **Phase 1 is closed.** The search (`kepler-5`, SDE threshold 9.5) ran on 5,000 Kepler stars
  (`config/sample-phase1.toml`), split by star into development, threshold, sealed and reserve. The sealed split was
  opened once, on 2026-12-15, under `preregistrations/phase1/2026-12-14.md`: 152 of 169 eligible INJ1 trains were
  recovered strictly (89.9 %, Clopper-Pearson 84.4–94.0 %), above the target of 80 %
  ([results/phase1-sealed-kepler-5.md](results/phase1-sealed-kepler-5.md)).
- **Phase 2 is closed.** Three arms ranked the same eight blinded batches of the sealed split (1,129 signals) under
  `preregistrations/phase2/2026-12-17.md`: arm A by SDE, arm B by one model (Claude Opus 5.5) that views every
  signal's plot sheet, arm C by arm B's order with ranks 11 to 30 reranked by a panel of three models in FORUM. The
  evaluation was bound to the 24 frozen rankings before it read a label, on 2026-12-18.

  | Reference positives in the top 20, eight batches (228 in all) | A | B | C |
  |---|---|---|---|
  | all | 70 | 90 | 100 |
  | INJ1 only | 34 | 46 | 49 |

  B against A passes every gate (net gain 20, McNemar p = 0.0014, permutation p = 0.0078). C against B does not
  (net gain 10, McNemar p = 0.12). **Outcome: adopt arm B.** Four deviations, all about how arm C's table reaches or is
  checked for a result, were decided during the run before any label was read; as preregistered, arm C would have
  equalled arm B in every batch. If the 296 unlabelled signals on field stars were all real transits, B against A
  would not pass (net gain 7). Cost: 32.91 USD of a cap of 64.27 USD.
- **Where it is recorded:**
  - the paper with its figures and the values behind them, archived on Zenodo:
    [doi:10.5281/zenodo.25394611](https://doi.org/10.5281/zenodo.25394611); the same files in
    [docs/zenodo-phase2-0.1.0/](docs/zenodo-phase2-0.1.0/) (written by `scripts/zenodo-phase2.py`);
  - every step, the deviations and the digests of the rankings: [phase2/log.md](phase2/log.md);
  - the result, counts only: [phase2/result/phase2-result.json](phase2/result/phase2-result.json);
  - the exported FORUM rooms of arm C: `phase2/p2-<n>/record/`; the reviews before each freeze: `reviews/`.
- Per-star labels, pseudonym mappings and the record store stay local; nothing per star of the sealed split is
  published.
- **Phase 3 (TESS) is closed**, evaluated on 2026-12-22. Outcome: adopt arm B, for both methods (tess-0 and tess-4).
  Paper: [doi:10.5281/zenodo.25536880](https://doi.org/10.5281/zenodo.25536880), the same files in
  [docs/zenodo-phase3-0.1.0/](docs/zenodo-phase3-0.1.0/).
- **Phase 4 (Gaia DR4) is closed**, 2026-12-24. Gaia could judge 5 of 21 (tess-0) and 4 of 14 (tess-4) shortlisted
  candidates and supports all of them; all are confirmed planets, and the 4 are on stars of the 5. False support: 2 of 39
  and 2 of 33 judged nulls. Counts only, the evaluation field stays sealed
  ([results/phase4-sealed-gaia-dr4.md](results/phase4-sealed-gaia-dr4.md)).
- **The whole pilot in one paper**, Phase 4 included: [doi:10.5281/zenodo.25598359](https://doi.org/10.5281/zenodo.25598359), the same
  files in [docs/zenodo-summary-0.1.0/](docs/zenodo-summary-0.1.0/), figures by `scripts/zenodo-summary.py`.
- **Pilot status:** Phases 1–4 are closed. The sealed evaluation fields remain sealed; no result is a planet claim.
  The next step is an independently sampled Phase 5, planned in [docs/phase5-plan-simplified-2026-12-26.md](docs/phase5-plan-simplified-2026-12-26.md).

## Environment

Python 3.13 with [uv](https://docs.astral.sh/uv/); `uv.lock` pins every package. Numeric results are reproducible only
in this pinned environment, so every manifest records it:

```
uv sync --locked
uv run pytest
uv run transitsieve env     # Python, every dependency, numpy's and scipy's wheels and BLAS/LAPACK, the lock's SHA-256
```

New dependencies only after asking: the list in `pyproject.toml` is the one the implementation plan names.

Runs keep to the machine's limits (`src/transitsieve/limits.py`): `analyse`, `evaluate` and `dossiers` use half the
cores and 80 % of their time, at nice 10. On a machine whose owner lifts that, `TRANSITSIEVE_UNLIMITED=1` gives every
core and `TRANSITSIEVE_CPU_SHARE` the share of their time. A run split across machines comes back into one store with
`scripts/merge-records.py`, which refuses a record that differs from one held.

## Arm B's model access

Arm B calls its model through FORUM's model process over MCP, the layer arm C's runs use, on the access chosen on
FORUM's page: an administrator's calls take the installation's providers, anyone else's their own API key (FORUM's
settings, "My model access"). transitsieve holds no provider credential; it signs in to FORUM once (`forum sign-in`)
and the room named in the run file holds arm B's task, whose pictures are the plot sheets it sends:

```
uv run transitsieve forum sign-in forum --endpoint https://<forum>/api/mcp
uv run transitsieve rank-b --config config/arm-b-<run>.toml --estimate   # the worst case, no call
uv run transitsieve rank-b --config config/arm-b-<run>.toml
```

The run file names a price table (`[[price]]` with source and date); at the first start it is held to FORUM's list
price of the model. The estimate gives both caps: the run's own (`cap_usd`) and what FORUM books against the
connection's daily cap, set on FORUM's consent page (every call's worst case in whole cents). A task holds at most 200
pictures, so the pool is a seeded sample of at most 198 dossiers beside the two anchors. A subscription's sign-in on
FORUM works too; FORUM's providers page and the estimate say so first: its calls are not billed per token, the ledger
books them at the price table, and no usage export reconciles them.

## Optional CUDA period search

On a Linux host with an NVIDIA GPU (compute capability 7.0 or newer), a compatible CUDA toolkit
and driver, build the library in the project's Python environment, then select it for an analysis:

```bash
bash scripts/build-cuda.sh
uv run transitsieve analyse --backend cuda --method config/method-kepler-5.toml --stars 7826620
TRANSITSIEVE_TEST_CUDA=1 uv run pytest -q tests/test_cuda.py
```

The build targets the visible GPU by default. For the GTX 1660 Ti use `CUDA_ARCH=sm_75` to build
without device access. Extra arguments go to nvcc, e.g. `-ccbin /usr/bin/g++-13.4`.

CPU is the default. CUDA runs one analysis worker on the first visible GPU and batches periods within
the device's available memory. Select a device with `CUDA_VISIBLE_DEVICES`. Preprocessing, masking
between passes and candidate measurements run on the CPU. Both backends use the method's original
grid and share the analysis records and resume logic. Use `--replay` to check a finished task again.
`StarAnalysis` provenance records the backend on first write. Compare elapsed wall time for GPU runs,
as process CPU seconds exclude time spent executing on the GPU.

On 2026-12-12 a GTX 1660 Ti replayed KIC 7826620 (DR25, `kepler-4`) in 104.6 s through the
analysis CLI. It reproduced the stored CPU result across 371,174 trial periods, seven passes and
three signals, with matching record digests. The original task recorded 2,084.9 s wall time on
`lux27`. This comparison is for one star; batch throughput depends on the number of CPU workers.

## Layout

```
src/transitsieve/
  archive/    MAST queries, wget-script slices, cache, manifest      (T1)
  analysis/   preprocessing, detrending, BLS sieve, measurements      (T2)
  controls/   inversion, scrambling, injections                       (T3)
  records/    JSON Lines store, keys, digests, journal, replay        (T4)
  dossier/    Markdown dossiers, plot sheets, leakage checks          (T5)
  evaluate/   matching, recovery, intervals, review yield, ledger     (T6)
  arms/       arm A (score), arm B (groups and merge, through FORUM)   (T7)
  forum/      MCP client for FORUM and FILES                          (T8)
  batch/      the batch orchestrator and its journal                  (T8)
  cli.py      transitsieve <command>
  phase2/     the draw, the budget check, the decision, the evaluation  (Phase 2)
config/            method versions, run files of the arms and batches, price tables, the secret file's template
preregistrations/  <phase>/<date>.md, frozen before each phase's sealed data is touched
reviews/           the exported review rooms before each freeze
results/           Phase 1: the sealed split, aggregates only
phase2/            Phase 2: the run log, the rooms of arm C, the result (aggregates only)
docs/              the Zenodo bundle of Phase 2: paper, figures, run summary
scripts/           power analysis, room export, the bundle's figures
tests/
```

Archive files (`cache/`), run outputs (`runs/`), the sealed ledger (`sealed/`) and secrets stay out of the repository.

## Licence

MIT, see `LICENSE`. The CUDA adaptation of Astropy BLS includes its BSD-3-Clause notice in `src/transitsieve/analysis/bls.cu`.
