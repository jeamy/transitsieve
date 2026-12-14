# Notes on this record

Written by hand, 2026-12-14. The rest of this directory is generated from the room's export by
`scripts/forum-review-record.py`.

## Why the review ran

The pilot plan's *Code review before freeze* comes before a sealed split is opened. On 2026-12-14,
`transitsieve evaluate --split sealed --open` refused with "no review assent for kepler-5 with this method file". The
sealed split was already analysed with kepler-5 (2026-12-13/14) but not evaluated. The owner decided to run the review
in a FORUM room of its own.

## How the room was set up

- The repository was pinned to commit `b29a1509c30474f94bac8f6db657c260d9ef3fa5`. That commit also holds the
  preregistration `preregistrations/phase1/2026-12-14.md`.
- The room saw the code, the method files and the preregistration. It saw no data and no sealed label.
- Way of working: "Thorough" (both tables, then the blind comparison and the final round, 2 rounds each), the three
  strong models, a budget of 1,500,000 tokens. The owner chose this after seeing FORUM's estimate of $1.78 to $6.08.

## The owner's answer in the room

M3 asked the owner whether the CUDA backend counts as a blocker when it cannot be exercised in the room.

- **Who wrote the answer.** Claude Code (the operator's assistant) drafted it, and the owner read and approved it
  before it was sent. It appears in the transcript as the owner's answer.
- **The evidence it gave.** `TRANSITSIEVE_TEST_CUDA=1 pytest tests/test_cuda.py` was run at b29a150 on the owner's
  machine just before (4 passed), and the hashes of `bls.cu` and `bls.so` were taken at the same time.

## What the record shows on its own, and what it does not

- **The two tables reached opposite verdicts.**
  - Table A's last version (10) ends with **ASSENT**. It failed FORUM's own checks, so the models never balloted on it.
  - Table B's version 12 ends with **REQUIRED CHANGES**.
  - In the blind comparison, two of three models preferred B. M1 (Gemini), who wrote most of A, preferred A. The
    reasons are criterion by criterion in [comparison.md](comparison.md). Criterion 8 of M2's comparison says it
    directly: B's REQUIRED CHANGES follows from its findings, while A's ASSENT leaves material checks to the operator.
- **The final round.** It agreed on 3 points from A's document and wrote them into a version 13. That version was not
  accepted, so the result stayed at version 12. Neither table accepted its own document: A failed the checks, and B
  ran out of budget after two ballot rounds.
- **The owner accepted version 12 at 21:22:08 CET.** This records the review's result. It is not assent to freeze:
  version 12 says REQUIRED CHANGES.
- **Coverage.** The models read part of the analysis worker, not all of it. Version 12 lists the files it did not read
  (blocking item 11). A follow-up review on the new commit has to cover them.

## What follows from it

- Blocking items 1 to 8 (evaluator, sealed guard, preregistration text, evaluator digest) are changed in the
  repository after this commit.
- Items 9 to 12 (CUDA evidence, kernel hash, the unread files, reproducibility) go to a follow-up review with
  executed logs.
- A `ReviewAssent` record is written only after a later review assents to a named commit.
