# Objections and ballots

## Criteria every version was held against

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it
5. Every finding names a file and, where it can, a line or function in the repository at the pinned commit
6. No claim about the code without having read it in the repository; every file of item 11 is read in full
7. The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes
8. The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim
9. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## Objections

**2026-12-14 22:51:54 CET** · objection #o11d8f324 by M1 (anthropic/claude-opus-5-5) on section "Items 4 to 8: the preregistration" · round 1 · state: **resolved** · revised in version 22

Quoted from the section:

> Not resolved — source comparison pending.

Defect:

> criterion 7 requires a demonstrated match, but every row of this section is still pending and no working digest exists.

Fix asked for:

> run a digest script without TextEncoder, using a hand-rolled SHA-256 over bytes, and cite its script id. Then fill in items 4–7 with clause and function citations.

**2026-12-14 22:51:54 CET** · objection #o5e692d87 by M1 (anthropic/claude-opus-5-5) on section "Non-blocking findings" · round 1 · state: **confirmed** · revised in version 18

Quoted from the section:

> item 11 stays unverified

Defect:

> D6 says item 11 stays unverified until line ranges are recorded, yet the Item 11 section records them and marks the item Resolved. The two parts contradict each other.

Fix asked for:

> delete D6, or resolve it as "Yes, closed by the per-file ranges".

**2026-12-14 22:51:54 CET** · objection #oa16e2b6d by M1 (anthropic/claude-opus-5-5) on section "Item 11: the analysis worker, file by file" · round 1 · state: **confirmed** · revised in version 17

Quoted from the section:

> is noted below and belongs in

Defect:

> the read.py flux_err note is placed inline and is missing from the N-list.

Fix asked for:

> add it as N5 in Non-blocking findings.

**2026-12-14 22:52:15 CET** · objection #o29b2c89a by M2 (google/gemini-4-neon) on section "Items 4 to 8: the preregistration" · round 1 · state: **resolved** · revised in version 22

Quoted from the section:

> The checks below still need a recorded source comparison or a successful digest computation.

Defect:

> Items 4–7 have not been verified against `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/*.py`, and item 8's evaluator digest (as well as the `config/method-kepler-5.toml` and `src/transitsieve/analysis/bls.cu` SHA-256 hashes for item 10) has not been recomputed because `script:s0ddc26e8` failed on `TextEncoder`.

Fix asked for:

> Read `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/*.py` to verify eligibility, expected SNR, the three DR25 comparisons, and the two-part reproducibility clause, and run a pure-JS UTF-8 + SHA-256 `RUN` script (without `TextEncoder`) to recompute the evaluator digest, `config/method-kepler-5.toml` SHA-256, and `src/transitsieve/analysis/bls.cu` SHA-256, citing `script:<id>`.

**2026-12-14 22:52:15 CET** · objection #o08227428 by M2 (google/gemini-4-neon) on section "Non-blocking findings" · round 1 · state: **confirmed** · revised in version 18

Quoted from the section:

> Until each of the nine files has a complete-range entry in [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file), item 11 stays unverified.

Defect:

> Open decision D6 is stale because all nine item 11 files are already read in full with line ranges in "Item 11: the analysis worker, file by file", and the non-blocking note from `src/transitsieve/analysis/read.py` (line 80, always reading `PDCSAP_FLUX_ERR`) is missing from this section.

Fix asked for:

> Remove stale open decision D6 from the open-decisions table and add the `src/transitsieve/analysis/read.py:read_star` (line 80) `PDCSAP_FLUX_ERR` observation to the non-blocking findings list.

**2026-12-14 22:52:15 CET** · objection #o76b8f369 by M2 (google/gemini-4-neon) on section "Verdict" · round 1 · state: **resolved** · revised in version 23

Quoted from the section:

> No code defect has been demonstrated in items 4–10 or 12, but assent is withheld because the required verification evidence at `53d0bbd1d767` is incomplete:

Defect:

> The Verdict lists items 4–8 and the item 10 hash recomputation as unverified gaps even though they can be verified directly from the pinned snapshot in this room.

Fix asked for:

> Update the Verdict and the Item 1–12 status table in "Scope and commit" once items 4–8 and the item 10 hash recomputation are completed in this room.

**2026-12-14 22:52:21 CET** · objection #oa7821ea3 by M3 (openai/gpt-6.2-sol) on section "Item 12: reproducibility" · round 1 · state: **resolved** · revised in version 25

Quoted from the section:

> The listing establishes that the fixture exists, not that its expected values match the output

Defect:

