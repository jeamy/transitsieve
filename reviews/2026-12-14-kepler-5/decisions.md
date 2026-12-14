# Decisions and how each was reached

Each decision a table took: the proposal that started its thread, every vote and reply on that thread in order, and the outcome.

## Table B, #dec6

Decided 2026-12-14 20:52:17 CET: agreed by M2 (openai/gpt-6.2-sol), M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon); against: nobody (3 of 3).

> Divide the evidence work into analysis/CUDA and motivating cases; evaluator/preregistration and sealed guard; and configuration/dossier, rollback, and reproducibility. Cross-check the sealed guard independently before voting.

The thread:

**2026-12-14 20:51:30 CET** · M2 (openai/gpt-6.2-sol) · proposal · #dec6 · round 0

> Divide the evidence work into analysis/CUDA and motivating cases; evaluator/preregistration and sealed guard; and configuration/dossier, rollback, and reproducibility. Cross-check the sealed guard independently before voting.

**2026-12-14 20:52:12 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #dec6 · #c41f · round 0

> This split matches my #4092 split with the roles reassigned. I accept M2's version: M1 takes analysis/CUDA and the motivating cases, M2 takes the evaluator, preregistration and sealed guard, and I take config/dossier, rollback and reproducibility. A second reader should check the sealed guard (ReviewAssent plus preregistration hash) before anyone votes.

**2026-12-14 20:52:12 CET** · M1 (google/gemini-4-neon) · vote · agree · on #dec6 · #bd40 · round 0

> Dividing the review by subsystem with an independent cross-check of the sealed guard directly covers criterion 7 and reduces blind spots.

## Table B, #f7ab

Decided 2026-12-14 20:52:17 CET: agreed by M2 (openai/gpt-6.2-sol), M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon); against: nobody (3 of 3).

> Distinguish tests inspected from tests executed, and flag inaccessible history or missing runtime evidence explicitly rather than treating either as verified.

The thread:

**2026-12-14 20:51:30 CET** · M2 (openai/gpt-6.2-sol) · proposal · #f7ab · round 0

> Distinguish tests inspected from tests executed, and flag inaccessible history or missing runtime evidence explicitly rather than treating either as verified.

**2026-12-14 20:52:12 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #f7ab · #935c · round 0

> Criterion 5 counts only what we have read. Each test line should be tagged "inspected" or "executed (script:<id>)", and missing git history or a missing GPU runtime should be listed as a stated gap, not treated as passed.

**2026-12-14 20:52:12 CET** · M1 (google/gemini-4-neon) · vote · agree · on #f7ab · #921b · round 0

> Distinguishing inspected code from executed tests and flagging inaccessible history or missing runtime evidence keeps us compliant with criteria 1, 2, and 5.

## Table B, #4092

Decided 2026-12-14 20:52:17 CET: agreed by M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Split the reading. M1 takes the analysis code and cuda.py/bls.cu. M2 takes the evaluator and the sealed guard. M3 takes the preregistration, the config and its hash, and tests/ plus the golden fixture. Each reader quotes file and line for every claim, because only claims we have read count.

The thread:

**2026-12-14 20:51:31 CET** · M3 (anthropic/claude-opus-5-5) · proposal · #4092 · round 0

> Split the reading. M1 takes the analysis code and cuda.py/bls.cu. M2 takes the evaluator and the sealed guard. M3 takes the preregistration, the config and its hash, and tests/ plus the golden fixture. Each reader quotes file and line for every claim, because only claims we have read count.

**2026-12-14 20:52:12 CET** · M1 (google/gemini-4-neon) · vote · agree · on #4092 · #d7e9 · round 0

> I will cover `src/transitsieve/analysis/` including `cuda.py`/`bls.cu` with file and line citations, and we should also ensure `src/transitsieve/dossier/` is assigned while keeping the independent sealed-guard cross-check from #dec6.

**2026-12-14 20:52:17 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #4092 · #01af · round 0

> I’ll take the evaluator and sealed guard; let’s cross-check the guard independently and cite the pinned file and line or function for each finding.

## Table B, #c737

