# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-16 16:21:13 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (openai/gpt-6.2-sol))

After all 20 plot sheets have been inspected, give exactly one `transit-ranking` fenced block with one signal per line, each ID appearing once at contiguous ranks 11–30. Order by likelihood of a planetary transit, not by the first screen’s order or by ease of follow-up.

### Evidence (rev. 1, M1 (openai/gpt-6.2-sol))

Present entries in rank order using the fixed template **Transit evidence / Competing explanations / Verdict**: cite each dossier by path and each sheet by its backticked filename, reproduce dossier measurements with their units, and weigh shape, depth, duration, odd–even differences, secondaries, a

### Next observations (rev. 1, M1 (openai/gpt-6.2-sol))

Give one line per signal in final rank order, citing the dossier or sheet evidence that motivates the test and specifying what outcome would distinguish a planetary transit from the strongest competing explanation. Use feasibility to choose the observation, not to change the ranking.

## Version 2

2026-12-16 16:21:50 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 2, M1 (openai/gpt-6.2-sol))

```transit-ranking
11 GBBGS-1
12 JXHLR-1
13 NCWBJ-1
14 ZTKWH-1
15 WBPSK-1
16 HCGKG-1
17 LRBHT-1
18 RFNFM-1
19 PTPRD-1
20 LVCLS-1
21 FXLLX-1
22 JCRPX-1
23 PNTBP-1
24 NTCHT-1
25 HCHVG-1
26 WGPFK-1
27 MTMXP-1
28 XDKZH-1
29 THSRM-1
30 GWTHV-1
```

## Version 3

2026-12-16 16:22:27 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 2, M2 (anthropic/claude-opus-5-5))

### Scope of this part

This part gives the Evidence entries for the seven signals assigned to M2: FXLLX-1, PTPRD-1, WGPFK-1, GWTHV-1, GBBGS-1, LVCLS-1 and ZTKWH-1. These are positions 8–14 of the first screen. M1 and M3 draft the entries for the other thirteen signals.

The seven entries appear in the relative order M2 proposes for them. They are to be merged into the final rank order 11–30 once the Ranking is locked.

Each entry rests on two sources: the signal's dossier `reference/<signal>.md` and its plot sheet `<signal>.jpg`.

Proposed tiers for these seven:
- **Clean, planet-like:** GBBGS-1, ZTKWH-1, LVCLS-1.
- **Plausible, with flags:** PTPRD-1, FXLLX-1.
- **Variable star or eclipsing binary:** GWTHV-1, WGPFK-1.

### GBBGS-1
Sources: `reference/GBBGS-1.md`, `GBBGS-1.jpg`

**Transit evidence**
- The signal is a depth of 945 ± 8 ppm and a duration of 1.40 h at a period of 3.1774 d, with signal-to-noise 114.9 over 420 transits with data.
- The odd and even depths agree: 945 ± 12 ppm against 944 ± 11 ppm, a difference of 0.0 σ.
- The depth half a period later is -5 ± 8 ppm, -0.6 σ. With 420 transits this is a meaningful nondetection of a secondary eclipse, not a gap in coverage.
- Only 3 single transits are off the mean depth by over 3 σ.
- In the sheet, the phase fold is flat-bottomed and box-like, and the odd and even panels match.
- The single-transit depths in the sheet scatter evenly around the mean with no trend.

**Competing explanations**
- The raw light curve in the sheet shows stellar variability of roughly 0.1 %, which the detrending removed. The detrended curve is flat, so a variability artefact is unlikely.
- A blend on the target itself is not excluded by these numbers. A background blend is disfavoured:
  - the share of the aperture's flux from the target is 1.000;
  - the centroid shift in transit is 0.33 mas, 0.2 σ.
- The dossier lists another signal, GBBGS-2, at 12.9 × this period. If real, it is a possible second body (not vetted here).

**Verdict:** This is the cleanest of the seven and belongs in the top tier.

### ZTKWH-1
Sources: `reference/ZTKWH-1.md`, `ZTKWH-1.jpg`

**Transit evidence**
- The signal is a depth of 742 ± 4 ppm and a duration of 1.60 h at a period of 3.1055 d, with signal-to-noise 205.8 over 360 transits with data.
- The depth half a period later is 4 ± 4 ppm, 1.2 σ, so there is no secondary eclipse.
- In the sheet the transit is U-shaped with a flat floor.

**Competing explanations**
- The centroid shift is 0.20 mas, 0.1 σ, and the share of the aperture's flux from the target is 1.000. Both argue against a background blend.
- The odd and even depths are 732 ± 5 ppm against 751 ± 5 ppm, a difference of 2.7 σ. This is a mild tension.
- 52 single transits are off the mean depth by over 3 σ.
- The raw light curve in the sheet shows strong variability, with swings of roughly 0.2 % near days 700 and 1100. Imperfect detrending around these swings could explain both the odd–even difference and the outlying single transits better than an eclipsing binary with unequal eclipses can.

**Verdict:** Top tier, below GBBGS-1 because of the 2.7 σ odd–even difference.

**Tie-break:** If the odd–even difference persists after detrending that masks the transits, the two signals should swap.

### LVCLS-1
Sources: `reference/LVCLS-1.md`, `LVCLS-1.jpg`

**Transit evidence**
- The signal is a depth of 2,048 ± 6 ppm and a duration of 1.20 h at a period of 2.2326 d, with signal-to-noise 365.3.
- The odd–even difference is 1.4 σ.
- The depth half a period later is -4 ± 6 ppm, -0.7 σ, a meaningful nondetection of a secondary eclipse.
- In the sheet the transit is U-shaped with sloped ingress and egress, the single-transit depths are stable, and the detrended light curve is clean.

**Competing explanations**
- The centroid shift in transit is 0.31 mas, 5.3 σ. This is small but significant, and a blend with a nearby star must be excluded.
- The share of the aperture's flux from the target is 1.000, which weakens the blend reading.
- The raw light curve in the sheet has a sharp ramp at its end, near day 1450. That ramp is instrumental and does not touch the transit signal.

**Verdict:** Top tier, third of the seven. The 5.3 σ centroid shift is what places it below ZTKWH-1.

### PTPRD-1
Sources: `reference/PTPRD-1.md`, `PTPRD-1.jpg`

**Transit evidence**
- The signal is a depth of 1,353 ± 20 ppm and a duration of 1.00 h at a period of 7.5289 d, observed in 127 transits with data.
- The odd and even depths agree: 1,363 ± 29 ppm against 1,345 ± 28 ppm, a difference of 0.5 σ.

**Competing explanations**
- **Grazing geometry:** a 1.00 h duration is short for a 7.5289 d period. In the sheet the fold is V-shaped rather than flat-bottomed. Together these point to a grazing geometry, which favours an eclipsing binary or a grazing companion.
- **Blend:** the centroid shift is 1.7 mas, 4.0 σ, and the share of the aperture's flux from the target is 0.942. Both leave room for a blend.
- **Secondary eclipse:** the depth half a period later is 42 ± 20 ppm, 2.1 σ. This is marginal and not a meaningful detection.
- **Data quality:** coverage in the sheet has large gaps. Even so, only 4 single transits are off the mean depth by over 3 σ.

**Verdict:** Middle tier, below the three clean signals because of the V-shape and the 4.0 σ centroid shift.

### FXLLX-1
Sources: `reference/FXLLX-1.md`, `FXLLX-1.jpg`

**Transit evidence**
- The signal is deep: a depth of 4,978 ± 9 ppm and a duration of 1.60 h at a period of 1.0565 d, with signal-to-noise 548.4.
- The odd and even depths agree: 4,964 ± 13 ppm against 4,993 ± 13 ppm, a difference of 1.6 σ.
- The depth half a period later is -28 ± 9 ppm, -3.1 σ. The sign is negative, so this is a slight brightening, not a secondary eclipse.
- In the sheet the fold is rounded, between U- and V-shaped.

**Competing explanations**
- The centroid shift in transit is 1.4 mas, 19.4 σ, a strong sign of a blend.
- The share of the target's flux in the aperture is 0.801.
- 242 single transits are off the mean depth by over 3 σ.
- In the sheet, the single-transit depths jump in blocks between about 4000 ppm and 6000 ppm. The blocks follow observing segments, which points to dilution that changes with the aperture. That is the signature of a contaminating eclipsing source, or of a hot giant planet diluted differently from segment to segment.

**Verdict:** Middle tier, below PTPRD-1 because of the 19.4 σ centroid shift.

### GWTHV-1
Sources: `reference/GWTHV-1.md`, `GWTHV-1.jpg`

**Transit evidence**
- The listed depth is 2,371 ± 3 ppm at a period of 1.1955 d.
- In the sheet, the single-transit depths cycle between about 0 ppm and 5000 ppm.
- The phase fold in the sheet is a broad, sinusoid-like dip, not a box.

**Competing explanations**
- **Secondary eclipse:** the depth half a period later is 1,052 ± 3 ppm, 359.9 σ, a decisive detection.
- **Odd–even difference:** 3.8 σ.
- **Blend:** the centroid shift is 237 mas, 37.1 σ.
- **Unstable depths:** 1,010 single transits are off the mean depth by over 3 σ.
- **Variability at the period:** the dossier records that periodic variability was removed before the search at 1.20 d, essentially the signal's own period, and lists re-detections at 1.0004 × and 0.99961 ×.
- This is an eclipsing binary or a rotational or ellipsoidal variable, possibly on a neighbouring star.

**Verdict:** Bottom tier.

### WGPFK-1
Sources: `reference/WGPFK-1.md`, `WGPFK-1.jpg`

**Transit evidence**
- The listed depth is 3,214 ± 13 ppm at a period of 0.54548 d.
- In the sheet, the phase fold is a continuous oscillation of about ±4000 ppm with several cycles inside ±6 h. The "transit" is one trough of that oscillation.

