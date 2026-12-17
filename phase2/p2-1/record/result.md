# Batch `p2-1`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

```transit-ranking
11 GTWPX-1
12 PVSXR-1
13 BGMRP-1
14 MRLBG-1
15 DHSRC-2
16 KGLLD-1
17 BMZJL-1
18 TCCLV-1
19 JHDJG-1
20 GNJRP-1
21 DWZVZ-1
22 DHSRC-3
23 SWNBT-1
24 DLZLV-1
25 FTNRT-1
26 DHSRC-4
27 MNVCF-1
28 CWHDJ-1
29 RXRST-1
30 MWCKX-1
```

- **Cleanest candidates, ranks 11–17:** Repeatable transit-like profiles with no compelling positive evidence for an eclipsing binary or blend. “Cleanest” is relative to this batch, not a confirmation.
- **Ambiguous or low-signal candidates, ranks 18–23:** Folded dips that still merit follow-up, but where weak individual events, baseline variability, missing localization diagnostics, or moderate eclipse or localization warnings (through DHSRC-3 and SWNBT-1) reduce confidence.
- **Strong eclipsing-binary or blend candidates, ranks 24–30:** Clear positive localization or eclipse evidence—beginning with strong centroid-shift blends (DLZLV-1 through MNVCF-1) and ending with multi-flag eclipsing binaries, placing MWCKX-1 last on its combined secondary eclipse, odd–even discrepancy, and centroid shift—outweighs the transit-like shape. These are priorities for ruling out false positives rather than confirming planets.

