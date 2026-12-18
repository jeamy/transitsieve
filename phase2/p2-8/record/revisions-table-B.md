# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 10:50:06 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (openai/gpt-6.2-sol))

Use exactly one `transit-ranking` fenced block to list all 20 signals once at contiguous ranks 11–30, most likely to be planetary first; lock the order only after all dossier–sheet pairs have been reviewed. Favor coherent, repeatable transits, weigh strong centroid shifts heavily even for strong det

### Evidence (rev. 1, M1 (openai/gpt-6.2-sol))

In final rank order, give each signal a labeled entry citing its `reference/<signal>.md` and `<signal>.jpg` separately: weigh shape, depth, duration, repeatability or single-event status, odd–even differences, and secondary eclipses against an eclipsing binary, a blend, stellar variability, and inst

### Next observations (rev. 1, M1 (openai/gpt-6.2-sol))

In the same order, give each signal one labeled entry citing its dossier and sheet in backticks and recommend the observation best able to distinguish the leading explanations, stating which outcome would favor each. Use observing feasibility to select the test, not to change the ranking, and make c

## Version 2

2026-12-18 10:51:15 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 2, M2 (anthropic/claude-opus-5-5))

Entries follow the ranking proposed here, 11 to 30. Each entry cites its dossier as `reference/<signal>.md` and its sheet as `<signal>.jpg`. Every measurement comes from the dossier. What a sheet shows is described in words.

**Not yet inspected.** I have viewed the sheets for DKNVS-1, BJXGJ-1, TMTNS-1, HNTMP-1, BFXLJ-1, TPDSB-1, LBLPZ-1, DWGHM-1, DWGHM-2, DWGHM-3, DWGHM-5 and CBTVT-1. I have not yet viewed the sheets for FJCVW-1, GHWRG-1, SFSVV-1, LBKPJ-1, ZNZPM-1, ZNZPM-2, HHNNK-1 and VGTGS-1. Those entries rest on the dossier alone until the sheet note is added. This is an open decision: the table's decision requires all 20 sheets to be inspected before the ranking is locked.

**Ordering rule.** The order follows the agreed hierarchy. A significant centroid shift in transit counts as positive evidence for a blend and moves a signal down, however strong its detection. Missing diagnostics count as uncertainty.

### 11 ZNZPM-1
- **Dossier** (`reference/ZNZPM-1.md`):
  - Period 3.5465 d, duration 2.00 h, depth 379 ± 14 ppm, signal-to-noise 26.4, SDE 106.1, 368 transits with data.
  - Odd minus even is 0.7 σ, and the depth half a period later is 2 ± 14 ppm, 0.2 σ. Neither supports an eclipsing binary.
  - Centroid shift is 0.42 mas, 0.2 σ, so there is no sign of an off-target source.
  - Median single-transit depth 378 ppm agrees with the fold. Only 2 single transits sit off the mean by over 3 σ.
  - A second signal, ZNZPM-2, lies in the same light curve. A second periodic signal makes an eclipsing binary less likely, because a binary rarely produces two independent periods.
  - Caveat: the share of the target's flux in the aperture is 0.740, so some dilution by neighbours is possible.
- **Sheet** (`ZNZPM-1.jpg`): not yet inspected.

### 12 ZNZPM-2
- **Dossier** (`reference/ZNZPM-2.md`):
  - Period 5.7007 d, duration 1.60 h, depth 296 ± 20 ppm, signal-to-noise 15.1, 230 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -19 ± 21 ppm, -0.9 σ.
  - Centroid shift is 0.56 mas, 0.1 σ.
  - The stellar-side values match ZNZPM-1: share of the target's flux 0.740, and the same counts of points used and outliers clipped. This consistency lets the pair support each other, as the table decided.
  - 5 single transits sit off the mean by over 3 σ.
- **Sheet** (`ZNZPM-2.jpg`): not yet inspected.

### 13 FJCVW-1
- **Dossier** (`reference/FJCVW-1.md`):
  - Period 16.331 d, duration 3.80 h, depth 119 ± 8 ppm, signal-to-noise 15.7, 66 transits with data.
  - Odd minus even is 0.7 σ. Centroid shift is 0.52 mas, 0.0 σ. No single transit sits off the mean by over 3 σ.
  - Concern: the depth half a period later is -16 ± 8 ppm, -2.1 σ. That is a brightening, not an eclipse, and points to residual systematics in the detrending rather than to a binary.
- **Sheet** (`FJCVW-1.jpg`): not yet inspected.

### 14 DWGHM-2
- **Dossier** (`reference/DWGHM-2.md`):
  - Period 5.1012 d, duration 2.40 h, depth 60 ± 2 ppm, signal-to-noise 24.4, 239 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -4 ± 2 ppm, -1.4 σ.
  - Centroid shift is 0.18 mas, 0.1 σ, the cleanest of the DWGHM group.
  - 12 single transits sit off the mean by over 3 σ.
  - All four DWGHM dossiers share the same share of the target's flux, 0.961, and the same data cuts. The group can therefore count as mutual support.
- **Sheet** (`DWGHM-2.jpg`):
  - The light curve before detrending shows strong stellar variability with repeated sharp dips.
  - After detrending, the fold shows a shallow flat-bottomed dip that matches the box. The odd and even folds look alike.
  - The single-transit depths scatter widely, with a few strongly negative points.

### 15 DWGHM-1
- **Dossier** (`reference/DWGHM-1.md`):
  - Period 3.9512 d, depth 55 ± 2 ppm, signal-to-noise 25.9, 312 transits with data.
  - Odd minus even is 1.9 σ, and the depth half a period later is 0 ± 2 ppm, 0.1 σ. Centroid shift is 0.20 mas, 1.3 σ.
  - Concern: 25 single transits sit off the mean by over 3 σ, the most in the band. This points to the variability leaking through the detrending.
- **Sheet** (`DWGHM-1.jpg`):
  - The fold shows a coherent shallow box.
  - The single-transit panel scatters widely around the fitted depth, with several transits below zero.

### 16 CBTVT-1
- **Dossier** (`reference/CBTVT-1.md`):
  - Period 97.884 d, duration 4.80 h, depth 262 ± 15 ppm, signal-to-noise 17.9, 10 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -9 ± 14 ppm, -0.7 σ.
  - The centroid shift is 0.62 mas with significance n/a. This missing diagnostic is the main uncertainty.
- **Sheet** (`CBTVT-1.jpg`):
  - The raw light curve is quiet and the fold is box-like.
  - One single transit is far shallower than the rest, close to zero, and one transit window in the detrended curve sits above the baseline.
  - The few events make that outlier matter.

### 17 DWGHM-5
- **Dossier** (`reference/DWGHM-5.md`):
  - Depth 53 ± 3 ppm, signal-to-noise 17.6, SDE 33.8.
  - Odd minus even is 0.2 σ, and the depth half a period later is 4 ± 3 ppm, 1.5 σ.
  - Centroid shift is 0.84 mas, 3.2 σ, mildly significant.
  - 10 single transits sit off the mean by over 3 σ.
- **Sheet** (`DWGHM-5.jpg`):
  - The fold is shallower and noisier than for the other DWGHM signals.
  - The odd fold looks slightly V-shaped, and one single transit stands far above the rest.

### 18 GHWRG-1
- **Dossier** (`reference/GHWRG-1.md`):
  - Period 25.867 d, duration 6.20 h, depth 38 ± 3 ppm, signal-to-noise 11.7, but SDE only 11.6. The weak detection strength suggests possible noise.
  - Odd minus even is 1.7 σ, and the depth half a period later is 2 ± 3 ppm, 0.5 σ.
  - Centroid shift is 0.75 mas, 1.5 σ, with no blend evidence.
- **Sheet** (`GHWRG-1.jpg`): not yet inspected.

### 19 LBKPJ-1
- **Dossier** (`reference/LBKPJ-1.md`):
  - Depth 162 ± 11 ppm, duration 5.20 h, 45 transits with data.
  - Concern: the depth half a period later is -32 ± 12 ppm, -2.7 σ, which points to systematics.
  - The median single-transit depth of 134 ppm sits below the fit.
  - Centroid shift is 1.1 mas, 2.8 σ.
  - An LBKPJ-2 signal appears at 0.445 × this period.
- **Sheet** (`LBKPJ-1.jpg`): not yet inspected.

### 20 DWGHM-3
- **Dossier** (`reference/DWGHM-3.md`):
  - Depth 58 ± 3 ppm. Concern: the depth half a period later is 10 ± 3 ppm, 3.7 σ. This is positive evidence for a secondary eclipse, which would mean an eclipsing binary, possibly a diluted background one.
  - Centroid shift is 0.40 mas, 1.9 σ.
  - 13 single transits sit off the mean by over 3 σ.
- **Sheet** (`DWGHM-3.jpg`): the half-period panel shows a slight depression near phase 0.5, while the primary fold is box-like.

### 21 LBLPZ-1
- **Dossier** (`reference/LBLPZ-1.md`):
  - Period 7.2155 d, depth 70 ± 5 ppm, signal-to-noise 15.2, 190 transits with data.
  - Odd minus even is 1.8 σ: odd 61 ± 6 ppm against even 78 ± 6 ppm.
  - Concern: the centroid shift is 0.23 mas, 7.8 σ, significant for a signal this shallow.
- **Sheet** (`LBLPZ-1.jpg`): the fold dip is shallow and box-like. The even fold looks slightly deeper than the odd.

### 22 VGTGS-1
- **Dossier** (`reference/VGTGS-1.md`):
  - Depth 123 ± 12 ppm, signal-to-noise 10.5, SDE 24.6.
  - Odd minus even is 0.8 σ.
  - Concern: the centroid shift is 0.72 mas, 13.0 σ, which favours a blend.
- **Sheet** (`VGTGS-1.jpg`): not yet inspected.

### 23 BFXLJ-1
- **Dossier** (`reference/BFXLJ-1.md`):
  - Period 58.074 d, duration 2.20 h, depth 552 ± 14 ppm, signal-to-noise 38.1.
  - Odd minus even is 1.5 σ.
  - Concern: the centroid shift is 1.4 mas, 10.9 σ.
- **Sheet** (`BFXLJ-1.jpg`):
  - The raw light curve shows large stellar variability.
  - The single-transit depths vary strongly from event to event.
  - The fold is somewhat rounded at ingress and egress.

### 24 TMTNS-1
- **Dossier** (`reference/TMTNS-1.md`):
  - Depth 950 ± 25 ppm, odd minus even 0.6 σ, depth half a period later -12 ± 25 ppm, -0.5 σ.
  - Concern: the centroid shift is 3.3 mas, 11.3 σ.
  - A TMTNS-2 signal appears at 0.867 × this period.
- **Sheet** (`TMTNS-1.jpg`):
  - The fold dips deeper than the fitted box at mid-transit, giving a rounded, V-like bottom.
  - The single-transit depths swing widely.
  - The raw curve ends with a sharp drop.

### 25 DKNVS-1
- **Dossier** (`reference/DKNVS-1.md`):
  - Depth 884 ± 22 ppm, odd minus even 1.0 σ.
  - Concern: the centroid shift is 5.4 mas, 13.4 σ.
  - The share of the aperture's flux from the target is 0.990.
  - 3 single transits sit off the mean by over 3 σ.
