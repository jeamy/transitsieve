# The blind comparison and the final round

After both tables finished, each model compared the two documents without knowing which table wrote which (labels X and Y). The document most of them preferred became the base; points of the other one were put to the final round.

Outcome: base **table B**, preferred by 2 of 3; final round: 3 of 3 points agreed, accepted: False; result: table B version 12.

| Table | Rounds | Tokens | Cost | Ended by | Accepted by the table | Approvals |
|---|---|---|---|---|---|---|
| A | 0 | 637,291 | $2.5761 | checks | no | 0 |
| B | 2 | 689,326 | $3.3403 | budget | no | 0 |

## Each model's comparison

**2026-12-14 21:04:36 CET** · M2 (openai/gpt-6.2-sol) prefers **table B**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | It covers more of the requested review, including the worker stages, CUDA kernel, and Astropy adapter that X explicitly leaves unread. Both disclose what they could not verify. |
| 2 | Every statement that rests on a source names that source. | table A | Its finding tables put the source beside each observation, making individual claims easier to audit. That does not make every inference sound. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | It names the decisions that matter before opening—authorization, eligibility, matching policy, threshold, and backend—and gives a recommendation for each. |
| 4 | Every finding names a file and, where it can, a line or function in the repository at b29a150 | table A | It gives function names and line ranges more consistently, especially for the worker and CUDA kernel. |
| 5 | No claim about the code without having read it in the repository | table B | It draws a clearer line between source read, tests inspected, and behavior verified. Y overstates what static inspection establishes about CUDA parity and dossier publication. Neither document’s reading claims can be independently verified from the supplied text. |
| 6 | The preregistration's measures, targets and eligibility match what the evaluator computes | table B | It identifies the missing-geometry exception, the use of prepared-series noise and sampling, and the difference between the identical-population DR25 comparator and the other benchmarks. Both correctly treat the 80% target and 30-train minimum as report interpretation rules, not evaluator flags. |
| 7 | The sealed guard cannot be passed without ReviewAssent and the recorded preregistration hash | table B | Both trace the two mandatory record checks on the reviewed CLI path. X also distinguishes those checks from what they do not establish: that the running build is the one reviewed, that it matches the preregistered evaluator, or that the opening can happen only once. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both give a binary verdict, but X’s REQUIRED CHANGES follows from its findings and gives concrete locations and reasons. Y grants ASSENT while leaving material pre-opening checks to the operator. |

**2026-12-14 21:04:37 CET** · M3 (anthropic/claude-opus-5-5) prefers **table B**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table B | Both name what they leave out (external plan, git history, GPU execution). Y also lists, file by file, which analysis files and test lines it did not read, and turns each gap into an action. X leaves seven test files unread, says so, and still assents. |
| 2 | Every statement that rests on a source names that source. | table A | Every finding row in X has a "Source read" column, and each hash cites its script. Y cites sources too, but some of its own statements disagree: its "Evidence still needed" asks for an evaluator-digest RUN that its Preregistration section already performed. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | Y's open-decision table is honest and puts the real decisions in the open: who authorizes and consumes the single opening, the eligibility wording, the backend choice, the threshold override. X's three open decisions are minor, and the structural guard question does not appear at all. |
| 4 | Every finding names a file and, where it can, a line or function in the repository at b29a150 | table A | X gives file, function and line ranges almost everywhere. Y often names sections and functions without line numbers, especially in the evaluator section. |
| 5 | No claim about the code without having read it in the repository | table B | Y makes claims only about files it lists as read, and states which lines it skipped. X reports "ok" for very large stretches of code (bls.cu, the warp logic, the whole pipeline) in uniform summary rows. Its reading depth is hard to check, and some details look reconstructed. |
| 6 | The preregistration's measures, targets and eligibility match what the evaluator computes | table B | Y finds concrete mismatches between the preregistration and the evaluator. The a/R* cut is applied only when i_dor is given. Expected SNR uses noise from the prepared series. The evaluator reports three DR25 comparators where the text names one. The repeat-run clause conflicts with the single opening. X declares full agreement without examining these points. |
| 7 | The sealed guard cannot be passed without ReviewAssent and the recorded preregistration hash | table B | Y shows that the guard only checks that the commit field is non-empty, never compares it with the running build or the evaluator digest before workers start, and does not enforce a single opening. X confirms only that the two records are formally required. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both end in a valid binary verdict. Y's REQUIRED CHANGES is concrete, gives file and reason for each item, and lays out a path to ASSENT. X's ASSENT rests on a guard that does not enforce the single opening. |

