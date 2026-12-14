# Evidence from a clean checkout of 53d0bbd (review 2, items 9, 10 and 12)

Review 2 (`reviews/2026-12-14-kepler-5-followup/record/`) did not accept the earlier test log. That log
was run at `edef683` with untracked files in the tree. This file and the log beside it answer those items.
They were produced on 2026-12-14/15 on the same machine as the sealed analysis.

## The checkout

```
git worktree add --detach /media/data/programming/transitsieve-clean-53d0bbd 53d0bbd
cd /media/data/programming/transitsieve-clean-53d0bbd
git status --porcelain --ignored          # empty: nothing untracked, nothing ignored
uv sync --frozen --offline --link-mode=copy
CUDA_ARCH=sm_75 bash scripts/build-cuda.sh
```

The worktree has its own `.venv`, built from the committed `uv.lock`, and its own `bls.so` built from the
committed `bls.cu`. The untracked files of the main checkout are not in it (`prepared.py`, `profile.py`,
`trace.py`, the hardware config). `scripts/build-cuda.sh` is not executable in git, so it was run through
`bash`.

`git status --porcelain` was empty before the tests and again after them.

## Items 9 and 12: the whole suite with CUDA

Log: `pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt` (its header records the commit,
the worktree, the empty status and the command).

```
TRANSITSIEVE_TEST_CUDA=1 taskset -c 7 uv run --frozen --offline pytest -v -rs
154 passed in 397.03s, exit 0
```

The golden tests of kepler-1 to kepler-5 pass, and so do the CUDA end-to-end checks of kepler-5 and kepler-6.
Nothing was skipped.

## Item 10: the hashes against the provenance note

SHA-256 in the clean checkout, compared with `provenance/phase1-sealed-kepler-5.md`:

| File | In the checkout | In the provenance note |
|---|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` | same |
| `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | same |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` | same |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` | same |

The sealed run logs in `cache/logs/` (not committed) still have the hashes the note gives:

| Log | SHA-256 |
|---|---|
| `analyse-phase1-sealed-k5-gpu.txt` | `ce006734d157bb0c7228438b24634eff6246d434982d6fe06c73ab8a052e6b3d` |
| `controls-phase1-sealed.txt` | `757f18f58bf1a56ce753e041bbeaedd10d6d47c87fe4ec22124ceed675a02346` |
| `analyse-phase1-sealed-k5-gpu-controls.txt` | `7a9e7bc21a913ed8a3642b833c4eac36dcaf29f402e0837ec20f62f461ec6c97` |

## The kernel

The `bls.so` built in the clean checkout has the SHA-256
`fdd77ccd7da6a755534e055a90cbc52dc18d5b876bf145ec5e720f33660c3f47`. The library the sealed analysis
ran with has `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`. The file is not
byte-reproducible, as the provenance note says.

Their device code is identical. The output of `cuobjdump -sass` and `cuobjdump -ptx` of both libraries
matches line for line, once the header lines that name the file are left out:

| | Lines | SHA-256 of the filtered output (both libraries) |
|---|---|---|
| SASS | 2,517 | `5d006754a60346068e144b07f8c027dfa711d2507b8639f20e12adb548110773` |
| PTX | 1,006 | `ab1936c4104916347376ca0ea8f9d8ab5c37fdb025275be1ef9c10065148ea07` |

The filter is:

```
cuobjdump -sass bls.so | grep -v "Fatbin\|^\s*$\|code for\|arch =\|identifier\|EF_CUDA\|host =\|compile_size"
cuobjdump -ptx  bls.so | grep -v "Fatbin\|identifier\|arch =\|host =\|compile_size\|code for"
```

The toolchain was nvcc 13.5 (V13.5.79), driver 620.73.04, and a GTX 1660 Ti (sm_75).

## The tests did not use the sealed split

The suite does not read `cache/`, which was not in the worktree. The sealed labels were not read. The only
`evaluate` on the sealed split so far is the refused one in `cache/logs/evaluate-phase1-sealed-k5.txt`
("refused: no review assent for kepler-5 with this method file").