> The fixture listing and older execution log do not establish which config and expected JSON the pinned golden test actually loads or what it asserts. That source check is possible without running the suite.

Fix asked for:

> Read the pinned test and versioned fixtures, cite the config and fixture selection and the asserted comparison, and keep the missing clean execution evidence as a separate blocker.

**2026-12-14 22:52:21 CET** · objection #o29b57a27 by M3 (openai/gpt-6.2-sol) on section "Items 9 and 10: CUDA and the kernel" · round 1 · state: **confirmed** · revised in version 21

Quoted from the section:

> Nothing in the snapshot covers `src/transitsieve/evaluate/` or `tests/` between `edef683477dc` and `53d0bbd1d767`.

Defect:

> The claim that no bridging record exists anywhere in the snapshot is broader than the cited provenance and log evidence.

Fix asked for:

> Name the files and searches checked for equivalence evidence, or narrow the conclusion to say that the cited records do not establish equivalence.

**2026-12-14 22:52:21 CET** · objection #o5f19104a by M3 (openai/gpt-6.2-sol) on section "Verdict" · round 1 · state: **confirmed** · revised in version 19

Quoted from the section:

> showing an exact match with both `preregistrations/phase1/2026-12-14.md` and `reviews/2026-12-14-kepler-5-followup/evidence/reevaluation.md`.

Defect:

> The item 8 closure list calls only for matching evaluator digests, but the item 8 section separately requires evidence that the recorded preregistration hash matches the committed file. Following the verdict alone would leave that check open.

Fix asked for:

> Add the preregistration-file SHA-256 and matching `Preregistration` record to the verdict’s item 8 closure criteria, without accessing sealed labels.

**2026-12-14 22:55:05 CET** · objection #oa78294d8 by M1 (anthropic/claude-opus-5-5) on section "Scope and commit" · round 2 · state: **resolved** · revised in version 24

Quoted from the section:

> Not resolved (no working digest run yet)

Defect:

> the status table contradicts the verified digest and the item 10 resolution. It also still points to the failed script and N4 as open.

Fix asked for:

> set item 10 to Resolved and item 8 to "digest verified (script:s4c83b4a1); Preregistration record value open". Drop the sentence "Conditions 3 and 4 are still open" and drop N4 as a limiter.

**2026-12-14 22:55:05 CET** · objection #o598c44f8 by M1 (anthropic/claude-opus-5-5) on section "Items 4 to 8: the preregistration" · round 2 · state: **resolved** · revised in version 22

Quoted from the section:

> Not resolved — source comparison missing.

Defect:

> criterion 7 needs the comparison itself, not a plan for it. The eligibility rule, the SNR inputs, the three DR25 comparisons and the reproducibility clause are not yet compared against `eligibility.py`, `match.py` and `references.py`.

Fix asked for:

> M2 records the cited preregistration clause beside the cited function and line for items 4–7.

**2026-12-14 22:55:05 CET** · objection #o525be5a1 by M1 (anthropic/claude-opus-5-5) on section "Verdict" · round 2 · state: **resolved** · revised in version 23

Quoted from the section:

> the test's selection of config and fixture has not been read at the pin

Defect:

> required change 4 says the golden test's config and fixture selection was not read. Item 12 quotes those exact lines.

Fix asked for:

> drop the first close-step of change 4 and keep only the clean-log requirement.

**2026-12-14 22:55:05 CET** · objection #o2cca9e72 by M1 (anthropic/claude-opus-5-5) on section "Item 11: the analysis worker, file by file" · round 2 · state: **resolved** · revised in version 26

Quoted from the section:

> read in full by M2 against

Defect:

> the owner is given as M2, against the binding assignment to M3. Coverage attribution is unclear.

Fix asked for:

> state the actual reader per file, consistent with the decided split.

**2026-12-14 22:55:23 CET** · objection #o7899bddb by M2 (google/gemini-4-neon) on section "Items 4 to 8: the preregistration" · round 2 · state: **resolved** · revised in version 22

Quoted from the section:

> At `53d0bbd1d767`, items 4–8 remain **Not resolved**. This section distinguishes a missing comparison from a demonstrated mismatch: neither the source comparison nor a successful hash computation is available in the review record.

Defect:

> Items 4–7 remain unverified against `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/*.py`, and item 8 still cites the failed `script:s0ddc26e8` instead of `script:s4c83b4a1`.

Fix asked for:

> Read `preregistrations/phase1/2026-12-14.md` against `src/transitsieve/evaluate/eligibility.py`, `match.py`, `references.py`, and `run.py` to record the clause-to-function comparisons for items 4–7, and update item 8 with the `script:s4c83b4a1` evaluator digest (`3b2e054370fe`) and preregistration SHA-256 (`ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f`).

