# The blind comparison and the final round

After both tables finished, each model compared the two documents without knowing which table wrote which (labels X and Y). The document most of them preferred became the base; points of the other one were put to the final round.

Outcome: base **table B**, preferred by 2 of 3; final round: 4 of 4 points agreed, accepted: False; result: table B version 13.

| Table | Rounds | Tokens | Cost | Ended by | Accepted by the table | Approvals |
|---|---|---|---|---|---|---|
| A | 2 | 466,196 | $2.5044 | budget | no | 0 |
| B | 3 | 372,353 | $1.7550 | rounds | no | 1 |

## Each model's comparison

**2026-12-17 21:40:45 CET** · M1 (anthropic/claude-opus-5-5) prefers **table B**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table B | Y states what it leaves out under "What did not change" and "Not reviewed again", naming N-P1/N-P2 with lines. It also says why `batch/run.py` touches arm C. X mentions scope only inside an open decision. |
| 2 | Every statement that rests on a source names that source. | table B | Y gives the stat source for each file in a "Stat (owner)" column and separates it from what was observed at the pinned commit. X's table mixes the owner's stat with its own reading. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table B | Y gives the preregistration blocker an explicit recommendation with two branches. X lists more open decisions, each with a recommendation, but does not make clear which one blocks. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | table B | Y gives line ranges for nearly every function, for example `arm_b` 62–69, `arm_c` 72–93, `admit` 130–137 and `_admit` 206–207. X often names `budget.py` functions without lines. |
| 5 | No claim about the code without having read it in the repository | table B | Y shows it read the code in concrete detail: the `costUsd` fallback, `DigestConflict`, `CAP_EUR`, and the `run/intent` journal key. X is plausible but less specific. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | table B | Both recomputed the digest by script and matched it. Y states the script ran at `617a5d352f5b` and cites the preregistration's digest lines, so it is slightly more traceable. |
| 7 | Each open item ends resolved or not resolved, with the reason | table B | Both end each item with resolved and a reason. Y also says how the open preregistration item closes. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both give REQUIRED CHANGES with a file and a reason. Y adds the condition under which the verdict becomes ASSENT naming `617a5d352f5b`, and states that nothing else is required. |

Points it would take over from the other document:

- {"table": "A", "from": "s2", "fromTitle": "R-B1", "into": "s2", "intoTitle": "R-B1", "text": "Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)"}
- {"table": "A", "from": "s3", "fromTitle": "R-B2", "into": "s3", "intoTitle": "R-B2", "text": "Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`"}
- {"table": "A", "from": "s4", "fromTitle": "N-B2 and the frozen paths", "into": "s4", "intoTitle": "N-B2 and the frozen paths", "text": "Recommends recording the later-interval diff in `notes.md` beside the earlier one"}
- {"table": "B", "from": "s1", "fromTitle": "Changes since eb698f7", "into": "s1", "intoTitle": "Changes since eb698f7", "text": "Uses a script to verify that the gate lines quoted in `result.md` are unchanged (draft lines 129–130), which narrows the blocker"}
- {"table": "B", "from": "s5", "fromTitle": "Verdict", "into": "s5", "intoTitle": "Verdict", "text": "Gives a closure path that turns the verdict into ASSENT if the hunks fall only in \"The arms\" or \"Budget\""}
- {"table": "B", "from": "s1", "fromTitle": "Changes since eb698f7", "into": "s1", "intoTitle": "Changes since eb698f7", "text": "Gives per-file stat counts sourced to the owner"}

**2026-12-17 21:40:57 CET** · M2 (openai/gpt-6.2-sol) prefers **table A**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table A | It covers all requested checks, names what stays out of scope, and keeps the follow-up short. Its patch request reopens only findings the diff actually affects. |
| 2 | Every statement that rests on a source names that source. | table B | It gives more precise source references for the budget findings and clearly separates the owner’s diff stat from observations of the pinned files. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table A | It labels the open decisions and gives a recommendation for each, including optional test coverage and recordkeeping, without turning them into freeze conditions. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | table B | Its budget findings identify the relevant functions and line ranges for accounting, admission, and the resume guard more precisely. |
| 5 | No claim about the code without having read it in the repository | table B | Both report reading the pinned source, but X more consistently ties its implementation claims to specific code and distinguishes what it read from what it could not verify without the patch. The comparison itself does not independently verify either document’s repository access. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | table B | Both report a script-recomputed SHA-256 and a match to the preregistration. X more explicitly identifies the hashed file as the one at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | table A | Each of the three requested sections ends with one explicit resolution and reason. X gives N-B2 and the frozen paths separate resolutions rather than closing the combined section with one. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table A | It gives one unambiguous verdict, REQUIRED CHANGES, with a file and reason. It avoids putting a hypothetical future ASSENT in the verdict section. |