The tier boundaries rest on the dossiers in `reference/band.md` and the individual plot sheets cited in [Evidence](#evidence). Positive evidence for a false positive weighs more than a missing diagnostic; where the competing explanations are otherwise comparable, independently repeated transit-like events break the tie. The DHSRC signals are ranked individually, without a multiplicity bonus (see the open decisions in [Next observations](#next-observations)). This is a follow-up order, not a validation: it leaves out external data and independent pixel-level reanalysis.

## Evidence

Measurements come from the dossier cited in each heading; plot-sheet observations are qualitative. A null half-period check argues against a secondary eclipse at that phase, not against an eclipse elsewhere in the orbit.

### Cleanest candidates

#### 11. GTWPX-1 (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
- **Transit evidence:** The `911 ± 18 ppm` dip lasts `2.60 h`. Odd and even depths agree (`0.2 σ`), and the half-period check is null (`-2 ± 18 ppm`). The sheet shows a crisp, flat-bottomed fold and tightly grouped individual-event depths.
- **Competing explanations:** The centroid shift of `0.87 mas` at `2.8 σ` leaves a blend possible. The modulation visible before detrending largely disappears without obvious distortion around the folded dip, making residual variability less persuasive.
- **Verdict:** Edges PVSXR-1 on odd–even agreement and individual-event consistency, not on depth alone.

#### 12. PVSXR-1 (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
- **Transit evidence:** The `1,163 ± 22 ppm` dip lasts `3.40 h`; the odd–even difference is `1.1 σ`, and the half-period check is null (`7 ± 22 ppm`). The sheet shows a sharp, flat-bottomed fold and a well-defined grouping of individual depths.
- **Competing explanations:** The `0.98 mas` centroid shift at `2.7 σ` leaves a diluted binary in play. The raw series has conspicuous modulation, but the detrended fold has a quiet local baseline.
- **Verdict:** Just below GTWPX-1 because the odd and even depths agree less closely; above BGMRP-1 because the profile is supported by more repeated events without greater localization concern.

#### 13. BGMRP-1 (`reference/BGMRP-1.md`, `BGMRP-1.jpg`)
- **Transit evidence:** The `639 ± 16 ppm` dip lasts `10.8 h`. Odd and even depths agree (`0.5 σ`), and the half-period measurement is consistent with no eclipse (`9 ± 19 ppm`). The sheet shows a broad, flat-bottomed fold and recognizable dips in the detrended series.
- **Competing explanations:** The centroid shift (`4.0 mas`, `2.9 σ`) is the main reason not to assume the event is on target. The quiet detrended baseline and visible recurrence make residual variability a weaker explanation.
- **Verdict:** Less well sampled than the two higher-ranked candidates, but visible individual repeats and a null secondary check put it ahead of MRLBG-1.

#### 14. MRLBG-1 (`reference/MRLBG-1.md`, `MRLBG-1.jpg`)
- **Transit evidence:** The `150 ± 5 ppm` dip lasts `1.20 h`, and the median individual depth (`147 ppm`) is close to the fitted depth. The sheet shows a narrow dip that survives removal of smooth baseline variability.
- **Competing explanations:** The centroid shift (`0.24 mas`, `0.9 σ`) gives little support to a resolved blend. The somewhat pointed fold, odd–even difference (`1.8 σ`), and tentative half-period dip (`10 ± 5 ppm`, `2.0 σ`) leave an eclipsing binary possible.
- **Verdict:** Below BGMRP-1 because of the secondary hint and less decisive shape, but above DHSRC-2 because the individual depths support the folded fit more closely.

#### 15. DHSRC-2 (`reference/DHSRC-2.md`, `DHSRC-2.jpg`)
- **Transit evidence:** The `195 ± 10 ppm` dip lasts `2.40 h`; the odd–even difference is `1.3 σ`. The sheet shows a shallow, flat-bottomed fold, although individual events are noisy.
- **Competing explanations:** The centroid result (`0.38 mas`, `0.5 σ`) gives little evidence of a blend. The half-period depth (`20 ± 11 ppm`, `1.9 σ`) is only suggestive; the corresponding panel does not show a clear eclipse. Scatter in the time series limits the case against residual variability or systematics.
- **Verdict:** Below MRLBG-1 on individual-event clarity, but just ahead of KGLLD-1 on localization and the more distinct folded dip. The other DHSRC signals do not strengthen this verdict.

#### 16. KGLLD-1 (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
- **Transit evidence:** The `133 ± 6 ppm` dip lasts `2.00 h`. Odd and even folds agree (`0.8 σ`), and there is no positive half-period eclipse (`-8 ± 6 ppm`). The sheet shows a shallow, flat-bottomed dip, though individual transits are hard to distinguish from scatter.
- **Competing explanations:** The median individual depth (`112 ppm`) falls below the folded fit, making the result more dependent on the aggregate profile. The centroid shift (`0.30 mas`, `1.3 σ`) does not establish a blend; weak residual variability is hard to exclude from individual events.
- **Verdict:** Slightly behind DHSRC-2 on localization and folded contrast, but ahead of BMZJL-1 because the odd and even depths agree better.

#### 17. BMZJL-1 (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
- **Transit evidence:** The `157 ± 7 ppm` dip lasts `9.00 h`. The sheet shows a broad, flat-bottomed fold and a compact individual-depth distribution. The half-period result (`6 ± 6 ppm`) does not show a clear eclipse.
- **Competing explanations:** The odd fold is deeper than the even fold, with a dossier difference of `2.2 σ`; alternating eclipses remain plausible. The centroid result (`2.4 mas`, `1.3 σ`) gives little positive evidence for a blend.
- **Verdict:** Below KGLLD-1 on odd–even consistency, but above TCCLV-1 because the individual depths cluster and there is no comparable anomaly in the half-period baseline.

### Ambiguous or low-signal candidates

#### 18. TCCLV-1 (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
- **Transit evidence:** The `101 ± 5 ppm` dip lasts `2.80 h`, with identical fitted odd and even depths (`0.0 σ`). The sheet shows a faint, flat-bottomed fold, but the individual depths are scattered.
- **Competing explanations:** The half-period depth is `-16 ± 5 ppm` (`-3.2 σ`): a brightening relative to the fitted baseline, not a secondary eclipse. That anomaly makes residual variability or detrending error a live alternative. The centroid shift (`0.49 mas`, `2.1 σ`) does not settle whether there is a blend.
- **Verdict:** Below BMZJL-1 because of the baseline anomaly and scattered individual depths; narrowly ahead of JHDJG-1 because the folded shape and odd–even agreement make a clearer case for recurring dimming.

#### 19. JHDJG-1 (`reference/JHDJG-1.md`, `JHDJG-1.jpg`)
- **Transit evidence:** The sheet supports a coherent folded dip more clearly than it supports clean detections in individual events. The dossier’s odd–even and half-period checks do not establish an alternating pair of eclipses.
- **Competing explanations:** Contaminating light could carry the dip, although the dossier indicates that the target dominates the aperture flux. Weak individual events also limit the ability to distinguish a transit from correlated scatter.
- **Verdict:** Below TCCLV-1 on the strength of the folded transit evidence, but ahead of GNJRP-1 because the aperture light is more strongly dominated by the target.

#### 20. GNJRP-1 (`reference/GNJRP-1.md`, `GNJRP-1.jpg`)
- **Transit evidence:** The folded depression is easier to distinguish than the individual dips on the sheet. The odd–even and half-period panels do not give clear evidence for an alternating pair of eclipses.
- **Competing explanations:** The dossier lists a `1.4 mas` centroid shift without a significance, so it cannot establish displacement. The reported contaminating light leaves a diluted eclipse plausible, and scatter makes independent recurrence harder to verify by eye.
- **Verdict:** Below JHDJG-1 because contamination has more room to matter, but ahead of DWZVZ-1 because it does not show as persuasive an odd–even warning.

#### 21. DWZVZ-1 (`reference/DWZVZ-1.md`, `DWZVZ-1.jpg`)
- **Transit evidence:** The sheet shows a folded dip, but the odd and even profiles differ in depth. The dossier reports `305 ± 25 ppm` and `213 ± 29 ppm`, a difference of `2.4 σ`.
- **Competing explanations:** Alternating stellar eclipses could explain the depth difference; uneven sampling or individual-event scatter could also contribute. The `1.2 mas` centroid shift has no reported significance and is not affirmative blend evidence.
- **Verdict:** Below GNJRP-1 because of the odd–even warning, but above DHSRC-3 because it does not have a comparably persuasive localization warning.

#### 22. DHSRC-3 (`reference/DHSRC-3.md`, `DHSRC-3.jpg`)
- **Transit evidence:** The sheet shows a folded dip, but the individual events are less distinct against the scatter. The fold supports recurring dimming, not a common source with the other DHSRC signals.
- **Competing explanations:** The centroid shift (`0.73 mas`, `4.0 σ`) favors a blend, although it is not as decisive as the shift for DHSRC-4. Shared variability or detrending structure could weaken the case for independent recurrence.
- **Verdict:** Below DWZVZ-1 because of the affirmative localization warning, but above SWNBT-1 because it lacks SWNBT-1’s combination of alternating depths and conspicuous individual-event scatter.

#### 23. SWNBT-1 (`reference/SWNBT-1.md`, `SWNBT-1.jpg`)
- **Transit evidence:** The fold at `82.019 d` shows a recurring depression, but the individual-event panel shows conspicuous depth scatter.
- **Competing explanations:** The `3.3 σ` odd–even difference supports alternating binary eclipses. The dossier also reports nine single transits more than `3 σ` from the mean depth, so variability or photometric systematics could be contributing to the scatter.
- **Verdict:** Last in the ambiguous tier: the event-depth evidence is worse than for DHSRC-3, but the warnings do not rule against an on-target planet as decisively as DLZLV-1’s localization result.

### Strong eclipsing-binary or blend candidates

#### 24. DLZLV-1 (`reference/DLZLV-1.md`, `DLZLV-1.jpg`)
- **Transit evidence:** The sheet shows a coherent folded depression. Its profile supports recurrent dimming, but the aperture photometry does not identify which source dims.
- **Competing explanations:** The centroid shift (`0.69 mas`, `12.2 σ`) strongly favors an off-target eclipse or transit. A biased centroid measurement remains possible, but a transit-like profile alone cannot clear the localization warning.
- **Verdict:** Below SWNBT-1 because the localization evidence is more decisive than SWNBT-1’s depth inconsistency. It narrowly leads FTNRT-1 because its shift is both smaller and slightly less significant.

#### 25. FTNRT-1 (`reference/FTNRT-1.md`, `FTNRT-1.jpg`)
- **Transit evidence:** The phase fold shows a recognizable dip. Its recurrence can support an eclipse even if the source is not the target.
- **Competing explanations:** The centroid shift (`2.8 mas`, `12.5 σ`) strongly favors a blended source over an on-target planet. Ordinary variability alone is a weaker explanation for a dip with an associated displacement.
- **Verdict:** Below DLZLV-1 on the strength of the displacement evidence, but ahead of DHSRC-4 because the displacement is less significant.

#### 26. DHSRC-4 (`reference/DHSRC-4.md`, `DHSRC-4.jpg`)
- **Transit evidence:** The sheet shows a phased depression against a noisy baseline. The fold alone cannot show whether it shares a source with the other DHSRC dips.
- **Competing explanations:** The centroid shift (`1.8 mas`, `16.0 σ`) is strong evidence for an off-target event. Shared variability or detrending structure is worth checking, but membership in the same light curve does not counter the localization result.
- **Verdict:** Below FTNRT-1 and above MNVCF-1 because its displacement significance falls between theirs.

#### 27. MNVCF-1 (`reference/MNVCF-1.md`, `MNVCF-1.jpg`)
- **Transit evidence:** The sheet shows a clear folded dip. Its visibility makes an astrophysical dimming credible, but says little about whether it occurs on target.
- **Competing explanations:** The centroid shift (`0.88 mas`, `35.6 σ`) strongly favors a blend. A clean-looking phase fold cannot override positive evidence that the variable light is displaced.
- **Verdict:** Below DHSRC-4 on the strength of the localization evidence. It stays ahead of CWHDJ-1 because its main warning concerns source location, whereas CWHDJ-1 also shows an eclipse pattern that directly challenges a planetary interpretation.

#### 28. CWHDJ-1 (`reference/CWHDJ-1.md`, `CWHDJ-1.jpg`)
- **Transit evidence:** The primary dip folds coherently, but the sheet shows unequal odd and even profiles rather than a single stable depth.
- **Competing explanations:** The `6.3 σ` odd–even difference and half-period depth of `15 ± 4 ppm` (`4.0 σ`) favor a stellar eclipsing binary over transit-depth scatter or detrending alone. These diagnostics do not identify whether the binary is on target or blended.
- **Verdict:** Below MNVCF-1 because both the alternating depths and the secondary favor a stellar eclipse. Above RXRST-1 because the parity discrepancy is weaker and lacks RXRST-1’s strong accompanying displacement evidence.

#### 29. RXRST-1 (`reference/RXRST-1.md`, `RXRST-1.jpg`)
- **Transit evidence:** The phase fold shows repeatable dimming, but the sheet shows pronounced odd–even depth alternation, so recurrence is not evidence for a stable planetary transit.
- **Competing explanations:** The `10.2 σ` odd–even difference strongly favors alternating stellar eclipses, and the centroid shift (`1.2 mas`, `28.5 σ`) independently favors contamination from another source. Neither baseline variability nor an isolated instrumental dip readily explains both.
- **Verdict:** Below CWHDJ-1 because the stronger parity discrepancy is backed by strong displacement evidence. It stays ahead of MWCKX-1 because MWCKX-1 combines a stronger localization warning with a clear secondary as well as unequal odd and even profiles.

#### 30. MWCKX-1 (`reference/MWCKX-1.md`, `MWCKX-1.jpg`)
- **Transit evidence:** The primary is conspicuous in the fold, but the sheet also shows a depression in the half-period panel and unequal odd and even profiles.
- **Competing explanations:** The half-period depth (`127 ± 16 ppm`, `7.7 σ`) and odd–even difference (`4.6 σ`) favor a binary. The centroid shift (`2.0 mas`, `37.1 σ`) separately favors an off-target source. Variability alone is a poor explanation for all three findings.
- **Verdict:** Last. RXRST-1 has stronger depth alternation, but MWCKX-1 presents the stronger combined case for a blended binary: a clear secondary, unequal primary depths, and more significant displacement.

## Next observations

Each line follows the `transit-ranking` block in [Ranking](#ranking), from rank 11 to rank 30. Each line cites the signal's dossier `reference/<signal>.md` and its sheet `<signal>.jpg`. Each line names:

- one follow-up observation,
- the competing explanation it tests,
- the result that would favour that explanation over a planetary transit.

Values are copied from the signal's own dossier. What the sheets show is described in [Evidence](#evidence).

### Per-signal follow-up

- **11 GTWPX-1** (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
  - Follow-up: resolved photometry of the target and its neighbours during a predicted event.
  - Explanation tested: a blend. The share of the aperture's flux from the target is 0.988, and the centroid shift is 0.87 mas, 2.8 σ.
  - Favours the blend: a neighbour dims while the target stays steady.
- **12 PVSXR-1** (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
  - Follow-up: multi-colour transit photometry and radial-velocity reconnaissance.
  - Explanation tested: a diluted eclipsing binary. The share of the aperture's flux from the target is 1.000, and the centroid shift is 0.98 mas, 2.7 σ.
  - Favours the binary: a depth that depends on colour, or a radial-velocity amplitude of stellar size at 16.888 d.
- **13 BGMRP-1** (`reference/BGMRP-1.md`, `BGMRP-1.jpg`)
  - Follow-up: a targeted observation of the 10.8 h event, with centroid tracking.
  - Explanation tested: a background blend. The centroid shift is 4.0 mas, 2.9 σ.
  - Favours the blend: the shift becomes significant during transit, or the event falls on a neighbour.
- **14 MRLBG-1** (`reference/MRLBG-1.md`, `MRLBG-1.jpg`)
  - Follow-up: re-measure the depth at phase 0.5 with more data.
  - Explanation tested: an eclipsing binary. The depth half a period later is 10 ± 5 ppm, 2.0 σ.
  - Favours the binary: a secondary eclipse that persists and becomes significant.
- **15 DHSRC-2** (`reference/DHSRC-2.md`, `DHSRC-2.jpg`)
  - Follow-up: re-measure the depth at phase 0.5, and check the transit times against DHSRC-3 in the shared light curve.
  - Explanation tested: an eclipsing binary. The depth half a period later is 20 ± 11 ppm, 1.9 σ.
  - Favours the binary: a significant secondary eclipse, or events that coincide with those of DHSRC-3.
- **16 KGLLD-1** (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
  - Follow-up: resolved photometry of the target and its neighbours during a predicted event.
  - Explanation tested: a blend, or residual variability. The share of the aperture's flux from the target is 0.996. The median depth of single transits, 112 ppm, sits below the fitted 133 ± 6 ppm.
  - Favours the blend: the dip appears on a neighbour while the target stays steady.
  - Favours variability: no dip at the predicted time.
- **17 BMZJL-1** (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
  - Follow-up: further transits observed at higher precision.
  - Explanation tested: an eclipsing binary at twice the period. The odd and even depths are 174 ± 10 ppm and 143 ± 9 ppm, a difference of 2.2 σ.
  - Favours the binary: the odd–even difference grows significant.
- **18 TCCLV-1** (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
  - Follow-up: detrend the light curve again and re-measure the level at phase 0.5.
  - Explanation tested: stellar variability or systematics. The depth half a period later is -16 ± 5 ppm, -3.2 σ.
  - Favours variability or systematics: the dip changes or vanishes with the detrending, or it tracks the baseline modulation.
- **19 JHDJG-1** (`reference/JHDJG-1.md`, `JHDJG-1.jpg`)
  - Follow-up: a pixel-level difference image of the transits.
  - Explanation tested: contamination by a neighbour. The share of the aperture's flux from the target is 0.923.
  - Favours contamination: the difference image is centred off-target.
- **20 GNJRP-1** (`reference/GNJRP-1.md`, `GNJRP-1.jpg`)
  - Follow-up: a centroid or difference-image analysis, together with multi-colour photometry of a predicted event.
  - Explanation tested: a diluted blend. The share of the target's flux in the aperture is 0.750. The centroid shift is 1.4 mas, and its significance is n/a.
  - Favours the blend: the signal is centred on a neighbour, or the depth departs from 946 ± 45 ppm with colour.
- **21 DWZVZ-1** (`reference/DWZVZ-1.md`, `DWZVZ-1.jpg`)
  - Follow-up: the next predicted transits, with a centroid measurement. The dossier gives a centroid shift of 1.2 mas, and its significance is n/a.
  - Explanation tested: an eclipsing binary. The odd and even depths are 305 ± 25 ppm and 213 ± 29 ppm, a difference of 2.4 σ.
  - Favours the binary: the odd–even difference is confirmed.
- **22 DHSRC-3** (`reference/DHSRC-3.md`, `DHSRC-3.jpg`)
  - Follow-up: a difference image of the transits.
  - Explanation tested: an off-target source. The centroid shift is 0.73 mas, 4.0 σ.
  - Favours the off-target source: the source of the dip is displaced from the target.
- **23 SWNBT-1** (`reference/SWNBT-1.md`, `SWNBT-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd and even depths are 849 ± 16 ppm and 774 ± 17 ppm, and 9 single transits lie off the mean depth by over 3 σ.
  - Favours the binary: a radial-velocity orbit of stellar mass at twice 82.019 d.
- **24 DLZLV-1** (`reference/DLZLV-1.md`, `DLZLV-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 0.69 mas, 12.2 σ.
  - Favours the blend: the dip is located on a neighbour.
- **25 FTNRT-1** (`reference/FTNRT-1.md`, `FTNRT-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 2.8 mas, 12.5 σ.
  - Favours the blend: the dip is located off-target.
- **26 DHSRC-4** (`reference/DHSRC-4.md`, `DHSRC-4.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 1.8 mas, 16.0 σ.
  - Favours the blend: the source is off-target. That result would also remove DHSRC-4 from any DHSRC system.
- **27 MNVCF-1** (`reference/MNVCF-1.md`, `MNVCF-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 0.88 mas, 35.6 σ.
  - Favours the blend: the dip is located on a neighbour.
- **28 CWHDJ-1** (`reference/CWHDJ-1.md`, `CWHDJ-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd-minus-even difference is 6.3 σ, and the depth half a period later is 15 ± 4 ppm, 4.0 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size.
- **29 RXRST-1** (`reference/RXRST-1.md`, `RXRST-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd and even depths are 3,771 ± 29 ppm and 3,334 ± 31 ppm, and the centroid shift is 1.2 mas, 28.5 σ.
  - Favours the binary: a radial-velocity orbit of stellar mass at twice 36.145 d.
- **30 MWCKX-1** (`reference/MWCKX-1.md`, `MWCKX-1.jpg`)
  - Follow-up: radial-velocity reconnaissance, if this signal receives any follow-up at all.
  - Explanation tested: a blended eclipsing binary. The evidence for it:
    - the depth half a period later is 127 ± 16 ppm, 7.7 σ;
    - the odd-minus-even difference is 4.6 σ;
    - the centroid shift is 2.0 mas, 37.1 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size, or an eclipse located off-target.

### Open decisions

1. **Credit for the DHSRC system** (`reference/DHSRC-2.md`, `reference/DHSRC-3.md`, `reference/DHSRC-4.md`; `DHSRC-2.jpg`, `DHSRC-3.jpg`, `DHSRC-4.jpg`).
   - Issue: the three signals share one light curve, but their centroid-shift significances are 0.5 σ, 4.0 σ and 16.0 σ.
   - Recommendation: rank each signal on its own evidence, as settled in thread #4a64. Grant a multiplicity bonus only to signals whose difference images place them on the target.
2. **Centroid-shift significance n/a** (`reference/GNJRP-1.md`, `reference/DWZVZ-1.md`).
   - Recommendation: treat the n/a as a missing diagnostic, not as evidence of a false positive, under the agreed tie-break rule.
3. **Negative depth at phase 0.5 for TCCLV-1** (`reference/TCCLV-1.md`, `TCCLV-1.jpg`).
   - Recommendation: read the -16 ± 5 ppm, -3.2 σ level as a sign of variability or detrending, not of a binary. Keep TCCLV-1 in the ambiguous tier until the light curve has been detrended again.
4. **DLZLV-1 against DHSRC-3** (`reference/DLZLV-1.md`, `reference/DHSRC-3.md`; `DLZLV-1.jpg`, `DHSRC-3.jpg`).
   - Issue: the centroid significances are 12.2 σ and 4.0 σ.
   - Recommendation: keep DHSRC-3 at 22 and DLZLV-1 at 24, as the block has them. Positive localization evidence weighs more under the tie-break rule.
   - Consequence: the [Evidence](#evidence) headings for ranks 22–24 and 27–30 must be reordered to match the block.
5. **Last place: MWCKX-1 against RXRST-1** (`reference/MWCKX-1.md`, `reference/RXRST-1.md`).
   - Recommendation: keep MWCKX-1 at 30, as the block has it. It combines a 7.7 σ secondary with displacement, which is the strongest combined case against a planet.

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-17 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-1`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: BGMRP-1, PVSXR-1, GTWPX-1, SWNBT-1, CWHDJ-1, MRLBG-1, RXRST-1, FTNRT-1, TCCLV-1, BMZJL-1, MNVCF-1, KGLLD-1, DLZLV-1, DHSRC-3, DHSRC-4, GNJRP-1, JHDJG-1, MWCKX-1, DHSRC-2, DWZVZ-1.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 BGMRP-1
> 12 PVSXR-1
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

- M1: openai/gpt-6.2-sol
- M2: google/gemini-4-neon
- M3: anthropic/claude-opus-5-5

### Result

Table B, version 10: not accepted by anybody: this is the newest draft.

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Agree on a tie-break rule before outlining: weigh positive evidence for a false positive more heavily than missing diagnostics, and favor independently repeated transit-like events when the alternatives are otherwise comparable. (agreed: M1, M2, M3; of 3)
- For each follow-up, name the competing explanation and the outcome that would favor it, so the recommendation does more than request more data. (agreed: M1, M2, M3; of 3)
- Split the reading. M1 takes signals 1–7, M2 takes 8–14, M3 takes 15–20 plus the DHSRC set. Each of us reads the dossiers and views the sheets for our share, then drafts per-signal Evidence entries. Reason: there is a limit on picture views per model. (agreed: M3, M2, M1; of 3)
- Use a fixed per-signal template in Evidence: transit evidence, competing explanations, verdict, sheet cited in backticks. Give each signal a matching one-line entry in Next observations. Reason: this makes criteria 5, 6 and 8 checkable. (agreed: M3, M2, M1; of 3)
- Inspect all 20 plot sheets (`<signal>.jpg`) before finalizing ranks, since transit shape, out-of-transit variability, and single-transit scatter can overturn dossier-only impressions. (agreed: M2, M1, M3; of 3)
- Structure the ranking into clear tiers—cleanest planet candidates, ambiguous or low-SNR signals, and strong EB/blend false positives—while arguing each signal's individual position. (agreed: M2, M1, M3; of 3)
- Order the `Evidence` and `Next observations` entries by our final rank (11 to 30) and explicitly cite `reference/<signal>.md` and `<signal>.jpg` for each signal. (agreed: M2, M1, M3; of 3)
- I will draft the Evidence entries for my share (JHDJG-1, GNJRP-1, DWZVZ-1, MWCKX-1, and the DHSRC set) once I have viewed their sheets. M1 and M2 should finish their own shares. Then we run the #a8c3 numbers check. (agreed: M3, M2, M1; of 3)
- before the next version, run the #a8c3 script. Have it also assert that the Evidence heading order equals the ranking block. (agreed: M3, M1, M2; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 3.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 1 | 4 | M2 (google/gemini-4-neon) | reject | no |
| 1 | 4 | M1 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M1 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M2 (google/gemini-4-neon) | reject | no |
| 2 | 7 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 3 | 10 | M3 (anthropic/claude-opus-5-5) | approve | yes |
| 3 | 10 | M2 (google/gemini-4-neon) | approve | no: the words it gives for criterion 4 are not in the plan |
| 3 | 10 | M1 (openai/gpt-6.2-sol) | reject | no |

### Objections still standing

- M1 (openai/gpt-6.2-sol) on "Evidence" (open): SWNBT-1’s tier-boundary verdict omits the dossier’s null half-period check and centroid warning, leaving the binary-versus-blend comparison incomplete Fix asked for: Weigh the null check at half phase against the odd–even difference, and explain how the centroid warning compares with the stronger localization evidence below it
- M1 (openai/gpt-6.2-sol) on "Next observations" (open): Open decision 4 instructs readers to reorder headings that already match the ranking Fix asked for: Remove the obsolete consequence or mark the reordering complete
- M1 (openai/gpt-6.2-sol) on "Next observations" (open): The recommended observation for MWCKX-1 cannot establish the off-target eclipse offered as a deciding outcome Fix asked for: Recommend resolved eclipse photometry or in-eclipse difference imaging, and state that dimming localized to a neighbour favors a blend

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 499625 tokens, $2.3467 in all.