Points it would take over from the other document:

- {"table": "A", "from": "s9", "fromTitle": "Verdict", "into": "s9", "intoTitle": "Verdict", "text": "Gives exact values for the ReviewAssent and Preregistration records, including the computed preregistration file SHA-256 238a626b…"}
- {"table": "A", "from": "s2", "fromTitle": "Method file", "into": "s2", "intoTitle": "Method file", "text": "Hashes all seven method files (kepler-0..6) in a rollback table, which proves the versions are preserved rather than merely listed"}
- {"table": "A", "from": "s3", "fromTitle": "Analysis worker and the CUDA backend", "into": "s3", "intoTitle": "Analysis worker and the CUDA backend", "text": "Covers the whole analysis worker function by function with line ranges (read, prep, variability, measure, bls.cu, astropy_cpu), which could close Y's blocking item 11"}
- {"table": "B", "from": "s5", "fromTitle": "Evaluator and the sealed guard", "into": "s5", "intoTitle": "Evaluator and the sealed guard", "text": "Analyses the guard's gaps: no commit binding, no evaluator-digest check before workers start, no single-opening claim"}
- {"table": "B", "from": "s6", "fromTitle": "Preregistration", "into": "s6", "intoTitle": "Preregistration", "text": "Lists concrete text discrepancies between the preregistration and the evaluator (missing geometry, prepared-series SNR, three DR25 comparators, the repeat-run clause)"}
- {"table": "B", "from": "s6", "fromTitle": "Preregistration", "into": "s8", "intoTitle": "Risks and open points", "text": "Sets out the order of operations for re-pinning the evaluator digest and the preregistration hash after edits"}