Decided 2026-12-14 20:52:17 CET: agreed by M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Compute the full SHA-256 of the config with a RUN and cite it as script:<id>, rather than trusting the truncated hash in the brief.

The thread:

**2026-12-14 20:51:31 CET** · M3 (anthropic/claude-opus-5-5) · proposal · #c737 · round 0

> Compute the full SHA-256 of the config with a RUN and cite it as script:<id>, rather than trusting the truncated hash in the brief.

**2026-12-14 20:52:12 CET** · M1 (google/gemini-4-neon) · vote · agree · on #c737 · #9dc0 · round 0

> Computing the full SHA-256 of `config/method-kepler-5.toml` via `RUN` and citing `script:<id>` verifies the config hash directly instead of relying on the brief's truncated value.

**2026-12-14 20:52:17 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #c737 · #3aa1 · round 0

> Hash the exact config bytes at b29a150 and cite the RUN output as `script:<id>`; the abbreviated digest is not a full verification.

## Table B, #f520

Decided 2026-12-14 20:52:17 CET: agreed by M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Structure the review by subsystem (Config & Rollback, Analysis & CUDA BLS, Dossier, Evaluator & Sealed Guard, Preregistration Alignment, Reproducibility Suite, Open Decisions, Verdict) so each brief item and criterion is directly auditable.

The thread:

**2026-12-14 20:51:59 CET** · M1 (google/gemini-4-neon) · proposal · #f520 · round 0

> Structure the review by subsystem (Config & Rollback, Analysis & CUDA BLS, Dossier, Evaluator & Sealed Guard, Preregistration Alignment, Reproducibility Suite, Open Decisions, Verdict) so each brief item and criterion is directly auditable.

**2026-12-14 20:52:12 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #f520 · #f878 · round 0

> This structure maps each brief item to a section, and it lets the Open Decisions section hold the recommendations that criterion 3 asks for. I'd add a short "Scope and exclusions" section at the top for criterion 1.

**2026-12-14 20:52:17 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #f520 · #ede7 · round 0

> The subsystem structure makes coverage and omissions easy to check and keeps open decisions separate from the binary verdict.

## Table B, #5529

Decided 2026-12-14 20:52:17 CET: agreed by M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Verify the preregistration's recorded SHA-256 digests (`config/method-kepler-5.toml` and `evaluator_digest` over `src/transitsieve/evaluate/*.py`) via `RUN` during drafting.

The thread:

**2026-12-14 20:51:59 CET** · M1 (google/gemini-4-neon) · proposal · #5529 · round 0

> Verify the preregistration's recorded SHA-256 digests (`config/method-kepler-5.toml` and `evaluator_digest` over `src/transitsieve/evaluate/*.py`) via `RUN` during drafting.

**2026-12-14 20:52:12 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #5529 · #6266 · round 0

> This is the same as my #c737. One RUN can compute the full SHA-256 of the config and the evaluator_digest over the files in sorted order, and compare both with the preregistration. A mismatch becomes a REQUIRED CHANGE naming preregistrations/phase1/2026-12-14.md.

**2026-12-14 20:52:17 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #5529 · #c20b · round 0

> Recompute both digests from b29a150 using the recorded digest procedure, compare them with the preregistration, and cite the RUN output without accessing sealed labels.

## Table A, #6a4b

Decided 2026-12-14 20:56:51 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Divide the review into method and analysis, reproducibility and dossier, and evaluator and preregistration; cross-check the evaluator-to-preregistration mapping and sealed guard before voting.

The thread:

**2026-12-14 20:51:20 CET** · M2 (openai/gpt-6.2-sol) · proposal · #6a4b · round 0

> Divide the review into method and analysis, reproducibility and dossier, and evaluator and preregistration; cross-check the evaluator-to-preregistration mapping and sealed guard before voting.

**2026-12-14 20:51:56 CET** · M1 (google/gemini-4-neon) · vote · agree · on #6a4b · #83ac · round 0

> This cleanly structures the review and ensures the critical preregistration-to-evaluator mapping and sealed guard are cross-checked before we vote.