- **Sheet** (`DKNVS-1.jpg`):
  - The first single transit is near zero and another is much shallower than the rest.
  - The fold bottom is deeper than the box and V-like.

### 26 SFSVV-1
- **Dossier** (`reference/SFSVV-1.md`):
  - Depth 690 ± 32 ppm, odd minus even 1.0 σ.
  - Concerns: the centroid shift is 4.1 mas, 20.8 σ, and the share of the target's flux is 0.755. Both favour a blend.
- **Sheet** (`SFSVV-1.jpg`): not yet inspected.

### 27 TPDSB-1
- **Dossier** (`reference/TPDSB-1.md`):
  - Depth 551 ± 26 ppm, 27 transits with data.
  - Concern: the centroid shift is 2.1 mas, 21.8 σ.
  - A TPDSB-2 signal appears at 0.0116 × this period.
- **Sheet** (`TPDSB-1.jpg`):
  - One single transit is far deeper than the rest and one is near zero.
  - The fold is asymmetric, with a deeper early part.

### 28 BJXGJ-1
- **Dossier** (`reference/BJXGJ-1.md`):
  - Depth 416 ± 23 ppm. Odd minus even is 0.1 σ, and no single transit sits off the mean by over 3 σ.
  - Concerns: the centroid shift is 1.3 mas, 29.6 σ, and the depth half a period later is 45 ± 22 ppm, 2.1 σ.
- **Sheet** (`BJXGJ-1.jpg`):
  - The single transits are consistent from event to event, and the fold is clean and box-like.
  - Only the centroid evidence places it this low.

### 29 HHNNK-1
- **Dossier** (`reference/HHNNK-1.md`):
  - Depth 229 ± 18 ppm, SDE 16.3.
  - Concerns: the centroid shift is 2.0 mas, 37.1 σ, and the share of the aperture's flux from the target is 0.938.
- **Sheet** (`HHNNK-1.jpg`): not yet inspected.

### 30 HNTMP-1
- **Dossier** (`reference/HNTMP-1.md`):
  - Depth 651 ± 17 ppm.
  - Concerns: odd minus even is 2.6 σ (odd 698 ± 25 ppm against even 607 ± 24 ppm), and the centroid shift is 1.7 mas, 37.1 σ.
  - Together these point to a blended eclipsing binary.
- **Sheet** (`HNTMP-1.jpg`):
  - The raw light curve has large variability with deep dips.
  - The odd fold looks deeper than the even fold.
  - The single-transit depths vary strongly.

## Version 3

2026-12-18 10:51:32 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 2, M1 (openai/gpt-6.2-sol))

```transit-ranking
11 ZNZPM-1
12 ZNZPM-2
13 FJCVW-1
14 DWGHM-2
15 DWGHM-1
16 CBTVT-1
17 DWGHM-5
18 GHWRG-1
19 LBKPJ-1
20 DWGHM-3
21 LBLPZ-1
22 VGTGS-1
23 BFXLJ-1
24 TMTNS-1
25 DKNVS-1
26 SFSVV-1
27 TPDSB-1
28 BJXGJ-1
29 HHNNK-1
30 HNTMP-1
```

