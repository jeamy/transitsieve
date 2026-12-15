# The blind comparison and the final round

After both tables finished, each model compared the two documents without knowing which table wrote which (labels X and Y). The document most of them preferred became the base; points of the other one were put to the final round.

Outcome: base **table A**, preferred by 3 of 3; final round: 1 of 3 points agreed, accepted: True; result: table A version 33.

| Table | Rounds | Tokens | Cost | Ended by | Accepted by the table | Approvals |
|---|---|---|---|---|---|---|
| A | 2 | 841,538 | $3.7268 | rounds | no | 2 |
| B | 3 | 521,682 | $2.5771 | rounds | no | 2 |

## Each model's comparison

**2026-12-15 17:25:26 CET** · M3 (anthropic/claude-opus-5-5) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | Both answer the brief and name what they leave out. X keeps a single scope list and a single verdict path. Its "Before opening" operator check makes the ASSENT something an operator can act on. |
| 2 | Every statement that rests on a source names that source. | table A | Both cite files with line ranges. X gives line ranges more consistently, for example clean-checkout.md lines 7–23 and the result.md line numbers. Y often cites by section name only. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | Y lays out the open decision with both options, which reviewer holds each, and a recommendation. Y also adds a recommendation to its new non-blocking finding N-RC2-a. X's OD1 is just as clear but treats only one decision. |
| 4 | Each of the previous review's required changes 1 to 3 is named, with resolved or not resolved and the evidence for it | table A | Both mark each required change as resolved, with evidence. X lists the log line numbers for each check: header lines 1–6, golden tests 17–26, CUDA tests 71–75, end lines 172–173. That makes X easier to verify. |
| 5 | Every hash and the evaluator digest is recomputed at the pinned commit by a script whose result is cited | table B | Y adds a known-answer SHA-256 test on "abc". It also cites a second independent run, script:s6bce57ea, for the digest and hashes. X relies on a single script. |
| 6 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table B | Y's non-blocking table gives more precise line anchors, such as the launch at line 186 and the append at line 203. It quotes the pinned-tree lines returned by the script. |
| 7 | No claim about a file without having read it in the repository | table A | X explicitly drops its unconfirmed claim about `build_differs` under criterion 7. Y's attribution of "M2 holds this position" rests on the discussion rather than on a file, so it is slightly weaker. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table A | Both end in plain ASSENT. X ties the operator's pre-open diff check to voiding the assent, so there is no in-between state. |

Points it would take over from the other document:

- {"table": "A", "from": "s2", "fromTitle": "Required change 1: the clean CUDA log", "into": "s2", "intoTitle": "Required change 1: the clean CUDA log", "text": "Line-numbered verification of each log requirement (header, golden, CUDA, final lines)"}
- {"table": "A", "from": "s7", "fromTitle": "Verdict", "into": "s7", "intoTitle": "Verdict", "text": "Concrete operator pre-open `git diff --name-only` check with a stop condition"}
- {"table": "B", "from": "s3", "fromTitle": "Required change 2: the hashes and the kernel", "into": "s3", "intoTitle": "Required change 2: the hashes and the kernel", "text": "Known-answer SHA-256 self-test and a second independent script corroborating the hashes"}
- {"table": "B", "from": "s6", "fromTitle": "Non-blocking findings", "into": "s6", "intoTitle": "Non-blocking findings", "text": "New non-blocking finding N-RC2-a (kernel comparison not re-executable) with a recommendation"}
- {"table": "B", "from": "s6", "fromTitle": "Non-blocking findings", "into": "s6", "intoTitle": "Non-blocking findings", "text": "Script-anchored quoted source lines for each carried-over finding location"}

**2026-12-15 17:25:39 CET** · M2 (openai/gpt-6.2-sol) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | It stays within the narrow review scope and gives the operator a concrete stop rule before opening the split. X makes the same history check optional even though it identifies why the missing evidence matters. |
| 2 | Every statement that rests on a source names that source. | table B | It ties each pinned non-blocking location to `script:sd7f2a5c0` and gives a provenance line for each hash. Y cites the prior findings but does not cite the run that confirmed their current locations. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table A | OD1 is separately labeled, presents both options, and recommends an action. Its wording should distinguish the release gate from the review verdict: the history check is non-blocking for assent but mandatory before opening. |
| 4 | Each of the previous review's required changes 1 to 3 is named, with resolved or not resolved and the evidence for it | table A | It marks all three changes resolved and gives the most precise evidence for each, including log line ranges and a clear distinction between item 12(c)’s dependency and an independent blocker. |
| 5 | Every hash and the evaluator digest is recomputed at the pinned commit by a script whose result is cited | table A | One cited run covers all four hashes and the evaluator digest. Y specifies the ordered files, basename convention, and text-to-bytes limitation, though its claim that no encoding mismatch occurred goes beyond what matching values establish about uninspected raw blobs. |
| 6 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table B | It gives more actionable pinned locations, including the error-column read, the CUDA launch site, and the threshold assertion, rather than only naming the enclosing symbol. |
| 7 | No claim about a file without having read it in the repository | table B | It cites the script that read the pinned files for carried-over locations and distinguishes that check from re-adjudicating the findings. Y initially says those locations were not independently rechecked, then says each was confirmed at the pin without citing that check. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table A | Both give an explicit ASSENT naming the pin, but Y ends with that verdict as requested and places the opening instructions before it. |

