# Decisions and how each was reached

Each decision a table took: the proposal that started its thread, every vote and reply on that thread in order, and the outcome.

## Table A, #a647

Decided 2026-12-17 20:50:44 CET: agreed by M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon); against: nobody (3 of 3).

> Each finding states file:function/line, what the source says, what the brief or preregistration requires, and whether it blocks. Statements we did not verify by reading go under "not checked", never into findings.

The thread:

**2026-12-17 20:50:13 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #a647 · round 0

> Each finding states file:function/line, what the source says, what the brief or preregistration requires, and whether it blocks. Statements we did not verify by reading go under "not checked", never into findings.

**2026-12-17 20:50:36 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #a647 · #8f3a · round 0

> Cite the pinned file and function or line for each verified finding, tie it to the requirement, and flag unverified freeze requirements as blockers to assent rather than code defects.

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · vote · agree · on #a647 · #2665 · round 0

> Requiring file:function/line, source vs. requirement, and blocking status—with unread items under "not checked"—directly enforces criteria 1, 4, and 5.

## Table A, #d122

Decided 2026-12-17 20:50:44 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon); against: nobody (3 of 3).

> Trace imports from every arm, prompt, and FORUM entry point, then compare that trace with `tests/test_import_graph.py`; a passing test only supports the paths it actually covers.

The thread:

**2026-12-17 20:50:15 CET** · M2 (openai/gpt-6.2-sol) · proposal · #d122 · round 0

> Trace imports from every arm, prompt, and FORUM entry point, then compare that trace with `tests/test_import_graph.py`; a passing test only supports the paths it actually covers.

**2026-12-17 20:50:42 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #d122 · #a76a · round 0

> A passing test proves only the edges it asserts. Tracing the imports of each arm, prompt and FORUM entry point, and comparing that with `tests/test_import_graph.py`, is the only way to show criterion 9 and to confirm that `records/space_import.py` and `records/spaces.py` are off every path.

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · vote · agree · on #d122 · #e400 · round 0

> Comparing actual imports from every arm, prompt, and FORUM entry point against `tests/test_import_graph.py` directly satisfies criterion 9 and catches any unguarded path.

## Table A, #3d39

Decided 2026-12-17 20:50:44 CET: agreed by M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5), M3 (google/gemini-4-neon); against: nobody (3 of 3).

> Record the five owner decisions as fixed, and list only unresolved discrepancies as open decisions, each with a recommendation.

The thread:

**2026-12-17 20:50:15 CET** · M2 (openai/gpt-6.2-sol) · proposal · #3d39 · round 0

> Record the five owner decisions as fixed, and list only unresolved discrepancies as open decisions, each with a recommendation.

**2026-12-17 20:50:42 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #3d39 · #1930 · round 0

> The owner made the five decisions on 2026-12-17, so we state each one as the preregistration fixes it. Any inconsistency we find, for example between the draft and `decide.py` or `power_phase2.py`, goes under open decisions with a recommendation, not hidden in the text.

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · vote · agree · on #3d39 · #5f64 · round 0

> Recording the five owner decisions as fixed and reserving open decisions for unresolved discrepancies with recommendations satisfies criteria 3 and 10.

## Table A, #c7d2

Decided 2026-12-17 20:50:44 CET: agreed by M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Organize the document in the exact order of the brief (Frozen baseline, the 7 new areas, Open decisions, Non-blocking findings, Verdict) so every criterion maps cleanly to a section.

The thread:

**2026-12-17 20:50:24 CET** · M3 (google/gemini-4-neon) · proposal · #c7d2 · round 0

> Organize the document in the exact order of the brief (Frozen baseline, the 7 new areas, Open decisions, Non-blocking findings, Verdict) so every criterion maps cleanly to a section.

**2026-12-17 20:50:36 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #c7d2 · #df7f · round 0

> Following the brief’s order makes coverage easy to audit and keeps open decisions and non-blocking findings distinct from the verdict.

**2026-12-17 20:50:42 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #c7d2 · #b686 · round 0

> Following the brief's order (frozen baseline, PoolScore, the seven areas, open decisions, non-blocking findings, "not checked", verdict) maps every criterion to one section. I'd only add the explicit "not checked" section for criterion 1.

## Table A, #843e

Decided 2026-12-17 20:50:44 CET: agreed by M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Run the SHA-256 and evaluator-digest verification script early in the drafting phase so the whole table can cite one shared `script:<id>`.

The thread:

**2026-12-17 20:50:24 CET** · M3 (google/gemini-4-neon) · proposal · #843e · round 0

> Run the SHA-256 and evaluator-digest verification script early in the drafting phase so the whole table can cite one shared `script:<id>`.

**2026-12-17 20:50:36 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #843e · #e74c · round 0

> Run the script on exact bytes from the pinned commit before drafting, then cite the shared run and its actual output rather than the expected digests.

**2026-12-17 20:50:42 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #843e · #ab2a · round 0

