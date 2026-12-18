# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 10:37:43 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (anthropic/claude-opus-5-5))

Holds exactly one fenced `transit-ranking` block that lists all 20 signals of batch `p2-7` once, with contiguous ranks 11 to 30, the most likely real planetary transit first. Under it go the open decisions, each with a recommendation: the final placement of close-tie pairs and the handling of the re

### Evidence (rev. 1, M1 (anthropic/claude-opus-5-5))

One entry per signal, written to the shared template: transit evidence, competing explanations, verdict, and sources. The transit evidence covers shape, depth, duration, odd and even transits, a secondary eclipse and single transits. The competing explanations are an eclipsing binary, a blend with a

### Next observations (rev. 1, M1 (anthropic/claude-opus-5-5))

One decisive observation per signal, chosen to separate its leading planetary reading from its strongest competing explanation, and citing `reference/<signal>.md` for any measurement it uses. For the `ZWSCH` signals, the entry states one shared test for multi-planet plausibility against a common sys

## Version 2

2026-12-18 10:38:25 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking

### Ranking (rev. 2, M1 (anthropic/claude-opus-5-5))

```transit-ranking
11 TCLFT-1
12 LBHVG-2
13 ZWSCH-4
14 MJZLF-1
15 ZWSCH-2
16 XBRMB-1
17 VVWMR-1
18 SZZFT-1
19 VNLXN-1
20 ZWSCH-3
21 ZGDZD-1
22 ZBZLC-1
23 NPCVT-1
24 FKTWD-1
25 NTMFC-1
26 FWMCX-1
27 FKXSK-1
28 VJKBG-1
29 DWZZR-1
30 CNBFV-1
```

