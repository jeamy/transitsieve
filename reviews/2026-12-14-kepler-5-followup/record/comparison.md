# The blind comparison and the final round

After both tables finished, each model compared the two documents without knowing which table wrote which (labels X and Y). The document most of them preferred became the base; points of the other one were put to the final round.

Outcome: base **table A**, preferred by 2 of 3; final round: 5 of 5 points agreed, accepted: False; result: table A version 18.

| Table | Rounds | Tokens | Cost | Ended by | Accepted by the table | Approvals |
|---|---|---|---|---|---|---|
| A | 1 | 1,149,743 | $6.5504 | budget | no | 0 |
| B | 2 | 1,072,501 | $5.3559 | checks | no | 0 |

## Each model's comparison

**2026-12-14 23:03:16 CET** · M1 (anthropic/claude-opus-5-5) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | X answers every part of the brief: all twelve items, the digest recomputation and the key coverage. It also names its exclusions, including `timing.py` and the lines of `test_analysis.py` it did not read. Y leaves items 4–7 unexamined and calls that a gap, so it does not answer that part of the brief. |
| 2 | Every statement that rests on a source names that source. | table A | X backs its claims with quotes from named files and with script ids. Y cites more line numbers but also states line ranges that contradict each other (test lines 71–79 vs 74–83). |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table A | X lists its open decisions D1–D7, each with options and a recommendation. Y has D1–D5 with recommendations, which is fine, but some of X's are stale (D2 and D7 are already settled in the text). |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | table A | X decides all twelve items with evidence. Y leaves 4–7 "not resolved" only because it did not do the comparison, which is not evidence about the code. X's own weak point is item 11, which its verdict table shows only as "as recorded". |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table B | Y gives line ranges for nearly every function. X names functions and gives fewer lines. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | table A | In X both item-11 readers read in full, with a two-reader claim. In Y one reader reads all files. Both read every file, but X also reads `cuda.py`. Its D6 still says that file is unread, which is inconsistent. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | table A | X checks eligibility, SNR, the DR25 keys, the `i_dur` unit and the digest against the code. Y checks only the digest. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | table A | Both cover all four conditions. X also covers the claim-order caveat (N1-a) and the test gaps. Y adds line-level ordering and is roughly equal. |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table A | Both end with REQUIRED CHANGES. X's verdict, however, keeps placeholder entry 3 and stale D2/D4 wording that should be cleaned up before it is final. |

Points it would take over from the other document:

- {"table": "A", "from": "s3", "fromTitle": "Items 4 to 8: the preregistration", "into": "s3", "intoTitle": "Items 4 to 8: the preregistration", "text": "Clause-by-clause comparison of the preregistration against `eligibility.py` and `dr25_reference`, with quotes"}
- {"table": "A", "from": "s5", "fromTitle": "Item 11: the analysis worker, file by file", "into": "s5", "intoTitle": "Item 11: the analysis worker, file by file", "text": "Config key coverage table mapping every key to the function that uses it"}
- {"table": "A", "from": "s6", "fromTitle": "Item 12: reproducibility", "into": "s6", "intoTitle": "Item 12: reproducibility", "text": "Explains why the kepler-5 fixture equals kepler-4: the SDEs lie above 10, plus a rollback hash table"}
- {"table": "B", "from": "s3", "fromTitle": "Items 4 to 8: the preregistration", "into": "s8", "intoTitle": "Verdict", "text": "Flags the stored Preregistration record hash (`ba2bc8c4…`) as unverified evidence"}
- {"table": "B", "from": "s4", "fromTitle": "Items 9 and 10: CUDA and the kernel", "into": "s4", "intoTitle": "Items 9 and 10: CUDA and the kernel", "text": "Raises `max_cuda_days` from the previous item 9 requirement"}
- {"table": "B", "from": "s6", "fromTitle": "Item 12: reproducibility", "into": "s6", "intoTitle": "Item 12: reproducibility", "text": "Write-mode caveat (`TRANSITSIEVE_WRITE_GOLDEN`) for counting a log as evidence"}

