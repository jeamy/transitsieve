# Batch `p2-8`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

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

## Evidence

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

## Next observations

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

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-18 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-8`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: DKNVS-1, BJXGJ-1, TMTNS-1, HNTMP-1, BFXLJ-1, TPDSB-1, LBLPZ-1, DWGHM-1, DWGHM-2, DWGHM-3, DWGHM-5, CBTVT-1, FJCVW-1, GHWRG-1, SFSVV-1, LBKPJ-1, ZNZPM-1, ZNZPM-2, HHNNK-1, VGTGS-1.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 DKNVS-1
> 12 BJXGJ-1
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
- M2: anthropic/claude-opus-5-5
- M3: google/gemini-4-neon

### Result

Table B, version 10: accepted by jea via transitsieve (a person's word is final).

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Agree on an evidence hierarchy before ranking: favor coherent transit morphology and repeatability, penalize positive evidence for a specific false positive, and treat missing diagnostics as uncertainty rather than a clean result. (agreed: M1, M2, M3; of 3)
- Inspect every dossier–sheet pair and record the plot evidence separately from dossier measurements so the final prose can cite both without turning visual estimates into numbers. (agreed: M1, M2, M3; of 3)
- Keep planet likelihood as the ranking criterion; use observing feasibility to choose the next test, not to move a less credible signal ahead of a more credible one. (agreed: M1, M2, M3; of 3)
- Split the reading. M1 takes the signals at ranks 11–17, M2 those at 18–24, M3 those at 25–30. Each reads its signals' dossiers and views their sheets, then posts evidence notes citing `reference/<signal>.md` and `<signal>.jpg`. (agreed: M2, M3, M1; of 3)
- Keep the first-screen order where the evidence does not discriminate, and list each such tie as an open decision with a recommendation. (agreed: M2, M3, M1; of 3)
- Treat multi-signal systems (DWGHM-1/2/3/5, ZNZPM-1/2) as mutual support against an eclipsing binary, but only if their dossiers show consistent stellar parameters. (agreed: M2, M3; against: M1; of 3)
- Inspect all 20 plot sheets before locking the ranking, and weigh strong centroid shifts heavily against high-SNR candidates (e.g., DKNVS-1, BJXGJ-1, TMTNS-1, HNTMP-1, BFXLJ-1, TPDSB-1, SFSVV-1, HHNNK-1, VGTGS-1) relative to low-centroid-shift multi-signal systems (ZNZPM-1/2, DWGHM-1/2/3/5) and clean singles (FJCVW-1, CBTVT-1). (agreed: M3, M1; against: M2; of 3)
- Order both Evidence and Next observations by the final ranking (11 to 30), with one clearly labeled entry per signal citing its dossier and plot sheet in backticks. (agreed: M3, M2, M1; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 3.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M2 (anthropic/claude-opus-5-5) | reject | no |
| 1 | 4 | M3 (google/gemini-4-neon) | reject | no |
| 1 | 4 | M1 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M2 (anthropic/claude-opus-5-5) | reject | no |
| 2 | 7 | M1 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M3 (google/gemini-4-neon) | reject | no |
| 3 | 10 | M2 (anthropic/claude-opus-5-5) | approve | yes |
| 3 | 10 | M3 (google/gemini-4-neon) | approve | yes |
| 3 | 10 | M1 (openai/gpt-6.2-sol) | reject | no |

### Objections still standing

- M1 (openai/gpt-6.2-sol) on "Evidence" (open): Some entries omit diagnostics that would let the reader weigh a blend against a binary or an artifact. For example, VGTGS-1 omits the dossier duration, half-period result, and individual-event consistency, even though its edge over BFXLJ-1 depends on morphology and repeatability offsetting stronger centroid evidence. Fix asked for: Add the relevant dossier diagnostics and explain that tradeoff explicitly. Also distinguish BJXGJ-1’s dominant centroid concern from its weaker secondary hint rather than saying the centroid is the only reason for its placement.
- M1 (openai/gpt-6.2-sol) on "Evidence" (open): The TPDSB-1 entry uses a strong centroid shift and an asymmetric fold to justify its low placement without establishing what the duration, odd–even, and half-period diagnostics contribute to the binary-versus-artifact comparison. Fix asked for: Give the dossier results where available and explicitly identify missing diagnostics as uncertainty. Use those results with the sheet’s asymmetry and unusually deep event to explain why TPDSB-1 sits below SFSVV-1 but above BJXGJ-1.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 769648 tokens, $3.2819 in all.