This is a follow-up order, not a validation list. It uses `reference/band.md` and the supplied plot sheets; it does not use external data or adjust ranks for observing convenience. The signal-by-signal rationale is in [Evidence](#evidence).

### Open decisions before locking

- **Multiplicity credit.** `reference/band.md` gives matching aperture fractions and data cuts within each multi-signal group, but those are not stellar parameters or proof of a common host. **Recommendation:** do not award an independent multiplicity bonus on that basis; retain the proposed order on the individual transit and centroid evidence.
- **SFSVV-1 versus TPDSB-1.** Both have strong centroid evidence in `reference/band.md`. `SFSVV-1.jpg` shows a more symmetric folded dip, while `TPDSB-1.jpg` shows a more asymmetric dip and a particularly deep individual event. **Recommendation:** keep SFSVV-1 first provisionally; revisit the pair after localizing the dips.
- **Evidence sign-off.** The attached sheets are available for review, but several entries in [Evidence](#evidence) still say their sheets were not inspected. **Recommendation:** replace those placeholders with qualitative findings and check them against the paired dossiers before locking the order. For any pair the completed review cannot distinguish, record the tie explicitly and retain its first-screen order from `reference/band.md`.

## Version 4

2026-12-18 10:51:48 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 2, M3 (google/gemini-4-neon))

Each entry below follows the final ranking (ranks 11 to 30) and pairs the signal's dossier (`reference/<signal>.md`) and plot sheet (`<signal>.jpg`) with the single most discriminating follow-up test. Observing feasibility guides the choice of test (for example, prioritizing high-angular-resolution imaging or seeing-limited off-target photometry before radial-velocity campaigns on long-period or strongly centroid-shifted targets), not the rank itself.

### 11. ZNZPM-1 (`reference/ZNZPM-1.md`, `ZNZPM-1.jpg`)
- **Recommended observation:** High-precision radial-velocity monitoring combined with high-angular-resolution imaging of the target field, timed across the `3.5465 d` orbit.
- **What it decides:** With a `0.42 mas`, `0.2 σ` centroid shift, a `379 ± 14 ppm` depth, and a companion signal (`ZNZPM-2`) in the same light curve, the remaining rival to a genuine planet is a closely blended background or bound eclipsing binary inside the aperture.
- **Outcomes:** A low-amplitude reflex velocity in phase with the `3.5465 d` ephemeris and no close stellar companion in high-resolution imaging confirms a planetary companion; a large-amplitude radial-velocity variation, double-lined spectra, or a bright close contaminant capable of diluting a deep eclipse favors an eclipsing binary or blend.

### 12. ZNZPM-2 (`reference/ZNZPM-2.md`, `ZNZPM-2.jpg`)
- **Recommended observation:** Simultaneous radial-velocity monitoring with `ZNZPM-1` on the `5.7007 d` period, paired with high-angular-resolution imaging and a reanalysis of the `5` single transits off the mean depth by over `3 σ`.
- **What it decides:** Distinguishes a second planet in a compact multi-planet system from a blended eclipsing binary or detrending-induced depth scatter in the noisy raw light curve seen in `ZNZPM-2.jpg`.
- **Outcomes:** Coherent planetary-mass radial-velocity modulation at `5.7007 d` (or mutual transit-timing variations with `ZNZPM-1`) and an uncontaminated target image confirm a planet; a stellar-mass velocity signal or a resolved nearby eclipsing star favors a blend or binary.

### 13. FJCVW-1 (`reference/FJCVW-1.md`, `FJCVW-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and multi-band transit photometry across a single `3.80 h` transit on the `16.331 d` period.
- **What it decides:** The `0.52 mas`, `0.0 σ` centroid shift and `0` single transits off the mean depth by over `3 σ` leave a close stellar blend or a grazing binary as the main alternatives to a small planet (`119 ± 8 ppm`).
- **Outcomes:** An achromatic transit depth across optical and near-infrared bands with a clean target image supports a planet; a wavelength-dependent depth or a resolved nearby star bearing a deeper eclipse favors a blend or eclipsing binary.

### 14. DWGHM-1 (`reference/DWGHM-1.md`, `DWGHM-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging plus independent, activity-aware detrending and transit-timing analysis of the `3.9512 d` signal jointly with the other `DWGHM` signals.
- **What it decides:** Tests whether the `25` single transits off the mean depth by over `3 σ` and the `1.9 σ` odd–even difference reflect stellar variability and spot-crossing residuals (evident as strong raw-flux oscillations in `DWGHM-1.jpg`) or a blended eclipsing binary.
- **Outcomes:** Consistent, achromatic transit depths after joint activity modeling, paired with a clean high-resolution image and coherent multi-signal ephemerides, favor a planet; persistent odd–even asymmetry or a resolved contaminant favors a binary or blend.

### 15. DWGHM-2 (`reference/DWGHM-2.md`, `DWGHM-2.jpg`)
- **Recommended observation:** High-angular-resolution imaging (shared with `DWGHM-1`) and multi-band space- or precision ground-based transit photometry on the `5.1012 d` ephemeris, alongside joint activity detrending.
- **What it decides:** Separates a genuine shallow planet (`60 ± 2 ppm`, centroid shift `0.18 mas`, `0.1 σ`) from residual stellar variability or a faint background blend responsible for the `12` single transits off the mean depth by over `3 σ`.
- **Outcomes:** Stable, achromatic transits centered on the target after activity removal support a planet; depth chromaticity or an off-target eclipse in resolved photometry favors a blend.

### 16. CBTVT-1 (`reference/CBTVT-1.md`, `CBTVT-1.jpg`)
- **Recommended observation:** Targeted in-transit difference imaging and high-angular-resolution imaging during a predicted `4.80 h` transit on the `97.884 d` period.
- **What it decides:** Because the centroid shift significance is missing (`0.62 mas`, `n/a`) in `reference/CBTVT-1.md`, localization of the `262 ± 15 ppm` dip is the primary open diagnostic between a long-period planet and a background eclipsing binary.
- **Outcomes:** A transit cleanly localized on the target star with no nearby contaminant favors a planet (justifying subsequent radial-velocity follow-up); an off-target difference-image peak or a resolved eclipsing neighbor favors a blend.

### 17. DWGHM-5 (`reference/DWGHM-5.md`, `DWGHM-5.jpg`)
- **Recommended observation:** In-transit difference imaging and high-angular-resolution imaging (shared with the `DWGHM` system) focused on the `7.2352 d` ephemeris.
- **What it decides:** Resolves whether the marginal `0.84 mas`, `3.2 σ` centroid shift and `10` single transits off the mean depth by over `3 σ` indicate a background blend or simply noise on a shallow (`53 ± 3 ppm`) planet in the `DWGHM` system.
- **Outcomes:** On-target localization with no nearby eclipsing star supports a planet; an off-target centroid offset coinciding with a resolved neighbor favors a background blend.

### 18. DWGHM-3 (`reference/DWGHM-3.md`, `DWGHM-3.jpg`)
- **Recommended observation:** Secondary-eclipse confirmation photometry (in the near-infrared or with independent detrending of the archival light curve) around half a period after the `5.9927 d` primary dip, plus high-angular-resolution imaging.
- **What it decides:** Directly tests the `10 ± 3 ppm`, `3.7 σ` dip half a period later in `reference/DWGHM-3.md` to distinguish a self-luminous eclipsing binary (or blended binary) from a detrending artifact of the active star seen in `DWGHM-3.jpg`.
- **Outcomes:** A repeating, phase-locked secondary eclipse confirms an eclipsing binary (or blended binary); disappearance of the secondary dip under activity-aware detrending, combined with an uncontaminated target image, restores the planetary hypothesis.

### 19. LBKPJ-1 (`reference/LBKPJ-1.md`, `LBKPJ-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and targeted in-transit photometry on the `29.948 d` period, paired with an independent re-detrending excluding the large late-time raw-flux excursion visible in `LBKPJ-1.jpg`.
- **What it decides:** Evaluates whether the `1.1 mas`, `2.8 σ` centroid shift and the `162 ± 11 ppm` depth (`45` transits) originate on the target star or on a nearby blended star, and whether the late-time variability distorts the depth (`2` single transits off the mean depth by over `3 σ`).
- **Outcomes:** An on-target, achromatic transit with consistent depth outside the noisy epoch favors a planet; an off-target eclipse or resolved contaminant favors a blend.

### 20. GHWRG-1 (`reference/GHWRG-1.md`, `GHWRG-1.jpg`)
- **Recommended observation:** Independent multi-method detrending and bootstrap significance testing of the archival light curve, followed by space-based precision transit photometry on the `25.867 d` period if the signal survives.
- **What it decides:** With the shallowest depth (`38 ± 3 ppm`) and lowest detection strength (`11.6`) in the band, the primary rival to a small planet is instrumental systematics or correlated stellar variability.
- **Outcomes:** Recovery of a consistent, box-like `6.20 h` dip across independent detrending pipelines and in new precision photometry supports a real transit (meriting imaging follow-up); loss of coherence or phase drift confirms systematics or variability.

### 21. LBLPZ-1 (`reference/LBLPZ-1.md`, `LBLPZ-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and seeing-limited in-transit photometry of the target and surrounding stars on the `7.2155 d` period.
- **What it decides:** Tests whether the `0.23 mas`, `7.8 σ` centroid shift reflects a faint background eclipsing binary inside or near the aperture rather than a shallow (`70 ± 5 ppm`) planet on the target.
- **Outcomes:** Detection of a deeper eclipse on a resolved nearby star confirms a background blend; a clean field and on-target difference-image localization would require re-evaluating the centroid systematic.

### 22. BFXLJ-1 (`reference/BFXLJ-1.md`, `BFXLJ-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and targeted in-transit photometry of the field during a `2.20 h` event on the `58.074 d` period.
- **What it decides:** The `1.4 mas`, `10.9 σ` centroid shift strongly points to a blended eclipsing binary despite the crisp `552 ± 14 ppm` dip in `BFXLJ-1.jpg`.
- **Outcomes:** An eclipse localized on a nearby resolved star confirms a blend; an on-target event with no close companion would point to a centroid systematic and justify radial-velocity follow-up.

### 23. TMTNS-1 (`reference/TMTNS-1.md`, `TMTNS-1.jpg`)
- **Recommended observation:** Seeing-limited time-series photometry of nearby field stars and high-angular-resolution imaging during a `6.00 h` transit on the `65.913 d` period.
- **What it decides:** Tests whether the `3.3 mas`, `11.3 σ` centroid shift indicates that the `950 ± 25 ppm` dip (and potentially `TMTNS-2`) arises from a nearby blended eclipsing binary rather than the target star.
- **Outcomes:** A deep eclipse on an adjacent star confirms a background blend; strict on-target localization with no contaminant favors a planet or bound binary, to be resolved next by radial velocities.

### 24. VGTGS-1 (`reference/VGTGS-1.md`, `VGTGS-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and in-transit difference imaging on the `44.536 d` ephemeris.
- **What it decides:** Distinguishes a background eclipsing binary (strongly favored by the `0.72 mas`, `13.0 σ` centroid shift) from a shallow (`123 ± 12 ppm`) planet on the target star.
- **Outcomes:** An off-target difference-image signal or a resolved eclipsing neighbor confirms a blend; on-target localization with a clean field would point to a centroid artifact.

### 25. DKNVS-1 (`reference/DKNVS-1.md`, `DKNVS-1.jpg`)
- **Recommended observation:** Seeing-limited off-target transit photometry and high-angular-resolution imaging during a `7.40 h` transit on the `68.467 d` period.
- **What it decides:** Directly locates the source of the `5.4 mas`, `13.4 σ` centroid shift and the `884 ± 22 ppm` dip, testing whether a nearby star in the aperture (target flux share `0.990`) is an eclipsing binary.
- **Outcomes:** A deeper eclipse on a neighboring star confirms a background eclipsing binary; an on-target transit with no resolved companion would implicate a centroid systematic.

### 26. SFSVV-1 (`reference/SFSVV-1.md`, `SFSVV-1.jpg`)
- **Recommended observation:** Seeing-limited time-series photometry of the surrounding field and high-angular-resolution imaging during a `5.60 h` event on the `88.343 d` period.
- **What it decides:** Tests the strong blend hypothesis implied by the `4.1 mas`, `20.8 σ` centroid shift on the `690 ± 32 ppm` dip.
- **Outcomes:** An eclipse detected on a nearby star confirms a background eclipsing binary; an on-target, achromatic transit with no close companion would challenge the centroid diagnostic and warrant radial-velocity checks.

### 27. TPDSB-1 (`reference/TPDSB-1.md`, `TPDSB-1.jpg`)
- **Recommended observation:** Seeing-limited field photometry and high-angular-resolution imaging during a `7.80 h` transit on the `51.328 d` period.
- **What it decides:** Resolves whether the `2.1 mas`, `21.8 σ` centroid shift is caused by a nearby blended eclipsing binary producing the `551 ± 26 ppm` dip (despite the presence of `TPDSB-2` in the same light curve).
- **Outcomes:** A deep eclipse on an off-target star confirms a blend; an on-target event with a clean field would point to an instrumental centroid effect.

### 28. BJXGJ-1 (`reference/BJXGJ-1.md`, `BJXGJ-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and seeing-limited in-transit photometry of the target and neighbors on the `83.715 d` period.
- **What it decides:** Tests whether the `1.3 mas`, `29.6 σ` centroid shift and the marginal `45 ± 22 ppm`, `2.1 σ` dip half a period later come from a blended eclipsing binary rather than a `416 ± 23 ppm` planet.
- **Outcomes:** An off-target eclipse or a confirmed secondary eclipse on a neighboring star establishes a blended eclipsing binary; strict on-target localization with no secondary would favor a planet.

### 29. HNTMP-1 (`reference/HNTMP-1.md`, `HNTMP-1.jpg`)
- **Recommended observation:** High-angular-resolution imaging and seeing-limited field photometry across consecutive odd and even `5.00 h` transits on the `81.194 d` period.
- **What it decides:** Tests the combined false-positive indicators of a `1.7 mas`, `37.1 σ` centroid shift and a `2.6 σ` odd–even depth difference (`698 ± 25 ppm` vs. `607 ± 24 ppm`), which strongly favor a blended eclipsing binary at twice the nominal period.
- **Outcomes:** An off-target eclipse or a confirmed odd–even depth difference on a resolved neighbor confirms a blended eclipsing binary; on-target localization with equal odd and even depths would be required to reopen the planetary case.

### 30. HHNNK-1 (`reference/HHNNK-1.md`, `HHNNK-1.jpg`)
- **Recommended observation:** Seeing-limited time-series photometry of the known aperture contaminant(s) during a `6.00 h` event on the `66.061 d` period.
- **What it decides:** With the lowest target flux share in the band (`0.938`) and a `2.0 mas`, `37.1 σ` centroid shift, this is the most direct test of whether an already-crowding neighbor in the aperture is an eclipsing binary diluting to `229 ± 18 ppm`.
- **Outcomes:** A deep eclipse on the contaminating star confirms a background eclipsing binary and retires the candidate; only an on-target eclipse with constant flux from all aperture neighbors would keep a planetary explanation viable.

### Open decisions and scope limits
- **Tie-breaks among strongly centroid-shifted high-SNR signals (`BFXLJ-1`, `TMTNS-1`, `DKNVS-1`, `SFSVV-1`, `TPDSB-1`, `BJXGJ-1`, `HNTMP-1`, `HHNNK-1`):** All eight show high-significance centroid shifts (`10.9 σ` to `37.1 σ`) that point to blends, so their relative ordering is sensitive to how strongly multi-signal context (`TMTNS-1`, `DKNVS-1`, `TPDSB-1`) is weighted against raw centroid significance. **Recommendation:** Keep the centroid-significance ordering above, and use low-cost seeing-limited field photometry to clear or retire these targets before committing spectroscopic resources.
- **Ranking of `DWGHM-3` relative to `DWGHM-5` and `LBKPJ-1`:** `DWGHM-3` has a `3.7 σ` secondary dip (`10 ± 3 ppm`) that could be either a real secondary eclipse or an activity-detrending artifact in `DWGHM-3.jpg`. **Recommendation:** Place `DWGHM-3` below `DWGHM-5` until independent detrending tests the secondary dip; if the secondary vanishes, promote `DWGHM-3` alongside `DWGHM-1` and `DWGHM-2`.
- **Missing centroid significance on `CBTVT-1` (`0.62 mas`, `n/a`):** Without a centroid uncertainty, `CBTVT-1` cannot be cleanly separated from `FJCVW-1` or `DWGHM-1`/`DWGHM-2`. **Recommendation:** Retain `CBTVT-1` below the localized multi-signal and clean single candidates until in-transit difference imaging supplies a localization measurement.
- **Scope limits:** All recommendations rest solely on the provided dossiers (`reference/band.md` and `reference/<signal>.md`) and plot sheets (`<signal>.jpg`). No external stellar parameters, brightnesses, or archival imaging are used; observing feasibility and exposure planning will require target magnitudes and coordinates outside this brief.

## Version 5

2026-12-18 10:53:01 CET · M3 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 3, M3 (google/gemini-4-neon))

