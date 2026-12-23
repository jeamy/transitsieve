## Scope and commit

Scope: this section covers F3 only. F3 reviews only the diff `reviews/2026-12-23-phase4/f2/changes.diff`, read in the repository snapshot at the pinned commit `826d9992a7c1`. The changes it records are listed in the "Follow-up F2" table of `reviews/2026-12-23-phase4/notes.md`.

`70776ffb64b5` is named only as F2's base. F2 ran at that commit and ended in REQUIRED CHANGES with two items, both about log lines (`reviews/2026-12-23-phase4/f2/result.md`, "The three fixes", point 3, and "Verdict"). The verdict in [Verdict](#verdict) is for `826d9992a7c1`.

### What is reviewed

- **F2's two required items**, in [The logging](#the-logging):
  - suppression independent of record level, in `src/transitsieve/phase4/run.py` `quiet`;
  - the missing tests, in `tests/test_phase4_run.py`.
- **Side effects of the diff**, in [Side effects and tests](#side-effects-and-tests):
  - the reordered measured-error check in `src/transitsieve/phase4/dev.py` `gaia_case` (F2's N2);
  - the added assertions in `tests/test_phase4_judge.py` (F2's N1 and N4).

The purpose that decides what blocks comes from the brief. No log line of `httpx` or `httpcore`, which log at DEBUG and INFO, may name a source. Any logging finding beyond that purpose is listed under [Non-blocking findings](#non-blocking-findings).

### What is left out

- **The range of the diff.** We assume that `changes.diff` is exactly `70776ffb64b5..826d9992a7c1`. The snapshot carries no history, so this cannot be checked by a git comparison. It is taken from the brief and from `notes.md`.
- **Findings already closed.** These are cited from `reviews/2026-12-23-phase4/f2/result.md` ("Side effects on prior closures") and `notes.md` (tables "Run 1", "Follow-up F1", "Follow-up F2"), not re-reviewed:
  - run 1's items 1–6, with item 3 withdrawn;
  - F1's three edge cases;
  - F2's closure of the header check and of the measured flux error.

  They return only if this diff touches their code.
- **The owner's constants.** The brief marks them as the owner's decision and unchanged.
- **The draft's section "Review and signature".** Per the brief, it changed only to state this run.
- **Live archive behaviour.** Per the brief, no sealed star has been sent to the archive. No live request was made for this review.
- **Test execution.** The tests were inspected, not run. `notes.md` states for F2 that "the new tests fail on the code of `70776ff`". That claim is taken from `notes.md` and not re-run here.

## The logging

### 1. Level-independent suppression in `quiet` — closed

**F2 requirement.** `reviews/2026-12-23-phase4/f2/result.md` ("Verdict", item 1) required `quiet` in `src/transitsieve/phase4/run.py` to suppress logging at every level during archive requests rather than stopping at `logging.CRITICAL`, while preserving restoration of the prior logging state on normal and exceptional exit.

**Code inspection at `826d9992a7c1`.** In `src/transitsieve/phase4/run.py` (`quiet`, lines 117–126), the context manager saves `held = logging.root.manager.disable` (line 121), raises the process-wide disable threshold with `logging.disable(sys.maxsize)` (line 122), and restores `logging.disable(held)` in its `finally` block (lines 125–126). Because `logging.disable` acts at the `Manager` level before any logger dispatches to handlers, every logging call at or below `sys.maxsize`—including `httpx` and `httpcore` at `DEBUG` and `INFO`, as well as loggers created after entering `quiet` with direct handlers attached—is blocked. All archive requests in `run` remain wrapped by `with quiet():` (line 161). Any theoretical custom level above `sys.maxsize` is outside the brief's purpose (preventing `httpx` and `httpcore` from naming a source at `DEBUG` or `INFO`) and is non-blocking.

### 2. Regression tests for `quiet` — closed

**F2 requirement.** `reviews/2026-12-23-phase4/f2/result.md` ("Verdict", item 2) required `tests/test_phase4_run.py` to verify that a logger created inside `quiet` cannot emit to its own handler at a level above `CRITICAL`, and that an exception restores the exact pre-existing logging threshold.

**Tests inspected at `826d9992a7c1`.**

- `test_quiet_holds_for_a_logger_made_inside` (`tests/test_phase4_run.py`, lines 131–150) creates `httpcore.made_later` inside `with p4.quiet():`, attaches a direct `Direct` handler at `DEBUG`, and logs at `DEBUG`, `CRITICAL`, and each level in `(logging.CRITICAL + 1, 1000, sys.maxsize)` (lines 145–146). It asserts that neither the direct handler nor `caplog` receives `"source 1"`, and that a `DEBUG` record emitted after normal exit reaches both.
- `test_quiet_restores_the_threshold_it_found_after_an_exception_too` (`tests/test_phase4_run.py`, lines 153–167) is parametrized over `before` in `[0, 20, 60]` (`NOTSET`, `INFO`, and above `CRITICAL`). It sets `logging.disable(before)`, checks that `logging.root.manager.disable == sys.maxsize` inside `p4.quiet()`, checks restoration to `before` after normal exit, raises `RuntimeError` inside `p4.quiet()`, and checks restoration to `before` after the exception. A surrounding `try`/`finally` restores the test runner's original disable level.

Both items of F2's verdict are closed by inspection of `reviews/2026-12-23-phase4/f2/changes.diff`, `src/transitsieve/phase4/run.py`, and `tests/test_phase4_run.py` at `826d9992a7c1`.

## Side effects and tests

### N1 — Positive added error

F2 identified this coverage gap in `reviews/2026-12-23-phase4/f2/result.md`:

> `reviews/2026-12-23-phase4/f2/result.md`: No test checks that valid rows produce the same median and outcome when the added error is positive. A positive added error is the case where `hypot(e, add)` could mask a defect.

At `826d9992a7c1`, `test_unusable_measurements_are_dropped_and_never_raise` in `tests/test_phase4_judge.py` compares `good` with `good + bad` using an added error of `0.5`:

> `tests/test_phase4_judge.py`:     assert c["kept_visits"] == 20 and (c.pop("raw_visits"), d.pop("raw_visits")) == (20, 20 + len(bad))
> `tests/test_phase4_judge.py`:     assert c == d  # with a positive added error as well: all but the count of raw rows

This checks both raw counts and equality of every remaining returned field, including the outcome and the kept count. It closes the requested outcome-comparison gap for this fixture; it does not independently assert an internal median.

### N2 — Measured error checked before combination

In `src/transitsieve/phase4/dev.py`, `gaia_case`, the old and new branches are shown in `reviews/2026-12-23-phase4/f2/changes.diff`. Both skip a `None` measured error at conversion and reject NaN, infinity, zero, and negative measured errors. Both require finite time and finite positive flux. With otherwise valid inputs, both reject a non-finite added error and keep the same combined error when `math.hypot(e, add)` is finite. **The results are not identical for every possible row:** finite inputs can produce an infinite `hypot`; the old predicate drops that row, while the new predicate appends it with an infinite error. See [Non-blocking findings](#non-blocking-findings).

### N4 — Fresh empty TAP response

F2 described the missing coverage in `reviews/2026-12-23-phase4/f2/result.md`:

> `reviews/2026-12-23-phase4/f2/result.md`: **Recommendation:** non-blocking. Optionally add a fresh-answer case with an empty TAP body to `test_an_error_document_under_status_200_is_not_an_empty_answer`.

At `826d9992a7c1`, that function in `tests/test_phase4_judge.py` supplies a fresh mocked HTTP 200 response with an empty body to `Archive.adql`:

> `tests/test_phase4_judge.py`:     empty = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200, text="")))
> `tests/test_phase4_judge.py`:     with pytest.raises(ValueError):
> `tests/test_phase4_judge.py`:         g.Archive(tmp_path, empty, pause_s=0, waits_s=()).adql("q", ("a",))
> `tests/test_phase4_judge.py`:     assert not list(tmp_path.rglob("*.bin"))

This checks that the fresh empty TAP answer raises rather than returning an empty result, and that no `.bin` cache file remains. The assertions were inspected, not rerun; `reviews/2026-12-23-phase4/notes.md` reports 314 passing tests and an unchanged development summary on a cached rerun with zero archive calls.

## Non-blocking findings

### NB1: `hypot` overflow for finite inputs near the float limit

- **File and function:** `src/transitsieve/phase4/dev.py`, `gaia_case`.
- **Code at `826d9992a7c1`:**

> `src/transitsieve/phase4/dev.py`: vis.append((r, f, math.hypot(e, add), t))

**What changed.** The old predicate tested the combined `err` for finiteness. The new predicate tests `e` and `add`, but not their combination (`reviews/2026-12-23-phase4/f2/changes.diff`, hunk `@@ -96,9 +96,9 @@`). Take two finite values whose root sum of squares exceeds the largest double, for example `e = add = 1e308`. Under the old code that row was dropped. Under the new code it is kept with an infinite error.

**Effect.** The row would then carry infinite weight downstream. That could change `median` and the outcome for such a row.

**Why it does not block.**
- Gaia `g_flux_error` and the owner's added error are many orders of magnitude below `1e308`, so no physical row reaches this case.
- It has nothing to do with log lines of `httpx` or `httpcore`, so it lies outside the brief's purpose.
- It is the only difference from the old branch found in [Side effects and tests](#side-effects-and-tests), under N2.

**Open decision, with recommendation.** Should `gaia_case` also test the combined error?
- Recommendation: yes, in a later change and not before freeze. Keep the new order, and also require `math.isfinite(math.hypot(e, add))` before appending.
- This restores the old behaviour for every row while keeping F2's N2 intent.
- It does not hold the signature.

### NB2: Disabling sits at the process level, not on the HTTP loggers

- **File and function:** `src/transitsieve/phase4/run.py`, `quiet`.
- **Code at `826d9992a7c1`:**

> `src/transitsieve/phase4/run.py`:     logging.disable(sys.maxsize)

**What it does.** This silences every logger of the process for the duration of the block, not only `httpx` and `httpcore`. The docstring states this as intended. The run's own messages go to stderr by `print`.

**Why it does not block.** It exceeds the purpose: nothing is leaked. The only cost is lost diagnostics from other libraries during archive calls.

**Open decision, with recommendation.** Should `quiet` be narrowed to the HTTP loggers?
- Recommendation: no.
- A process-wide disable also covers loggers made after entry. A narrower filter would reopen exactly the gap F2's second item tested (`tests/test_phase4_run.py`, `test_quiet_holds_for_a_logger_made_inside`).

### NB3: The N1 assertion does not pin the median itself

- **File and function:** `tests/test_phase4_judge.py`, `test_unusable_measurements_are_dropped_and_never_raise`.
- **Assertion at `826d9992a7c1`:**

> `tests/test_phase4_judge.py`:     assert c == d  # with a positive added error as well: all but the count of raw rows

**What it covers.** The assertion compares the returned dictionaries. It does not compare the internal `med` computed in `gaia_case`.

**Why it does not block.** A difference in `med` would reach the result only through fields that are returned.

**Recommendation.** None required. If `med` is ever exposed in the result, this assertion covers it automatically.

## Verdict

**ASSENT** for commit `826d9992a7c1`.

Both required items from F2 (`reviews/2026-12-23-phase4/f2/result.md`, "Verdict") are closed in [The logging](#the-logging), and the remaining changes in `reviews/2026-12-23-phase4/f2/changes.diff` introduce no blocking defects ([Side effects and tests](#side-effects-and-tests); non-blocking items are listed separately in [Non-blocking findings](#non-blocking-findings)).

The preregistration may be signed and the sealed run started once per method.