**2026-12-14 23:03:21 CET** · M3 (openai/gpt-6.2-sol) prefers **table B**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table B | It states its exclusions more precisely and carries the prior review’s `max_cuda_days` requirement into a concrete action. X does more of the preregistration comparison, but contradicts itself about what was read and verified. |
| 2 | Every statement that rests on a source names that source. | table B | It more consistently distinguishes pinned source reads, executed logs, and provenance assertions. X says the `scripts/build-cuda.sh` and `uv.lock` hashes both match and remain uncompared. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | Its decision table gives a recommendation and evidence for each decision. X leaves decisions open after other sections say they are settled, including the `i_dur` unit and the evaluator file list. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | table B | Its status table names all twelve requirements and separates completed checks from missing evidence, notably for items 8 and 9. X gives two incompatible accounts of item 10 and leaves an editorial placeholder for items 11 and 12 in the verdict. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table B | It generally gives more precise function and line references, especially for the guard and item 11. Its conflicting line ranges for the golden test still need correction. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | table B | Both report full reads of the nine item-11 files. Y gives one consistent coverage record and explicitly excludes the CUDA wrapper; X says that wrapper was both read in full and not read. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | table A | It actually maps the physical cut, prepared-series SNR, DR25 populations, and stored-row aggregation to evaluator functions. Y mostly lists those comparisons as work to do. X still needs an explicit check of the preregistered decision targets. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | table B | Both trace the four prerequisites before `HostRows` is read. Y more clearly distinguishes what the guard enforces from what the review has verified: a matching file digest does not prove that the separate `Preregistration` record holds the expected hash. |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both end in **REQUIRED CHANGES**, but Y’s verdict is more actionable as written. X includes a placeholder and makes a hash comparison blocking after saying it was completed. |

Points it would take over from the other document:

- {"table": "A", "from": "s3", "fromTitle": "Items 4 to 8: the preregistration", "into": "s3", "intoTitle": "Items 4 to 8: the preregistration", "text": "Supplies the clause-to-code evidence Y leaves unfinished: the `physical` missing-value branches, the prepared-series SNR calculation, and the DR25 denominator selectors."}
- {"table": "B", "from": "s6", "fromTitle": "Item 12: reproducibility", "into": "s6", "intoTitle": "Item 12: reproducibility", "text": "Identifies the golden-test write mode that can turn the assertion into a comparison against freshly written output. The rerun should explicitly unset `TRANSITSIEVE_WRITE_GOLDEN`, not merely omit it from the command line."}

**2026-12-14 23:03:42 CET** · M2 (google/gemini-4-neon) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | Y actually completes the brief's review of items 4–8 against the evaluator code and clearly names what it leaves out; X leaves items 4–7 unperformed as "evidence gaps" despite having the files in the pinned repository. |
| 2 | Every statement that rests on a source names that source. | table A | Both cite files, quotes, and script IDs well, but Y grounds its claims across all evaluator, provenance, and analysis files (including `eligibility.py`, `references.py`, `scripts/build-cuda.sh`, and `uv.lock`), whereas X omits the evaluator source citations for items 4–7. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | X's Open Decisions table (D1–D5) is concise, current, and consistent with the rest of the document; Y's Open Decisions (D1–D7) contain stale "before the vote" items (D2, D4, D6, D7) that were already resolved in earlier sections. |
| 4 | Each of the previous review's items 1 to 12 is named, with resolved or not resolved and the evidence for it | table A | Y names items 1–12 with concrete evidence that actually resolves items 1–8, 10, and 11 while withholding assent on 9 and 12; X leaves items 4–8 unresolved only because the review work was not finished. |
| 5 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table A | Y surfaces concrete, well-located findings across the codebase (including N1-a, N1-b, N4-a, N11-a through N11-e, and N12-a) with specific files, functions, and lines. |
| 6 | No claim about the code without having read it in the repository; every file of item 11 is read in full | table A | Both read all nine item-11 files in full with line counts, but Y has two independent readers per file, also reads `src/transitsieve/analysis/cuda.py` in full, and actually reads the evaluator modules for items 4–8. |
| 7 | The preregistration's measures, targets, eligibility and evaluator digest match what the evaluator computes | table A | Y verifies the eligibility rule, expected-SNR inputs, all three DR25 comparisons (`same_trains`, `unfiltered`, `physical`), the reproducibility clause, and the evaluator digest (`3b2e054370fe`) against the code; X only verifies the evaluator digest and skips items 4–7. |
| 8 | The sealed guard cannot be passed without ReviewAssent for the running build, the recorded preregistration hash, the preregistered evaluator digest and an unused opening claim | table B | Both establish all four guard conditions, but X gives tighter, exact line-by-line citations for `src/transitsieve/evaluate/run.py` and `tests/test_evaluate.py` without leaving open caveats. |
| 9 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both end with an unambiguous `REQUIRED CHANGES` verdict, but X's Verdict section is clean and internally consistent, whereas Y's Verdict retains stale draft placeholders ("this section was written before those sections were filled in", "if they record none: this entry is deleted"). |