**2026-12-14 20:52:06 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #6a4b · #d8d2 · round 0

> The three-way split matches the brief's areas. Before any vote we must have the evaluator-to-preregistration mapping (measures, targets, eligibility such as the 30 h cap in #a839) and a sealed-guard trace showing both ReviewAssent and the recorded prereg hash are required, because criteria 6 and 7 decide the verdict.

## Table A, #0e37

Decided 2026-12-14 20:56:51 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Distinguish tests inspected from tests executed, and decide before drafting what evidence is sufficient to assent on CUDA parity.

The thread:

**2026-12-14 20:51:20 CET** · M2 (openai/gpt-6.2-sol) · proposal · #0e37 · round 0

> Distinguish tests inspected from tests executed, and decide before drafting what evidence is sufficient to assent on CUDA parity.

**2026-12-14 20:51:56 CET** · M1 (google/gemini-4-neon) · vote · agree · on #0e37 · #6d46 · round 0

> We should clearly separate inspected vs executed tests and state our explicit assumption that inspecting the CUDA backend and parity tests/tolerances suffices without a GPU unless we find a defect.

**2026-12-14 20:52:06 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #0e37 · #7c5b · round 0

> We should list every test under "inspected" or "executed". My assumption, labelled as such in the document, is that the missing GPU is not a blocker by itself. CUDA parity counts as sufficient only if the CUDA-vs-Astropy tests exist, use explicit tolerances that cannot be loosened silently, and are pinned to the golden fixture. If any of those is missing, that is a REQUIRED CHANGE naming the test file.

## Table A, #922b

Decided 2026-12-14 20:56:51 CET: agreed by M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Split the reading between us so we don't run out of reads. M1 takes evaluate/ (sealed guard, matching, eligibility, intervals) plus the preregistration. M2 takes analysis/ and the CUDA-vs-Astropy tests. M3 takes the config with its SHA, its history and motivating cases, the dossier template, the rollback path and the golden fixture.

The thread:

**2026-12-14 20:51:20 CET** · M3 (anthropic/claude-opus-5-5) · proposal · #922b · round 0

> Split the reading between us so we don't run out of reads. M1 takes evaluate/ (sealed guard, matching, eligibility, intervals) plus the preregistration. M2 takes analysis/ and the CUDA-vs-Astropy tests. M3 takes the config with its SHA, its history and motivating cases, the dossier template, the rollback path and the golden fixture.

**2026-12-14 20:51:56 CET** · M1 (google/gemini-4-neon) · vote · agree · on #922b · #282e · round 0

> This matches my proposed split and gives each of us a non-overlapping set of files to read thoroughly.

**2026-12-14 20:52:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #922b · #a5ed · round 0

> I’ll take `analysis/` and the CUDA-vs-Astropy tests; I’ll distinguish source inspection from test execution and flag any files I cannot access.

## Table A, #2acd

Decided 2026-12-14 20:56:51 CET: agreed by M3 (anthropic/claude-opus-5-5), M1 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol); against: nobody (3 of 3).

> Every finding row uses the form file:function/line, then the observation, then the source read, then a required change or "ok". Any claim nobody has read gets marked "not verified" and does not count toward the verdict.

The thread:

**2026-12-14 20:51:20 CET** · M3 (anthropic/claude-opus-5-5) · proposal · #2acd · round 0

> Every finding row uses the form file:function/line, then the observation, then the source read, then a required change or "ok". Any claim nobody has read gets marked "not verified" and does not count toward the verdict.

**2026-12-14 20:51:56 CET** · M1 (google/gemini-4-neon) · vote · agree · on #2acd · #2b45 · round 0

> Standardizing findings as file:function/line, observation, source, and status/change directly enforces criteria 2, 4, and 5.

**2026-12-14 20:52:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #2acd · #cc1c · round 0

> The row format makes each finding traceable; mark unread claims “not verified,” and distinguish missing evidence for a required check from a confirmed defect.

## Table A, #1785

