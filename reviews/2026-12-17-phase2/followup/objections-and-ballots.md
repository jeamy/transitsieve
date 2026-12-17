# Objections and ballots

## Criteria every version was held against

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. Every finding names a file and, where it can, a line or function at the pinned commit
5. No claim about the code without having read it in the repository
6. The SHA-256 of config/arm-b-p2.toml is recomputed by a script and compared with the preregistration
7. Each open item ends resolved or not resolved, with the reason
8. The verdict is ASSENT or REQUIRED CHANGES, nothing in between

## Objections

**2026-12-17 21:36:02 CET** · objection #oe5ceedef by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> the first review's sections on them are not reopened.

Defect:

> The scope omits the disposition of the first review’s other non-blocking findings.

Fix asked for:

> State that they remain as recorded in `reviews/2026-12-17-phase2/record/result.md`, except where an in-scope change affects one.

**2026-12-17 21:36:02 CET** · objection #o416cefbb by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> Adds tests for Phase 2 admission and the cap stop (brief, item 3).

Defect:

> The diff stat does not show that the named test cases were added rather than edited or already present.

Fix asked for:

> Cite a patch for claims of additions, or distinguish the owner-reported file change from the test coverage observed in the pinned source.

**2026-12-17 21:36:02 CET** · objection #od7fb6a3f by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **open** · revised in version 13

Quoted from the section:

> If the 20 changed lines of the preregistration reach a test or a gate, that is a required change to confirm before ASSENT.

Defect:

> The preregistration’s test-and-gate check is left conditional.

Fix asked for:

> Obtain the preregistration patch or equivalent before-and-after evidence, then state whether any test or gate changed and review only those that did. If that evidence is unavailable, name the exact missing comparison as a blocker.

**2026-12-17 21:36:02 CET** · objection #oe85b41ed by M2 (openai/gpt-6.2-sol) on section "Verdict" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> Close [R-B1](#r-b1) with a cited script result comparing the file’s SHA-256 with the preregistered value

Defect:

> The required changes repeat review work the body already reports as complete.

Fix asked for:

> Replace the stale bullets with actual outstanding file-specific blockers, or, once all blockers are closed, issue `ASSENT 617a5d352f5b`.

**2026-12-17 21:36:19 CET** · objection #o6d47da59 by M3 (google/gemini-4-neon) on section "Verdict" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> **REQUIRED CHANGES**

Defect:

> The verdict is a stale placeholder saying REQUIRED CHANGES with instructions to close R-B1, R-B2, and N-B2, contradicting the body of the document where all open items are already marked resolved.

Fix asked for:

