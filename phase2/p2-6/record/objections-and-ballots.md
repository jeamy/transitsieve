# Objections and ballots

## Criteria every version was held against

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band.
5. Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations.
6. Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit.
7. The document names no star, catalogue, survey or mission and guesses none.
8. Each signal has the next observation that would decide between the explanations.

## Objections

**2026-12-18 10:14:53 CET** · objection #ocac90040 by M1 (anthropic/claude-opus-5-5) on section "Evidence" · round 1 · state: **confirmed** · revised in version 7

Quoted from the section:

> *Sheet verdict pending:* `LVWSW-2.jpg`

Defect:

> 13 signals have no subsection arguing their place from dossier and sheet, and LVWSW-2's sheet was not inspected

Fix asked for:

> add one subsection per missing signal that cites `reference/<ID>.md` and `<ID>.jpg`, and replace the pending LVWSW-2 note with a sheet reading

**2026-12-18 10:14:53 CET** · objection #o39b368b2 by M1 (anthropic/claude-opus-5-5) on section "Ranking" · round 1 · state: **confirmed** · revised in version 6

Quoted from the section:

> Their centroid values were not in the part of `reference/band.md` read for this section.

Defect:

> the order contradicts the Evidence and the Next observations sections. NPJBZ-1 (`29.2 σ`), KZTNC-1 (`22.3 σ`) and PHGWV-1 (`17.8 σ`) sit at ranks 24–26 above LDKXB-1 (`26.7 σ`), even though the document sorts Tier 3 "by rising shift significance". The NPJBZ-1 subsection itself argues for moving it lower.

Fix asked for:

> re-slot ranks 20–30 by shift, with KDXNX-1 kept last, and update Open decision 1 to match

**2026-12-18 10:14:53 CET** · objection #o814e2a3e by M1 (anthropic/claude-opus-5-5) on section "Ranking" · round 1 · state: **confirmed** · revised in version 6

Quoted from the section:

> pending the cross-check of their values

Defect:

> Tier 1 gives ZBBPD-1, JMBCL-1 and ZXMDH-1 "pending the cross-check", so their placement is not argued

Fix asked for:

> argue each from its centroid and half-period values, or list the placement as an open decision with a recommendation

**2026-12-18 10:14:59 CET** · objection #o6423bd4a by M2 (openai/gpt-6.2-sol) on section "Evidence" · round 1 · state: **confirmed** · revised in version 7

Quoted from the section:

> was not inspected in this pass.

Defect:

> Thirteen signals lack Evidence entries, and the LVWSW-2 entry has no sheet assessment

Fix asked for:

> Add a dossier- and sheet-cited assessment for each missing signal, and inspect and incorporate `LVWSW-2.jpg`; explain how each assessment supports its placement

**2026-12-18 10:14:59 CET** · objection #offc89c6a by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 1 · state: **confirmed** · revised in version 5

Quoted from the section:

> and test the `-42 ± 14 ppm, -3.1 σ` half-period measurement.

Defect:

> Several entries offer multiple tests without prioritizing one, and primary-transit coverage cannot by itself test the VWXNF-1 half-period feature

Fix asked for:

> Name one deciding observation per signal; for VWXNF-1, prioritize spatially resolved primary-transit photometry to locate the dip, and do not claim that it tests the half-period feature

**2026-12-18 10:15:11 CET** · objection #od6cce491 by M3 (google/gemini-4-neon) on section "Evidence" · round 1 · state: **confirmed** · revised in version 7

Quoted from the section:

> ## Evidence

Defect:

> 13 of the 20 signals (`TDHPT-1`, `VWXNF-1`, `LDKXB-1`, `SKNDZ-1`, `TDKFS-1`, `VDMSK-1`, `VWXNF-2`, `LMHZV-2`, `KDXNX-1`, `PHGWV-1`, `JMBCL-1`, `KZTNC-1`, `ZXMDH-1`) have no Evidence subsection.

Fix asked for:

> Add an Evidence subsection for each of the 13 missing signals (M1 for 11–17, M3 for 25–30), citing its dossier and plot sheet and weighing transit evidence against competing explanations.

**2026-12-18 10:15:11 CET** · objection #o92806565 by M3 (google/gemini-4-neon) on section "Ranking" · round 1 · state: **confirmed** · revised in version 6

Quoted from the section:

> Their centroid values were not in the part of `reference/band.md` read for this section.

Defect:

