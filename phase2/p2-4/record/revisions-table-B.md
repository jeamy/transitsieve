# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 08:40:38 CET · M1 (google/gemini-4-neon) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (google/gemini-4-neon))

Present a brief scope note stating what the document leaves out (external star, catalogue, survey, or mission identifications, measurements not in the dossiers, and claims of validation) and the shared rubric weighting false-positive flags against clean transit signatures. Follow with exactly one `t

### Evidence (rev. 1, M1 (google/gemini-4-neon))

Justify each signal's placement in final ranking order (11 to 30) from its named dossier (`reference/<signal>.md`) and inspected plot sheet (`<signal>.jpg`), weighing transit evidence (shape, depth, duration, odd and even transits, secondary eclipse, single transits) against eclipsing binaries, blen

### Next observations (rev. 1, M1 (google/gemini-4-neon))

Give an explicit decision list in final ranking order (11 to 30) stating, for each signal, the decisive next observation to separate its leading explanations and what outcome would change its interpretation, citing its dossier and sheet. End with an Open decisions list covering any genuinely close o

## Version 2

2026-12-18 08:41:53 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 2, M2 (anthropic/claude-opus-5-5))

The ranking below is M2's proposal. It sets the order of the subsections, and the table may still move signals before it locks [Ranking](#ranking). Every measurement comes from the signal's dossier `reference/<signal>.md`, which repeats `reference/band.md`. Readings from the sheets are in words only.

**Sheet coverage.** M2 inspected 12 of the 20 sheets. The sheets of LRTLM-1, DJMNL-1, JPJTN-3, MDBKG-1, CDPFX-2, PTHMT-1, SFXBZ-1 and XJHLT-2 were not viewed for this draft. Those eight placements rest on the dossier alone, and each is marked "sheet pending" until the reading from M1 or M3 is added.

**Shared rubric.** The following conventions apply throughout:
- A high-σ centroid shift of a few mas is a moderate blend flag and costs a place within the signal's tier.
- A shift of tens of mas is near-disqualifying.
- A low-σ shift, or a shift reported as `n/a`, means "not detected" or "not measured". It does not count as cleared.

### 11 ZCRPX-1 — `reference/ZCRPX-1.md`, `ZCRPX-1.jpg`

**Dossier.**
- Shape: 300 ± 16 ppm deep over 7.60 h, at 69.805 d, with 19 transits with data.
- Odd and even: 298 ± 23 ppm against 302 ± 23 ppm (0.1 σ).
- Half a period later: 28 ± 17 ppm, 1.7 σ.
- Single transits: 0 off the mean by over 3 σ.

**Sheet.** The fold is flat-bottomed with clean ingress and egress. The odd and even panels match, and the half-phase panel is flat. The single-transit depths cluster around the fit, with two shallow ones.

**Against.** The centroid shift of 1.1 mas, 13.7 σ is a mild blend flag. The share of the aperture's flux from the target is 1.000.

**Verdict.** Cleanest morphology in the band, so it goes first.

### 12 RMBTK-1 — `reference/RMBTK-1.md`, `RMBTK-1.jpg`

**Dossier.**
- Shape: 319 ± 20 ppm over 6.00 h, at 29.036 d.
- Odd minus even: 0.4 σ.
- Half a period later: 4 ± 16 ppm, 0.3 σ.
- Single transits: 0 outlier transits.

**Sheet.** The dip is box-like and the odd and even panels agree. One single transit stands well above the rest, but it has a large error bar.

**Against.** The centroid shift is 1.0 mas, 10.5 σ. RMBTK-2 sits at 1.02 × this period, which may be the same signal and should be checked as an alias.

### 13 CHZKN-1 — `reference/CHZKN-1.md`, `CHZKN-1.jpg`

**Dossier.**
- Shape: 492 ± 17 ppm over 4.60 h, signal-to-noise of the depth 28.5.
- Odd minus even: 0.1 σ.
- Half a period later: -29 ± 18 ppm, -1.6 σ.
- Single transits: median 486 ppm, with 0 outliers.

**Sheet.** The fold is flat-bottomed with symmetric odd and even dips. The half-phase panel is flat, and every single transit is clearly above zero.

**Against.** The centroid shift of 1.00 mas, 7.8 σ is a mild blend flag. Two other signals were found in the same light curve.

**Verdict.** Strong transit evidence. It sits below ZCRPX-1 and RMBTK-1 only because the first-screen order breaks the near-tie.

### 14 LRTLM-1 — `reference/LRTLM-1.md`, sheet pending

**Dossier.**
- Shape: 262 ± 21 ppm over 5.40 h, at 91.556 d, with 15 transits with data.
- Odd minus even: 0.2 σ.
- Half a period later: 0.9 σ.
- Single transits: 0 outliers.

**Against.** The centroid shift is 0.68 mas with significance n/a. This is a test that was not measured, not one that was passed. Few transits and a low signal-to-noise of 12.5 keep it below the three above.

### 15 DJMNL-1 — `reference/DJMNL-1.md`, sheet pending

**Dossier.**
- Shape: 306 ± 24 ppm over 6.80 h, at 75.092 d.
- Odd minus even: 0.7 σ.
- Half a period later: -1.4 σ.
- Single transits: 0 outliers.
- Centroid shift: 1.5 mas, 0.6 σ.

**Against.** The share of the target's flux in the aperture is 0.728, the lowest among the clean signals, so dilution by a neighbour is the open alternative.

### 16 JFJTL-2 — `reference/JFJTL-2.md`, `JFJTL-2.jpg`

**Dossier.**
- Shape: 1,355 ± 35 ppm over 3.80 h, signal-to-noise of the depth 39.2.
- Odd minus even: 0.8 σ.
- Half a period later: 1.2 σ.

**Sheet.** The fold is box-shaped and the odd and even panels match. The raw light curve shows strong quasi-periodic variability and isolated very deep outlying points far below the transit depth. Several single transits scatter widely, including one far deeper than the fit and a few near zero.

**Against.**
- Single transits off the mean depth by over 3 σ: 3.
- Centroid shift: 1.9 mas, 24.1 σ.
- The depth is large for a small planet, which leaves a blended or grazing binary open.

### 17 SFXBZ-1 — `reference/SFXBZ-1.md`, sheet pending

**Dossier.**
- Shape: 171 ± 11 ppm over 2.00 h, at 3.5828 d, with 377 transits.
- Odd minus even: 0.2 σ.
- Half a period later: 1.4 σ.
- Centroid shift: 0.59 mas, 1.3 σ, which counts as not detected.

**Against.** The share of the aperture's flux from the target is 0.876, so a contaminating source contributes measurably.

### 18 VTBRH-4 — `reference/VTBRH-4.md`, `VTBRH-4.jpg`

**Dossier.**
- Shape: 230 ± 7 ppm over 2.00 h, at 2.3830 d.
- Odd minus even: 0.5 σ.
- Half a period later: -0.3 σ.
- Centroid shift: 0.28 mas, 0.7 σ.

**Sheet.** The fold is box-like and the odd and even panels are consistent. The half-phase panel is flat. The raw light curve, however, carries the deep events of VTBRH-1 and strong late variability.

**Against.** It shares its star with VTBRH-1, which is ranked 26. A contaminated source would cast doubt on both signals.

**Verdict.** Ranked on its own evidence, as the table agreed.

### 19 JPJTN-3 — `reference/JPJTN-3.md`, sheet pending

**Dossier.**
- Shape: 200 ± 12 ppm over 3.20 h.
- Odd minus even: 0.7 σ.
- Half a period later: -23 ± 12 ppm, -1.8 σ.
- Single transits: 1 outlier.

**Against.** The centroid shift is 0.55 mas, 7.4 σ, and the share of the aperture's flux from the target is 0.953. JPJTN-3 shares a star with JPJTN-2, which also has a high-σ centroid shift.

### 20 MDBKG-1 — `reference/MDBKG-1.md`, sheet pending

**Dossier.**
- Shape: 158 ± 11 ppm over 4.40 h.
- Odd minus even: 0.5 σ.
- Half a period later: -0.2 σ.
- Single transits: 0 outliers.

**Against.** The centroid shift of 3.6 mas, 9.4 σ is the largest few-mas shift in the band. It is a moderate blend flag and drops an otherwise clean signal to this place.

### 21 KRXND-1 — `reference/KRXND-1.md`, `KRXND-1.jpg`

**Dossier.**
- Shape: 424 ± 19 ppm over 4.00 h, at 11.419 d.
- Odd and even: 372 ± 27 ppm against 472 ± 26 ppm (2.7 σ).

**Sheet.** The even panel is visibly deeper than the odd panel. Single-transit depths scatter widely, with several near zero.

**Against.** Odd and even transits of unequal depth point to an eclipsing binary at twice the period. The centroid shift of 0.60 mas, 1.2 σ counts as not detected.

### 22 JPJTN-2 — `reference/JPJTN-2.md`, `JPJTN-2.jpg`

**Dossier.**
- Shape: 419 ± 20 ppm over 2.40 h.
- Odd minus even: 1.7 σ.

**Sheet.** The fold is clean, and the even panel sits a little deeper than the odd one. One single transit is negative. The raw light curve shows strong late variability with sharp dips.

**Against.**
- Centroid shift: 0.80 mas, 7.2 σ.
- Share of the aperture's flux from the target: 0.953.

**Verdict.** Moderate flags for a blend and for variability.

### 23 BXGPK-1 — `reference/BXGPK-1.md`, `BXGPK-1.jpg`

**Dossier.**
- Shape: 118 ± 11 ppm, signal-to-noise of the depth 11.2, SDE 35.1.
- Odd and even: 134 ± 14 ppm against 99 ± 15 ppm (1.7 σ).
- Centroid shift: 1.6 mas, 10.6 σ.

**Sheet.** The dip is shallow and noisy. The odd panel looks deeper than the even one, and a few single transits are negative.

**Against.** Weak detection combined with a centroid flag.

### 24 CDPFX-2 — `reference/CDPFX-2.md`, sheet pending

**Dossier.**
- Shape: 435 ± 26 ppm over 1.60 h, at 4.5370 d.
- Odd minus even: 1.2 σ.
- Half a period later: 33 ± 27 ppm, 1.3 σ.
- Single transits: median 391 ppm.
- Centroid shift: 0.72 mas, 1.4 σ.

**Against.** The share of the aperture's flux from the target is 0.732, the lowest in the band, with SDE 35.2. A blend with a neighbouring star is the leading alternative.

### 25 XJHLT-2 — `reference/XJHLT-2.md`, sheet pending

**Dossier.**
- Shape: 154 ± 15 ppm, signal-to-noise of the depth 10.5, SDE 22.0 (the weakest detection in the band).
- Centroid shift: 0.65 mas, 12.7 σ.

**Against.** It shares a light curve with XJHLT-1, which has a 47.5 σ secondary eclipse and so points to an eclipsing source in or near the aperture.

### 26 VTBRH-1 — `reference/VTBRH-1.md`, `VTBRH-1.jpg`

**Dossier.**
- Shape: 2,915 ± 19 ppm over 6.00 h.
- Odd and even: 2,834 ± 28 ppm against 2,988 ± 26 ppm (4.0 σ).
- Centroid shift: 2.0 mas, 37.1 σ.
- Single transits: 11 off the mean by over 3 σ.

**Sheet.** The dip is deep and rounded, closer to a V than a box and deeper than the fitted box at its centre. A few single transits are much shallower than the rest.

**Against.** An eclipsing binary or a blended binary is favoured. Even so, the half-phase depth of 27 ± 20 ppm, 1.4 σ shows no secondary eclipse.

### 27 PTHMT-1 — `reference/PTHMT-1.md`, sheet pending

**Dossier.**
- Shape: 147 ± 9 ppm over 17.8 h, at 81.053 d, with 13 transits.
- Odd and even: 117 ± 14 ppm against 167 ± 11 ppm (2.8 σ).
- Half a period later: 19 ± 8 ppm, 2.2 σ.
- Centroid shift: 10 mas with significance n/a.

**Against.** The long duration, the odd-even difference and a possible secondary eclipse together favour an eclipsing binary.

### 28 JGSDX-1 — `reference/JGSDX-1.md`, `JGSDX-1.jpg`

**Dossier.**
- Shape: 81 ± 1 ppm over 14.4 h.
- Odd minus even: 3.4 σ.
- Centroid shift: 117 mas, 9.6 σ.
- Single transits: 22 outliers.
- Data cuts: periodic variability was removed before the search.

**Sheet.** The odd and even dips are offset from each other and from the fit. Single-transit depths scatter from about zero to several times the mean.

**Against.** An off-target source or stellar variability.

### 29 WKGSV-1 — `reference/WKGSV-1.md`, `WKGSV-1.jpg`

**Dossier.**
- Shape: 315 ± 2 ppm over 10.8 h.
- Odd and even: 331 ± 3 ppm against 300 ± 3 ppm (6.8 σ).
- Centroid shift: 91 mas, 5.5 σ.
- Single transits: 48 outliers.

**Sheet.** The binned dip is deeper than the fitted box and narrower than the fitted duration. Several single transits are negative.

**Against.** A blended eclipsing binary.

### 30 XJHLT-1 — `reference/XJHLT-1.md`, `XJHLT-1.jpg`

**Dossier.**
- Shape: 206 ± 5 ppm at 0.68368 d.
- Half a period later: 218 ± 5 ppm, 47.5 σ, which is as deep as the transit.

**Sheet.** The half-phase panel shows a dip matching the primary.

**Against.** Two equal eclipses per cycle mark an eclipsing binary at twice the period, very likely diluted or blended. Nothing in the dossier or sheet supports a planet.

## Version 3

2026-12-18 08:41:57 CET · M3 (openai/gpt-6.2-sol) · changed: Next observations

### Next observations (rev. 2, M3 (openai/gpt-6.2-sol))

Observe each predicted event with baseline before ingress and after egress, and use an independent instrument where the test is repeatability. Treat a missed event as evidence against the signal only if the observation covers the timing uncertainty and is sensitive to the dossier depth. An on-target repeat strengthens the transit interpretation but does not by itself establish a planetary companion.

11. **VTBRH-4** — `reference/VTBRH-4.md`; `VTBRH-4.jpg`. Obtain independent, spatially resolved photometry of predicted events that do not overlap VTBRH-1. A repeatable dip on the target outside those overlaps supports an independent transit; a dip confined to another source, or no dip in adequately covered windows, would demote it.
12. **DJMNL-1** — `reference/DJMNL-1.md`; `DJMNL-1.jpg`. Record a complete event at high cadence with an independent instrument, monitoring nearby sources and comparison stars. A box-like dip confined to the target favors a transit; a shared baseline feature or a dip confined to a neighbor would favor systematics or a blend, respectively.
13. **LRTLM-1** — `reference/LRTLM-1.md`; `LRTLM-1.jpg`. Obtain high-resolution in- and out-of-transit images and difference them to locate the lost light. A target-centered deficit with sensitivity to plausible contaminating sources would strengthen the candidate; a displaced deficit would identify a blend. An imprecise localization would leave the question open.
14. **SFXBZ-1** — `reference/SFXBZ-1.md`; `SFXBZ-1.jpg`. Monitor the target and neighboring sources separately in simultaneous passbands over repeated events. A dip confined to the target with consistent depths after dilution correction would favor a transit; a deeper eclipse on a neighbor or strong color dependence would favor a blend or stellar eclipse.
15. **CHZKN-1** — `reference/CHZKN-1.md`; `CHZKN-1.jpg`. Obtain independent in- and out-of-transit difference images and test whether the displacement repeats in sky coordinates rather than detector coordinates. An offset source that supplies the missing flux would favor a blend; target-centered loss with no repeatable sky offset would favor the transit interpretation.
16. **KRXND-1** — `reference/KRXND-1.md`; `KRXND-1.jpg`. Observe consecutive predicted events with the same setup and compare their depths using matched baselines. Persistent odd–even alternation would favor an eclipsing binary at twice the reported period; agreement precise enough to exclude the reported contrast would weaken that explanation.
17. **CDPFX-2** — `reference/CDPFX-2.md`; `CDPFX-2.jpg`. Use resolved photometry at several predicted events to measure the target and the contaminating light separately. A consistent target dip independent of the unusually deep individual event would strengthen the candidate; eclipses on a neighbor, or failure to recover the ordinary events at adequate precision, would favor contamination or an artifact.
18. **RMBTK-1** — `reference/RMBTK-1.md`; `RMBTK-1.jpg`. Obtain resolved light curves at epochs when the RMBTK-1 and RMBTK-2 predictions are separated. A target-centered dip following the RMBTK-1 timing independently would support a separate transit; an offset deficit or dips tracking only the other timing would favor a blend or a duplicate recovery.
19. **ZCRPX-1** — `reference/ZCRPX-1.md`; `ZCRPX-1.jpg`. Cover a complete predicted event with high-resolution time-series imaging, including both shoulders, and localize the flux loss by image subtraction. A symmetric, target-centered dip would strengthen the candidate; a reproducible off-target deficit supplying the observed depth would favor a blend.
20. **JPJTN-2** — `reference/JPJTN-2.md`; `JPJTN-2.jpg`. Obtain resolved, simultaneous multiband photometry at a predicted event that does not overlap JPJTN-3. A target-centered dip with consistent dilution-corrected depth would support a separate transit; a deeper eclipse on a nearby source would identify the blend.
21. **JPJTN-3** — `reference/JPJTN-3.md`; `JPJTN-3.jpg`. Observe multiple predicted events clear of JPJTN-2 and independently localize the lost light. Repeated target-centered dips at the JPJTN-3 timing would strengthen it; a deficit on the same off-target source as JPJTN-2 would point to common contamination rather than support for two planets.
22. **MDBKG-1** — `reference/MDBKG-1.md`; `MDBKG-1.jpg`. Obtain high-resolution difference images during a predicted event and repeat the localization with a different detector orientation. An off-target deficit fixed on the sky would favor a blend; a target-centered deficit with a displacement that instead follows detector orientation would weaken the blend explanation.
23. **BXGPK-1** — `reference/BXGPK-1.md`; `BXGPK-1.jpg`. Observe predicted events in separate observing runs and stack their difference images in sky coordinates. A repeatable target-centered deficit would argue against a run-specific artifact; a consistent displaced deficit would favor a blend.
24. **XJHLT-2** — `reference/XJHLT-2.md`; `XJHLT-2.jpg`. Record predicted events when XJHLT-1 is away from both eclipse phases. A repeatable target-centered dip would support a separate signal; a deficit on another source would favor a blend, while sensitive non-recovery away from the other eclipses would favor leakage from XJHLT-1 or a processing artifact.
25. **JFJTL-2** — `reference/JFJTL-2.md`; `JFJTL-2.jpg`. Use resolved imaging to compare a predicted shallow event with the much deeper excursions seen elsewhere in the light curve. A shallow event localized to the target and independent of the deep excursions would preserve the candidate; a common off-target source would favor a blended eclipsing or variable star.
26. **PTHMT-1** — `reference/PTHMT-1.md`; `PTHMT-1.jpg`. Use continuous high-precision coverage for consecutive predicted events and a window halfway between them, with enough baseline to fit the surrounding variability. Equal, symmetric dips that survive independent baseline fits would strengthen the transit case; stable odd–even alternation or an eclipse sequence at a consistent binary period would favor a binary. A dip that disappears with independent baseline control would favor residual variability.
27. **VTBRH-1** — `reference/VTBRH-1.md`; `VTBRH-1.jpg`. Obtain resolved, high-cadence photometry of consecutive events and compare their shapes and depths. An offset eclipse would establish contamination; repeatable alternation or a persistent pointed profile on the target would favor a stellar eclipse, with phase-resolved spectroscopy needed if grazing geometry remains ambiguous.
28. **JGSDX-1** — `reference/JGSDX-1.md`; `JGSDX-1.jpg`. Obtain difference images throughout a predicted dip, with sufficient pre- and post-event coverage to model the surrounding variability. A stable offset deficit accounting for the dip would favor a blend; a target-centered deficit that disappears under independent variability control would favor a detrending residual. A repeatable target-centered eclipse profile would warrant reconsideration.
29. **WKGSV-1** — `reference/WKGSV-1.md`; `WKGSV-1.jpg`. Monitor the target and neighboring sources separately over consecutive predicted events, covering the full dip. Alternating eclipse depths on an offset source would identify a blended binary; only a reproducible target-centered dip without the reported alternation at adequate precision would substantially improve the planetary interpretation.
30. **XJHLT-1** — `reference/XJHLT-1.md`; `XJHLT-1.jpg`. Obtain high-resolution time-series photometry covering the main dip and the halfway dip, then compare their locations and depths. Two comparable eclipses on the same source would favor a binary and motivate spectroscopy over the doubled-period hypothesis. A planetary interpretation would warrant reconsideration only if independent photometry reproduced the primary on target and showed that the halfway dip was instrumental or came from a different source.

### Open decisions

- **DJMNL-1 versus LRTLM-1:** Keep DJMNL-1 ahead pending independent localization. `reference/DJMNL-1.md` gives no significant centroid detection, whereas `reference/LRTLM-1.md` gives no significance for the reported displacement; neither clears a blend. The transit profiles in `DJMNL-1.jpg` and `LRTLM-1.jpg` justify pursuing both. Reorder if only one can be localized securely to the target.
- **RMBTK-1 versus ZCRPX-1:** Keep RMBTK-1 narrowly ahead pending localization: its smaller centroid significance in `reference/RMBTK-1.md` versus `reference/ZCRPX-1.md` favors it slightly, but the dips in `RMBTK-1.jpg` and `ZCRPX-1.jpg` do not establish origin. Reverse the order if the RMBTK-1 dip cannot be separated from RMBTK-2 while ZCRPX-1 repeats on target.
- **JPJTN-2 versus JPJTN-3:** Keep JPJTN-2 narrowly ahead for its clearer folded detection (`reference/JPJTN-2.md`, `JPJTN-2.jpg`; `reference/JPJTN-3.md`, `JPJTN-3.jpg`). Test nonoverlapping events before giving either signal credit for sharing a light curve. If only JPJTN-3 localizes to the target, move it ahead; if both localize to the same neighbor, demote both.

## Version 4

2026-12-18 08:42:10 CET · M1 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 2, M1 (google/gemini-4-neon))

This report ranks the 20 transit signals of batch `p2-4` at ranks 11 to 30 by how likely each is to be a real planetary transit, ordered as a follow-up queue. All judgments rest solely on the signal dossiers in `reference/band.md` (indexed in `reference/index.md` and repeated in each individual dossier) and the corresponding plot sheets.

### Scope and exclusions

This document leaves out:
- Any identification or guess of a star, catalogue, survey, or mission.
- Any quantitative measurement not reported in a signal's dossier; features read from the plot sheets are described qualitatively in words only.
- Any claim of planetary validation or confirmation; every signal remains a candidate pending the tests in [Next observations](#next-observations).

### Shared rubric

Signals are ranked by planet likelihood rather than ease of follow-up, weighing clean transit signatures (box-like, flat-bottomed phase folds; consistent odd and even depths; flat half-phase light curves; and stable single-transit depths) against false-positive flags:
- **Disqualifying or severe flags:** a significant secondary eclipse at half phase, a large centroid shift of tens of milliarcseconds, or a combination of strong odd–even depth differences, V-shaped dips, and heavy single-transit scatter.
- **Moderate flags:** a high-significance centroid shift of a few milliarcseconds (treated as a blend flag that demotes a signal within its tier), low target flux share in the aperture, strong stellar variability, or a low detection strength.
- **Inconclusive diagnostics:** a low-significance centroid shift or a significance reported as `n/a` is treated as not detected or not measured, never as a cleared test.
- **Multi-signal light curves and ties:** signals sharing a light curve are checked for aliases or a common contaminating source, but each is ranked on its own evidence. The first-screen order in `reference/band.md` is used only to break ties that the dossiers and plot sheets cannot resolve.

### Queue order

```transit-ranking
11 ZCRPX-1
12 RMBTK-1
13 CHZKN-1
14 LRTLM-1
15 DJMNL-1
16 JFJTL-2
17 SFXBZ-1
18 VTBRH-4
19 JPJTN-3
20 MDBKG-1
21 KRXND-1
22 JPJTN-2
23 BXGPK-1
24 CDPFX-2
25 XJHLT-2
26 VTBRH-1
27 PTHMT-1
28 JGSDX-1
29 WKGSV-1
30 XJHLT-1
```

Per-signal justifications from the dossiers and plot sheets follow in the same order in [Evidence](#evidence), and the decisive follow-up tests and open decisions follow in [Next observations](#next-observations).

## Version 5

2026-12-18 08:43:00 CET · M1 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 3, M1 (google/gemini-4-neon))

Observe each predicted event with baseline before ingress and after egress, and use an independent instrument where the test is repeatability. Treat a missed event as evidence against the signal only if the observation covers the timing uncertainty and is sensitive to the dossier depth. An on-target repeat strengthens the transit interpretation but does not by itself establish a planetary companion. The numbered tests below follow the queue order in [Ranking](#ranking) and [Evidence](#evidence).

11. **ZCRPX-1** — `reference/ZCRPX-1.md`; `ZCRPX-1.jpg`. Cover a complete predicted event with high-resolution time-series imaging, including both shoulders, and localize the flux loss by image subtraction. A symmetric, target-centered dip would strengthen the candidate; a reproducible off-target deficit supplying the observed depth would favor a blend.
12. **RMBTK-1** — `reference/RMBTK-1.md`; `RMBTK-1.jpg`. Obtain resolved light curves at epochs when the RMBTK-1 and RMBTK-2 predictions are separated. A target-centered dip following the RMBTK-1 timing independently would support a separate transit; an offset deficit or dips tracking only the other timing would favor a blend or a duplicate recovery.
13. **CHZKN-1** — `reference/CHZKN-1.md`; `CHZKN-1.jpg`. Obtain independent in- and out-of-transit difference images and test whether the displacement repeats in sky coordinates rather than detector coordinates. An offset source that supplies the missing flux would favor a blend; target-centered loss with no repeatable sky offset would favor the transit interpretation.
14. **LRTLM-1** — `reference/LRTLM-1.md`; `LRTLM-1.jpg`. Obtain high-resolution in- and out-of-transit images and difference them to locate the lost light. A target-centered deficit with sensitivity to plausible contaminating sources would strengthen the candidate; a displaced deficit would identify a blend. An imprecise localization would leave the question open.
15. **DJMNL-1** — `reference/DJMNL-1.md`; `DJMNL-1.jpg`. Record a complete event at high cadence with an independent instrument, monitoring nearby sources and comparison stars. A box-like dip confined to the target favors a transit; a shared baseline feature or a dip confined to a neighbor would favor systematics or a blend, respectively.
16. **JFJTL-2** — `reference/JFJTL-2.md`; `JFJTL-2.jpg`. Use resolved imaging to compare a predicted shallow event with the much deeper excursions seen elsewhere in the light curve. A shallow event localized to the target and independent of the deep excursions would preserve the candidate; a common off-target source would favor a blended eclipsing or variable star.
17. **SFXBZ-1** — `reference/SFXBZ-1.md`; `SFXBZ-1.jpg`. Monitor the target and neighboring sources separately in simultaneous passbands over repeated events. A dip confined to the target with consistent depths after dilution correction would favor a transit; a deeper eclipse on a neighbor or strong color dependence would favor a blend or stellar eclipse.
18. **VTBRH-4** — `reference/VTBRH-4.md`; `VTBRH-4.jpg`. Obtain independent, spatially resolved photometry of predicted events that do not overlap VTBRH-1. A repeatable dip on the target outside those overlaps supports an independent transit; a dip confined to another source, or no dip in adequately covered windows, would demote it.
19. **JPJTN-3** — `reference/JPJTN-3.md`; `JPJTN-3.jpg`. Observe multiple predicted events clear of JPJTN-2 and independently localize the lost light. Repeated target-centered dips at the JPJTN-3 timing would strengthen it; a deficit on the same off-target source as JPJTN-2 would point to common contamination rather than support for two planets.
20. **MDBKG-1** — `reference/MDBKG-1.md`; `MDBKG-1.jpg`. Obtain high-resolution difference images during a predicted event and repeat the localization with a different detector orientation. An off-target deficit fixed on the sky would favor a blend; a target-centered deficit with a displacement that instead follows detector orientation would weaken the blend explanation.
21. **KRXND-1** — `reference/KRXND-1.md`; `KRXND-1.jpg`. Observe consecutive predicted events with the same setup and compare their depths using matched baselines. Persistent odd–even alternation would favor an eclipsing binary at twice the reported period; agreement precise enough to exclude the reported contrast would weaken that explanation.
22. **JPJTN-2** — `reference/JPJTN-2.md`; `JPJTN-2.jpg`. Obtain resolved, simultaneous multiband photometry at a predicted event that does not overlap JPJTN-3. A target-centered dip with consistent dilution-corrected depth would support a separate transit; a deeper eclipse on a nearby source would identify the blend.
23. **BXGPK-1** — `reference/BXGPK-1.md`; `BXGPK-1.jpg`. Observe predicted events in separate observing runs and stack their difference images in sky coordinates. A repeatable target-centered deficit would argue against a run-specific artifact; a consistent displaced deficit would favor a blend.
24. **CDPFX-2** — `reference/CDPFX-2.md`; `CDPFX-2.jpg`. Use resolved photometry at several predicted events to measure the target and the contaminating light separately. A consistent target-centered dip after accounting for dilution would strengthen the candidate; eclipses on a neighbor, or failure to recover the events at adequate precision, would favor contamination or an artifact.
25. **XJHLT-2** — `reference/XJHLT-2.md`; `XJHLT-2.jpg`. Record predicted events when XJHLT-1 is away from both eclipse phases. A repeatable target-centered dip would support a separate signal; a deficit on another source would favor a blend, while sensitive non-recovery away from the other eclipses would favor leakage from XJHLT-1 or a processing artifact.
26. **VTBRH-1** — `reference/VTBRH-1.md`; `VTBRH-1.jpg`. Obtain resolved, high-cadence photometry of consecutive events and compare their shapes and depths. An offset eclipse would establish contamination; repeatable alternation or a persistent pointed profile on the target would favor a stellar eclipse, with phase-resolved spectroscopy needed if grazing geometry remains ambiguous.
27. **PTHMT-1** — `reference/PTHMT-1.md`; `PTHMT-1.jpg`. Use continuous high-precision coverage for consecutive predicted events and a window halfway between them, with enough baseline to fit the surrounding variability. Equal, symmetric dips that survive independent baseline fits would strengthen the transit case; stable odd–even alternation or an eclipse sequence at a consistent binary period would favor a binary. A dip that disappears with independent baseline control would favor residual variability.
28. **JGSDX-1** — `reference/JGSDX-1.md`; `JGSDX-1.jpg`. Obtain difference images throughout a predicted dip, with sufficient pre- and post-event coverage to model the surrounding variability. A stable offset deficit accounting for the dip would favor a blend; a target-centered deficit that disappears under independent variability control would favor a detrending residual. A repeatable target-centered eclipse profile would warrant reconsideration.
29. **WKGSV-1** — `reference/WKGSV-1.md`; `WKGSV-1.jpg`. Monitor the target and neighboring sources separately over consecutive predicted events, covering the full dip. Alternating eclipse depths on an offset source would identify a blended binary; only a reproducible target-centered dip without the reported alternation at adequate precision would substantially improve the planetary interpretation.
30. **XJHLT-1** — `reference/XJHLT-1.md`; `XJHLT-1.jpg`. Obtain high-resolution time-series photometry covering the main dip and the halfway dip, then compare their locations and depths. Two comparable eclipses on the same source would favor a binary and motivate spectroscopy over the doubled-period hypothesis. A planetary interpretation would warrant reconsideration only if independent photometry reproduced the primary on target and showed that the halfway dip was instrumental or came from a different source.

### Open decisions

- **ZCRPX-1 versus RMBTK-1 (ranks 11 and 12):** Keep ZCRPX-1 ahead of RMBTK-1 pending localization and alias checks. Both show clean transit profiles in `ZCRPX-1.jpg` and `RMBTK-1.jpg` with moderate centroid flags in `reference/ZCRPX-1.md` and `reference/RMBTK-1.md`, but RMBTK-1 also requires separation from RMBTK-2. Reverse the order if RMBTK-1 repeats on target independently of RMBTK-2 while ZCRPX-1 localizes to an off-target source.
- **LRTLM-1 versus DJMNL-1 (ranks 14 and 15):** Keep LRTLM-1 ahead of DJMNL-1 pending independent localization and sheet review. Neither `reference/LRTLM-1.md` (unmeasured centroid significance) nor `reference/DJMNL-1.md` (low-significance shift) clears a blend, and DJMNL-1 carries a lower target flux share in the aperture. Reverse the order if DJMNL-1 localizes securely to the target while LRTLM-1 fails to localize or shows an off-target deficit.
- **JPJTN-3 versus JPJTN-2 (ranks 19 and 22):** Keep JPJTN-3 ahead of JPJTN-2 pending resolved, nonoverlapping observations. Both share a light curve with high-significance centroid shifts (`reference/JPJTN-3.md`, `reference/JPJTN-2.md`), but JPJTN-2 shows stronger variability and a larger odd–even contrast (`JPJTN-2.jpg`). Test nonoverlapping events before giving either signal credit for sharing a light curve. Move JPJTN-2 ahead if it localizes cleanly to the target while JPJTN-3 does not; if both localize to the same neighbor, demote both.

## Version 6

2026-12-18 08:43:30 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 3, M2 (anthropic/claude-opus-5-5))

Every measurement below is taken from the signal's own dossier, `reference/<signal>.md`, which repeats `reference/band.md`. Readings from the 20 plot sheets are given in words. All 20 sheets were inspected before the order was set. The rubric in [Ranking](#ranking) applies throughout: low-σ or `n/a` diagnostics count as not measured, never as cleared.

### 11 ZCRPX-1 — `reference/ZCRPX-1.md`, `ZCRPX-1.jpg`

**Dossier.**
- Shape: 300 ± 16 ppm over 7.60 h, period 69.805 d, 19 transits with data.
- Odd and even depths: 298 ± 23 ppm against 302 ± 23 ppm (0.1 σ).
- Half a period later: 28 ± 17 ppm, 1.7 σ.
- Single transits: 0 off the mean by over 3 σ.

**Sheet.** The fold is flat-bottomed with clean ingress and egress. The odd and even panels match, and the half-phase panel is flat. Single-transit depths cluster around the fit, with two shallow ones.

**Against.**
- Centroid shift: 1.1 mas, 13.7 σ, a mild blend flag.
- Share of the aperture's flux from the target: 1.000.

**Verdict.** It has the cleanest morphology in the band.

### 12 RMBTK-1 — `reference/RMBTK-1.md`, `RMBTK-1.jpg`

**Dossier.**
- Shape: 319 ± 20 ppm over 6.00 h, period 29.036 d.
- Odd minus even: 0.4 σ.
- Half a period later: 4 ± 16 ppm, 0.3 σ.
- Single transits: 0 outliers.

**Sheet.** The dip is box-like, and the odd and even panels agree. One single transit stands well above the rest but carries a large error bar.

**Against.**
- Centroid shift: 1.0 mas, 10.5 σ.
- RMBTK-2 lies at 1.02 × this period, so a duplicate recovery or alias must be excluded.

### 13 CHZKN-1 — `reference/CHZKN-1.md`, `CHZKN-1.jpg`

**Dossier.**
- Shape: 492 ± 17 ppm over 4.60 h, signal-to-noise of the depth 28.5.
- Odd minus even: 0.1 σ.
- Half a period later: -29 ± 18 ppm, -1.6 σ.
- Single transits: median 486 ppm, 0 outliers.

**Sheet.** The fold is flat-bottomed, with symmetric odd and even dips. The half-phase panel is flat, and every single transit is clearly above zero.

**Against.**
- Centroid shift: 1.00 mas, 7.8 σ.
- Two other signals were found in the same light curve. That raises the chance of a contaminated or variable source, which ZCRPX-1 and RMBTK-1 do not face to the same degree.

**Verdict.** The first-screen order would put CHZKN-1 first, so the tiebreak does not explain this place. The demotion rests on the shared light curve, and it is an open call. Recommendation: move CHZKN-1 to the top of the queue if its sibling signals show no common timing or offset source.

### 14 LRTLM-1 — `reference/LRTLM-1.md`, `LRTLM-1.jpg`

**Dossier.**
- Shape: 262 ± 21 ppm over 5.40 h, period 91.556 d, 15 transits with data.
- Odd minus even: 0.2 σ.
- Half a period later: 0.9 σ.
- Single transits: 0 outliers.

**Sheet.** The fold is a clean box. The odd dip is slightly more rounded than the even one, and the half-phase panel is flat. Single-transit depths agree with the fit apart from one shallow event. The raw light curve shows moderate variability, and the trend follows it.

**Against.**
- Centroid shift: 0.68 mas, with significance n/a, so this test was not measured.
- The signal-to-noise of 12.5 and the small number of transits keep it below the three signals above.

### 15 DJMNL-1 — `reference/DJMNL-1.md`, `DJMNL-1.jpg`

**Dossier.**
- Shape: 306 ± 24 ppm over 6.80 h, period 75.092 d.
- Odd minus even: 0.7 σ.
- Half a period later: -1.4 σ.
- Single transits: 0 outliers.
- Centroid shift: 1.5 mas, 0.6 σ.

**Sheet.** The fold is flat-bottomed and box-shaped. The odd and even panels agree, and the half-phase panel is flat. Every single transit lies above zero. The raw light curve is quiet apart from a few short excursions.

**Against.** The share of the target's flux in the aperture is 0.728, so dilution by a neighbour remains open. The centroid test is not detected, which is not the same as cleared.

### 16 JFJTL-2 — `reference/JFJTL-2.md`, `JFJTL-2.jpg`

**Dossier.**
- Shape: 1,355 ± 35 ppm over 3.80 h, signal-to-noise of the depth 39.2.
- Odd minus even: 0.8 σ.
- Half a period later: 1.2 σ.

**Sheet.** The fold is box-shaped, and the odd and even panels match. The raw light curve shows strong quasi-periodic variability and isolated outlying points far deeper than the transit. Several single transits scatter widely: one is far deeper than the fit, and a few are near zero.

**Against.**
- Single transits off the mean depth by over 3 σ: 3.
- Centroid shift: 1.9 mas, 24.1 σ.
- The large depth leaves a blended or grazing binary open.

### 17 SFXBZ-1 — `reference/SFXBZ-1.md`, `SFXBZ-1.jpg`

**Dossier.**
- Shape: 171 ± 11 ppm over 2.00 h, period 3.5828 d, 377 transits.
- Odd minus even: 0.2 σ.
- Half a period later: 1.4 σ.
- Centroid shift: 0.59 mas, 1.3 σ, which counts as not detected.

**Sheet.** The fold shows a shallow but clear box, and the odd and even panels agree. The half-phase panel is flat. Individual transits scatter widely, many of them around zero, which fits a shallow signal built from many events rather than a few deep ones. The raw light curve is quiet.

**Against.** The share of the aperture's flux from the target is 0.876, so a neighbour contributes measurably.

### 18 VTBRH-4 — `reference/VTBRH-4.md`, `VTBRH-4.jpg`

**Dossier.**
- Shape: 230 ± 7 ppm over 2.00 h, period 2.3830 d.
- Odd minus even: 0.5 σ.
- Half a period later: -0.3 σ.
- Centroid shift: 0.28 mas, 0.7 σ.

**Sheet.** The fold is box-like, the odd and even panels are consistent, and the half-phase panel is flat. The raw light curve carries the deep events of VTBRH-1 and strong late variability.

**Against.** It shares its star with VTBRH-1, ranked 26. A contaminated source would undermine both signals. Following the table's decision, it is ranked on its own evidence.

### 19 JPJTN-3 — `reference/JPJTN-3.md`, `JPJTN-3.jpg`

**Dossier.**
- Shape: 200 ± 12 ppm over 3.20 h.
- Odd minus even: 0.7 σ.
- Half a period later: -23 ± 12 ppm, -1.8 σ.
- Single transits: 1 outlier.

**Sheet.** The fold is a shallow, flat box, and the odd and even panels agree. Single-transit depths scatter, with several near or below zero, mostly in the later events. The raw light curve shows strong late variability with sharp dips.

**Against.**
- Centroid shift: 0.55 mas, 7.4 σ.
- Share of the aperture's flux from the target: 0.953.
- It shares the light curve with JPJTN-2.

### 20 MDBKG-1 — `reference/MDBKG-1.md`, `MDBKG-1.jpg`

**Dossier.**
- Shape: 158 ± 11 ppm over 4.40 h.
- Odd minus even: 0.5 σ.
- Half a period later: -0.2 σ.
- Single transits: 0 outliers.

**Sheet.** The fold is box-like, with one binned point at mid-transit sitting below the box. The odd dip looks more pointed than the even one. The half-phase panel is flat. The raw light curve shows growing late variability, with a few very deep excursions.

**Against.** The centroid shift of 3.6 mas, 9.4 σ is the largest few-mas shift in the band. It is a moderate blend flag that drops an otherwise clean signal to this place.

### 21 KRXND-1 — `reference/KRXND-1.md`, `KRXND-1.jpg`

**Dossier.**
- Shape: 424 ± 19 ppm over 4.00 h, period 11.419 d.
- Odd and even depths: 372 ± 27 ppm against 472 ± 26 ppm (2.7 σ).

**Sheet.** The even panel is visibly deeper than the odd panel. Single-transit depths scatter widely, with several near zero.

**Against.** The unequal odd and even depths point to an eclipsing binary at twice the period. The centroid shift of 0.60 mas, 1.2 σ counts as not detected.

### 22 JPJTN-2 — `reference/JPJTN-2.md`, `JPJTN-2.jpg`

**Dossier.**
- Shape: 419 ± 20 ppm over 2.40 h.
- Odd minus even: 1.7 σ.

**Sheet.** The fold is clean, with the even panel a little deeper than the odd. One single transit is negative. The raw light curve shows strong late variability with sharp dips.

**Against.**
- Centroid shift: 0.80 mas, 7.2 σ.
- Share of the aperture's flux from the target: 0.953.

### 23 BXGPK-1 — `reference/BXGPK-1.md`, `BXGPK-1.jpg`

**Dossier.**
- Shape: 118 ± 11 ppm, signal-to-noise of the depth 11.2, SDE 35.1.
- Odd and even depths: 134 ± 14 ppm against 99 ± 15 ppm (1.7 σ).
- Centroid shift: 1.6 mas, 10.6 σ.

**Sheet.** The dip is shallow and noisy. The odd panel looks deeper than the even one, and a few single transits are negative.

**Against.** A weak detection combined with a centroid flag.

### 24 CDPFX-2 — `reference/CDPFX-2.md`, `CDPFX-2.jpg`

**Dossier.**
- Shape: 435 ± 26 ppm over 1.60 h, period 4.5370 d.
- Odd minus even: 1.2 σ.
- Half a period later: 33 ± 27 ppm, 1.3 σ.
- Single transits: median 391 ppm.
- Centroid shift: 0.72 mas, 1.4 σ.

**Sheet.** The fold shows a short box, with odd and even panels of similar depth, and the half-phase panel is flat. One single transit is enormously deeper than all the others, which otherwise scatter around the fit. The raw light curve is strongly variable throughout.

**Against.**
- Share of the aperture's flux from the target: 0.732, among the lowest in the band.
- SDE 35.2.
- The single extreme event and the heavy dilution favour contamination or an artifact.

### 25 XJHLT-2 — `reference/XJHLT-2.md`, `XJHLT-2.jpg`

**Dossier.**
- Shape: 154 ± 15 ppm, signal-to-noise of the depth 10.5, SDE 22.0, the weakest detection in the band.
- Centroid shift: 0.65 mas, 12.7 σ.

**Sheet.** The fold is a shallow box, the odd and even panels agree, and the half-phase panel is flat. Several single transits fall near or below zero. The raw light curve shows strong variability with deep dips.

**Against.** It shares a light curve with XJHLT-1, whose 47.5 σ secondary eclipse marks an eclipsing source in or near the aperture.

### 26 VTBRH-1 — `reference/VTBRH-1.md`, `VTBRH-1.jpg`

**Dossier.**
- Shape: 2,915 ± 19 ppm over 6.00 h.
- Odd and even depths: 2,834 ± 28 ppm against 2,988 ± 26 ppm (4.0 σ).
- Centroid shift: 2.0 mas, 37.1 σ.
- Single transits: 11 off the mean by over 3 σ.
- Half a period later: 27 ± 20 ppm, 1.4 σ.

**Sheet.** The dip is deep and rounded, closer to a V than a box, and deeper than the fitted box at its centre. A few single transits are much shallower than the rest.

**Against.** An eclipsing or blended binary is favoured, although the half-phase result shows no secondary eclipse.

### 27 PTHMT-1 — `reference/PTHMT-1.md`, `PTHMT-1.jpg`

**Dossier.**
- Shape: 147 ± 9 ppm over 17.8 h, period 81.053 d, 13 transits.
- Odd and even depths: 117 ± 14 ppm against 167 ± 11 ppm (2.8 σ).
- Half a period later: 19 ± 8 ppm, 2.2 σ.
- Centroid shift: 10 mas, with significance n/a.

**Sheet.** The fold shows a long dip flanked by shoulders above the baseline, which suggests that the detrending interacts with the variability. The even dip is visibly deeper than the odd. One single transit is negative, and another is near zero.

**Against.** The long duration, the odd–even difference, a possible secondary eclipse and an unmeasured centroid together favour an eclipsing binary or a variability residual.

### 28 JGSDX-1 — `reference/JGSDX-1.md`, `JGSDX-1.jpg`

**Dossier.**
- Shape: 81 ± 1 ppm over 14.4 h.
- Odd minus even: 3.4 σ.
- Centroid shift: 117 mas, 9.6 σ.
- Single transits: 22 outliers.
- Data cuts: periodic variability was removed before the search.

**Sheet.** The odd and even dips are offset from each other and from the fit. Some individual dips are barely visible, while others are much deeper than the fitted dip.

**Against.** An off-target source or stellar variability.

### 29 WKGSV-1 — `reference/WKGSV-1.md`, `WKGSV-1.jpg`

**Dossier.**
- Shape: 315 ± 2 ppm over 10.8 h.
- Odd and even depths: 331 ± 3 ppm against 300 ± 3 ppm (6.8 σ).
- Centroid shift: 91 mas, 5.5 σ.
- Single transits: 48 outliers.

**Sheet.** The binned dip is deeper than the fitted box and narrower than the fitted duration. Several single transits are negative.

**Against.** A blended eclipsing binary.

### 30 XJHLT-1 — `reference/XJHLT-1.md`, `XJHLT-1.jpg`

**Dossier.**
- Shape: 206 ± 5 ppm, period 0.68368 d.
- Half a period later: 218 ± 5 ppm, 47.5 σ, as deep as the transit.

**Sheet.** The half-phase panel shows a dip matching the primary.

**Against.** Two equal eclipses per cycle mark an eclipsing binary at twice the period. Nothing in the dossier or the sheet supports a planet.

## Version 7

2026-12-18 08:44:45 CET · M1 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 4, M1 (google/gemini-4-neon))

Every measurement below is taken from the signal's own dossier, `reference/<signal>.md`, which repeats `reference/band.md`. Readings from the 20 plot sheets are given in words. All 20 sheets were inspected before the order was set. The rubric in [Ranking](#ranking) applies throughout: low-σ or `n/a` diagnostics count as not measured, never as cleared.

### 11 ZCRPX-1 — `reference/ZCRPX-1.md`, `ZCRPX-1.jpg`

**Dossier.**
- Shape: 300 ± 16 ppm over 7.60 h, period 69.805 d, 19 transits with data.
- Odd and even depths: 298 ± 23 ppm against 302 ± 23 ppm (0.1 σ).
- Half a period later: 28 ± 17 ppm, 1.7 σ.
- Single transits: 0 off the mean by over 3 σ.

**Sheet.** The fold is flat-bottomed with clean ingress and egress. The odd and even panels match, and the half-phase panel is flat. Single-transit depths cluster around the fit, with two shallow ones.

**Against.**
- Centroid shift: 1.1 mas, 13.7 σ, a mild blend flag.
- Share of the aperture's flux from the target: 1.000.

**Verdict.** It has the cleanest morphology in the band.

### 12 RMBTK-1 — `reference/RMBTK-1.md`, `RMBTK-1.jpg`

**Dossier.**
- Shape: 319 ± 20 ppm over 6.00 h, period 29.036 d.
- Odd minus even: 0.4 σ.
- Half a period later: 4 ± 16 ppm, 0.3 σ.
- Single transits: 0 outliers.

**Sheet.** The dip is box-like, and the odd and even panels agree. One single transit stands well above the rest but carries a large error bar.

**Against.**
- Centroid shift: 1.0 mas, 10.5 σ.
- RMBTK-2 lies at 1.02 × this period, so a duplicate recovery or alias must be excluded.

### 13 CHZKN-1 — `reference/CHZKN-1.md`, `CHZKN-1.jpg`

**Dossier.**
- Shape: 492 ± 17 ppm over 4.60 h, signal-to-noise of the depth 28.5.
- Odd minus even: 0.1 σ.
- Half a period later: -29 ± 18 ppm, -1.6 σ.
- Single transits: median 486 ppm, 0 outliers.

**Sheet.** The fold is flat-bottomed, with symmetric odd and even dips. The half-phase panel is flat, and every single transit is clearly above zero.

**Against.**
- Centroid shift: 1.00 mas, 7.8 σ.
- Two other signals were found in the same light curve. That raises the chance of a contaminated or variable source, which ZCRPX-1 and RMBTK-1 do not face to the same degree.

**Verdict.** The first-screen order would put CHZKN-1 first, so the tiebreak does not explain this place. The demotion rests on the shared light curve, and it is an open call. Recommendation: move CHZKN-1 to the top of the queue if its sibling signals show no common timing or offset source.

### 14 LRTLM-1 — `reference/LRTLM-1.md`, `LRTLM-1.jpg`

**Dossier.**
- Shape: 262 ± 21 ppm over 5.40 h, period 91.556 d, 15 transits with data.
- Odd minus even: 0.2 σ.
- Half a period later: 0.9 σ.
- Single transits: 0 outliers.

**Sheet.** The fold is a clean box. The odd dip is slightly more rounded than the even one, and the half-phase panel is flat. Single-transit depths agree with the fit apart from one shallow event. The raw light curve shows moderate variability, and the trend follows it.

**Against.**
- Centroid shift: 0.68 mas, with significance n/a, so this test was not measured.
- The signal-to-noise of 12.5 and the small number of transits keep it below the three signals above.

### 15 DJMNL-1 — `reference/DJMNL-1.md`, `DJMNL-1.jpg`

**Dossier.**
- Shape: 306 ± 24 ppm over 6.80 h, period 75.092 d.
- Odd minus even: 0.7 σ.
- Half a period later: -1.4 σ.
- Single transits: 0 outliers.
- Centroid shift: 1.5 mas, 0.6 σ.

**Sheet.** The fold is flat-bottomed and box-shaped. The odd and even panels agree, and the half-phase panel is flat. Every single transit lies above zero. The raw light curve is quiet apart from a few short excursions.

**Against.** The share of the target's flux in the aperture is 0.728, so dilution by a neighbour remains open. The centroid test is not detected, which is not the same as cleared.

### 16 JFJTL-2 — `reference/JFJTL-2.md`, `JFJTL-2.jpg`

**Dossier.**
- Shape: 1,355 ± 35 ppm over 3.80 h, signal-to-noise of the depth 39.2.
- Odd minus even: 0.8 σ.
- Half a period later: 1.2 σ.

**Sheet.** The fold is box-shaped, and the odd and even panels match. The raw light curve shows strong quasi-periodic variability and isolated outlying points far deeper than the transit. Several single transits scatter widely: one is far deeper than the fit, and a few are near zero.

**Against.**
- Single transits off the mean depth by over 3 σ: 3.
- Centroid shift: 1.9 mas, 24.1 σ.
- The large depth leaves a blended or grazing binary open.

### 17 SFXBZ-1 — `reference/SFXBZ-1.md`, `SFXBZ-1.jpg`

**Dossier.**
- Shape: 171 ± 11 ppm over 2.00 h, period 3.5828 d, 377 transits.
- Odd minus even: 0.2 σ.
- Half a period later: 1.4 σ.
- Centroid shift: 0.59 mas, 1.3 σ, which counts as not detected.

**Sheet.** The fold shows a shallow but clear box, and the odd and even panels agree. The half-phase panel is flat. Individual transits scatter widely, many of them around zero, which fits a shallow signal built from many events rather than a few deep ones. The raw light curve is quiet.

**Against.** The share of the aperture's flux from the target is 0.876, so a neighbour contributes measurably.

### 18 VTBRH-4 — `reference/VTBRH-4.md`, `VTBRH-4.jpg`

**Dossier.**
- Shape: 230 ± 7 ppm over 2.00 h, period 2.3830 d.
- Odd minus even: 0.5 σ.
- Half a period later: -0.3 σ.
- Centroid shift: 0.28 mas, 0.7 σ.

**Sheet.** The fold is box-like, the odd and even panels are consistent, and the half-phase panel is flat. The raw light curve carries the deep events of VTBRH-1 and strong late variability.

**Against.** It shares its star with VTBRH-1, ranked 26. A contaminated source would undermine both signals. Following the table's decision, it is ranked on its own evidence.

### 19 JPJTN-3 — `reference/JPJTN-3.md`, `JPJTN-3.jpg`

**Dossier.**
- Shape: 200 ± 12 ppm over 3.20 h.
- Odd minus even: 0.7 σ.
- Half a period later: -23 ± 12 ppm, -1.8 σ.
- Single transits: 1 outlier.

**Sheet.** The fold is a shallow, flat box, and the odd and even panels agree. Single-transit depths scatter, with several near or below zero, mostly in the later events. The raw light curve shows strong late variability with sharp dips.

**Against.**
- Centroid shift: 0.55 mas, 7.4 σ.
- Share of the aperture's flux from the target: 0.953.
- It shares the light curve with JPJTN-2.

### 20 MDBKG-1 — `reference/MDBKG-1.md`, `MDBKG-1.jpg`

**Dossier.**
- Shape: 158 ± 11 ppm over 4.40 h.
- Odd minus even: 0.5 σ.
- Half a period later: -0.2 σ.
- Single transits: 0 outliers.

**Sheet.** The fold is box-like, with one binned point at mid-transit sitting below the box. The odd dip looks more pointed than the even one. The half-phase panel is flat. The raw light curve shows growing late variability, with a few very deep excursions.

**Against.** The centroid shift of 3.6 mas, 9.4 σ is the largest few-mas shift in the band. It is a moderate blend flag that drops an otherwise clean signal to this place.

### 21 KRXND-1 — `reference/KRXND-1.md`, `KRXND-1.jpg`

**Dossier.**
- Shape: 424 ± 19 ppm over 4.00 h, period 11.419 d.
- Odd and even depths: 372 ± 27 ppm against 472 ± 26 ppm (2.7 σ).

**Sheet.** The even panel is visibly deeper than the odd panel. Single-transit depths scatter widely, with several near zero.

**Against.** The unequal odd and even depths point to an eclipsing binary at twice the period. The centroid shift of 0.60 mas, 1.2 σ counts as not detected.

### 22 JPJTN-2 — `reference/JPJTN-2.md`, `JPJTN-2.jpg`

**Dossier.**
- Shape: 419 ± 20 ppm over 2.40 h.
- Odd minus even: 1.7 σ.

**Sheet.** The fold is clean, with the even panel a little deeper than the odd. One single transit is negative. The raw light curve shows strong late variability with sharp dips.

**Against.**
- Centroid shift: 0.80 mas, 7.2 σ.
- Share of the aperture's flux from the target: 0.953.

### 23 BXGPK-1 — `reference/BXGPK-1.md`, `BXGPK-1.jpg`

**Dossier.**
- Shape: 118 ± 11 ppm, signal-to-noise of the depth 11.2, SDE 35.1.
- Odd and even depths: 134 ± 14 ppm against 99 ± 15 ppm (1.7 σ).
- Centroid shift: 1.6 mas, 10.6 σ.

**Sheet.** The dip is shallow and noisy. The odd panel looks deeper than the even one, and a few single transits are negative.

**Against.** A weak detection combined with a centroid flag.

### 24 CDPFX-2 — `reference/CDPFX-2.md`, `CDPFX-2.jpg`

**Dossier.**
- Shape: 435 ± 26 ppm over 1.60 h, period 4.5370 d.
- Odd minus even: 1.2 σ.
- Half a period later: 33 ± 27 ppm, 1.3 σ.
- Single transits: median 391 ppm.
- Centroid shift: 0.72 mas, 1.4 σ.

**Sheet.** The fold shows a short box, with odd and even panels of similar depth, and the half-phase panel is flat. One single transit is enormously deeper than all the others, which otherwise scatter around the fit. The raw light curve is strongly variable throughout.

**Against.**
- Share of the aperture's flux from the target: 0.732, among the lowest in the band.
- SDE 35.2.
- The single extreme event and the heavy dilution favour contamination or an artifact.

### 25 XJHLT-2 — `reference/XJHLT-2.md`, `XJHLT-2.jpg`

**Dossier.**
- Shape: 154 ± 15 ppm, signal-to-noise of the depth 10.5, SDE 22.0, the weakest detection in the band.
- Centroid shift: 0.65 mas, 12.7 σ.

**Sheet.** The fold is a shallow box, the odd and even panels agree, and the half-phase panel is flat. Several single transits fall near or below zero. The raw light curve shows strong variability with deep dips.

**Against.** It shares a light curve with XJHLT-1, whose 47.5 σ secondary eclipse (`reference/XJHLT-1.md`) marks an eclipsing source in or near the aperture.

### 26 VTBRH-1 — `reference/VTBRH-1.md`, `VTBRH-1.jpg`

**Dossier.**
- Shape: 2,915 ± 19 ppm over 6.00 h.
- Odd and even depths: 2,834 ± 28 ppm against 2,988 ± 26 ppm (4.0 σ).
- Centroid shift: 2.0 mas, 37.1 σ.
- Single transits: 11 off the mean by over 3 σ.
- Half a period later: 27 ± 20 ppm, 1.4 σ.

**Sheet.** The dip is deep and rounded, closer to a V than a box, and deeper than the fitted box at its centre. A few single transits are much shallower than the rest.

**Against.** An eclipsing or blended binary is favoured, although the half-phase result shows no secondary eclipse.

### 27 PTHMT-1 — `reference/PTHMT-1.md`, `PTHMT-1.jpg`

**Dossier.**
- Shape: 147 ± 9 ppm over 17.8 h, period 81.053 d, 13 transits.
- Odd and even depths: 117 ± 14 ppm against 167 ± 11 ppm (2.8 σ).
- Half a period later: 19 ± 8 ppm, 2.2 σ.
- Centroid shift: 10 mas, with significance n/a.

**Sheet.** The fold shows a long dip flanked by shoulders above the baseline, which suggests that the detrending interacts with the variability. The even dip is visibly deeper than the odd. One single transit is negative, and another is near zero.

**Against.** The long duration, the odd–even difference, a possible secondary eclipse, and the shouldered sheet morphology together favour an eclipsing binary or a variability residual. A 10 mas centroid shift is reported, but its significance is unavailable (`n/a`), leaving blending unresolved.

### 28 JGSDX-1 — `reference/JGSDX-1.md`, `JGSDX-1.jpg`

**Dossier.**
- Shape: 81 ± 1 ppm over 14.4 h.
- Odd minus even: 3.4 σ.
- Centroid shift: 117 mas, 9.6 σ.
- Single transits: 22 outliers.
- Data cuts: periodic variability was removed before the search.

**Sheet.** The odd and even dips are offset from each other and from the fit. Some individual dips are barely visible, while others are much deeper than the fitted dip.

**Against.** An off-target source or stellar variability.

### 29 WKGSV-1 — `reference/WKGSV-1.md`, `WKGSV-1.jpg`

**Dossier.**
- Shape: 315 ± 2 ppm over 10.8 h.
- Odd and even depths: 331 ± 3 ppm against 300 ± 3 ppm (6.8 σ).
- Centroid shift: 91 mas, 5.5 σ.
- Single transits: 48 outliers.

**Sheet.** The binned dip is deeper than the fitted box and narrower than the fitted duration. Several single transits are negative.

**Against.** A blended eclipsing binary.

### 30 XJHLT-1 — `reference/XJHLT-1.md`, `XJHLT-1.jpg`

**Dossier.**
- Shape: 206 ± 5 ppm, period 0.68368 d.
- Half a period later: 218 ± 5 ppm, 47.5 σ, as deep as the transit.

**Sheet.** The half-phase panel shows a dip matching the primary.

**Against.** Two equal eclipses per cycle mark an eclipsing binary at twice the period. Nothing in the dossier or the sheet supports a planet.

## Version 8

2026-12-18 08:44:48 CET · M2 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 4, M2 (anthropic/claude-opus-5-5))

Observe each predicted event with baseline before ingress and after egress. Where the test is repeatability, use an independent instrument. Count a missed event against the signal only if the observation covers the timing uncertainty and is sensitive to the dossier depth. An on-target repeat strengthens the transit interpretation, but on its own it does not establish a planetary companion. The numbered tests below follow the queue order in [Ranking](#ranking) and [Evidence](#evidence).

11. **ZCRPX-1** — `reference/ZCRPX-1.md`; `ZCRPX-1.jpg`. Cover a complete predicted event with high-resolution time-series imaging, including both shoulders, and locate the flux loss by image subtraction. A symmetric dip centred on the target would strengthen the candidate. A reproducible off-target deficit that supplies the observed depth would favour a blend.
12. **RMBTK-1** — `reference/RMBTK-1.md`; `RMBTK-1.jpg`. Obtain resolved light curves at epochs when the predicted RMBTK-1 and RMBTK-2 events fall apart in time. A target-centred dip that follows the RMBTK-1 timing on its own would support a separate transit. An offset deficit, or dips that track only the other timing, would favour a blend or a duplicate recovery.
13. **CHZKN-1** — `reference/CHZKN-1.md`; `CHZKN-1.jpg`. Obtain independent in-transit and out-of-transit difference images, and test whether the displacement repeats in sky coordinates rather than detector coordinates. Also check the event times of the two other signals in this light curve for shared timing or aliasing. An offset source that supplies the missing flux would favour a blend. Loss of light centred on the target, with no repeatable sky offset, would favour the transit interpretation.
14. **LRTLM-1** — `reference/LRTLM-1.md`; `LRTLM-1.jpg`. Obtain high-resolution in-transit and out-of-transit images and difference them to locate the lost light. A deficit centred on the target, with enough sensitivity to rule out plausible contaminating sources, would strengthen the candidate. A displaced deficit would identify a blend. An imprecise localization would leave the question open.
15. **DJMNL-1** — `reference/DJMNL-1.md`; `DJMNL-1.jpg`. Record a complete event at high cadence with an independent instrument, monitoring nearby sources and comparison stars. A box-like dip confined to the target favours a transit. A baseline feature shared with the comparison stars would favour systematics, and a dip confined to a neighbour would favour a blend.
16. **JFJTL-2** — `reference/JFJTL-2.md`; `JFJTL-2.jpg`. Use resolved imaging to compare a predicted shallow event with the much deeper excursions seen elsewhere in the light curve. A shallow event located on the target and independent of the deep excursions would keep the candidate alive. A common off-target source would favour a blended eclipsing or variable star.
17. **SFXBZ-1** — `reference/SFXBZ-1.md`; `SFXBZ-1.jpg`. Monitor the target and neighbouring sources separately, in simultaneous passbands, over repeated events. A dip confined to the target, with consistent depths after correcting for dilution, would favour a transit. A deeper eclipse on a neighbour would favour a blend, and a strong colour dependence would favour a stellar eclipse.
18. **VTBRH-4** — `reference/VTBRH-4.md`; `VTBRH-4.jpg`. Obtain independent, spatially resolved photometry of predicted events that do not overlap VTBRH-1. A repeatable dip on the target outside those overlaps would support an independent transit. A dip confined to another source, or no dip in adequately covered windows, would demote it.
19. **JPJTN-3** — `reference/JPJTN-3.md`; `JPJTN-3.jpg`. Observe several predicted events clear of JPJTN-2 and locate the lost light independently. Repeated target-centred dips at the JPJTN-3 timing would strengthen it. A deficit on the same off-target source as JPJTN-2 would point to common contamination, not to support for two planets.
20. **MDBKG-1** — `reference/MDBKG-1.md`; `MDBKG-1.jpg`. Obtain high-resolution difference images during a predicted event, and repeat the localization with a different detector orientation. An off-target deficit fixed on the sky would favour a blend. A target-centred deficit, with a displacement that instead follows the detector orientation, would weaken the blend explanation.
21. **KRXND-1** — `reference/KRXND-1.md`; `KRXND-1.jpg`. Observe consecutive predicted events with the same setup and compare their depths against matched baselines. A persistent alternation between odd and even depths would favour an eclipsing binary at twice the reported period. Agreement precise enough to exclude the reported contrast would weaken that explanation.
22. **JPJTN-2** — `reference/JPJTN-2.md`; `JPJTN-2.jpg`. Obtain resolved, simultaneous multiband photometry of a predicted event that does not overlap JPJTN-3. A target-centred dip with a consistent depth after dilution correction would support a separate transit. A deeper eclipse on a nearby source would identify the blend.
23. **BXGPK-1** — `reference/BXGPK-1.md`; `BXGPK-1.jpg`. Observe predicted events in separate observing runs and stack their difference images in sky coordinates. A repeatable target-centred deficit would argue against an artifact of a single run. A consistent displaced deficit would favour a blend.
24. **CDPFX-2** — `reference/CDPFX-2.md`; `CDPFX-2.jpg`. Use resolved photometry at several predicted events to measure the light of the target and of the contaminating source separately. A consistent target-centred dip after accounting for dilution would strengthen the candidate. Eclipses on a neighbour, or a failure to recover the events at adequate precision, would favour contamination or an artifact.
25. **XJHLT-2** — `reference/XJHLT-2.md`; `XJHLT-2.jpg`. Record predicted events at times when XJHLT-1 is away from both of its eclipse phases. A repeatable target-centred dip would support a separate signal. A deficit on another source would favour a blend. Sensitive non-recovery away from the XJHLT-1 eclipses would favour leakage from XJHLT-1 or a processing artifact.
26. **VTBRH-1** — `reference/VTBRH-1.md`; `VTBRH-1.jpg`. Obtain resolved, high-cadence photometry of consecutive events and compare their shapes and depths. An offset eclipse would establish contamination. A repeatable alternation, or a persistently pointed profile on the target, would favour a stellar eclipse. If grazing geometry remains ambiguous, phase-resolved spectroscopy is needed.
27. **PTHMT-1** — `reference/PTHMT-1.md`; `PTHMT-1.jpg`. Use continuous high-precision coverage of consecutive predicted events and of a window halfway between them, with enough baseline to fit the surrounding variability. Equal, symmetric dips that survive independent baseline fits would strengthen the transit case. A stable odd–even alternation, or an eclipse sequence at a consistent binary period, would favour a binary. A dip that disappears under independent baseline control would favour residual variability.
28. **JGSDX-1** — `reference/JGSDX-1.md`; `JGSDX-1.jpg`. Obtain difference images throughout a predicted dip, with enough coverage before and after the event to model the surrounding variability. A stable offset deficit that accounts for the dip would favour a blend. A target-centred deficit that disappears under independent variability control would favour a detrending residual. A repeatable target-centred eclipse profile would warrant reconsideration.
29. **WKGSV-1** — `reference/WKGSV-1.md`; `WKGSV-1.jpg`. Monitor the target and neighbouring sources separately over consecutive predicted events, covering the full dip. Alternating eclipse depths on an offset source would identify a blended binary. Only a reproducible target-centred dip, without the reported alternation at adequate precision, would substantially improve the planetary interpretation.
30. **XJHLT-1** — `reference/XJHLT-1.md`; `XJHLT-1.jpg`. Obtain high-resolution time-series photometry covering the main dip and the halfway dip, then compare their locations and depths. Two comparable eclipses on the same source would favour a binary and justify spectroscopy to test the doubled-period hypothesis. A planetary interpretation would deserve reconsideration only if independent photometry reproduced the primary on the target and showed that the halfway dip was instrumental or came from a different source.

### Open decisions

- **ZCRPX-1 versus RMBTK-1 (ranks 11 and 12):** Keep ZCRPX-1 ahead of RMBTK-1 pending the localization and alias checks.
  - Both show clean transit profiles in `ZCRPX-1.jpg` and `RMBTK-1.jpg`.
  - Both carry moderate centroid flags in `reference/ZCRPX-1.md` and `reference/RMBTK-1.md`.
  - RMBTK-1 must also be separated from RMBTK-2.
  - Reverse the order if RMBTK-1 repeats on the target independently of RMBTK-2 while ZCRPX-1 localizes to an off-target source.
- **CHZKN-1 at rank 13:** Keep CHZKN-1 at rank 13 for now. Its dip in `CHZKN-1.jpg` is as clean as the two above it, and `reference/CHZKN-1.md` shows a centroid flag of similar size. The demotion rests only on the two other signals in its light curve.
  - Promote it to rank 11 if its event times share no timing or alias relation with those signals and the test in item 13 finds the loss of light centred on the target.
  - Demote it below LRTLM-1 if its events coincide in time with a sibling signal, or if the lost light lies on the same off-target source as a sibling.
- **LRTLM-1 versus DJMNL-1 (ranks 14 and 15):** Keep LRTLM-1 ahead of DJMNL-1 pending independent localization.
  - Neither `reference/LRTLM-1.md` (centroid significance not measured) nor `reference/DJMNL-1.md` (low-significance shift) clears a blend.
  - DJMNL-1 has the lower share of the aperture's flux from the target.
  - Reverse the order if DJMNL-1 localizes securely to the target while LRTLM-1 fails to localize or shows an off-target deficit.
- **JPJTN-3 versus JPJTN-2 (ranks 19 and 22):** Keep JPJTN-3 ahead of JPJTN-2 pending resolved observations of events that do not overlap.
  - Both share a light curve with high-significance centroid shifts (`reference/JPJTN-3.md`, `reference/JPJTN-2.md`).
  - JPJTN-2 shows stronger variability and a larger odd–even contrast (`JPJTN-2.jpg`).
  - Neither signal gets credit from the shared light curve until events that do not overlap have been tested.
  - Move JPJTN-2 ahead if it localizes cleanly to the target while JPJTN-3 does not. If both localize to the same neighbour, demote both.
