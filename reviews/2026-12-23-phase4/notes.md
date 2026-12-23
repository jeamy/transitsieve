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