**Competing explanations**
- **Same depth half a period later:** 3,358 ± 13 ppm, 259.4 σ.
- **Odd–even difference:** 4.5 σ.
- **Unstable depths:** 560 single transits are off the mean depth by over 3 σ.
- **Re-detections after masking:** four, at 1.0000 × (SDE up to 256.2).
- This is stellar pulsation or another continuous variability, not a transit.

**Verdict:** Last of the seven, and a candidate for the bottom of the band.

### Open decisions for this part

1. **FXLLX-1: dossier and sheet disagree on dilution.**
   - The dossier gives one depth, 4,978 ± 9 ppm, and a share of the aperture's flux from the target of 1.000.
   - The sheet shows depths that change from segment to segment.
   - Recommendation: treat the signal as a probable blend, and keep it in the middle tier until per-segment depths are compared with the aperture's contamination.
2. **GWTHV-1: the "transit" may be an artefact.**
   - Variability was removed at 1.20 d, which is close to the 1.1955 d period, so the detected dip may be a residual of the detrending.
   - Recommendation: rank it as a variable star or eclipsing binary regardless of that question.
3. **ZTKWH-1 against LVCLS-1.**
   - The choice is between a 2.7 σ odd–even difference (ZTKWH-1) and a 5.3 σ centroid shift (LVCLS-1).
   - Recommendation: keep ZTKWH-1 above LVCLS-1, because blend evidence outweighs an odd–even tension that detrending can explain.

## Version 4

2026-12-16 16:22:44 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 2, M3 (google/gemini-4-neon))

Each entry below gives the single most discriminating next observation for that signal in final rank order (11 to 30), chosen for observing feasibility without altering the [Ranking](#ranking).

11. **GBBGS-1** (`reference/GBBGS-1.md`, `GBBGS-1.jpg`): Obtain high-resolution imaging and precision radial-velocity spectroscopy at quadrature phases of the `3.1774 d` period; an unblended host with a planetary-scale Doppler reflex amplitude confirms a transiting planet, whereas a close contaminating star or a multi-km/s velocity swing identifies a blended or on-target eclipsing binary.
12. **JXHLR-1** (`reference/JXHLR-1.md`, `JXHLR-1.jpg`): Obtain high-resolution imaging paired with precision radial-velocity monitoring at the `3.3149 d` ephemeris; confirming no nearby stellar blend and measuring a planetary-mass velocity semi-amplitude validates a planet, while a double-lined spectrum or stellar-mass reflex velocity refutes it.
13. **NCWBJ-1** (`reference/NCWBJ-1.md`, `NCWBJ-1.jpg`): Obtain high-resolution imaging and precision radial-velocity spectroscopy (with simultaneous stellar-activity indicators to account for the out-of-transit modulation in `NCWBJ-1.jpg`); a coherent planetary-scale Doppler signal at `1.9703 d` on an unblended star confirms a planet, whereas a close eclipsing contaminant or activity-driven line-profile variations rule it out.
14. **ZTKWH-1** (`reference/ZTKWH-1.md`, `ZTKWH-1.jpg`): Obtain multi-band transit photometry across consecutive odd and even transits plus reconnaissance spectroscopy to test the `2.7 σ` odd–even difference and `52` outlier transits; achromatic, equal odd/even depths and no stellar-mass radial-velocity swing confirm a planet (attributing depth scatter to the variability in `ZTKWH-1.jpg`), whereas chromatic or persistently unequal depths indicate a blended or grazing eclipsing binary.
15. **WBPSK-1** (`reference/WBPSK-1.md`, `WBPSK-1.jpg`): Obtain high-resolution imaging and multi-band photometry of consecutive odd and even transits to test the `2.6 σ` centroid shift (`0.25 mas, 2.6 σ`) and `2.7 σ` odd–even difference; an unblended target with achromatic, equal odd/even depths supports a planet, whereas a nearby faint eclipsing source or true odd–even depth inequality confirms a false positive.
16. **HCGKG-1** (`reference/HCGKG-1.md`, `HCGKG-1.jpg`): Obtain multi-band transit photometry and reconnaissance spectroscopy (monitoring activity indicators for the strong out-of-transit variability in `HCGKG-1.jpg`) to test the `-24 ± 7 ppm, -3.4 σ` half-period measurement; achromatic transits, a flat phase-0.5 baseline, and no large velocity swing support a planet, whereas chromatic depths or a stellar-mass Doppler signal indicate a binary or blend.
17. **LRBHT-1** (`reference/LRBHT-1.md`, `LRBHT-1.jpg`): Obtain high-resolution imaging and seeing-limited multi-band in-transit photometry at the `3.6435 d` period to test the `0.89 mas, 2.9 σ` centroid shift (`Share of the target's flux in the aperture` `0.724`); localizing the `1,087 ± 21 ppm` achromatic dip to the target supports a planet, whereas a deeper eclipse on a neighboring star identifies a background eclipsing binary.
18. **RFNFM-1** (`reference/RFNFM-1.md`, `RFNFM-1.jpg`): Obtain high-resolution imaging and pixel-level difference-image centroiding to resolve the `0.71 mas, 3.3 σ` centroid shift of this shallow (`122 ± 4 ppm`), `2.80 h` dip; confirming the transit on an unblended target justifies high-precision follow-up photometry, whereas an off-target centroid confirms a background blend.
19. **PTPRD-1** (`reference/PTPRD-1.md`, `PTPRD-1.jpg`): Obtain high-resolution imaging and seeing-limited multi-band transit photometry at the `7.5289 d` period to test the `1.7 mas, 4.0 σ` centroid shift, `2.1 σ` half-period hint (`42 ± 20 ppm, 2.1 σ`), and V-shaped profile in `PTPRD-1.jpg`; an off-target eclipse or chromatic V-shape confirms a blended or grazing eclipsing binary, while an on-target achromatic dip requires reconnaissance spectroscopy.
20. **LVCLS-1** (`reference/LVCLS-1.md`, `LVCLS-1.jpg`): Obtain high-resolution imaging and multi-band in-transit photometry to test the `0.31 mas, 5.3 σ` centroid shift and V-shaped `2,048 ± 6 ppm` dip in `LVCLS-1.jpg`; an off-target eclipsing neighbor or chromatic transit depths confirm a blend or grazing eclipsing binary, whereas an on-target achromatic dip requires reconnaissance spectroscopy.
21. **FXLLX-1** (`reference/FXLLX-1.md`, `FXLLX-1.jpg`): Obtain high-resolution imaging and seeing-limited in-transit photometry at the `1.0565 d` period to locate the source of the `1.4 mas, 19.4 σ` centroid shift and `4,978 ± 9 ppm` depth; detecting a deep eclipse on a nearby star confirms a background eclipsing binary, whereas an on-target event requires reconnaissance spectroscopy to rule out a stellar companion.
22. **JCRPX-1** (`reference/JCRPX-1.md`, `JCRPX-1.jpg`): Obtain seeing-limited multi-star in-transit photometry across the aperture during a `25.168 d` event; because the target contributes only `0.299` of the aperture flux and shifts by `4.5 mas, 21.9 σ`, resolved photometry immediately distinguishes an eclipse on a neighboring star from a genuine `11,714 ± 259 ppm` transit on the target.
23. **PNTBP-1** (`reference/PNTBP-1.md`, `PNTBP-1.jpg`): Obtain reconnaissance radial-velocity spectroscopy at quadrature phases of `2.4552 d` alongside high-resolution imaging to test the `30,305 ± 17 ppm` V-bottomed dip and `1.6 mas, 10.5 σ` centroid shift; a km/s-scale velocity swing, double-lined spectrum, or off-target eclipsing source confirms an eclipsing binary, whereas a sub-stellar velocity amplitude on an unblended target would be required to keep a giant-planet or brown-dwarf transit viable.
24. **NTCHT-1** (`reference/NTCHT-1.md`, `NTCHT-1.jpg`): Obtain seeing-limited photometry covering both primary and phase-0.5 secondary eclipses of the `0.78547 d` period to localize the `8.9 mas, 37.1 σ` centroid shift and `213 ± 7 ppm, 32.6 σ` secondary dip; identifying a nearby eclipsing binary definitively closes the candidate.
25. **HCHVG-1** (`reference/HCHVG-1.md`, `HCHVG-1.jpg`): Obtain reconnaissance spectroscopy and short-cadence multi-band photometry over a full `0.50486 d` cycle; confirming continuous stellar pulsation or a contact/ellipsoidal binary responsible for the `705 ± 2 ppm, 432.3 σ` half-period depth, `9.8 σ` odd–even difference, and sinusoidal waveform in `HCHVG-1.jpg` rules out a planetary transit.
26. **WGPFK-1** (`reference/WGPFK-1.md`, `WGPFK-1.jpg`): Obtain reconnaissance spectroscopy and short-cadence multi-band photometry across the `0.54548 d` cycle to test the `3,358 ± 13 ppm, 259.4 σ` half-period depth, `4.5 σ` odd–even difference, and `0.66 mas, 4.0 σ` centroid shift; confirming a contact/ellipsoidal binary or pulsating variable (on- or off-target) rules out a planet.
27. **MTMXP-1** (`reference/MTMXP-1.md`, `MTMXP-1.jpg`): Obtain two-epoch reconnaissance spectroscopy separated by a quarter of `0.60459 d` and multi-band phase-curve photometry; confirming a continuous variable or close binary matching the `3,255 ± 1 ppm, 2,286.3 σ` half-period depth, `10.6 σ` odd–even difference, and sinusoidal fold in `MTMXP-1.jpg` definitively rules out a planet.
28. **XDKZH-1** (`reference/XDKZH-1.md`, `XDKZH-1.jpg`): Obtain seeing-limited time-series photometry over one `0.52271 d` cycle to localize the `0.65 mas, 37.1 σ` centroid shift (plus reconnaissance spectroscopy if on-target); confirming a continuous variable star or ellipsoidal binary matching the `-908 ± 0 ppm, -2,257.5 σ` half-period measurement and pure sinusoid in `XDKZH-1.jpg` rules out a planetary transit.
29. **THSRM-1** (`reference/THSRM-1.md`, `THSRM-1.jpg`): Obtain multi-band phase-curve photometry and reconnaissance spectroscopy over the `0.72544 d` cycle to test the `281 ± 4 ppm, 76.4 σ` half-period depth, `8.4 σ` odd–even difference, `0.37 mas, 8.9 σ` centroid shift, and drifting single-transit depths in `THSRM-1.jpg`; confirming an eclipsing/ellipsoidal binary or evolving stellar variable (on- or off-target) rules out a planet.
30. **GWTHV-1** (`reference/GWTHV-1.md`, `GWTHV-1.jpg`): Obtain seeing-limited time-series photometry of the surrounding field at the `1.1955 d` period to identify the off-target eclipsing binary or variable responsible for the `237 mas, 37.1 σ` centroid shift and `1,052 ± 3 ppm, 359.9 σ` half-period depth; confirming the modulation on a neighboring star definitively closes the candidate.

### Open decisions

- **Rank 14 (`ZTKWH-1`) vs. Rank 15 (`WBPSK-1`)**: Both signals show a `2.7 σ` odd–even difference (`reference/ZTKWH-1.md`, `reference/WBPSK-1.md`), while `ZTKWH-1` has `52` outlier transits amid rotational variability (`ZTKWH-1.jpg`) and `WBPSK-1` has a `2.6 σ` centroid shift (`0.25 mas, 2.6 σ`). **Recommendation**: Keep `ZTKWH-1` ahead of `WBPSK-1` because its centroid shift is consistent with zero (`0.20 mas, 0.1 σ`), and reverse the order if high-resolution imaging clears `WBPSK-1` while odd/even photometry confirms a real depth asymmetry in `ZTKWH-1`.
- **Dossier vs. sheet tension in `HCGKG-1` (`reference/HCGKG-1.md`, `HCGKG-1.jpg`)**: The dossier reports a `-24 ± 7 ppm, -3.4 σ` depth half a period later, whereas `HCGKG-1.jpg` shows a visually flat phase-0.5 fold alongside strong out-of-transit variability. **Recommendation**: Treat the `-3.4 σ` half-period value as a likely detrending residual rather than a physical secondary eclipse, and confirm with detrended multi-band photometry.
- **Dossier vs. sheet morphology in `PNTBP-1` (`reference/PNTBP-1.md`, `PNTBP-1.jpg`)**: The dossier reports `Depth` `30,305 ± 17 ppm` and a `-56 ± 17 ppm, -3.3 σ` half-period depth, while `PNTBP-1.jpg` shows a deep V-bottomed dip reaching roughly 35,000 ppm with a flat phase-0.5 baseline. **Recommendation**: Keep `PNTBP-1` in the high-risk binary/blend tier (rank 23) and rely on reconnaissance spectroscopy plus high-resolution imaging to decide between an eclipsing binary and a grazing giant companion.

### Scope and exclusions

This document evaluates only the 20 signals in `reference/band.md` (and their individual dossiers `reference/<signal>.md` and plot sheets `<signal>.jpg`). It leaves out external archival queries, stellar-parameter estimation, transit-model fitting, pixel-level centroid re-reduction, and follow-up telescope scheduling or exposure-time calculations, as well as any analysis of the additional signals listed under "Alternatives found by the search" in the dossiers.

## Version 5

2026-12-16 16:23:44 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 3, M3 (google/gemini-4-neon))