Points it would take over from the other document:

- {"table": "B", "from": "s3", "fromTitle": "R-B2", "into": "s3", "intoTitle": "R-B2", "text": "Names the exact arm C accounting records and distinguishes the fallback for a completed run with no reported cost from the commitment for a run still in progress."}
- {"table": "A", "from": "s2", "fromTitle": "R-B1", "into": "s2", "intoTitle": "R-B1", "text": "Identifies both anchor sets, not just the anchor basenames, and distinguishes what was checked against the preregistration from what the regression test asserts."}
- {"table": "A", "from": "s3", "fromTitle": "R-B2", "into": "s3", "intoTitle": "R-B2", "text": "Explains that admission is checked again after a crash if no run intent was recorded, and proposes a direct, non-blocking resume test."}
- {"table": "A", "from": "s5", "fromTitle": "Verdict", "into": "s5", "intoTitle": "Verdict", "text": "Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known."}

**2026-12-17 21:41:00 CET** · M3 (google/gemini-4-neon) prefers **table B**

| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |
|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | table B | Y explicitly lists what did not change and what is left out (naming `decide.py`, `draw.py`, arm A, arm C reranking/verification, kepler-5 digests, `PoolScore`, and prior non-blocking findings such as N-P1 and N-P2), and checks the quoted gate lines from `result.md` against the pinned draft. |
| 2 | Every statement that rests on a source names that source. | table B | Both cite their sources well, but Y is more thorough—giving per-file owner diff stats, exact `result.md` line citations for prior findings and gate quotes, and script citations for both the SHA-256 and gate-line checks. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | table A | X lists every open decision with a recommendation in dedicated blocks, whereas Y tucks the missing arm C resume test coverage into a parenthetical note inside R-B2. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | table B | Y gives exact line numbers across `src/transitsieve/phase2/budget.py` and all three test files (`test_phase2.py`, `test_arm_b.py`, `test_batch.py`), whereas X omits line numbers for `budget.py` functions and several tests. |
| 5 | No claim about the code without having read it in the repository | table B | Both distinguish the owner's diff stat from the pinned repository, and Y's table column header ("Observed at `617a5d352f5b`") makes that boundary unmistakable. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | table A | Both recompute the SHA-256 of `config/arm-b-p2.toml` by script and match it to the preregistration; X pinpoints the exact line (line 95) rather than a range (lines 92–96). |
| 7 | Each open item ends resolved or not resolved, with the reason | table A | Both end every open item with "resolved" and a reason; X ends each of the three required sections with a single section-level resolution line matching the brief's structure. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | table B | Both issue an unambiguous REQUIRED CHANGES verdict for `preregistrations/phase2/2026-12-17-draft.md`, and Y adds clear closure conditions showing exactly how the required change resolves. |

Points it would take over from the other document:

- {"table": "A", "from": "s3", "fromTitle": "R-B2", "into": "s3", "intoTitle": "R-B2", "text": "Lists the missing direct arm C resume test coverage as an explicit open decision with a concrete recommendation rather than a parenthetical note."}
- {"table": "A", "from": "s2", "fromTitle": "R-B1", "into": "s2", "intoTitle": "R-B1", "text": "Surfaces non-blocking R-B1 test-coverage open decisions (digest assertion and full batch-boundary allowlist/rejection cases) with recommendations."}
- {"table": "A", "from": "s4", "fromTitle": "N-B2 and the frozen paths", "into": "s4", "intoTitle": "N-B2 and the frozen paths", "text": "Notes the optional recordkeeping step of recording the later diff stat in `reviews/2026-12-17-phase2/record/notes.md` beside the earlier one."}
- {"table": "B", "from": "s1", "fromTitle": "Changes since eb698f7", "into": "s1", "intoTitle": "Changes since eb698f7", "text": "Explicitly names what did not change and what is not reviewed again, and verifies the two quoted gate lines from `result.md` against the pinned preregistration draft via script."}
- {"table": "B", "from": "s3", "fromTitle": "R-B2", "into": "s3", "intoTitle": "R-B2", "text": "Gives exact line numbers for all referenced functions in `src/transitsieve/phase2/budget.py` and for the relevant assertions in `tests/test_phase2.py`, `tests/test_arm_b.py`, and `tests/test_batch.py`."}
- {"table": "B", "from": "s5", "fromTitle": "Verdict", "into": "s5", "intoTitle": "Verdict", "text": "Specifies concrete closure conditions (\"Why this blocks\" and \"How it closes\") for the required change on `preregistrations/phase2/2026-12-17-draft.md`."}