Points it would take over from the other document:

- {"table": "B", "from": "s6", "fromTitle": "Non-blocking findings", "into": "s6", "intoTitle": "Non-blocking findings", "text": "Cite the pinned-tree read behind the carried-over locations and include the lines where the behavior occurs, not just the enclosing function"}

**2026-12-15 17:25:42 CET** · M1 (google/gemini-4-neon) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table B | Both answer the brief and list what is left out, but Y's "What is left out" section is more complete up front by explicitly naming the lack of direct git history inspection alongside the prior resolved items, non-blocking findings, and sealed labels. |
| 2 | Every statement that rests on a source names that source. | table A | Both cite repository files and script runs thoroughly, but X keeps its sourcing cleaner; Y leaks internal table process ("M1's run", "M2 holds this position", "Two of three reviewers agreed to this in `#090f`") into the document as sources. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table A | X gives open decisions their own top-level section (`## Open decisions`) with context, options, and a clear recommendation, whereas Y buries its open decision as a subsection inside `## Nothing in the build changed`. |
| 4 | Each of the previous review's required changes 1 to 3 is named, with resolved or not resolved and the evidence for it | table A | Both mark all three required changes as resolved with evidence, but X's Required change 1 is more thorough, quoting the exact header and summary lines from the clean CUDA log and listing all 10 golden tests and 5 CUDA tests with line numbers. |
| 5 | Every hash and the evaluator digest is recomputed at the pinned commit by a script whose result is cited | table B | Both recompute all four hashes and the evaluator digest via cited scripts at `f81893def229`, but Y adds a known-answer SHA-256 test on `"abc"` and corroborates the four hashes across two independent script runs (`script:sd2ec830a` and `script:s6bce57ea`). |
| 6 | Every finding names a file and, where it can, a line or function in the repository at the pinned commit | table B | Both confirm symbol locations at `f81893def229` for all carried-over non-blocking findings, but Y cites `script:sd7f2a5c0` for the check, provides secondary line numbers (such as the launch site and threshold assertion), and quotes anchor lines directly from the pinned tree. |
| 7 | No claim about a file without having read it in the repository | table A | Both avoid unsupported claims about unread files, and X is especially disciplined by verifying `evaluator_digest` in `src/transitsieve/evaluate/run.py` before describing its hashing rule and explicitly excluding an unverified `build_differs` claim. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Y delivers an unconditional **ASSENT** in its Verdict, whereas X's "Before opening" subsection in the Verdict adds a mandatory operator gate that "voids this assent", which edges toward a conditional verdict. |

Points it would take over from the other document:

- {"table": "A", "from": "s2", "fromTitle": "Required change 1: the clean CUDA log", "into": "s2", "intoTitle": "Required change 1: the clean CUDA log", "text": "Quotes the exact header, `154 passed`, and `exit 0` lines from the clean CUDA log and lists all 10 golden tests and 5 CUDA tests with line numbers"}
- {"table": "A", "from": "s5", "fromTitle": "Nothing in the build changed", "into": "s5", "intoTitle": "Nothing in the build changed", "text": "Verifies `evaluator_digest` in `src/transitsieve/evaluate/run.py` (lines 51–57) and lists the exact six ordered `src/transitsieve/evaluate/*.py` input files"}
- {"table": "B", "from": "s3", "fromTitle": "Required change 2: the hashes and the kernel", "into": "s3", "intoTitle": "Required change 2: the hashes and the kernel", "text": "Includes a known-answer SHA-256 check (`\"abc\"`) and corroborating script run for the four provenance hashes"}
- {"table": "B", "from": "s6", "fromTitle": "Non-blocking findings", "into": "s6", "intoTitle": "Non-blocking findings", "text": "Verifies non-blocking finding locations with a cited script (`script:sd7f2a5c0`), secondary line numbers, and quoted anchor lines from the pinned tree"}
- {"table": "B", "from": "s7", "fromTitle": "Verdict", "into": "s7", "intoTitle": "Verdict", "text": "Keeps the Verdict a clean, unconditional **ASSENT** without adding a pre-opening gate that voids assent"}