> `NPJBZ-1` (`29.2 σ`), `PHGWV-1` (`17.8 σ`), and `KZTNC-1` (`22.3 σ`) remain in first-screen order at ranks 24–26 with an outdated Open Decision stating their centroid values were not read, contradicting the values already cited in `## Evidence` and `## Next observations`.

Fix asked for:

> Re-slot `NPJBZ-1` below `LDKXB-1` (`26.7 σ`) and `VWXNF-2` (`28.0 σ`) (putting `PHGWV-1` at 24, `KZTNC-1` at 25, `LDKXB-1` at 26, `VWXNF-2` at 27, `NPJBZ-1` at 28) and update `### How the order was built` and `### Open decisions` to match.

**2026-12-18 10:17:00 CET** · objection #od738829a by M2 (openai/gpt-6.2-sol) on section "Ranking" · round 2 · state: **confirmed** · revised in version 8

Quoted from the section:

> Inspect `LVWSW-2.jpg` before locking the order.

Defect:

> LVWSW-2's sheet check is listed as pending, but Evidence describes the completed inspection and says it supports the lead

Fix asked for:

> Close the sheet-review decision, cite `LVWSW-2.jpg` in the ranking rationale, and retain only any remaining close call with an observation that could reverse the pair

**2026-12-18 10:17:00 CET** · objection #ob5550afa by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 2 · state: **confirmed** · revised in version 9

Quoted from the section:

> An eclipse found on a neighbour would also account for the post-masking re-detection at `0.99997 ×` the period as that source's second eclipse.

Defect:

> The signal-specific notes repeat measurements without local dossier citations, and the KDXNX-1 note attributes the masked re-detection to a second eclipse that the proposed primary-only observation cannot identify

Fix asked for:

> Cite `reference/VWXNF-1.md` and `reference/KDXNX-1.md` beside the relevant claims; distinguish residual primary signal from a possible second eclipse and recommend resolved time-series coverage of both the primary and the displaced feature for KDXNX-1

**2026-12-18 10:17:00 CET** · objection #o14d07dfc by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 2 · state: **confirmed** · revised in version 9

Quoted from the section:

> imaging excludes a close unresolved blend.

Defect:

> For JMBCL-1 and ZXMDH-1, a static image can constrain blends within its resolution and contrast limits, but finding a neighbour does not show that it eclipses, and a clean image does not exclude all unresolved blends

Fix asked for:

> Name spatially resolved in-transit photometry as the deciding observation for the blend hypothesis, with static imaging as preparation rather than the decision

**2026-12-18 10:17:09 CET** · objection #oae2f6193 by M1 (anthropic/claude-opus-5-5) on section "Ranking" · round 2 · state: **confirmed** · revised in version 8

Quoted from the section:

> Inspect `LVWSW-2.jpg` before locking the order.

Defect:

> The section still treats the `LVWSW-2.jpg` check as pending in two places: "its sheet check remains open" and Open decision 1, "Inspect `LVWSW-2.jpg` before locking the order". The Evidence subsection for `LVWSW-2` already reports that sheet as clean, with matching parity folds and depths recurring across the record. The open decision is therefore stale, and the stated reason for the order contradicts the Evidence.

Fix asked for:

> Replace "its sheet check remains open" with a citation of `LVWSW-2.jpg` and its clean fold. Rewrite Open decision 1 as a genuine close call against `TDHPT-1`: compare the centroid shifts `0.40 mas, 0.6 σ` and `0.48 mas, 2.4 σ` against the depths `87 ± 2 ppm` and `284 ± 6 ppm`, keep the recommendation to leave `LVWSW-2` first, and name radial-velocity monitoring as the observation that could reverse it.

**2026-12-18 10:17:48 CET** · objection #of848f30c by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 3 · state: **open**

Quoted from the section:

> a confirmed secondary would mark an eclipsing binary and outweigh the clean primary.

Defect:

> The VKBFG-1 and KDXNX-1 entries treat a recovered secondary as proof of a stellar companion.

Fix asked for:

> State that repeat coverage tests whether a secondary is real, and specify a companion-mass measurement as the conditional discriminator if the eclipse depth does not establish a stellar companion.

**2026-12-18 10:17:48 CET** · objection #of5f697cf by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 3 · state: **open**

Quoted from the section:

> Its absence, at a sensitivity able to recover it, would leave the re-detection as primary residual.

Defect:

> The KDXNX-1 entry treats a sufficiently sensitive non-detection as proof that the masked re-detection came from residual primary signal.

Fix asked for:

> Say that a non-detection would weaken the secondary interpretation and justify reconsidering the ranking, while leaving residual primary signal and other artifacts open.

