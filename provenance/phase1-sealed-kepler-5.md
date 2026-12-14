# Provenance of the sealed split's analysis: Phase 1, kepler-5

14 December 2026. This answers item 10 of the review of 2026-12-14 (`reviews/2026-12-14-kepler-5`): "record a
SHA-256 of `bls.so`, or of `bls.cu` plus its build inputs". The run itself records only the method file's SHA-256.

The note records the build and the kernel that wrote the sealed split's analysis records. It changes no code, so the
code that wrote those records stays the code under review. Nothing here comes from a sealed label: only task counts,
times, hashes and the machine.

## The runs

All three ran on the owner's workstation with the cache in `cache/`.

| Run | Command | Ended | Tasks | Failed | Log SHA-256 |
|---|---|---|---|---|---|
| Analysis | `transitsieve analyse --cache cache --backend cuda --method config/method-kepler-5.toml --sample phase1 --split sealed` | 2026-12-14 17:36 CET (wall 65,972 s) | 896 | 62 | `ce006734d157bb0c7228438b24634eff6246d434982d6fe06c73ab8a052e6b3d` |
| The controls' curves | `transitsieve controls --cache cache --config config/sample-phase1.toml --sample phase1 --split sealed` | 2026-12-14 05:32 CET | inv 75, scr1 21, scr2 30, scr3 24 | | `757f18f58bf1a56ce753e041bbeaedd10d6d47c87fe4ec22124ceed675a02346` |
| The 62 controls again | the analysis command above, unchanged | 2026-12-14 18:36 CET (wall 3,559 s) | 62 (834 done before) | 0 | `7a9e7bc21a913ed8a3642b833c4eac36dcaf29f402e0837ec20f62f461ec6c97` |

- **Why 62 failed.** The control curves of the sealed stars had never been generated. All 62 tasks failed with
  "no … control of …: run `transitsieve controls` first", and none wrote a record.
- **How they were mended.** The controls were generated while the analysis was running. The 62 tasks then ran again,
  without a failure.
- **The analysis started** on 2026-12-13 at about 23:16 CET, wall time back from its end. The checkout was then at
  `4473887` (2026-12-13 23:14:29), the last commit before it.
- **Logs.** They stay in `cache/logs/` and are not committed: they name the sealed stars. Only their hashes are
  recorded here.

## The code

- **Code under review.** `git diff --stat 7182732 HEAD -- src/transitsieve/analysis src/transitsieve/records uv.lock
  pyproject.toml scripts/build-cuda.sh config/method-kepler-5.toml` is empty at `f2e1471`.
- **What changed after the runs.** Nothing that analyses, records or builds. The later commits changed only the
  README, the preregistration, the review record and `src/transitsieve/evaluate/`, which judges the records and does
  not write them.

| File | SHA-256 |
|---|---|
| `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |
| `src/transitsieve/analysis/bls.cu` (last changed in `5bce672`) | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |
| `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |
| `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |

## The kernel

The library the runs loaded is `.venv/lib/transitsieve/bls.so`.

- **Identity.** Built 2026-12-12 18:01 CET, unchanged since, before any of the runs. SHA-256
  `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.
- **Toolchain.** nvcc 13.5 (V13.5.79); driver 620.73.04; NVIDIA GeForce GTX 1660 Ti (sm_75); Python 3.13.18.
- **A rebuild does not reproduce the file byte for byte.** Two builds of the same source with the same flags gave
  two different SHA-256 values, so the file hash alone cannot tie the library to `bls.cu`.
- **The code inside the library does.** It was compared with `cuobjdump`:

  | Build of today's `bls.cu` | Machine code (SASS) | PTX |
  |---|---|---|
  | `nvcc -O3 --fmad=false -arch=sm_75 --shared -Xcompiler=-fPIC` | identical to `bls.so`'s | identical to `bls.so`'s |
  | the build script's default `-arch=native` | identical to `bls.so`'s | none embedded |

  The library was built from today's `bls.cu` with `CUDA_ARCH=sm_75`. On this card the SASS is what runs.

## The backend against the reference

- **The path.** The runs used `--backend cuda`: the whole period grid on CUDA (`analysis/cuda.py`), not the banded
  backend of `analysis/backends/cuda_bls.py`.
- **Parity on the open splits.** Before the sealed run, the threshold split and a development panel were analysed on
  both backends. Every CUDA record had the payload of the Astropy record (`RecordStore.put` returned "exists", no
  `DigestConflict`).
- **Parity in the tests.** `TRANSITSIEVE_TEST_CUDA=1 pytest tests/test_cuda.py` passed at `b29a150` (4 tests). The
  log of the whole suite with CUDA at the commit of the follow-up review is in `reviews/`.

## How to check it again

```
sha256sum .venv/lib/transitsieve/bls.so src/transitsieve/analysis/bls.cu scripts/build-cuda.sh uv.lock config/method-kepler-5.toml
nvcc -O3 --fmad=false -arch=sm_75 --shared -Xcompiler=-fPIC src/transitsieve/analysis/bls.cu -o /some/where/bls.so
cuobjdump -sass /some/where/bls.so | sha256sum; cuobjdump -sass .venv/lib/transitsieve/bls.so | sha256sum
cuobjdump -ptx  /some/where/bls.so | sha256sum; cuobjdump -ptx  .venv/lib/transitsieve/bls.so | sha256sum
```