This order is a draft built from the dossiers in `reference/band.md`. No plot sheet (`<signal>.jpg`) has been checked against it yet. Under the table's agreements it stays provisional until all 20 sheets have been inspected. Each move it makes away from the first screen's order is argued in [Evidence](#evidence).

### Rubric applied

The table agreed to set a rubric before drafting. This draft uses the one below, highest penalty first.

1. **Strongest penalty: a secondary eclipse or an odd/even depth difference at 3 σ or more.** These point to an eclipsing binary.
   - `CNBFV-1`: odd minus even 11.9 σ (`reference/CNBFV-1.md`).
   - `DWZZR-1`: odd minus even 3.3 σ, and depth half a period later 3.9 σ (`reference/DWZZR-1.md`).
   - `VJKBG-1`: depth half a period later 4.1 σ (`reference/VJKBG-1.md`).
2. **Next penalty: heavy aperture contamination or poor single-transit consistency.** These point to a blend or to systematics.
   - `FKTWD-1`: share of the aperture's flux from the target 0.433, and 14 single transits off the mean depth by over 3 σ (`reference/FKTWD-1.md`).
   - `VJKBG-1`: 13 single transits off the mean depth by over 3 σ (`reference/VJKBG-1.md`).
3. **Graded penalty: centroid-shift significance.** Many signals in this batch exceed 5 σ, so a shift beyond 5 σ lowers a signal within its tier rather than eliminating it. The highest shifts are:
   - `FWMCX-1`: 34.5 σ (`reference/FWMCX-1.md`).
   - `ZGDZD-1`: 18.0 σ (`reference/ZGDZD-1.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
4. **Missing coverage counts as no evidence, not as clean.** The centroid shift reads "n/a" for two signals:
   - `XBRMB-1`: 1.1 mas, n/a (`reference/XBRMB-1.md`).
   - `ZBZLC-1`: 3.6 mas, n/a (`reference/ZBZLC-1.md`).

   Neither is credited with a clean centroid test.
5. **Weak detections sit below clean ones of similar morphology.**
   - `NTMFC-1`: signal-to-noise of the depth 8.0, detection strength 15.1 (`reference/NTMFC-1.md`).
   - `FWMCX-1`: detection strength 10.8 (`reference/FWMCX-1.md`).

**Top place.** `TCLFT-1` leads the draft. It has a centroid shift of 0.7 σ, odd minus even of 1.1 σ and 172 transits with data (`reference/TCLFT-1.md`). This is the fewest supported competing explanations in the band.

### Open decisions

1. **Sheet confirmation of every placement.** The draft rests on dossiers only, and no sheet has been viewed for it.
   - *Recommendation:* each reviewer checks the sheets of their split against this order before it is locked. Any signal whose sheet shows one of the following moves by at most one tier, and the move is logged in [Evidence](#evidence):
     - a V-shaped dip,
     - out-of-transit variability comparable to the dip,
     - scatter among single transits.
2. **`ZWSCH` family (ranks 13, 15, 20).** All three come from one light curve. They share a share of the target's flux in the aperture of 0.713 (`reference/ZWSCH-2.md`, `reference/ZWSCH-3.md`, `reference/ZWSCH-4.md`). Their centroid shifts differ: 2.8 σ, 5.4 σ and 17.9 σ.
   - *Recommendation:* keep them apart, as this draft does, unless the sheets show a common systematic. If they do, move all three together to the level of `ZWSCH-3`.
3. **`ZGDZD-1` (21).** The search found the same period again after masking (SDE 43.1) (`reference/ZGDZD-1.md`).
   - *Recommendation:* keep it at 21 unless its sheet shows that the second event differs in depth from the first. Such a difference would point to an eclipsing binary at twice the period, and the signal would drop below `FKTWD-1`.
4. **`SZZFT-1` (18).** The duration is 17.6 h, and the centroid shift is 5.3 mas at 0.0 σ (`reference/SZZFT-1.md`).
   - *Recommendation:* hold it at 18 only if the sheet shows a flat-bottomed dip rather than a slow trend. Otherwise move it below `ZBZLC-1`.
5. **Close tie `XBRMB-1` / `VVWMR-1` (16/17).**
   - `XBRMB-1`: the centroid test is n/a, and periodic variability at 0.539 d was removed before the search (`reference/XBRMB-1.md`).
   - `VVWMR-1`: the signal-to-noise of the depth is only 8.9 (`reference/VVWMR-1.md`).
   - *Recommendation:* keep `XBRMB-1` ahead if its sheet shows a clean dip after the variability was removed. Swap them if residual variability is visible.
6. **Close tie `NPCVT-1` / `FKTWD-1` (23/24).**
   - `NPCVT-1`: odd minus even 2.8 σ, centroid shift 10.6 σ (`reference/NPCVT-1.md`).
   - `FKTWD-1`: dilution and single-transit scatter, as listed under the rubric.
   - *Recommendation:* break the tie by morphology on the two sheets, favoring the more repeatable dip, as the table agreed.

### Left out

This section does not do the following:
- It uses no evidence beyond the dossiers and the sheets.
- It treats no first-screen rank as evidence.
- It claims no signal is confirmed.

## Version 3

2026-12-18 10:39:01 CET · M2 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 2, M2 (openai/gpt-6.2-sol))

### TCLFT-1

- **Transit evidence:** The dossier gives a depth of 53 ± 3 ppm and a duration of 3.20 h. The sheet shows a shallow, flat-bottomed dip reproduced in both parity folds, with a mostly level folded baseline. The odd/even difference is 1.1 σ and the half-period test gives 4 ± 3 ppm, 1.6 σ: neither resolves a discrepancy or secondary. Individual depths are noisy, but their median is 49 ppm and the sheet shows few conspicuous outliers.
- **Competing explanations:** The centroid test is consistent with no shift at 0.7 σ. That does not exclude an unresolved blend, and the half-period test cannot rule out a fainter or differently phased eclipse. Raw baseline excursions make detrending worth checking, but the sheet does not show comparable structure flanking the folded dip.
- **Verdict:** Keep at the head of the draft. The shallow depth makes individual events hard to verify, but the repeatable shape and lack of a positive binary or blend diagnostic outweigh that limitation.
- **Sources:** `reference/TCLFT-1.md`; `TCLFT-1.jpg`.

### MJZLF-1

- **Transit evidence:** The depth is 253 ± 16 ppm and the duration is 5.20 h. The sheet shows a box-like dip with a nearly level floor; both parity folds reproduce it. The odd/even difference is 0.7 σ, and the half-period measurement of 11 ± 16 ppm, 0.7 σ does not resolve a secondary. The single-event median is 230 ppm; the sheet shows scatter and a conspicuously deep event, but most events are compatible with a common depth given their errors.
- **Competing explanations:** A centroid shift of 0.76 mas, 5.5 σ keeps a blend in contention despite the dossier's aperture-flux estimate. The raw series has substantial baseline structure, leaving variability or detrending residuals as alternatives, although the folded baseline is much flatter. There is no positive odd/even or half-period evidence for a binary.
- **Verdict:** Keep in the upper group, below TCLFT-1: the repeatable shape is persuasive, but the source of the dimming is less secure.
- **Sources:** `reference/MJZLF-1.md`; `MJZLF-1.jpg`.

### VNLXN-1

- **Transit evidence:** The sheet shows a compact, flat-bottomed dip in the combined fold and in both parity folds. Individual depths are much less convincing than the stack: several are compatible with no dimming, but the detections are not visibly confined to a single part of the series. The half-period panel has no clearly resolved counterpart.
- **Competing explanations:** Raw baseline excursions leave room for stellar variability or detrending residuals, but the folded dip is more localized than the surrounding baseline structure. The parity folds do not visibly favor alternating binary eclipses. The light-curve shape alone does not localize the dimming or rule out a blend.
- **Verdict:** The sheet supports a middle-group placement rather than promotion on morphology alone. Before locking its position, check the dossier depth, duration, and diagnostic sensitivity against the neighboring candidates.
- **Sources:** `VNLXN-1.jpg` inspected; `reference/VNLXN-1.md` pending verification.

### ZGDZD-1

- **Transit evidence:** The sheet shows a broad-bottomed depression deeper at its center than the fitted box. Both parity stacks show a dip, without a pronounced alternation, and the half-period panel has no obvious counterpart. The individual events are less uniform: an early run of shallow or nearly absent dips contrasts with deeper events elsewhere in the series.
- **Competing explanations:** The dossier reports a centroid-shift significance of 18.0 σ, making an off-target source a serious alternative. The grouped changes in single-event depth also warrant a check for baseline variability or time-dependent systematics. Neither the parity panels nor the half-period panel establishes an eclipsing binary. Recovery of the same period after masking is not independent confirmation.
- **Verdict:** Keep below candidates with steadier individual events and more credible source localization. For second review, check whether the shallow run tracks observing conditions before interpreting it as astrophysical depth variation.
- **Sources:** `reference/ZGDZD-1.md`; `ZGDZD-1.jpg`.

### FWMCX-1

- **Transit evidence:** The sheet shows a broad, roughly flat-bottomed dip in both parity folds and no clear half-period dip. The individual depths range from consistent with no dimming to well below the baseline, with a conspicuously deep event. The stack is visually more persuasive than the event-by-event series.
- **Competing explanations:** The dossier's centroid-shift significance of 34.5 σ strongly favors checking for an off-target eclipse or transit before attributing the dip to the intended source. Large excursions in the raw light curve and structure outside the folded dip also leave variability or instrumental residuals in play. The plotted parity and half-period tests do not supply a comparably direct binary diagnostic.
- **Verdict:** Keep in the lower group despite the box-like stack. For second review, check whether the fold survives without the most disturbed portions of the series; a surviving dip would still need localization.
- **Sources:** `reference/FWMCX-1.md`; `FWMCX-1.jpg`.

### DWZZR-1

- **Transit evidence:** The dossier gives 197 ± 12 ppm over 5.60 h. The sheet shows a fairly flat trough, deeper than the fitted box near its center, with a deeper even fold than odd fold. The parity discrepancy is 3.3 σ, and the half-period test gives 49 ± 13 ppm, 3.9 σ. The single-event median is 151 ppm, and the sheet shows a distinctly deep early event while many later events lie below the fitted depth.
- **Competing explanations:** The parity difference and possible secondary together favor an eclipsing binary. The centroid shift of 2.8 mas, 4.5 σ leaves open a blended binary. The raw baseline is structured, and uneven event depths make variability or detrending residuals worth testing, especially if the parity difference is sensitive to the deep event.
- **Verdict:** Keep near the bottom. For second review, test whether the parity discrepancy survives excluding the conspicuously deep event; do not dismiss the separate half-period feature if the parity result weakens.
- **Sources:** `reference/DWZZR-1.md`; `DWZZR-1.jpg`.

### CNBFV-1

- **Transit evidence:** The fitted depth is 1,004 ± 25 ppm and the duration is 5.20 h. The sheet shows a sloped, asymmetric combined trough rather than a clean flat floor, and the odd trough appears displaced relative to its fitted box. Odd and even depths are 673 ± 37 ppm and 1,267 ± 33 ppm, respectively. The half-period test gives 46 ± 25 ppm, 1.9 σ and does not resolve a secondary there. Single-event depths scatter widely around the 1,125 ppm median.
- **Competing explanations:** The 11.9 σ parity discrepancy favors alternating binary eclipses at twice the reported period. That interpretation is not contradicted by the weak half-period result at the reported period: the alternating eclipses would already be folded together at the primary phase. The centroid shift of 1.1 mas, 13.4 σ makes a blend credible. Baseline fluctuations or a poorly centered box could affect depth estimates, but neither explains away the parity and centroid diagnostics.
- **Verdict:** Keep last in the draft: the dimming itself is convincing, but attribution to a planetary transit is not. For second review, compare the two eclipse shapes in a fold at twice the reported period rather than treating the combined trough as one transit.
- **Sources:** `reference/CNBFV-1.md`; `CNBFV-1.jpg`.

## Version 4

2026-12-18 10:39:40 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 2, M3 (google/gemini-4-neon))

Each entry below gives one decisive follow-up observation to separate a planetary transit from the signal's strongest competing explanation. Entries follow the current draft order in [Ranking](#ranking).

### Shared test for the `ZWSCH` family (`ZWSCH-4`, `ZWSCH-2`, `ZWSCH-3`)

Because `ZWSCH-4`, `ZWSCH-2`, and `ZWSCH-3` come from the same five-signal light curve and share a share of the target's flux in the aperture of `0.713` (`reference/ZWSCH-4.md`, `reference/ZWSCH-2.md`, `reference/ZWSCH-3.md`), one shared test decides between a multi-planet system and a common blended system or systematic: **high-resolution imaging of the aperture paired with in-transit astrometry across all three ephemerides**. If a single unresolved neighbor accounts for the centroid shifts (`2.1 mas` at `2.8 σ`, `1.9 mas` at `5.4 σ`, and `2.6 mas` at `17.9 σ`), the trio points to a blended system or shared systematic; if the target is isolated and the dips remain on target, multi-planet plausibility is strengthened.

### Per-signal decisive observations

- **`TCLFT-1` (rank 11):** **High-resolution imaging** of the aperture to rule out a faint, unresolved background eclipsing binary that could dilute a deep eclipse down to `53 ± 3 ppm` at `7.6600 d` without producing a centroid shift larger than `0.42 mas` (`0.7 σ`) (`reference/TCLFT-1.md`).
- **`LBHVG-2` (rank 12):** **High-resolution imaging** of the aperture to identify any nearby companion capable of explaining the `0.62 mas` (`4.1 σ`) centroid shift and diluting an eclipse to `399 ± 18 ppm` at `5.2542 d` (`reference/LBHVG-2.md`).
- **`ZWSCH-4` (rank 13):** **High-resolution imaging with in-transit astrometry** at the `7.8250 d` ephemeris (part of the shared `ZWSCH` test) to determine whether the `459 ± 30 ppm` dip and `2.1 mas` (`2.8 σ`) centroid shift originate on the target star or on a close companion (`reference/ZWSCH-4.md`, `ZWSCH-4.jpg`).
- **`MJZLF-1` (rank 14):** **High-resolution imaging** to search for an unresolved companion that could produce the `0.76 mas` (`5.5 σ`) centroid shift during the `253 ± 16 ppm` transits at `27.406 d` (`reference/MJZLF-1.md`).
- **`ZWSCH-2` (rank 15):** **High-resolution imaging with in-transit astrometry** at the `20.061 d` ephemeris (part of the shared `ZWSCH` test) to test whether the `1,347 ± 42 ppm` dip and `1.9 mas` (`5.4 σ`) centroid shift come from the target star or a blended neighbor (`reference/ZWSCH-2.md`).
- **`XBRMB-1` (rank 16):** **High-resolution imaging** to rule out a blended neighbor—compensating for the unmeasured (`n/a`) significance of the `1.1 mas` centroid shift—and confirm that the `453 ± 23 ppm` dips at `91.855 d` are on target rather than a blend or residual from the removed `0.539 d` variability (`reference/XBRMB-1.md`).
- **`VVWMR-1` (rank 17):** **Targeted high-precision transit photometry** across a predicted `26.965 d` transit window to confirm that the weak `153 ± 17 ppm` dip (signal-to-noise of the depth `8.9`) repeats with a consistent transit shape rather than arising from noise or instrumental systematics (`reference/VVWMR-1.md`, `VVWMR-1.jpg`).
- **`SZZFT-1` (rank 18):** **Multi-band transit photometry** spanning the full `17.6 h` duration at the `51.138 d` ephemeris to test whether the `149 ± 11 ppm` dip is achromatic with sharp ingress and egress (planetary) or chromatic and irregular (stellar variability or detrending artifact, as suggested by the broad, asymmetric dip in `SZZFT-1.jpg`) (`reference/SZZFT-1.md`, `SZZFT-1.jpg`).
- **`VNLXN-1` (rank 19):** **High-resolution imaging** of the aperture to identify any nearby companion responsible for the `0.63 mas` (`10.2 σ`) centroid shift during the `174 ± 15 ppm` dips at `26.942 d` (`reference/VNLXN-1.md`).
- **`ZWSCH-3` (rank 20):** **High-resolution imaging with in-transit astrometry** at the `46.184 d` ephemeris (part of the shared `ZWSCH` test) to test whether the strong `2.6 mas` (`17.9 σ`) centroid shift and `1,183 ± 52 ppm` dip arise from an off-target eclipsing binary rather than the target star (`reference/ZWSCH-3.md`).
- **`ZGDZD-1` (rank 21):** **High-resolution imaging** of the aperture to locate the off-target source driving the `2.3 mas` (`18.0 σ`) centroid shift and test whether the `568 ± 39 ppm` signal at `39.580 d` and its masked re-detection at the same period (`1.0000 ×`) originate on a nearby eclipsing binary (`reference/ZGDZD-1.md`).
- **`ZBZLC-1` (rank 22):** **High-resolution imaging** to check for a nearby companion capable of producing the `3.6 mas` (`n/a`) centroid shift and diluting an eclipsing binary to `2,659 ± 48 ppm` at `88.933 d` (`reference/ZBZLC-1.md`).
- **`NPCVT-1` (rank 23):** **High-resolution imaging** to test for an off-target companion explaining both the `1.2 mas` (`10.6 σ`) centroid shift and the `2.8 σ` odd-minus-even depth difference in the `546 ± 25 ppm` dips at `41.284 d` (`reference/NPCVT-1.md`).
- **`FKTWD-1` (rank 24):** **Spatially resolved time-series photometry** across a predicted `11.513 d` transit window to separate the target from the contaminating source(s) (target flux share `0.433`) and determine which star produces the `696 ± 30 ppm` dip and its large single-transit scatter (`reference/FKTWD-1.md`, `FKTWD-1.jpg`).
- **`NTMFC-1` (rank 25):** **High-resolution imaging** to check for a nearby contaminating star that could account for the `1.3 mas` (`7.2 σ`) centroid shift during the weak `164 ± 21 ppm` events (signal-to-noise of the depth `8.0`) at `27.047 d` (`reference/NTMFC-1.md`, `NTMFC-1.jpg`).
- **`FWMCX-1` (rank 26):** **High-resolution imaging** of the aperture to identify the off-target source responsible for the `1.9 mas` (`34.5 σ`) centroid shift during the `12.0 h`, `131 ± 8 ppm` dips at `61.666 d` (`reference/FWMCX-1.md`).
- **`FKXSK-1` (rank 27):** **High-resolution imaging** to locate any nearby companion capable of producing the `3.0 mas` (`8.8 σ`) centroid shift and diluting an eclipse to `608 ± 52 ppm` at `26.592 d` (`reference/FKXSK-1.md`, `FKXSK-1.jpg`).
- **`VJKBG-1` (rank 28):** **Radial-velocity spectroscopy** phased to the `25.108 d` period to measure the companion mass and distinguish a stellar-mass eclipsing binary—consistent with the `153 ± 37 ppm` (`4.1 σ`) dip half a period later—from a planetary companion (`reference/VJKBG-1.md`).
- **`DWZZR-1` (rank 29):** **Radial-velocity spectroscopy** across the `63.385 d` period and its double to test for stellar-mass orbital motion matching the `3.3 σ` odd-minus-even difference and the `49 ± 13 ppm` (`3.9 σ`) dip half a period later (`reference/DWZZR-1.md`).
- **`CNBFV-1` (rank 30):** **Radial-velocity spectroscopy** phased to twice the `37.869 d` period to confirm stellar-mass binary motion matching the `11.9 σ` alternation between odd (`673 ± 37 ppm`) and even (`1,267 ± 33 ppm`) transit depths (`reference/CNBFV-1.md`).

## Version 5

2026-12-18 10:40:28 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking

### Ranking (rev. 3, M1 (anthropic/claude-opus-5-5))

```transit-ranking
11 TCLFT-1
12 LBHVG-2
13 ZWSCH-4
14 MJZLF-1
15 ZWSCH-2
16 XBRMB-1
17 VVWMR-1
18 SZZFT-1
19 VNLXN-1
20 ZWSCH-3
21 ZGDZD-1
22 ZBZLC-1
23 NPCVT-1
24 FKTWD-1
25 NTMFC-1
26 FWMCX-1
27 FKXSK-1
28 VJKBG-1
29 DWZZR-1
30 CNBFV-1
```

### Review status

The order was first built from the dossiers in `reference/band.md` and has since been checked against some of the plot sheets. It is **not yet locked**. It will be locked only after two things are done:

- every one of the 20 sheets has been inspected, as the table agreed;
- the second reviews flagged in [Evidence](#evidence) are complete.

| State | Signals | Effect on the order |
|---|---|---|
| Sheet inspected, entry in Evidence | `TCLFT-1`, `MJZLF-1`, `ZGDZD-1`, `FWMCX-1`, `DWZZR-1`, `CNBFV-1` | Each sheet supports its current place. No move. |
| Sheet inspected, dossier check pending | `VNLXN-1` | Held at 19 until its dossier values are entered in Evidence. |
| Sheet seen for Next observations only | `SZZFT-1`, `ZWSCH-4`, `VVWMR-1`, `FKTWD-1`, `NTMFC-1`, `FKXSK-1` | `SZZFT-1` triggers open decision 4 (see below). The others are held pending their Evidence entries. |
| Sheet not yet inspected | `ZWSCH-2`, `VJKBG-1`, `NPCVT-1`, `ZWSCH-3`, `XBRMB-1`, `ZBZLC-1`, `LBHVG-2` | Held at their dossier-based places. These are M1's split. |

Each move away from the first screen's order is argued in [Evidence](#evidence).

### Rubric applied

The penalties below are listed from heaviest to lightest.

1. **Secondary eclipse, or odd/even difference at 3 σ or more.** Either one points to an eclipsing binary.
   - `CNBFV-1`: odd minus even 11.9 σ (`reference/CNBFV-1.md`).
   - `DWZZR-1`: odd minus even 3.3 σ, and a half-period depth of 3.9 σ (`reference/DWZZR-1.md`).
   - `VJKBG-1`: half-period depth 4.1 σ (`reference/VJKBG-1.md`).
2. **Heavy aperture contamination or poor single-transit consistency.** These point to a blend or to systematics.
   - `FKTWD-1`: the target supplies a 0.433 share of the aperture flux (`reference/FKTWD-1.md`).
3. **Centroid-shift significance, graded.** A shift beyond 5 σ lowers a signal within its tier but does not eliminate it. The largest shifts are:
   - `FWMCX-1`: 34.5 σ (`reference/FWMCX-1.md`).
   - `ZGDZD-1`: 18.0 σ (`reference/ZGDZD-1.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
4. **Missing coverage is not clean.** `XBRMB-1` and `ZBZLC-1` have centroid significance "n/a" (`reference/XBRMB-1.md`, `reference/ZBZLC-1.md`). Neither is credited with a clean centroid test.
5. **Weak detections rank below clean ones of similar shape.**
   - `NTMFC-1`: signal-to-noise of the depth 8.0 (`reference/NTMFC-1.md`).
   - `VVWMR-1`: signal-to-noise of the depth 8.9 (`reference/VVWMR-1.md`).

**Top place.** `TCLFT-1` leads the order.

- Its centroid shift is 0.7 σ and its odd/even difference is 1.1 σ (`reference/TCLFT-1.md`).
- Its sheet shows a flat-bottomed dip that repeats in both parity folds (`TCLFT-1.jpg`).

### Open decisions

1. **Remaining sheet reviews.**
   - *Recommendation:* M1 inspects the seven sheets still unread in its split before the order is locked. M2 and M3 complete Evidence entries for the signals their splits still lack.
   - A signal moves by at most one tier if its sheet shows any of the following, and the move is logged in [Evidence](#evidence):
     - a V-shaped dip,
     - out-of-transit variability comparable to the dip,
     - strong scatter among single transits.
2. **`ZWSCH` family (13, 15, 20).** All three share a target flux share of 0.713 (`reference/ZWSCH-2.md`, `reference/ZWSCH-3.md`, `reference/ZWSCH-4.md`). Their centroid shifts are 2.8 σ, 5.4 σ and 17.9 σ.
   - *Recommendation:* keep the three apart unless their sheets show a common systematic. If they do, move all three together to the level of `ZWSCH-3`.
3. **`ZGDZD-1` (21).** Its sheet shows an early run of shallow or absent events against deeper events later (`ZGDZD-1.jpg`).
   - *Recommendation:* keep it at 21 unless the second review ties that run to observing conditions. If it does not, treat the run as a depth change and move the signal below `FKTWD-1`.
4. **`SZZFT-1` (18): triggered.** The duration is 17.6 h (`reference/SZZFT-1.md`). The sheet shows a broad, asymmetric dip rather than a flat-bottomed one (`SZZFT-1.jpg`). This meets the condition the dossier-only draft set for moving it.
   - *Recommendation:* move it below `ZBZLC-1` once its reviewer (M3) confirms the reading. When that happens, update the rank labels in [Next observations](#next-observations) together with this block.
5. **Close tie `XBRMB-1` / `VVWMR-1` (16/17).**
   - *Recommendation:* keep `XBRMB-1` ahead if its sheet shows a clean dip after the variability was removed. Swap the two if residual variability is visible.
6. **Close tie `NPCVT-1` / `FKTWD-1` (23/24).**
   - *Recommendation:* break the tie on the two sheets, favouring the more repeatable dip.

### Left out

- No evidence beyond the dossiers and the sheets is used.
- No first-screen rank is treated as evidence.
- No signal is claimed confirmed.
- The order is not final until the open decisions above are closed.

## Version 6

2026-12-18 10:40:58 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 3, M3 (google/gemini-4-neon))

Each entry below gives one decisive follow-up observation to separate a planetary transit from the signal's strongest competing explanation. Entries follow the current draft order in [Ranking](#ranking).

### Shared test for the `ZWSCH` family (`ZWSCH-4`, `ZWSCH-2`, `ZWSCH-3`)

Because `ZWSCH-4`, `ZWSCH-2`, and `ZWSCH-3` come from the same five-signal light curve and share a target flux share in the aperture of `0.713` (`reference/ZWSCH-4.md`, `reference/ZWSCH-2.md`, `reference/ZWSCH-3.md`), one shared test decides between a multi-planet system and a common blended system or systematic: **spatially resolved time-series photometry across all three predicted transit windows**. Monitoring the target and any resolved neighbors during each event directly identifies which star dims and whether a single nearby source drives the centroid shifts (`2.1 mas` at `2.8 σ`, `1.9 mas` at `5.4 σ`, and `2.6 mas` at `17.9 σ`); if the dips occur on the target star itself, multi-planet plausibility is strengthened (`ZWSCH-4.jpg`, `ZWSCH-2.jpg`, `ZWSCH-3.jpg`).

### Per-signal decisive observations

- **`TCLFT-1` (rank 11):** **Spatially resolved time-series photometry of the aperture** during a predicted `7.6600 d` transit window to rule out a deep eclipse on a faint nearby star diluted to `53 ± 3 ppm` without producing a centroid shift larger than `0.42 mas` (`0.7 σ`) (`reference/TCLFT-1.md`, `TCLFT-1.jpg`).
- **`LBHVG-2` (rank 12):** **Spatially resolved time-series photometry** during a predicted `5.2542 d` transit window to determine whether the `399 ± 18 ppm` dip occurs on the target star or on a nearby companion responsible for the `0.62 mas` (`4.1 σ`) centroid shift (`reference/LBHVG-2.md`, `LBHVG-2.jpg`).
- **`ZWSCH-4` (rank 13):** **Spatially resolved time-series photometry** during a predicted `7.8250 d` transit window (part of the shared `ZWSCH` test) to determine whether the `459 ± 30 ppm` dip and `2.1 mas` (`2.8 σ`) centroid shift originate on the target star or on a close neighbor (`reference/ZWSCH-4.md`, `ZWSCH-4.jpg`).
- **`MJZLF-1` (rank 14):** **Spatially resolved time-series photometry** during a predicted `27.406 d` transit window to test whether the `253 ± 16 ppm` dip originates on the target star or on a nearby star driving the `0.76 mas` (`5.5 σ`) centroid shift (`reference/MJZLF-1.md`, `MJZLF-1.jpg`).
- **`ZWSCH-2` (rank 15):** **Spatially resolved time-series photometry** during a predicted `20.061 d` transit window (part of the shared `ZWSCH` test) to test whether the `1,347 ± 42 ppm` dip and `1.9 mas` (`5.4 σ`) centroid shift come from the target star or a blended neighbor (`reference/ZWSCH-2.md`, `ZWSCH-2.jpg`).
- **`XBRMB-1` (rank 16):** **Spatially resolved time-series photometry** across a predicted `91.855 d` transit window to compensate for the unmeasured (`n/a`) significance of the `1.1 mas` centroid shift and confirm that the `453 ± 23 ppm` dips occur on the target star rather than on a blended neighbor or as residuals of the removed `0.539 d` variability (`reference/XBRMB-1.md`, `XBRMB-1.jpg`).
- **`VVWMR-1` (rank 17):** **Targeted high-precision transit photometry** across a predicted `26.965 d` transit window to confirm that the weak `153 ± 17 ppm` dip (signal-to-noise of the depth `8.9`) repeats with a consistent transit shape rather than arising from noise or instrumental systematics (`reference/VVWMR-1.md`, `VVWMR-1.jpg`).
- **`SZZFT-1` (rank 18):** **Multi-band transit photometry** spanning the full `17.6 h` duration at the `51.138 d` ephemeris to test whether the `149 ± 11 ppm` dip is achromatic with sharp ingress and egress (planetary) or chromatic and irregular (stellar variability or detrending artifact, as suggested by the broad, asymmetric dip in `SZZFT-1.jpg`) (`reference/SZZFT-1.md`, `SZZFT-1.jpg`).
- **`VNLXN-1` (rank 19):** **Spatially resolved time-series photometry** during a predicted `26.942 d` transit window to identify which star in the aperture dims and test whether an off-target source produces the `174 ± 15 ppm` dips and `0.63 mas` (`10.2 σ`) centroid shift (`reference/VNLXN-1.md`, `VNLXN-1.jpg`).
- **`ZWSCH-3` (rank 20):** **Spatially resolved time-series photometry** during a predicted `46.184 d` transit window (part of the shared `ZWSCH` test) to test whether the strong `2.6 mas` (`17.9 σ`) centroid shift and `1,183 ± 52 ppm` dip arise from an off-target eclipsing binary rather than the target star (`reference/ZWSCH-3.md`, `ZWSCH-3.jpg`).
- **`ZGDZD-1` (rank 21):** **Spatially resolved time-series photometry** during a predicted `39.580 d` transit window to identify the off-target source driving the `2.3 mas` (`18.0 σ`) centroid shift and test whether the `568 ± 39 ppm` signal and its masked re-detection at the same period (`1.0000 ×`) originate on a nearby eclipsing binary (`reference/ZGDZD-1.md`, `ZGDZD-1.jpg`).
- **`ZBZLC-1` (rank 22):** **Spatially resolved time-series photometry** during a predicted `88.933 d` transit window to determine whether the `2,659 ± 48 ppm` dip occurs on the target star or on a nearby companion capable of producing the `3.6 mas` (`n/a`) centroid shift (`reference/ZBZLC-1.md`, `ZBZLC-1.jpg`).
- **`NPCVT-1` (rank 23):** **Spatially resolved time-series photometry** across consecutive odd and even `41.284 d` transit windows to identify whether an off-target star produces both the `1.2 mas` (`10.6 σ`) centroid shift and the `2.8 σ` odd-minus-even depth difference in the `546 ± 25 ppm` dips (`reference/NPCVT-1.md`, `NPCVT-1.jpg`).
- **`FKTWD-1` (rank 24):** **Spatially resolved time-series photometry** across a predicted `11.513 d` transit window to separate the target from the contaminating source(s) (target flux share `0.433`) and determine which star produces the `696 ± 30 ppm` dip and its large single-transit scatter (`reference/FKTWD-1.md`, `FKTWD-1.jpg`).
- **`NTMFC-1` (rank 25):** **Spatially resolved time-series photometry** during a predicted `27.047 d` transit window to test whether a nearby contaminating star accounts for the `1.3 mas` (`7.2 σ`) centroid shift and the weak `164 ± 21 ppm` events (signal-to-noise of the depth `8.0`) (`reference/NTMFC-1.md`, `NTMFC-1.jpg`).
- **`FWMCX-1` (rank 26):** **Spatially resolved time-series photometry** during a predicted `61.666 d` transit window to identify which star in the aperture dims and test whether an off-target source drives the `1.9 mas` (`34.5 σ`) centroid shift during the `12.0 h`, `131 ± 8 ppm` dips (`reference/FWMCX-1.md`, `FWMCX-1.jpg`).
- **`FKXSK-1` (rank 27):** **Spatially resolved time-series photometry** during a predicted `26.592 d` transit window to determine whether the `608 ± 52 ppm` dip originates on the target star or on a nearby eclipsing binary responsible for the `3.0 mas` (`8.8 σ`) centroid shift (`reference/FKXSK-1.md`, `FKXSK-1.jpg`).
- **`VJKBG-1` (rank 28):** **Spatially resolved multi-band time-series photometry** across a predicted `25.108 d` primary transit and half-period window to test whether the `153 ± 37 ppm` (`4.1 σ`) half-period dip and `1.3 mas` (`8.6 σ`) centroid shift come from a blended off-target eclipsing binary or an on-target binary before attributing orbital motion to the target star (`reference/VJKBG-1.md`, `VJKBG-1.jpg`).
- **`DWZZR-1` (rank 29):** **Spatially resolved multi-band time-series photometry** across odd, even, and half-period windows of the `63.385 d` ephemeris to localize the source of the `2.8 mas` (`4.5 σ`) centroid shift and test whether the `3.3 σ` odd-minus-even difference and `49 ± 13 ppm` (`3.9 σ`) half-period dip belong to an on-target or blended eclipsing binary (`reference/DWZZR-1.md`, `DWZZR-1.jpg`).
- **`CNBFV-1` (rank 30):** **Spatially resolved time-series photometry** across consecutive odd (`673 ± 37 ppm`) and even (`1,267 ± 33 ppm`) windows of the `37.869 d` ephemeris to determine whether the `11.9 σ` alternating eclipses and `1.1 mas` (`13.4 σ`) centroid shift originate on a blended off-target eclipsing binary or on the target star itself (`reference/CNBFV-1.md`, `CNBFV-1.jpg`).

## Version 7

2026-12-18 10:42:09 CET · M2 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 3, M2 (openai/gpt-6.2-sol))

### TCLFT-1

- **Transit evidence:** The dossier gives 53 ± 3 ppm over 3.20 h. The sheet shows a shallow, flat-bottomed dip in both parity folds against a mostly level folded baseline. Individual events are noisy, but their median is 49 ppm and few stand out on the sheet.
- **Competing explanations:** The odd/even difference of 1.1 σ and half-period result of 4 ± 3 ppm, 1.6 σ do not resolve a binary signature. The centroid test is consistent with no shift at 0.7 σ, not proof against an unresolved blend. Raw baseline excursions warrant a detrending check, but the folded dip is distinct from its surroundings.
- **Verdict:** Lead the batch: repeatable morphology and no positive binary or localization warning outweigh the difficulty of verifying individual dips.
- **Sources:** `reference/TCLFT-1.md`; `TCLFT-1.jpg`.

### LBHVG-2

- **Transit evidence:** The dossier gives 399 ± 18 ppm. The sheet shows a well-defined flat floor in the combined fold and closely matching odd and even dips. The half-period panel is nearly level. Individual estimates scatter broadly around the fit, with conspicuous outliers in both directions.
- **Competing explanations:** Neither alternation nor a secondary is apparent in the folds. The centroid shift of 0.62 mas, 4.1 σ leaves a blend plausible. The raw series has localized excursions, but the detrended fold does not show comparable structure around the dip; the individual outliers alone do not establish variability or instrumental contamination.
- **Verdict:** Keep in the leading group for the clean parity morphology, but below TCLFT-1 because localization is less secure.
- **Sources:** `reference/LBHVG-2.md`; `LBHVG-2.jpg`.

### ZWSCH-4

- **Transit evidence:** The dossier gives 459 ± 30 ppm. The sheet shows a short, flat-bottomed dip in both parity folds, with a modest apparent depth difference and no distinct half-period dip. The individual estimates are much noisier than the stack, including some apparent brightenings.
- **Competing explanations:** The dossier's centroid test gives 2.8 σ, a weaker localization warning than for the other two ranked signals from this light curve. A blend is still possible. Raw baseline excursions and individual-event scatter warrant a shared-systematics check; the presence of other periods is not independent confirmation. The sheet does not make a strong binary case.
- **Verdict:** Keep first among the three related signals on localization, not on single-event precision. Before locking that separation, have a second reviewer check for a common pattern of suspect events across the three sheets.
- **Sources:** `reference/ZWSCH-4.md`; `ZWSCH-4.jpg`; comparison: `reference/ZWSCH-2.md`, `ZWSCH-2.jpg`, `reference/ZWSCH-3.md`, `ZWSCH-3.jpg`.

### MJZLF-1

- **Transit evidence:** The depth is 253 ± 16 ppm and duration 5.20 h. Both parity folds reproduce a nearly level floor. The single-event median is 230 ppm; the sheet shows a conspicuously deep event, but much of the scatter is compatible with the plotted errors.
- **Competing explanations:** The odd/even difference of 0.7 σ and half-period result of 11 ± 16 ppm, 0.7 σ do not resolve a binary signature. A centroid shift of 0.76 mas, 5.5 σ keeps a blend in contention. Consider variability or detrending residuals given the raw baseline structure, although the folded baseline is much flatter.
- **Verdict:** Keep in the upper group: the repeatable shape is persuasive, but source localization is less secure than for the leaders.
- **Sources:** `reference/MJZLF-1.md`; `MJZLF-1.jpg`.

### ZWSCH-2

- **Transit evidence:** The dossier gives 1,347 ± 42 ppm over 2.80 h. The sheet shows a distinct, broad-bottomed dip in both parity folds, with a quieter baseline on either side. Individual depths generally cluster around the fit, although several later events are shallow.
- **Competing explanations:** The odd/even difference is 0.3 σ; the half-period result of -76 ± 42 ppm, -1.8 σ is not a detected eclipse. The centroid shift of 1.9 mas, 5.4 σ makes a blend credible. Raw baseline structure and the late shallow events leave detrending or time-dependent systematics in play; other periods in the same light curve do not resolve that question.
- **Verdict:** Upper group on the strength of the recurring shape, but below ZWSCH-4 on localization and above ZWSCH-3 on the same criterion.
- **Sources:** `reference/ZWSCH-2.md`; `ZWSCH-2.jpg`; comparison: `reference/ZWSCH-4.md`, `reference/ZWSCH-3.md`.

### XBRMB-1

- **Transit evidence:** The dossier gives 453 ± 23 ppm over 5.20 h. The combined fold has a flat floor and both parity folds recover the dip. The individual events span separated observing stretches and vary in depth, but the dimming is not confined to one stretch.
- **Competing explanations:** The odd/even difference is 1.1 σ and the half-period result is -34 ± 24 ppm, -1.4 σ; neither supports a binary. The significance of the 1.1 mas centroid shift is unavailable, so the blend test is inconclusive, not clean. The dossier reports removal of variability at 0.539 d. The raw sheet shows large excursions, but the detrended fold retains a distinct dip without a comparable neighboring feature.
- **Verdict:** Retain the narrow edge over VVWMR-1 for the more clearly resolved dip, not for localization. Have a second reviewer check whether the dip survives when the most disturbed observing stretches are omitted.
- **Sources:** `reference/XBRMB-1.md`; `XBRMB-1.jpg`; comparison: `VVWMR-1.jpg`.

### VVWMR-1

- **Transit evidence:** The dossier gives 153 ± 17 ppm. The sheet shows a shallow, roughly flat-bottomed dip in both parity folds and no distinct half-period counterpart. Many individual depths overlap no dimming, and a few are appreciably deeper than the fit.
- **Competing explanations:** The parity and half-period panels do not make a positive case for a binary, but the shallow signal limits what those panels can exclude. Neither panel localizes the dip against a blend. Raw baseline excursions and uncertain individual events leave noise or detrending residuals as credible alternatives, even though the stacked dip is localized in phase.
- **Verdict:** Mid-group: the parity folds support a recurring dip, but the individual events and the shape are less decisive than for XBRMB-1.
- **Sources:** `reference/VVWMR-1.md`; `VVWMR-1.jpg`; comparison: `XBRMB-1.jpg`.

### SZZFT-1

- **Transit evidence:** The dossier gives 149 ± 11 ppm over 17.6 h. Both parity folds show a depression, but the combined trough has a sloping floor and a gradual recovery rather than a symmetric box. Individual depths include near-null events and a conspicuously deep event.
- **Competing explanations:** The sheet does not show clear parity alternation or a distinct half-period eclipse. That does not rule out a blend or grazing eclipse. The structured folded baseline, extended recovery and raw baseline excursions make stellar variability or detrending residuals more credible here than for the compact, flat-bottomed candidates.
- **Verdict:** Recommend moving below ZBZLC-1 once the second reviewer confirms the asymmetric recovery; the existing mid-group slot overweights the dip's detectability relative to its shape.
- **Sources:** `reference/SZZFT-1.md`; `SZZFT-1.jpg`; comparison: `ZBZLC-1.jpg`.

### VNLXN-1

- **Transit evidence:** The dossier gives 174 ± 15 ppm over 3.20 h. The sheet shows a compact, flat-bottomed dip in the combined fold and both parity folds. Several individual depths are consistent with no dimming, but the events are not visibly confined to one stretch. The dossier gives a single-event median of 187 ppm and reports no depth outliers at its stated threshold.
- **Competing explanations:** The odd/even difference is 0.5 σ and the half-period result is 10 ± 16 ppm, 0.6 σ. These checks do not resolve a binary signature, but do not exclude a fainter or differently phased secondary. The centroid shift of 0.63 mas, 10.2 σ is a positive localization warning despite the small angular displacement. Raw baseline excursions leave room for variability or detrending residuals, but the folded dip is more localized than the surrounding structure.
- **Verdict:** Keep in the middle group. The parity agreement and event-depth consistency support the transit interpretation, but the centroid result prevents promotion on morphology alone.
- **Sources:** `reference/VNLXN-1.md`; `VNLXN-1.jpg`.

### ZWSCH-3

- **Transit evidence:** The dossier gives 1,183 ± 52 ppm over 4.60 h. The sheet shows a well-defined, nearly flat trough in both parity folds. Individual events scatter, including a very shallow event, but the stacked dip is not just a single excursion.
- **Competing explanations:** The odd/even difference is 0.4 σ and the half-period result of 84 ± 46 ppm, 1.8 σ does not resolve a secondary. The stronger warning is the centroid shift of 2.6 mas, 17.9 σ, which makes an off-target eclipse or transit a serious alternative. Raw trend structure is shared with the other signals on this light curve; it warrants a systematics check but does not by itself explain the folded dip.
- **Verdict:** Keep below ZWSCH-2 and ZWSCH-4 despite the clean-looking fold, and just ahead of ZGDZD-1 because the latter shows a more conspicuous run of weak events.
- **Sources:** `reference/ZWSCH-3.md`; `ZWSCH-3.jpg`; comparison: `reference/ZWSCH-2.md`, `reference/ZWSCH-4.md`, `ZGDZD-1.jpg`.

### ZGDZD-1

- **Transit evidence:** The dossier gives 568 ± 39 ppm. The sheet shows a broad-bottomed depression deeper at its center than the fitted box. Both parity stacks show it without marked alternation, and no obvious half-period counterpart appears. An early run of shallow or nearly absent events contrasts with stronger dips elsewhere.
- **Competing explanations:** The centroid significance of 18.0 σ makes a blend a serious alternative. The grouped changes in depth also warrant checking time-dependent photometry or stellar variability before interpreting them as a property of the eclipses. Neither parity nor the half-period panel establishes a binary. Recovery of the same period after masking is not independent confirmation.
- **Verdict:** Keep provisionally below ZWSCH-3. Have a second reviewer compare the shallow run with the surrounding baseline and coverage; if the run persists under comparable conditions, give the depth instability more weight and demote it.
- **Sources:** `reference/ZGDZD-1.md`; `ZGDZD-1.jpg`; comparison: `ZWSCH-3.jpg`.

### ZBZLC-1

- **Transit evidence:** The dossier gives 2,659 ± 48 ppm over 5.20 h. The sheet shows a strong rounded-bottomed dip, deeper than the box near mid-event and present in both parity folds. Single events are readily visible, but some later ones are conspicuously shallow.
- **Competing explanations:** There is no distinct half-period eclipse on the sheet. The uneven individual depths and strong oscillations before detrending leave variability or detrending bias in play. The dossier gives a centroid shift of 3.6 mas but no significance, so a blend is unresolved; the large fitted depth alone does not distinguish a transit from a diluted binary.
- **Verdict:** Keep in the lower middle: stronger transit morphology than SZZFT-1, but less stable individual depths and less secure localization than the leading candidates.
- **Sources:** `reference/ZBZLC-1.md`; `ZBZLC-1.jpg`; comparison: `SZZFT-1.jpg`.

### NPCVT-1

- **Transit evidence:** The dossier gives 546 ± 25 ppm over 5.20 h and a single-event median of 543 ppm. The sheet shows a flat floor and a dip in both parity folds, with the odd fold deeper. Individual depths scatter but do not show the pronounced swings seen in FKTWD-1.
- **Competing explanations:** The odd/even difference of 2.8 σ is suggestive rather than decisive; the half-period result of -22 ± 27 ppm, -0.8 σ does not establish a secondary. A centroid shift of 1.2 mas, 10.6 σ makes a blended eclipse plausible. Late raw baseline excursions warrant a detrending check, but do not visibly dominate the folded dip.
- **Verdict:** Keep low because the localization and parity warnings point in the same direction. Provisionally favor it over FKTWD-1 for the steadier events; have a second reviewer check that the parity difference is not driven by one observing stretch.
- **Sources:** `reference/NPCVT-1.md`; `NPCVT-1.jpg`; comparison: `FKTWD-1.jpg`.

### FKTWD-1

- **Transit evidence:** The dossier gives 696 ± 30 ppm. The sheet shows a compact trough in both parity folds and no clearly resolved half-period counterpart. Individual depths, however, swing in groups between strong dips and estimates consistent with little or no dimming.
- **Competing explanations:** The dossier attributes less than half the aperture flux to the target, making a diluted eclipse especially credible even without obvious parity alternation. Grouped depth changes could also reflect changing contamination or instrumental or detrending effects; the parity stacks by themselves do not establish a stable event on the target.
- **Verdict:** Keep below NPCVT-1 pending the tie review. A convincing stack does not outweigh the combination of severe dilution and weaker event-by-event repeatability.
- **Sources:** `reference/FKTWD-1.md`; `FKTWD-1.jpg`; comparison: `NPCVT-1.jpg`.

### NTMFC-1

- **Transit evidence:** The dossier gives 164 ± 21 ppm. The sheet shows a shallow, box-like dip in both parity folds, with no distinct half-period counterpart. Individual events are noisy, including estimates consistent with no dimming and a conspicuous apparent brightening.
- **Competing explanations:** The centroid shift of 1.3 mas, 7.2 σ makes a blend plausible. The sheet does not show compelling parity alternation, but at this depth the absence of an apparent secondary is not a strong binary exclusion. Gaps and baseline disturbances leave uneven coverage and detrending residuals as concerns.
- **Verdict:** Keep in the lower group: the parity folds support a provisional signal, but the weak individual events and localization warning make it less persuasive than VVWMR-1. Retain the edge over FWMCX-1 on the less severe localization warning.
- **Sources:** `reference/NTMFC-1.md`; `NTMFC-1.jpg`; comparison: `VVWMR-1.jpg`, `reference/FWMCX-1.md`.

### FWMCX-1

- **Transit evidence:** The dossier gives 131 ± 8 ppm over 12.0 h. The sheet shows a broad, roughly flat-bottomed dip in both parity folds and no clear half-period dip. Individual depths range from near zero to substantially deeper than the fit, with a conspicuous deep event.
- **Competing explanations:** The centroid significance of 34.5 σ makes off-target dimming a leading concern. Raw excursions and structure outside the folded dip also leave variability or instrumental residuals in play. The parity and half-period panels do not independently establish a binary.
- **Verdict:** Keep near the bottom despite the clear stack. The parity agreement gives it a narrow edge over FKXSK-1, not confidence in its origin. Before locking the tie, have a second reviewer check whether the fold survives removal of the most disturbed stretches.
- **Sources:** `reference/FWMCX-1.md`; `FWMCX-1.jpg`; comparison: `FKXSK-1.jpg`.

### FKXSK-1

- **Transit evidence:** The dossier gives 608 ± 52 ppm. The sheet shows a short, roughly box-like dip, but the even fold looks shallower and less even-bottomed than the odd fold. No clear half-period dip appears. Individual depths scatter from apparent brightenings or weak events to dips substantially deeper than the fit.
- **Competing explanations:** The centroid shift of 3.0 mas, 8.8 σ supports checking for a blend. The visual parity difference leaves a binary in contention, but is not by itself a measurement of significant alternation. Raw excursions and the scattered individual events also leave variability or instrumental residuals plausible.
- **Verdict:** Keep just above the strongest binary cases. The cleaner parity morphology of FWMCX-1 gives it a provisional edge, but the difference in localization warnings cuts the other way and warrants a second review.
- **Sources:** `reference/FKXSK-1.md`; `FKXSK-1.jpg`; comparison: `reference/FWMCX-1.md`, `FWMCX-1.jpg`.

### VJKBG-1

- **Transit evidence:** The dossier gives 3,529 ± 38 ppm over 3.40 h. Both parity folds show a prominent rounded trough, with the center deeper than the fitted box. The odd/even difference is 2.1 σ. Individual events span a wide range of depths despite the strong average dip.
- **Competing explanations:** The half-period result of 153 ± 37 ppm, 4.1 σ is a possible secondary, and the centroid shift of 1.3 mas, 8.6 σ keeps a blended eclipse plausible. Large oscillations in the raw light curve make detrending bias worth checking, particularly for the much smaller half-period feature.
- **Verdict:** Keep below signals without a positive secondary test, but above DWZZR-1 and CNBFV-1 because the parity result is less compelling evidence of alternating eclipses.
- **Sources:** `reference/VJKBG-1.md`; `VJKBG-1.jpg`; comparison: `reference/DWZZR-1.md`, `reference/CNBFV-1.md`.

### DWZZR-1

- **Transit evidence:** The dossier gives 197 ± 12 ppm over 5.60 h. The sheet shows a fairly flat trough with a deeper even fold. The parity discrepancy is 3.3 σ, and the half-period result is 49 ± 13 ppm, 3.9 σ. The single-event median is 151 ppm; the sheet shows a conspicuously deep early event and many later events shallower than the fit.
- **Competing explanations:** The parity difference and possible secondary together favor an eclipsing binary. The centroid shift of 2.8 mas, 4.5 σ leaves a blended binary open. A structured raw baseline and the deep outlier make it important to test sensitivity to detrending and individual events.
- **Verdict:** Keep next to last: two binary diagnostics outweigh the transit-like shape. For second review, check whether parity survives omitting the deep event, without dismissing the separate half-period feature if parity weakens.
- **Sources:** `reference/DWZZR-1.md`; `DWZZR-1.jpg`.

### CNBFV-1

- **Transit evidence:** The fitted depth is 1,004 ± 25 ppm over 5.20 h. The sheet shows an asymmetric combined trough and an odd trough displaced relative to its fitted box. The dossier gives odd and even depths of 673 ± 37 ppm and 1,267 ± 33 ppm. Individual depths scatter widely around the 1,125 ppm median.
- **Competing explanations:** The 11.9 σ depth difference favors alternating eclipses at twice the reported period. The half-period test of 46 ± 25 ppm, 1.9 σ does not contradict that interpretation: at the reported period, alternating eclipses already fold into the primary trough. A centroid shift of 1.1 mas, 13.4 σ makes a blend credible. Baseline fluctuations or a miscentered box can affect measured depths but do not account for both warnings.
- **Verdict:** Keep last: the dimming is convincing, but the evidence against interpreting the combined trough as a single planetary transit is the strongest in the batch. Compare the eclipse shapes separately in a fold at twice the reported period during second review.
- **Sources:** `reference/CNBFV-1.md`; `CNBFV-1.jpg`.

## Version 8

2026-12-18 10:42:53 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 4, M3 (google/gemini-4-neon))

Each entry below gives one decisive follow-up observation to separate a planetary transit from the signal's strongest competing explanation. Entries follow the current draft order in [Ranking](#ranking).

### Shared test for the `ZWSCH` family (`ZWSCH-4`, `ZWSCH-2`, `ZWSCH-3`)

Because `ZWSCH-4`, `ZWSCH-2`, and `ZWSCH-3` come from the same five-signal light curve and share a target flux share in the aperture of `0.713` (`reference/ZWSCH-4.md`, `reference/ZWSCH-2.md`, `reference/ZWSCH-3.md`), one shared test decides between a multi-planet system and a common blended system or systematic: **spatially resolved time-series photometry across all three predicted transit windows**. Monitoring the target and any resolved neighbors during each event directly identifies which star dims and whether a single nearby source drives the centroid shifts (`2.1 mas` at `2.8 σ`, `1.9 mas` at `5.4 σ`, and `2.6 mas` at `17.9 σ`); if the dips occur on the target star itself, multi-planet plausibility is strengthened (`ZWSCH-4.jpg`, `ZWSCH-2.jpg`, `ZWSCH-3.jpg`).

### Per-signal decisive observations

- **`TCLFT-1` (rank 11):** **Spatially resolved time-series photometry of the aperture** during a predicted `7.6600 d` transit window to rule out a deep eclipse on a faint nearby star diluted to `53 ± 3 ppm` without producing a centroid shift larger than `0.42 mas` (`0.7 σ`) (`reference/TCLFT-1.md`, `TCLFT-1.jpg`).
- **`LBHVG-2` (rank 12):** **Spatially resolved time-series photometry** during a predicted `5.2542 d` transit window to determine whether the `399 ± 18 ppm` dip occurs on the target star or on a nearby companion responsible for the `0.62 mas` (`4.1 σ`) centroid shift (`reference/LBHVG-2.md`, `LBHVG-2.jpg`).
- **`ZWSCH-4` (rank 13):** **Spatially resolved time-series photometry** during a predicted `7.8250 d` transit window (part of the shared `ZWSCH` test) to determine whether the `459 ± 30 ppm` dip and `2.1 mas` (`2.8 σ`) centroid shift originate on the target star or on a close neighbor (`reference/ZWSCH-4.md`, `ZWSCH-4.jpg`).
- **`MJZLF-1` (rank 14):** **Spatially resolved time-series photometry** during a predicted `27.406 d` transit window to test whether the `253 ± 16 ppm` dip originates on the target star or on a nearby star driving the `0.76 mas` (`5.5 σ`) centroid shift (`reference/MJZLF-1.md`, `MJZLF-1.jpg`).
- **`ZWSCH-2` (rank 15):** **Spatially resolved time-series photometry** during a predicted `20.061 d` transit window (part of the shared `ZWSCH` test) to test whether the `1,347 ± 42 ppm` dip and `1.9 mas` (`5.4 σ`) centroid shift come from the target star or a blended neighbor (`reference/ZWSCH-2.md`, `ZWSCH-2.jpg`).
- **`XBRMB-1` (rank 16):** **Spatially resolved time-series photometry** across a predicted `91.855 d` transit window to compensate for the unmeasured (`n/a`) significance of the `1.1 mas` centroid shift and confirm that the `453 ± 23 ppm` dips occur on the target star rather than on a blended neighbor or as residuals of the removed `0.539 d` variability (`reference/XBRMB-1.md`, `XBRMB-1.jpg`).
- **`VVWMR-1` (rank 17):** **Targeted high-precision transit photometry** across a predicted `26.965 d` transit window to confirm that the weak `153 ± 17 ppm` dip (signal-to-noise of the depth `8.9`) repeats with a consistent transit shape rather than arising from noise or instrumental systematics (`reference/VVWMR-1.md`, `VVWMR-1.jpg`).
- **`SZZFT-1` (rank 18):** **Independent, continuous photometry** spanning the full `17.6 h` duration and surrounding baseline at the `51.138 d` ephemeris to test whether the `149 ± 11 ppm` dip reproduces as a discrete event rather than stellar variability or a detrending artifact (as suggested by the broad, asymmetric dip in `SZZFT-1.jpg`), noting that reproducing a discrete event does not by itself exclude an eclipse (`reference/SZZFT-1.md`, `SZZFT-1.jpg`).
- **`VNLXN-1` (rank 19):** **Spatially resolved time-series photometry** during a predicted `26.942 d` transit window to identify which star in the aperture dims and test whether an off-target source produces the `174 ± 15 ppm` dips and `0.63 mas` (`10.2 σ`) centroid shift (`reference/VNLXN-1.md`, `VNLXN-1.jpg`).
- **`ZWSCH-3` (rank 20):** **Spatially resolved time-series photometry** during a predicted `46.184 d` transit window (part of the shared `ZWSCH` test) to test whether the strong `2.6 mas` (`17.9 σ`) centroid shift and `1,183 ± 52 ppm` dip arise from an off-target eclipsing binary rather than the target star (`reference/ZWSCH-3.md`, `ZWSCH-3.jpg`).
- **`ZGDZD-1` (rank 21):** **Spatially resolved time-series photometry** during a predicted `39.580 d` transit window to identify the off-target source driving the `2.3 mas` (`18.0 σ`) centroid shift and test whether the `568 ± 39 ppm` signal and its masked re-detection at the same period (`1.0000 ×`) originate on a nearby eclipsing binary (`reference/ZGDZD-1.md`, `ZGDZD-1.jpg`).
- **`ZBZLC-1` (rank 22):** **Spatially resolved time-series photometry** during a predicted `88.933 d` transit window to determine whether the `2,659 ± 48 ppm` dip occurs on the target star or on a nearby companion capable of producing the `3.6 mas` (`n/a`) centroid shift (`reference/ZBZLC-1.md`, `ZBZLC-1.jpg`).
- **`NPCVT-1` (rank 23):** **Spatially resolved time-series photometry** across consecutive odd and even `41.284 d` transit windows to identify whether an off-target star produces both the `1.2 mas` (`10.6 σ`) centroid shift and the `2.8 σ` odd-minus-even depth difference in the `546 ± 25 ppm` dips (`reference/NPCVT-1.md`, `NPCVT-1.jpg`).
- **`FKTWD-1` (rank 24):** **Spatially resolved time-series photometry** across a predicted `11.513 d` transit window to separate the target from the contaminating source(s) (target flux share `0.433`) and determine which star produces the `696 ± 30 ppm` dip and its large single-transit scatter (`reference/FKTWD-1.md`, `FKTWD-1.jpg`).
- **`NTMFC-1` (rank 25):** **Spatially resolved time-series photometry** during a predicted `27.047 d` transit window to test whether a nearby contaminating star accounts for the `1.3 mas` (`7.2 σ`) centroid shift and the weak `164 ± 21 ppm` events (signal-to-noise of the depth `8.0`) (`reference/NTMFC-1.md`, `NTMFC-1.jpg`).
- **`FWMCX-1` (rank 26):** **Spatially resolved time-series photometry** during a predicted `61.666 d` transit window to identify which star in the aperture dims and test whether an off-target source drives the `1.9 mas` (`34.5 σ`) centroid shift during the `12.0 h`, `131 ± 8 ppm` dips (`reference/FWMCX-1.md`, `FWMCX-1.jpg`).
- **`FKXSK-1` (rank 27):** **Spatially resolved time-series photometry** during a predicted `26.592 d` transit window to determine whether the `608 ± 52 ppm` dip originates on the target star or on a nearby eclipsing binary responsible for the `3.0 mas` (`8.8 σ`) centroid shift (`reference/FKXSK-1.md`, `FKXSK-1.jpg`).
- **`VJKBG-1` (rank 28):** **Spatially resolved multi-band time-series photometry** across a predicted `25.108 d` primary transit and half-period window to test whether the `153 ± 37 ppm` (`4.1 σ`) half-period dip and `1.3 mas` (`8.6 σ`) centroid shift come from a blended off-target eclipsing binary or an on-target binary before attributing orbital motion to the target star (`reference/VJKBG-1.md`, `VJKBG-1.jpg`).
- **`DWZZR-1` (rank 29):** **Spatially resolved multi-band time-series photometry** across odd, even, and half-period windows of the `63.385 d` ephemeris to localize the source of the `2.8 mas` (`4.5 σ`) centroid shift and test whether the `3.3 σ` odd-minus-even difference and `49 ± 13 ppm` (`3.9 σ`) half-period dip belong to an on-target or blended eclipsing binary (`reference/DWZZR-1.md`, `DWZZR-1.jpg`).
- **`CNBFV-1` (rank 30):** **Spatially resolved time-series photometry** across consecutive odd (`673 ± 37 ppm`) and even (`1,267 ± 33 ppm`) windows of the `37.869 d` ephemeris to determine whether the `11.9 σ` alternating eclipses and `1.1 mas` (`13.4 σ`) centroid shift originate on a blended off-target eclipsing binary or on the target star itself (`reference/CNBFV-1.md`, `CNBFV-1.jpg`).

## Version 9

2026-12-18 10:42:58 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking

### Ranking (rev. 4, M1 (anthropic/claude-opus-5-5))

```transit-ranking
11 TCLFT-1
12 LBHVG-2
13 ZWSCH-4
14 MJZLF-1
15 ZWSCH-2
16 XBRMB-1
17 VVWMR-1
18 VNLXN-1
19 ZWSCH-3
20 ZGDZD-1
21 ZBZLC-1
22 SZZFT-1
23 NPCVT-1
24 FKTWD-1
25 NTMFC-1
26 FWMCX-1
27 FKXSK-1
28 VJKBG-1
29 DWZZR-1
30 CNBFV-1
```

### Review status

The order is **locked**.

- **Sources read.** All 20 dossiers (`reference/<signal>.md`) and all 20 plot sheets (`<signal>.jpg`) have been read. Each signal has a combined dossier and sheet entry in [Evidence](#evidence).
- **Only change from the previous draft.** `SZZFT-1` moves from 18 to 22, below `ZBZLC-1`. Its sheet shows a sloping floor and a gradual, asymmetric recovery rather than a box-shaped dip (`SZZFT-1.jpg`), over a duration of 17.6 h (`reference/SZZFT-1.md`). Its Evidence entry and the former open decision 4 both called for this move. As a result, `VNLXN-1`, `ZWSCH-3`, `ZGDZD-1` and `ZBZLC-1` each move up one place, to 18, 19, 20 and 21.
- **Other sheets.** No other sheet produced a reason to move a signal.
- **Pending second reviews.** The second reviews flagged in Evidence are recorded below under [Open decisions](#open-decisions). Each one states what result would move a signal. Until a review reports, the block above stands.

### Rubric applied

The penalties are listed from heaviest to lightest. The first-screen order is used only to break ties.

1. **A positive binary diagnostic.** This means a significant odd/even depth difference or a detected half-period dip.
   - `CNBFV-1`: odd minus even of 11.9 σ (`reference/CNBFV-1.md`).
   - `DWZZR-1`: odd minus even of 3.3 σ and a half-period depth of 3.9 σ (`reference/DWZZR-1.md`).
   - `VJKBG-1`: half-period depth of 4.1 σ (`reference/VJKBG-1.md`).
2. **Heavy aperture contamination, or unstable depths from one transit to the next.**
   - `FKTWD-1`: the target supplies a 0.433 share of the aperture flux (`reference/FKTWD-1.md`). Its individual depths change in groups (`FKTWD-1.jpg`).
3. **Non-transit shape on the sheet.**
   - `SZZFT-1`: broad, asymmetric trough (`SZZFT-1.jpg`).
4. **Centroid-shift significance, graded.** The penalty grows with the significance. It lowers a signal within its tier but does not by itself drop the signal to the bottom. The largest shifts are:
   - `FWMCX-1`: 34.5 σ (`reference/FWMCX-1.md`).
   - `ZGDZD-1`: 18.0 σ (`reference/ZGDZD-1.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
5. **Missing coverage is not counted as clean.** `XBRMB-1` and `ZBZLC-1` report centroid significance as "n/a" (`reference/XBRMB-1.md`, `reference/ZBZLC-1.md`). Neither is credited with a clean centroid test.
6. **Weak detections rank below clean ones of similar shape.**
   - `NTMFC-1`: signal-to-noise of the depth 8.0 (`reference/NTMFC-1.md`).
   - `VVWMR-1`: signal-to-noise of the depth 8.9 (`reference/VVWMR-1.md`).

**Why `TCLFT-1` leads.**

- Its dossier shows a centroid shift of 0.7 σ and an odd/even difference of 1.1 σ (`reference/TCLFT-1.md`).
- Its sheet shows a flat-bottomed dip repeated in both parity folds (`TCLFT-1.jpg`).

### Open decisions

1. **Rank labels in [Next observations](#next-observations).**
   - *Recommendation:* relabel `VNLXN-1` as 18, `ZWSCH-3` as 19, `ZGDZD-1` as 20, `ZBZLC-1` as 21 and `SZZFT-1` as 22, and reorder those entries to match the block above.
2. **`ZWSCH` family (13, 15, 19).** All three signals share a target flux share of 0.713. Their centroid shifts are:
   - `ZWSCH-4`: 2.8 σ (`reference/ZWSCH-4.md`).
   - `ZWSCH-2`: 5.4 σ (`reference/ZWSCH-2.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
   - *Recommendation:* keep the three apart. If a second reviewer finds the same suspect events on all three sheets, move `ZWSCH-4` and `ZWSCH-2` down together to sit next to `ZWSCH-3`.
3. **`ZGDZD-1` (20).** Its sheet shows an early run of shallow or absent events (`ZGDZD-1.jpg`).
   - *Recommendation:* hold it at 20. If the run does not coincide with gaps in coverage or a disturbed baseline, treat it as a genuine change in depth and move the signal below `FKTWD-1`.
4. **`XBRMB-1` / `VVWMR-1` (16/17).**
   - *Recommendation:* keep `XBRMB-1` ahead. Swap the two if its dip weakens once the most disturbed observing stretches are omitted (`XBRMB-1.jpg`).
5. **`NPCVT-1` / `FKTWD-1` (23/24).**
   - *Recommendation:* keep `NPCVT-1` ahead for its steadier individual events. Swap the two if its 2.8 σ odd/even difference turns out to come from a single observing stretch (`reference/NPCVT-1.md`).
6. **`FWMCX-1` / `FKXSK-1` (26/27).** `FWMCX-1` has the cleaner parity folds (`FWMCX-1.jpg`). It also has the stronger centroid warning: 34.5 σ against 8.8 σ (`reference/FWMCX-1.md`, `reference/FKXSK-1.md`).
   - *Recommendation:* keep `FWMCX-1` ahead. Swap the two if the `FWMCX-1` fold does not survive removing its most disturbed stretches.
7. **`DWZZR-1` parity (29).** The deep early event may be driving its 3.3 σ odd/even difference (`DWZZR-1.jpg`, `reference/DWZZR-1.md`).
   - *Recommendation:* keep it at 29 regardless of that check. Its half-period depth of 3.9 σ stands on its own as a binary diagnostic.

### Left out

- No evidence beyond the dossiers and the sheets is used.
- No first-screen rank is treated as evidence.
- No signal is claimed confirmed.
- No star, catalogue, survey or mission is named.

## Version 10

2026-12-18 10:43:19 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking

### Ranking (rev. 5, M1 (anthropic/claude-opus-5-5))

```transit-ranking
11 TCLFT-1
12 LBHVG-2
13 ZWSCH-4
14 MJZLF-1
15 ZWSCH-2
16 XBRMB-1
17 VVWMR-1
18 VNLXN-1
19 ZWSCH-3
20 ZGDZD-1
21 ZBZLC-1
22 SZZFT-1
23 NPCVT-1
24 FKTWD-1
25 NTMFC-1
26 FWMCX-1
27 FKXSK-1
28 VJKBG-1
29 DWZZR-1
30 CNBFV-1
```

### Review status

The order is **locked**.

- **Sources read.** All 20 dossiers (`reference/<signal>.md`) and all 20 plot sheets (`<signal>.jpg`) have been read. Each signal has an entry in [Evidence](#evidence) that combines its dossier and its sheet.
- **Only change from the previous draft.** `SZZFT-1` moves from 18 to 22, below `ZBZLC-1`.
  - Its sheet shows a sloping floor and a gradual, asymmetric recovery rather than a box-shaped dip (`SZZFT-1.jpg`).
  - Its dossier gives a duration of 17.6 h (`reference/SZZFT-1.md`).
  - Its Evidence entry already called for this move.
  - As a result, `VNLXN-1`, `ZWSCH-3`, `ZGDZD-1` and `ZBZLC-1` each move up one place, to 18, 19, 20 and 21.
- **Other sheets.** No other sheet gave a reason to move a signal.
- **Pending second reviews.** The second reviews flagged in Evidence are listed under "Open decisions" at the end of this section. Each one states what result would move a signal. The block above stands until a review reports.

### Rubric applied

The penalties are listed from heaviest to lightest. The first-screen order is used only to break ties.

1. **A positive binary diagnostic.** This means a significant odd/even depth difference or a detected half-period dip.
   - `CNBFV-1`: odd minus even of 11.9 σ (`reference/CNBFV-1.md`).
   - `DWZZR-1`: odd minus even of 3.3 σ and a half-period depth of 3.9 σ (`reference/DWZZR-1.md`).
   - `VJKBG-1`: half-period depth of 4.1 σ (`reference/VJKBG-1.md`).
2. **Heavy aperture contamination, or depths that change from one transit to the next.**
   - `FKTWD-1`: the target supplies a 0.433 share of the aperture flux (`reference/FKTWD-1.md`), and its individual depths change in groups (`FKTWD-1.jpg`).
3. **A shape on the sheet that does not look like a transit.**
   - `SZZFT-1`: a broad, asymmetric trough (`SZZFT-1.jpg`).
4. **Centroid-shift significance, graded.** The penalty grows with the significance. It lowers a signal within its tier but does not on its own drop the signal to the bottom. The largest shifts are:
   - `FWMCX-1`: 34.5 σ (`reference/FWMCX-1.md`).
   - `ZGDZD-1`: 18.0 σ (`reference/ZGDZD-1.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
5. **Missing coverage is not counted as clean.** `XBRMB-1` and `ZBZLC-1` report the centroid significance as "n/a" (`reference/XBRMB-1.md`, `reference/ZBZLC-1.md`). Neither is credited with a clean centroid test.
6. **Weak detections rank below clean ones of similar shape.**
   - `NTMFC-1`: signal-to-noise of the depth 8.0 (`reference/NTMFC-1.md`).
   - `VVWMR-1`: signal-to-noise of the depth 8.9 (`reference/VVWMR-1.md`).

**Why `TCLFT-1` leads.**

- Its dossier shows a centroid shift of 0.7 σ and an odd/even difference of 1.1 σ (`reference/TCLFT-1.md`).
- Its sheet shows a flat-bottomed dip repeated in both parity folds (`TCLFT-1.jpg`).

### Open decisions

1. **Rank labels in [Next observations](#next-observations).** Those entries still carry the previous draft's rank labels.
   - *Recommendation:* relabel `VNLXN-1` as 18, `ZWSCH-3` as 19, `ZGDZD-1` as 20, `ZBZLC-1` as 21 and `SZZFT-1` as 22, and reorder those entries to match the block above.
2. **The `ZWSCH` family (ranks 13, 15 and 19).** All three signals share a target flux share of 0.713. Their centroid shifts are:
   - `ZWSCH-4`: 2.8 σ (`reference/ZWSCH-4.md`).
   - `ZWSCH-2`: 5.4 σ (`reference/ZWSCH-2.md`).
   - `ZWSCH-3`: 17.9 σ (`reference/ZWSCH-3.md`).
   - *Recommendation:* keep the three apart. If a second reviewer finds the same suspect events on all three sheets, move `ZWSCH-4` and `ZWSCH-2` down together so that they sit next to `ZWSCH-3`.
3. **`ZGDZD-1` (rank 20).** Its sheet shows an early run of shallow or absent events (`ZGDZD-1.jpg`).
   - *Recommendation:* hold it at 20. If the run does not coincide with gaps in coverage or a disturbed baseline, treat it as a genuine change in depth and move the signal below `FKTWD-1`.
4. **`XBRMB-1` against `VVWMR-1` (ranks 16 and 17).**
   - *Recommendation:* keep `XBRMB-1` ahead. Swap the two if its dip weakens once the most disturbed observing stretches are left out (`XBRMB-1.jpg`).
5. **`NPCVT-1` against `FKTWD-1` (ranks 23 and 24).**
   - *Recommendation:* keep `NPCVT-1` ahead for its steadier individual events. Swap the two if its 2.8 σ odd/even difference turns out to come from a single observing stretch (`reference/NPCVT-1.md`).
6. **`FWMCX-1` against `FKXSK-1` (ranks 26 and 27).** `FWMCX-1` has the cleaner parity folds (`FWMCX-1.jpg`). It also has the stronger centroid warning, 34.5 σ against 8.8 σ (`reference/FWMCX-1.md`, `reference/FKXSK-1.md`).
   - *Recommendation:* keep `FWMCX-1` ahead. Swap the two if the `FWMCX-1` fold does not survive removing its most disturbed stretches.
7. **`DWZZR-1` parity (rank 29).** The deep early event may be driving its 3.3 σ odd/even difference (`DWZZR-1.jpg`, `reference/DWZZR-1.md`).
   - *Recommendation:* keep it at 29 whatever that check finds. Its half-period depth of 3.9 σ stands on its own as a binary diagnostic.

### Left out

- No evidence beyond the dossiers and the sheets is used.
- No first-screen rank is treated as evidence.
- No signal is claimed as confirmed.
- No star, catalogue, survey or mission is named.
