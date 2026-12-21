# Brief of the follow-up review F1: the science path, the evaluator, the blinding

Task `review-phase3-f1` in the FORUM room `transitsieve-review-phase3`, at the commit pinned in the room.

## Brief

Follow-up F1 of the code review before freeze of transitsieve Phase 3 (brief: `reviews/2026-12-21-phase3/brief.md`;
first run: `reviews/2026-12-21-phase3/run-1/table-A.md`, `table-B.md`, `notes.md`). The first run ended at its token
budget. It found the five digests equal (both tables, `script:sd8908bb0` and `script:s171a9350`; recompute them once
here and cite the script) and no code defect, but left checks open. F1 closes the open checks of groups 1, 2 and 7;
F2, a separate task, closes the others. **Do not repeat what run 1 verified; close what it left open.** The changes
since run 1 (`git diff 36dc9a2940ba..<pin>`): `archive/tess_field.py` (`preregistered`), `cli.py`
(`--preregistration`), `tests/test_tess_field.py`, the draft preregistration, `reviews/`; the evaluator directories
did not change.

**1. The science path of tess-0 and tess-4.**
- tess-0 against kepler-5: table B compared them key by key (only mission adapters differ). Confirm that table
  against the files in one pass.
- tess-4 against tess-0: show, as text, that only the name, the comment and `sde_threshold` (11.0 against 9.5) differ.
- The Kepler path without the new keys: `analysis/read.py` `read_star` (line 62 on: `segment` defaults to "quarter",
  `quality_column` to `SAP_QUALITY`, `cadence_s` to none), `analysis/prep.py` (line 73: the window in cadences
  falls back to Kepler's), `analysis/run.py` (`load_method` line 37, `prepare_series` line 74, `analyse_star` line
  141). Cite the fallback branches.
- `analysis/bls.cu`: the trial-period mapping (one warp a period), the FP64 accumulation and reduction order, the
  tie rule. Judge whether they are consistent with the owner's parity statements in the brief; no logs are given.
- `analysis/trace.py` (`prefix` line 53, `run` line 74) with `analysis/run.py` lines 104–126: the replay served only
  the threshold rule on the development field. **The evaluation field is analysed by the full search, without
  `--traces`** (the draft's "The evaluation field", Order). So check the replay only for whether a higher threshold
  replayed from the lowest one's trace can differ from a full run (which would bear on the choice of tess-4), and
  that `--traces` is off by default.

**2. The evaluator and the sealed opening** (`evaluate_tess/run.py`, `evaluate/run.py`).
- Matching and eligibility: `evaluate/match.py` (`judge` line 62, `assign` line 82: tolerances and precedence),
  `evaluate/eligibility.py` (`assess` line 78: at least 3 observed events, expected SNR at least 10, duration at most
  30 h, with their inclusive bounds). These are the Kepler evaluator's, unchanged since Phase 2; cite the thresholds.
- `evaluate/run.py` `splits_of` (line 64) reads `SplitAssignment` (which split a star is in) from the sealed ledger
  before the claim. State whether that is a label in the draft's sense ("no label of the evaluation field is read
  before…") or the membership the split selection needs.
- One claim per sample, split and method: `claim_opening` writes `SealedOpening` with a fresh nonce;
  `records/store.py` `RecordStore.put` (line 146; `SealedLedger` inherits it) is write-once under a file lock and
  raises `DigestConflict` for a different payload. Confirm that a second claim, sequential or concurrent, fails.
- `build_differs` (`evaluate/run.py` line 83) and `preregistered_evaluator` (line 107; the regex reads only the row
  "Evaluator digest | `…`", the TESS one; the Kepler value stands in that row's text, not in a row of its own).
- The method check is the method's SHA-256 occurring in the draft: show that tess-0's and tess-4's SHA-256s each occur
  and that no other method file's does.
- The reference positive (strict on an injected train, or strict on a catalogue train of a confirmed-stratum star):
  where it is classified for the decision (`phase3/decide.py`, with `phase2/decide.py`).

**7. The blinding.** `tests/test_import_graph.py`: its guarded roots (`dossier`, `forum`, `batch`, `analysis`,
`arms`), the transitive walk (function-level imports included: `ast.walk`), and that `arms/b.py`'s new import
`phase3/budget.py` reaches only `records`. The `phase3` modules that read the sealed ledger import it inside
functions only; name their callers in `cli.py`.

The room never sees a label of the evaluation field (it is not drawn).

**Result.** A document that ends with **ASSENT** for groups 1, 2 and 7, naming the pinned commit, for tess-0 and
tess-4, or **REQUIRED CHANGES**, each concrete, with file and reason. An open check that cannot be closed from the
repository is a required change only if it names what is missing; non-blocking findings are listed apart.

## Criteria

1. Every finding names a file and a line or function at the pinned commit
2. No claim about the code without having read it at the pinned commit
3. The digests are recomputed once by a cited script
4. tess-4 against tess-0 and tess-0 against kepler-5 are shown as text, and the Kepler fallbacks are cited
5. The eligibility thresholds, the match tolerances and the opening's write-once claim are cited from the code
6. The import-graph test's roots and walk are cited, and the sealed-ledger callers named
7. Checks run 1 verified are not repeated beyond a citation
8. The verdict is ASSENT or REQUIRED CHANGES for groups 1, 2 and 7, nothing in between

## Outline

1. Scope and commit
2. Digests
3. The method files
4. The Kepler path, the kernel and the replay
5. Matching and eligibility
6. The sealed opening
7. The blinding
8. Non-blocking findings
9. Verdict
