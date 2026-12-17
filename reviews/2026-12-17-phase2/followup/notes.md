# Follow-up review, Phase 2 (2026-12-17)

- Same room, task `review-phase2-followup`, run `rmxs0lyoa9cb87215`, at commit `617a5d352f5b` (188 files). Started by
  the owner on the page, with the room's defaults (both tables, 2 rounds, 1M tokens, 10 USD): 954k tokens,
  4.81 USD.
- The brief said the changed files were "listed below" and left the list out. The tables asked; the owner's answer gave
  the output of `git diff --stat eb698f7bc629..617a5d352f5b` (11 files) and stated that no frozen path changed. Both
  are in `transcript.md`.

## The verdict and how it closes

Table B's result (version 13) finds R-B1, R-B2 and N-B2 resolved and the frozen paths unchanged by the owner's
statements. Its verdict is REQUIRED CHANGES with one item only: the owner is to supply
`git diff eb698f7bc629..617a5d352f5b -- preregistrations/phase2/2026-12-17-draft.md`, because the room could not see
which sections the draft's changed lines fall in. The verdict fixes the outcome in advance: if every hunk lies in
"The arms" (draft lines 62–109) or "Budget" (171–207), the item lapses and **the verdict becomes ASSENT naming
`617a5d352f5b` with no further review**; a hunk in "The decision" or "Power analysis" would be held against
`decide.py`.

The diff, run on the owner's checkout on 2026-12-17, has two hunks:

```
@@ -90 +90,7 @@     new lines 90–96, in "The arms" (62–109): the access sentence and the run file with its SHA-256
@@ -184,0 +191,12 @@ new lines 191–202, in "Budget" (171–207): the check before every paid run
```

No line of "The decision" (123–142) or "Power analysis" (143–170) changed. By the verdict's own condition, the review
ends in **ASSENT for `617a5d352f5b`**.

The non-blocking findings of both runs stay open as listed (`../record/result.md`, "Non-blocking findings"; this
`result.md` notes that the test of `Batch._admit` does not exercise the branch with a started run).