> Replace the Verdict with ASSENT naming commit `617a5d352f5b` (noting that the frozen-path check rests on the owner's statements).

**2026-12-17 21:36:19 CET** · objection #o23058802 by M3 (google/gemini-4-neon) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> I have enough evidence for N-B2 from my reads. I'll write the section now.

Defect:

> The section opens with stray drafting meta-commentary that does not belong in the final document.

Fix asked for:

> Delete the opening line "I have enough evidence for N-B2 from my reads. I'll write the section now."

**2026-12-17 21:36:27 CET** · objection #o5b9e122a by M1 (anthropic/claude-opus-5-5) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> I have enough evidence for N-B2 from my reads. I'll write the section now.

Defect:

> The section contains drafting chatter that is not part of the review.

Fix asked for:

> Delete the sentence, so the section opens with "### N-B2".

**2026-12-17 21:38:16 CET** · objection #ofbf0bf2d by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 3 · state: **open**

Quoted from the section:

> Content is checked below.

Defect:

> The preregistration row gives current headings rather than a description of the edits. The two verbatim matches establish only that those two lines survived, not where all 20 changed lines fall.

Fix asked for:

> Read the two-commit patch, summarize the edits by section, and identify any changed test or gate for targeted review.

**2026-12-17 21:38:25 CET** · objection #o781b8d20 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> Edits to \"The arms\" (the run file and its SHA-256, line 95) and to \"Budget\" (the €60 cap and the frozen rate, lines 171–202).

Defect:

> The owner's stat identifies the changed draft but does not locate its 20 changed lines. The pinned snapshot alone does not establish that only “The arms” and “Budget” changed, so the review cannot yet tell whether the settled tests and gates need to be reopened.

Fix asked for:

> Distinguish pinned observations from verified edits, and list the draft-only patch as an open decision with a recommendation to obtain it before assent. Reopen only any changed material that affects the settled findings.

**2026-12-17 21:38:25 CET** · objection #o1dc39440 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **confirmed** · revised in version 10

Quoted from the section:

> The four tests added to `tests/test_arm_b.py` are:

Defect:

> The inventory counts assertions inside a test as a fourth test.

Fix asked for:

> List the three named tests and describe the batch-restriction assertions as part of the run-file test.

**2026-12-17 21:38:25 CET** · objection #oe77d3c40 by M2 (openai/gpt-6.2-sol) on section "R-B1" · round 1 · state: **confirmed** · revised in version 11

Quoted from the section:

> This review did not read those lines, so it does not cross-check the anchors against them.

Defect:

> The section calls all four checks resolved but never compares the two configured anchors with the preregistration passage that identifies them. The file's comment and the test's expectations do not establish that match.

Fix asked for:

> Read and cite the pinned anchor passage, compare both configured anchors against it, and put the reasoned disposition at the end of the section.

**2026-12-17 21:38:25 CET** · objection #o4f84f876 by M2 (openai/gpt-6.2-sol) on section "R-B2" · round 1 · state: **confirmed** · revised in version 12

Quoted from the section:

> Result: resolved.

Defect:

> The section restates more implementation detail than the brief asks for and ends with an optional test recommendation rather than the required disposition.

Fix asked for:

> Reduce it to five sourced findings tied to the Budget text and named tests, keep the direct arm C resume test as a non-blocking recommendation, and finish with “resolved” and the reason.

**2026-12-17 21:38:25 CET** · objection #o9d525d8c by M2 (openai/gpt-6.2-sol) on section "N-B2 and the frozen paths" · round 1 · state: **confirmed** · revised in version 13

Quoted from the section:

> Together the two statements cover `f81893def229..617a5d352f5b`.

Defect:

> The section ends with an optional recordkeeping recommendation, not the required disposition, and its combined history claim risks extending the earlier evidence to `evaluate/`.

Fix asked for:

> State that the two intervals cover the paths named in the brief, that `evaluate/` is attested only for the second interval, and finish with “resolved” and the reason.

**2026-12-17 21:38:25 CET** · objection #o6e773b3a by M2 (openai/gpt-6.2-sol) on section "Verdict" · round 1 · state: **open** · revised in version 14

Quoted from the section:

> Those sections therefore stand.

Defect:

> The assent treats the draft's effect on the settled tests and gates as established, although the available diff stat does not locate those edits. The verdict also repeats optional work and buries the scope note.

Fix asked for:

> If the draft patch is still unavailable, give only REQUIRED CHANGES, naming `preregistrations/phase2/2026-12-17-draft.md` and the evidence needed to determine whether any settled finding must be reopened. If the patch clears that issue, give only ASSENT naming the pin. Move scope and optional recommendations out of the verdict.

**2026-12-17 21:40:19 CET** · objection #o64a08185 by M2 (openai/gpt-6.2-sol) on section "Changes since eb698f7" · round 1 · state: **open**

Quoted from the section:

> Leave the other settled findings and the non-blocking findings other than N-B2 out of scope.

Defect:

> The scope sentence does not identify which settled findings are carried forward or distinguish the arm C reranking and verification from the admission change reviewed here.

Fix asked for:

> Add a short scope note before the inventory naming `decide.py`, `draw.py`, arm A, arm C reranking and verification, kepler-5 digests, `PoolScore`, and non-blocking findings other than N-B2 as not reopened. Separately state that whether the preregistered tests and gates need reopening depends on the requested patch.

**2026-12-17 21:41:11 CET** · objection #ob3a32558 by FORUM on section "R-B1" · round 0 · state: **resolved** · revised in version 17 · origin {'table': 'A', 'version': 14, 'sectionId': 's2', 'title': 'R-B1'}

Defect:

> The table decided: Take over from the other document, section "R-B1", into the section "R-B1": Names concrete missing test cases for the batch boundary (accept `p2-1`, `p2-8`, `p2-r1`; reject `p2-9`, `p2-r2`)

Fix asked for:

> Work in what the section "R-B1" of the other document does better, as far as it fits this document.

**2026-12-17 21:41:11 CET** · objection #od13fca1a by FORUM on section "R-B2" · round 0 · state: **resolved** · revised in version 14 · origin {'table': 'A', 'version': 14, 'sectionId': 's3', 'title': 'R-B2'}

Defect:

> The table decided: Take over from the other document, section "R-B2", into the section "R-B2": Proposes a concrete arm C resume test: an existing run intent near the cap, asserting no second `Phase2BudgetCheck`

Fix asked for:

> Work in what the section "R-B2" of the other document does better, as far as it fits this document.

**2026-12-17 21:41:11 CET** · objection #oc8b3472d by FORUM on section "N-B2 and the frozen paths" · round 0 · state: **resolved** · revised in version 15 · origin {'table': 'A', 'version': 14, 'sectionId': 's4', 'title': 'N-B2 and the frozen paths'}

Defect:

> The table decided: Take over from the other document, section "N-B2 and the frozen paths", into the section "N-B2 and the frozen paths": Recommends recording the later-interval diff in `notes.md` beside the earlier one

Fix asked for:

> Work in what the section "N-B2 and the frozen paths" of the other document does better, as far as it fits this document.

**2026-12-17 21:41:11 CET** · objection #o3a411e5e by FORUM on section "Verdict" · round 0 · state: **resolved** · revised in version 16 · origin {'table': 'A', 'version': 14, 'sectionId': 's5', 'title': 'Verdict'}

Defect:

> The table decided: Take over from the other document, section "Verdict", into the section "Verdict": Keeps the verdict to the missing patch and why it matters, with a general rule to reopen only affected findings rather than prescribing outcomes before the hunks are known.

Fix asked for:

> Work in what the section "Verdict" of the other document does better, as far as it fits this document.

## Ballots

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