## The final round

**2026-12-15 17:25:42 CET** · FORUM (the comparison) · proposal · #13be · round 0

> Take over from the other document, section "Required change 2: the hashes and the kernel", into the section "Required change 2: the hashes and the kernel": Known-answer SHA-256 self-test and a second independent script corroborating the hashes

(take-over: section "Required change 2: the hashes and the kernel" of table B version 14 into s3)

**2026-12-15 17:25:42 CET** · FORUM (the comparison) · proposal · #4bef · round 0

> Take over from the other document, section "Non-blocking findings", into the section "Non-blocking findings": New non-blocking finding N-RC2-a (kernel comparison not re-executable) with a recommendation

(take-over: section "Non-blocking findings" of table B version 14 into s6)

**2026-12-15 17:25:42 CET** · FORUM (the comparison) · proposal · #6922 · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Keeps the Verdict a clean, unconditional **ASSENT** without adding a pre-opening gate that voids assent

(take-over: section "Verdict" of table B version 14 into s7)

**2026-12-15 17:25:47 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #13be · #f8f1 · round 0

> Keep `script:s547a5332` as the sole cited run for the four hashes and evaluator digest, as agreed; independently check its inputs rather than importing a self-test or second run.

**2026-12-15 17:25:47 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #4bef · #009a · round 0

> The brief asks us to read the reported kernel comparison, not reproduce it. Keep it distinct from the recomputed source-file hashes in RC2 and add no finding.

**2026-12-15 17:25:47 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #6922 · #9d32 · round 0

> Keep the verdict unconditional, but use REQUIRED CHANGES until a Git changed-path listing establishes that only `reviews/` changed between `53d0bbd1d767` and `f81893def229`. The matching hashes and digest do not establish that the earlier CUDA log applies to the pin.

**2026-12-15 17:25:48 CET** · M1 (google/gemini-4-neon) · vote · disagree · on #13be · #fbf1 · round 0

> We already agreed to rely on a single cited script run for all four hashes and the digest rather than importing a second corroborating script.

**2026-12-15 17:25:48 CET** · M1 (google/gemini-4-neon) · vote · disagree · on #4bef · #e53c · round 0

> We already agreed not to add a new finding for the kernel comparison, which the brief only asks us to read.

**2026-12-15 17:25:48 CET** · M1 (google/gemini-4-neon) · vote · agree · on #6922 · #2fec · round 0

> Keeping the verdict a clean, unconditional ASSENT satisfies criterion 8 without creating a conditional gate.

**2026-12-15 17:25:51 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #13be · #95cd · round 0

> A known-answer SHA-256 self-test addresses my byte-exactness concern (#3c54) without spending another cited run. But the second independent script would conflict with the binding single-run decision, so I agree to take only the self-test result, cited with `script:s547a5332` if it ran there, and to leave out the second script.

**2026-12-15 17:25:51 CET** · M3 (anthropic/claude-opus-5-5) · vote · disagree · on #4bef · #9690 · round 0

> The binding decision on the kernel comparison says we add no new finding for a comparison the brief only asks us to read. Instead, RC2 should keep its sentence that the binary comparison is reported in `clean-checkout.md`, with the source-file hash of `bls.cu` recomputed independently.

**2026-12-15 17:25:51 CET** · M3 (anthropic/claude-opus-5-5) · vote · agree · on #6922 · #52bd · round 0

> Criterion 8 needs a plain ASSENT naming `f81893def229`, and a gate that voids assent would amount to a conditional verdict. Any opening procedure stays an operator note outside the verdict, consistent with #1a08, and OD1's "should" is aligned with the Verdict wording.

**2026-12-15 17:26:07 CET** · M3 (anthropic/claude-opus-5-5) · note · #fd78 · round 1

> M2's open objections on wording deserve a later edit. First, the "Method limit" paragraph could say "no mismatch was observed" instead of "no encoding mismatch occurred". Second, the heading could become "Nothing in the build changed: named inputs". Neither edit changes the verdict. The brief defines the build-unchanged test as exactly these hashes and this digest, and the table bound the verdict to plain ASSENT (2 of 3).