## The final round

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #c6af · round 0

> Take over from the other document, section "R-B1", into the section "R-B1": Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)

(take-over: section "R-B1" of table A version 14 into s2)

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #3f1a · round 0

> Take over from the other document, section "R-B2", into the section "R-B2": Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`

(take-over: section "R-B2" of table A version 14 into s3)

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #b79a · round 0

> Take over from the other document, section "N-B2 and the frozen paths", into the section "N-B2 and the frozen paths": Recommends recording the later-interval diff in `notes.md` beside the earlier one

(take-over: section "N-B2 and the frozen paths" of table A version 14 into s4)

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #7e1f · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known.

(take-over: section "Verdict" of table A version 14 into s5)

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #c6af · #ff30 · round 0

> Use those cases as verification targets for `RunConfig.load` and `tests/test_arm_b.py`, but don’t call them missing without reading the pinned code and tests.

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #3f1a · #4e05 · round 0

> An existing arm C run intent near the cap is a useful resume case: verify that it resumes without a second `Phase2BudgetCheck`, and recommend a new test only if coverage is missing.

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #b79a · #28be · round 0

> Record the owner-supplied later-interval diff stat in `notes.md` beside the earlier one for traceability, not as a condition for resolving the frozen paths.

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #7e1f · #5148 · round 0

> Keep REQUIRED CHANGES focused on supplying the diff for `preregistrations/phase2/2026-12-17-draft.md`; inspect the hunks before reopening any prior finding, and reopen only those they affect.

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #c6af · #e716 · round 0

> Naming the exact boundary cases (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`) makes R-B1's batch-restriction finding concrete and checkable against `tests/test_arm_b.py`. Each case should be cited as present or missing only after reading the test at `617a5d352f5b`.

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #3f1a · #5cda · round 0

> An arm C resume test is the direct check for "not checked twice". The test would use an existing run intent near the cap and assert that no second `Phase2BudgetCheck` is written. Keep it as a recommendation tied to `tests/test_batch.py` and `Batch._admit` unless reading shows such a test already exists.

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #b79a · #97c5 · round 0

> The person has now supplied the `eb698f7bc629..617a5d352f5b` diff --stat. Recording it in `notes.md` beside the owner's earlier diff gives the frozen-paths finding a citable source. List it as a recommendation, not a blocker, because the person's statement already resolves the item.

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · disagree · on #7e1f · #de06 · round 0

> The preregistration's 20 changed lines can still be read at the pinned commit against "The arms" and "Budget", as the binding 2-of-3 decision requires. If they touch no test or gate, the verdict must be "ASSENT naming `617a5d352f5b`". Otherwise it is a REQUIRED CHANGE on `preregistrations/phase2/2026-12-17-draft.md`. A general "reopen affected findings" rule is an in-between verdict that criterion 8 forbids.

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #c6af · #b1a4 · round 0

> Naming the exact boundary cases (`p2-1`, `p2-8`, `p2-r1` accepted; `p2-9`, `p2-r2` rejected) makes the non-blocking test gap concrete without bloating R-B1.

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #3f1a · #c628 · round 0

> Specifying an existing run intent near the cap asserting no second `Phase2BudgetCheck` gives a clear, actionable test for the arm C resume path.

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #b79a · #97cb · round 0

> Recording the later-interval diff in `notes.md` beside the earlier owner statement completes the provenance record for the frozen paths.

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #7e1f · #00c3 · round 0

> Limiting the verdict to the missing patch, its reason, and a rule to reopen only affected findings keeps the outcome strictly within criterion 8 without prejudging unread hunks.