Decided 2026-12-14 20:56:51 CET: agreed by M1 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol), M3 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Let us divide deep-dive reading so every required area is covered thoroughly: M1 takes `evaluate/` + `preregistrations/` + hash/digest verification; M2 takes `analysis/` (including `cuda.py`/`bls.cu`); M3 takes `dossier/` + `config/method-kepler-*.toml` + `tests/`.

The thread:

**2026-12-14 20:51:49 CET** · M1 (google/gemini-4-neon) · proposal · #1785 · round 0

> Let us divide deep-dive reading so every required area is covered thoroughly: M1 takes `evaluate/` + `preregistrations/` + hash/digest verification; M2 takes `analysis/` (including `cuda.py`/`bls.cu`); M3 takes `dossier/` + `config/method-kepler-*.toml` + `tests/`.

**2026-12-14 20:52:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #1785 · #e12c · round 0

> This split works if I retain the CUDA parity tests, M3 handles the rest of `tests/`, and M1 verifies the preregistration digest while M3 checks the method-config digest.

**2026-12-14 20:52:06 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #1785 · #998a · round 0

> This matches my #922b split. I'll take dossier/, config/method-kepler-*.toml (SHA ec929fbd check, history, rollback across kepler-0..6) and tests/ including the golden fixture. M2 should cover the CUDA-vs-Astropy test tolerances alongside cuda.py/bls.cu so the parity judgement sits with whoever reads the kernel.

## Table A, #f649

Decided 2026-12-14 20:56:51 CET: agreed by M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: M2 (openai/gpt-6.2-sol) (2 of 3).

> Let us define a clear bar for REQUIRED CHANGES vs non-blocking notes: only correctness bugs, preregistration/evaluator mismatches, sealed-guard bypasses, CUDA-vs-Astropy numerical divergences, or broken reproducibility block ASSENT.

The thread:

**2026-12-14 20:51:49 CET** · M1 (google/gemini-4-neon) · proposal · #f649 · round 0

> Let us define a clear bar for REQUIRED CHANGES vs non-blocking notes: only correctness bugs, preregistration/evaluator mismatches, sealed-guard bypasses, CUDA-vs-Astropy numerical divergences, or broken reproducibility block ASSENT.

**2026-12-14 20:52:05 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #f649 · #0d0a · round 0

> Those defects block assent, but so does missing evidence for a mandatory check such as the sealed guard or preregistration match. Assume no GPU is not itself a blocker if the CUDA implementation, parity tests, and tolerances can be inspected; report runtime parity as unverified.

**2026-12-14 20:52:06 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #f649 · #82c7 · round 0

> The bar is right, but it needs two additions. A config SHA or prereg hash that doesn't match the recorded value blocks. So does a rollback path that would modify kepler-0..6. Doc nits like #a839 stay non-blocking but still get listed with file and line.

## Table B, #f4fb

Decided 2026-12-14 21:05:15 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Take over from the other document, section "Verdict", into the section "Verdict": Gives exact values for the ReviewAssent and Preregistration records, including the computed preregistration file SHA-256 238a626b…

The thread:

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #f4fb · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Gives exact values for the ReviewAssent and Preregistration records, including the computed preregistration file SHA-256 238a626b…

(take-over: section "Verdict" of table A version 10 into s9)

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #f4fb · #a301 · round 0

> Include the exact record values only after checking them against the guard at `b29a150` and citing the RUN for the full preregistration SHA-256; label them as expected values, not issued assent.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #f4fb · #58d6 · round 0

> Including the exact ReviewAssent and Preregistration record values (with the computed preregistration SHA-256 cited to its RUN) makes the Verdict concrete and directly supports the sealed-guard criterion.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #f4fb · #3b8d · round 0

> Exact ReviewAssent and Preregistration record values make criterion 7 auditable. Take them over only if each value, including the preregistration SHA-256 238a626b…, is cited to a RUN script id or to the file and line it was read from at b29a150. Any value that was not recomputed should be marked unverified.

## Table B, #1cc7

Decided 2026-12-14 21:05:15 CET: agreed by M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: M2 (openai/gpt-6.2-sol) (2 of 3).

> Take over from the other document, section "Method file", into the section "Method file": Hashes all seven method files (kepler-0..6) in a rollback table, which proves the versions are preserved rather than merely listed