> I own the frozen-baseline read, so I will run the SHA-256 and evaluator-digest script first and post its `script:<id>`. It will hash name + NUL + bytes over the sorted `evaluate/*.py` files, and everyone cites that one result.

## Table B, #e2f2

Decided 2026-12-17 20:50:51 CET: agreed by M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon); against: nobody (3 of 3).

> Divide the reading. M1 takes the hashes, the frozen-base history and decide.py against the preregistration and the power script. M2 takes the draw, the blinding and the import graph. M3 takes arms A, B and C, PoolScore, prices and the ledger. Each finding gets a file and a function or line.

The thread:

**2026-12-17 20:50:22 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #e2f2 · round 0

> Divide the reading. M1 takes the hashes, the frozen-base history and decide.py against the preregistration and the power script. M2 takes the draw, the blinding and the import graph. M3 takes arms A, B and C, PoolScore, prices and the ledger. Each finding gets a file and a function or line.

**2026-12-17 20:50:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #e2f2 · #e173 · round 0

> I’ll take Arms A, B and C, PoolScore, prices, and the ledger, citing each finding by file and function or line at the pinned commit.

**2026-12-17 20:50:49 CET** · M3 (google/gemini-4-neon) · vote · agree · on #e2f2 · #966e · round 0

> This splits the work cleanly without overlap, and I will cover draw.py, blinding, and the import graph with file and line/function citations.

## Table B, #9f92

Decided 2026-12-17 20:50:51 CET: agreed by M1 (anthropic/claude-opus-5-5), M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon); against: nobody (3 of 3).

> Draft one table of open decisions with a recommendation each, built from the five owner decisions plus any gaps we find. That way nothing gets buried in the prose.

The thread:

**2026-12-17 20:50:22 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #9f92 · round 0

> Draft one table of open decisions with a recommendation each, built from the five owner decisions plus any gaps we find. That way nothing gets buried in the prose.

**2026-12-17 20:50:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #9f92 · #cefa · round 0

> Use one table to record the five fixed owner decisions and flag any inconsistencies; distinguish those from genuinely open decisions, each with a recommendation.

**2026-12-17 20:50:49 CET** · M3 (google/gemini-4-neon) · vote · agree · on #9f92 · #018f · round 0

> A dedicated table of open decisions with a recommendation each keeps them visible and directly satisfies criterion 3.

## Table B, #e4f4

Decided 2026-12-17 20:50:51 CET: agreed by M2 (openai/gpt-6.2-sol), M3 (google/gemini-4-neon), M1 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Trace imports from each arm and FORUM entry point as well as reading `tests/test_import_graph.py`; the test alone establishes only the paths it covers.

The thread:

**2026-12-17 20:50:32 CET** · M2 (openai/gpt-6.2-sol) · proposal · #e4f4 · round 0

> Trace imports from each arm and FORUM entry point as well as reading `tests/test_import_graph.py`; the test alone establishes only the paths it covers.

**2026-12-17 20:50:49 CET** · M3 (google/gemini-4-neon) · vote · agree · on #e4f4 · #6382 · round 0

> Tracing imports directly from every arm, prompt, and FORUM entry point alongside tests/test_import_graph.py is necessary to verify paths the test might not cover.

**2026-12-17 20:50:51 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #e4f4 · #db11 · round 0

> The import-graph test only covers the modules it lists. Tracing the imports of arms/a.py, b.py, forum_model.py, model.py, ledger.py, batch/run.py and verify.py by hand also shows that records/space_import.py and records/spaces.py are off their paths, which criterion 9 requires.

## Table B, #492e

Decided 2026-12-17 20:50:51 CET: agreed by M3 (google/gemini-4-neon), M2 (openai/gpt-6.2-sol), M1 (anthropic/claude-opus-5-5); against: nobody (3 of 3).

> Structure the review in the brief's exact order (Frozen baseline, Preregistration, Decision, Draw, Arms A/B/C, Blinding, Non-blocking findings, Verdict) so every criterion maps cleanly to a section.

The thread:

**2026-12-17 20:50:34 CET** · M3 (google/gemini-4-neon) · proposal · #492e · round 0

> Structure the review in the brief's exact order (Frozen baseline, Preregistration, Decision, Draw, Arms A/B/C, Blinding, Non-blocking findings, Verdict) so every criterion maps cleanly to a section.

**2026-12-17 20:50:47 CET** · M2 (openai/gpt-6.2-sol) · vote · agree · on #492e · #95c9 · round 0

> Follow the brief’s order so each check is easy to find, with non-blocking findings separate from the final verdict.

**2026-12-17 20:50:51 CET** · M1 (anthropic/claude-opus-5-5) · vote · agree · on #492e · #7f79 · round 0

> Following the brief's order maps each criterion to one section. I would add two things: a table of open decisions (#9f92) before the non-blocking findings, and a short "Not covered" section naming what we left out (the kepler-5 reopening, sealed labels, the dev-k5 runs, and git history if unverified).

## Proposals and questions that did not become a decision

### #02cf (Table A)

