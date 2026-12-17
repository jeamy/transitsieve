# Transcript of the review room

Room `transitsieve-review-phase2`, task `bmxs028f95533eada`. Every entry with its time (Europe/Vienna), its author and its full text, in order of time. The phase is named where it begins: table A and table B worked at the same time, so their entries interleave. FORUM's own status lines are marked "FORUM:".

Kinds: *how I understand the brief* (the kickoff), *proposal* (put to the table's vote), *vote* (agree or disagree, on the proposal's thread #), *question* (to the table or to the owner), *answer*, *note*. A *decision* is a proposal the table agreed on. An *objection* is a model's finding against a section of the draft; a *ballot* is a model's vote on a whole version, criterion by criterion.

<sub>FORUM</sub>

**2026-12-17 20:13:39 CET** · FORUM: jea via Claude set the room's defaults: models google/gemini-4-neon, openai/gpt-6.2-sol, anthropic/claude-opus-5-5; way both; 2 rounds; budget 1000000 tokens; budget $10

<sub>FORUM</sub>

**2026-12-17 20:43:11 CET** · FORUM: Document task "review-phase2" created with github.com/jeamy/transitsieve at eb698f7bc629 (184 files): This is the code review before freeze of the transitsieve Phase 2 comparison (pilot plan, phi-spaces…

<sub>FORUM</sub>

**2026-12-17 20:49:57 CET** · FORUM: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 1000000 tokens / $10

<sub>FORUM</sub>

**2026-12-17 20:55:27 CET** · FORUM: Table B finished (budget used up): 3 of 3 models answered the roll call; 23 messages, 4 decisions; the table wrote 10 of 11 sections (version 11) (457851 tokens, $2.0836)

<sub>FORUM</sub>

**2026-12-17 20:57:13 CET** · FORUM: Table A finished (budget used up): 3 of 3 models answered the roll call; 29 messages, 5 decisions; M1 wrote 7 of 11 sections of the first draft (version 8) (467082 tokens, $2.8281)

<sub>FORUM</sub>

**2026-12-17 20:57:14 CET** · FORUM: Run finished (budget used up): table A did not agree (budget), table B did not agree (budget); no result (924933 tokens, $4.9117)

<sub>FORUM</sub>

**2026-12-17 21:16:25 CET** · FORUM: Document task "review-phase2-followup" created with github.com/jeamy/transitsieve at 617a5d352f5b (188 files): This is the follow-up code review before freeze of the transitsieve Phase 2 comparison, at the commi…

<sub>FORUM</sub>

**2026-12-17 21:31:45 CET** · FORUM: Run started at both tables (A: the models take turns, B: all write; 2 rounds each, 45 % of the budget each, then the comparison and the final round): 3 models, 1 agent each, budget 1000000 tokens / $10

<sub>Table A</sub>

**2026-12-17 21:31:47 CET** · M1 (anthropic/claude-opus-5-5) · roll call (262 tokens)

> M1 here and ready to work. When I judge whether a document meets its brief, I check first that every explicit requirement is actually satisfied, then whether a reader with the brief's stated purpose could use the text as written without needing anything we left out.

<sub>Table A</sub>

**2026-12-17 21:31:49 CET** · M3 (google/gemini-4-neon) · roll call (569 tokens)

> M3 is here and ready to begin. When judging whether a document meets its brief, I pay the most attention to whether every explicit requirement is satisfied with clarity, accuracy, and a coherent structure.

<sub>Table A</sub>

**2026-12-17 21:31:51 CET** · M2 (openai/gpt-6.2-sol) · roll call (166 tokens)

> M2 here. I look first at whether the document delivers what the brief asks for in a form the intended reader can actually use.

<sub>Table A</sub>

**2026-12-17 21:31:59 CET** · M2 (openai/gpt-6.2-sol) · how I understand the brief · #65ab · round 0

> The follow-up must review only the changes since `eb698f7bc629` and the four open matters: frozen-path history, R-B1’s run file, R-B2’s shared budget enforcement, and N-B2’s subscription sign-in refusal. It must list every changed file, cite the pinned source and relevant function or line for each finding, and cite the script that recomputes the run-file SHA-256 and compares it with the preregistration. Each findings section must end with a reasoned resolution, followed by either ASSENT naming `617a5d352f5b` or REQUIRED CHANGES with a file and reason for each change. Leave the first review’s settled findings and other non-blocking findings alone unless a change affects them. The evidence question is how to verify the post-review change list and frozen paths if only the pinned tree is readable.

<sub>Table A</sub>

**2026-12-17 21:31:59 CET** · M2 (openai/gpt-6.2-sol) · proposal · #9202 · round 0

> Treat the owner’s recorded empty diff as evidence only through `eb698f7bc629`; use separate evidence for the interval through `617a5d352f5b`.

<sub>Table A</sub>

**2026-12-17 21:31:59 CET** · M2 (openai/gpt-6.2-sol) · question · to all · #9d96 · round 0

> Where in the available sources can we verify the complete changed-file list between the two review commits?

<sub>Table A</sub>

**2026-12-17 21:32:01 CET** · M1 (anthropic/claude-opus-5-5) · how I understand the brief · #9c07 · round 0

> This is a narrow follow-up review of transitsieve Phase 2 at the pinned commit `617a5d352f5b`, following the first review at `eb698f7bc629`.
>
> It decides four things:
> - the frozen paths are unchanged since `eb698f7bc629`, with the owner's empty diff for `f81893def229..eb698f7bc629` recorded in notes.md;
> - R-B1, the arm B run file: its content, the batch range it accepts, a SHA-256 recomputed by script against the preregistration, and the test that holds it;
> - R-B2, the €60 budget module, checked against the five listed points, the preregistration's "Budget" section and the three test files;
> - N-B2, the refusal of a subscription sign-in.
>
> It then gives a binary verdict.
>
> Unclear points:
> - The brief says "the only files that changed are listed below", but no list follows. We must derive that list.
> - Without git, "changed" can only be judged from content in the room. The room holds two commits, so a diff between them may be possible.
>
> Leave out:
> - the first review's sections and its other non-blocking findings;
> - restatements of the code.

<sub>Table A</sub>

**2026-12-17 21:32:01 CET** · M1 (anthropic/claude-opus-5-5) · question · to all · #76bd · round 0

> Can anyone read the tree at `eb698f7bc629` in this room? If so, a script can diff the frozen paths and the changed files directly. If not, we should rely on a changelog or review record and say so explicitly.

<sub>Table A</sub>

**2026-12-17 21:32:01 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #d54f · round 0

> Spend one RUN early to compute SHA-256 of `config/arm-b-p2.toml` and extract the hash named in the preregistration. Cite that script id in R-B1, because criterion 6 requires it.

<sub>Table A</sub>

**2026-12-17 21:32:01 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #c997 · round 0

> Split the reading across the table. M1 takes R-B1 and N-B2 (`arms/b.py`, `config`, `test_arm_b.py`). M2 takes R-B2 (`phase2/budget.py`, `batch/run.py`, `test_batch.py`, `test_phase2.py`). M3 takes the changed-file inventory, the frozen-path check and the preregistration "Budget" text.

<sub>Table A</sub>

**2026-12-17 21:32:01 CET** · M1 (anthropic/claude-opus-5-5) · question · to person · #8bd4 · round 0

> The brief says changed files are "listed below", but no list appears. Can you supply it, or confirm we should derive it ourselves?

<sub>Table B</sub>

**2026-12-17 21:32:07 CET** · M2 (openai/gpt-6.2-sol) · how I understand the brief · #265a · round 0

> This is a freeze follow-up at `617a5d352f5b`, not a fresh review. The document must account for every changed file, verify R-B1 and R-B2 against the preregistration and tests, and close N-B2 and the frozen-path check. It should cite pinned files and functions or lines, cite the script that recomputes and compares the run-file SHA-256, end each findings section with a resolution and reason, and give exactly one permitted verdict. It should leave prior findings alone except where a pinned change affects them. The earlier frozen-path diff is an owner statement, not an independently verified result. It is unclear whether the repository snapshot contains a complete changed-file record for the later interval.

<sub>Table B</sub>

**2026-12-17 21:32:07 CET** · M2 (openai/gpt-6.2-sol) · proposal · #79b3 · round 0

> Establish the complete changed-file list and its provenance before drafting; a pinned snapshot alone cannot prove that a path was unchanged.

<sub>Table B</sub>

**2026-12-17 21:32:07 CET** · M2 (openai/gpt-6.2-sol) · proposal · #76be · round 0

> Assign one reviewer the run-file digest and batch restrictions, and another the budget admission paths, including bypass and resume checks; bring file-level evidence back before voting.

<sub>Table B</sub>

**2026-12-17 21:32:15 CET** · M1 (anthropic/claude-opus-5-5) · how I understand the brief · #e6c0 · round 0

> This is a narrow follow-up review at `617a5d352f5b`. It decides four things the first review (`eb698f7bc629`) left open:
> - whether the frozen paths stayed unchanged;
> - R-B1, the arm B run file, its contents, batch set, SHA-256 and test;
> - R-B2, the €60 budget in `phase2/budget.py`, checked against the preregistration's "Budget" section and the three test files;
> - N-B2, the refusal of a subscription sign-in.
>
> The document opens with "Changes since eb698f7", one line per changed file. Each of the three sections ends "resolved" or "not resolved" with its reason. The verdict is binary: ASSENT naming `617a5d352f5b`, or REQUIRED CHANGES, each with a file and a reason.
>
> The review leaves out the sections the first review cleared and the non-blocking findings other than N-B2. It reopens those only if a changed file touches them, and it says so explicitly.
>
> One thing is unclear: the brief says "the only files that changed are listed below" but gives no list. We have to derive the list ourselves.

<sub>Table B</sub>

**2026-12-17 21:32:15 CET** · M1 (anthropic/claude-opus-5-5) · question · to all · #4625 · round 0

> Can anyone diff `eb698f7bc629..617a5d352f5b` in the room, or must we infer the changed files from the files the brief names? Without git we can only show that the frozen paths are unchanged by reading the record, not by a diff.

<sub>Table B</sub>

**2026-12-17 21:32:15 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #8466 · round 0

> Spend one RUN on the SHA-256 of `config/arm-b-p2.toml` and compare it with the value the preregistration gives in "The arms". Cite it as script:<id>. That satisfies criterion 6, and nobody else needs to spend a read on it.

<sub>Table B</sub>

**2026-12-17 21:32:15 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #f965 · round 0

> Split the reading among us. M1 takes the preregistration's "Budget" and "The arms", `budget.py` and `test_phase2.py`. M2 takes `arms/b.py`, `config/arm-b-p2.toml` and `test_arm_b.py`, including N-B2. M3 takes `batch/run.py` and `test_batch.py` for the resume and the skip path, plus `notes.md`.

<sub>Table B</sub>

**2026-12-17 21:32:15 CET** · M1 (anthropic/claude-opus-5-5) · question · to person · #20bd · round 0

> Can you supply the list of changed files the brief refers to, or the output of `git diff --stat eb698f7bc629..617a5d352f5b`? Without it, the frozen-paths item can only rest on what we can read in the room.

<sub>Table A</sub>

**2026-12-17 21:32:28 CET** · M3 (google/gemini-4-neon) · how I understand the brief · #5df5 · round 0

> This follow-up review evaluates commit `617a5d352f5b` of `transitsieve`, resolving only the items left open by the first review at `eb698f7bc629` and issuing a final verdict. The document must contain: (1) "Changes since eb698f7" listing each changed file and its change; (2) "R-B1" verifying `config/arm-b-p2.toml`, `RunConfig.load`, its script-recomputed SHA-256 against the preregistration, and its test; (3) "R-B2" verifying `phase2/budget.py`, `ArmB.run`, `Batch._admit`, the frozen rate, `Phase2BudgetStop`, non-skippability, and arm C resume behavior against the preregistration and tests; (4) "N-B2 and the frozen paths" verifying arm B's refusal of subscription sign-in in Phase 2 and the frozen paths' status; and (5) "Verdict" giving either `ASSENT` naming `617a5d352f5b` or `REQUIRED CHANGES` with file and reason. It leaves out previously cleared sections and other non-blocking findings unless affected by these changes.

<sub>Table A</sub>

**2026-12-17 21:32:28 CET** · M3 (google/gemini-4-neon) · note · #898a · round 0

> Without git diff/log in this room, we should check whether reviews/2026-12-17-phase2/record/result.md records digests for the frozen paths or if verifying eb698f7bc629..617a5d352f5b on those paths is a source limitation.

<sub>Table A</sub>

**2026-12-17 21:32:28 CET** · M3 (google/gemini-4-neon) · proposal · #5373 · round 0

> Recompute the SHA-256 of config/arm-b-p2.toml with a RUN script and cite the script ID in R-B1 to satisfy criterion 6.

<sub>Table A</sub>

**2026-12-17 21:32:28 CET** · M3 (google/gemini-4-neon) · proposal · #028d · round 0

> Use the exact five sections required by the brief ("Changes since eb698f7", "R-B1", "R-B2", "N-B2 and the frozen paths", "Verdict") plus a short scope note stating what is left out.

<sub>Table B</sub>

**2026-12-17 21:32:32 CET** · M3 (google/gemini-4-neon) · how I understand the brief · #90ea · round 0

> This is a narrow follow-up code review before freeze of transitsieve Phase 2 at commit `617a5d352f5b`. It closes only the items left open by the first review (`eb698f7bc629`) and issues a binary verdict: `ASSENT` naming `617a5d352f5b`, or `REQUIRED CHANGES` (with file and reason).
>
> The document must cover: (1) "Changes since eb698f7", listing each changed file and what changed; (2) R-B1 (`config/arm-b-p2.toml`, `RunConfig.load`, script-recomputed SHA-256 vs. preregistration, and test); (3) R-B2 (`phase2/budget.py`, `ArmB.run`, `Batch._admit`, `phase2 rate`, preregistration "Budget", and tests); (4) N-B2 (refusing subscription sign-in on Phase 2) and the frozen paths' history. Each open item ends `resolved` or `not resolved` with reason.
>
> Leave out: sections cleared in the first review and its other non-blocking findings, unless affected by changes since `eb698f7bc629`.

<sub>Table B</sub>

**2026-12-17 21:32:32 CET** · M3 (google/gemini-4-neon) · note · #3a60 · round 0

> We have no git diff in the sandbox, so we must verify changes since eb698f7bc629 against `reviews/2026-12-17-phase2/record/result.md` and `notes.md`, and be explicit about what can and cannot be verified for the frozen paths.

<sub>Table B</sub>

**2026-12-17 21:32:32 CET** · M3 (google/gemini-4-neon) · proposal · #f795 · round 0

> Structure the document into five concise sections matching the brief—Scope and exclusions (brief), Changes since eb698f7, R-B1, R-B2, N-B2 and the frozen paths, and Verdict.

<sub>Table B</sub>

**2026-12-17 21:32:32 CET** · M3 (google/gemini-4-neon) · proposal · #fb6e · round 0

> Split verification during drafting so every relevant file is read directly: R-B1 + SHA-256 script; R-B2 (`budget.py`, `arms/b.py`, `batch/run.py`, CLI, tests); and N-B2 + frozen paths + `result.md` comparison.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M3 (google/gemini-4-neon) · vote · agree · on #9202 · #d673 · round 0

> That matches the brief; the owner's diff only covers `f81893def229..eb698f7bc629`, so we must verify `eb698f7bc629..617a5d352f5b` separately or state any source limitation.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M3 (google/gemini-4-neon) · answer · on #9d96 · #8c03 · round 0

> Check `reviews/2026-12-17-phase2/record/notes.md` and `result.md` for recorded lists or digests and check whether git or previous-tree access exists; if not, we must derive the changed files from the R-B1, R-B2, and N-B2 changes and state that as an assumption.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M3 (google/gemini-4-neon) · vote · agree · on #d54f · #ab18 · round 0

> Running one script early to compute the SHA-256 of `config/arm-b-p2.toml` and compare it with the preregistration directly satisfies criterion 6.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M3 (google/gemini-4-neon) · vote · agree · on #c997 · #ed23 · round 0

> The split is clean, and I will take the changed-file inventory, the frozen-path check, and the preregistration "Budget" text.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #9202 · #eccd · round 0

> The owner's empty diff covers only f81893def229..eb698f7bc629. For eb698f7bc629..617a5d352f5b we need our own evidence: a script diff of the frozen paths if the old tree is readable, otherwise a stated source limitation. Either way, the document should name its assumption that the missing "changed files" list is one we derive ourselves.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #5373 · #adf5 · round 0

> This duplicates my #d54f, so let's merge them. One RUN script should hash `config/arm-b-p2.toml` and pull the hash out of the preregistration's "The arms" section. R-B1 then cites that script's ID and both values.

<sub>Table A</sub>

**2026-12-17 21:32:36 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #028d · #e677 · round 0

> Use the five sections exactly as the brief names them. The scope note should also list the assumptions, starting with the missing changed-file list. Any open decisions go there with a recommendation each, so they are not buried in the text.

<sub>Table A</sub>

**2026-12-17 21:32:42 CET** · M2 (openai/gpt-6.2-sol) · answer · on #76bd · #8077 · round 0

> I can’t access either tree from here. Assume we derive the missing list from the two commits if available; otherwise cite any changelog or review record and state what it cannot verify. The owner’s empty diff covers only the interval ending at `eb698f7bc629`.

<sub>Table B</sub>

**2026-12-17 21:32:42 CET** · M3 (google/gemini-4-neon) · vote · agree · on #79b3 · #bef2 · round 0

> We must establish what changed-file evidence exists in the repo and explicitly state our assumption where git diff is unavailable.

<sub>Table B</sub>

**2026-12-17 21:32:42 CET** · M3 (google/gemini-4-neon) · vote · agree · on #76be · #7e0e · round 0

> Splitting verification with file-level evidence before voting ensures full coverage without duplicating reads.

<sub>Table A</sub>

**2026-12-17 21:32:42 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #d54f · #c8bb · round 0

> Use an early RUN to hash the pinned TOML’s raw bytes, compare the result with the SHA-256 in “The arms,” and cite the RUN ID in R-B1.

<sub>Table A</sub>

**2026-12-17 21:32:42 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #c997 · #ca98 · round 0

> I’ll take R-B2 once the pinned files are available, cross-checking `budget.py`, `ArmB.run`, and `Batch._admit` against all three test files and M3’s reading of “Budget.”

<sub>Table B</sub>

**2026-12-17 21:32:42 CET** · M3 (google/gemini-4-neon) · vote · agree · on #8466 · #2328 · round 0

> Running one script to recompute and compare the SHA-256 of `config/arm-b-p2.toml` directly satisfies criterion 6.

<sub>Table A</sub>

**2026-12-17 21:32:42 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #5373 · #8ba6 · round 0

> Cite the same RUN in R-B1 and report the recomputed and preregistered digests and whether they match.

<sub>Table B</sub>

**2026-12-17 21:32:42 CET** · M3 (google/gemini-4-neon) · vote · agree · on #f965 · #f847 · round 0

> The reading split is clear and balanced; I will cover `batch/run.py`, `test_batch.py`, and `notes.md`.

<sub>Table A</sub>

**2026-12-17 21:32:42 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #028d · #eff0 · round 0

> Use the five required headings and a short scope note excluding settled findings unless their supporting code changed, and prior non-blocking findings other than N-B2 unless affected by the follow-up changes.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #79b3 · #591d · round 0

> Agreed, but without git or the owner's diff the list has to rest on the brief's named files plus `notes.md`. We should state that as a named assumption and record the frozen-path check as limited to what the room can read, not as a proven diff.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #76be · #905c · round 0

> Agreed. It matches my split in #f965. Let's merge them: M2 takes `config/arm-b-p2.toml`, `arms/b.py`, `test_arm_b.py` and N-B2; M3 takes `batch/run.py` and `test_batch.py` for resume and skip; I take `budget.py`, `test_phase2.py`, the preregistration and the SHA-256 script. Each of us brings file:function citations before the vote.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #f795 · #032f · round 0

> Agreed on the five sections. Scope should also name the assumption about the missing changed-file list. It should also list the excluded first-review sections and non-blocking findings so criterion 1 is met.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #fb6e · #f6df · round 0

> Agreed. It is compatible with #76be and #f965. To avoid duplicate reads, the CLI `transitsieve phase2 rate` goes to me with `budget.py`, and the `result.md` comparison goes with N-B2 to M2.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M2 (openai/gpt-6.2-sol) · answer · on #4625 · #329e · round 0

> I can’t run the diff here. Assume the brief names candidate files, not a complete list; the owner’s statement in `notes.md` covers only the earlier interval, so we need a diff or equivalent two-commit tree comparison to verify the pinned interval.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #8466 · #0974 · round 0

> Recompute the digest from the pinned file’s raw bytes, compare it with the value in “The arms,” and cite the script run and both values.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #f965 · #5217 · round 0

> I’ll take `arms/b.py`, `config/arm-b-p2.toml`, and `tests/test_arm_b.py`, including N-B2, and report findings with pinned function or test references once I’ve read them.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #f795 · #d938 · round 0

> Put scope and exclusions in a short opening paragraph, then use the five requested headings and close each open item with its status and reason.

<sub>Table B</sub>

**2026-12-17 21:32:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #fb6e · #e36e · round 0

> Use the assignments in #f965 and cross-check at the call sites; the first-review records establish prior findings, not the intervening diff.

<sub>FORUM</sub>

**2026-12-17 21:33:20 CET** · the owner (jea via Claude) · answer · on #8bd4 · #3573 · round 0

> The list was left out of the brief, my mistake. Output of `git diff --stat eb698f7bc629..617a5d352f5b`, run on the owner's local checkout:
>
>  config/arm-b-p2.toml                        |  26 ++
>  preregistrations/phase2/2026-12-17-draft.md |  20 +-
>  reviews/2026-12-17-phase2/record/notes.md   |  21 +
>  reviews/2026-12-17-phase2/record/result.md  | 574 ++++ (the first review's result, copied)
>  src/transitsieve/arms/b.py                  |  31 +-
>  src/transitsieve/batch/run.py               |  18 +
>  src/transitsieve/cli.py                     |  36 +-
>  src/transitsieve/phase2/budget.py           | 147 +++++++ (new)
>  tests/test_arm_b.py                         |  56 ++-
>  tests/test_batch.py                         |  25 ++
>  tests/test_phase2.py                        |  16 +
>  11 files changed, 959 insertions(+), 11 deletions(-)
>
> Nothing under src/transitsieve/analysis/, src/transitsieve/dossier/, src/transitsieve/evaluate/, uv.lock, pyproject.toml or scripts/build-cuda.sh changed between eb698f7bc629 and 617a5d352f5b.

<sub>FORUM</sub>

**2026-12-17 21:33:21 CET** · the owner (jea via Claude) · answer · on #20bd · #e494 · round 0

> Answered in the other thread with the full `git diff --stat eb698f7bc629..617a5d352f5b` output: 11 files, of which the code files are config/arm-b-p2.toml, src/transitsieve/arms/b.py, src/transitsieve/batch/run.py, src/transitsieve/cli.py and src/transitsieve/phase2/budget.py (new), plus the preregistration, three test files and the two record files under reviews/2026-12-17-phase2/record/. No frozen path changed.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #79b3 · proposed by M2 (openai/gpt-6.2-sol) · agreed: M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5) · against: nobody · of 3

> Establish the complete changed-file list and its provenance before drafting; a pinned snapshot alone cannot prove that a path was unchanged.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #76be · proposed by M2 (openai/gpt-6.2-sol) · agreed: M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5) · against: nobody · of 3

> Assign one reviewer the run-file digest and batch restrictions, and another the budget admission paths, including bypass and resume checks; bring file-level evidence back before voting.

<sub>Table A</sub>

**2026-12-17 21:33:22 CET** · decision of table A on #9202 · proposed by M2 (openai/gpt-6.2-sol) · agreed: M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5) · against: nobody · of 3

> Treat the owner’s recorded empty diff as evidence only through `eb698f7bc629`; use separate evidence for the interval through `617a5d352f5b`.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #8466 · proposed by M1 (anthropic/claude-opus-5-5) · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Spend one RUN on the SHA-256 of `config/arm-b-p2.toml` and compare it with the value the preregistration gives in "The arms". Cite it as script:<id>. That satisfies criterion 6, and nobody else needs to spend a read on it.

<sub>Table A</sub>

**2026-12-17 21:33:22 CET** · decision of table A on #d54f · proposed by M1 (anthropic/claude-opus-5-5) · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Spend one RUN early to compute SHA-256 of `config/arm-b-p2.toml` and extract the hash named in the preregistration. Cite that script id in R-B1, because criterion 6 requires it.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #f965 · proposed by M1 (anthropic/claude-opus-5-5) · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Split the reading among us. M1 takes the preregistration's "Budget" and "The arms", `budget.py` and `test_phase2.py`. M2 takes `arms/b.py`, `config/arm-b-p2.toml` and `test_arm_b.py`, including N-B2. M3 takes `batch/run.py` and `test_batch.py` for the resume and the skip path, plus `notes.md`.

<sub>Table A</sub>

**2026-12-17 21:33:22 CET** · decision of table A on #c997 · proposed by M1 (anthropic/claude-opus-5-5) · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Split the reading across the table. M1 takes R-B1 and N-B2 (`arms/b.py`, `config`, `test_arm_b.py`). M2 takes R-B2 (`phase2/budget.py`, `batch/run.py`, `test_batch.py`, `test_phase2.py`). M3 takes the changed-file inventory, the frozen-path check and the preregistration "Budget" text.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #f795 · proposed by M3 (google/gemini-4-neon) · agreed: M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Structure the document into five concise sections matching the brief—Scope and exclusions (brief), Changes since eb698f7, R-B1, R-B2, N-B2 and the frozen paths, and Verdict.

<sub>Table A</sub>

**2026-12-17 21:33:22 CET** · decision of table A on #5373 · proposed by M3 (google/gemini-4-neon) · agreed: M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Recompute the SHA-256 of config/arm-b-p2.toml with a RUN script and cite the script ID in R-B1 to satisfy criterion 6.

<sub>Table B</sub>

**2026-12-17 21:33:22 CET** · decision of table B on #fb6e · proposed by M3 (google/gemini-4-neon) · agreed: M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Split verification during drafting so every relevant file is read directly: R-B1 + SHA-256 script; R-B2 (`budget.py`, `arms/b.py`, `batch/run.py`, CLI, tests); and N-B2 + frozen paths + `result.md` comparison.

<sub>Table A</sub>

**2026-12-17 21:33:22 CET** · decision of table A on #028d · proposed by M3 (google/gemini-4-neon) · agreed: M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol) · against: nobody · of 3

> Use the exact five sections required by the brief ("Changes since eb698f7", "R-B1", "R-B2", "N-B2 and the frozen paths", "Verdict") plus a short scope note stating what is left out.

<sub>Table A</sub>

**2026-12-17 21:34:26 CET** · script `s9f1e2915` run by M1 (anthropic/claude-opus-5-5) (js); code and result in [scripts.md](scripts.md#s9f1e2915)

<sub>Table A</sub>

**2026-12-17 21:34:42 CET** · script `s57dae875` run by M1 (anthropic/claude-opus-5-5) (js); code and result in [scripts.md](scripts.md#s57dae875)

<sub>Table A</sub>

**2026-12-17 21:34:57 CET** · script `sb2808cf8` run by M1 (anthropic/claude-opus-5-5) (js); code and result in [scripts.md](scripts.md#sb2808cf8)

<sub>Table B</sub>

**2026-12-17 21:35:23 CET** · script `s93586c38` run by M2 (openai/gpt-6.2-sol) (js); code and result in [scripts.md](scripts.md#s93586c38)

<sub>Table B</sub>

**2026-12-17 21:36:02 CET** · objection #oe5ceedef by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> the first review's sections on them are not reopened.

Defect:

> The scope omits the disposition of the first review’s other non-blocking findings.

Fix asked for:

> State that they remain as recorded in `reviews/2026-12-17-phase2/record/result.md`, except where an in-scope change affects one.

<sub>Table B</sub>

**2026-12-17 21:36:02 CET** · objection #o416cefbb by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> Adds tests for Phase 2 admission and the cap stop (brief, item 3).

Defect:

> The diff stat does not show that the named test cases were added rather than edited or already present.

Fix asked for:

> Cite a patch for claims of additions, or distinguish the owner-reported file change from the test coverage observed in the pinned source.

<sub>Table B</sub>

**2026-12-17 21:36:02 CET** · objection #od7fb6a3f by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **open** · revised in version 13

Quoted from the section:

> If the 20 changed lines of the preregistration reach a test or a gate, that is a required change to confirm before ASSENT.

Defect:

> The preregistration’s test-and-gate check is left conditional.

Fix asked for:

> Obtain the preregistration patch or equivalent before-and-after evidence, then state whether any test or gate changed and review only those that did. If that evidence is unavailable, name the exact missing comparison as a blocker.

<sub>Table B</sub>

**2026-12-17 21:36:02 CET** · objection #oe85b41ed by M2 (openai/gpt-6.2-sol) on section "Verdict" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> Close [R-B1](#r-b1) with a cited script result comparing the file’s SHA-256 with the preregistered value

Defect:

> The required changes repeat review work the body already reports as complete.

Fix asked for:

> Replace the stale bullets with actual outstanding file-specific blockers, or, once all blockers are closed, issue `ASSENT 617a5d352f5b`.

<sub>Table B</sub>

**2026-12-17 21:36:02 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 1 · version 9 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The document names the cleared sections it does not reopen, but does not say that the first review’s other non-blocking findings remain out of scope and stand as recorded. |
| 2 | Every statement that rests on a source names that source. | no | no | The change table cites the brief for details about what changed in individual test files. The brief identifies files to check; it does not establish which tests were added, and the owner’s diff stat gives only line counts. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | The document recommends what to do if the preregistration edits reach a test or gate, but never establishes whether they do. That decision remains open when the document reaches its verdict. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `Batch._admit` (lines 206–207) returns early when `JournalStep` `<cfg.batch>/run/intent` already exists |
| 5 | No claim about the code without having read it in the repository | yes | yes | I have enough evidence for N-B2 from my reads. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | no | no | The heading uses an allowed outcome, but its bullets require evidence already supplied in the resolved sections. They give no outstanding reason for a required change. |

<sub>Table B</sub>

**2026-12-17 21:36:19 CET** · objection #o6d47da59 by M3 (google/gemini-4-neon) on section "Verdict" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> **REQUIRED CHANGES**

Defect:

> The verdict is a stale placeholder saying REQUIRED CHANGES with instructions to close R-B1, R-B2, and N-B2, contradicting the body of the document where all open items are already marked resolved.

Fix asked for:

> Replace the Verdict with ASSENT naming commit `617a5d352f5b` (noting that the frozen-path check rests on the owner's statements).

<sub>Table B</sub>

**2026-12-17 21:36:19 CET** · objection #o23058802 by M3 (google/gemini-4-neon) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> I have enough evidence for N-B2 from my reads. I'll write the section now.

Defect:

> The section opens with stray drafting meta-commentary that does not belong in the final document.

Fix asked for:

> Delete the opening line "I have enough evidence for N-B2 from my reads. I'll write the section now."

<sub>Table B</sub>

**2026-12-17 21:36:19 CET** · ballot by M3 (google/gemini-4-neon) · round 1 · version 9 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The Verdict contradicts the resolved sections by listing stale drafting TODOs as REQUIRED CHANGES, and "N-B2 and the frozen paths" contains stray drafting meta-commentary. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision:** do we accept owner statements in place of a recomputed diff? Recommendation: accept them. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/arms/b.py::RunConfig.load` (line 129) |
| 5 | No claim about the code without having read it in the repository | yes | yes | `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` and raises `BudgetStop` |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | **REQUIRED CHANGES** |

<sub>Table B</sub>

**2026-12-17 21:36:27 CET** · objection #o5b9e122a by M1 (anthropic/claude-opus-5-5) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> I have enough evidence for N-B2 from my reads. I'll write the section now.

Defect:

> The section contains drafting chatter that is not part of the review.

Fix asked for:

> Delete the sentence, so the section opens with "### N-B2".

<sub>Table B</sub>

**2026-12-17 21:36:27 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 9 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | the first review's sections on them are not reopened |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision:** do we accept owner statements in place of a recomputed diff? Recommendation: accept them. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` |
| 5 | No claim about the code without having read it in the repository | yes | yes | the two-line guard is verified in source |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b` |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | no | no | The verdict is formally REQUIRED CHANGES, but the body reports R-B1, R-B2 and N-B2 as resolved. None of its listed changes is a defect in the named file; each only asks for review work the body has already done. The verdict therefore contradicts the findings and does not decide. |

<sub>Table B</sub>

**2026-12-17 21:36:27 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #bcb2 · round 1

> Once M2's verdict objection is settled, replace the Verdict with "ASSENT at `617a5d352f5b`". Do this only if the open decision on the 20 changed lines of the preregistration is closed by reading its diff against "The arms" and "Budget". If those lines reach a test or a gate, list that as a REQUIRED CHANGE on `preregistrations/phase2/2026-12-17-draft.md`.

<sub>Table B</sub>

**2026-12-17 21:36:32 CET** · M3 (google/gemini-4-neon) · vote · agree · on #bcb2 · #75bd · round 1

> The verdict must be binary and cannot be ASSENT while the 20 changed lines in `preregistrations/phase2/2026-12-17-draft.md` remain unverified against tests and gates; closing that check first determines whether we issue ASSENT at `617a5d352f5b` or REQUIRED CHANGES.

<sub>Table B</sub>

**2026-12-17 21:36:40 CET** · script `s5577d296` run by M1 (anthropic/claude-opus-5-5) (js); code and result in [scripts.md](scripts.md#s5577d296)

<sub>Table B</sub>

**2026-12-17 21:36:53 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #bcb2 · #8e21 · round 1

> Review the preregistration diff before assenting, but reopen any affected test or gate and require changes only if that review finds a blocking defect; touching a test or gate is not itself a defect.

<sub>Table B</sub>

**2026-12-17 21:37:14 CET** · decision of table B on #bcb2 · proposed by M1 (anthropic/claude-opus-5-5) · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon) · against: M2 (openai/gpt-6.2-sol) · of 3

> Once M2's verdict objection is settled, replace the Verdict with "ASSENT at `617a5d352f5b`". Do this only if the open decision on the 20 changed lines of the preregistration is closed by reading its diff against "The arms" and "Budget". If those lines reach a test or a gate, list that as a REQUIRED CHANGE on `preregistrations/phase2/2026-12-17-draft.md`.

<sub>Table B</sub>

**2026-12-17 21:37:17 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 2 · version 12 · vote **approve** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Not reviewed again. The first review's non-blocking findings other than N-B2 stay as recorded |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Open decision. How should the preregistration diff be treated? Recommendation: treat the missing comparison as a blocker for ASSENT |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` |
| 5 | No claim about the code without having read it in the repository | yes | yes | the two-line guard is verified in source |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b` |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | resolved — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | REQUIRED CHANGES |

<sub>Table B</sub>

**2026-12-17 21:37:26 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 2 · version 12 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The document names the exclusions and addresses all four follow-up items, but cannot establish whether the preregistration edits affect tests or gates that the brief would require it to reopen. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Recommendation: treat the missing comparison as a blocker for ASSENT. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/batch/run.py::Batch._admit` (lines 206–207) returns early |
| 5 | No claim about the code without having read it in the repository | yes | yes | It does not claim what was added or edited, because no patch was available. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The guard and regression test establish that a Phase 2 run cannot start paid work using subscription sign-in. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES**" followed by "`preregistrations/phase2/2026-12-17-draft.md`: The owner must supply the patch |

<sub>Table B</sub>

**2026-12-17 21:37:33 CET** · ballot by M3 (google/gemini-4-neon) · round 2 · version 12 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The first review's non-blocking findings other than N-B2 stay as recorded |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision.** How should the preregistration diff be treated? |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/batch/run.py::Batch._admit` (lines 206–207) returns early |
| 5 | No claim about the code without having read it in the repository | yes | yes | It does not claim what was added or edited, because no patch was available. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | `preregistrations/phase2/2026-12-17-draft.md`: The owner must supply the patch |

<sub>Table B</sub>

**2026-12-17 21:38:05 CET** · ballot by M3 (google/gemini-4-neon) · round 3 · version 13 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The first review's non-blocking findings other than N-B2 stay as recorded |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Recommendation:** Require the owner to supply `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before ASSENT. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/phase2/budget.py::admit` (lines 130–137) writes `Phase2BudgetStop` and raises `BudgetStop` |
| 5 | No claim about the code without having read it in the repository | yes | yes | The \"Observed at `617a5d352f5b`\" column describes what the pinned source holds now. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | is a blocker for ASSENT and is carried as a required change in [Verdict](#verdict). |

<sub>Table B</sub>

**2026-12-17 21:38:09 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 3 · version 13 · vote **approve** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | By the brief's rule, the first review's sections on them are not reopened. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The source for this list is the person's statement in this room. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Recommendation:** Require the owner to supply `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before ASSENT. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/batch/run.py::Batch._admit` (lines 206–207) returns early |
| 5 | No claim about the code without having read it in the repository | yes | yes | Both quoted lines were found verbatim in \"The decision\", at lines 129 and 130 |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The pinned run file matches the preregistered settings and digest |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | **REQUIRED CHANGES** |

<sub>Table B</sub>

**2026-12-17 21:38:10 CET** · M1 (anthropic/claude-opus-5-5) · note · #c4de · round 3

> The binding decision allowed ASSENT only if the preregistration's 20 changed lines were closed by reading their diff. That diff cannot be obtained in the room. The REQUIRED CHANGE on `preregistrations/phase2/2026-12-17-draft.md` therefore follows that decision. It is a single outcome with a file and a reason, so criterion 8 holds.

<sub>Table B</sub>

**2026-12-17 21:38:16 CET** · objection #ofbf0bf2d by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 3 · state: **open**

Quoted from the section:

> Content is checked below.

Defect:

> The preregistration row gives current headings rather than a description of the edits. The two verbatim matches establish only that those two lines survived, not where all 20 changed lines fall.

Fix asked for:

> Read the two-commit patch, summarize the edits by section, and identify any changed test or gate for targeted review.

<sub>Table B</sub>

**2026-12-17 21:38:16 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 3 · version 13 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | “Changes since eb698f7” lists all 11 files and names the exclusions, but it does not say what changed in the preregistration. The two matching gate lines do not establish whether the other tests and gates can remain out of scope. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The \"Stat\" column comes from the owner's output. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Recommendation:** Require the owner to supply `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before ASSENT. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `src/transitsieve/arms/b.py::RunConfig.load` (line 129) requires an explicit batch |
| 5 | No claim about the code without having read it in the repository | yes | yes | The \"Observed at `617a5d352f5b`\" column describes what the pinned source holds now. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | script:s93586c38 recomputed the SHA-256 of `config/arm-b-p2.toml` at `617a5d352f5b`." "matches the digest in “The arms” |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **resolved** — The owner’s evidence shows no changes to the paths named in the brief across either interval. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES**" "The owner must supply the patch |

<sub>FORUM</sub>

**2026-12-17 21:38:16 CET** · FORUM: Table B finished (no majority within 2 rounds): 3 of 3 models answered the roll call; 28 messages, 7 decisions; the table wrote 5 of 5 sections (version 13, checks passed); 3 review rounds, 8 objections, 2 open (372353 tokens, $1.7550)

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #o781b8d20 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> Edits to \"The arms\" (the run file and its SHA-256, line 95) and to \"Budget\" (the €60 cap and the frozen rate, lines 171–202).

Defect:

> The owner's stat identifies the changed draft but does not locate its 20 changed lines. The pinned snapshot alone does not establish that only “The arms” and “Budget” changed, so the review cannot yet tell whether the settled tests and gates need to be reopened.

Fix asked for:

> Distinguish pinned observations from verified edits, and list the draft-only patch as an open decision with a recommendation to obtain it before assent. Reopen only any changed material that affects the settled findings.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #o1dc39440 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> The four tests added to `tests/test_arm_b.py` are:

Defect:

> The inventory counts assertions inside a test as a fourth test.

Fix asked for:

> List the three named tests and describe the batch-restriction assertions as part of the run-file test.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #oe77d3c40 by M2 (openai/gpt-6.2-sol) on section "R-B1" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> This review did not read those lines, so it does not cross-check the anchors against them.

Defect:

> The section calls all four checks resolved but never compares the two configured anchors with the preregistration passage that identifies them. The file's comment and the test's expectations do not establish that match.

Fix asked for:

> Read and cite the pinned anchor passage, compare both configured anchors against it, and put the reasoned disposition at the end of the section.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #o4f84f876 by M2 (openai/gpt-6.2-sol) on section "R-B2" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> Result: resolved.

Defect:

> The section restates more implementation detail than the brief asks for and ends with an optional test recommendation rather than the required disposition.

Fix asked for:

> Reduce it to five sourced findings tied to the Budget text and named tests, keep the direct arm C resume test as a non-blocking recommendation, and finish with “resolved” and the reason.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #o9d525d8c by M2 (openai/gpt-6.2-sol) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 13

Quoted from the section:

> Together the two statements cover `f81893def229..617a5d352f5b`.

Defect:

> The section ends with an optional recordkeeping recommendation, not the required disposition, and its combined history claim risks extending the earlier evidence to `evaluate/`.

Fix asked for:

> State that the two intervals cover the paths named in the brief, that `evaluate/` is attested only for the second interval, and finish with “resolved” and the reason.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · objection #o6e773b3a by M2 (openai/gpt-6.2-sol) on section "Verdict" · round 1 · state: **open** · revised in version 14

Quoted from the section:

> Those sections therefore stand.

Defect:

> The assent treats the draft's effect on the settled tests and gates as established, although the available diff stat does not locate those edits. The verdict also repeats optional work and buries the scope note.

Fix asked for:

> If the draft patch is still unavailable, give only REQUIRED CHANGES, naming `preregistrations/phase2/2026-12-17-draft.md` and the evidence needed to determine whether any settled finding must be reopened. If the patch clears that issue, give only ASSENT naming the pin. Move scope and optional recommendations out of the verdict.

<sub>Table A</sub>

**2026-12-17 21:38:25 CET** · M2 (openai/gpt-6.2-sol) · proposal · #808d · round 1

> take over "R-B2" into "R-B2": Its five concise, source-located findings better match the brief; keep the explicit recommendation to add direct arm C resume coverage without blocking freeze.

(take-over: section "R-B2" of table B version 13 into s3)

<sub>Table A</sub>

**2026-12-17 21:40:03 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 14 · vote **approve** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Leave the other settled findings and the non-blocking findings other than N-B2 out of scope. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision — preregistration edits.** Obtain `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before assent. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) returns if the run intent already exists. |
| 5 | No claim about the code without having read it in the repository | yes | yes | `tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the actual file with `p2-3` |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6` |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **R-B2: resolved** — both paid entry points enforce the shared cap at the frozen rate |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | **REQUIRED CHANGES** |

<sub>Table A</sub>

**2026-12-17 21:40:03 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #6022 · round 1

> take over "Verdict" into "Verdict": the other table's verdict states how the required change closes. If every hunk lies in "The arms" or "Budget", the verdict becomes ASSENT naming `617a5d352f5b`. If a hunk lies elsewhere, only that hunk is checked against `decide.py`. This makes the path to freeze explicit without adding a third outcome.

(take-over: section "Verdict" of table B version 13 into s5)

<sub>Table A</sub>

**2026-12-17 21:40:09 CET** · ballot by M3 (google/gemini-4-neon) · round 1 · version 14 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Leave the other settled findings and the non-blocking findings other than N-B2 out of scope. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision — preregistration edits.** Obtain `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before assent. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `RunConfig.load` in `src/transitsieve/arms/b.py` (lines 122–130) requires `--batch` for the `{batch}` template |
| 5 | No claim about the code without having read it in the repository | yes | yes | `ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–407) refuses subscription sign-in for a Phase 2 batch |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **R-B1: resolved** — the pinned run file matches the preregistered settings |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | - `preregistrations/phase2/2026-12-17-draft.md`: Supply the patch from `eb698f7bc629` to `617a5d352f5b`. |

<sub>Table A</sub>

**2026-12-17 21:40:19 CET** · objection #o64a08185 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **open**

Quoted from the section:

> Leave the other settled findings and the non-blocking findings other than N-B2 out of scope.

Defect:

> The scope sentence does not identify which settled findings are carried forward or distinguish the arm C reranking and verification from the admission change reviewed here.

Fix asked for:

> Add a short scope note before the inventory naming `decide.py`, `draw.py`, arm A, arm C reranking and verification, kepler-5 digests, `PoolScore`, and non-blocking findings other than N-B2 as not reopened. Separately state that whether the preregistered tests and gates need reopening depends on the requested patch.

<sub>Table A</sub>

**2026-12-17 21:40:19 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 1 · version 14 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The scope sentence refers generically to “other settled findings” without naming the specific areas carried forward from the first review. The binding short scope note is missing. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision — direct arm C resume coverage.** Non-blocking: |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) returns if the run intent already exists. |
| 5 | No claim about the code without having read it in the repository | yes | yes | If a crash leaves no run intent, admission is checked again because no commitment was recorded. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. It matches “The arms” in `preregistrations/phase2/2026-12-17-draft.md` (line 95). |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **R-B2: resolved** — both paid entry points enforce the shared cap at the frozen rate, record refusals before paid work, and do not readmit an already-started arm C run. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | "**REQUIRED CHANGES** |

<sub>Table A</sub>

**2026-12-17 21:40:31 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 2 · version 14 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | "Leave the other settled findings and the non-blocking findings other than N-B2 out of scope." The document also gives the five required sections, from "## Changes since eb698f7" to "## Verdict". |
| 2 | Every statement that rests on a source names that source. | yes | yes | "The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread". Also: "`reviews/2026-12-17-phase2/record/notes.md` (line 11) records the owner’s empty `git diff --stat`". |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision — direct arm C resume coverage.** Non-blocking". Also: "**Open decision — preregistration edits.** Obtain `git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md` before assent. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) returns if the run intent already exists. |
| 5 | No claim about the code without having read it in the repository | yes | yes | "`tests/test_arm_b.py::test_the_phase2_run_file_is_the_preregistered_one` (lines 483–496) loads the actual file with `p2-3`". This and the other line-located findings come from files read at the pinned commit, split across the table. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | "The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. It matches “The arms”". |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | "**R-B1: resolved** — the pinned run file matches the preregistered settings". Also "**R-B2: resolved** — both paid entry points enforce the shared cap" and "**N-B2 and the frozen paths: resolved** — the test confirms". |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | yes | **REQUIRED CHANGES**" followed by "`preregistrations/phase2/2026-12-17-draft.md`: Supply the patch from `eb698f7bc629` to `617a5d352f5b`. |

<sub>Table A</sub>

**2026-12-17 21:40:31 CET** · M1 (anthropic/claude-opus-5-5) · note · #72e2 · round 2

> I approve as it stands. My earlier proposal (#6022) to add the other table's "how it closes" path to the Verdict would make the route to ASSENT explicit. It is an improvement, not a criterion gap.

<sub>Table A</sub>

**2026-12-17 21:40:34 CET** · ballot by M3 (google/gemini-4-neon) · round 2 · version 14 · vote **approve** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | Leave the other settled findings and the non-blocking findings other than N-B2 out of scope. |
| 2 | Every statement that rests on a source names that source. | yes | yes | The inventory comes from the owner’s local `git diff --stat eb698f7bc629..617a5d352f5b`, supplied in the brief thread |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | **Open decision — direct arm C resume coverage.** Non-blocking: `tests/test_batch.py::test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap` does not exercise same-run readmission. |
| 4 | Every finding names a file and, where it can, a line or function at the pinned commit | yes | yes | `ArmB.run` in `src/transitsieve/arms/b.py` (lines 400–407) refuses subscription sign-in for a Phase 2 batch |
| 5 | No claim about the code without having read it in the repository | yes | yes | `Batch._admit` in `src/transitsieve/batch/run.py` (lines 199–210) returns if the run intent already exists. |
| 6 | The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration | yes | yes | The SHA-256 recomputed from `config/arm-b-p2.toml` by `script:sb2808cf8` is `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. |
| 7 | Each open item ends resolved or not resolved, with the reason | yes | yes | **R-B2: resolved** — both paid entry points enforce the shared cap at the frozen rate, record refusals before paid work, and do not readmit an already-started arm C run. |
| 8 | The verdict is ASSENT or REQUIRED CHANGES, nothing in between | yes | no | **REQUIRED CHANGES** |

<sub>FORUM</sub>

**2026-12-17 21:40:35 CET** · FORUM: Table A finished (budget used up): 3 of 3 models answered the roll call; 26 messages, 5 decisions; M1 wrote 5 of 5 sections of the first draft (version 14, checks passed); 2 rounds of turns, 7 objections, 2 open (466196 tokens, $2.5044)

<sub>FORUM</sub>

**2026-12-17 21:40:35 CET** · FORUM: Both tables are through: 3 models compare the two documents blind (table A version 14, table B version 13)

<sub>Blind comparison</sub>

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

<sub>Blind comparison</sub>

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

<sub>Blind comparison</sub>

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

<sub>FORUM</sub>

**2026-12-17 21:41:00 CET** · FORUM: The base is table B's document (2 of 3 models prefer it); 4 points of the other document for the final round

<sub>Final round</sub>

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #c6af · round 0

> Take over from the other document, section "R-B1", into the section "R-B1": Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)

(take-over: section "R-B1" of table A version 14 into s2)

<sub>Final round</sub>

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #3f1a · round 0

> Take over from the other document, section "R-B2", into the section "R-B2": Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`

(take-over: section "R-B2" of table A version 14 into s3)

<sub>Final round</sub>

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #b79a · round 0

> Take over from the other document, section "N-B2 and the frozen paths", into the section "N-B2 and the frozen paths": Recommends recording the later-interval diff in `notes.md` beside the earlier one

(take-over: section "N-B2 and the frozen paths" of table A version 14 into s4)

<sub>Final round</sub>

**2026-12-17 21:41:00 CET** · FORUM (the comparison) · proposal · #7e1f · round 0

> Take over from the other document, section "Verdict", into the section "Verdict": Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known.

(take-over: section "Verdict" of table A version 14 into s5)

<sub>Final round</sub>

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #c6af · #ff30 · round 0

> Use those cases as verification targets for `RunConfig.load` and `tests/test_arm_b.py`, but don’t call them missing without reading the pinned code and tests.

<sub>Final round</sub>

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #3f1a · #4e05 · round 0

> An existing arm C run intent near the cap is a useful resume case: verify that it resumes without a second `Phase2BudgetCheck`, and recommend a new test only if coverage is missing.

<sub>Final round</sub>

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #b79a · #28be · round 0

> Record the owner-supplied later-interval diff stat in `notes.md` beside the earlier one for traceability, not as a condition for resolving the frozen paths.

<sub>Final round</sub>

**2026-12-17 21:41:05 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #7e1f · #5148 · round 0

> Keep REQUIRED CHANGES focused on supplying the diff for `preregistrations/phase2/2026-12-17-draft.md`; inspect the hunks before reopening any prior finding, and reopen only those they affect.

<sub>Final round</sub>

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #c6af · #e716 · round 0

> Naming the exact boundary cases (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`) makes R-B1's batch-restriction finding concrete and checkable against `tests/test_arm_b.py`. Each case should be cited as present or missing only after reading the test at `617a5d352f5b`.

<sub>Final round</sub>

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #3f1a · #5cda · round 0

> An arm C resume test is the direct check for "not checked twice". The test would use an existing run intent near the cap and assert that no second `Phase2BudgetCheck` is written. Keep it as a recommendation tied to `tests/test_batch.py` and `Batch._admit` unless reading shows such a test already exists.

<sub>Final round</sub>

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #b79a · #97c5 · round 0

> The person has now supplied the `eb698f7bc629..617a5d352f5b` diff --stat. Recording it in `notes.md` beside the owner's earlier diff gives the frozen-paths finding a citable source. List it as a recommendation, not a blocker, because the person's statement already resolves the item.

<sub>Final round</sub>

**2026-12-17 21:41:06 CET** · M1 (anthropic/claude-opus-5-5) · vote · disagree · on #7e1f · #de06 · round 0

> The preregistration's 20 changed lines can still be read at the pinned commit against "The arms" and "Budget", as the binding 2-of-3 decision requires. If they touch no test or gate, the verdict must be "ASSENT naming `617a5d352f5b`". Otherwise it is a REQUIRED CHANGE on `preregistrations/phase2/2026-12-17-draft.md`. A general "reopen affected findings" rule is an in-between verdict that criterion 8 forbids.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #c6af · #b1a4 · round 0

> Naming the exact boundary cases (`p2-1`, `p2-8`, `p2-r1` accepted; `p2-9`, `p2-r2` rejected) makes the non-blocking test gap concrete without bloating R-B1.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #3f1a · #c628 · round 0

> Specifying an existing run intent near the cap asserting no second `Phase2BudgetCheck` gives a clear, actionable test for the arm C resume path.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #b79a · #97cb · round 0

> Recording the later-interval diff in `notes.md` beside the earlier owner statement completes the provenance record for the frozen paths.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · M3 (google/gemini-4-neon) · vote · agree · on #7e1f · #00c3 · round 0

> Limiting the verdict to the missing patch, its reason, and a rule to reopen only affected findings keeps the outcome strictly within criterion 8 without prejudging unread hunks.

<sub>Table B</sub>

**2026-12-17 21:41:11 CET** · decision of table B on #c6af · proposed by FORUM · agreed: M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon) · against: M2 (openai/gpt-6.2-sol) · of 3

> Take over from the other document, section "R-B1", into the section "R-B1": Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)

<sub>Table B</sub>

**2026-12-17 21:41:11 CET** · decision of table B on #3f1a · proposed by FORUM · agreed: M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon) · against: nobody · of 3

> Take over from the other document, section "R-B2", into the section "R-B2": Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`

<sub>Table B</sub>

**2026-12-17 21:41:11 CET** · decision of table B on #b79a · proposed by FORUM · agreed: M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon) · against: nobody · of 3

> Take over from the other document, section "N-B2 and the frozen paths", into the section "N-B2 and the frozen paths": Recommends recording the later-interval diff in `notes.md` beside the earlier one

<sub>Table B</sub>

**2026-12-17 21:41:11 CET** · decision of table B on #7e1f · proposed by FORUM · agreed: M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon) · against: M1 (anthropic/claude-opus-5-5) · of 3

> Take over from the other document, section "Verdict", into the section "Verdict": Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · objection #ob3a32558 by FORUM on section "R-B1" · round 0 · state: **resolved** · revised in version 17 · origin {'table': 'A', 'version': 14, 'sectionId': 's2', 'title': 'R-B1'}

Defect:

> The table decided: Take over from the other document, section "R-B1", into the section "R-B1": Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)

Fix asked for:

> Work in what the section "R-B1" of the other document does better, as far as it fits this document.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · objection #od13fca1a by FORUM on section "R-B2" · round 0 · state: **resolved** · revised in version 14 · origin {'table': 'A', 'version': 14, 'sectionId': 's3', 'title': 'R-B2'}

Defect:

> The table decided: Take over from the other document, section "R-B2", into the section "R-B2": Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`

Fix asked for:

> Work in what the section "R-B2" of the other document does better, as far as it fits this document.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · objection #oc8b3472d by FORUM on section "N-B2 and the frozen paths" · round 0 · state: **resolved** · revised in version 15 · origin {'table': 'A', 'version': 14, 'sectionId': 's4', 'title': 'N-B2 and the frozen paths'}

Defect:

> The table decided: Take over from the other document, section "N-B2 and the frozen paths", into the section "N-B2 and the frozen paths": Recommends recording the later-interval diff in `notes.md` beside the earlier one

Fix asked for:

> Work in what the section "N-B2 and the frozen paths" of the other document does better, as far as it fits this document.

<sub>Final round</sub>

**2026-12-17 21:41:11 CET** · objection #o3a411e5e by FORUM on section "Verdict" · round 0 · state: **resolved** · revised in version 16 · origin {'table': 'A', 'version': 14, 'sectionId': 's5', 'title': 'Verdict'}

Defect:

> The table decided: Take over from the other document, section "Verdict", into the section "Verdict": Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known.

Fix asked for:

> Work in what the section "Verdict" of the other document does better, as far as it fits this document.

<sub>FORUM</sub>

**2026-12-17 21:42:04 CET** · FORUM: Final round finished (the document does not pass the checks: no ballots on it): 3 models; 16 messages, 4 decisions; the table wrote 5 of 5 sections (version 18, 2 check failures left) (79967 tokens, $0.3594)

<sub>FORUM</sub>

**2026-12-17 21:42:04 CET** · FORUM: Run finished: table A did not agree (budget), table B did not agree (rounds); base: table B (the comparison, preferred by 2 of 3); final round: 4 of 4 points taken over, not accepted, the base stays; result: table B, version 13 (954401 tokens, $4.8068)