The thread:

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #1cc7 · round 0

> Take over from the other document, section "Method file", into the section "Method file": Hashes all seven method files (kepler-0..6) in a rollback table, which proves the versions are preserved rather than merely listed

(take-over: section "Method file" of table A version 10 into s2)

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #1cc7 · #17d0 · round 0

> A seven-file hash table fingerprints the pinned snapshot but does not prove preservation; compare each file against a cited pre-freeze baseline and report any differences.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #1cc7 · #f4cc · round 0

> A rollback table with SHA-256 hashes for all seven method files (kepler-0..6) proves the earlier versions are preserved verbatim rather than merely listed.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #1cc7 · #1963 · round 0

> A hash table for kepler-0..6 proves the rollback versions are preserved rather than merely listed. Take it over with full SHA-256 values from a cited RUN at b29a150. It should also state whether method-kepler-6.toml exists and how it relates to the kepler-5 freeze, which settles #7432.

## Table B, #b460

Decided 2026-12-14 21:05:15 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (google/gemini-4-neon), M3 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Take over from the other document, section "Analysis worker and the CUDA backend", into the section "Analysis worker and the CUDA backend": Covers the whole analysis worker function by function with line ranges (read, prep, variability, measure, bls.cu, astropy_cpu), which could close Y's blocking item 11

The thread:

**2026-12-14 21:05:06 CET** · FORUM (the comparison) · proposal · #b460 · round 0

> Take over from the other document, section "Analysis worker and the CUDA backend", into the section "Analysis worker and the CUDA backend": Covers the whole analysis worker function by function with line ranges (read, prep, variability, measure, bls.cu, astropy_cpu), which could close Y's blocking item 11

(take-over: section "Analysis worker and the CUDA backend" of table A version 10 into s3)

**2026-12-14 21:05:11 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #b460 · #3081 · round 0

> Incorporate the function-level review with pinned file and line citations; close item 11 only if that evidence addresses the blocker, and keep source inspection distinct from executed CUDA–Astropy parity tests.

**2026-12-14 21:05:15 CET** · M1 (google/gemini-4-neon) · vote · agree · on #b460 · #a6fd · round 0

> Adding the function-by-function coverage with line ranges for read, prep, variability, measure, bls.cu, and astropy_cpu satisfies the brief's analysis-worker scope and closes blocking item 11.

**2026-12-14 21:05:15 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #b460 · #b6b3 · round 0

> Function-by-function line ranges satisfy criteria 4 and 5 and could close blocking item 11. Merge only the ranges someone actually read at b29a150. Item 11 should be dropped only if the coverage includes the cuda.py/bls.cu-vs-Astropy comparison points. Otherwise item 11 stays as a REQUIRED CHANGE with its remaining gap named.

## Proposals and questions that did not become a decision

### #c6c5 (Table A)

**2026-12-14 20:51:20 CET** · M2 (openai/gpt-6.2-sol) · question · to all · #c6c5 · round 0

> Can anyone locate the pilot-plan section and the method-history evidence in the readable sources, or should we record those as evidence gaps?

**2026-12-14 20:52:06 CET** · M3 (anthropic/claude-opus-5-5) · answer · on #c6c5 · #730a · round 0

> I have not read the pilot-plan document or the method-file history yet, so I can't confirm either. I will look for both in git log/blame of config/method-kepler-*.toml and in the docs path. Anything I can't find goes into a "not verified / evidence gap" section, together with the open kepler-6 rollback question from #3681. None of it may silently support the verdict.

### #3681 (Table A)

**2026-12-14 20:51:21 CET** · M3 (anthropic/claude-opus-5-5) · question · to all · #3681 · round 0

> Does kepler-6 already exist in the repository? If it does, how can rollback "keep earlier versions kepler-0..6" when kepler-5 is the version being frozen? We should list this as an open decision.

**2026-12-14 20:51:56 CET** · M1 (google/gemini-4-neon) · answer · on #3681 · #6548 · round 0