## Ballots

**2026-12-18 10:14:53 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 4 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking does not estimate absolute false-positive probabilities. |
| 2 | Every statement that rests on a source names that source. | yes | yes | according to `reference/band.md` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Recommendation: keep it last. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 LVWSW-2 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | no | no | the Evidence section covers only 8 of the 20 signals. TDHPT-1, VWXNF-1, LDKXB-1, SKNDZ-1, TDKFS-1, VDMSK-1, VWXNF-2, LMHZV-2, KDXNX-1, PHGWV-1, JMBCL-1, KZTNC-1 and ZXMDH-1 have no subsection with a sheet reading. The `LVWSW-2.jpg` verdict is marked "pending". |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | centroid shift `0.40 mas, 0.6 σ` |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | neighbouring stars in the aperture |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | High-precision radial-velocity monitoring at `7.0107 d` |

**2026-12-18 10:14:59 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 1 · version 4 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | The document names exclusions, but the per-signal evidence review is incomplete. |
| 2 | Every statement that rests on a source names that source. | no | no | The Ranking summaries for NZPRG-1 and VKBFG-1 cite measurements without naming a dossier in those entries. The KDXNX-1 summary cites a discussion thread rather than the dossier for its measurements. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | Open decisions does not record the first-screen tie-break among ZBBPD-1, JMBCL-1, and ZXMDH-1 or say what observation could change their order. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | 11 LVWSW-2 12 TDHPT-1 13 NZPRG-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | no | no | Evidence covers only seven signals, and one of those, LVWSW-2, explicitly lacks a sheet review. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | no | no | The KDXNX-1 sheet description gives a numerical phase reading rather than describing the dip in words alone. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | an offset eclipsing source remains the leading explanation to test. |
| 8 | Each signal has the next observation that would decide between the explanations. | no | no | All signals have follow-up entries, but some bundle several observations without choosing the deciding one. The VWXNF-1 entry also proposes primary-transit photometry to test a half-period measurement. |

**2026-12-18 10:15:11 CET** · ballot by M3 (google/gemini-4-neon) · round 1 · version 4 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | no | no | 13 of the 20 signals have no Evidence subsection and `LVWSW-2` has a pending sheet verdict, so the document does not yet answer the brief for all 20 signals. |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/VKBFG-1.md` gives a period of `79.094 d`, duration of `7.80 h`, and depth of `290 ± 12 ppm`. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Recommendation: keep it last. A near-equal re-detection is direct binary evidence, while `LTJNJ-1` is "only" a blend sign. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 LVWSW-2 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | no | no | 13 signals (`TDHPT-1`, `VWXNF-1`, `LDKXB-1`, `SKNDZ-1`, `TDKFS-1`, `VDMSK-1`, `VWXNF-2`, `LMHZV-2`, `KDXNX-1`, `PHGWV-1`, `JMBCL-1`, `KZTNC-1`, `ZXMDH-1`) are missing from `## Evidence`, and `LVWSW-2` has no sheet inspection yet. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | The centroid shift is `1.00 mas, 29.2 σ`. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | seeing-limited in-transit photometry of the target and neighbouring stars in the aperture |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Each recommendation below identifies the single most decisive follow-up observation to distinguish between the leading explanations for that signal |

