# Phase 3: deviations from the signed preregistration

The preregistration `preregistrations/phase3/2026-12-20.md` (signed in `1dc3223`, SHA-256 `4ff8d3bc…3234d59`, the
record `Preregistration phase3`) does not change. What the run had to do otherwise is recorded here, each before any
result it could touch, with the owner's word.

## Deviation 1: the injection configuration of the evaluation field (21 December 2026)

**What the preregistration says.** "Injections: `config/tess-inject.toml` (SHA-256 `05b1dee0…f813`) as on the
development field, a secret seed of the evaluation field's own, on the searched sectors." And under "The withheld
sector": "A star of three sectors is searched on two … Eligibility is computed on the sectors searched."

**What happened.** `transitsieve inject --sample tess/eval --split sealed` stopped at its first host: "2 sectors, the
configuration needs 3". `config/tess-inject.toml` has `min_sectors = 3` (plan section 5: hosts with at least three
sectors), and `controls/tess_inject.py` (`cmd_inject`) counts the sectors of a host's *fetched* files. The evaluation
field fetches a star's sectors without the withheld last one, so a three-sector star has two. Of the field's 584
injection hosts (the reserve included; public `Sample` record), 197 have two searched sectors, 109 three, 50 four and
228 five. The code review did not find the conflict.

**State when it was found.** The field was drawn and fetched; nothing was injected, analysed or evaluated, and no
label was read. The only write was the sealed `InjectionSeed tess/eval` (the secret seed, write-once), which stays.

**Decision (owner, 21 December 2026).** The evaluation field's injections use `config/tess-inject-eval.toml`
(SHA-256 `a4f86a96cfdbbe662a9cc8fc0bbc9938abfc058cf243f3232625600b2d6271ea`): `config/tess-inject.toml` with
`min_sectors = 2` and a header comment, nothing else. Plan section 5's three sectors hold for the field's draw
(`config/sample-tess-eval.toml`, `min_sectors = 3`), and the preregistration's own statements (searched on two,
eligibility on the sectors searched, the injection span without the withheld sector) are what the run now does. No
code changes, so the code review's assent for `70f311a6005f` and the `ReviewAssent` records stand.

**Alternatives not taken.** Counting the withheld sector in `tess_inject.py` (a code change: a further review and new
assents); leaving the 197 hosts without an injection (about a third of the injections lost, a field unlike the one
preregistered).

**Effect on the report.** Recovery is reported, as preregistered, on the sectors searched; the report states the
injections by number of searched sectors beside it.
