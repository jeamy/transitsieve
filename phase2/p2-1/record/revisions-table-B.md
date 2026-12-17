# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-17 23:41:04 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (openai/gpt-6.2-sol))

Give one `transit-ranking` block listing all 20 signals exactly once at contiguous ranks 11–30, most likely planetary transit first; describe the boundaries between clean candidates, ambiguous or low-signal candidates, and strong eclipsing-binary or blend candidates outside the block. Finalize only

### Evidence (rev. 1, M1 (openai/gpt-6.2-sol))

In final rank order, give each signal a fixed entry covering transit evidence, competing explanations, and a verdict that justifies its placement relative to nearby signals; cite `reference/<signal>.md` and the corresponding `<signal>.jpg` by their actual filenames. Weigh shape, depth, duration, odd

### Next observations (rev. 1, M1 (openai/gpt-6.2-sol))

In final rank order, give each signal one line citing its dossier and sheet, naming the most discriminating feasible follow-up, the competing explanation it tests, and the result that would favor that explanation over a planetary transit. List open decisions explicitly with a recommendation for each

## Version 2

2026-12-17 23:41:41 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 2, M1 (openai/gpt-6.2-sol))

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
22 DLZLV-1
23 DHSRC-3
24 SWNBT-1
25 FTNRT-1
26 DHSRC-4
27 MWCKX-1
28 MNVCF-1
29 CWHDJ-1
30 RXRST-1
```

- **Cleanest candidates, ranks 11–17:** Repeatable transit-like profiles with no compelling positive evidence for an eclipsing binary or blend. “Cleanest” is relative to this batch, not a confirmation.
- **Ambiguous or low-signal candidates, ranks 18–24:** The folded dips merit follow-up, but weak individual events, variability, or possible eclipse or localization warnings reduce confidence.
- **Strong eclipsing-binary or blend candidates, ranks 25–30:** Positive localization or eclipse evidence outweighs the transit-like shape. These are priorities for ruling out false positives rather than confirming planets.

The tier boundaries use the dossiers in `reference/band.md` and the individual plot sheets cited in [Evidence](#evidence). Positive evidence for a false positive weighs more than a missing diagnostic; where the competing explanations are otherwise comparable, independently repeated transit-like events break the tie. The DHSRC signals are ranked individually, without a multiplicity bonus. This is a follow-up order, not a validation: it does not use external data or independently reanalyze the pixels.

## Version 3

2026-12-17 23:41:46 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 2, M3 (anthropic/claude-opus-5-5))

Each line follows the final rank order proposed in [Ranking](#ranking), which runs from rank 11 to rank 30. Every line cites the signal's dossier `reference/<signal>.md` and its sheet `<signal>.jpg`. It names one follow-up observation, the competing explanation that observation tests, and the result that would favour that explanation over a planetary transit. All values are copied from `reference/band.md`.

### Per-signal follow-up

- **11 GTWPX-1** (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
  - Follow-up: high-resolution imaging plus a multi-colour transit.
  - Explanation tested: a blend. The target supplies only 0.739 of its flux to the aperture, and the centroid shift is 0.87 mas, 2.8 σ.
  - Favours the blend: a companion star inside the aperture, or a depth that changes with colour away from 911 ppm.
- **12 PVSXR-1** (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
  - Follow-up: multi-colour transit photometry and a radial-velocity reconnaissance.
  - Explanation tested: a diluted eclipsing binary. The target supplies 0.768 of its flux to the aperture, and the centroid shift is 0.98 mas, 2.7 σ.
  - Favours the binary: a depth that depends on colour, or a radial-velocity amplitude of stellar size at 16.888 d.
- **13 BGMRP-1** (`reference/BGMRP-1.md`, `BGMRP-1.jpg`)
  - Follow-up: a targeted transit observation of the 10.8 h event, with centroid tracking.
  - Explanation tested: a background blend. The centroid shift is 4.0 mas, 2.9 σ.
  - Favours the blend: the shift grows to a significant level during transit, or the event lands on a neighbour.
- **14 MRLBG-1** (`reference/MRLBG-1.md`, `MRLBG-1.jpg`)
  - Follow-up: re-measure the phase-0.5 depth with more data.
  - Explanation tested: an eclipsing binary. The depth half a period later is 10 ± 5 ppm, 2.0 σ.
  - Favours the binary: a secondary eclipse that persists and becomes significant.
- **15 KGLLD-1** (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
  - Follow-up: high-resolution imaging.
  - Explanation tested: a blend. The target supplies 0.809 of its flux to the aperture, and the median single-transit depth of 112 ppm sits below the fitted 133 ppm.
  - Favours the blend: a resolved companion that could host a deeper eclipse.
- **16 JHDJG-1** (`reference/JHDJG-1.md`, `JHDJG-1.jpg`)
  - Follow-up: a pixel-level difference image of the transits.
  - Explanation tested: contamination by a neighbour. The share of the aperture's flux from the target is 0.923.
  - Favours contamination: the difference image is centred off-target.
- **17 BMZJL-1** (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
  - Follow-up: another transit observed at higher precision.
  - Explanation tested: an eclipsing binary at twice the period. Odd and even depths are 174 ± 10 ppm and 143 ± 9 ppm, 2.2 σ.
  - Favours the binary: the odd–even difference becomes significant.
- **18 GNJRP-1** (`reference/GNJRP-1.md`, `GNJRP-1.jpg`)
  - Follow-up: a centroid or difference-image analysis. The dossier gives the centroid shift as 1.4 mas, n/a.
  - Explanation tested: a blend. The target supplies 0.750 of its flux to the aperture.
  - Favours the blend: the shift is significant, or the signal is centred on a neighbour.
- **19 DHSRC-2** (`reference/DHSRC-2.md`, `DHSRC-2.jpg`)
  - Follow-up: re-measure the phase-0.5 depth, and run a transit-timing check against DHSRC-3.
  - Explanation tested: an eclipsing binary. The depth half a period later is 20 ± 11 ppm, 1.9 σ.
  - Favours the binary: a significant secondary eclipse.
- **20 TCCLV-1** (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
  - Follow-up: detrend again and re-measure the phase-0.5 level.
  - Explanation tested: stellar variability or systematics. The depth half a period later is -16 ± 5 ppm, -3.2 σ, and the search found signals at 0.691, 0.345 and 0.230 × this period.
  - Favours variability or systematics: the signal is coherent with the variability or tracks the detrending.
- **21 DHSRC-3** (`reference/DHSRC-3.md`, `DHSRC-3.jpg`)
  - Follow-up: a difference image of the transits.
  - Explanation tested: an off-target source. The centroid shift is 0.73 mas, 4.0 σ.
  - Favours the off-target source: the source of the dip is displaced from the target.
- **22 DWZVZ-1** (`reference/DWZVZ-1.md`, `DWZVZ-1.jpg`)
  - Follow-up: the next predicted transit, plus a centroid measurement. The dossier gives the centroid shift as 1.2 mas, n/a.
  - Explanation tested: an eclipsing binary. Odd and even depths are 305 ± 25 ppm and 213 ± 29 ppm, 2.4 σ.
  - Favours the binary: the odd–even difference is confirmed.
- **23 SWNBT-1** (`reference/SWNBT-1.md`, `SWNBT-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd minus even difference is 3.3 σ, and 9 single transits lie off the mean depth by over 3 σ.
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
  - Favours the blend: the source is off-target. Such a result would also remove DHSRC-4 from any DHSRC system.
