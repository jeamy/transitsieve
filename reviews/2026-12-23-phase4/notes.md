# Review before freeze, Phase 4 (2026-12-23)

Room `transitsieve-review-phase4` on FORUM, table B, 2 rounds, 15 USD and 1M tokens a run; models Gemini
(`openrouter/~google/gemini-neon-latest`), openai/gpt-6.2-sol, anthropic/claude-opus-5-5. At most two runs (owner's word).

## Run 1, at `7c99eaeaee246fe2336f9a2697932913d6371e7b`

Task `bmxzo415k534edb2c`, run `rmxzo4h75d5447a12`, 1,012k tokens, 4.81 USD. It ended at its token budget without a
ballot; version 16 is complete (`run-1/result.md`, `run-1/discussion.json`). Verdict: **REQUIRED CHANGES**.

| Item | Done |
|---|---|
| 1. An error text under status 200 parses as an empty result | `gaia_dr4.py` `adql` takes the columns the answer's header must hold and raises before caching |
| 2. Unusable measurements raise or are misclassified | `dev.py` `gaia_case` drops a row without finite time, finite positive flux and finite positive error before the median; `visit_ok` needs a positive error |
| 3. The opening on a restart | withdrawn by the review itself ("The sealed run"): `put` returns "exists" for the same payload and refuses another. Tests for both cases added |
| 3, replacement. The HTTP library's log lines hold source ids | `run.py` `quiet`: `httpx` and `httpcore` reach no handler while the archive is asked |
| 4. What "supporting dimming" means | draft, "What the outcomes mean"; `judge.py` docstring |
| 5. What "tension" means | the same |
| 6. Gaia's two tables in one count; interval and Fisher test not computed | `tally` counts each table; `compare` writes the interval, the 10 % rule and the Fisher p into the public result |

Non-blocking findings taken as well: 429 is retried; the coefficients are checked before they are cached; a missing depth
stops the run before the opening; the method's name and digest must stand together in the draft; tests with covariance on
both sides and at the class limits; one process at a time; the precedence of a binary over a TOI, the limits of the null
test and the cases behind the scatter are stated in the draft. Found while doing this: a star without a G magnitude would
have failed for ever; it now has no usable coverage.

No threshold changed. The development run gives the same counts as before (`phase4/dev/2026-12-23.json`), 0 archive calls.

## Follow-up F1, at `f374e9f884e1c535c1b0acb1c79cef339d0573b6`

Task `bmxzoxkzy5855186d`, run `rmxzoxxgoc3aec869`, 570k tokens, 2.65 USD; version 14 (`f1/result.md`,
`f1/discussion.json`). Items 4, 5 and 6 closed, item 3 withdrawn; the interval, the 10 % rule and the Fisher test
recomputed and equal. Verdict: **REQUIRED CHANGES**, three edge cases:

| Open point | Done (`f1/changes.diff`) |
|---|---|
| The header was checked on a fetch, not on a read from the cache | `with_columns` checks both, for TAP and epoch photometry, the latter with every column the judgment reads (N1) |
| A measured flux error of zero or below was hidden by the added error | `gaia_case` needs the measured error itself finite and positive |
| A logger made during the run with a handler of its own could still emit | `quiet` switches logging off for the process (`logging.disable`) and restores it |

Also taken: a G magnitude "nan" counts as missing (N2); the test counts the calls of a restart (N3). An empty body of the
data server stays "no epoch photometry": on 2026-12-23 it answered status 200 with zero bytes for an id that has none; an
empty body of the TAP service is an error. The sealed run's cache starts empty: no request for a sealed star was ever
made. 311 tests pass; the development counts are unchanged. None of the three occurred in the development run.

The two approved runs are used: 7.46 USD. The changes after F1 have no assent yet.

## Follow-up F2, at `70776ffb64b545669bc082ae2c241d7a9409d6d7`

A third run of at most 5 USD, approved by the owner on 23 December 2026, for the changes after F1 alone (`brief-f2.md`).
Task `bmxzu44r7c8d59b1e`, run `rmxzu4f53e1ce28cd`, 165k tokens, 0.75 USD; version 6, accepted by the table (`f2/result.md`,
`f2/discussion.json`). The header check and the measured error are closed, and nothing closed earlier is reopened.
Verdict: **REQUIRED CHANGES**, both about the log lines:

| Open point | Done (`f2/changes.diff`) |
|---|---|
| `logging.disable(logging.CRITICAL)` lets a record of a custom level above CRITICAL through | `quiet` disables up to `sys.maxsize` |
| No test of such a level, none of the restored threshold after an exception | both tested, the threshold for three values found before; the new tests fail on the code of `70776ff` |

Also taken: the comparison with a positive added error (N1), the measured error tested before it is combined (N2), an
empty fresh TAP answer (N4). N3 asks for nothing. httpx and httpcore log at DEBUG and INFO, so no known log line passed the
earlier version.

314 tests pass; the development run repeated from the cache gives the same summary, 0 archive calls. The three runs cost
8.21 USD together. The changes after F2 have no assent yet.

## Follow-up F3, at `826d9992a7c121a7e92be8cfcfdb071ca82583f2`

A fourth run of at most 2 USD, approved by the owner on 23 December 2026, for the changes after F2 alone (`brief-f3.md`).
Task `bmxzvihek3ae5ef79`, run `rmxzvittsdd340180`, 158k tokens, 0.74 USD; version 6, accepted by the table (`f3/result.md`,
`f3/discussion.json`). Verdict: **ASSENT** for `826d9992a7c1`: the preregistration may be signed and the sealed run
started once per method.

Non-blocking: two finite errors near the largest double would now be kept with an infinite sum (NB1; the review advises a
later change, not before the freeze; Gaia's errors are many orders of magnitude smaller); process-wide silence is right as
it is (NB2); nothing to do for NB3. The code stays as assented. The four runs cost 8.95 USD together.