**2026-12-14 21:05:06 CET** · M1 (google/gemini-4-neon) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | X actually reads and reviews every subsystem required by the brief (including all `src/transitsieve/analysis/` stages and `bls.cu`) and clearly names what it leaves out, whereas Y leaves most of `src/transitsieve/analysis/` unread and has internal contradictions where later sections claim work is unfinished that earlier sections already completed. |
| 2 | Every statement that rests on a source names that source. | table A | X systematically cites file, function/line, and `script:` hashes in every finding table, whereas Y leaks an internal forum reference (`thread #41a6`) in `Verdict` and has stale cross-references in `Risks and open points`. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | Y surfaces more substantive pre-freeze policy decisions (such as host/injection assignment priority, INJ3 eligibility component order, missing-geometry handling, and backend selection) with a concrete recommendation for each. |
| 4 | Every finding names a file and, where it can, a line or function in the repository at b29a150 | table A | X consistently applies a `file:function/line` convention across every finding table, whereas Y omits specific file/line targets in places (e.g., `Verdict` item 12). |
| 5 | No claim about the code without having read it in the repository | table A | Both documents are disciplined about not claiming what they did not read, but X is internally consistent throughout, whereas Y's `Risks and open points` and `Verdict` contradict its own `Preregistration` and `Reproducibility` sections on what was already inspected and hashed. |
| 6 | The preregistration's measures, targets and eligibility match what the evaluator computes | table B | Y catches real subtleties between `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/`—missing `i_dor`/`i_ror` handling in `physical`, prepared-series noise/sampling in `assess`, the three DR25 comparators in `dr25_reference`, and the tension between repeat-run reproducibility and single opening—which X glosses over. |
| 7 | The sealed guard cannot be passed without ReviewAssent and the recorded preregistration hash | table B | Both verify that `guard` requires `ReviewAssent` and the `Preregistration` hash, but Y goes further to identify that `guard` does not compare `commit` to the running build, does not check `evaluator_digest()` before workers run, and does not enforce single-opening consumption. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table A | Both give a clean binary verdict, but X's verdict is self-contained and actionable as-is, whereas Y's `REQUIRED CHANGES` includes meta-items (#11, #12) asking reviewers to finish reading code Y did not read. |

Points it would take over from the other document:

- {"table": "A", "from": "s3", "fromTitle": "Analysis worker and the CUDA backend", "into": "s3", "intoTitle": "Analysis worker and the CUDA backend", "text": "Complete static audit of all `src/transitsieve/analysis/` stages (`read.py`, `prep.py`, `variability.py`, `measure.py`, `run.py`, `timing.py`) and the CUDA kernel (`bls.cu` vs. `astropy_cpu.py`) instead of leaving them unread."}
- {"table": "A", "from": "s2", "fromTitle": "Method file", "into": "s2", "intoTitle": "Method file", "text": "Full SHA-256 verification of all seven method files (`kepler-0` through `kepler-6`) and computation of the exact `Preregistration` file SHA-256 (`238a626b...`) needed for `RecordStore`."}
- {"table": "A", "from": "s9", "fromTitle": "Verdict", "into": "s9", "intoTitle": "Verdict", "text": "Internally consistent cross-references and a self-contained verdict with no stale review-todo items or leaked forum thread references."}
- {"table": "B", "from": "s5", "fromTitle": "Evaluator and the sealed guard", "into": "s5", "intoTitle": "Evaluator and the sealed guard", "text": "Deeper sealed-guard audit showing that `guard` does not compare `ReviewAssent.commit` against the running build, does not verify `evaluator_digest()` before worker launch, and does not enforce single-opening consumption, plus analysis of host/injection assignment competition and INJ3 component order."}
- {"table": "B", "from": "s6", "fromTitle": "Preregistration", "into": "s6", "intoTitle": "Preregistration", "text": "Sharper preregistration-to-evaluator cross-check catching missing-geometry handling in `physical`, prepared-series SNR denominator effects in `assess`/`noise_at_duration`, the three DR25 comparators in `dr25_reference`, and the conflict between repeat-run reproducibility and single opening."}
- {"table": "B", "from": "s7", "fromTitle": "Reproducibility", "into": "s7", "intoTitle": "Reproducibility", "text": "Catching that `tests/test_cuda.py:test_masked_passes_on_kepler_fixture` (line 38) tests `config/method-kepler-6.toml` rather than `config/method-kepler-5.toml`, and noting that `cuda.py` records no hash of `bls.so`."}

## The final round

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #f4fb · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Gives exact values for the ReviewAssent and Preregistration records, including the computed preregistration file SHA-256 238a626b…

(take-over: section "Verdict" of table A version 10 into s9)

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #1cc7 · round 0

> Take over from the other document, section "Method file", into the section "Method file": Hashes all seven method files (kepler-0..6) in a rollback table, which proves the versions are preserved rather than merely listed

(take-over: section "Method file" of table A version 10 into s2)

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #b460 · round 0

> Take over from the other document, section "Analysis worker and the CUDA backend", into the section "Analysis worker and the CUDA backend": Covers the whole analysis worker function by function with line ranges (read, prep, variability, measure, bls.cu, astropy_cpu), which could close Y's blocking item 11

(take-over: section "Analysis worker and the CUDA backend" of table A version 10 into s3)

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #f4fb · #a301 · round 0

> Include the exact record values only after checking them against the guard at `b29a150` and citing the RUN for the full preregistration SHA-256; label them as expected values, not issued assent.

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #1cc7 · #17d0 · round 0

> A seven-file hash table fingerprints the pinned snapshot but does not prove preservation; compare each file against a cited pre-freeze baseline and report any differences.

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #b460 · #3081 · round 0

> Incorporate the function-level review with pinned file and line citations; close item 11 only if that evidence addresses the blocker, and keep source inspection distinct from executed CUDA–Astropy parity tests.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #f4fb · #58d6 · round 0

> Including the exact ReviewAssent and Preregistration record values (with the computed preregistration SHA-256 cited to its RUN) makes the Verdict concrete and directly supports the sealed-guard criterion.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #1cc7 · #f4cc · round 0

> A rollback table with SHA-256 hashes for all seven method files (kepler-0..6) proves the earlier versions are preserved verbatim rather than merely listed.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #b460 · #a6fd · round 0

> Adding the function-by-function coverage with line ranges for read, prep, variability, measure, bls.cu, and astropy_cpu satisfies the brief's analysis-worker scope and closes blocking item 11.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #f4fb · #3b8d · round 0

> Exact ReviewAssent and Preregistration record values make criterion 7 auditable. Take them over only if each value, including the preregistration SHA-256 238a626b…, is cited to a RUN script id or to the file and line it was read from at b29a150. Any value that was not recomputed should be marked unverified.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #1cc7 · #1963 · round 0

> A hash table for kepler-0..6 proves the rollback versions are preserved rather than merely listed. Take it over with full SHA-256 values from a cited RUN at b29a150. It should also state whether method-kepler-6.toml exists and how it relates to the kepler-5 freeze, which settles #7432.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #b460 · #b6b3 · round 0

> Function-by-function line ranges satisfy criteria 4 and 5 and could close blocking item 11. Merge only the ranges someone actually read at b29a150. Item 11 should be dropped only if the coverage includes the cuda.py/bls.cu-vs-Astropy comparison points. Otherwise item 11 stays as a REQUIRED CHANGE with its remaining gap named.
