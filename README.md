# transitsieve

> **Pre-alpha, a test project.** Under active development: commands, records and results change without notice.
> Nothing here is a scientific result yet, and no signal it finds is a planet claim.

A calibrated exoplanet transit search with Kepler, TESS and Gaia. It fetches light curves from the archives, sieves
them for periodic dips, writes a pseudonymous dossier with plot sheets for every signal, and measures whether a
low-cost model, alone or at a FORUM table, improves the shortlist a person inspects. A separate evaluator holds the
answers (planets, eclipsing binaries, injected signals) and scores the rankings against them.

The plans are in the [phi-spaces repository](https://github.com/jeamy/phi-space):

- the pilot: what is measured and why, [docs/exoplanet-transit-search-plan-2026-12-05.en.md](https://github.com/jeamy/phi-space/blob/master/docs/exoplanet-transit-search-plan-2026-12-05.en.md);
- the implementation plan: milestones T0 to T11 of this repository, [docs/transitsieve-implementation-plan-2026-12-05.en.md](https://github.com/jeamy/phi-space/blob/master/docs/transitsieve-implementation-plan-2026-12-05.en.md).

Where the two disagree, the pilot plan's science wins.

**State** (2026-12-13):

- Done: T0 (environment), T1 (archive worker), T2 (analysis worker, method versions `kepler-0` to `kepler-6` in
  `config/`), T3 (inverted and scrambled controls, injections), T4 (records), T5 (dossiers and plot sheets) and T6
  (the evaluator: strict matching, eligibility, losses by stage, Clopper-Pearson and Wilson intervals, the DR25
  pipeline's own recovery beside it).
- Phase 1 runs on 5,000 stars (`config/sample-phase1.toml`), one curve a star, split by star into development,
  threshold, sealed and reserve; the split is in the sealed ledger.
- The threshold split is measured at SDE 10, 9.5 and 9.0. None reaches the preregistered 85 % strict INJ1 recovery
  (142, 145 and 146 of 175 trains); `kepler-5` (9.5) is taken, because 9.0 gains one train and costs 28 more controls
  with a signal.
- The development split with `kepler-5` is done (2,248 curves and 449 controls, finished on the GPU with
  `analyse --backend cuda`): 449 of 514 INJ1 trains strictly (87.4 %, Clopper-Pearson 84.2–90.1 %); DR25's pipeline
  recovers 464 of the same trains. 229 of the 449 controls carry a signal.
- `transitsieve report` writes the operator's page of the development and threshold splits (each signal's plot sheet
  as WebP; known objects found and missed, signals without a catalogue entry). The page is for the operator only.
- Next: the sealed split behind `evaluate --open`, then arms A and B (T7).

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
config/            method versions, price tables, the secret file's template
preregistrations/  <phase>/<date>.md, frozen before each phase's sealed data is touched
tests/
```

Archive files (`cache/`), run outputs (`runs/`), the sealed ledger (`sealed/`) and secrets stay out of the repository.

## Licence

MIT, see `LICENSE`. The CUDA adaptation of Astropy BLS includes its BSD-3-Clause notice in `src/transitsieve/analysis/bls.cu`.
