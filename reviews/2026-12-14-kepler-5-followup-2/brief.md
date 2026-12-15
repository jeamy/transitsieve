# Brief of the second follow-up review of kepler-5

This is the text given to the FORUM room `transitsieve-review-kepler-5-3` as its task, with its criteria. The
repository is pinned to the commit named in the room.

## Brief

This is the second follow-up code review before freeze of the transitsieve method version kepler-5, at the commit
pinned in this room. It is narrow: it decides only the required changes left open by the previous review.

**The previous review.** It ran at `53d0bbd1d767`. Its record is in `reviews/2026-12-14-kepler-5-followup/record/`:
read `result.md`, section "Verdict", and `notes.md`. It ended with REQUIRED CHANGES:

1. no CUDA test log at the pinned commit from a clean tree (item 9, and item 12 through it);
2. the hashes of `scripts/build-cuda.sh` and `uv.lock` not yet compared with `provenance/phase1-sealed-kepler-5.md`
   (item 10);
3. carrying over the blocking findings of its item 11 and item 12 sections.

It found items 1 to 8 and 11 resolved, and no code defect. This review does not reopen them, unless the code they
rest on changed after `53d0bbd1d767`.

If all three are resolved, the verdict is ASSENT for the pinned commit, and kepler-5's sealed Phase 1 split may then
be opened once by `transitsieve evaluate --open`.

**Required change 1 (the clean log).** Read:
- `reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md`;
- `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-53d0bbd1d7672c37dda5d3dd2699dac8dcd1e833-clean.txt`.

Check that the log's header names `53d0bbd1d767` and an empty `git status --porcelain`, and that it ends with 154
passed and exit 0. Check that it holds the golden tests of kepler-1 to kepler-5 and the CUDA checks, and that
nothing is skipped.

**Required change 2 (the hashes).** Recompute the SHA-256 at the pinned commit of these files:
- `config/method-kepler-5.toml`;
- `src/transitsieve/analysis/bls.cu`;
- `scripts/build-cuda.sh`;
- `uv.lock`.

Compare them with `provenance/phase1-sealed-kepler-5.md`. Read the kernel comparison in `clean-checkout.md`.

**Required change 3.** State whether the previous review's item 11 and item 12 sections record a blocking finding.
If they record none, the entry falls away.

**Nothing in the build changed.** The commits after `53d0bbd1d767` add files under `reviews/` only. Show this at
the pinned commit: recompute the evaluator digest, which is the first 12 hex digits of SHA-256 over each
`src/transitsieve/evaluate/*.py`, in sorted order, each as name + NUL + bytes. It must be `3b2e054370fe`, the value
`preregistrations/phase1/2026-12-14.md` fixes. Also compare the hashes of required change 2 with the provenance note.

**What the result is.** A review document that ends with one of:
- **ASSENT**, naming the pinned commit;
- **REQUIRED CHANGES**, each concrete, with file and reason.

**What the room never sees.** Sealed labels. A finding that does not block is listed apart and does not withhold
assent. The non-blocking findings of the previous review (N4-a, N11-a to N11-e, N12-a) stay as they are.

## Criteria

1. Each of the previous review's required changes 1 to 3 is named, with resolved or not resolved and the evidence for it
2. Every hash and the evaluator digest is recomputed at the pinned commit by a script whose result is cited
3. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
4. No claim about a file without having read it in the repository
5. The verdict is ASSENT or REQUIRED CHANGES, nothing in between