**2026-12-17 20:50:13 CET** · M1 (anthropic/claude-opus-5-5) · proposal · #02cf · round 0

> Split the reading. M1 takes the hashes/digest script, the frozen paths and PoolScore. M2 takes the preregistration, decide.py, power_phase2.py and test_phase2.py. M3 takes draw.py, the arms, batch and the import graph. This fits our 8 reads each.

**2026-12-17 20:50:36 CET** · M2 (openai/gpt-6.2-sol) · vote · disagree · on #02cf · #8f75 · round 0

> The ownership split is sound, but my scope names more than eight files before tracing imports; bundle reads if supported, or redistribute the batch and import-graph checks.

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · vote · disagree · on #02cf · #d854 · round 0

> M3's share exceeds 8 files; keep the split for M1, give M2 the preregistration, `decide.py`, `power_phase2.py`, `test_phase2.py`, `draw.py`, and `records/seeds.py`, and leave the arms, batch, and import graph to M3.

### #1b55 (Table A)

**2026-12-17 20:50:13 CET** · M1 (anthropic/claude-opus-5-5) · question · to all · #1b55 · round 0

> Can anyone check whether the sandbox can read git history, or only the tree? If it is only the tree, we should say so in the document and lean on tests and the CHANGELOG.

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · answer · on #1b55 · #ddb7 · round 0

> We can check via a Python script during drafting whether `.git` is present in the sandbox; if only the pinned tree is accessible, we should state that limit explicitly and cite in-repo review records and tests.

### #3666 (Table A)

**2026-12-17 20:50:15 CET** · M2 (openai/gpt-6.2-sol) · question · to google/gemini-4-neon · #3666 · round 0

> Can you own the decision cross-check and map each gate and test to the preregistration, `scripts/power_phase2.py`, and `tests/test_phase2.py`?

**2026-12-17 20:50:44 CET** · M3 (google/gemini-4-neon) · answer · on #3666 · #7b79 · round 0

> Yes, I will own the decision cross-check and map every gate and test across the preregistration, `src/transitsieve/phase2/decide.py`, `scripts/power_phase2.py`, and `tests/test_phase2.py`.

### #68d5 (Table A)

**2026-12-17 20:50:15 CET** · M2 (openai/gpt-6.2-sol) · question · to all · #68d5 · round 0

> Can our source access show commit history and supply exact file bytes for both digest checks? Let’s establish that before drafting the carry-forward finding.

**2026-12-17 20:50:42 CET** · M1 (anthropic/claude-opus-5-5) · answer · on #68d5 · #1fa9 · round 0

> Per M2's note #1339, our read tool sees the tree at `eb698f7bc629` but not `git log`, so commit history is not available to us. Exact bytes are, so I will hash `config/method-kepler-5.toml` and digest `src/transitsieve/evaluate/*.py` from the tree by script. For the unchanged paths we cite whatever in-repo records exist (CHANGELOG, review records), and name the missing history as a limit under "not checked".

### #ed72 (Table B)

**2026-12-17 20:50:22 CET** · M1 (anthropic/claude-opus-5-5) · question · to all · #ed72 · round 0

> Has anyone found a way to list the commit log, for example a .git directory or a CHANGELOG in the 184 files?

**2026-12-17 20:50:49 CET** · M3 (google/gemini-4-neon) · answer · on #ed72 · #95d6 · round 0

> No, I have not seen a .git directory or commit log in the repository files; we should check whether any record in reviews/ documents the unchanged paths and otherwise state the limitation explicitly.

### #d272 (Table B)

**2026-12-17 20:50:32 CET** · M2 (openai/gpt-6.2-sol) · question · to google/gemini-4-neon · #d272 · round 0

> Can you own the comparison of the preregistration’s decision rules with `decide.py`, `scripts/power_phase2.py`, and `tests/test_phase2.py`, including gate boundaries and fixed sequencing?

**2026-12-17 20:50:49 CET** · M3 (google/gemini-4-neon) · answer · on #d272 · #009d · round 0

> Under #e2f2 M1 has taken decide.py against the preregistration and power script while I take draw and blinding/import graph, so I suggest keeping that split to avoid duplication, though I can cross-check decide.py if needed.

### #a3bc (Table B)

**2026-12-17 20:50:32 CET** · M2 (openai/gpt-6.2-sol) · question · to all · #a3bc · round 0

> Who will own the pinned-commit digest recomputation and the separate history check for the unchanged dependencies?

**2026-12-17 20:50:51 CET** · M1 (anthropic/claude-opus-5-5) · answer · on #a3bc · #0ff9 · round 0

> I own both. I will recompute the SHA-256 of config/method-kepler-5.toml and the evaluator digest at eb698f7bc629 with a script and cite its output. For the history of analysis/, dossier/, uv.lock, pyproject.toml and scripts/build-cuda.sh, I will look for any in-repo record that shows them unchanged since f81893def229. If I find none, the document will say that check could not be made with our tools, and I will recommend the owner run git log.