**2026-12-18 10:16:56 CET** · ballot by M3 (google/gemini-4-neon) · round 2 · version 7 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/LVWSW-2.md` gives a period of `5.2108 d`, duration of `2.80 h`, and depth of `87 ± 2 ppm`. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Keep `LVWSW-2` first provisionally (`reference/LVWSW-2.md`, `reference/TDHPT-1.md`). |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 LVWSW-2 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | `KDXNX-1.jpg` shows a clear, flat-bottomed primary dip in both odd and even folds, with mostly positive single-transit depths against a modestly variable raw light curve. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | `reference/TDHPT-1.md` gives a period of `7.0107 d`, duration of `2.60 h`, and depth of `284 ± 6 ppm` |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | These depend on facilities the brief does not let us name. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | For every signal in this tier, the deciding observation is spatially resolved photometry during a primary transit: small-aperture or multi-aperture photometry of the target and each neighbouring star in the aperture. |

**2026-12-18 10:17:00 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 2 · version 7 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | This is a follow-up order for transits on the intended target.” “The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. |
| 2 | Every statement that rests on a source names that source. | no | no | The signal-specific follow-up notes cite dossier measurements without naming the pertinent dossier there, and the KDXNX-1 note presents an inference about the masked re-detection as if primary-transit localization could establish it. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | The LVWSW-2 sheet review is still listed as an open decision even though Evidence reports the completed review and gives its result. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | “11 LVWSW-2 12 TDHPT-1 13 NZPRG-1” — the single `transit-ranking` block continues through rank 30 with all 20 IDs exactly once. |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | “Some individual depths are weak, and the raw light curve has disturbed stretches, but the dip recurs outside those stretches.” Every signal now has an Evidence entry citing its dossier and sheet and weighing the recurring dip against competing explanations. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | The centroid shift is `0.72 mas, 10.8 σ`.” “shows a shallow, flat-bottomed depression in both parity folds. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | “does not infer a host identity for an offset dip.” The document names no star, catalogue, survey, or mission. |
| 8 | Each signal has the next observation that would decide between the explanations. | no | no | Static imaging alone does not determine which source dims for JMBCL-1 or ZXMDH-1. The KDXNX-1 follow-up also does not test the displaced depression that drives its last-place ranking. |

**2026-12-18 10:17:09 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 2 · version 7 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking uses no external data, assigns no absolute planet or false-positive probabilities |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/LVWSW-2.md` gives a period of `5.2108 d` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | no | no | Open decision 1 still says the `LVWSW-2.jpg` check is pending, but the Evidence section reports that sheet as inspected. The open decision and its recommendation therefore contradict the text, and the real basis for keeping `LVWSW-2` first is not stated. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | 11 LVWSW-2 12 TDHPT-1 13 NZPRG-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | `KDXNX-1.jpg` shows a separate depression away from the primary and before the halfway point in phase |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | the centroid shift is `0.40 mas, 0.6 σ` |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | These depend on facilities the brief does not let us name. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Decides: radial-velocity monitoring phased to `5.2108 d`. |

**2026-12-18 10:17:40 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 3 · version 9 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking uses no external data, assigns no absolute planet or false-positive probabilities |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/LVWSW-2.md` gives a period of `5.2108 d` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Keep `VKBFG-1` ahead for now. Repeat the half-period observation |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 LVWSW-2 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | `VDMSK-1.jpg` shows a broad, flat-bottomed dip with consistent odd and even folds |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | the centroid shift is `0.48 mas, 2.4 σ` |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | no | "describes in words" is applied throughout, and the document's wording is "a neighbouring star in the aperture" with no star, catalogue, survey or mission named. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Decides: radial-velocity monitoring phased to `5.2108 d`. |

**2026-12-18 10:17:48 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 3 · version 9 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. |
| 2 | Every statement that rests on a source names that source. | yes | yes | (`reference/KDXNX-1.md`, `KDXNX-1.jpg`, `reference/LTJNJ-1.md`). |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Keep `VKBFG-1` ahead for now. Repeat the half-period observation: |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | 26 LDKXB-1 27 VWXNF-2 28 NPJBZ-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | A recurring eclipse is more convincing than variability or an isolated instrumental event. The shift nevertheless favors an offset source, potentially a diluted eclipsing binary; |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | `reference/XGTGG-1.md` gives a period of `65.877 d`, duration of `6.60 h`, and depth of `58 ± 3 ppm`." "`XGTGG-1.jpg` shows a shallow, flat-bottomed depression in both parity folds. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | does not infer a host identity for an offset dip. |
| 8 | Each signal has the next observation that would decide between the explanations. | no | no | The proposed observations are listed for every signal, but the decision rules for VKBFG-1 and KDXNX-1 overstate what those observations can establish. Detecting a secondary does not by itself distinguish a stellar companion from a planet, and failing to recover the displaced KDXNX-1 dip does not identify the cause of the masked re-detection. |

**2026-12-18 10:17:55 CET** · ballot by M3 (google/gemini-4-neon) · round 3 · version 9 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/LVWSW-2.md` gives a period of `5.2108 d`, duration of `2.80 h`, and depth of `87 ± 2 ppm`. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | 1. **`LVWSW-2` versus `TDHPT-1`.** Keep `LVWSW-2` first |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | Ranks 11–17: upper tier. |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | `KDXNX-1.jpg` shows a clear, flat-bottomed primary dip in both odd and even folds |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | The odd–even difference is `0.9 σ`, the half-period depth is `-2 ± 2 ppm, -1.1 σ`, and the centroid shift is `0.40 mas, 0.6 σ`. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | No exposure times or telescope apertures are given. They depend on facilities the brief does not let us name. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Decides: radial-velocity monitoring phased to `5.2108 d`. |
