# transitsieve

> **Pre-alpha, a test project.** Under active development: commands, records and results change without notice.
> Nothing here is a scientific result yet, and no signal it finds is a planet claim.

A calibrated exoplanet transit search with Kepler, TESS and Gaia. It fetches light curves from the archives, sieves
them for periodic dips, writes a pseudonymous dossier with plot sheets for every signal, and measures whether a
low-cost model, alone or at a FORUM table, improves the shortlist a person inspects. A separate evaluator holds the
answers (planets, eclipsing binaries, injected signals) and scores the rankings against them.

The plans are in the phi-spaces repository:

- the pilot: what is measured and why, `docs/exoplanet-transit-search-plan-2026-12-05.en.md`;
- the implementation plan: milestones T0 to T11 of this repository, `docs/transitsieve-implementation-plan-2026-12-05.en.md`.

Where the two disagree, the pilot plan's science wins.

**State:** T0 (environment), T4 (records) and T1 (archive worker) done. `transitsieve fetch catalogs --scripts`,
`fetch sample`, `fetch lc`, `fetch verify` fetch the target lists and the 40-star test sample with its light curves
into `cache/`; analysis (T2) is next.

## Environment

Python 3.13 with [uv](https://docs.astral.sh/uv/); `uv.lock` pins every package. Numeric results are reproducible only
in this pinned environment, so every manifest records it:

```
uv sync --locked
uv run pytest
uv run transitsieve env     # Python, every dependency, numpy's and scipy's wheels and BLAS/LAPACK, the lock's SHA-256
```

New dependencies only after asking: the list in `pyproject.toml` is the one the implementation plan names.

## Layout

```
src/transitsieve/
  archive/    MAST queries, wget-script slices, cache, manifest      (T1)
  analysis/   preprocessing, detrending, BLS sieve, measurements      (T2)
  controls/   inversion, scrambling, injections                       (T3)
  records/    JSON Lines store, keys, digests, journal, replay        (T4)
  dossier/    Markdown dossiers, plot sheets, leakage checks          (T5)
  evaluate/   matching, recovery, intervals, review yield, ledger     (T6)
  arms/       arm A (score), arm B (model groups and merge)           (T7)
  forum/      MCP client for FORUM and FILES                          (T8)
  batch/      the batch orchestrator and its journal                  (T8)
  cli.py      transitsieve <command>
config/            method versions, price tables, the secret file's template
preregistrations/  <phase>/<date>.md, frozen before each phase's sealed data is touched
tests/
```

Archive files (`cache/`), run outputs (`runs/`), the sealed ledger (`sealed/`) and secrets stay out of the repository.

## Licence

MIT, see `LICENSE`.
