# Batch `p2-4`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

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

## Evidence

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

## Next observations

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

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-18 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-4`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: CHZKN-1, VTBRH-1, JFJTL-2, ZCRPX-1, RMBTK-1, LRTLM-1, DJMNL-1, KRXND-1, JPJTN-2, WKGSV-1, XJHLT-1, JGSDX-1, VTBRH-4, BXGPK-1, JPJTN-3, MDBKG-1, CDPFX-2, PTHMT-1, SFXBZ-1, XJHLT-2.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 CHZKN-1
> 12 VTBRH-1
> …
> ```
>
> Where a sentence cites a measurement of one signal, write it as that signal's dossier shows it, with its unit (for example `391 ppm`, `26.323 d`, `3.60 h`, `2.6 σ`). This holds in every section, also where a signal's heading names it and the sentence does not. What you read off a sheet, describe in words without a number and a unit ("deeper than the fitted box", not "roughly 35,000 ppm"): a value no dossier shows fails the check of the report. Do not name or guess a star, a catalogue, a survey or a mission.

Criteria the document was held against:

1. The document answers the brief and names what it leaves out.
2. Every statement that rests on a source names that source.
3. Open decisions are listed with a recommendation each, not hidden in the text.
4. The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with contiguous ranks from the first to the last rank of the band.
5. Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing explanations.
6. Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is described in words, without a number and a unit.
7. The document names no star, catalogue, survey or mission and guesses none.
8. Each signal has the next observation that would decide between the explanations.

### Sources

- A copy of the room's workspace in spaces-files (tenant `jeamy`), 22 files, 22 of them as text, taken when the task was created, read-only

### Models

- M1: google/gemini-4-neon
- M2: anthropic/claude-opus-5-5
- M3: openai/gpt-6.2-sol

### Result

Table B, version 8: accepted by jea via transitsieve (a person's word is final).

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Split the reading. M1 takes the signals at first-screen ranks 11–17, M2 takes 18–24 and M3 takes 25–30. Each model views its own sheets and reports per signal: the key dossier values with units, a sentence on the sheet in words, the leading false-positive explanation, and the decisive next observation. (agreed: M2, M1, M3; of 3)
- Rank by planet likelihood, not ease of follow-up; use the first-screen order only to break ties the dossier and sheet cannot resolve. (agreed: M3, M1, M2; of 3)
- Distinguish a diagnostic that was not measured or was inconclusive from a diagnostic that actively disfavors a false positive; missing evidence should not count as a clean test. (agreed: M3, M1, M2; of 3)
- Give every signal a named dossier and sheet in Evidence, then use an explicit decision list in Next observations to state the recommended test and what result would change the interpretation. (agreed: M3, M1, M2; of 3)
- Inspect all 20 plot sheets before locking the ranking, and agree on a shared rubric weighting clear false-positive flags (secondary eclipses, odd-even differences, centroid shifts, single-transit scatter, V-shaped or variable light curves) against clean transit signatures. (agreed: M1, M3, M2; of 3)
- Order the Evidence and Next observations subsections to match the final Ranking order (11 to 30) so each placement is easy to trace, and include a brief scope note in Ranking naming what is left out. (agreed: M1, M3, M2; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 3.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M3 (openai/gpt-6.2-sol) | reject | no |
| 1 | 4 | M1 (google/gemini-4-neon) | reject | no |
| 1 | 4 | M2 (anthropic/claude-opus-5-5) | reject | no |
| 2 | 6 | M3 (openai/gpt-6.2-sol) | reject | no |
| 2 | 6 | M2 (anthropic/claude-opus-5-5) | reject | no |
| 2 | 6 | M1 (google/gemini-4-neon) | reject | no |
| 3 | 8 | M2 (anthropic/claude-opus-5-5) | approve | yes |
| 3 | 8 | M1 (google/gemini-4-neon) | approve | yes |
| 3 | 8 | M3 (openai/gpt-6.2-sol) | reject | no |

### Objections still standing

- M3 (openai/gpt-6.2-sol) on "Next observations" (open): The JPJTN comparison names only the JPJTN-2 sheet, and the stronger-variability claim is not established by the two Evidence entries Fix asked for: Cite both sheets if they support the variability comparison; otherwise drop that comparison and cite both dossiers for the larger odd–even contrast
- M3 (openai/gpt-6.2-sol) on "Evidence" (open): The KRXND-1 and JPJTN-2 entries identify different false-positive risks but do not explain why KRXND-1 ranks higher despite the clearer depth alternation Fix asked for: State which cited evidence tips the comparison, or treat the pair as unresolved and apply the agreed tiebreak
- M3 (openai/gpt-6.2-sol) on "Evidence" (open): The ZCRPX-1 sheet reading gives an exact count not attributed to the dossier Fix asked for: Describe the shallow events qualitatively, for example as a few shallower events

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 623890 tokens, $2.8910 in all.