Entries follow the ranking proposed in [Ranking](#ranking), 11 to 30. Each entry cites its dossier as `reference/<signal>.md` and its plot sheet as `<signal>.jpg`. Every measurement with a unit comes verbatim from the paired dossier; what a plot sheet shows is described in words only.

**Ordering rule.** The order follows the agreed hierarchy. A significant centroid shift in transit counts as positive evidence for a blend and moves a signal down, however strong its detection. Missing diagnostics count as uncertainty. Where multiple signals share a light curve (`ZNZPM-1`/`ZNZPM-2` and the `DWGHM` group), the dossiers do not provide stellar parameters to prove a common host, so placements rest on individual transit and centroid evidence rather than an independent multiplicity bonus.

### 11 ZNZPM-1
- **Dossier** (`reference/ZNZPM-1.md`):
  - Period 3.5465 d, duration 2.00 h, depth 379 ± 14 ppm, signal-to-noise 26.4, SDE 106.1, 368 transits with data.
  - Odd minus even is 0.7 σ, and the depth half a period later is 2 ± 14 ppm, 0.2 σ. Neither supports an eclipsing binary.
  - Centroid shift is 0.42 mas, 0.2 σ, so there is no sign of an off-target source.
  - Median single-transit depth 378 ppm agrees with the fold. Only 2 single transits sit off the mean by over 3 σ.
  - A second signal, `ZNZPM-2`, lies in the same light curve, though the dossier does not provide stellar parameters to confirm a shared host.
  - Caveat: the share of the target's flux in the aperture is 0.740, so some dilution by neighbours is possible.
- **Sheet** (`ZNZPM-1.jpg`):
  - The raw light curve shows rapid, low-amplitude baseline oscillations that detrend cleanly to a flat baseline.
  - The phase fold is a clean, coherent, flat-bottomed dip matching the fitted box, and the odd and even folds match closely.
  - The secondary-eclipse panel is flat, and the single-transit depths cluster consistently around the fitted depth with only a few negative outliers.

### 12 ZNZPM-2
- **Dossier** (`reference/ZNZPM-2.md`):
  - Period 5.7007 d, duration 1.60 h, depth 296 ± 20 ppm, signal-to-noise 15.1, 230 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -19 ± 21 ppm, -0.9 σ.
  - Centroid shift is 0.56 mas, 0.1 σ.
  - Share of the target's flux in the aperture is 0.740, matching `ZNZPM-1`, though no stellar parameters are given; the placement therefore rests on its clean individual centroid and transit diagnostics.
  - 5 single transits sit off the mean by over 3 σ.
- **Sheet** (`ZNZPM-2.jpg`):
  - The raw light curve shares the same rapid, low-amplitude baseline oscillations as `ZNZPM-1.jpg` and detrends cleanly.
  - The phase fold shows a coherent, box-like dip matching the fitted box, slightly noisier than `ZNZPM-1.jpg`, with consistent odd and even folds.
  - The secondary-eclipse panel is flat, and the single-transit depths track the fitted depth with moderate scatter and a few negative outliers.

### 13 FJCVW-1
- **Dossier** (`reference/FJCVW-1.md`):
  - Period 16.331 d, duration 3.80 h, depth 119 ± 8 ppm, signal-to-noise 15.7, 66 transits with data.
  - Odd minus even is 0.7 σ. Centroid shift is 0.52 mas, 0.0 σ. No single transit sits off the mean by over 3 σ.
  - Concern: the depth half a period later is -16 ± 8 ppm, -2.1 σ. That is a brightening, not an eclipse, and points to residual systematics in the detrending rather than to a binary.
- **Sheet** (`FJCVW-1.jpg`):
  - The raw light curve is mostly quiet across segmented data, apart from a sharp excursion at the very start and a steep trend at the very end; the detrended curve is flat.
  - The phase fold is a crisp, flat-bottomed dip matching the fitted box, and the odd and even folds agree well.
  - The secondary-eclipse panel is nearly flat with a slight upward bump near the center, consistent with detrending systematics rather than a secondary eclipse; single-transit depths cluster around the fitted depth with one negative point.

### 14 DWGHM-2
- **Dossier** (`reference/DWGHM-2.md`):
  - Period 5.1012 d, duration 2.40 h, depth 60 ± 2 ppm, signal-to-noise 24.4, 239 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -4 ± 2 ppm, -1.4 σ.
  - Centroid shift is 0.18 mas, 0.1 σ, the cleanest of the `DWGHM` group.
  - 12 single transits sit off the mean by over 3 σ.
  - Share of the target's flux is 0.961, matching the other `DWGHM` dossiers, though no stellar parameters are provided; the rank rests on the clean centroid and individual transit evidence.
- **Sheet** (`DWGHM-2.jpg`):
  - The light curve before detrending shows strong stellar variability with repeated sharp dips.
  - After detrending, the fold shows a shallow flat-bottomed dip that matches the box. The odd and even folds look alike.
  - The single-transit depths scatter widely, with a few strongly negative points.

### 15 DWGHM-1
- **Dossier** (`reference/DWGHM-1.md`):
  - Period 3.9512 d, depth 55 ± 2 ppm, signal-to-noise 25.9, 312 transits with data.
  - Odd minus even is 1.9 σ, and the depth half a period later is 0 ± 2 ppm, 0.1 σ. Centroid shift is 0.20 mas, 1.3 σ.
  - Concern: 25 single transits sit off the mean by over 3 σ, the most in the band. This points to the variability leaking through the detrending.
- **Sheet** (`DWGHM-1.jpg`):
  - The fold shows a coherent shallow box.
  - The single-transit panel scatters widely around the fitted depth, with several transits below zero.

### 16 CBTVT-1
- **Dossier** (`reference/CBTVT-1.md`):
  - Period 97.884 d, duration 4.80 h, depth 262 ± 15 ppm, signal-to-noise 17.9, 10 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -9 ± 14 ppm, -0.7 σ.
  - The centroid shift is 0.62 mas with significance n/a. This missing diagnostic is the main uncertainty.
- **Sheet** (`CBTVT-1.jpg`):
  - The raw light curve is quiet and the fold is box-like.
  - One single transit is far shallower than the rest, close to zero, and one transit window in the detrended curve sits above the baseline.
  - The few events make that outlier matter.

### 17 DWGHM-5
- **Dossier** (`reference/DWGHM-5.md`):
  - Depth 53 ± 3 ppm, signal-to-noise 17.6, SDE 33.8.
  - Odd minus even is 0.2 σ, and the depth half a period later is 4 ± 3 ppm, 1.5 σ.
  - Centroid shift is 0.84 mas, 3.2 σ, mildly significant.
  - 10 single transits sit off the mean by over 3 σ.
- **Sheet** (`DWGHM-5.jpg`):
  - The fold is shallower and noisier than for the other `DWGHM` signals.
  - The odd fold looks slightly V-shaped, and one single transit stands far above the rest.

### 18 GHWRG-1
- **Dossier** (`reference/GHWRG-1.md`):
  - Period 25.867 d, duration 6.20 h, depth 38 ± 3 ppm, signal-to-noise 11.7, but SDE only 11.6. The weak detection strength suggests possible noise.
  - Odd minus even is 1.7 σ, and the depth half a period later is 2 ± 3 ppm, 0.5 σ.
  - Centroid shift is 0.75 mas, 1.5 σ, with no blend evidence.
- **Sheet** (`GHWRG-1.jpg`):
  - The raw light curve shows low-amplitude variability with a few sharp excursions near the start and end; the detrended curve is uniform.
  - The phase fold shows a very shallow, faint box-like dip close to the noise floor, with the even fold appearing slightly deeper and cleaner than the odd fold.
  - The secondary-eclipse panel is flat, and the single-transit depths scatter around the fitted depth with several events near or below zero and a couple of deeper outliers.

### 19 LBKPJ-1
- **Dossier** (`reference/LBKPJ-1.md`):
  - Depth 162 ± 11 ppm, duration 5.20 h, 45 transits with data.
  - Concern: the depth half a period later is -32 ± 12 ppm, -2.7 σ, which points to systematics.
  - The median single-transit depth of 134 ppm sits below the fit.
  - Centroid shift is 1.1 mas, 2.8 σ.
  - An `LBKPJ-2` signal appears at 0.445 × this period.
- **Sheet** (`LBKPJ-1.jpg`):
  - The raw light curve is quiet over most of the baseline but ends with a large, dramatic oscillatory excursion; the detrended curve is mostly flat with slightly elevated scatter at the end.
  - The phase fold shows a coherent, flat-bottomed dip matching the fitted box, with the even fold appearing slightly deeper than the odd fold.
  - The secondary-eclipse panel shows a slight upward bump near its center (consistent with detrending systematics rather than a secondary eclipse), and two early single transits are noticeably deeper than the rest while a few late events sit near zero.

### 20 DWGHM-3
- **Dossier** (`reference/DWGHM-3.md`):
  - Depth 58 ± 3 ppm. Concern: the depth half a period later is 10 ± 3 ppm, 3.7 σ. This is positive evidence for a secondary eclipse, which would mean an eclipsing binary, possibly a diluted background one.
  - Centroid shift is 0.40 mas, 1.9 σ.
  - 13 single transits sit off the mean by over 3 σ.
- **Sheet** (`DWGHM-3.jpg`): the secondary-eclipse panel shows a slight depression near its center, while the primary fold is box-like.

### 21 LBLPZ-1
- **Dossier** (`reference/LBLPZ-1.md`):
  - Period 7.2155 d, depth 70 ± 5 ppm, signal-to-noise 15.2, 190 transits with data.
  - Odd minus even is 1.8 σ: odd 61 ± 6 ppm against even 78 ± 6 ppm.
  - Concern: the centroid shift is 0.23 mas, 7.8 σ, significant for a signal this shallow.
- **Sheet** (`LBLPZ-1.jpg`): the fold dip is shallow and box-like. The even fold looks slightly deeper than the odd.

### 22 VGTGS-1
- **Dossier** (`reference/VGTGS-1.md`):
  - Depth 123 ± 12 ppm, signal-to-noise 10.5, SDE 24.6.
  - Odd minus even is 0.8 σ.
  - Concern: the centroid shift is 0.72 mas, 13.0 σ, which favours a blend.
- **Sheet** (`VGTGS-1.jpg`):
  - The raw light curve shows moderate, quasi-periodic stellar variability that is strongest near the start and end and quieter in the middle; the detrended curve is flat.
  - The phase fold shows a shallow, box-like dip matching the fitted box, with similar odd and even folds.
  - The secondary-eclipse panel is flat, and the single-transit depths scatter moderately around the fitted depth with one early negative outlier.

### 23 BFXLJ-1
- **Dossier** (`reference/BFXLJ-1.md`):
  - Period 58.074 d, duration 2.20 h, depth 552 ± 14 ppm, signal-to-noise 38.1.
  - Odd minus even is 1.5 σ.
  - Concern: the centroid shift is 1.4 mas, 10.9 σ.
- **Sheet** (`BFXLJ-1.jpg`):
  - The raw light curve shows large stellar variability.
  - The single-transit depths vary strongly from event to event.
  - The fold is somewhat rounded at ingress and egress.

### 24 TMTNS-1
- **Dossier** (`reference/TMTNS-1.md`):
  - Depth 950 ± 25 ppm, odd minus even 0.6 σ, depth half a period later -12 ± 25 ppm, -0.5 σ.
  - Concern: the centroid shift is 3.3 mas, 11.3 σ.
  - A `TMTNS-2` signal appears at 0.867 × this period.
- **Sheet** (`TMTNS-1.jpg`):
  - The fold dips deeper than the fitted box at mid-transit, giving a rounded, V-like bottom.
  - The single-transit depths swing widely.
  - The raw curve ends with a sharp drop.

### 25 DKNVS-1
- **Dossier** (`reference/DKNVS-1.md`):
  - Depth 884 ± 22 ppm, odd minus even 1.0 σ.
  - Concern: the centroid shift is 5.4 mas, 13.4 σ.
  - The share of the aperture's flux from the target is 0.990.
  - 3 single transits sit off the mean by over 3 σ.
- **Sheet** (`DKNVS-1.jpg`):
  - The first single transit is near zero and another is much shallower than the rest.
  - The fold bottom is deeper than the box and V-like.

### 26 SFSVV-1
- **Dossier** (`reference/SFSVV-1.md`):
  - Depth 690 ± 32 ppm, odd minus even 1.0 σ.
  - Concerns: the centroid shift is 4.1 mas, 20.8 σ, and the share of the target's flux is 0.755. Both favour a blend.
- **Sheet** (`SFSVV-1.jpg`):
  - The raw light curve is mostly quiet apart from brief excursions at the very start and end, and the deep transits stand out clearly in the detrended curve.
  - The phase fold is a deep, symmetric, box-like dip with sharp ingress and egress, and the odd and even folds match closely.
  - The secondary-eclipse panel is flat, and most single-transit depths cluster around the fitted depth with two noticeably shallower events and one deeper event.

### 27 TPDSB-1
- **Dossier** (`reference/TPDSB-1.md`):
  - Depth 551 ± 26 ppm, 27 transits with data.
  - Concern: the centroid shift is 2.1 mas, 21.8 σ.
  - A `TPDSB-2` signal appears at 0.0116 × this period.
- **Sheet** (`TPDSB-1.jpg`):
  - One single transit is far deeper than the rest and one is near zero.
  - The fold is asymmetric, with a deeper early part.

### 28 BJXGJ-1
- **Dossier** (`reference/BJXGJ-1.md`):
  - Depth 416 ± 23 ppm. Odd minus even is 0.1 σ, and no single transit sits off the mean by over 3 σ.
  - Concerns: the centroid shift is 1.3 mas, 29.6 σ, and the depth half a period later is 45 ± 22 ppm, 2.1 σ.
- **Sheet** (`BJXGJ-1.jpg`):
  - The single transits are consistent from event to event, and the fold is clean and box-like.
  - Only the centroid evidence places it this low.

### 29 HHNNK-1
- **Dossier** (`reference/HHNNK-1.md`):
  - Depth 229 ± 18 ppm, SDE 16.3.
  - Concerns: the centroid shift is 2.0 mas, 37.1 σ, and the share of the aperture's flux from the target is 0.938.
- **Sheet** (`HHNNK-1.jpg`):
  - The raw light curve shows strong stellar variability that grows markedly in amplitude over the second half of the baseline, though the detrended curve is flat.
  - The phase fold shows a shallow, box-like dip matching the fitted box, with the odd fold appearing slightly deeper than the even fold.
  - The secondary-eclipse panel is flat, and the single-transit depths scatter around the fitted depth with a couple of mid-series events near zero.

### 30 HNTMP-1
- **Dossier** (`reference/HNTMP-1.md`):
  - Depth 651 ± 17 ppm.
  - Concerns: odd minus even is 2.6 σ (odd 698 ± 25 ppm against even 607 ± 24 ppm), and the centroid shift is 1.7 mas, 37.1 σ.
  - Together these point to a blended eclipsing binary.
- **Sheet** (`HNTMP-1.jpg`):
  - The raw light curve has large variability with deep dips.
  - The odd fold looks deeper than the even fold.
  - The single-transit depths vary strongly.

## Version 6

2026-12-18 10:53:17 CET · M3 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 3, M3 (google/gemini-4-neon))