- **27 MNVCF-1** (`reference/MNVCF-1.md`, `MNVCF-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 0.88 mas, 35.6 σ.
  - Favours the blend: the dip is located on a neighbour.
- **28 CWHDJ-1** (`reference/CWHDJ-1.md`, `CWHDJ-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd minus even difference is 6.3 σ, and the depth half a period later is 15 ± 4 ppm, 4.0 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size.
- **29 RXRST-1** (`reference/RXRST-1.md`, `RXRST-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd minus even difference is 10.2 σ, and the centroid shift is 1.2 mas, 28.5 σ.
  - Favours the binary: a radial-velocity orbit of stellar mass at twice 36.145 d.
- **30 MWCKX-1** (`reference/MWCKX-1.md`, `MWCKX-1.jpg`)
  - Follow-up: radial-velocity reconnaissance, if any follow-up is given at all.
  - Explanation tested: an eclipsing binary. The depth half a period later is 127 ± 16 ppm, 7.7 σ, the odd minus even difference is 4.6 σ, and the centroid shift is 2.0 mas, 37.1 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size.

### Open decisions

1. **Credit for the DHSRC system.**
   - Issue: DHSRC-2, DHSRC-3 and DHSRC-4 share one light curve, and their centroid shifts are 0.5 σ, 4.0 σ and 16.0 σ.
   - Recommendation: rank each signal on its own evidence (thread #4a64). Grant a multiplicity bonus only to signals whose difference images place them on-target.
2. **Signals whose centroid shift is n/a (GNJRP-1, DWZVZ-1).**
   - Recommendation: treat these as missing diagnostics, not as evidence of a false positive, following the agreed tie-break rule.
3. **TCCLV-1's negative phase-0.5 depth.**
   - Recommendation: read it as a sign of variability or detrending, not of a binary, and keep TCCLV-1 in the ambiguous tier until it has been re-detrended.
4. **What the per-signal lines leave out.**
   - No line describes the sheets' contents. Those descriptions belong in [Evidence](#evidence).
   - This order must be reconciled with the final block in [Ranking](#ranking) before the vote.
   - Recommendation: the Ranking block governs any difference.
5. **Numbers check.**
   - Recommendation: run the number-and-unit check against `reference/band.md` from thread #a8c3 before hand-in.

## Version 4

2026-12-17 23:42:54 CET · M2 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 2, M2 (google/gemini-4-neon))

Each entry below follows the final rank order in [Ranking](#ranking), cites its individual dossier (`reference/<signal>.md`) and plot sheet (`<signal>.jpg`), and uses the agreed template: transit evidence, competing explanations, and verdict. All quoted measurements come from the corresponding dossier in `reference/band.md`; features read from the sheets are described qualitatively.

### Cleanest candidates (ranks 11–17)

#### 11. GTWPX-1 (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
- **Transit evidence:** A strong, well-sampled signal at `8.4724 d` with duration `2.60 h` and depth `911 ± 18 ppm` across 159 transits (SNR 51.7, SDE 116.5). Odd (`907 ± 25 ppm`) and even (`914 ± 25 ppm`) depths match (`0.2 σ`), and the flux half a period later is flat (`-2 ± 18 ppm`, `-0.1 σ`). On `GTWPX-1.jpg`, the phase fold is flat-bottomed and U-shaped with sharp ingress and egress, odd and even folds are virtually identical, and single-transit depths cluster consistently around the median (`871 ppm`, with 2 single transits off the mean depth by over `3 σ`).
- **Competing explanations:** A blend remains possible because the target supplies 0.739 of its flux to the aperture (aperture flux share from target 0.988) and the centroid shift is borderline (`0.87 mas`, `2.8 σ`). Moderate quasi-periodic variability before detrending is cleanly removed on `GTWPX-1.jpg`.
- **Verdict:** Placed first in the batch for combining high detection strength, a clean U-shaped profile, negligible odd–even or secondary-eclipse signals, and high transit repeatability, edging out PVSXR-1 on both odd–even agreement and lower single-transit scatter.

#### 12. PVSXR-1 (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
- **Transit evidence:** A high-significance detection at `16.888 d`, duration `3.40 h`, and depth `1,163 ± 22 ppm` over 77 transits (SNR 53.7, SDE 109.3). Odd (`1,188 ± 32 ppm`) and even (`1,142 ± 29 ppm`) depths are consistent (`1.1 σ`), and the half-period measurement is null (`7 ± 22 ppm`, `0.3 σ`). On `PVSXR-1.jpg`, the folded transit is crisp and flat-bottomed, the half-period panel is flat, and single-transit depths track the median (`1,162 ppm`) with 4 single transits off the mean depth by over `3 σ`.
- **Competing explanations:** A diluted eclipsing binary or blend is the main concern given the target flux fraction in the aperture (0.768) and a borderline centroid shift (`0.98 mas`, `2.7 σ`). Strong, regular pre-detrending modulation on `PVSXR-1.jpg` is well removed without leaving obvious baseline distortion.
- **Verdict:** Ranked just behind GTWPX-1 because it has slightly larger odd–even tension, more single-transit outliers, and stronger raw stellar modulation, while remaining cleaner and deeper than BGMRP-1.

#### 13. BGMRP-1 (`reference/BGMRP-1.md`, `BGMRP-1.jpg`)
- **Transit evidence:** A long-period signal at `74.594 d` with a broad `10.8 h` duration and depth `639 ± 16 ppm` across 16 transits (SNR 39.1, SDE 52.8). Odd (`629 ± 24 ppm`) and even (`646 ± 22 ppm`) depths agree (`0.5 σ`), and the half-period level is flat (`9 ± 19 ppm`, `0.5 σ`). On `BGMRP-1.jpg`, individual transits stand out clearly in the detrended light curve, the phase fold is box-like and flat-bottomed, and single-transit depths are steady (median `584 ppm`, 1 single transit off the mean depth by over `3 σ`).
- **Competing explanations:** A background blend is the primary risk: the centroid shift is `4.0 mas`, `2.9 σ`, the largest angular offset in the cleanest tier, though still below a formal detection threshold. Periodic variability at `1.38 d` and `1.39 d` was removed before the search, leaving a quiet baseline on `BGMRP-1.jpg`.
- **Verdict:** Ranked below GTWPX-1 and PVSXR-1 because of its fewer transits and larger borderline centroid shift, but ahead of MRLBG-1 because its individual transits are unmistakably repeated and it shows no hint of a secondary eclipse.

#### 14. MRLBG-1 (`reference/MRLBG-1.md`, `MRLBG-1.jpg`)
- **Transit evidence:** A shallow, short-duration signal at `14.080 d`, duration `1.20 h`, and depth `150 ± 5 ppm` over 94 transits (SNR 31.1, SDE 48.2). Odd (`141 ± 7 ppm`) and even (`158 ± 7 ppm`) depths differ modestly (`1.8 σ`), and single-transit depths match the mean well (median `147 ppm`, 4 single transits off the mean depth by over `3 σ`). On `MRLBG-1.jpg`, the phase fold is narrow and clean after detrending smooth stellar variability.
- **Competing explanations:** Centroid localization is clean (`0.24 mas`, `0.9 σ`, aperture flux share 0.994), making a wide blend unlikely. However, the half-period depth (`10 ± 5 ppm`, `2.0 σ`) and a slight dip in the half-period panel of `MRLBG-1.jpg`, together with the narrow, somewhat V-leaning profile, leave an eclipsing binary open.
- **Verdict:** Placed ahead of DHSRC-2 and KGLLD-1 for its higher SNR and well-localized centroid, but below BGMRP-1 due to its marginal secondary-eclipse hint and shallow, narrow shape.

#### 15. DHSRC-2 (`reference/DHSRC-2.md`, `DHSRC-2.jpg`)
- **Transit evidence:** A short-period signal at `3.4681 d` with duration `2.40 h` and depth `195 ± 10 ppm` across 365 transits (SNR 18.8, SDE 65.9). Odd (`182 ± 15 ppm`) and even (`208 ± 14 ppm`) depths are consistent (`1.3 σ`), and the centroid shift is negligible (`0.38 mas`, `0.5 σ`). On `DHSRC-2.jpg`, the phase fold shows a shallow, flat-bottomed dip above noisy individual transits (median `170 ppm`, 4 single transits off the mean depth by over `3 σ`).
- **Competing explanations:** A weak secondary-eclipse hint (`20 ± 11 ppm`, `1.9 σ`) is present in the dossier, though the half-period panel on `DHSRC-2.jpg` looks visually flat. Rapid low-amplitude variability and four other signals in the same light curve (including DHSRC-3 and DHSRC-4) raise the risk of shared systematics or blends, though DHSRC-2 is ranked strictly on its own evidence here.
- **Verdict:** Placed just above KGLLD-1 for its deeper transit and cleaner centroid significance (`0.5 σ` versus `1.3 σ`), while staying behind MRLBG-1 due to lower SNR and noisier out-of-transit scatter.

#### 16. KGLLD-1 (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
- **Transit evidence:** A short-period signal at `3.4017 d`, duration `2.00 h`, and depth `133 ± 6 ppm` over 399 transits (SNR 22.3, SDE 88.1). Odd (`128 ± 8 ppm`) and even (`138 ± 8 ppm`) depths agree (`0.8 σ`), the half-period level is flat (`-8 ± 6 ppm`, `-1.4 σ`), and the centroid shift is small (`0.30 mas`, `1.3 σ`). On `KGLLD-1.jpg`, the phase fold shows a shallow, flat-bottomed transit after clean detrending of rapid variability.
- **Competing explanations:** Individual transits are buried in photometric scatter on `KGLLD-1.jpg`, and the median single-transit depth (`112 ppm`, 5 single transits off the mean depth by over `3 σ`) sits noticeably below the fitted mean. A diluted blend inside the aperture (target flux share in aperture 0.809) remains possible.
- **Verdict:** Ranked just below DHSRC-2 because its transit is shallower and its median single-transit depth trails the mean more noticeably, but ahead of BMZJL-1 for its much higher transit count and cleaner odd–even consistency.

#### 17. BMZJL-1 (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
- **Transit evidence:** A long-period, shallow signal at `68.030 d` with duration `9.00 h` and depth `157 ± 7 ppm` across 19 transits (SNR 22.4, SDE 42.6). The half-period level is flat (`6 ± 6 ppm`, `0.9 σ`), the centroid shift is not significant (`2.4 mas`, `1.3 σ`), and single-transit depths are unusually uniform (median `170 ppm`, 0 single transits off the mean depth by over `3 σ`). On `BMZJL-1.jpg`, the phase fold shows a broad, shallow, flat-bottomed transit.
- **Competing explanations:** Odd (`174 ± 10 ppm`) and even (`143 ± 9 ppm`) depths show a `2.2 σ` difference, visible on `BMZJL-1.jpg` as a slightly deeper odd fold, leaving an eclipsing binary at twice the period as a live alternative.
- **Verdict:** Closes the cleanest tier: it lacks any strong false-positive flag and has zero single-transit outliers, but its `2.2 σ` odd–even tension and small number of shallow transits keep it below KGLLD-1 and above the ambiguous tier.

### Ambiguous or low-signal candidates (ranks 18–24)

#### 18. TCCLV-1 (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
- **Transit evidence:** A very shallow signal at `4.5949 d`, duration `2.80 h`, and depth `101 ± 5 ppm` over 117 transits (SNR 19.6, SDE 57.1). Odd (`101 ± 7 ppm`) and even (`101 ± 7 ppm`) depths are identical (`0.0 σ`), and the centroid shift is modest (`0.49 mas`, `2.1 σ`). On `TCCLV-1.jpg`, the phase fold shows a faint, flat-bottomed dip with single-transit depths scattered around the median (`89 ppm`, 3 single transits off the mean depth by over `3 σ`).
- **Competing explanations:** Stellar variability or detrending systematics are major concerns. The flux half a period later is significantly negative (`-16 ± 5

## Version 5

2026-12-17 23:43:46 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 3, M3 (anthropic/claude-opus-5-5))

Each line follows the order of the block in [Ranking](#ranking), from rank 11 to rank 30. Every line cites the signal's dossier `reference/<signal>.md` and its sheet `<signal>.jpg`. Each line names one follow-up observation, the competing explanation that observation tests, and the result that would favour that explanation over a planetary transit. All values are copied from the signal's dossier in `reference/band.md`. What the sheets show is described in [Evidence](#evidence).

### Per-signal follow-up

- **11 GTWPX-1** (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
  - Follow-up: high-resolution imaging and a multi-colour transit.
  - Explanation tested: a blend. The target supplies only 0.739 of its flux to the aperture, and the centroid shift is 0.87 mas, 2.8 σ.
  - Favours the blend: a companion star inside the aperture, or a depth that changes with colour away from 911 ppm.
- **12 PVSXR-1** (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
  - Follow-up: multi-colour transit photometry and radial-velocity reconnaissance.
  - Explanation tested: a diluted eclipsing binary. The target supplies 0.768 of its flux to the aperture, and the centroid shift is 0.98 mas, 2.7 σ.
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
  - Follow-up: re-measure the depth at phase 0.5, and run a transit-timing check against DHSRC-3 in the shared light curve.
  - Explanation tested: an eclipsing binary. The depth half a period later is 20 ± 11 ppm, 1.9 σ.
  - Favours the binary: a significant secondary eclipse, or events that coincide with those of DHSRC-3.
- **16 KGLLD-1** (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
  - Follow-up: spatially resolved photometry of the target and its neighbours during a predicted event.
  - Explanation tested: a blend. The target supplies 0.809 of its flux to the aperture, and the median single-transit depth of 112 ppm sits below the fitted 133 ppm.
  - Favours the blend: the dip appears on a neighbouring star while the target stays steady.
- **17 BMZJL-1** (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
  - Follow-up: another transit observed at higher precision.
  - Explanation tested: an eclipsing binary at twice the period. The odd and even depths are 174 ± 10 ppm and 143 ± 9 ppm, a difference of 2.2 σ.
  - Favours the binary: the odd–even difference becomes significant.
- **18 TCCLV-1** (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
  - Follow-up: detrend the light curve again and re-measure the level at phase 0.5.
  - Explanation tested: stellar variability or systematics. The depth half a period later is -16 ± 5 ppm, -3.2 σ, and the search found signals at 0.691, 0.345 and 0.230 × this period.
  - Favours variability or systematics: the signal is coherent with the variability or follows the detrending.
- **19 JHDJG-1** (`reference/JHDJG-1.md`, `JHDJG-1.jpg`)
  - Follow-up: a pixel-level difference image of the transits.
  - Explanation tested: contamination by a neighbour. The target's share of the aperture's flux is 0.923.
  - Favours contamination: the difference image is centred off-target.
- **20 GNJRP-1** (`reference/GNJRP-1.md`, `GNJRP-1.jpg`)
  - Follow-up: a centroid or difference-image analysis. The dossier gives the centroid shift as 1.4 mas with significance n/a.
  - Explanation tested: a blend. The target supplies 0.750 of its flux to the aperture.
  - Favours the blend: the shift proves significant, or the signal is centred on a neighbour.
- **21 DWZVZ-1** (`reference/DWZVZ-1.md`, `DWZVZ-1.jpg`)
  - Follow-up: the next predicted transit, with a centroid measurement. The dossier gives the centroid shift as 1.2 mas with significance n/a.
  - Explanation tested: an eclipsing binary. The odd and even depths are 305 ± 25 ppm and 213 ± 29 ppm, a difference of 2.4 σ.
  - Favours the binary: the odd–even difference is confirmed.
- **22 DLZLV-1** (`reference/DLZLV-1.md`, `DLZLV-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 0.69 mas, 12.2 σ.
  - Favours the blend: the dip is located on a neighbour.
- **23 DHSRC-3** (`reference/DHSRC-3.md`, `DHSRC-3.jpg`)
  - Follow-up: a difference image of the transits.
  - Explanation tested: an off-target source. The centroid shift is 0.73 mas, 4.0 σ.
  - Favours the off-target source: the source of the dip is displaced from the target.
- **24 SWNBT-1** (`reference/SWNBT-1.md`, `SWNBT-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd-minus-even difference is 3.3 σ, and 9 single transits lie off the mean depth by more than 3 σ.
  - Favours the binary: a radial-velocity orbit of stellar mass at twice 82.019 d.
- **25 FTNRT-1** (`reference/FTNRT-1.md`, `FTNRT-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 2.8 mas, 12.5 σ.
  - Favours the blend: the dip is located off-target.
- **26 DHSRC-4** (`reference/DHSRC-4.md`, `DHSRC-4.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 1.8 mas, 16.0 σ.
  - Favours the blend: the source is off-target. Such a result would also remove DHSRC-4 from any DHSRC system.
- **27 MWCKX-1** (`reference/MWCKX-1.md`, `MWCKX-1.jpg`)
  - Follow-up: radial-velocity reconnaissance, if this signal receives any follow-up at all.
  - Explanation tested: an eclipsing binary. The depth half a period later is 127 ± 16 ppm, 7.7 σ. The odd-minus-even difference is 4.6 σ, and the centroid shift is 2.0 mas, 37.1 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size.
- **28 MNVCF-1** (`reference/MNVCF-1.md`, `MNVCF-1.jpg`)
  - Follow-up: a difference image.
  - Explanation tested: a blend. The centroid shift is 0.88 mas, 35.6 σ.
  - Favours the blend: the dip is located on a neighbour.
- **29 CWHDJ-1** (`reference/CWHDJ-1.md`, `CWHDJ-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd-minus-even difference is 6.3 σ, and the depth half a period later is 15 ± 4 ppm, 4.0 σ.
  - Favours the binary: a radial-velocity amplitude of stellar size.
- **30 RXRST-1** (`reference/RXRST-1.md`, `RXRST-1.jpg`)
  - Follow-up: radial-velocity reconnaissance.
  - Explanation tested: an eclipsing binary. The odd-minus-even difference is 10.2 σ, and the centroid shift is 1.2 mas, 28.5 σ.
  - Favours the binary: a radial-velocity orbit of stellar mass at twice 36.145 d.

### Open decisions

1. **Credit for the DHSRC system.**
   - Issue: according to `reference/DHSRC-2.md`, `reference/DHSRC-3.md` and `reference/DHSRC-4.md`, the three signals come from one shared light curve. Their centroid-shift significances are 0.5 σ, 4.0 σ and 16.0 σ.
   - Recommendation: rank each signal on its own evidence, as settled in thread #4a64. Grant a multiplicity bonus only to signals whose difference images place them on the target.
2. **Signals whose centroid-shift significance is n/a (GNJRP-1, DWZVZ-1).**
   - Recommendation: treat the n/a as a missing diagnostic, not as evidence of a false positive, in line with the agreed tie-break rule.
3. **The negative depth at phase 0.5 for TCCLV-1.**
   - Recommendation: read it as a sign of variability or detrending, not of a binary. Keep TCCLV-1 in the ambiguous tier until the light curve has been detrended again.

## Version 6

2026-12-17 23:44:04 CET · M2 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 3, M2 (google/gemini-4-neon))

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
- **Ambiguous or low-signal candidates, ranks 18–23:** The folded dips merit follow-up, but weak individual events, variability, missing localization diagnostics, or moderate eclipse or localization warnings (through DHSRC-3 and SWNBT-1) reduce confidence.
- **Strong eclipsing-binary or blend candidates, ranks 24–30:** Clear positive localization or eclipse evidence—beginning with strong centroid-shift blends (DLZLV-1 through MNVCF-1) and ending with multi-flag eclipsing binaries, placing MWCKX-1 last—outweighs the transit-like shape. These are priorities for ruling out false positives rather than confirming planets.

The tier boundaries use the dossiers in `reference/band.md` and the individual plot sheets cited in [Evidence](#evidence). Positive evidence for a false positive weighs more than a missing diagnostic; where the competing explanations are otherwise comparable, independently repeated transit-like events break the tie. The DHSRC signals are ranked individually, without a multiplicity bonus (see the open decisions in [Next observations](#next-observations)). This is a follow-up order, not a validation: it does not use external data or independently reanalyze the pixels.

## Version 7

2026-12-17 23:44:31 CET · M1 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 3, M1 (openai/gpt-6.2-sol))

Measurements below come from the individual dossiers cited in each heading. Descriptions of the plot sheets are qualitative. A null half-period check weakens the case for a secondary eclipse at that phase; it does not exclude an eclipsing binary with a secondary elsewhere in phase.

### Cleanest candidates

#### 11. GTWPX-1 (`reference/GTWPX-1.md`, `GTWPX-1.jpg`)
- **Transit evidence:** The `911 ± 18 ppm` dip lasts `2.60 h`. The odd and even depths agree (`0.2 σ`), and the half-period check is null (`-2 ± 18 ppm`). The sheet shows a crisp, flat-bottomed fold and tightly grouped individual-event depths.
- **Competing explanations:** The aperture flux share from the target is `0.988`, but the `0.87 mas` centroid shift at `2.8 σ` leaves a blend possible. The modulation visible before detrending largely disappears without obvious distortion around the folded dip.
- **Verdict:** Edges PVSXR-1 on odd–even agreement and individual-event consistency, not on depth alone.

#### 12. PVSXR-1 (`reference/PVSXR-1.md`, `PVSXR-1.jpg`)
- **Transit evidence:** The `1,163 ± 22 ppm` dip lasts `3.40 h`; the odd–even difference is `1.1 σ`, and the half-period check is null (`7 ± 22 ppm`). The sheet shows a sharp, flat-bottomed fold and a well-defined grouping of individual depths.
- **Competing explanations:** The `0.98 mas` centroid shift at `2.7 σ` leaves a diluted binary in play. The raw series has conspicuous modulation, but the detrended fold has a quiet local baseline.
- **Verdict:** Just below GTWPX-1 because the odd and even depths agree less closely; above BGMRP-1 because the profile is supported by more repeated events without a comparable increase in localization concern.

#### 13. BGMRP-1 (`reference/BGMRP-1.md`, `BGMRP-1.jpg`)
- **Transit evidence:** The `639 ± 16 ppm` dip lasts `10.8 h`. Odd and even depths agree (`0.5 σ`), and the half-period measurement is consistent with no eclipse (`9 ± 19 ppm`). The sheet shows a broad, flat-bottomed fold and recognizable dips in the detrended series.
- **Competing explanations:** The centroid shift (`4.0 mas`, `2.9 σ`) is the main reason not to assume the event is on target. The quiet detrended baseline and visible recurrence make residual variability a weaker explanation.
- **Verdict:** Less well sampled than the two higher-ranked candidates, but individual repeats and a null secondary check put it ahead of MRLBG-1.

#### 14. MRLBG-1 (`reference/MRLBG-1.md`, `MRLBG-1.jpg`)
- **Transit evidence:** The `150 ± 5 ppm` dip lasts `1.20 h`, and the median individual depth (`147 ppm`) is close to the fitted depth. The sheet shows a narrow dip that survives removal of smooth baseline variability.
- **Competing explanations:** The centroid shift (`0.24 mas`, `0.9 σ`) gives little support to a resolved blend. The somewhat pointed fold, odd–even difference (`1.8 σ`), and tentative half-period dip (`10 ± 5 ppm`, `2.0 σ`) leave an eclipsing binary possible.
- **Verdict:** Below BGMRP-1 because of the secondary hint and less decisive shape, but above DHSRC-2 because the individual depths support the folded fit more closely.

#### 15. DHSRC-2 (`reference/DHSRC-2.md`, `DHSRC-2.jpg`)
- **Transit evidence:** The `195 ± 10 ppm` dip lasts `2.40 h`; the odd–even difference is `1.3 σ`. The sheet shows a shallow, flat-bottomed fold, although individual events are noisy.
- **Competing explanations:** The centroid result (`0.38 mas`, `0.5 σ`) gives little evidence of a blend. The half-period depth (`20 ± 11 ppm`, `1.9 σ`) is only suggestive; the corresponding panel does not show a clear eclipse. Scatter in the time series limits the case against residual variability or systematics.
- **Verdict:** Below MRLBG-1 on individual-event clarity, but just ahead of KGLLD-1 on localization and the more distinct folded dip. It earns no credit from the other DHSRC signals.

#### 16. KGLLD-1 (`reference/KGLLD-1.md`, `KGLLD-1.jpg`)
- **Transit evidence:** The `133 ± 6 ppm` dip lasts `2.00 h`. Odd and even folds agree (`0.8 σ`), and there is no positive half-period eclipse (`-8 ± 6 ppm`). The sheet shows a shallow, flat-bottomed dip, though individual transits are hard to distinguish from scatter.
- **Competing explanations:** The median individual depth (`112 ppm`) falls below the folded fit, making the result more dependent on the aggregate profile. The centroid shift (`0.30 mas`, `1.3 σ`) does not establish a blend; weak residual variability is harder to exclude from individual events.
- **Verdict:** Slightly behind DHSRC-2 on localization and folded contrast, but ahead of BMZJL-1 because the odd and even depths agree better.

#### 17. BMZJL-1 (`reference/BMZJL-1.md`, `BMZJL-1.jpg`)
- **Transit evidence:** The `157 ± 7 ppm` dip lasts `9.00 h`. The sheet shows a broad, flat-bottomed fold and a compact individual-depth distribution. The half-period result (`6 ± 6 ppm`) does not show a clear eclipse.
- **Competing explanations:** The odd fold is deeper than the even fold, with a dossier difference of `2.2 σ`; alternating eclipses remain plausible. The centroid result (`2.4 mas`, `1.3 σ`) gives little positive evidence for a blend.
- **Verdict:** Below KGLLD-1 on odd–even consistency, but above TCCLV-1 because the individual depths are consistent and there is no comparable anomaly in the half-period baseline.

### Ambiguous or low-signal candidates

#### 18. TCCLV-1 (`reference/TCCLV-1.md`, `TCCLV-1.jpg`)
- **Transit evidence:** The `101 ± 5 ppm` dip lasts `2.80 h`, with identical fitted odd and even depths (`0.0 σ`). The sheet shows a faint, flat-bottomed fold, but the individual depths are scattered.
- **Competing explanations:** The half-period depth is `-16 ± 5 ppm` (`-3.2 σ`): a brightening relative to the fitted baseline, not a secondary eclipse. That anomaly makes residual variability or detrending error a live alternative. The centroid shift (`0.49 mas`, `2.1 σ`) does not settle whether there is a blend.
- **Verdict:** Below BMZJL-1 because the baseline anomaly is stronger evidence against a clean interpretation than ordinary event scatter; narrowly ahead of JHDJG-1 because the folded shape and odd–even agreement are clearer evidence for a recurring dip.

#### 19. JHDJG-1 (`reference/JHDJG-1.md`, `JHDJG-1.jpg`)
- **Transit evidence:** The sheet supports a coherent folded dip more clearly than it supports clean detections in individual events. The dossier’s odd–even and half-period checks do not establish an alternating pair of eclipses.
- **Competing explanations:** The aperture flux share from the target is `0.923`, which leaves room for contaminating light without proving it carries the dip. The weak individual events also limit the ability to distinguish a transit from correlated scatter.
- **Verdict:** Below TCCLV-1 on the strength of the folded transit evidence, but ahead of GNJRP-1 because the aperture light is more strongly dominated by the target.

#### 20. GNJRP-1 (`reference/GNJRP-1.md`, `GNJRP-1.jpg`)
- **Transit evidence:** The folded depression is easier to distinguish than the individual dips on the sheet. The odd–even and half-period panels do not give a comparably clear second eclipse.
- **Competing explanations:** The dossier lists a `1.4 mas` centroid shift without a significance, so it cannot establish displacement. The aperture flux share from the target is `0.750`, leaving a diluted eclipse plausible. Scatter makes independent recurrence harder to verify by eye.
- **Verdict:** Below JHDJG-1 because contamination has more room to matter, but ahead of DWZVZ-1 because it does not show as persuasive an odd–even warning.

#### 21. DWZVZ-1 (`reference/DWZVZ-1.md`, `DWZVZ-1.jpg`)
- **Transit evidence:** The sheet shows a folded dip, but the odd and even profiles differ in depth. The dossier reports `305 ± 25 ppm` and `213 ± 29 ppm`, a difference of `2.4 σ`.
- **Competing explanations:** Alternating stellar eclipses could explain the depth difference; uneven sampling or individual-event scatter could also contribute. The `1.2 mas` centroid shift has no reported significance and is not affirmative blend evidence.
- **Verdict:** Below GNJRP-1 because of the positive parity warning, but above DLZLV-1 because the localization result is missing a significance rather than strongly indicating displacement.

#### 22. DLZLV-1 (`reference/DLZLV-1.md`, `DLZLV-1.jpg`)
- **Transit evidence:** The sheet shows a coherent folded depression. Its profile supports recurrent dimming, but the aperture photometry does not identify which source dims.
- **Competing explanations:** The centroid shift (`0.69 mas`, `12.2 σ`) is positive evidence for an off-target eclipse or transit. Because the angular displacement is small, a biased centroid measurement remains worth checking; a transit-like profile alone cannot clear the localization warning.
- **Verdict:** Below DWZVZ-1 because the blend evidence is affirmative. Its placement just ahead of DHSRC-3 is tentative: it gives weight to the folded profile and the smaller angular displacement, not to cleaner centroid statistics. On localization significance alone, DHSRC-3 would be ahead.

#### 23. DHSRC-3 (`reference/DHSRC-3.md`, `DHSRC-3.jpg`)
- **Transit evidence:** The sheet shows a folded dip, but the individual events are less distinct against the scatter. The fold is evidence for recurrent dimming, not for a common source with the other DHSRC signals.
- **Competing explanations:** The centroid shift (`0.73 mas`, `4.0 σ`) points toward a blend, although it is not as decisive as the shift for DHSRC-4. Shared variability or detrending structure could weaken the apparent recurrence, but neither establishes that the dip is on target.
- **Verdict:** The close ordering with DLZLV-1 is provisional. It stays above SWNBT-1 because its main warning concerns source location, whereas SWNBT-1 also shows evidence that the events themselves do not repeat at a common depth.

#### 24. SWNBT-1 (`reference/SWNBT-1.md`, `SWNBT-1.jpg`)
- **Transit evidence:** The long-period fold at `82.019 d` shows a recurring depression, but the individual-event panel shows conspicuous depth scatter.
- **Competing explanations:** The `3.3 σ` odd–even difference supports alternating binary eclipses. The dossier also reports nine single transits more than `3 σ` from the mean depth, so variability or photometric systematics could contribute to the scatter rather than a stable planetary transit.
- **Verdict:** Last in the ambiguous tier: the event-depth evidence is worse than for DHSRC-3, but it does not establish an off-target origin as strongly as FTNRT-1 does.

### Strong eclipsing-binary or blend candidates

#### 25. FTNRT-1 (`reference/FTNRT-1.md`, `FTNRT-1.jpg`)
- **Transit evidence:** The phase fold shows a recognizable dip. Its recurrence can support an eclipse even if the source is not the target.
- **Competing explanations:** The centroid shift (`2.8 mas`, `12.5 σ`) strongly favors a blended source over an on-target planet. Ordinary variability is a weaker explanation for a dip with an associated displacement.
- **Verdict:** Below SWNBT-1 because the localization warning is strong, but ahead of DHSRC-4 because the displacement is less significant.

#### 26. DHSRC-4 (`reference/DHSRC-4.md`, `DHSRC-4.jpg`)
- **Transit evidence:** The sheet shows a phased depression against a noisy baseline. The fold alone cannot show whether it shares a source with the other DHSRC dips.
- **Competing explanations:** The centroid shift (`1.8 mas`, `16.0 σ`) is strong evidence for an off-target event. Shared variability or detrending is worth checking, but membership in the same light curve does not counter the localization result.
- **Verdict:** Below FTNRT-1 because of stronger displacement significance; above MWCKX-1 because the case against it rests chiefly on localization, rather than localization and positive binary diagnostics together.

#### 27. MWCKX-1 (`reference/MWCKX-1.md`, `MWCKX-1.jpg`)
- **Transit evidence:** The primary is conspicuous in the fold, but the sheet also shows a depression in the half-period panel and unequal odd and even profiles.
- **Competing explanations:** The half-period depth (`127 ± 16 ppm`, `7.7 σ`) and odd–even difference (`4.6 σ`) favor a binary. The centroid shift (`2.0 mas`, `37.1 σ`) separately favors an off-target source. Variability alone is a poor explanation for all three findings.
- **Verdict:** A strong blended-binary candidate, below DHSRC-4. The retained order puts it ahead of MNVCF-1 and CWHDJ-1, but that is not supported by the combined diagnostics: if ordering this tier strictly by planet likelihood, move MWCKX-1 below both.

#### 28. MNVCF-1 (`reference/MNVCF-1.md`, `MNVCF-1.jpg`)
- **Transit evidence:** The sheet shows a clear folded dip. Its visibility makes an astrophysical dimming credible, but says little about whether it occurs on target.
- **Competing explanations:** The centroid shift (`0.88 mas`, `35.6 σ`) strongly favors a blend. A clean-looking phase fold cannot override positive evidence that the variable light is displaced.
- **Verdict:** In the strong false-positive tier on localization alone. Its position below MWCKX-1 is provisional given the latter’s additional binary evidence; its main warning is different from CWHDJ-1’s alternating depths and secondary.

#### 29. CWHDJ-1 (`reference/CWHDJ-1.md`, `CWHDJ-1.jpg`)
- **Transit evidence:** The primary dip folds coherently, but the sheet shows unequal odd and even profiles rather than a single stable depth.
- **Competing explanations:** The `6.3 σ` odd–even difference and half-period depth of `15 ± 4 ppm` (`4.0 σ`) favor a stellar eclipsing binary over transit-depth scatter or detrending alone. These diagnostics do not identify whether the binary is on target or blended.
- **Verdict:** Below MNVCF-1 because the eclipse pattern directly challenges the planetary interpretation, not just its location. Above RXRST-1 because the parity discrepancy is weaker and does not have RXRST-1’s accompanying displacement evidence.

#### 30. RXRST-1 (`reference/RXRST-1.md`, `RXRST-1.jpg`)
- **Transit evidence:** The phase fold shows repeatable dimming, but the sheet shows pronounced odd–even depth alternation, so recurrence is not evidence for a stable planetary transit.
- **Competing explanations:** The `10.2 σ` odd–even difference strongly favors alternating stellar eclipses, and the centroid shift (`1.2 mas`, `28.5 σ`) independently favors contamination from another source. Neither baseline variability nor an isolated instrumental dip readily explains both.
- **Verdict:** Last in the retained order because the strongest odd–even discrepancy is backed by strong displacement evidence. MWCKX-1 is the closest alternative for last place because it adds a much clearer secondary-eclipse diagnostic.

## Version 8

2026-12-17 23:45:29 CET · M2 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 4, M2 (google/gemini-4-neon))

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

## Version 9

2026-12-17 23:46:03 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 4, M3 (anthropic/claude-opus-5-5))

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

## Version 10

2026-12-17 23:46:16 CET · M1 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 4, M1 (openai/gpt-6.2-sol))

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