Each entry below gives the single most discriminating next observation for that signal in final rank order (11 to 30), chosen for observing feasibility without altering the [Ranking](#ranking).

11. **GBBGS-1** (`reference/GBBGS-1.md`, `GBBGS-1.jpg`): Obtain high-resolution imaging and precision radial-velocity spectroscopy at quadrature phases of the `3.1774 d` period; an unblended host with a planetary-scale Doppler reflex amplitude confirms a transiting planet, whereas a close contaminating star or a multi-km/s velocity swing identifies a blended or on-target eclipsing binary.
12. **JXHLR-1** (`reference/JXHLR-1.md`, `JXHLR-1.jpg`): Obtain high-resolution imaging paired with precision radial-velocity monitoring at the `3.3149 d` ephemeris; confirming no nearby stellar blend and measuring a planetary-mass velocity semi-amplitude validates a planet, while a double-lined spectrum or stellar-mass reflex velocity refutes it.
13. **NCWBJ-1** (`reference/NCWBJ-1.md`, `NCWBJ-1.jpg`): Obtain high-resolution imaging and precision radial-velocity spectroscopy (with simultaneous stellar-activity indicators to account for the out-of-transit modulation in `NCWBJ-1.jpg`); a coherent planetary-scale Doppler signal at `1.9703 d` on an unblended star confirms a planet, whereas a close eclipsing contaminant or activity-driven line-profile variations rule it out.
14. **ZTKWH-1** (`reference/ZTKWH-1.md`, `ZTKWH-1.jpg`): Obtain multi-band transit photometry across consecutive odd and even transits plus reconnaissance spectroscopy to test the `2.7 σ` odd–even difference and `52` outlier transits; achromatic, equal odd/even depths and no stellar-mass radial-velocity swing confirm a planet (attributing depth scatter to the variability in `ZTKWH-1.jpg`), whereas chromatic or persistently unequal depths indicate a blended or grazing eclipsing binary.
15. **WBPSK-1** (`reference/WBPSK-1.md`, `WBPSK-1.jpg`): Obtain high-resolution imaging and multi-band photometry of consecutive odd and even transits to test the `2.6 σ` centroid shift (`0.25 mas, 2.6 σ`) and `2.7 σ` odd–even difference; an unblended target with achromatic, equal odd/even depths supports a planet, whereas a nearby faint eclipsing source or true odd–even depth inequality confirms a false positive.
16. **HCGKG-1** (`reference/HCGKG-1.md`, `HCGKG-1.jpg`): Obtain multi-band transit photometry and reconnaissance spectroscopy (monitoring activity indicators for the strong out-of-transit variability in `HCGKG-1.jpg`) to test the `-24 ± 7 ppm, -3.4 σ` half-period measurement; achromatic transits, a flat phase-0.5 baseline, and no large velocity swing support a planet, whereas chromatic depths or a stellar-mass Doppler signal indicate a binary or blend.
17. **LRBHT-1** (`reference/LRBHT-1.md`, `LRBHT-1.jpg`): Obtain high-resolution imaging and seeing-limited multi-band in-transit photometry at the `3.6435 d` period to test the `0.89 mas, 2.9 σ` centroid shift (`Share of the target's flux in the aperture` `0.724`); localizing the `1,087 ± 21 ppm` achromatic dip to the target supports a planet, whereas a deeper eclipse on a neighboring star identifies a background eclipsing binary.
18. **RFNFM-1** (`reference/RFNFM-1.md`, `RFNFM-1.jpg`): Obtain high-resolution imaging and pixel-level difference-image centroiding to resolve the `0.71 mas, 3.3 σ` centroid shift of this shallow (`122 ± 4 ppm`), `2.80 h` dip; confirming the transit on an unblended target justifies high-precision follow-up photometry, whereas an off-target centroid confirms a background blend.
19. **PTPRD-1** (`reference/PTPRD-1.md`, `PTPRD-1.jpg`): Obtain high-resolution imaging and seeing-limited multi-band transit photometry at the `7.5289 d` period to test the `1.7 mas, 4.0 σ` centroid shift, `2.1 σ` half-period hint (`42 ± 20 ppm, 2.1 σ`), and V-shaped profile in `PTPRD-1.jpg`; an off-target eclipse or chromatic V-shape confirms a blended or grazing eclipsing binary, while an on-target achromatic dip requires reconnaissance spectroscopy.
20. **LVCLS-1** (`reference/LVCLS-1.md`, `LVCLS-1.jpg`): Obtain high-resolution imaging and high-cadence multi-band in-transit photometry that resolves ingress, the transit floor, and egress to test the `0.31 mas, 5.3 σ` centroid shift and the sloped-ingress/egress, rounded-floor `2,048 ± 6 ppm` dip in `LVCLS-1.jpg`; an off-target eclipsing neighbor, a chromatic depth, or a pointed grazing profile confirms a blend or grazing eclipsing binary, whereas an on-target achromatic, flat-bottomed dip requires reconnaissance spectroscopy.
21. **FXLLX-1** (`reference/FXLLX-1.md`, `FXLLX-1.jpg`): Obtain high-resolution imaging and seeing-limited in-transit photometry at the `1.0565 d` period to locate the source of the `1.4 mas, 19.4 σ` centroid shift and `4,978 ± 9 ppm` depth; detecting a deep eclipse on a nearby star confirms a background eclipsing binary, whereas an on-target event requires reconnaissance spectroscopy to rule out a stellar companion.
22. **JCRPX-1** (`reference/JCRPX-1.md`, `JCRPX-1.jpg`): Obtain seeing-limited multi-star in-transit photometry across the aperture during a `25.168 d` event; because the target contributes only `0.299` of the aperture flux and shifts by `4.5 mas, 21.9 σ`, resolved photometry immediately distinguishes an eclipse on a neighboring star from a genuine `11,714 ± 259 ppm` transit on the target.
23. **PNTBP-1** (`reference/PNTBP-1.md`, `PNTBP-1.jpg`): Obtain reconnaissance radial-velocity spectroscopy at quadrature phases of `2.4552 d` alongside high-resolution imaging to test the `30,305 ± 17 ppm` V-bottomed dip and `1.6 mas, 10.5 σ` centroid shift; a km/s-scale velocity swing, double-lined spectrum, or off-target eclipsing source confirms an eclipsing binary, whereas a sub-stellar velocity amplitude on an unblended target would be required to keep a giant-planet or brown-dwarf transit viable.
24. **NTCHT-1** (`reference/NTCHT-1.md`, `NTCHT-1.jpg`): Obtain seeing-limited photometry covering both primary and phase-0.5 secondary eclipses of the `0.78547 d` period to localize the `8.9 mas, 37.1 σ` centroid shift and `213 ± 7 ppm, 32.6 σ` secondary dip; identifying a nearby eclipsing binary definitively closes the candidate.
25. **HCHVG-1** (`reference/HCHVG-1.md`, `HCHVG-1.jpg`): Obtain reconnaissance spectroscopy and short-cadence multi-band photometry over a full `0.50486 d` cycle; confirming continuous stellar pulsation or a contact/ellipsoidal binary responsible for the `705 ± 2 ppm, 432.3 σ` half-period depth, `9.8 σ` odd–even difference, and sinusoidal waveform in `HCHVG-1.jpg` rules out a planetary transit.
26. **WGPFK-1** (`reference/WGPFK-1.md`, `WGPFK-1.jpg`): Obtain reconnaissance spectroscopy and short-cadence multi-band photometry across the `0.54548 d` cycle to test the `3,358 ± 13 ppm, 259.4 σ` half-period depth, `4.5 σ` odd–even difference, and `0.66 mas, 4.0 σ` centroid shift; confirming a contact/ellipsoidal binary or pulsating variable (on- or off-target) rules out a planet.
27. **MTMXP-1** (`reference/MTMXP-1.md`, `MTMXP-1.jpg`): Obtain two-epoch reconnaissance spectroscopy separated by a quarter of `0.60459 d` and multi-band phase-curve photometry; confirming a continuous variable or close binary matching the `3,255 ± 1 ppm, 2,286.3 σ` half-period depth, `10.6 σ` odd–even difference, and sinusoidal fold in `MTMXP-1.jpg` definitively rules out a planet.
28. **XDKZH-1** (`reference/XDKZH-1.md`, `XDKZH-1.jpg`): Obtain seeing-limited time-series photometry over one `0.52271 d` cycle to localize the `0.65 mas, 37.1 σ` centroid shift (plus reconnaissance spectroscopy if on-target); confirming a continuous variable star or ellipsoidal binary matching the `-908 ± 0 ppm, -2,257.5 σ` half-period measurement and pure sinusoid in `XDKZH-1.jpg` rules out a planetary transit.
29. **THSRM-1** (`reference/THSRM-1.md`, `THSRM-1.jpg`): Obtain multi-band phase-curve photometry and reconnaissance spectroscopy over the `0.72544 d` cycle to test the `281 ± 4 ppm, 76.4 σ` half-period depth, `8.4 σ` odd–even difference, `0.37 mas, 8.9 σ` centroid shift, and drifting single-transit depths in `THSRM-1.jpg`; confirming an eclipsing/ellipsoidal binary or evolving stellar variable (on- or off-target) rules out a planet.
30. **GWTHV-1** (`reference/GWTHV-1.md`, `GWTHV-1.jpg`): Obtain seeing-limited time-series photometry of the surrounding field at the `1.1955 d` period to identify the off-target eclipsing binary or variable responsible for the `237 mas, 37.1 σ` centroid shift and `1,052 ± 3 ppm, 359.9 σ` half-period depth; confirming the modulation on a neighboring star definitively closes the candidate.

### Open decisions

This single consolidated list collects all unresolved ranking and interpretation questions across the document (superseding any partial list in [Evidence](#evidence)):

- **Rank 14 (`ZTKWH-1`) vs. Rank 15 (`WBPSK-1`)**: Both signals show a `2.7 σ` odd–even difference (`reference/ZTKWH-1.md`, `reference/WBPSK-1.md`), while `ZTKWH-1` has `52` outlier transits amid rotational variability (`ZTKWH-1.jpg`) and `WBPSK-1` has a `2.6 σ` centroid shift (`0.25 mas, 2.6 σ`). **Recommendation**: Keep `ZTKWH-1` ahead of `WBPSK-1` because its centroid shift is consistent with zero (`0.20 mas, 0.1 σ`), and reverse the order if high-resolution imaging clears `WBPSK-1` while odd/even photometry confirms a real depth asymmetry in `ZTKWH-1`.
- **`ZTKWH-1` vs. `LVCLS-1`**: The choice is between a `2.7 σ` odd–even difference (`ZTKWH-1`, `reference/ZTKWH-1.md`) and a `5.3 σ` centroid shift (`LVCLS-1`, `reference/LVCLS-1.md`). **Recommendation**: Keep `ZTKWH-1` above `LVCLS-1`, because significant blend evidence outweighs an odd–even tension that detrending around stellar variability can explain.
- **Transit-shape ambiguity in `LVCLS-1` (`reference/LVCLS-1.md`, `LVCLS-1.jpg`)**: The phase fold in `LVCLS-1.jpg` shows sloped ingress and egress with a rounded bottom that sits between a flat-bottomed U-shape and a grazing V-shape. **Recommendation**: Keep `LVCLS-1` at rank 20 pending high-cadence multi-band photometry that resolves ingress, the transit floor, and egress alongside high-resolution imaging.
- **Dossier vs. sheet tension in `HCGKG-1` (`reference/HCGKG-1.md`, `HCGKG-1.jpg`)**: The dossier reports a `-24 ± 7 ppm, -3.4 σ` depth half a period later, whereas `HCGKG-1.jpg` shows a visually flat phase-0.5 fold alongside strong out-of-transit variability. **Recommendation**: Treat the `-3.4 σ` half-period value as a likely detrending residual rather than a physical secondary eclipse, and confirm with detrended multi-band photometry.
- **Dossier vs. sheet dilution in `FXLLX-1` (`reference/FXLLX-1.md`, `FXLLX-1.jpg`)**: The dossier gives a single mean depth (`4,978 ± 9 ppm`) and `Share of the target's flux in the aperture` `0.801`, whereas `FXLLX-1.jpg` shows single-transit depths jumping in blocks by observing segment between roughly 4,000 ppm and 6,000 ppm. **Recommendation**: Treat `FXLLX-1` as a probable blend (rank 21) until resolved in-transit photometry and per-segment contamination checks locate the eclipsing source.
- **Dossier vs. sheet morphology in `PNTBP-1` (`reference/PNTBP-1.md`, `PNTBP-1.jpg`)**: The dossier reports `Depth` `30,305 ± 17 ppm` and a `-56 ± 17 ppm, -3.3 σ` half-period depth, while `PNTBP-1.jpg` shows a deep V-bottomed dip reaching roughly 35,000 ppm with a flat phase-0.5 baseline. **Recommendation**: Keep `PNTBP-1` in the high-risk binary/blend tier (rank 23) and rely on reconnaissance spectroscopy plus high-resolution imaging to decide between an eclipsing binary and a grazing giant companion.
- **Detrending-artefact ambiguity in `GWTHV-1` (`reference/GWTHV-1.md`, `GWTHV-1.jpg`)**: Periodic variability was removed at `1.20 d`, close to the `1.1955 d` signal period, so the detected dip may be a detrending residual. **Recommendation**: Keep `GWTHV-1` at the bottom of the band (rank 30) as a variable star or off-target eclipsing binary regardless of whether the dip is partly an artefact.

### Scope and exclusions

This document evaluates only the 20 signals in `reference/band.md` (and their individual dossiers `reference/<signal>.md` and plot sheets `<signal>.jpg`). It leaves out external archival queries, stellar-parameter estimation, transit-model fitting, pixel-level centroid re-reduction, and follow-up telescope scheduling or exposure-time calculations, as well as any analysis of the additional signals listed under "Alternatives found by the search" in the dossiers.

## Version 6

2026-12-16 16:25:17 CET · M1 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 3, M1 (openai/gpt-6.2-sol))

The entries follow the [Ranking](#ranking), with tiers based on planet likelihood, not ease of follow-up. A measured half-period nondetection constrains an eclipse of the tested shape at that phase and at the quoted precision; it does not rule out a fainter or phase-shifted eclipse. Single-event scatter is assessed alongside the event uncertainties and coverage, not treated as evidence that every predicted transit was observed.

### Planet-like candidates

#### 11. GBBGS-1
**Sources:** `reference/GBBGS-1.md`, `GBBGS-1.jpg`
**Transit evidence:** The `945 ± 8 ppm` dip lasts `1.40 h` and has a nearly flat floor with distinct shoulders. Odd and even folds agree (`0.0 σ`); the covered half-period window gives `-5 ± 8 ppm, -0.6 σ`, a sensitive nondetection relative to the primary. Individual depths show no obvious drift, with only three events beyond the dossier’s outlier threshold.
**Competing explanations:** The quiet folded baseline after detrending disfavors continuous variability or a trend residual. The `0.33 mas, 0.2 σ` centroid result gives no evidence for an offset source, but neither an unresolved blend nor a binary with a faint secondary is excluded.
**Verdict:** First because the shape, depth stability, and spatial and eclipse checks all agree. The additional search signal is not needed to make this case.

#### 12. JXHLR-1
**Sources:** `reference/JXHLR-1.md`, `JXHLR-1.jpg`
**Transit evidence:** A compact U-shaped dip of `1,211 ± 10 ppm` lasts `1.40 h`. Odd and even depths agree (`0.3 σ`), and the populated half-period panel gives `-9 ± 10 ppm, -0.9 σ`. There are few individual depth outliers and no conspicuous long-term drift.
**Competing explanations:** A flat folded baseline favors a localized event over continuous variability or an obvious detrending artifact. The `0.44 mas, 1.4 σ` centroid result gives no compelling blend evidence; an unresolved binary with a weak secondary remains possible.
**Verdict:** Just below GBBGS-1 on single-event consistency, but above NCWBJ-1 on the quieter light curve and clearer individual-event evidence.

#### 13. NCWBJ-1
**Sources:** `reference/NCWBJ-1.md`, `NCWBJ-1.jpg`
**Transit evidence:** The `340 ± 5 ppm`, `1.60 h` dip has a short, nearly flat floor that recurs in both parity folds. The odd–even difference is `0.9 σ`; the sampled half-period result of `-7 ± 5 ppm, -1.3 σ` provides no secondary detection. Individual events are noisy, with occasional outliers rather than a clear secular depth change.
**Competing explanations:** Strong structure in the raw light curve makes variability and detrending leakage worth considering, but the detrended fold shows a localized dip rather than a wave. The `0.38 mas, 0.9 σ` centroid result does not favor a displaced blend or exclude an unresolved one.
**Verdict:** Below the two steadier leaders, but ahead of ZTKWH-1 because the odd and even depths agree more closely and the single-event depths show less obvious structure.

#### 14. ZTKWH-1
**Sources:** `reference/ZTKWH-1.md`, `ZTKWH-1.jpg`
**Transit evidence:** The `742 ± 4 ppm`, `1.60 h` dip is rounded and U-like, with a short floor. The covered half-period test gives `4 ± 4 ppm, 1.2 σ`, a sensitive nondetection relative to the primary. The `2.7 σ` odd–even difference is a hint, not a secure alternation; the individual depths show structured scatter.
**Competing explanations:** Strong raw variability and imperfect detrending could contribute to the scatter and the parity difference. An eclipsing binary with unequal events remains possible, but the `0.20 mas, 0.1 σ` centroid result does not favor an offset blend.
**Verdict:** The clean centroid breaks the tie with WBPSK-1 despite the less stable depths. The condition for reversing that order is in [Open decisions](#open-decisions).

#### 15. WBPSK-1
**Sources:** `reference/WBPSK-1.md`, `WBPSK-1.jpg`
**Transit evidence:** A shallow, flat-bottomed `427 ± 6 ppm` dip lasts `1.40 h`. The single-event depths scatter without obvious drift. The covered half-period window is flat (`0 ± 6 ppm, -0.0 σ`); the odd–even difference of `2.7 σ` is suggestive but not decisive.
**Competing explanations:** The flat folded baseline and absence of an alternative search detection favor a discrete event over persistent modulation. The `0.25 mas, 2.6 σ` centroid hint leaves a faint blend in play, and a real depth alternation would favor an eclipsing binary.
**Verdict:** Below ZTKWH-1 on localization, but above HCGKG-1 because WBPSK-1 has a cleaner baseline and more consistent single-event depths.

#### 16. HCGKG-1
**Sources:** `reference/HCGKG-1.md`, `HCGKG-1.jpg`
**Transit evidence:** The `378 ± 7 ppm`, `1.60 h` dip is flat-bottomed in the fold and recurs in both parity panels (`1.6 σ` odd–even difference). Individual depths include conspicuous outliers. The covered half-period panel looks flat at the plotted scale, while the dossier fit gives `-24 ± 7 ppm, -3.4 σ`: a brightening, not an eclipse.
**Competing explanations:** Strong raw modulation makes residual stellar variability or detrending bias plausible. The `0.38 mas, 1.8 σ` centroid result provides no compelling evidence for a displaced blend, but does not exclude an unresolved binary.
**Verdict:** Below WBPSK-1 because of the variability and depth outliers; above LRBHT-1 because the centroid is less concerning. The half-period baseline question remains open.

#### 17. LRBHT-1
**Sources:** `reference/LRBHT-1.md`, `LRBHT-1.jpg`
**Transit evidence:** The `1,087 ± 21 ppm`, `1.20 h` dip has a short, nearly flat floor. Odd and even events agree (`0.3 σ`). The sampled half-period window gives `31 ± 21 ppm, 1.5 σ`: no convincing secondary at that precision. The time series has long gaps, but observed events mostly cluster around the fitted depth.
**Competing explanations:** Strong raw variability makes the detrending worth checking, though both parity folds retain a discrete dip. The `0.89 mas, 2.9 σ` centroid hint keeps a blend in play; a binary with a weak secondary is not excluded.
**Verdict:** The clearer primary shape and weaker centroid concern put it above RFNFM-1, despite the gaps and strong raw variability.

#### 18. RFNFM-1
**Sources:** `reference/RFNFM-1.md`, `RFNFM-1.jpg`
**Transit evidence:** A broad, nearly box-like `122 ± 4 ppm` feature lasts `2.80 h` at `1.1292 d`. Odd and even folds agree (`0.3 σ`), and the populated half-period window gives `3 ± 4 ppm, 0.8 σ`. Individual events are noisy; the repeatable feature is clearer in the stack than in the single-event panel.
**Competing explanations:** A shallow signal is vulnerable to baseline residuals, but both parity folds show a dip rather than a continuous wave. The `0.71 mas, 3.3 σ` centroid hint and the broad relative duration warrant checking for a diluted eclipse and verifying the ephemeris; duration alone does not determine the geometry.
**Verdict:** Last in the planet-like tier: weaker localization than LRBHT-1, but a less grazing-looking profile and a cleaner half-period check than PTPRD-1.

### Elevated blend or eclipsing-binary risk

#### 19. PTPRD-1
**Sources:** `reference/PTPRD-1.md`, `PTPRD-1.jpg`
**Transit evidence:** The `1,353 ± 20 ppm` dip lasts `1.00 h` at `7.5289 d` and looks V-shaped. Odd and even depths agree (`0.5 σ`). The covered half-period result, `42 ± 20 ppm, 2.1 σ`, is a marginal hint, not a detection. The observing gaps limit the single-event check, but few measured events are outliers.
**Competing explanations:** A grazing planet could give this shape, as could a grazing binary. The `1.7 mas, 4.0 σ` centroid shift also makes a blend credible. The repeatable localized dip argues against continuous variability, though the gaps limit checks for segment-dependent systematics.
**Verdict:** Just above LVCLS-1 because the centroid evidence for displacement is weaker and the observed depths are more consistent, despite the sharper V and the half-period hint.

#### 20. LVCLS-1
**Sources:** `reference/LVCLS-1.md`, `LVCLS-1.jpg`
**Transit evidence:** The `2,048 ± 6 ppm`, `1.20 h` dip has sloped sides and a rounded minimum with no securely flat floor: more V-like than box-like, but not proof of grazing. Odd and even depths agree (`1.4 σ`); the populated half-period window gives `-4 ± 6 ppm, -0.7 σ`. Individual depths cluster around the fit but include numerous outliers.
**Competing explanations:** The `0.31 mas, 5.3 σ` centroid shift is small but significant, warranting a blend check despite the dossier’s target-dominated aperture estimate. A grazing binary remains viable. The raw series has a late ramp; neither its origin nor its effect on the fit is established.
**Verdict:** Below PTPRD-1 on centroid significance and individual-depth consistency, but above FXLLX-1 because the spatial and segment-dependent evidence against it is weaker.

#### 21. FXLLX-1
**Sources:** `reference/FXLLX-1.md`, `FXLLX-1.jpg`
**Transit evidence:** A rounded dip with a short floor has a fitted depth of `4,978 ± 9 ppm` and duration of `1.60 h`. Odd and even depths agree (`1.6 σ`). The covered half-period result is `-28 ± 9 ppm, -3.1 σ`, a brightening rather than a secondary eclipse. Single-event depths change in blocks.
**Competing explanations:** The `1.4 mas, 19.4 σ` centroid shift makes a blend a serious possibility. The depth blocks could reflect changes in aperture losses or dilution, or another segment-dependent reduction effect; they do not by themselves locate the eclipsed source. The discrete fold is less consistent with continuous stellar variability alone.
**Verdict:** Below LVCLS-1 because of the stronger centroid anomaly and depth changes, but above JCRPX-1 because the aperture is less crowded according to the dossiers and the dip has a clearer floor.

#### 22. JCRPX-1
**Sources:** `reference/JCRPX-1.md`, `JCRPX-1.jpg`
**Transit evidence:** The deep, pointed `11,714 ± 259 ppm` dip lasts `1.20 h` at `25.168 d`. Odd and even depths match (`0.1 σ`). The half-period panel is populated but noisy (`-133 ± 277 ppm, -0.5 σ`): it argues against a comparable secondary, not a much fainter one. Individual depths show substantial scatter.
**Competing explanations:** The target supplies a minority of the aperture flux, and the `4.5 mas, 21.9 σ` centroid shift makes an eclipse on another source the leading explanation. The short, pointed profile also allows grazing geometry. Variable dilution or systematics could affect the depths, but continuous variability alone is less persuasive than an eclipse given the discrete fold.
**Verdict:** Below FXLLX-1 on crowding and shape, just above PNTBP-1 because the parity agreement is stronger and the fitted event is less deep. Localization could readily change that order.

#### 23. PNTBP-1
**Sources:** `reference/PNTBP-1.md`, `PNTBP-1.jpg`
**Transit evidence:** The `30,305 ± 17 ppm`, `1.40 h` box fit describes a deep event with a rounded V-like minimum that extends below the fitted box. Both parity folds show it, though the depth difference is `3.0 σ`. The sampled half-period test gives `-56 ± 17 ppm, -3.3 σ`, not a secondary dip. Many individual depths are inconsistent with the mean at their reported precision.
**Competing explanations:** The depth and sloping shape favor a grazing stellar eclipse over a conventional planetary transit; depth alone does not establish companion size. The `1.6 mas, 10.5 σ` centroid shift keeps an unresolved blend or a centroid systematic in play despite the target-dominated aperture estimate. Strong raw modulation may affect the baseline but does not readily explain the discrete recurring drop.
**Verdict:** Last in this tier: a grazing giant companion remains possible, but the shape, depth, parity hint, and centroid collectively favor a binary or blend. It stays above NTCHT-1 because it lacks a positive half-period eclipse detection.

### Likely eclipsing binaries or continuous variables

#### 24. NTCHT-1
**Sources:** `reference/NTCHT-1.md`, `NTCHT-1.jpg`
**Transit evidence:** The `283 ± 7 ppm`, `1.40 h` primary is localized and the odd and even depths agree (`0.9 σ`), although individual events are noisy. The half-period panel contains a separate dip at `213 ± 7 ppm, 32.6 σ`, not merely a gap or a fitted trough on a smooth wave.
**Competing explanations:** Two eclipse-like dips, a `8.9 mas, 37.1 σ` centroid shift, and a same-period recovery at `1.0000 ×` favor an eclipsing binary, possibly blended. Raw variability and residual baseline structure may affect the exact depths but do not erase the second dip.
**Verdict:** Highest in the rejection tier only because the primary still resembles a discrete transit. The two dips and centroid shift outweigh that resemblance.

#### 25. HCHVG-1
**Sources:** `reference/HCHVG-1.md`, `HCHVG-1.jpg`
**Transit evidence:** The fitted `592 ± 2 ppm`, `1.60 h` event sits in a continuous oscillation, not an isolated U or V. The half-period statistic is `705 ± 2 ppm, 432.3 σ`, but the sheet shows another part of that waveform rather than a clean secondary eclipse. There is a `9.8 σ` parity difference and widespread single-event depth scatter.
**Competing explanations:** Repeated recovery at `1.0000 ×` after masking supports residual coherent modulation. Stellar pulsation, binary modulation, or a systematic are more plausible than a transit box. The `0.13 mas, 1.1 σ` centroid result does not favor a displaced source.
**Verdict:** Below NTCHT-1 because no discrete primary is resolved; narrowly above WGPFK-1 because the centroid gives less reason to suspect an additional off-target source.

#### 26. WGPFK-1
**Sources:** `reference/WGPFK-1.md`, `WGPFK-1.jpg`
**Transit evidence:** The `3,214 ± 13 ppm`, `1.00 h` box falls on one trough of a continuous wave. The half-period depth, `3,358 ± 13 ppm, 259.4 σ`, corresponds to a similarly deep trough, not a separately resolved eclipse. The odd–even difference is `4.5 σ`, and individual fitted depths scatter widely.
**Competing explanations:** Repeated `1.0000 ×` masking recoveries favor a coherent variable or binary modulation over an isolated transit. The `0.66 mas, 4.0 σ` centroid shift leaves open a blended variable; an instrumental origin for the modulation is not ruled out by the sheet alone.
**Verdict:** Below HCHVG-1 on the blend concern, but above MTMXP-1 on the weaker parity inconsistency and less pervasive single-event disagreement.

#### 27. MTMXP-1
**Sources:** `reference/MTMXP-1.md`, `MTMXP-1.jpg`
**Transit evidence:** The fitted `3,035 ± 1 ppm`, `1.00 h` event is part of a nearly sinusoidal fold. The sampled half-period trough is `3,255 ± 1 ppm, 2,286.3 σ`; it is not an isolated secondary. Odd and even fitted depths differ by `10.6 σ`, and most individual depths disagree with the mean at the reported precision.
**Competing explanations:** Repeated `1.0000 ×` recoveries and the continuous waveform favor stellar variability or binary modulation, possibly affected by the reduction. The dossier’s centroid significance is consistent with zero, so a displaced blend is not required.
**Verdict:** Below WGPFK-1 because of the stronger parity and single-event inconsistencies. It stays above XDKZH-1 because there is no corresponding significant centroid anomaly.

#### 28. XDKZH-1
**Sources:** `reference/XDKZH-1.md`, `XDKZH-1.jpg`
**Transit evidence:** The nominal `986 ± 0 ppm`, `1.00 h` event is a trough in an uninterrupted oscillation. The measured half-period value is `-908 ± 0 ppm, -2,257.5 σ`, matching a bright crest, not a secondary eclipse. The `2.8 σ` parity difference is modest, but individual fitted depths scatter broadly.
**Competing explanations:** Repeated `1.0000 ×` recoveries show that masking the box does not remove the periodic structure. An intrinsic or blended variable, binary modulation, or a systematic explains the continuous wave better than a transit. The `0.65 mas, 37.1 σ` centroid shift adds a strong localization concern.
**Verdict:** Below MTMXP-1 on localization. Above THSRM-1 only because the individual fitted depths show less obvious secular evolution.

#### 29. THSRM-1
**Sources:** `reference/THSRM-1.md`, `THSRM-1.jpg`
**Transit evidence:** The nominal `4,088 ± 4 ppm`, `1.40 h` event lies on an asymmetric, continuously modulated fold. The half-period fit `281 ± 4 ppm, 76.4 σ` samples a shallower trough, not a cleanly isolated eclipse. The odd–even difference is `8.4 σ`, and individual fitted depths evolve strongly over the observing span.
**Competing explanations:** Repeated `1.0000 ×` recoveries, depth evolution, and the `0.37 mas, 8.9 σ` centroid shift favor evolving stellar or binary modulation, possibly blended or affected by changing dilution or reduction. A stable transit does not naturally explain the entire pattern.
**Verdict:** Below XDKZH-1 because coherent depth evolution compounds the continuous waveform; above GWTHV-1 because its evidence for a displaced source is less extreme.

#### 30. GWTHV-1
**Sources:** `reference/GWTHV-1.md`, `GWTHV-1.jpg`
**Transit evidence:** The `2,371 ± 3 ppm`, `2.00 h` fit sits on a broad, sinusoid-like trough. The sampled half-period trough is `1,052 ± 3 ppm, 359.9 σ`; this is strong evidence for phased dimming there, not necessarily a separate eclipse. The odd–even difference is `3.8 σ`, and single-event depths vary in pronounced cycles.
**Competing explanations:** The `237 mas, 37.1 σ` centroid shift strongly favors a displaced source or severe aperture-related contamination. The dossier records variability removal at `1.20 d`, close to the fitted `1.1955 d` period, and near-period recoveries after masking. A blended binary or variable, potentially reshaped by detrending, fits better than a stable on-target transit.
**Verdict:** Last because the localization anomaly, cyclic depth changes, and non-transit morphology reinforce one another.

### Evidence decisions still open

- **GBBGS-1 vs. JXHLR-1:** The lead rests on the steadier single-event series and closer parity agreement in `reference/GBBGS-1.md` and `GBBGS-1.jpg`, compared with `reference/JXHLR-1.md` and `JXHLR-1.jpg`. **Recommendation:** Keep the order unless resolved observations locate the GBBGS-1 dip on a contaminant while retaining JXHLR-1 on target.
- **LVCLS-1 morphology and the 19–20 boundary:** The box summary in `reference/LVCLS-1.md` does not settle whether the rounded minimum in `LVCLS-1.jpg` has a short floor. The sheet looks more V-like than box-like, but the label is not secure. **Recommendation:** Keep PTPRD-1 ahead on centroid significance and depth consistency (`reference/PTPRD-1.md`, `PTPRD-1.jpg`); reverse if independent photometry localizes LVCLS-1 on target and resolves a floor while the PTPRD-1 localization remains suspect. Check whether excluding the late ramp changes the LVCLS-1 fold before assigning the ramp any cause.
- **FXLLX-1 aperture fractions versus changing depths:** In `reference/FXLLX-1.md`, `0.801` is the share **of the target’s flux in the aperture**; `1.000` is the share **of the aperture’s flux from the target**. Neither summary settles why `FXLLX-1.jpg` shows depth blocks. **Recommendation:** Keep the blend flag and compare depths and event localization by segment before attributing the changes to dilution.
- **PNTBP-1 box depth versus the plotted minimum:** The `30,305 ± 17 ppm` depth in `reference/PNTBP-1.md` is a box-fit summary; the minimum in `PNTBP-1.jpg` extends below the box. **Recommendation:** Retain the dossier depth and describe the minimum qualitatively; do not quote a plot-derived depth or infer a companion size from the box alone. Keep JCRPX-1 ahead provisionally, but reverse if PNTBP-1 is localized on target and a stellar-mass companion is excluded while JCRPX-1 is localized to an eclipsing contaminant (`reference/JCRPX-1.md`, `JCRPX-1.jpg`).
- **GWTHV-1 intrinsic waveform versus reduction residual:** The close match between the removed and recovered periods in `reference/GWTHV-1.md` leaves the waveform’s origin uncertain, even though `GWTHV-1.jpg` is not transit-like. **Recommendation:** Keep it last and compare independently extracted, spatially resolved light curves before deciding whether the troughs are eclipses or residual modulation.

## Version 7

2026-12-16 16:26:16 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 4, M2 (anthropic/claude-opus-5-5))

The entries follow the [Ranking](#ranking) and are grouped in tiers by planet likelihood, not by ease of follow-up. A measured half-period nondetection constrains an eclipse of the tested shape at that phase and at the quoted precision. It does not rule out a fainter or phase-shifted eclipse. Single-event scatter is judged together with the event uncertainties and the coverage. It is not taken as evidence that every predicted transit was observed.

### Planet-like candidates

#### 11. GBBGS-1
**Sources:** `reference/GBBGS-1.md`, `GBBGS-1.jpg`
**Transit evidence:**
- The `945 ± 8 ppm` dip lasts `1.40 h`. It has a nearly flat floor with distinct shoulders.
- Odd and even folds agree (`0.0 σ`).
- The covered half-period window gives `-5 ± 8 ppm, -0.6 σ`. This is a sensitive nondetection relative to the primary.
- Individual depths show no obvious drift. Only three events lie beyond the dossier's outlier threshold.

**Competing explanations:**
- The quiet folded baseline after detrending disfavors continuous variability or a trend residual.
- The `0.33 mas, 0.2 σ` centroid result gives no evidence for an offset source.
- Neither an unresolved blend nor a binary with a faint secondary is excluded.

**Verdict:** First, because the shape, the depth stability, and the spatial and eclipse checks all agree. The additional search signal is not needed to make this case.

#### 12. JXHLR-1
**Sources:** `reference/JXHLR-1.md`, `JXHLR-1.jpg`
**Transit evidence:**
- A compact U-shaped dip of `1,211 ± 10 ppm` lasts `1.40 h`.
- Odd and even depths agree (`0.3 σ`).
- The populated half-period panel gives `-9 ± 10 ppm, -0.9 σ`.
- There are few individual depth outliers and no conspicuous long-term drift.

**Competing explanations:**
- A flat folded baseline favors a localized event over continuous variability or an obvious detrending artifact.
- The `0.44 mas, 1.4 σ` centroid result gives no compelling blend evidence.
- An unresolved binary with a weak secondary remains possible.

**Verdict:** Just below GBBGS-1 on single-event consistency. It sits above NCWBJ-1 because its light curve is quieter and its individual-event evidence is clearer.

#### 13. NCWBJ-1
**Sources:** `reference/NCWBJ-1.md`, `NCWBJ-1.jpg`
**Transit evidence:**
- The `340 ± 5 ppm`, `1.60 h` dip has a short, nearly flat floor that recurs in both parity folds.
- The odd–even difference is `0.9 σ`.
- The sampled half-period result of `-7 ± 5 ppm, -1.3 σ` gives no secondary detection.
- Individual events are noisy. They show occasional outliers rather than a clear secular depth change.

**Competing explanations:**
- Strong structure in the raw light curve makes variability and detrending leakage worth considering. The detrended fold, however, shows a localized dip rather than a wave.
- The `0.38 mas, 0.9 σ` centroid result neither favors a displaced blend nor excludes an unresolved one.

**Verdict:** Below the two steadier leaders. It stays ahead of ZTKWH-1 because its odd and even depths agree more closely and its single-event depths show less obvious structure.

#### 14. ZTKWH-1
**Sources:** `reference/ZTKWH-1.md`, `ZTKWH-1.jpg`
**Transit evidence:**
- The `742 ± 4 ppm`, `1.60 h` dip is rounded and U-like, with a short floor.
- The covered half-period test gives `4 ± 4 ppm, 1.2 σ`. This is a sensitive nondetection relative to the primary.
- The `2.7 σ` odd–even difference is a hint, not a secure alternation.
- The individual depths show structured scatter.

**Competing explanations:**
- Strong raw variability and imperfect detrending could cause both the scatter and the parity difference.
- An eclipsing binary with unequal events remains possible.
- The `0.20 mas, 0.1 σ` centroid result does not favor an offset blend.

**Verdict:** The clean centroid breaks the tie with WBPSK-1, despite the less stable depths. The condition that would reverse this order is listed under Open decisions in [Next observations](#next-observations).

#### 15. WBPSK-1
**Sources:** `reference/WBPSK-1.md`, `WBPSK-1.jpg`
**Transit evidence:**
- A shallow, flat-bottomed `427 ± 6 ppm` dip lasts `1.40 h`.
- The single-event depths scatter without obvious drift.
- The covered half-period window is flat (`0 ± 6 ppm, -0.0 σ`).
- The odd–even difference of `2.7 σ` is suggestive but not decisive.

**Competing explanations:**
- The flat folded baseline and the absence of an alternative search detection favor a discrete event over persistent modulation.
- The `0.25 mas, 2.6 σ` centroid hint leaves a faint blend in play.
- A real depth alternation would favor an eclipsing binary.

**Verdict:** Below ZTKWH-1 on localization. It sits above HCGKG-1 because its baseline is cleaner and its single-event depths are more consistent.

#### 16. HCGKG-1
**Sources:** `reference/HCGKG-1.md`, `HCGKG-1.jpg`
**Transit evidence:**
- The `378 ± 7 ppm`, `1.60 h` dip is flat-bottomed in the fold.
- It recurs in both parity panels (`1.6 σ` odd–even difference).
- Individual depths include conspicuous outliers.
- The covered half-period panel looks flat at the plotted scale. The dossier fit, however, gives `-24 ± 7 ppm, -3.4 σ`, which is a brightening, not an eclipse.

**Competing explanations:**
- Strong raw modulation makes residual stellar variability or detrending bias plausible.
- The `0.38 mas, 1.8 σ` centroid result gives no compelling evidence for a displaced blend.
- An unresolved binary is not excluded.

**Verdict:** Below WBPSK-1 because of the variability and the depth outliers. It sits above LRBHT-1 because its centroid is less concerning. The half-period baseline question remains open.

#### 17. LRBHT-1
**Sources:** `reference/LRBHT-1.md`, `LRBHT-1.jpg`
**Transit evidence:**
- The `1,087 ± 21 ppm`, `1.20 h` dip has a short, nearly flat floor.
- Odd and even events agree (`0.3 σ`).
- The sampled half-period window gives `31 ± 21 ppm, 1.5 σ`: no convincing secondary at that precision.
- The time series has long gaps, but the observed events mostly cluster around the fitted depth.

**Competing explanations:**
- Strong raw variability makes the detrending worth checking. Both parity folds, however, retain a discrete dip.
- The `0.89 mas, 2.9 σ` centroid hint keeps a blend in play.
- A binary with a weak secondary is not excluded.

**Verdict:** The clearer primary shape and the weaker centroid concern place it above RFNFM-1, despite the gaps and the strong raw variability.

#### 18. RFNFM-1
**Sources:** `reference/RFNFM-1.md`, `RFNFM-1.jpg`
**Transit evidence:**
- A broad, nearly box-like `122 ± 4 ppm` feature lasts `2.80 h` at `1.1292 d`.
- Odd and even folds agree (`0.3 σ`).
- The populated half-period window gives `3 ± 4 ppm, 0.8 σ`.
- Individual events are noisy. The repeating feature is clearer in the stack than in the single-event panel.

**Competing explanations:**
- A shallow signal is vulnerable to baseline residuals. Both parity folds, however, show a dip rather than a continuous wave.
- The `0.71 mas, 3.3 σ` centroid hint and the long duration relative to the period call for checking for a diluted eclipse and verifying the ephemeris. Duration alone does not determine the geometry.

**Verdict:** Last in the planet-like tier. Its localization is weaker than LRBHT-1's. It stays above PTPRD-1 because its profile looks less grazing and its half-period check is cleaner.

### Elevated blend or eclipsing-binary risk

#### 19. PTPRD-1
**Sources:** `reference/PTPRD-1.md`, `PTPRD-1.jpg`
**Transit evidence:**
- The `1,353 ± 20 ppm` dip lasts `1.00 h` at `7.5289 d` and looks V-shaped.
- Odd and even depths agree (`0.5 σ`).
- The covered half-period result, `42 ± 20 ppm, 2.1 σ`, is a marginal hint, not a detection.
- The observing gaps limit the single-event check, but few measured events are outliers.

**Competing explanations:**
- A grazing planet could give this shape, and so could a grazing binary.
- The `1.7 mas, 4.0 σ` centroid shift also makes a blend credible.
- The repeating localized dip argues against continuous variability. The gaps, however, limit checks for segment-dependent systematics.

**Verdict:** Just above LVCLS-1, because its centroid evidence for displacement is weaker and its observed depths are more consistent. This holds despite the sharper V and the half-period hint.

#### 20. LVCLS-1
**Sources:** `reference/LVCLS-1.md`, `LVCLS-1.jpg`
**Transit evidence:**
- The `2,048 ± 6 ppm`, `1.20 h` dip has sloped sides and a rounded minimum with no securely flat floor. It is more V-like than box-like, but that is not proof of grazing.
- Odd and even depths agree (`1.4 σ`).
- The populated half-period window gives `-4 ± 6 ppm, -0.7 σ`.
- Individual depths cluster around the fit but include numerous outliers.

**Competing explanations:**
- The `0.31 mas, 5.3 σ` centroid shift is small but significant. It warrants a blend check despite the dossier's target-dominated aperture estimate.
- A grazing binary remains viable.
- The raw series has a late ramp. Neither its origin nor its effect on the fit is established.

**Verdict:** Below PTPRD-1 on centroid significance and individual-depth consistency. It sits above FXLLX-1 because the spatial and segment-dependent evidence against it is weaker.

#### 21. FXLLX-1
**Sources:** `reference/FXLLX-1.md`, `FXLLX-1.jpg`
**Transit evidence:**
- A rounded dip with a short floor has a fitted depth of `4,978 ± 9 ppm` and a duration of `1.60 h`.
- Odd and even depths agree (`1.6 σ`).
- The covered half-period result is `-28 ± 9 ppm, -3.1 σ`, a brightening rather than a secondary eclipse.
- Single-event depths change in blocks.

**Competing explanations:**
- The `1.4 mas, 19.4 σ` centroid shift makes a blend a serious possibility.
- The depth blocks could reflect changes in aperture losses, in dilution, or another segment-dependent reduction effect. They do not by themselves locate the eclipsed source.
- The discrete fold fits poorly with continuous stellar variability alone.

**Verdict:** Below LVCLS-1 because of the stronger centroid anomaly and the depth changes. It sits above JCRPX-1 because the dossiers show a less crowded aperture and the dip has a clearer floor.

#### 22. JCRPX-1
**Sources:** `reference/JCRPX-1.md`, `JCRPX-1.jpg`
**Transit evidence:**
- The deep, pointed `11,714 ± 259 ppm` dip lasts `1.20 h` at `25.168 d`.
- Odd and even depths match (`0.1 σ`).
- The half-period panel is populated but noisy (`-133 ± 277 ppm, -0.5 σ`). It argues against a comparable secondary, not against a much fainter one.
- Individual depths show substantial scatter.

**Competing explanations:**
- The target supplies a minority of the aperture flux. Together with the `4.5 mas, 21.9 σ` centroid shift, this makes an eclipse on another source the leading explanation.
- The short, pointed profile also allows grazing geometry.
- Variable dilution or systematics could affect the depths. Continuous variability alone is less persuasive than an eclipse, given the discrete fold.

**Verdict:** Below FXLLX-1 on crowding and shape. It sits just above PNTBP-1 because its parity agreement is stronger and its fitted event is less deep. Localization could readily change that order.

#### 23. PNTBP-1
**Sources:** `reference/PNTBP-1.md`, `PNTBP-1.jpg`
**Transit evidence:**
- The `30,305 ± 17 ppm`, `1.40 h` box fit describes a deep event. Its rounded, V-like minimum extends below the fitted box.
- Both parity folds show the event, though the depth difference is `3.0 σ`.
- The sampled half-period test gives `-56 ± 17 ppm, -3.3 σ`, not a secondary dip.
- Many individual depths are inconsistent with the mean at their reported precision.

**Competing explanations:**
- The depth and the sloping shape favor a grazing stellar eclipse over a conventional planetary transit. Depth alone does not establish the companion's size.
- The `1.6 mas, 10.5 σ` centroid shift keeps an unresolved blend or a centroid systematic in play, despite the target-dominated aperture estimate.
- Strong raw modulation may affect the baseline but does not readily explain the discrete, recurring drop.

**Verdict:** Last in this tier. A grazing giant companion remains possible, but the shape, depth, parity hint and centroid together favor a binary or blend. It stays above NTCHT-1 because it has no positive half-period eclipse detection.

### Likely eclipsing binaries or continuous variables

#### 24. NTCHT-1
**Sources:** `reference/NTCHT-1.md`, `NTCHT-1.jpg`
**Transit evidence:**
- The `283 ± 7 ppm`, `1.40 h` primary is localized.
- Odd and even depths agree (`0.9 σ`), although individual events are noisy.
- The half-period panel contains a separate dip at `213 ± 7 ppm, 32.6 σ`. This is not a gap or a fitted trough on a smooth wave.

**Competing explanations:**
- Two eclipse-like dips, an `8.9 mas, 37.1 σ` centroid shift and a same-period recovery at `1.0000 ×` together favor an eclipsing binary, possibly blended.
- Raw variability and residual baseline structure may affect the exact depths, but they do not erase the second dip.

**Verdict:** Highest in the rejection tier only because the primary still resembles a discrete transit. The two dips and the centroid shift outweigh that resemblance.

#### 25. HCHVG-1
**Sources:** `reference/HCHVG-1.md`, `HCHVG-1.jpg`
**Transit evidence:**
- The fitted `592 ± 2 ppm`, `1.60 h` event sits in a continuous oscillation, not an isolated U or V.
- The half-period statistic is `705 ± 2 ppm, 432.3 σ`. The sheet shows this as another part of the same waveform, not a clean secondary eclipse.
- There is a `9.8 σ` parity difference and widespread single-event depth scatter.

**Competing explanations:**
- Repeated recovery at `1.0000 ×` after masking supports residual coherent modulation.
- Stellar pulsation, binary modulation or a systematic are more plausible than a transit box.
- The `0.13 mas, 1.1 σ` centroid result does not favor a displaced source.

**Verdict:** Below NTCHT-1 because no discrete primary is resolved. It sits narrowly above WGPFK-1 because its centroid gives less reason to suspect an additional off-target source.

#### 26. WGPFK-1
**Sources:** `reference/WGPFK-1.md`, `WGPFK-1.jpg`
**Transit evidence:**
- The `3,214 ± 13 ppm`, `1.00 h` box falls on one trough of a continuous wave.
- The half-period depth, `3,358 ± 13 ppm, 259.4 σ`, corresponds to a similarly deep trough, not a separately resolved eclipse.
- The odd–even difference is `4.5 σ`, and individual fitted depths scatter widely.

**Competing explanations:**
- Repeated `1.0000 ×` masking recoveries favor a coherent variable or binary modulation over an isolated transit.
- The `0.66 mas, 4.0 σ` centroid shift leaves a blended variable possible.
- The sheet alone does not rule out an instrumental origin for the modulation.

**Verdict:** Below HCHVG-1 on the blend concern. It sits above MTMXP-1 because its parity inconsistency is weaker and its single-event disagreement is less pervasive.

#### 27. MTMXP-1
**Sources:** `reference/MTMXP-1.md`, `MTMXP-1.jpg`
**Transit evidence:**
- The fitted `3,035 ± 1 ppm`, `1.00 h` event is part of a nearly sinusoidal fold.
- The sampled half-period trough is `3,255 ± 1 ppm, 2,286.3 σ`. It is not an isolated secondary.
- Odd and even fitted depths differ by `10.6 σ`.
- Most individual depths disagree with the mean at the reported precision.

**Competing explanations:**
- Repeated `1.0000 ×` recoveries and the continuous waveform favor stellar variability or binary modulation, possibly affected by the reduction.
- The dossier's centroid significance is consistent with zero, so a displaced blend is not required.

**Verdict:** Below WGPFK-1 because of the stronger parity and single-event inconsistencies. It stays above XDKZH-1 because it has no corresponding significant centroid anomaly.

#### 28. XDKZH-1
**Sources:** `reference/XDKZH-1.md`, `XDKZH-1.jpg`
**Transit evidence:**
- The nominal `986 ± 0 ppm`, `1.00 h` event is a trough in an uninterrupted oscillation.
- The measured half-period value is `-908 ± 0 ppm, -2,257.5 σ`. It matches a bright crest, not a secondary eclipse.
- The `2.8 σ` parity difference is modest, but individual fitted depths scatter broadly.

**Competing explanations:**
- Repeated `1.0000 ×` recoveries show that masking the box does not remove the periodic structure.
- An intrinsic or blended variable, binary modulation or a systematic explains the continuous wave better than a transit.
- The `0.65 mas, 37.1 σ` centroid shift adds a strong localization concern.

**Verdict:** Below MTMXP-1 on localization. It sits above THSRM-1 only because its individual fitted depths show less obvious secular evolution.

#### 29. THSRM-1
**Sources:** `reference/THSRM-1.md`, `THSRM-1.jpg`
**Transit evidence:**
- The nominal `4,088 ± 4 ppm`, `1.40 h` event lies on an asymmetric, continuously modulated fold.
- The half-period fit, `281 ± 4 ppm, 76.4 σ`, samples a shallower trough, not a cleanly isolated eclipse.
- The odd–even difference is `8.4 σ`.
- Individual fitted depths evolve strongly over the observing span.

**Competing explanations:**
- Repeated `1.0000 ×` recoveries, the depth evolution and the `0.37 mas, 8.9 σ` centroid shift favor evolving stellar or binary modulation. That modulation may be blended or affected by changing dilution or reduction.
- A stable transit does not naturally explain the whole pattern.

**Verdict:** Below XDKZH-1 because coherent depth evolution compounds the continuous waveform. It sits above GWTHV-1 because its evidence for a displaced source is less extreme.

#### 30. GWTHV-1
**Sources:** `reference/GWTHV-1.md`, `GWTHV-1.jpg`
**Transit evidence:**
- The `2,371 ± 3 ppm`, `2.00 h` fit sits on a broad, sinusoid-like trough.
- The sampled half-period trough is `1,052 ± 3 ppm, 359.9 σ`. This is strong evidence for phased dimming at that phase, not necessarily for a separate eclipse.
- The odd–even difference is `3.8 σ`.
- Single-event depths vary in pronounced cycles.

**Competing explanations:**
- The `237 mas, 37.1 σ` centroid shift strongly favors a displaced source or severe aperture-related contamination.
- The dossier records variability removal at `1.20 d`, close to the fitted `1.1955 d` period, and near-period recoveries after masking.
- A blended binary or variable, possibly reshaped by detrending, fits better than a stable on-target transit.

**Verdict:** Last, because the localization anomaly, the cyclic depth changes and the non-transit shape reinforce one another.

### Evidence decisions still open

These items add to the consolidated Open decisions list in [Next observations](#next-observations).

- **GBBGS-1 vs. JXHLR-1:** GBBGS-1 leads on a steadier single-event series and closer parity agreement (`reference/GBBGS-1.md`, `GBBGS-1.jpg`), compared with `reference/JXHLR-1.md` and `JXHLR-1.jpg`.
  - **Recommendation:** Keep the order unless resolved observations locate the GBBGS-1 dip on a contaminant while JXHLR-1 stays on target.
- **LVCLS-1 shape and the 19–20 boundary:** The box summary in `reference/LVCLS-1.md` does not settle whether the rounded minimum in `LVCLS-1.jpg` has a short floor. The sheet looks more V-like than box-like, but that label is not secure.
  - **Recommendation:** Keep PTPRD-1 ahead on centroid significance and depth consistency (`reference/PTPRD-1.md`, `PTPRD-1.jpg`).
  - Reverse the order if independent photometry places LVCLS-1 on target and resolves a floor while the PTPRD-1 localization remains suspect.
  - Before assigning the late ramp any cause, check whether excluding it changes the LVCLS-1 fold.
- **FXLLX-1 aperture fractions versus changing depths:** In `reference/FXLLX-1.md`, `0.801` is the share **of the target's flux in the aperture**, and `1.000` is the share **of the aperture's flux from the target**. Neither figure explains why `FXLLX-1.jpg` shows depth blocks.
  - **Recommendation:** Keep the blend flag. Compare depths and event localization segment by segment before attributing the changes to dilution.
- **PNTBP-1 box depth versus the plotted minimum:** The `30,305 ± 17 ppm` depth in `reference/PNTBP-1.md` is a box-fit summary. The minimum in `PNTBP-1.jpg` extends below the box.
  - **Recommendation:** Keep the dossier depth and describe the minimum qualitatively. Do not quote a depth read from the plot or infer a companion size from the box alone.
  - Keep JCRPX-1 ahead provisionally. Reverse the order if PNTBP-1 is localized on target and a stellar-mass companion is excluded, while JCRPX-1 is traced to an eclipsing contaminant (`reference/JCRPX-1.md`, `JCRPX-1.jpg`).
- **GWTHV-1 intrinsic waveform versus reduction residual:** The removed and recovered periods in `reference/GWTHV-1.md` are close, which leaves the waveform's origin uncertain, even though `GWTHV-1.jpg` is not transit-like.
  - **Recommendation:** Keep it last. Compare independently extracted, spatially resolved light curves before deciding whether the troughs are eclipses or residual modulation.
