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

**2026-12-18 10:05:20 CET** · objection #o5ff5cf63 by M2 (openai/gpt-6.2-sol) on section "Ranking" · round 1 · state: **open**

Quoted from the section:

> same light curve, four sibling signals

Defect:

> The HHGPX sibling count in the open-decisions table has no local citation

Fix asked for:

> Cite the HHGPX dossiers in that row and distinguish signals in the same light curve from signals proven to share a host

**2026-12-18 10:05:20 CET** · objection #o818ec9ec by M2 (openai/gpt-6.2-sol) on section "Ranking" · round 1 · state: **open**

Quoted from the section:

> `5.5 σ` for DDVRM-1, `4.3 σ` for GKHSL-1, `4.2 σ` for PFJFX-1

Defect:

> The tier summary lists three centroid warnings but leaves their order unexplained

Fix asked for:

> Compare DDVRM-1, GKHSL-1 and PFJFX-1 directly using their cited dossier and sheet evidence, and state what would reverse the closest ordering

**2026-12-18 10:05:20 CET** · objection #ofa9759e4 by M2 (openai/gpt-6.2-sol) on section "Ranking" · round 1 · state: **open**

Quoted from the section:

> The centroid shift is below 3 σ or is `n/a`.

Defect:

> The tier summary blurs the distinction between dossier measurements and editorial thresholds

Fix asked for:

> Label thresholds explicitly as ranking conventions or replace them with qualitative tier descriptions

**2026-12-18 10:05:20 CET** · objection #oed80bc41 by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 1 · state: **open**

Quoted from the section:

> A persistent, repeatable depth difference between alternating transits at `82.015 d`.

Defect:

> The PLNTK-1 and BJJPC-1 entries give calculated binary periods as numerical values

Fix asked for:

> Say “at twice the fitted period” without printing the calculated values

**2026-12-18 10:05:20 CET** · objection #o7d40941d by M2 (openai/gpt-6.2-sol) on section "Next observations" · round 1 · state: **open**

Quoted from the section:

> A resolved companion star whose eclipses produce the `32.2 σ` centroid offset.

Defect:

> Static imaging cannot show which source dims, even when it resolves a plausible contaminant

Fix asked for:

> For blend-dominated cases, prioritize spatially resolved in- and out-of-event photometry or difference imaging, and contrast a dip localized to the target with one localized to a neighbor

## Ballots

**2026-12-18 10:05:19 CET** · ballot by M3 (google/gemini-4-neon) · round 1 · version 4 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | What this ranking leaves out |
| 2 | Every statement that rests on a source names that source. | yes | yes | Every measurement below comes from `reference/band.md` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | no | Open decisions |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 WTVNT-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | `WTVNT-1.jpg` shows a symmetric dip with a broad bottom |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | `reference/WTVNT-1.md` gives `484 ± 12 ppm` over `2.40 h` |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | It identifies no host star. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Each entry below gives one priority observation in the ranking order |

**2026-12-18 10:05:20 CET** · ballot by M2 (openai/gpt-6.2-sol) · round 1 · version 4 · vote **reject** · counts: no

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | It uses no data beyond the dossiers and the sheets. |
| 2 | Every statement that rests on a source names that source. | no | no | The Ranking section does not name a source for its claim about the HHGPX sibling count. |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Separate ranks, but one shared imaging and centroid check before follow-up of either. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | yes | 11 WTVNT-1 12 RCRWN-1 13 DHHCL-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | no | no | The shared tier rules do not explain why DDVRM-1 ranks above GKHSL-1 and PFJFX-1 despite having the strongest centroid warning of the three. The entries describe their profiles but do not weigh those profiles against the centroid evidence to justify that order. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | no | no | The PLNTK-1 and BJJPC-1 follow-ups use derived doubled periods rather than quoting the fitted periods as shown in the dossiers. The tier rules also present numerical thresholds in a paragraph that says every measurement there comes from the dossiers. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | It identifies no host star. |
| 8 | Each signal has the next observation that would decide between the explanations. | no | no | Several blend follow-ups propose static imaging but claim outcomes that require observing the dip itself. Finding a plausible neighbor does not show that it eclipses, and a nondetection cannot by itself establish an on-target origin. |

**2026-12-18 10:05:27 CET** · ballot by M1 (anthropic/claude-opus-5-5) · round 1 · version 4 · vote **approve** · counts: yes

| # | Criterion | Met | Backed by a source | The model's reason |
|---|---|---|---|---|
| 1 | The document answers the brief and names what it leaves out. | yes | yes | It does not assess the sibling signals named in the dossiers, such as HHGPX-1, DHHCL-2 and KNLPJ-2. |
| 2 | Every statement that rests on a source names that source. | yes | yes | `reference/RCRWN-1.md` gives `1,140 ± 42 ppm` over `6.40 h` |
| 3 | Open decisions are listed with a recommendation each, not hidden in the text. | yes | yes | Neutral but lowers confidence. Keep RCRWN-1 in Tier A on its clean odd–even and secondary values. |
| 4 | The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band. | yes | no | 11 WTVNT-1" … "30 LMRGF-1 |
| 5 | Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations. | yes | yes | The parity agreement and lack of a secondary at the tested phase weaken a binary interpretation. |
| 6 | Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit. | yes | yes | `reference/BJJPC-1.md` gives `1,481 ± 41 ppm` over `3.20 h`. |
| 7 | The document names no star, catalogue, survey or mission and guesses none. | yes | yes | It identifies no host star. |
| 8 | Each signal has the next observation that would decide between the explanations. | yes | yes | Favors the alternative (eclipsing binary at twice the period): A repeatable alternating depth difference between odd and even transits at `85.758 d`. |