Points it would take over from the other document:

- {"table": "B", "from": "s8", "fromTitle": "Verdict", "into": "s8", "intoTitle": "Verdict", "text": "Clean, synchronized Verdict and Open Decisions without stale \"before the vote\" placeholders or draft-merge instructions."}
- {"table": "B", "from": "s4", "fromTitle": "Items 9 and 10: CUDA and the kernel", "into": "s4", "intoTitle": "Items 9 and 10: CUDA and the kernel", "text": "Explicitly checks that `max_cuda_days` is unaddressed in `provenance/phase1-sealed-kepler-5.md` and `config/method-kepler-5.toml` (item 9) and notes the `TRANSITSIEVE_WRITE_GOLDEN=1` write-mode caveat in `tests/test_analysis.py` (item 12)."}
- {"table": "B", "from": "s2", "fromTitle": "Items 1 to 3: the sealed guard", "into": "s2", "intoTitle": "Items 1 to 3: the sealed guard", "text": "Exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and every corresponding test in `tests/test_evaluate.py`."}
- {"table": "A", "from": "s3", "fromTitle": "Items 4 to 8: the preregistration", "into": "s3", "intoTitle": "Items 4 to 8: the preregistration", "text": "Completes the full clause-to-code verification of items 4–8 (eligibility, expected SNR, all three DR25 comparisons including `i_dur` units in `references.py`, reproducibility clause, and second-model confirmation of the evaluator file list)."}
- {"table": "A", "from": "s4", "fromTitle": "Items 9 and 10: CUDA and the kernel", "into": "s4", "intoTitle": "Items 9 and 10: CUDA and the kernel", "text": "Recomputes and confirms all four build-input hashes (`bls.cu`, `scripts/build-cuda.sh`, `uv.lock`, `config/method-kepler-5.toml`), hashes rollback configs `kepler-0..6`, explains why the kepler-5 golden fixture equals kepler-4, and reads `src/transitsieve/analysis/cuda.py` in full."}
- {"table": "A", "from": "s5", "fromTitle": "Item 11: the analysis worker, file by file", "into": "s5", "intoTitle": "Item 11: the analysis worker, file by file", "text": "Identifies concrete non-blocking code and test findings across the guard and analysis worker (`signal_index` after `claim_opening` consuming an opening, test gaps in `test_evaluate.py`, and N11-a through N11-e)."}

## The final round

**2026-12-14 23:03:42 CET** · FORUM (the comparison) · proposal · #bbd6 · round 0

> Take over from the other document, section "Items 4 to 8: the preregistration", into the section "Verdict": Flags the stored Preregistration record hash (`ba2bc8c4…`) as unverified evidence

(take-over: section "Items 4 to 8: the preregistration" of table B version 26 into s8)

**2026-12-14 23:03:42 CET** · FORUM (the comparison) · proposal · #4a13 · round 0

> Take over from the other document, section "Items 9 and 10: CUDA and the kernel", into the section "Items 9 and 10: CUDA and the kernel": Raises `max_cuda_days` from the previous item 9 requirement

(take-over: section "Items 9 and 10: CUDA and the kernel" of table B version 26 into s4)

**2026-12-14 23:03:42 CET** · FORUM (the comparison) · proposal · #1819 · round 0

> Take over from the other document, section "Item 12: reproducibility", into the section "Item 12: reproducibility": Write-mode caveat (`TRANSITSIEVE_WRITE_GOLDEN`) for counting a log as evidence

(take-over: section "Item 12: reproducibility" of table B version 26 into s6)

**2026-12-14 23:03:42 CET** · FORUM (the comparison) · proposal · #9410 · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Clean, synchronized Verdict and Open Decisions without stale "before the vote" placeholders or draft-merge instructions.

(take-over: section "Verdict" of table B version 26 into s8)

**2026-12-14 23:03:42 CET** · FORUM (the comparison) · proposal · #7b22 · round 0

> Take over from the other document, section "Items 1 to 3: the sealed guard", into the section "Items 1 to 3: the sealed guard": Exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and every corresponding test in `tests/test_evaluate.py`.

(take-over: section "Items 1 to 3: the sealed guard" of table B version 26 into s2)

**2026-12-14 23:03:48 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #bbd6 · #496e · round 0