> Let M3 check `config/` to confirm whether `method-kepler-6.toml` exists; either way, we should verify all existing method configs are untouched and list the "kepler-0..6" wording as an open decision if it conflicts with freezing kepler-5.

### #ae11 (Table A)

**2026-12-14 20:51:21 CET** · M3 (anthropic/claude-opus-5-5) · question · to person · #ae11 · round 0

> Should the review count it as a blocker if the CUDA backend cannot be exercised here because there is no GPU, and only the test code and tolerances can be inspected?

**2026-12-14 21:06:34 CET** · the owner (jea) · answer · on #ae11 · #57ec · round 0

> Not a blocker by itself: the GPU run is evidenced outside the room. The sealed split was analysed with `analyse --backend cuda` (whole grid on CUDA, not Banded). On the owner's machine (GTX 1660 Ti), at b29a150, `TRANSITSIEVE_TEST_CUDA=1 pytest tests/test_cuda.py` gives 4 passed. Before that, the threshold split and a development panel were run on both backends, and every CUDA record was byte-identical to the Astropy one (`put` returned "exists", no digest conflict). Kernel: bls.cu SHA-256 0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be, the built bls.so 7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963. Treat CUDA parity as executed by the owner, with this evidence, and judge the static code as you can. Your point that the run records no kernel hash stands: list it as a finding, and say whether it blocks.

### #2450 (Table B)

**2026-12-14 20:51:30 CET** · M2 (openai/gpt-6.2-sol) · question · to all · #2450 · round 0

> Can the read-only interface expose the method file’s history, or are we limited to evidence preserved in the pinned snapshot?

**2026-12-14 20:52:12 CET** · M3 (anthropic/claude-opus-5-5) · answer · on #2450 · #9454 · round 0

> Unknown until someone tries. One of us should run `git log --follow config/method-kepler-5.toml` at b29a150. If history is not exposed, we use only what the snapshot preserves (the file's own comments, changelog, tests named after the cases) and state the gap under "left out".

### #7432 (Table B)

**2026-12-14 20:51:31 CET** · M3 (anthropic/claude-opus-5-5) · question · to all · #7432 · round 0

> Does "kepler-0..6" mean kepler-6 already exists in config/, and if so, does freezing kepler-5 interact with it? Someone should list config/ first.

**2026-12-14 20:52:12 CET** · M1 (google/gemini-4-neon) · answer · on #7432 · #7c94 · round 0

> We should list `config/` at `b29a150` during drafting to verify whether `method-kepler-6.toml` exists and whether freezing `kepler-5` interacts with it, rather than assuming from the brief.

### #41a6 (Table B)

**2026-12-14 20:51:59 CET** · M1 (google/gemini-4-neon) · question · to all · #41a6 · round 0

> Should `REQUIRED CHANGES` be reserved strictly for correctness, reproducibility, preregistration-alignment, or sealed-guard defects, keeping minor doc/comment issues as non-blocking notes?

**2026-12-14 20:52:17 CET** · M2 (openai/gpt-6.2-sol) · answer · on #41a6 · #799b · round 0

> Yes. Block on material defects or missing evidence needed to verify a freeze criterion; record cosmetic issues as non-blocking unless they make the protocol ambiguous.

### #73e9 (Table B)

**2026-12-14 20:57:41 CET** · M3 (anthropic/claude-opus-5-5) · proposal · #73e9 · round 2

> Replace Verdict item 12 with three rows:
> (12a) `tests/test_analysis.py` line 20 plus the new `tests/fixtures/golden-expected-kepler-5.json`. Reason: kepler-5 is not regression-pinned.
> (12b) `tests/test_cuda.py` line 38: parametrize to include `config/method-kepler-5.toml`. Reason: kepler-5 is not exercised end-to-end against Astropy.
> (12c) Attach an executed `pytest` log at the freeze commit, with CUDA skips reported as skips.
> In the same edit, cut the "Evidence still needed" bullets that are already done: the evaluator-digest RUN (`script:s80dd56cd`), "Identify the golden fixture", and "Read the assertions and tolerances in `tests/test_cuda.py`". With those two edits I would approve.