**2026-12-14 22:55:23 CET** · objection #oc3e4777c by M2 (google/gemini-4-neon) on section "Scope and commit" · round 2 · state: **resolved** · revised in version 24

Quoted from the section:

> Conditions 3 and 4 are still open, because the digest script failed (`script:s0ddc26e8`).

Defect:

> The "What the previous review required" summary and the items 1–12 status table are stale and contradict "Items 9 and 10: CUDA and the kernel" and "Verdict" regarding `script:s4c83b4a1`, item 8, and item 10.

Fix asked for:

> Update "What the previous review required" and the status table to reflect `script:s4c83b4a1` (conditions 3 and 4 met; item 10 Resolved; item 8 digest half verified) and the verified statuses of items 4–7 once completed.

**2026-12-14 22:55:23 CET** · objection #o805a9a3c by M2 (google/gemini-4-neon) on section "Non-blocking findings" · round 2 · state: **open**

Quoted from the section:

> Use the clean run from D1 to verify the kepler-5 frozen-output case, and check that the test selects the intended config and fixture.

Defect:

> N4 still states that the required digest checks remain open, and D5 still asks to check that `test_golden_output_is_frozen` selects the intended config and fixture even though "Item 12: reproducibility" already verified that in `tests/test_analysis.py` (lines 71–79).

Fix asked for:

> Update N4 to note that `script:s4c83b4a1` superseded `script:s0ddc26e8`, and remove the stale config/fixture check from D5.

**2026-12-14 22:55:23 CET** · objection #o5733bb33 by M2 (google/gemini-4-neon) on section "Verdict" · round 2 · state: **resolved** · revised in version 23

Quoted from the section:

> and the test's selection of config and fixture has not been read at the pin (D5).

Defect:

> Required change 4 still claims that `test_golden_output_is_frozen`'s selection of config and fixture has not been read at the pin, contradicting "Item 12: reproducibility", and Required change 1 still defers items 4–7 even though they can be verified from the pinned snapshot.

Fix asked for:

> Remove the stale read requirement from Required change 4, and update Required change 1 after items 4–7 are verified in "Items 4 to 8: the preregistration".

**2026-12-14 22:55:24 CET** · objection #o8c6a6e8d by M3 (openai/gpt-6.2-sol) on section "Item 11: the analysis worker, file by file" · round 2 · state: **resolved** · revised in version 26

Quoted from the section:

> were read in full by M2

Defect:

> The full-file coverage is credited to M2 despite the agreed M3 assignment and M2’s explicit clarification.

Fix asked for:

> Identify the actual reader for each file and confirm the logged line ranges with that reader; complete any read that cannot be confirmed before marking item 11 Resolved.

**2026-12-14 22:55:24 CET** · objection #o6a624b16 by M3 (openai/gpt-6.2-sol) on section "Items 4 to 8: the preregistration" · round 2 · state: **resolved** · revised in version 22

Quoted from the section:

> neither the source comparison nor a successful hash computation is available in the review record

Defect:

> The closure checklist does not verify the preregistration against the pinned evaluator.

Fix asked for:

> Record clause-to-function comparisons for the eligibility and expected-SNR rules, the three DR25 numerator and denominator definitions and their role in pass/fail, and both reproducibility checks. Cite lines and report any mismatch.

**2026-12-14 22:55:24 CET** · objection #o50c07113 by M3 (openai/gpt-6.2-sol) on section "Verdict" · round 2 · state: **resolved** · revised in version 23

Quoted from the section:

> the test's selection of config and fixture has not been read at the pin

Defect:

> Required change 4 asks for a source check already documented in item 12.

Fix asked for:

> Remove that redundant requirement and leave only the clean execution evidence showing the frozen-output case passing.

**2026-12-14 23:01:09 CET** · objection #ob5291ba5 by M2 (google/gemini-4-neon) on section "Items 4 to 8: the preregistration" · round 1 · state: **confirmed** · revised in version 17

Quoted from the section:

> M2 committed to do this in #c5aa, and this section's list is the one to confirm.

Defect:

> The section leaves M2's second-model confirmation of the `src/transitsieve/evaluate/` file list as pending and flags the unit of `i_dur` (N4-b) as unverified, even though both are now verified in the repository (`list src/transitsieve/evaluate` confirms the six files; `src/transitsieve/evaluate/references.py` line 58 divides `i_dur` by 24 to get days, confirming `i_dur` is in hours).

Fix asked for:

> Record M2's confirmation of the six-file list and close N4-b with the citation to `references.py` line 58.

**2026-12-14 23:01:09 CET** · objection #o480cb0b3 by M2 (google/gemini-4-neon) on section "Items 9 and 10: CUDA and the kernel" · round 1 · state: **confirmed** · revised in version 18

Quoted from the section:

> the recomputed hashes of `scripts/build-cuda.sh` and `uv.lock` (script:sb09eb9d3, listed under [Item 12: reproducibility](#item-12-reproducibility)) have not yet been compared line by line with the provenance table.

Defect:

> The section leaves two open decisions that are now resolved: comparing the `script:sb09eb9d3` hashes of `scripts/build-cuda.sh` and `uv.lock` against `provenance/phase1-sealed-kepler-5.md` (both match exactly), and reading `src/transitsieve/analysis/cuda.py` in full (read lines 1–78 of 78, no blocking defect).

Fix asked for:

> Record the exact hash matches for `scripts/build-cuda.sh` and `uv.lock` against `provenance/phase1-sealed-kepler-5.md`, record the full read of `src/transitsieve/analysis/cuda.py` (no defect), and remove both resolved open decisions.

**2026-12-14 23:01:09 CET** · objection #o7f4e4416 by M2 (google/gemini-4-neon) on section "Item 12: reproducibility" · round 1 · state: **open**

Quoted from the section:

> Their provenance values were not quoted in this room.

Defect:

> The section states that the provenance values for `scripts/build-cuda.sh` and `uv.lock` were not quoted in this room and leaves their comparison as an open decision, whereas both match `provenance/phase1-sealed-kepler-5.md` byte for byte.

Fix asked for:

> State that both `scripts/build-cuda.sh` (`0c661dbd…`) and `uv.lock` (`1a1da30d…`) match `provenance/phase1-sealed-kepler-5.md`, closing the open decision.

**2026-12-14 23:01:09 CET** · objection #oec3b3a22 by M2 (google/gemini-4-neon) on section "Non-blocking findings" · round 1 · state: **open**

Quoted from the section:

> The readers of [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) (M2, M3) and [Item 12: reproducibility](#item-12-reproducibility) (M3) add their findings here in the same form.

Defect:

> The table omits non-blocking findings N11-a through N11-e and N12-a from the completed Item 11 and Item 12 sections, retains placeholder text asking M2 and M3 to add them, and keeps resolved items (N4-b, D2, D4, D6, D7) listed as open.

Fix asked for:

> Add N11-a–N11-e and N12-a to the non-blocking findings table, remove the placeholder note, and remove or mark closed N4-b, D2, D4, D6, and D7 with their repository citations.

**2026-12-14 23:01:09 CET** · objection #o1bafeac0 by M2 (google/gemini-4-neon) on section "Verdict" · round 1 · state: **open**

Quoted from the section:

> this section was written before those sections were filled in.

Defect:

> The Verdict still lists Required Change #2 (uncompared hashes for `scripts/build-cuda.sh` and `uv.lock`) and Required Change #3 (a placeholder written before Items 11 and 12 were filled in), and leaves Item 10 and Item 11's status table rows unfinished, even though Item 10's hashes match, Item 11 is resolved with no blocking defects, and Item 12's only blocker is Item 9 (b).

Fix asked for:

> Remove Required Changes #2 and #3 (leaving only the clean CUDA suite log at `53d0bbd1d767` for items 9 (b) and 12 (c)), update the Item 10 and Item 11 rows in the status table, and remove the stale references to N4-b and unread `cuda.py` from the closing list.

**2026-12-14 23:02:50 CET** · objection #oe2fbb338 by M2 (google/gemini-4-neon) on section "Item 12: reproducibility" · round 1 · state: **open**

Quoted from the section:

> **`scripts/build-cuda.sh` and `uv.lock`.** Their provenance values were not quoted in this room.

Defect:

> The section still states that the provenance values for `scripts/build-cuda.sh` and `uv.lock` were not quoted in this room and leaves their comparison as an open decision, contradicting Items 9 and 10 which confirmed both match `provenance/phase1-sealed-kepler-5.md`.

Fix asked for:

> Replace the open-decision bullet for `scripts/build-cuda.sh` and `uv.lock` with a statement that both match `provenance/phase1-sealed-kepler-5.md` byte for byte (citing script:sb09eb9d3).

**2026-12-14 23:02:50 CET** · objection #ocf36700a by M2 (google/gemini-4-neon) on section "Non-blocking findings" · round 1 · state: **open**

Quoted from the section:

> The readers of [Item 11: the analysis worker, file by file](#item-11-the-analysis-worker-file-by-file) (M2, M3) and [Item 12: reproducibility](#item-12-reproducibility) (M3) add their findings here in the same form.

Defect:

> The section omits N11-a through N11-e and N12-a from the table, retains placeholder text asking M2 and M3 to add them, and still lists resolved items (N4-b, D2, D4, D6, D7) as open.

Fix asked for:

> Add N11-a through N11-e and N12-a to the findings table, remove the placeholder bullet, and remove or mark closed N4-b, D2, D4, D6, and D7.

**2026-12-14 23:02:50 CET** · objection #o4d215f86 by M2 (google/gemini-4-neon) on section "Verdict" · round 1 · state: **open**

Quoted from the section:

> 2. **Compare the remaining build-input hashes for item 10 (missing evidence).**

Defect:

> The Verdict still lists Required Change #2 (uncompared hashes for `scripts/build-cuda.sh` and `uv.lock`) and Required Change #3 (a placeholder written before Items 11 and 12 were filled in), and leaves Item 10 and Item 11 status rows unfinished.

Fix asked for:

> Delete Required Changes #2 and #3 (leaving Item 9 (b) / 12 (c) as the sole required change), update Item 10 and Item 11 to "resolved" in the status table, and remove the stale references to N4-b and unread `cuda.py` in "After the changes".

**2026-12-14 23:02:51 CET** · objection #o804faab8 by M3 (openai/gpt-6.2-sol) on section "Item 12: reproducibility" · round 1 · state: **open**

Quoted from the section:

> the threshold rule's effect is shown on the threshold split in `reevaluation.md`.

Defect:

> N12-a cites an old-versus-new evaluator comparison on existing analysis records as evidence that the 9.5 threshold changes results relative to 10. The document itself says those records were not re-analysed.

Fix asked for:

> Remove that justification. Explain that the golden fixture does not distinguish the thresholds, or cite a pinned test or controlled comparison that does.

**2026-12-14 23:02:51 CET** · objection #o3f204772 by M3 (openai/gpt-6.2-sol) on section "Items 4 to 8: the preregistration" · round 1 · state: **open**

Quoted from the section:

> Fixed `3b2e054370fe` equals the recomputed value (script:s007dd14c); six-file list confirmed by M2

Defect:

> Item 8 is marked resolved on evaluator digest equality alone. That equality and the guard’s hash comparison do not establish the value in the `Preregistration` record.

Fix asked for:

> Read and cite the original item 8 row, then report the evaluator digest and recorded preregistration hash separately. If the required record cannot be verified without accessing sealed labels, mark that portion not resolved for missing evidence.

**2026-12-14 23:02:51 CET** · objection #ofce7291f by M3 (openai/gpt-6.2-sol) on section "Items 4 to 8: the preregistration" · round 1 · state: **open**

Quoted from the section:

> The preregistration text now states what `src/transitsieve/evaluate/` computes

Defect:

> The conclusion that the preregistration matches the evaluator is broader than the comparison shown: the primary strict-recovery numerator and denominator and the preregistered targets are not traced.

Fix asked for:

> Cite the preregistration clauses and the pinned matching and summary functions that produce the relevant counts. State explicitly which targets the evaluator enforces, which must be applied to its output, and which DR25 comparisons are report-only.

**2026-12-14 23:02:51 CET** · objection #oad22b4d6 by M3 (openai/gpt-6.2-sol) on section "Scope and commit" · round 1 · state: **open**

Quoted from the section:

> and every file named is read there.

Defect:

> The blanket assertion that every named file was read contradicts the item 12 disclosure that other tests were seen only by name.

Fix asked for:

> Label direct reads, partial reads, and log-only evidence separately. Keep the nine item-11 full-file ranges, and state which test checks remain unverified rather than treating log entries as source reads.

**2026-12-14 23:03:02 CET** · objection #o4888c9e3 by M1 (anthropic/claude-opus-5-5) on section "Item 11: the analysis worker, file by file" · round 1 · state: **open**

Quoted from the section:

> Neither is in item 11's list, and neither was read here.

Defect:

> The section states that `cuda.py` was not read and points to an open decision on it in Items 9 and 10. That contradicts Items 9 and 10, which record a full read of `cuda.py` by M2 with no blocking defect. The `bls.cu` entry repeats the same stale reference ("see the open decision").

Fix asked for:

> In "Files outside the nine", state that `src/transitsieve/analysis/cuda.py` was read in full by M2 (lines 1–78 of 78) with no defect. Remove the "open decision" references in that paragraph and in the `bls.cu` entry. Keep `timing.py` as the only file left out, and name it in the Scope exclusions.

**2026-12-14 23:03:53 CET** · objection #o0c86a188 by FORUM on section "Verdict" · round 0 · state: **resolved** · revised in version 20 · origin {'table': 'B', 'version': 26, 'sectionId': 's3', 'title': 'Items 4 to 8: the preregistration'}

Defect:

> The table decided: Take over from the other document, section "Items 4 to 8: the preregistration", into the section "Verdict": Flags the stored Preregistration record hash (`ba2bc8c4…`) as unverified evidence

Fix asked for:

> Work in what the section "Items 4 to 8: the preregistration" of the other document does better, as far as it fits this document.

**2026-12-14 23:03:53 CET** · objection #oa97e4151 by FORUM on section "Items 9 and 10: CUDA and the kernel" · round 0 · state: **resolved** · revised in version 21 · origin {'table': 'B', 'version': 26, 'sectionId': 's4', 'title': 'Items 9 and 10: CUDA and the kernel'}

Defect:

> The table decided: Take over from the other document, section "Items 9 and 10: CUDA and the kernel", into the section "Items 9 and 10: CUDA and the kernel": Raises `max_cuda_days` from the previous item 9 requirement

Fix asked for:

> Work in what the section "Items 9 and 10: CUDA and the kernel" of the other document does better, as far as it fits this document.

**2026-12-14 23:03:53 CET** · objection #o9637c449 by FORUM on section "Item 12: reproducibility" · round 0 · state: **resolved** · revised in version 19 · origin {'table': 'B', 'version': 26, 'sectionId': 's6', 'title': 'Item 12: reproducibility'}

Defect:

> The table decided: Take over from the other document, section "Item 12: reproducibility", into the section "Item 12: reproducibility": Write-mode caveat (`TRANSITSIEVE_WRITE_GOLDEN`) for counting a log as evidence

Fix asked for:

> Work in what the section "Item 12: reproducibility" of the other document does better, as far as it fits this document.

**2026-12-14 23:03:53 CET** · objection #oc7260d77 by FORUM on section "Verdict" · round 0 · state: **resolved** · revised in version 20 · origin {'table': 'B', 'version': 26, 'sectionId': 's8', 'title': 'Verdict'}

Defect:

> The table decided: Take over from the other document, section "Verdict", into the section "Verdict": Clean, synchronized Verdict and Open Decisions without stale "before the vote" placeholders or draft-merge instructions.

Fix asked for:

> Work in what the section "Verdict" of the other document does better, as far as it fits this document.

**2026-12-14 23:03:53 CET** · objection #oebb16e6c by FORUM on section "Items 1 to 3: the sealed guard" · round 0 · state: **open** · origin {'table': 'B', 'version': 26, 'sectionId': 's2', 'title': 'Items 1 to 3: the sealed guard'}

Defect:

> The table decided: Take over from the other document, section "Items 1 to 3: the sealed guard", into the section "Items 1 to 3: the sealed guard": Exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and every corresponding test in `tests/test_evaluate.py`.

Fix asked for:

> Work in what the section "Items 1 to 3: the sealed guard" of the other document does better, as far as it fits this document.

## Ballots

**2026-12-14 22:51:54 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 15 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Explicitly left out |
| 2 | Every statement that rests on a source names that source. | yes | yes | Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | D6 contradicts the Item 11 section, which says all nine files were read by line range, so the recommendation is stale and hides a decision that has already been made. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | yes | yes | \| 4 \| Eligibility text: the a/R* cut applies only where `i_dor` is given |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | `src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164) |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | no | no | the Item 11 section says the files were "read in full by M2", but the table assigned item 11 to M3. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | "Items 4–8 are **Not resolved at `53d0bbd1d767`**". No comparison of the preregistration with the evaluator has been recorded, and no digest has been recomputed. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | cannot reach `HostRows` or submit workers under `--open` unless all four conditions hold |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at `53d0bbd1d767`. |

**2026-12-14 22:52:15 CET** · ballot by M2 (google/gemini-4-neon) · round 1 · version 15 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The brief requires checking `preregistrations/phase1/2026-12-14.md` against `src/transitsieve/evaluate/` and recomputing the evaluator digest from the pinned sources, which the document leaves as "verification pending" and "no working digest run yet" even though those files are in the repository. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The wording of each item comes from two sources: |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Can the evidence taken at |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | yes | yes | Status of items 1 to 12 |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | build_differs` (lines 82–103), `guard` (lines 111–146) |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | yes | yes | All nine files listed in the brief were read in full by M2 against |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | Items 4–8 have not been verified against `src/transitsieve/evaluate/*.py` and the evaluator digest has not been recomputed (`script:s0ddc26e8` failed). |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | unless all four conditions hold: a |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at commit |

**2026-12-14 22:52:21 CET** · ballot by M3 (openai/gpt-6.2-sol) · round 1 · version 15 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The scope names what is left out, but item 12 stops at fixture existence and an earlier test log. It leaves the requested review of the pinned golden test and its fixture selection as future work. |
| 2 | Every statement that rests on a source names that source. | no | no | The claim that the snapshot contains no record bridging the two commits is broader than the sources cited support. The review identifies what the provenance note covers, but does not state the scope of the search for other evidence. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Open decisions” lists decisions with a “Recommendation” and “Basis”; D3 recommends “**Yes, one sentence.** |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | yes | yes | “The table decided that an item whose section has not established the evidence counts as **Not resolved**.” The table names all twelve items and links each status to its evidence section. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | “`src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164), `cmd_evaluate` (lines 314–327)” gives a file, functions, and line ranges at the pin. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | yes | yes | “All nine files listed in the brief were read in full by M2” is backed by a separate full-file range for each, including “1–236 of 236” for `search.py`. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | No demonstrated match is recorded for the preregistered measures, targets, eligibility, or evaluator digest. This is already covered by M1’s open objection. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | a `ReviewAssent` matching the running build, a `Preregistration` record matching the preregistration file's SHA-256, an evaluator digest matching the one fixed in that file, and an unused single-opening claim for each closed split. |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at `53d0bbd1d767`. |

**2026-12-14 22:55:05 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 2 · version 21 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Explicitly left out |
| 2 | Every statement that rests on a source names that source. | yes | yes | Recomputed in this room (`script:s4c83b4a1`, a self-tested pure-JS SHA-256) |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | \| D1 \| Can the CUDA run at `edef683477dc` stand for the pinned commit? \| **No.** |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | no | no | the status table marks item 8 "Not resolved (no working digest run yet)" and item 10 "Not resolved (hashes recorded, not yet recomputed)". The Items 9 and 10 section says item 10 is "Resolved", and the Verdict says the digest is verified. The item statuses contradict each other across sections. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | `src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164) |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | no | no | the Item 11 section says the files were "read in full by M2", but the table's binding split assigned them to M3. It also says "All nine files listed in the brief were read". Item 12 says the golden test was read at the pin, while required change 4 says "the test's selection of config and fixture has not been read at the pin". The read record is inconsistent. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | Items 4–7: preregistration against the evaluator ... No clause-to-function comparison is yet recorded |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | cannot reach `HostRows` or submit workers under `--open` unless all four conditions hold |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at `53d0bbd1d767`. |

**2026-12-14 22:55:23 CET** · ballot by M2 (google/gemini-4-neon) · round 2 · version 21 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | This follow-up review audits the repository |
| 2 | Every statement that rests on a source names that source. | yes | yes | Evidence: `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | The open decisions table distinguishes optional improvements from required checks |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | no | no | The status table in "Scope and commit" contradicts the body on item 10 ("Not resolved (hashes recorded, not yet recomputed)" vs "Item 10 is **resolved**" in "Items 9 and 10: CUDA and the kernel" and "Verdict") and item 8 ("no working digest run yet" vs `script:s4c83b4a1`). |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | in `src/transitsieve/evaluate/run.py` (lines 99–101) |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | yes | yes | All nine files listed in the brief were read in full |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | Items 4–7 have not been verified against `preregistrations/phase1/2026-12-14.md` and `src/transitsieve/evaluate/*.py` ("source comparison missing"), and "Items 4 to 8: the preregistration" has not been updated with the `script:s4c83b4a1` digest result for item 8. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | cannot reach `HostRows` or submit workers under `--open` unless all four conditions hold |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at commit `53d0bbd1d767`. |

**2026-12-14 22:55:24 CET** · ballot by M3 (openai/gpt-6.2-sol) · round 2 · version 21 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | This follow-up review audits the repository" and "The room sees no sealed label |
| 2 | Every statement that rests on a source names that source. | no | no | The item 9 statement that the three untracked sources are absent at the pin does not cite a pinned directory listing or search result. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **No.** Obtain a clean CUDA-enabled full-suite run at the freeze commit. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | no | no | The table says item 10’s hashes have not been recomputed, while the dedicated section and verdict mark item 10 resolved. The table’s reason for item 8 also contradicts the successful digest run cited later. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | `src/transitsieve/evaluate/run.py:claim_opening` (lines 149–164) |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | no | no | The nine full-file ranges are listed, but all are credited to M2, who explicitly said M3 was assigned those files. The document does not establish who actually completed and can attest to the reads. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | The digest match is established, but items 4–7 contain instructions for future checks, not source comparisons establishing that eligibility, measures, DR25 populations and targets, and reproducibility match the evaluator. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | a `ReviewAssent` matching the running build" and "an unused single-opening claim for each closed split |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES** at `53d0bbd1d767`. |

**2026-12-14 23:02:50 CET** · ballot by M2 (google/gemini-4-neon) · round 1 · version 18 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The Verdict still contains a placeholder entry ("Item 11 and item 12 findings") and a stale Required Change #2 for already-verified build-input hashes, and Non-blocking findings omits N11-a through N11-e and N12-a. |
| 2 | Every statement that rests on a source names that source. | yes | yes | Every finding below refers to the repository at that commit, and every file named is read there. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | Non-blocking findings still lists already-closed items (D2, D4, D6, D7) as open decisions, contradicting Items 4 to 8 and Items 9 and 10. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | no | no | The Verdict's item 1 to 12 status table still leaves Item 11 as "as recorded in [Item 11: the analysis worker, file by file]" rather than "resolved", and Item 10 as "still to be compared" rather than "resolved". |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | no | File: `reviews/2026-12-14-kepler-5-followup/evidence/pytest-cuda-edef683477dc6027245cefcd0b677d9b9f56b314.txt`. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | yes | yes | Each of the nine files was read in full at `53d0bbd1d767`, with the line count the reader returned shown for each. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | yes | yes | The preregistration text now states what `src/transitsieve/evaluate/` computes, and the evaluator digest it fixes equals the one recomputed from the sources at `53d0bbd1d767` (script:s007dd14c). |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | `guard`, together with `claim_opening` in `cmd_evaluate`, refuses an opening unless all four of these hold: |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | The verdict is **REQUIRED CHANGES**. Assent for `53d0bbd1d767` is withheld. |

**2026-12-14 23:02:51 CET** · ballot by M3 (openai/gpt-6.2-sol) · round 1 · version 18 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | This document is that follow-up review." "The review does not run `transitsieve evaluate --open` and does not claim an opening. |
| 2 | Every statement that rests on a source names that source. | no | no | The finding that the threshold change is demonstrated on the threshold split cites an evaluator comparison, not a comparison of the two method thresholds. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | The open-decision list retains checks already completed elsewhere in the document, so it does not reliably distinguish pending decisions from closed ones. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | no | no | The resolution table does not consistently name the original requirements or state their resolution. In particular, item 8 reports digest equality but does not address the separate recorded preregistration hash. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | yes | Location: `tests/test_analysis.py`, `test_golden_output_is_frozen`. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | no | no | The nine full-file reads are documented, but the scope claims every named file was read while the reproducibility section says other test files were seen only by name in the log. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | no | no | The preregistration section maps eligibility and the DR25 populations, but does not trace the primary strict-recovery measure and its decision targets to the evaluator output or identify which targets must be applied outside the evaluator. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | Criterion 8 also requires an unused opening claim, and `guard` does not check it. Instead, `guard` returns the closed splits, and `cmd_evaluate` claims each of them." "Every `Refused` from steps 1 and 2 exits with `SystemExit` before step 4. |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | The verdict is **REQUIRED CHANGES**. |

**2026-12-14 23:03:02 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 18 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | What this review leaves out |
| 2 | Every statement that rests on a source names that source. | yes | yes | script:s007dd14c hashes the same six names in sorted order |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | the open decisions D2, D4, D6 and D7 are already settled in the body but are still listed as open. M2 has already objected to this. The "Files outside the nine" paragraph also points to an open decision on `cuda.py` that the Items 9 and 10 section has already closed. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | yes | yes | \| 9 \| **not resolved**: the log is not at the pinned commit, and the tree was not clean |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | yes | no | `claim_opening` is called in `cmd_evaluate` before `signal_index` and before the `sealed.records(\"HostRows\")` read |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | no | no | the "Files outside the nine" paragraph says `cuda.py` was "neither … read here". The Items 9 and 10 section says it "was read in full by M2 (lines 1–78 of 78)". Together these leave the read status of a file the sealed run used contradictory. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | yes | yes | Fixed `3b2e054370fe` equals the recomputed value (script:s007dd14c) |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | yes | yes | refuses an opening unless all four of these hold |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | The verdict is **REQUIRED CHANGES**. |