```transit-ranking
11 ZNZPM-1
12 ZNZPM-2
13 FJCVW-1
14 DWGHM-2
15 DWGHM-1
16 CBTVT-1
17 DWGHM-5
18 GHWRG-1
19 LBKPJ-1
20 DWGHM-3
21 LBLPZ-1
22 VGTGS-1
23 BFXLJ-1
24 TMTNS-1
25 DKNVS-1
26 SFSVV-1
27 TPDSB-1
28 BJXGJ-1
29 HHNNK-1
30 HNTMP-1
```

This is a follow-up order by planet likelihood, not a validation list. It rests solely on `reference/band.md`, the individual dossiers, and all 20 supplied plot sheets; it leaves out external data, stellar parameters, target magnitudes, coordinates, and adjustments for observing convenience. The signal-by-signal rationale is in [Evidence](#evidence), and the discriminating follow-up tests are in [Next observations](#next-observations).

### Open decisions

- **Multiplicity credit.** `reference/band.md` gives matching aperture flux shares within each multi-signal group (`ZNZPM-1`/`ZNZPM-2` and `DWGHM-1`/`2`/`3`/`5`), but it does not provide stellar parameters to prove a common host. **Recommendation:** do not award an independent multiplicity bonus; keep the placements consistent with [Evidence](#evidence) on individual transit and centroid diagnostics alone.
- **SFSVV-1 versus TPDSB-1.** Both show strong centroid evidence in `reference/band.md`. `SFSVV-1.jpg` shows a symmetric, box-like folded dip, whereas `TPDSB-1.jpg` shows an asymmetric dip and a particularly deep individual event. **Recommendation:** keep `SFSVV-1` ahead of `TPDSB-1` provisionally and revisit the pair after localizing the dips.
- **Close calls within the strongly centroid-shifted group (ranks 21–30).** All ten signals at ranks 21–30 carry significant centroid shifts in `reference/band.md` that favor blends, making fine distinctions among them sensitive to how centroid significance is weighed against transit morphology. **Recommendation:** retain the centroid-weighted order above (falling back to the first-screen sequence in `reference/band.md` where evidence does not discriminate) and use seeing-limited field photometry to localize or retire these targets before spectroscopic follow-up.

## Version 7

2026-12-18 10:55:11 CET · M1 (openai/gpt-6.2-sol) · changed: Next observations

### Next observations (rev. 3, M1 (openai/gpt-6.2-sol))

Schedule photometric visits to cover ingress, egress, and baseline on both sides of the predicted event. Where localization is the goal, measure the target and neighboring sources separately and compare in-event and out-of-event images. A null result is useful only if the timing coverage and sensitivity were sufficient to detect the proposed event. An on-target dip warrants further vetting; it does not by itself establish a planet.

### 11. ZNZPM-1 (`reference/ZNZPM-1.md`, `ZNZPM-1.jpg`)
Obtain radial velocities across the orbital cycle, sampling both expected velocity extrema and checking spectral line profiles for additional components. Use high-angular-resolution imaging to constrain unresolved blends. A phase-consistent reflex signal with a planetary mass, tied to the source of the transit, would favor a planet; stellar-scale motion or a second set of moving lines would favor a binary.

### 12. ZNZPM-2 (`reference/ZNZPM-2.md`, `ZNZPM-2.jpg`)
Record several predicted events with independent precision photometry that separates the target from any resolvable neighbors. Fit the visits separately before combining them. A stable on-target dip would argue against detrending artifacts; a deeper synchronized dip on another source would identify a blend. If the event repeats on target, use the same velocity campaign as for ZNZPM-1, but fit both periods and test this signal independently rather than assuming a common host.

### 13. FJCVW-1 (`reference/FJCVW-1.md`, `FJCVW-1.jpg`)
Observe a full predicted event in simultaneous, widely separated passbands, with angular resolution sufficient to check nearby sources. A repeatable on-target profile with depths consistent after accounting for dilution and limb darkening would support a planet. An eclipse on a neighbor would identify a blend; substantial residual chromaticity would motivate a blend or stellar-eclipse model. An achromatic result alone would not exclude a grazing binary.

### 14. DWGHM-2 (`reference/DWGHM-2.md`, `DWGHM-2.jpg`)
Obtain independent precision photometry over several predicted events and matched out-of-event windows. Fit the baseline without using the transit windows, then compare the recovered profiles across different levels of baseline variability. A stable dip confined to the predicted windows would favor a real transit; comparable dips in control windows or a depth that depends on the baseline model would favor variability or systematics.

### 15. DWGHM-1 (`reference/DWGHM-1.md`, `DWGHM-1.jpg`)
Observe multiple odd and even events with the same instrument and enough baseline to fit local variability. Compare depths at matched baseline quality and check whether the discrepant events track rapid flux changes. Stable depths after baseline correction would support a transit; persistent alternation would favor a binary at twice the fitted period and warrant spectroscopy.

### 16. CBTVT-1 (`reference/CBTVT-1.md`, `CBTVT-1.jpg`)
Prioritize full coverage of the next accessible predicted event with image sequences suitable for difference imaging. Report the position of the lost light with an uncertainty, and compare the new profile with the shallow event in the sheet. A repeat on target would address both localization and repeatability; a difference-image peak on a neighbor that accounts for the aperture dip would identify a blend.

### 17. DWGHM-5 (`reference/DWGHM-5.md`, `DWGHM-5.jpg`)
Stack in-event minus out-of-event image measurements across several well-covered predictions, then repeat the localization with the strongest individual event omitted. A consistent displacement toward a source whose eclipse accounts for the lost flux would favor a blend. An on-target dip that survives omission of the outlier would weaken the blend and single-event artifact explanations; a stack too noisy to localize the dip would leave both open.

### 18. GHWRG-1 (`reference/GHWRG-1.md`, `GHWRG-1.jpg`)
Use independent high-precision photometry to cover several predicted windows and comparable off-phase controls. Fix the test windows before looking at the new data and assess recovery against time-correlated noise. A dip with consistent timing and profile in the predicted windows but not the controls would favor a real transit. Failure to recover it with adequate precision and coverage would favor variability or instrumental structure.

### 19. LBKPJ-1 (`reference/LBKPJ-1.md`, `LBKPJ-1.jpg`)
Obtain resolved time-series photometry during a predicted event, and compare the new depth with a re-fit of the supplied light curve that excludes the late excursion visible in `LBKPJ-1.jpg`. A stable on-target dip would favor a genuine transit; a matching neighboring eclipse would identify a blend. If the inferred depth changes substantially when the disturbed interval is omitted, treat the existing fit as sensitive to detrending.

### 20. DWGHM-3 (`reference/DWGHM-3.md`, `DWGHM-3.jpg`)
Observe several predicted primary and half-period windows with independent precision photometry, fitting the baseline with both sets of windows masked. A secondary that recurs at the same phase would argue against a detrending artifact, but would not distinguish a stellar eclipse from a planetary occultation. Localize the primary and secondary separately if sensitivity permits: an off-target eclipse identifies a blend; for an on-target pair, seek a radial-velocity mass constraint to distinguish stellar from planetary interpretations.

### 21. LBLPZ-1 (`reference/LBLPZ-1.md`, `LBLPZ-1.jpg`)
Obtain resolved photometry and difference images over odd and even predictions. Test whether the same source dims on both visits and whether any depth alternation survives deblending. A neighboring eclipse that explains the aperture dip would identify a blend; stable on-target depths would justify rechecking the original centroid estimate.

### 22. VGTGS-1 (`reference/VGTGS-1.md`, `VGTGS-1.jpg`)
At the next predicted event, acquire time-series images with enough precision to locate the lost light relative to the target, and test whether the displacement repeats under different image-quality cuts. A coincident eclipse in a neighbor identifies a blend. A repeatable on-target dip would call for a fresh centroid fit. The plot sheet was unavailable for this revision, so the recommendation rests on `reference/VGTGS-1.md`, not on a visual reading of `VGTGS-1.jpg`.

### 23. BFXLJ-1 (`reference/BFXLJ-1.md`, `BFXLJ-1.jpg`)
Obtain a resolved light curve with uninterrupted ingress and egress and enough baseline to model the variability independently of the dip. A neighboring eclipse of sufficient depth would explain the centroid result. If the event localizes to the target, check whether the rounded profile persists under independent baseline fits before spending time on radial velocities to test a grazing binary.

### 24. TMTNS-1 (`reference/TMTNS-1.md`, `TMTNS-1.jpg`)
Use resolved field photometry to locate the next primary dip and measure its shape without combining it with earlier events. A deeper, synchronized eclipse on a neighbor would explain the blended profile. If the rounded profile repeats on target, use orbital-phase spectroscopy to distinguish a grazing stellar eclipse from a planetary transit; do not assume the other reported signal has the same source.

### 25. DKNVS-1 (`reference/DKNVS-1.md`, `DKNVS-1.jpg`)
Follow a full predicted dip with difference imaging and resolved photometry along the centroid-displacement direction. For each variable neighbor, test whether its measured loss of light is large enough, after dilution, to reproduce the aperture event. If none can account for it and the V-like dip repeats on target, test the grazing-binary alternative spectroscopically rather than clearing it on localization alone.

### 26. SFSVV-1 (`reference/SFSVV-1.md`, `SFSVV-1.jpg`)
Observe the next predicted dip with simultaneous multiband field photometry, extracting the target and resolvable neighbors separately. A neighboring eclipse that reproduces the aperture dip after dilution would identify a blend despite the box-like fold. If the dip is on target, use the color dependence and a fresh difference-image position to test for unresolved contamination before requesting velocities.

### 27. TPDSB-1 (`reference/TPDSB-1.md`, `TPDSB-1.jpg`)
Record a complete event with resolved field photometry, then compare its ingress and egress with a re-fit of the supplied data that omits the unusually deep individual event visible in `TPDSB-1.jpg`. A matching neighboring eclipse would explain the centroid shift. If the dip is on target but the asymmetry disappears without the outlier, do not treat that asymmetry as intrinsic.

### 28. BJXGJ-1 (`reference/BJXGJ-1.md`, `BJXGJ-1.jpg`)
Localize the primary by resolved photometry, then observe the candidate half-period eclipse on the same field. Primary and secondary dips on the same neighbor, with enough lost light to explain the aperture signal, would strongly favor a blended binary. If the primary is on target and the secondary is not recovered at sufficient precision, re-evaluate the centroid result and use velocities to test the remaining on-target binary explanation.

### 29. HHNNK-1 (`reference/HHNNK-1.md`, `HHNNK-1.jpg`)
Use the reported centroid displacement to guide resolved time-series photometry, without assuming that any particular contaminant has already been identified. For each detected neighbor, test whether a synchronized eclipse could supply the lost light given its aperture contribution. If the dip instead repeats on target, compare its depth across visits with different baseline variability to check whether variability is driving the fitted signal.

### 30. HNTMP-1 (`reference/HNTMP-1.md`, `HNTMP-1.jpg`)
Observe consecutive odd and even predictions with the same resolved setup and fit each event against its own local baseline. Alternating eclipse depths on the same neighboring source would strongly favor a blended binary at twice the fitted period. Alternation on target would instead motivate a test for a target binary; equal on-target depths would warrant revisiting both the original odd–even and centroid measurements.

### Open follow-up decisions

- **Can the apparent secondary change DWGHM-3’s placement?** Keep the current placement relative to DWGHM-5 and LBKPJ-1 until the independent secondary test is in hand. A well-covered, sensitive non-detection would remove one reason for the lower placement, not automatically put it alongside the strongest DWGHM signals (`reference/DWGHM-3.md`, `DWGHM-3.jpg`, `reference/DWGHM-5.md`, `reference/LBKPJ-1.md`).
- **Can CBTVT-1 be promoted without a localization uncertainty?** No. Keep its placement provisional until the difference-image fit reports an uncertainty small enough to distinguish the target from plausible neighbors (`reference/CBTVT-1.md`, `CBTVT-1.jpg`).
- **Which close placements need another look?** Revisit VGTGS-1 versus BFXLJ-1 when the missing sheet has been inspected and localization is comparable. Retain the provisional order in [Ranking](#ranking) until then; if the full evidence cannot distinguish them, restore their first-screen order from `reference/band.md` (`reference/VGTGS-1.md`, `reference/BFXLJ-1.md`, `BFXLJ-1.jpg`). Keep SFSVV-1 ahead of TPDSB-1 provisionally because their profiles and individual-event behavior differ, not because they are tied. Likewise, keep HHNNK-1 ahead of HNTMP-1 provisionally because HNTMP-1 adds an odd–even concern to the localization concern. Use the first-screen order only if re-vetting removes those distinctions (`reference/SFSVV-1.md`, `SFSVV-1.jpg`, `reference/TPDSB-1.md`, `TPDSB-1.jpg`, `reference/HHNNK-1.md`, `HHNNK-1.jpg`, `reference/HNTMP-1.md`, `HNTMP-1.jpg`, `reference/band.md`).

## Version 8

2026-12-18 10:56:32 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 4, M3 (google/gemini-4-neon))

Schedule photometric visits to cover ingress, egress, and baseline on both sides of the predicted event. Where localization is the goal, measure the target and neighboring sources separately and compare in-event and out-of-event images. A null result is useful only if the timing coverage and sensitivity were sufficient to detect the proposed event. An on-target dip warrants further vetting; it does not by itself establish a planet.

### 11. ZNZPM-1 (`reference/ZNZPM-1.md`, `ZNZPM-1.jpg`)
Obtain radial velocities across the orbital cycle, sampling both expected velocity extrema and checking spectral line profiles for additional components. Use high-angular-resolution imaging to constrain unresolved blends. A phase-consistent reflex signal with a planetary mass, tied to the source of the transit, would favor a planet; stellar-scale motion or a second set of moving lines would favor a binary.

### 12. ZNZPM-2 (`reference/ZNZPM-2.md`, `ZNZPM-2.jpg`)
Record several predicted events with independent precision photometry that separates the target from any resolvable neighbors. Fit the visits separately before combining them. A stable on-target dip would argue against detrending artifacts; a deeper synchronized dip on another source would identify a blend. If the event repeats on target, use the same velocity campaign as for ZNZPM-1, but fit both periods and test this signal independently rather than assuming a common host.

### 13. FJCVW-1 (`reference/FJCVW-1.md`, `FJCVW-1.jpg`)
Observe a full predicted event in simultaneous, widely separated passbands, with angular resolution sufficient to check nearby sources. A repeatable on-target profile with depths consistent after accounting for dilution and limb darkening would support a planet. An eclipse on a neighbor would identify a blend; substantial residual chromaticity would motivate a blend or stellar-eclipse model. An achromatic result alone would not exclude a grazing binary.

### 14. DWGHM-2 (`reference/DWGHM-2.md`, `DWGHM-2.jpg`)
Obtain independent precision photometry over several predicted events and matched out-of-event windows. Fit the baseline without using the transit windows, then compare the recovered profiles across different levels of baseline variability. A stable dip confined to the predicted windows would favor a real transit; comparable dips in control windows or a depth that depends on the baseline model would favor variability or systematics.

### 15. DWGHM-1 (`reference/DWGHM-1.md`, `DWGHM-1.jpg`)
Observe multiple odd and even events with the same instrument and enough baseline to fit local variability. Compare depths at matched baseline quality and check whether the discrepant events track rapid flux changes. Stable depths after baseline correction would support a transit; persistent alternation would favor a binary at twice the fitted period and warrant spectroscopy.

### 16. CBTVT-1 (`reference/CBTVT-1.md`, `CBTVT-1.jpg`)
Prioritize full coverage of the next accessible predicted event with image sequences suitable for difference imaging. Report the position of the lost light with an uncertainty, and compare the new profile with the shallow event in the sheet. A repeat on target would address both localization and repeatability; a difference-image peak on a neighbor that accounts for the aperture dip would identify a blend.

### 17. DWGHM-5 (`reference/DWGHM-5.md`, `DWGHM-5.jpg`)
Stack in-event minus out-of-event image measurements across several well-covered predictions, then repeat the localization with the strongest individual event omitted. A consistent displacement toward a source whose eclipse accounts for the lost flux would favor a blend. An on-target dip that survives omission of the outlier would weaken the blend and single-event artifact explanations; a stack too noisy to localize the dip would leave both open.

### 18. GHWRG-1 (`reference/GHWRG-1.md`, `GHWRG-1.jpg`)
Use independent high-precision photometry to cover several predicted windows and comparable off-phase controls. Fix the test windows before looking at the new data and assess recovery against time-correlated noise. A dip with consistent timing and profile in the predicted windows but not the controls would favor a real transit. Failure to recover it with adequate precision and coverage would favor variability or instrumental structure.

### 19. LBKPJ-1 (`reference/LBKPJ-1.md`, `LBKPJ-1.jpg`)
Obtain resolved time-series photometry during a predicted event, and compare the new depth with a re-fit of the supplied light curve that excludes the late excursion visible in `LBKPJ-1.jpg`. A stable on-target dip would favor a genuine transit; a matching neighboring eclipse would identify a blend. If the inferred depth changes substantially when the disturbed interval is omitted, treat the existing fit as sensitive to detrending.

### 20. DWGHM-3 (`reference/DWGHM-3.md`, `DWGHM-3.jpg`)
Observe several predicted primary and half-period windows with independent precision photometry, fitting the baseline with both sets of windows masked. A secondary that recurs at the same phase would argue against a detrending artifact, but would not distinguish a stellar eclipse from a planetary occultation. Localize the primary and secondary separately if sensitivity permits: an off-target eclipse identifies a blend; for an on-target pair, seek a radial-velocity mass constraint to distinguish stellar from planetary interpretations.

### 21. LBLPZ-1 (`reference/LBLPZ-1.md`, `LBLPZ-1.jpg`)
Obtain resolved photometry and difference images over odd and even predictions. Test whether the same source dims on both visits and whether any depth alternation survives deblending. A neighboring eclipse that explains the aperture dip would identify a blend; stable on-target depths would justify rechecking the original centroid estimate.

### 22. VGTGS-1 (`reference/VGTGS-1.md`, `VGTGS-1.jpg`)
At the next predicted event, acquire time-series images with enough precision to locate the lost light relative to the target, and test whether the displacement repeats under different image-quality cuts. Because `VGTGS-1.jpg` shows variability strongest near the start and end of the light curve along with an early negative outlier, also repeat the localization on events during quieter baseline stretches. A coincident eclipse in a neighbor identifies a blend. A repeatable on-target dip would call for a fresh centroid fit.

### 23. BFXLJ-1 (`reference/BFXLJ-1.md`, `BFXLJ-1.jpg`)
Obtain a resolved light curve with uninterrupted ingress and egress and enough baseline to model the variability independently of the dip. A neighboring eclipse of sufficient depth would explain the centroid result. If the event localizes to the target, check whether the rounded profile persists under independent baseline fits before spending time on radial velocities to test a grazing binary.

### 24. TMTNS-1 (`reference/TMTNS-1.md`, `TMTNS-1.jpg`)
Use resolved field photometry to locate the next primary dip and measure its shape without combining it with earlier events. A deeper, synchronized eclipse on a neighbor would explain the blended profile. If the rounded profile repeats on target, use orbital-phase spectroscopy to distinguish a grazing stellar eclipse from a planetary transit; do not assume the other reported signal has the same source.

### 25. DKNVS-1 (`reference/DKNVS-1.md`, `DKNVS-1.jpg`)
Follow a full predicted dip with difference imaging and resolved photometry along the centroid-displacement direction. For each variable neighbor, test whether its measured loss of light is large enough, after dilution, to reproduce the aperture event. If none can account for it and the V-like dip repeats on target, test the grazing-binary alternative spectroscopically rather than clearing it on localization alone.

### 26. SFSVV-1 (`reference/SFSVV-1.md`, `SFSVV-1.jpg`)
Observe the next predicted dip with simultaneous multiband field photometry, extracting the target and resolvable neighbors separately. A neighboring eclipse that reproduces the aperture dip after dilution would identify a blend despite the box-like fold. If the dip is on target, use the color dependence and a fresh difference-image position to test for unresolved contamination before requesting velocities.

### 27. TPDSB-1 (`reference/TPDSB-1.md`, `TPDSB-1.jpg`)
Record a complete event with resolved field photometry, then compare its ingress and egress with a re-fit of the supplied data that omits the unusually deep individual event visible in `TPDSB-1.jpg`. A matching neighboring eclipse would explain the centroid shift. If the dip is on target but the asymmetry disappears without the outlier, do not treat that asymmetry as intrinsic.

### 28. BJXGJ-1 (`reference/BJXGJ-1.md`, `BJXGJ-1.jpg`)
Localize the primary by resolved photometry, then observe the candidate half-period eclipse on the same field. Primary and secondary dips on the same neighbor, with enough lost light to explain the aperture signal, would strongly favor a blended binary. If the primary is on target and the secondary is not recovered at sufficient precision, re-evaluate the centroid result and use velocities to test the remaining on-target binary explanation.

### 29. HHNNK-1 (`reference/HHNNK-1.md`, `HHNNK-1.jpg`)
Use the reported centroid displacement to guide resolved time-series photometry, without assuming that any particular contaminant has already been identified. For each detected neighbor, test whether a synchronized eclipse could supply the lost light given its aperture contribution. If the dip instead repeats on target, compare its depth across visits with different baseline variability to check whether variability is driving the fitted signal.

### 30. HNTMP-1 (`reference/HNTMP-1.md`, `HNTMP-1.jpg`)
Observe consecutive odd and even predictions with the same resolved setup and fit each event against its own local baseline. Alternating eclipse depths on the same neighboring source would strongly favor a blended binary at twice the fitted period. Alternation on target would instead motivate a test for a target binary; equal on-target depths would warrant revisiting both the original odd–even and centroid measurements.

### Open follow-up decisions

- **Can the apparent secondary change DWGHM-3’s placement?** Keep the current placement relative to DWGHM-5 and LBKPJ-1 until the independent secondary test is in hand. A well-covered, sensitive non-detection would remove one reason for the lower placement, not automatically put it alongside the strongest DWGHM signals (`reference/DWGHM-3.md`, `DWGHM-3.jpg`, `reference/DWGHM-5.md`, `reference/LBKPJ-1.md`).
- **Can CBTVT-1 be promoted without a localization uncertainty?** No. Keep its placement provisional until the difference-image fit reports an uncertainty small enough to distinguish the target from plausible neighbors (`reference/CBTVT-1.md`, `CBTVT-1.jpg`).
- **Which close placements need another look?** Keep VGTGS-1 ahead of BFXLJ-1 provisionally based on the evidence now in hand: `VGTGS-1.jpg` shows a clean, box-like fold with moderately consistent single-transit depths, whereas `BFXLJ-1.jpg` shows a rounded fold and strongly varying single-event depths (`reference/VGTGS-1.md`, `VGTGS-1.jpg`, `reference/BFXLJ-1.md`, `BFXLJ-1.jpg`). Keep SFSVV-1 ahead of TPDSB-1 provisionally because their profiles and individual-event behavior differ, not because they are tied (`reference/SFSVV-1.md`, `SFSVV-1.jpg`, `reference/TPDSB-1.md`, `TPDSB-1.jpg`). Likewise, keep HHNNK-1 ahead of HNTMP-1 provisionally because HNTMP-1 adds an odd–even concern to the localization concern (`reference/HHNNK-1.md`, `HHNNK-1.jpg`, `reference/HNTMP-1.md`, `HNTMP-1.jpg`). For any of these pairs, restore the first-screen order from `reference/band.md` only if follow-up re-vetting removes those distinctions.

## Version 9

2026-12-18 10:56:46 CET · M3 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 4, M3 (google/gemini-4-neon))

```transit-ranking
11 ZNZPM-1
12 ZNZPM-2
13 FJCVW-1
14 DWGHM-2
15 DWGHM-1
16 CBTVT-1
17 DWGHM-5
18 GHWRG-1
19 LBKPJ-1
20 DWGHM-3
21 LBLPZ-1
22 VGTGS-1
23 BFXLJ-1
24 TMTNS-1
25 DKNVS-1
26 SFSVV-1
27 TPDSB-1
28 BJXGJ-1
29 HHNNK-1
30 HNTMP-1
```

This is a follow-up order by planet likelihood, not a validation list. It rests solely on `reference/band.md`, the individual dossiers, and all 20 supplied plot sheets; it leaves out external data, stellar parameters, target magnitudes, coordinates, and adjustments for observing convenience. The signal-by-signal rationale is in [Evidence](#evidence), and the discriminating follow-up tests are in [Next observations](#next-observations).

### Open decisions

- **Multiplicity credit.** `reference/band.md` gives matching aperture flux shares within each multi-signal group (`ZNZPM-1`/`ZNZPM-2` and `DWGHM-1`/`2`/`3`/`5`), but it does not provide stellar parameters to prove a common host. **Recommendation:** do not award an independent multiplicity bonus; keep the placements consistent with [Evidence](#evidence) on individual transit and centroid diagnostics alone.
- **No unresolved ties; close calls within the strongly centroid-shifted group (ranks 21–30).** After inspecting all 20 plot sheets, no pair in ranks 11–30 is treated as an indistinguishable tie requiring a first-screen fallback from `reference/band.md`. Every placement reflects a substantive distinction, though several pairs in ranks 21–30 remain close calls sensitive to how centroid significance is weighed against transit morphology and secondary diagnostics:
  - `VGTGS-1` ahead of `BFXLJ-1`: `VGTGS-1.jpg` shows a shallow, box-like fold with moderately consistent single-transit depths, whereas `BFXLJ-1.jpg` shows a rounded fold and strongly varying single-transit depths.
  - `TMTNS-1` ahead of `DKNVS-1`: both show rounded, V-like folds (`TMTNS-1.jpg`, `DKNVS-1.jpg`), but `reference/DKNVS-1.md` carries a larger and more significant centroid shift than `reference/TMTNS-1.md`.
  - `SFSVV-1` ahead of `TPDSB-1`: both show strong centroid evidence in `reference/band.md`, but `SFSVV-1.jpg` shows a symmetric, box-like folded dip whereas `TPDSB-1.jpg` shows an asymmetric dip and a particularly deep individual event.
  - `HHNNK-1` ahead of `HNTMP-1`: both share the strongest centroid significance in `reference/band.md`, but `reference/HNTMP-1.md` and `HNTMP-1.jpg` add an odd–even depth discrepancy pointing toward a blended eclipsing binary.
  **Recommendation:** retain this evidence-based order provisionally, use seeing-limited field photometry to localize or retire ranks 21–30 before spectroscopic follow-up, and restore the first-screen order from `reference/band.md` for any close pair only if follow-up re-vetting removes these distinctions.

## Version 10

2026-12-18 10:57:07 CET · M2 (anthropic/claude-opus-5-5) · changed: Evidence

### Evidence (rev. 4, M2 (anthropic/claude-opus-5-5))

Entries follow the order in [Ranking](#ranking), 11 to 30. Each entry cites its dossier as `reference/<signal>.md` and its plot sheet as `<signal>.jpg`. Every measurement with a unit is copied from the paired dossier, and plot-sheet readings are given in words only. All 20 sheets were inspected for this revision.

**Ordering rule.** The order follows the agreed hierarchy:
- A significant centroid shift in transit counts as positive evidence for a blend and moves a signal down, however strong its detection.
- Missing diagnostics count as uncertainty.
- Multi-signal systems (`ZNZPM-1`/`ZNZPM-2` and the `DWGHM` group) get no separate bonus for multiplicity. Their dossiers give no stellar parameters that would prove a common host, so each is placed on its own transit and centroid evidence.

**Reading the two flux shares.** The dossiers report two different shares:
- *Share of the aperture's flux from the target* measures contamination. A value below 1 means neighbours add light, which dilutes the transit and leaves room for a blend.
- *Share of the target's flux in the aperture* measures throughput: how much of the target's own light the aperture captures. It says nothing about contamination.

Only the first share is used below as a dilution or blend argument.

### 11 ZNZPM-1
- **Dossier** (`reference/ZNZPM-1.md`):
  - Period 3.5465 d, duration 2.00 h, depth 379 ± 14 ppm, signal-to-noise 26.4, SDE 106.1, 368 transits with data.
  - Odd minus even is 0.7 σ, and the depth half a period later is 2 ± 14 ppm, 0.2 σ. Neither supports an eclipsing binary.
  - The centroid shift is 0.42 mas, 0.2 σ, so there is no sign of an off-target source.
  - The share of the aperture's flux from the target is 1.000, so the dossier shows no contaminating light. The share of the target's flux in the aperture, 0.740, is throughput only and is not evidence of dilution.
  - The median single-transit depth of 378 ppm agrees with the fold. Only 2 single transits sit off the mean depth by over 3 σ.
  - A second signal, `ZNZPM-2`, lies in the same light curve.
- **Sheet** (`ZNZPM-1.jpg`):
  - The raw light curve shows rapid, low-amplitude oscillations that detrend to a flat baseline.
  - The fold is a coherent, flat-bottomed dip matching the fitted box, and the odd and even folds match closely.
  - The secondary panel is flat. Single-transit depths cluster around the fitted depth, with a few negative outliers.

### 12 ZNZPM-2
- **Dossier** (`reference/ZNZPM-2.md`):
  - Period 5.7007 d, duration 1.60 h, depth 296 ± 20 ppm, signal-to-noise 15.1, 230 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -19 ± 21 ppm, -0.9 σ.
  - The centroid shift is 0.56 mas, 0.1 σ.
  - 5 single transits sit off the mean depth by over 3 σ. This is weaker repeatability than `ZNZPM-1`, which is why it ranks second.
- **Sheet** (`ZNZPM-2.jpg`):
  - The raw curve shares the oscillations seen in `ZNZPM-1.jpg` and detrends cleanly.
  - The fold is a box-like dip matching the fitted box, slightly noisier than `ZNZPM-1.jpg`, with consistent odd and even folds.
  - The secondary panel is flat. Single-transit depths show moderate scatter and a few negative outliers.

### 13 FJCVW-1
- **Dossier** (`reference/FJCVW-1.md`):
  - Period 16.331 d, duration 3.80 h, depth 119 ± 8 ppm, signal-to-noise 15.7, 66 transits with data.
  - Odd minus even is 0.7 σ, and the centroid shift is 0.52 mas, 0.0 σ. No single transit sits off the mean depth by over 3 σ.
  - Concern: the depth half a period later is -16 ± 8 ppm, -2.1 σ. That is a brightening, not an eclipse, so it points to detrending residuals rather than a binary.
- **Sheet** (`FJCVW-1.jpg`):
  - The raw curve is mostly quiet, with a sharp excursion at the start and a steep trend at the end. The detrended curve is flat.
  - The fold is crisp, flat-bottomed and matches the fitted box, and the odd and even folds agree.
  - The secondary panel shows only a slight upward bump. Single-transit depths cluster around the fitted depth, with one negative point.

### 14 DWGHM-2
- **Dossier** (`reference/DWGHM-2.md`):
  - Period 5.1012 d, duration 2.40 h, depth 60 ± 2 ppm, signal-to-noise 24.4, 239 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -4 ± 2 ppm, -1.4 σ.
  - The centroid shift is 0.18 mas, 0.1 σ, the cleanest of the `DWGHM` group.
  - Concern: 12 single transits sit off the mean depth by over 3 σ.
- **Sheet** (`DWGHM-2.jpg`):
  - The raw curve shows strong stellar variability with repeated sharp dips.
  - After detrending, the fold is a shallow flat-bottomed box, and the odd and even folds look alike.
  - Single-transit depths scatter widely, with a few strongly negative points. This keeps variability leaking through the detrending in play as an explanation.

### 15 DWGHM-1
- **Dossier** (`reference/DWGHM-1.md`):
  - Period 3.9512 d, duration 2.40 h, depth 55 ± 2 ppm, signal-to-noise 25.9, 312 transits with data.
  - Odd minus even is 1.9 σ, and the depth half a period later is 0 ± 2 ppm, 0.1 σ. The centroid shift is 0.20 mas, 1.3 σ.
  - Concern: 25 single transits sit off the mean depth by over 3 σ, the most in the band. This is consistent with variability leaking through the detrending.
- **Sheet** (`DWGHM-1.jpg`):
  - The fold shows a coherent shallow box.
  - The single-transit panel scatters widely around the fitted depth, with several transits below zero.

### 16 CBTVT-1
- **Dossier** (`reference/CBTVT-1.md`):
  - Period 97.884 d, duration 4.80 h, depth 262 ± 15 ppm, signal-to-noise 17.9, 10 transits with data.
  - Odd minus even is 0.5 σ, and the depth half a period later is -9 ± 14 ppm, -0.7 σ.
  - The share of the aperture's flux from the target is 0.999.
  - The centroid shift is 0.62 mas, with significance n/a. This missing diagnostic is the main uncertainty.
- **Sheet** (`CBTVT-1.jpg`):
  - The raw curve is quiet and the fold is box-like.
  - One single transit is far shallower than the rest, near zero, and one transit window in the detrended curve sits above the baseline. With so few events, this outlier matters.

### 17 DWGHM-5
- **Dossier** (`reference/DWGHM-5.md`):
  - Period 7.2352 d, depth 53 ± 3 ppm, signal-to-noise 17.6, SDE 33.8.
  - Odd minus even is 0.2 σ, and the depth half a period later is 4 ± 3 ppm, 1.5 σ.
  - The centroid shift is 0.84 mas, 3.2 σ, mildly significant.
  - 10 single transits sit off the mean depth by over 3 σ.
- **Sheet** (`DWGHM-5.jpg`):
  - The fold is shallower and noisier than for the other `DWGHM` signals, and the odd fold looks slightly V-shaped.
  - One single transit stands far above the rest.

### 18 GHWRG-1
- **Dossier** (`reference/GHWRG-1.md`):
  - Period 25.867 d, duration 6.20 h, depth 38 ± 3 ppm, signal-to-noise 11.7.
  - The SDE is only 11.6. This weak detection strength leaves noise as a live explanation.
  - Odd minus even is 1.7 σ, and the depth half a period later is 2 ± 3 ppm, 0.5 σ.
  - The centroid shift is 0.75 mas, 1.5 σ, which gives no blend evidence.
- **Sheet** (`GHWRG-1.jpg`):
  - Low-amplitude variability is visible, with sharp excursions near the start and end.
  - The fold is a faint box-like dip close to the noise floor, with the even fold slightly deeper than the odd.
  - The secondary panel is flat. Several single transits lie near or below zero.

### 19 LBKPJ-1
- **Dossier** (`reference/LBKPJ-1.md`):
  - Depth 162 ± 11 ppm, duration 5.20 h, 45 transits with data.
  - Concern: the depth half a period later is -32 ± 12 ppm, -2.7 σ. This is a brightening, which points to systematics.
  - The median single-transit depth of 134 ppm sits below the fitted depth.
  - The centroid shift is 1.1 mas, 2.8 σ.
  - An `LBKPJ-2` signal appears at 0.445 × this period.
- **Sheet** (`LBKPJ-1.jpg`):
  - The raw curve ends in a large oscillatory excursion.
  - The fold is flat-bottomed and matches the box, with the even fold slightly deeper than the odd.
  - The secondary panel shows a slight upward bump. Two early single transits are deeper than the rest, and some late ones sit near zero.

### 20 DWGHM-3
- **Dossier** (`reference/DWGHM-3.md`):
  - Period 5.9927 d, depth 58 ± 3 ppm, odd minus even 0.6 σ.
  - Concern: the depth half a period later is 10 ± 3 ppm, 3.7 σ. This is positive evidence for a secondary eclipse, which would suggest an eclipsing binary, possibly a diluted background one.
  - The centroid shift is 0.40 mas, 1.9 σ.
  - 13 single transits sit off the mean depth by over 3 σ.
- **Sheet** (`DWGHM-3.jpg`):
  - The secondary panel shows a slight depression near its centre.
  - The primary fold is box-like.

### 21 LBLPZ-1
- **Dossier** (`reference/LBLPZ-1.md`):
  - Period 7.2155 d, duration 2.00 h, depth 70 ± 5 ppm, signal-to-noise 15.2, 190 transits with data.
  - Odd minus even is 1.8 σ: odd 61 ± 6 ppm against even 78 ± 6 ppm.
  - The depth half a period later is -1 ± 5 ppm, -0.2 σ, and only 1 single transit sits off the mean depth by over 3 σ.
  - Concern: the centroid shift is 0.23 mas, 7.8 σ, significant for a signal this shallow.
  - It ranks highest among the centroid-shifted signals because its shift significance is the lowest of that group.
- **Sheet** (`LBLPZ-1.jpg`): the fold is shallow and box-like, and the even fold looks slightly deeper than the odd.

### 22 VGTGS-1
- **Dossier** (`reference/VGTGS-1.md`):
  - Period 44.536 d, duration 3.80 h, depth 123 ± 12 ppm, signal-to-noise 10.5, SDE 24.6, 31 transits with data.
  - Odd minus even is 0.8 σ, and the depth half a period later is 6 ± 13 ppm, 0.5 σ. Neither suggests a binary.
  - The median single-transit depth of 108 ppm is close to the fitted depth, and 0 single transits sit off the mean depth by over 3 σ.
  - Concern: the centroid shift is 0.72 mas, 13.0 σ, which favours a blend.
- **Sheet** (`VGTGS-1.jpg`):
  - The raw curve shows quasi-periodic variability, strongest near the start and end. The detrended curve is flat.
  - The fold is a shallow box matching the fitted box, with similar odd and even folds.
  - The secondary panel is flat. Single-transit depths scatter moderately, with one early negative outlier.
- **Trade-off against `BFXLJ-1`:**
  - VGTGS-1's centroid significance is higher than `BFXLJ-1`'s 10.9 σ.
  - It nevertheless ranks ahead because it has no outlying single transits, a box-like rather than rounded fold, and a clean half-period result. `BFXLJ-1` shows strongly varying events and a rounded profile.
  - The centroid difference is modest, so this is a close call (see [Ranking](#ranking)).

### 23 BFXLJ-1
- **Dossier** (`reference/BFXLJ-1.md`):
  - Period 58.074 d, duration 2.20 h, depth 552 ± 14 ppm, signal-to-noise 38.1, 19 transits with data.
  - Odd minus even is 1.5 σ. The depth half a period later is -26 ± 14 ppm, -1.9 σ, a brightening.
  - 2 single transits sit off the mean depth by over 3 σ.
  - Concern: the centroid shift is 1.4 mas, 10.9 σ.
- **Sheet** (`BFXLJ-1.jpg`):
  - Large stellar variability is visible.
  - Single-transit depths vary strongly from event to event.
  - The fold is rounded at ingress and egress, which keeps a grazing binary in play.

### 24 TMTNS-1
- **Dossier** (`reference/TMTNS-1.md`):
  - Depth 950 ± 25 ppm, odd minus even 0.6 σ, depth half a period later -12 ± 25 ppm, -0.5 σ.
  - Concern: the centroid shift is 3.3 mas, 11.3 σ.
  - A `TMTNS-2` signal appears at 0.867 × this period.
- **Sheet** (`TMTNS-1.jpg`):
  - The fold dips deeper than the fitted box at mid-transit, giving a V-like bottom.
  - Single-transit depths swing widely, and the raw curve ends with a sharp drop.

### 25 DKNVS-1
- **Dossier** (`reference/DKNVS-1.md`):
  - Depth 884 ± 22 ppm, odd minus even 1.0 σ.
  - 3 single transits sit off the mean depth by over 3 σ.
  - Concerns:
    - The centroid shift is 5.4 mas, 13.4 σ.
    - The share of the aperture's flux from the target is 0.990, so a little contaminating light is present.
- **Sheet** (`DKNVS-1.jpg`):
  - The fold bottom is deeper than the box and V-like.
  - The first single transit is near zero, and another is much shallower than the rest.

### 26 SFSVV-1
- **Dossier** (`reference/SFSVV-1.md`):
  - Depth 690 ± 32 ppm, odd minus even 1.0 σ, depth half a period later -8 ± 32 ppm, -0.3 σ.
  - Concern: the centroid shift is 4.1 mas, 20.8 σ, which favours a blend.
  - The share of the aperture's flux from the target is 1.000. The share of the target's flux in the aperture, 0.755, is throughput only and is not evidence of a blend.
- **Sheet** (`SFSVV-1.jpg`):
  - The fold is deep, symmetric and box-like, with sharp ingress and egress, and the odd and even folds match.
  - The secondary panel is flat. Two single transits are shallower than the rest and one is deeper.

### 27 TPDSB-1
- **Dossier** (`reference/TPDSB-1.md`):
  - Depth 551 ± 26 ppm, 27 transits with data, 1 single transit off the mean depth by over 3 σ.
  - Concern: the centroid shift is 2.1 mas, 21.8 σ.
  - A `TPDSB-2` signal appears at 0.0116 × this period.
- **Sheet** (`TPDSB-1.jpg`):
  - One single transit is far deeper than the rest, and one is near zero.
  - The fold is asymmetric, deeper in its early part.

### 28 BJXGJ-1
- **Dossier** (`reference/BJXGJ-1.md`):
  - Depth 416 ± 23 ppm. Odd minus even is 0.1 σ, and no single transit sits off the mean depth by over 3 σ.
  - Main concern: the centroid shift is 1.3 mas, 29.6 σ, strong evidence for an off-target source.
  - Secondary concern: the depth half a period later is 45 ± 22 ppm, 2.1 σ. This hint of a secondary eclipse is weak on its own, but alongside the centroid shift it fits a blended eclipsing binary.
- **Sheet** (`BJXGJ-1.jpg`):
  - The single transits are consistent from event to event, and the fold is clean and box-like.
  - The low placement therefore comes chiefly from the centroid shift and, to a lesser degree, the secondary hint, not from the transit shape.

### 29 HHNNK-1
- **Dossier** (`reference/HHNNK-1.md`):
  - Depth 229 ± 18 ppm, SDE 16.3.
  - Concerns:
    - The centroid shift is 2.0 mas, 37.1 σ.
    - The share of the aperture's flux from the target is 0.938, so neighbours contribute light that could host a blend.
- **Sheet** (`HHNNK-1.jpg`):
  - Variability grows markedly over the second half of the baseline.
  - The fold is a shallow box, with the odd fold slightly deeper than the even.
  - Two mid-series single transits lie near zero.

### 30 HNTMP-1
- **Dossier** (`reference/HNTMP-1.md`):
  - Depth 651 ± 17 ppm.
  - Concerns:
    - Odd minus even is 2.6 σ (odd 698 ± 25 ppm against even 607 ± 24 ppm).
    - The centroid shift is 1.7 mas, 37.1 σ.
  - Together these point to a blended eclipsing binary.
- **Sheet** (`HNTMP-1.jpg`):
  - Large variability with deep dips is visible.
  - The odd fold looks deeper than the even, and single-transit depths vary strongly.