> The `ba2bc8c4…` preregistration record hash has not been recomputed by a script yet. Criterion 8 needs a recorded preregistration hash, so the Verdict should list it as missing evidence. It should not be called a code defect, and it should block assent until a `script:<id>` confirms it.

**2026-12-14 23:03:48 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #4a13 · #5fde · round 0

> Item 9 requires CUDA-day provenance. If `max_cuda_days` in `provenance/phase1-sealed-kepler-5.md` is not checked against the previous requirement, item 9 cannot be marked resolved. The section should name the value, its source and whether it matches.

**2026-12-14 23:03:48 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #1819 · #88f7 · round 0

> A log produced with `TRANSITSIEVE_WRITE_GOLDEN` set rewrites the fixtures it compares against. Such a log cannot count as item 12 evidence. The section should require the executed log to show write-mode off.

**2026-12-14 23:03:48 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #9410 · #586a · round 0

> Criteria 3 and 9 need a clean Verdict and Open Decisions. Leftover "before the vote" placeholders and merge notes make the Verdict read as something in between, so they must go.

**2026-12-14 23:03:48 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #7b22 · #0b16 · round 0

> This matches my #4c18. The ranges are `guard` 111–146, `build_differs` 82–103 and `claim_opening` 149–164, plus each test in `tests/test_evaluate.py`. These line numbers satisfy criterion 5. I will add the lines for `preregistered_evaluator` and `cmd_evaluate` too.

**2026-12-14 23:03:50 CET** · M2 (google/gemini-4-neon) · vote · agree · on #bbd6 · #a574 · round 0

> Flagging the stored Preregistration record hash as unverified evidence aligns with our binding rule to distinguish missing evidence from confirmed code defects and strengthens criterion 1 and criterion 8.

**2026-12-14 23:03:50 CET** · M2 (google/gemini-4-neon) · vote · agree · on #4a13 · #5bab · round 0

> Explicitly addressing `max_cuda_days` from the previous item 9 requirement ensures full traceability under criterion 4.

**2026-12-14 23:03:50 CET** · M2 (google/gemini-4-neon) · vote · agree · on #1819 · #503e · round 0

> Recording the `TRANSITSIEVE_WRITE_GOLDEN` write-mode caveat is a concrete, relevant check for counting the executed log as reproducibility evidence under item 12.

**2026-12-14 23:03:50 CET** · M2 (google/gemini-4-neon) · vote · agree · on #9410 · #80da · round 0

> Removing stale pre-vote placeholders and draft-merge instructions makes the Verdict and Open Decisions clean, synchronized, and ready for final review.

**2026-12-14 23:03:50 CET** · M2 (google/gemini-4-neon) · vote · agree · on #7b22 · #83ce · round 0

> Adding exact line-number citations for every guard function in `src/transitsieve/evaluate/run.py` and its tests in `tests/test_evaluate.py` directly strengthens criterion 5.

**2026-12-14 23:03:53 CET** · M3 (openai/gpt-6.2-sol) · vote · agree · on #bbd6 · #499c · round 0

> If no pinned-source check verifies `ba2bc8c4…` against the recorded preregistration, list it as a blocking evidence gap, not a confirmed mismatch or a substitute for the evaluator digest check.

**2026-12-14 23:03:53 CET** · M3 (openai/gpt-6.2-sol) · vote · agree · on #4a13 · #cbde · round 0

> Check `max_cuda_days` against the exact wording of prior item 9 and cite both the requirement and the pinned evidence; distinguish a verified coverage gap from missing evidence.

**2026-12-14 23:03:53 CET** · M3 (openai/gpt-6.2-sol) · vote · agree · on #1819 · #45f8 · round 0

> A run with `TRANSITSIEVE_WRITE_GOLDEN` enabled can show fixture generation, but not comparison against unchanged committed fixtures; require evidence of a comparison-mode run.

**2026-12-14 23:03:53 CET** · M3 (openai/gpt-6.2-sol) · vote · agree · on #9410 · #10a4 · round 0

> Remove draft instructions and make Open Decisions, the item table, and the Verdict agree on which evidence gaps or defects still block assent.

**2026-12-14 23:03:53 CET** · M3 (openai/gpt-6.2-sol) · vote · agree · on #7b22 · #14a2 · round 0

> Add exact citations for each guard function and corresponding test after checking the line numbers and test coverage at `53d0bbd1d767`, rather than copying them unverified.
