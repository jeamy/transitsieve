# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 08:27:10 CET · M1 (google/gemini-4-neon) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (google/gemini-4-neon))

Provide exactly one `transit-ranking` fenced code block listing all 20 signals of batch `p2-3` once with contiguous ranks 11 to 30 from most to least likely planetary, ordered by planet likelihood under the agreed tiered rubric (clean, repeatable transits with consistent odd/even depths first; singl

### Evidence (rev. 1, M1 (google/gemini-4-neon))

Argue every signal's placement from its dossier (`reference/<signal>.md`, `reference/band.md`) and its inspected plot sheet (`<signal>.jpg`), weighing transit evidence (shape, depth, duration, odd/even transits, secondary eclipse, single-transit consistency) against competing explanations (eclipsing

### Next observations (rev. 1, M1 (google/gemini-4-neon))

Specify for each of the 20 signals the single next observation that would best decide between the planetary hypothesis and its leading competing explanation, grounded in its dossier and plot sheet. List all open decisions—including any close within-tier tie-breaks or borderline swaps—explicitly with

## Version 2

2026-12-18 08:27:49 CET · M2 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 2, M2 (openai/gpt-6.2-sol))

### KTVPS-1 — upper tier
`reference/band.md` gives a depth of 382 ± 12 ppm and a duration of 1.40 h. The odd/even difference is 1.4 σ, the half-period fit is -14 ± 12 ppm, -1.2 σ, and the centroid shift is 0.43 mas, 0.7 σ. The individual depth estimates are noisy in `KTVPS-1.jpg`, but both parity folds recover the same flat-bottomed dip with a quiet adjacent baseline. A repeating instrumental artifact is the main alternative to test: the dip is much clearer in the fold than in individual events. Even so, the agreement between parity folds and the lack of a detected secondary or centroid displacement put it above the other three signals reviewed here. The sheet does not establish achromaticity.

### SLXSH-1 — middle tier, ahead of GCWBK-1
`reference/SLXSH-1.md` gives a depth of 1,109 ± 36 ppm and a duration of 1.60 h. The odd/even difference is 2.6 σ, the half-period fit is -71 ± 40 ppm, -1.8 σ, and no individual depth is flagged as an outlier. `SLXSH-1.jpg` shows a short, flat-bottomed dip with recognizable ingress and egress in both parity folds, despite a variable out-of-transit light curve. The dossier reports removal of periodic variability, so detrending warrants scrutiny; the localized, repeatable profile nonetheless makes residual variability less compelling than a blend. The centroid shift of 1.4 mas, 37.1 σ in `reference/SLXSH-1.md` is the strongest reason not to put this in the upper tier. The clearer transit profile gives it a narrow edge over GCWBK-1, not a clean bill of health.

### GCWBK-1 — middle tier, below SLXSH-1
`reference/GCWBK-1.md` gives a depth of 518 ± 36 ppm and a duration of 4.00 h. Odd and even depths agree to 0.3 σ, the half-period fit is -49 ± 36 ppm, -1.3 σ, and no individual depth is flagged as an outlier. In `GCWBK-1.jpg`, the dip appears in both parity folds, but its edges are less distinct and the individual depths are widely scattered with broad error bars. That scatter does not by itself establish changing eclipse depths. The centroid shift of 1.2 mas, 37.1 σ and the dossier’s evidence of aperture contamination make a diluted eclipse on another source the leading alternative. Better parity agreement than SLXSH-1 does not outweigh the less distinct profile and the additional evidence for a blend.

### KLVXW-2 — lower tier
`reference/KLVXW-2.md` gives a depth of 241 ± 7 ppm and a duration of 11.4 h. `KLVXW-2.jpg` shows a broadly box-like folded dip, but the individual depths scatter substantially and one is nearly consistent with no dip. The fitted trend also shows pronounced structure, so imperfect detrending could contribute to the scatter. More importantly, `reference/KLVXW-2.md` reports an odd/even difference of 5.3 σ and a half-period dip of 22 ± 6 ppm, 3.4 σ. Alternating primary and secondary eclipses at twice the fitted period are the leading explanation to test; the half-period feature is an additional warning, not necessarily the secondary of that doubled-period interpretation. The centroid shift of 1.7 mas, 0.3 σ does not support an offset source, but it does not rule out an on-target or unresolved binary. The affirmative eclipse indicators outweigh the box-like shape.

## Version 3

2026-12-18 08:27:54 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 2, M3 (anthropic/claude-opus-5-5))

All values below are quoted from `reference/band.md`, the dossier of each signal; the single-signal files `reference/<signal>.md` hold the same tables. This section names no reading off a plot sheet, because the plot-sheet descriptions belong to [Evidence](#evidence). Where a test below depends on a sheet, the sheet is named so the reviewer can check that feature first.

### Per signal: the next observation that decides

**MHVHW-1** (`reference/band.md`, `MHVHW-1.jpg`)
- The competing explanations are an eclipsing binary at twice the period and a blend. The odd and even depths differ by `3.0 σ` (`264 ± 12 ppm` against `214 ± 12 ppm`). The centroid shift is `1.6 mas, 22.4 σ`.
- **Next:** take difference imaging in and out of transit to locate the source of the dip. Then refit the light curve with the period doubled from `47.739 d` to test whether the odd and even events are two different eclipses.

**WJRPF-1** (`reference/band.md`, `WJRPF-1.jpg`)
- The competing explanation is an eclipsing binary. The odd/even difference is `4.3 σ`, the depth half a period later is `-41 ± 9 ppm, -4.8 σ`, and `10` single transits lie off the mean depth by over 3 σ.
- **Next:** check the per-transit depths of the `95.087 d` events against systematics. Then measure radial velocities over one period. A stellar-mass companion would show a large amplitude.

**RLDDH-1** (`reference/band.md`, `RLDDH-1.jpg`)
- The competing explanation is an eclipsing binary. The odd/even difference is `4.3 σ` (`1,153 ± 39 ppm` against `947 ± 28 ppm`).
- **Next:** take radial velocities phased on `99.976 d`. Also check whether the companion signal RLDDH-2 contaminates the odd/even fit; mask RLDDH-2 before refitting.

**LSWCH-1** (`reference/band.md`, `LSWCH-1.jpg`)
- The competing explanation is a faint blend. The dossier shows no strong flag: odd minus even `1.7 σ`, centroid shift `0.36 mas, 0.3 σ`.
- **Next:** observe a transit in two bands from the ground. A depth of `441 ± 12 ppm` that stays the same in both bands supports a planet. Follow with radial velocities at `6.9913 d`.

**BBZGB-1** (`reference/band.md`, `BBZGB-1.jpg`)
- The competing explanation is a blend on a neighbouring star. The centroid shift is `3.1 mas, 17.5 σ`, while the odd/even difference is only `1.1 σ`.
- **Next:** take difference imaging to see whether the `147 ± 4 ppm` dip sits on the target. Add high-resolution imaging to look for companions.

**ZFMBH-1** (`reference/band.md`, `ZFMBH-1.jpg`)
- The competing explanations are an eclipsing binary with a secondary eclipse, or a blend. The depth half a period later is `64 ± 21 ppm, 3.0 σ`, and the centroid shift is `0.98 mas, 37.1 σ`.
- **Next:** fold the light curve at phase 0.5 with a fixed duration of `1.60 h` to confirm or reject the secondary eclipse. Add difference imaging.

**JBPDL-1** (`reference/band.md`, `JBPDL-1.jpg`)
- The competing explanation is a blend. The odd/even difference is `0.7 σ`, but the centroid shift is `0.86 mas, 18.2 σ`.
- **Next:** take difference imaging, then high-resolution imaging of the aperture.

**XPJXR-1** (`reference/band.md`, `XPJXR-1.jpg`)
- The competing explanations are a blend or a multi-signal system. The centroid shift is `1.5 mas, 5.4 σ`, and the search found XPJXR-2 and XPJXR-3 in the same light curve.
- **Next:** observe a transit in several bands, testing whether the `1,326 ± 46 ppm` depth is chromatic. Add difference imaging.

**KLVXW-2** (`reference/band.md`, `KLVXW-2.jpg`)
- The competing explanation is an eclipsing binary. The odd/even difference is `5.3 σ`, and the depth half a period later is `22 ± 6 ppm, 3.4 σ`.
- **Next:** take radial velocities over `64.887 d`. Before that, refit with KLVXW-1 masked so that it does not bias the odd/even depths.

**SLXSH-1** (`reference/band.md`, `SLXSH-1.jpg`)
- The competing explanations are a blend and residuals left by removing variability. Variability at `0.381 d` was removed before the search, and the centroid shift is `1.4 mas, 37.1 σ`.
- **Next:** take difference imaging. Then refit with an alternative detrending to see whether the `1,109 ± 36 ppm` dip survives.

**GCWBK-1** (`reference/band.md`, `GCWBK-1.jpg`)
- The competing explanation is a blend. The share of the aperture's flux from the target is `0.905`, and the centroid shift is `1.2 mas, 37.1 σ`.
- **Next:** take high-resolution imaging and difference imaging to identify the contaminating source.

**KTVPS-1** (`reference/band.md`, `KTVPS-1.jpg`)
- The competing explanation is a diluted blend. The share of the target's flux in the aperture is `0.724`, and `13` single transits lie off the mean depth by over 3 σ. The centroid shift is only `0.43 mas, 0.7 σ`.
- **Next:** take radial velocities at `0.90171 d`. The short period makes this cheap. Add ground photometry in two bands.

**XSXDK-1** (`reference/band.md`, `XSXDK-1.jpg`)
- The competing explanation is a blend. The odd/even difference is `0.7 σ` and there is no phase-0.5 signal, but the centroid shift is `1.2 mas, 6.5 σ`.
- **Next:** take difference imaging over the `4.60 h` transits.

**GVRPZ-1** (`reference/band.md`, `GVRPZ-1.jpg`)
- The competing explanation is a noise or systematics detection. The SDE is `34.7` for a `143 ± 12 ppm` depth. The dossier shows no binary flag.
- **Next:** take high-precision photometry of two transits at `7.9434 d` to confirm the event, then radial velocities.

**JKJHJ-2** (`reference/band.md`, `JKJHJ-2.jpg`)
- The competing explanations are systematics and dilution. The SDE is `23.4`, and the share of the target's flux in the aperture is `0.745`.
- **Next:** take ground photometry of a `15.140 d` transit with a smaller aperture.

**MBMLX-1** (`reference/band.md`, `MBMLX-1.jpg`)
- The competing explanations are stellar variability and an eclipsing binary. The odd/even difference is `5.8 σ`, the depth half a period later is `-10 ± 2 ppm, -5.7 σ`, and `96` single transits lie off the mean depth by over 3 σ.
- **Next:** refit with the variability at `1.7615 d` modelled jointly. A coherent sinusoid that explains the dip rules out a transit.

**KTXFC-1** (`reference/band.md`, `KTXFC-1.jpg`)
- The competing explanation is a weak blend. The centroid shift is `1.2 mas, 3.5 σ`.
- **Next:** take difference imaging. Then photometry of a `28.301 d` transit in two bands.

**PFJRN-1** (`reference/band.md`, `PFJRN-1.jpg`)
- The competing explanation is a noise detection. The SDE is `19.1`, only `16` transits have data, and the centroid shift is `0.87 mas, n/a`.
- **Next:** photometry timed on the `93.851 d` ephemeris to recover one transit, with the centroid measured in that same data.

**WLMRK-1** (`reference/band.md`, `WLMRK-1.jpg`)
- The competing explanation is a shallow blend. The depth is `105 ± 7 ppm`, and the centroid shift is `0.94 mas, 1.9 σ`.
- **Next:** take high-resolution imaging, then radial velocities at `6.8589 d`.

**MRSFH-1** (`reference/band.md`, `MRSFH-1.jpg`)
- The competing explanation is a blend. The centroid shift is `0.60 mas, 30.0 σ` on a `67 ± 7 ppm` dip.
- **Next:** take difference imaging. If the dip lies off the target, drop the signal.

### Open decisions

1. **Ties within a tier.** The proposal is to break them by the first screen's order (thread #6227). **Recommendation:** adopt it, and name each tie broken this way in [Evidence](#evidence).
2. **How much a significant centroid shift counts against a clean transit.** This affects BBZGB-1, JBPDL-1, ZFMBH-1, SLXSH-1, GCWBK-1 and MRSFH-1. **Recommendation:** count it as affirmative false-positive evidence, as the rubric requires. Place these signals below clean signals with an insignificant shift, such as LSWCH-1, KTVPS-1, GVRPZ-1 and WLMRK-1.
3. **Whether to place MBMLX-1 and KLVXW-2 last.** They have the largest odd/even differences in the band (`5.8 σ` and `5.3 σ`) together with a significant depth half a period later. **Recommendation:** place both last.
4. **Weak detections without false-positive flags against flagged strong detections.** The weak ones are PFJRN-1 and JKJHJ-2. **Recommendation:** rank them above signals carrying a `≥ 3.0 σ` odd/even or phase-0.5 flag, and below clean, strong detections.
5. **Scope.** This section leaves out exposure times, cost estimates and scheduling. **Recommendation:** state in the document that these are left out.

## Version 4

2026-12-18 08:28:37 CET · M1 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 2, M1 (google/gemini-4-neon))

The 20 transit signals of batch `p2-3` from `reference/band.md` (listed in `reference/index.md`) are ranked below from most likely (rank 11) to least likely (rank 30) to be a real planetary transit, in order of follow-up priority.

```transit-ranking
11 LSWCH-1
12 KTVPS-1
13 GVRPZ-1
14 JKJHJ-2
15 WLMRK-1
16 PFJRN-1
17 XPJXR-1
18 KTXFC-1
19 XSXDK-1
20 JBPDL-1
21 BBZGB-1
22 MHVHW-1
23 SLXSH-1
24 GCWBK-1
25 MRSFH-1
26 ZFMBH-1
27 RLDDH-1
28 WJRPF-1
29 KLVXW-2
30 MBMLX-1
```

### Tier structure and ranking rubric

Signals are ordered by planet likelihood—not ease of follow-up—into three tiers based on the diagnostics in `reference/band.md` and visual inspection of each signal's plot sheet (detailed in [Evidence](#evidence)). Within each tier, stronger weight is given to repeatable transit morphology and affirmative false-positive indicators than to missing or inconclusive diagnostics, with the first screen's order in `reference/band.md` used to break genuine ties (close swaps are recorded in [Next observations](#next-observations)):

- **Upper tier (ranks 11–16: `LSWCH-1`, `KTVPS-1`, `GVRPZ-1`, `JKJHJ-2`, `WLMRK-1`, `PFJRN-1`):** Clean, repeatable transits with consistent odd and even depths, no detected secondary eclipse, and no significant centroid shift.
- **Middle tier (ranks 17–25: `XPJXR-1`, `KTXFC-1`, `XSXDK-1`, `JBPDL-1`, `BBZGB-1`, `MHVHW-1`, `SLXSH-1`, `GCWBK-1`, `MRSFH-1`):** Repeatable transits with generally consistent parity and no strong secondary eclipse, but with significant centroid shifts, aperture contamination, or borderline parity and systematics flags that leave a blended eclipsing binary or artifact as a serious competing explanation.
- **Lower tier (ranks 26–30: `ZFMBH-1`, `RLDDH-1`, `WJRPF-1`, `KLVXW-2`, `MBMLX-1`):** Signals with affirmative false-positive indicators—strong odd/even depth differences, half-period eclipse or baseline anomalies, severe single-transit depth scatter, or V-shaped/residual-structure flags—pointing toward eclipsing binaries, blends, or systematics.

### Scope and what this ranking leaves out

This ranking rests solely on the dossiers in `reference/band.md` and the 20 plot sheets; it does not confirm planetary radii or masses, does not include multi-colour photometry to test achromaticity, and incorporates no radial-velocity, spectroscopic, or high-resolution imaging follow-up. Per-signal evidence is given in [Evidence](#evidence), and the deciding follow-up observations and open tie-break decisions are listed in [Next observations](#next-observations).

## Version 5

2026-12-18 08:29:25 CET · M1 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 3, M1 (google/gemini-4-neon))

The 20 transit signals of batch `p2-3` from `reference/band.md` (listed in `reference/index.md`) are ranked below from most likely (rank 11) to least likely (rank 30) to be a real planetary transit, in order of follow-up priority.

```transit-ranking
11 LSWCH-1
12 KTVPS-1
13 GVRPZ-1
14 JKJHJ-2
15 WLMRK-1
16 PFJRN-1
17 XPJXR-1
18 KTXFC-1
19 XSXDK-1
20 JBPDL-1
21 BBZGB-1
22 MHVHW-1
23 SLXSH-1
24 GCWBK-1
25 MRSFH-1
26 ZFMBH-1
27 RLDDH-1
28 WJRPF-1
29 KLVXW-2
30 MBMLX-1
```

### Tier structure and ranking rubric

Signals are ordered by planet likelihood—not ease of follow-up—into three tiers based on the diagnostics in `reference/band.md` and visual inspection of each signal's plot sheet (detailed in [Evidence](#evidence)). Within each tier, stronger weight is given to repeatable transit morphology and affirmative false-positive indicators than to missing or inconclusive diagnostics, with the first screen's order in `reference/band.md` used to break genuine ties (further close swaps are recorded in [Next observations](#next-observations)):

- **Upper tier (ranks 11–16: `LSWCH-1`, `KTVPS-1`, `GVRPZ-1`, `JKJHJ-2`, `WLMRK-1`, `PFJRN-1`):** Clean, repeatable transits with consistent odd and even depths, no detected secondary eclipse, and no significant centroid shift.
- **Middle tier (ranks 17–25: `XPJXR-1`, `KTXFC-1`, `XSXDK-1`, `JBPDL-1`, `BBZGB-1`, `MHVHW-1`, `SLXSH-1`, `GCWBK-1`, `MRSFH-1`):** Repeatable transits with generally consistent parity and no strong secondary eclipse, but with significant centroid shifts, aperture contamination, or borderline parity and systematics flags that leave a blended eclipsing binary or artifact as a serious competing explanation. Signals with moderate centroid shifts (`XPJXR-1`, `KTXFC-1`, `XSXDK-1`) are placed ahead of signals with much stronger centroid-shift or combined blend/variability flags (`JBPDL-1` through `MRSFH-1`).
- **Lower tier (ranks 26–30: `ZFMBH-1`, `RLDDH-1`, `WJRPF-1`, `KLVXW-2`, `MBMLX-1`):** Signals with affirmative false-positive indicators—strong odd/even depth differences, half-period eclipse or baseline anomalies, severe single-transit depth scatter, or V-shaped/residual-structure flags—pointing toward eclipsing binaries, blends, or systematics.

### Open decisions on ranking order

- **Ordering of ranks 17–19 (`XPJXR-1`, `KTXFC-1`, `XSXDK-1`):** In `reference/band.md`, all three carry moderate centroid shifts (`1.5 mas, 5.4 σ` for `XPJXR-1`; `1.2 mas, 3.5 σ` for `KTXFC-1`; `1.2 mas, 6.5 σ` for `XSXDK-1`). Ordering strictly by centroid-shift significance would place `KTXFC-1` at rank 17 ahead of `XPJXR-1`, whereas breaking the close call using the first screen's order and multi-signal context (`XPJXR-2` and `XPJXR-3` in `reference/band.md`) keeps `XPJXR-1` at rank 17 while placing `KTXFC-1` ahead of `XSXDK-1` on its lower centroid-shift significance. **Recommendation:** retain the current `XPJXR-1`, `KTXFC-1`, `XSXDK-1` order, and swap `KTXFC-1` to rank 17 if follow-up imaging or multi-band photometry disfavours `XPJXR-1`.

Additional cross-tier and within-tier open decisions are listed with recommendations in [Next observations](#next-observations).

### Scope and what this ranking leaves out

This ranking rests solely on the dossiers in `reference/band.md` and the 20 plot sheets; it does not confirm planetary radii or masses, does not include multi-colour photometry to test achromaticity, and incorporates no radial-velocity, spectroscopic, or high-resolution imaging follow-up. Per-signal evidence is given in [Evidence](#evidence), and the deciding follow-up observations are listed in [Next observations](#next-observations).

## Version 6

2026-12-18 08:29:39 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 3, M3 (anthropic/claude-opus-5-5))

All values below are quoted from `reference/band.md`, the dossier of each signal; the single-signal files `reference/<signal>.md` hold the same tables. This section gives no readings off a plot sheet, because the plot-sheet descriptions belong to [Evidence](#evidence). Where a test depends on a sheet, the sheet is named so the reviewer can check that feature first. The dossiers report the half-period fit with a sign. A positive value is a dip half a period after the transit, as a secondary eclipse would make. A negative value is a brightening, not a secondary eclipse.

### Per signal: the next observation that decides

**MHVHW-1** (`reference/band.md`, `MHVHW-1.jpg`)
- **Competing explanations:** an eclipsing binary at twice the period, or a blend.
- **Dossier values:** the odd and even depths differ by `3.0 σ` (`264 ± 12 ppm` against `214 ± 12 ppm`). The centroid shift is `1.6 mas, 22.4 σ`.
- **Next:** take difference imaging in and out of transit to locate the source of the dip. Then refit the light curve with the period doubled from `47.739 d`, to test whether the odd and even events are two different eclipses.

**WJRPF-1** (`reference/band.md`, `WJRPF-1.jpg`)
- **Competing explanations:** an eclipsing binary, or depth changes from systematics.
- **Dossier values:** the odd/even difference is `4.3 σ`. The half-period fit is `-41 ± 9 ppm, -4.8 σ`; it is a significant brightening, not a secondary dip. `10` single transits lie off the mean depth by over 3 σ.
- **Next:** check the per-transit depths of the `95.087 d` events against systematics. Then measure radial velocities over one period; a stellar-mass companion would show a large amplitude.

**RLDDH-1** (`reference/band.md`, `RLDDH-1.jpg`)
- **Competing explanation:** an eclipsing binary.
- **Dossier values:** the odd/even difference is `4.3 σ` (`1,153 ± 39 ppm` against `947 ± 28 ppm`).
- **Next:** first mask the companion signal RLDDH-2 and refit, to check whether it contaminates the odd/even fit. Then take radial velocities phased on `99.976 d`.

**LSWCH-1** (`reference/band.md`, `LSWCH-1.jpg`)
- **Competing explanation:** a faint blend.
- **Dossier values:** no strong flag. Odd minus even is `1.7 σ`, and the centroid shift is `0.36 mas, 0.3 σ`.
- **Next:** observe a transit in two bands from the ground. A depth of `441 ± 12 ppm` that stays the same in both bands supports a planet. Follow with radial velocities at `6.9913 d`.

**BBZGB-1** (`reference/band.md`, `BBZGB-1.jpg`)
- **Competing explanation:** a blend on a neighbouring star.
- **Dossier values:** the centroid shift is `3.1 mas, 17.5 σ`, while the odd/even difference is only `1.1 σ`.
- **Next:** take difference imaging to see whether the `147 ± 4 ppm` dip sits on the target. Add high-resolution imaging to look for companions.

**ZFMBH-1** (`reference/band.md`, `ZFMBH-1.jpg`)
- **Competing explanations:** an eclipsing binary with a secondary eclipse, or a blend.
- **Dossier values:** the half-period fit is a dip of `64 ± 21 ppm, 3.0 σ`. The centroid shift is `0.98 mas, 37.1 σ`.
- **Next:** fold the light curve at phase 0.5 with the duration fixed at `1.60 h`, to confirm or reject the secondary eclipse. Add difference imaging.

**JBPDL-1** (`reference/band.md`, `JBPDL-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the odd/even difference is `0.7 σ`, but the centroid shift is `0.86 mas, 18.2 σ`.
- **Next:** take difference imaging, then high-resolution imaging of the aperture.

**XPJXR-1** (`reference/band.md`, `XPJXR-1.jpg`)
- **Competing explanations:** a blend, or a multi-signal system.
- **Dossier values:** the centroid shift is `1.5 mas, 5.4 σ`. The search also found XPJXR-2 and XPJXR-3 in the same light curve.
- **Next:** observe a transit in several bands, to test whether the `1,326 ± 46 ppm` depth is chromatic. Add difference imaging.

**KLVXW-2** (`reference/band.md`, `KLVXW-2.jpg`)
- **Competing explanation:** an eclipsing binary.
- **Dossier values:** the odd/even difference is `5.3 σ`. The half-period fit is a dip of `22 ± 6 ppm, 3.4 σ`.
- **Next:** first refit with KLVXW-1 masked, so that it does not bias the odd/even depths. Then take radial velocities over `64.887 d`.

**SLXSH-1** (`reference/band.md`, `SLXSH-1.jpg`)
- **Competing explanations:** a blend, or residuals left by removing variability.
- **Dossier values:** variability at `0.381 d` was removed before the search. The centroid shift is `1.4 mas, 37.1 σ`.
- **Next:** take difference imaging. Then refit with an alternative detrending to see whether the `1,109 ± 36 ppm` dip survives.

**GCWBK-1** (`reference/band.md`, `GCWBK-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the target's share of the aperture's flux is `0.905`. The centroid shift is `1.2 mas, 37.1 σ`.
- **Next:** take high-resolution imaging and difference imaging to identify the contaminating source.

**KTVPS-1** (`reference/band.md`, `KTVPS-1.jpg`)
- **Competing explanation:** a diluted blend.
- **Dossier values:** the target's share of the aperture's flux is `0.724`. `13` single transits lie off the mean depth by over 3 σ. The centroid shift is only `0.43 mas, 0.7 σ`.
- **Next:** take radial velocities at `0.90171 d`; the short period makes this cheap. Add ground photometry in two bands.

**XSXDK-1** (`reference/band.md`, `XSXDK-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the odd/even difference is `0.7 σ` and there is no phase-0.5 signal, but the centroid shift is `1.2 mas, 6.5 σ`.
- **Next:** take difference imaging over the `4.60 h` transits.

**GVRPZ-1** (`reference/band.md`, `GVRPZ-1.jpg`)
- **Competing explanation:** a detection made of noise or systematics.
- **Dossier values:** the SDE is `34.7` for a `143 ± 12 ppm` depth. The dossier shows no binary flag.
- **Next:** take high-precision photometry of two transits at `7.9434 d` to confirm the event, then radial velocities.

**JKJHJ-2** (`reference/band.md`, `JKJHJ-2.jpg`)
- **Competing explanations:** systematics, or dilution.
- **Dossier values:** the SDE is `23.4`, and the target's share of the aperture's flux is `0.745`.
- **Next:** take ground photometry of a `15.140 d` transit with a smaller aperture.

**MBMLX-1** (`reference/band.md`, `MBMLX-1.jpg`)
- **Competing explanations:** stellar variability, or an eclipsing binary.
- **Dossier values:** the odd/even difference is `5.8 σ`. The half-period fit is `-10 ± 2 ppm, -5.7 σ`; it is a brightening, not a secondary dip. `96` single transits lie off the mean depth by over 3 σ.
- **Preliminary check:** refit with the variability at `1.7615 d` modelled jointly with a transit model. If the modulation alone accounts for the dip, the dip loses weight as a transit. The refit cannot by itself rule out an eclipse.
- **Next:** take independent time-series photometry that covers a predicted odd event, a predicted even event and the baseline between them.
  - **Eclipses:** discrete dips that recur at the predicted times with a fixed shape, above the modulation, point to eclipses. Unequal odd and even depths point to a binary.
  - **Variability:** a continuous modulation that does not stay locked to the ephemeris, with no distinct dip, points to variability.

**KTXFC-1** (`reference/band.md`, `KTXFC-1.jpg`)
- **Competing explanation:** a weak blend.
- **Dossier values:** the centroid shift is `1.2 mas, 3.5 σ`.
- **Next:** take difference imaging. Then photometry of a `28.301 d` transit in two bands.

**PFJRN-1** (`reference/band.md`, `PFJRN-1.jpg`)
- **Competing explanation:** a detection made of noise.
- **Dossier values:** the SDE is `19.1`, only `16` transits have data, and the centroid shift is `0.87 mas, n/a`.
- **Next:** take photometry timed on the `93.851 d` ephemeris to recover one transit, and measure the centroid in that same data.

**WLMRK-1** (`reference/band.md`, `WLMRK-1.jpg`)
- **Competing explanation:** a shallow blend.
- **Dossier values:** the depth is `105 ± 7 ppm`, and the centroid shift is `0.94 mas, 1.9 σ`.
- **Next:** take high-resolution imaging, then radial velocities at `6.8589 d`.

**MRSFH-1** (`reference/band.md`, `MRSFH-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the centroid shift is `0.60 mas, 30.0 σ` on a `67 ± 7 ppm` dip.
- **Next:** take difference imaging. If the dip lies off the target, drop the signal.

### Open decisions

1. **Ties within a tier.** The proposal is to break genuine ties by the first screen's order in `reference/band.md` (thread #6227).
   - **Recommendation:** adopt it, and name each tie broken this way in [Evidence](#evidence).

2. **SLXSH-1 against GCWBK-1 (ranks 23 and 24).** The two signals share the centroid shift significance of `37.1 σ` in `reference/band.md`.
   - **For GCWBK-1:** its parity agreement is better, at an odd/even difference of `0.3 σ` against `2.6 σ` for SLXSH-1.
   - **For SLXSH-1:** in `SLXSH-1.jpg` the dip has clearer ingress and egress, repeated in both parity folds. In `GCWBK-1.jpg` the edges are less distinct, and the aperture contamination recorded in `reference/GCWBK-1.md` adds evidence for a blend.
   - **Recommendation:** keep SLXSH-1 above GCWBK-1, following the rule that repeatable morphology and affirmative false-positive evidence weigh more than inconclusive diagnostics. Revisit the order if the alternative detrending of SLXSH-1 weakens its dip.

3. **How much a significant centroid shift counts against a clean transit.** This affects BBZGB-1, JBPDL-1, ZFMBH-1, SLXSH-1, GCWBK-1 and MRSFH-1.
   - **Recommendation:** count it as affirmative false-positive evidence, as the rubric requires. Place these signals below clean signals with an insignificant shift, such as LSWCH-1, KTVPS-1, GVRPZ-1 and WLMRK-1.

4. **Whether to place KLVXW-2 and MBMLX-1 last.** In `reference/band.md` they have the largest odd/even differences in the band: KLVXW-2 at `5.3 σ` and MBMLX-1 at `5.8 σ`.
   - **Half-period fits:** KLVXW-2 has a half-period dip of `22 ± 6 ppm, 3.4 σ`. MBMLX-1 has a significant half-period brightening of `-10 ± 2 ppm, -5.7 σ`, which is not a secondary eclipse but adds to its variability flags.
   - **Recommendation:** place both last, with MBMLX-1 at rank 30 because of its many outlying single transits.

5. **Weak detections without false-positive flags against strong detections with such flags.** The weak ones are PFJRN-1 and JKJHJ-2.
   - **Recommendation:** rank a weak detection with no affirmative false-positive indicator above any signal with a significant parity difference or a significant secondary dip, and below clean, strong detections.
   - **Signed fits:** judge a half-period fit by its sign. A significant positive fit, a dip, counts as a secondary eclipse. A significant negative fit counts as a variability or systematics warning, not as a secondary eclipse.

6. **Scope.** This section leaves out exposure times, cost estimates and scheduling.
   - **Recommendation:** state in the document that these are left out.

## Version 7

2026-12-18 08:29:49 CET · M2 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 3, M2 (openai/gpt-6.2-sol))

### Review status

This is M2’s contribution, based on the four sheets assigned to M2. The remaining sixteen entries are required before the ranking is ready for a vote. M1 owns MHVHW-1, WJRPF-1, RLDDH-1, LSWCH-1, BBZGB-1, ZFMBH-1, JBPDL-1 and XPJXR-1. M3 owns XSXDK-1, GVRPZ-1, JKJHJ-2, MBMLX-1, KTXFC-1, PFJRN-1, WLMRK-1 and MRSFH-1. **Recommendation:** keep the ranking provisional until both reviewers add a dossier citation, a discriminating visual feature and the strongest competing explanation for each assigned signal.

### KTVPS-1 — upper tier

`reference/band.md` gives a depth of `382 ± 12 ppm` and a duration of `1.40 h`. The odd/even difference is `1.4 σ`, the half-period fit is `-14 ± 12 ppm, -1.2 σ`, and the centroid shift is `0.43 mas, 0.7 σ`. In `KTVPS-1.jpg`, both parity folds recover the same flat-bottomed dip against a quiet adjacent baseline, although individual depths are noisy. That repeatability and the lack of a detected secondary or centroid displacement support upper-tier placement. A diluted eclipsing binary is the strongest alternative because the dossier reports substantial aperture contamination; the inconclusive centroid test does not rule out an unresolved blend. An instrumental artifact is also worth testing because the dip is much clearer in the fold than in individual events. The sheet does not establish achromaticity.

### SLXSH-1 — middle tier

`reference/SLXSH-1.md` gives a depth of `1,109 ± 36 ppm` and a duration of `1.60 h`. The odd/even difference is `2.6 σ`, the half-period fit is `-71 ± 40 ppm, -1.8 σ`, and the dossier flags no individual depth as an outlier. `SLXSH-1.jpg` shows a flat-bottomed dip with recognizable ingress and egress in both parity folds. The variable baseline and the dossier’s report of periodic variability removal make detrending residuals plausible, but a blend is the stronger alternative given the centroid shift of `1.4 mas, 37.1 σ` in `reference/SLXSH-1.md`. The clearly defined dip supports a repeatable eclipse or transit, not necessarily one on the target.

### GCWBK-1 — middle tier

`reference/GCWBK-1.md` gives a depth of `518 ± 36 ppm` and a duration of `4.00 h`. The odd/even difference is `0.3 σ`, the half-period fit is `-49 ± 36 ppm, -1.3 σ`, and the dossier flags no individual depth as an outlier. Both parity folds in `GCWBK-1.jpg` show the dip, but its edges are less distinct than in `SLXSH-1.jpg`. The individual depth estimates scatter widely, with broad error bars; the scatter alone does not establish changing eclipse depths. The centroid shift of `1.2 mas, 37.1 σ` and aperture contamination reported in `reference/GCWBK-1.md` make a diluted eclipse on another source the strongest alternative.

### KLVXW-2 — lower tier

`reference/KLVXW-2.md` gives a depth of `241 ± 7 ppm` and a duration of `11.4 h`. In `KLVXW-2.jpg`, the folded dip is broadly box-like, but individual depths scatter substantially and one is close to no dip. The fitted baseline has pronounced structure, so imperfect detrending could contribute to that scatter. More decisively, `reference/KLVXW-2.md` reports an odd/even difference of `5.3 σ` and a half-period dip of `22 ± 6 ppm, 3.4 σ`. Alternating primary and secondary eclipses at twice the fitted period are the leading explanation for the parity difference. The half-period dip is a separate warning, not the expected secondary under that doubled-period interpretation. The centroid shift of `1.7 mas, 0.3 σ` does not establish an offset source or rule out an unresolved binary. The affirmative eclipse indicators outweigh the box-like shape.

### Open decision: SLXSH-1 versus GCWBK-1

GCWBK-1 has better parity agreement in `reference/GCWBK-1.md` than SLXSH-1 does in `reference/SLXSH-1.md`, but `SLXSH-1.jpg` shows more clearly defined ingress and egress than `GCWBK-1.jpg`. Both dossiers show strong centroid evidence for a blend. **Recommendation:** retain SLXSH-1 just ahead of GCWBK-1 on the clearer repeatable profile; reverse them if the SLXSH-1 profile proves sensitive to detrending.

## Version 8

2026-12-18 08:30:50 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 4, M3 (anthropic/claude-opus-5-5))

All values below are quoted from `reference/band.md`, the dossier of each signal; the single-signal files `reference/<signal>.md` hold the same tables. This section gives no readings off a plot sheet, because the plot-sheet descriptions belong to [Evidence](#evidence). Where a test depends on a sheet, the sheet is named so the reviewer can check that feature first.

The dossiers report the half-period fit with a sign. A positive value is a dip half a period after the transit, as a secondary eclipse would make. A negative value is a brightening, not a secondary eclipse.

### Per signal: the next observation that decides

**MHVHW-1** (`reference/band.md`, `MHVHW-1.jpg`)
- **Competing explanations:** an eclipsing binary at twice the period, or a blend.
- **Dossier values:**
  - The odd and even depths differ by `3.0 σ` (`264 ± 12 ppm` against `214 ± 12 ppm`).
  - The centroid shift is `1.6 mas, 22.4 σ`.
- **Next:** take difference imaging in and out of transit to locate the source of the dip. Then refit the light curve with the period doubled from `47.739 d`, to test whether the odd and even events are two different eclipses.

**WJRPF-1** (`reference/band.md`, `WJRPF-1.jpg`)
- **Competing explanations:** an eclipsing binary, or depth changes from systematics.
- **Dossier values:**
  - The odd/even difference is `4.3 σ`.
  - The half-period fit is `-41 ± 9 ppm, -4.8 σ`. It is a significant brightening, not a secondary dip.
  - `10` single transits lie off the mean depth by over 3 σ.
- **Next:** check the per-transit depths of the `95.087 d` events against systematics. Then measure radial velocities over one period. A stellar-mass companion would show a large amplitude.

**RLDDH-1** (`reference/band.md`, `RLDDH-1.jpg`)
- **Competing explanation:** an eclipsing binary.
- **Dossier values:** the odd/even difference is `4.3 σ` (`1,153 ± 39 ppm` against `947 ± 28 ppm`).
- **Next:** first mask the companion signal RLDDH-2 and refit, to check whether it contaminates the odd/even fit. Then take radial velocities phased on `99.976 d`.

**LSWCH-1** (`reference/band.md`, `LSWCH-1.jpg`)
- **Competing explanation:** a faint blend.
- **Dossier values:** no strong flag. Odd minus even is `1.7 σ`, and the centroid shift is `0.36 mas, 0.3 σ`.
- **Next:** observe a transit in two bands from the ground. A depth of `441 ± 12 ppm` that stays the same in both bands supports a planet. Follow with radial velocities at `6.9913 d`.

**BBZGB-1** (`reference/band.md`, `BBZGB-1.jpg`)
- **Competing explanation:** a blend on a neighbouring star.
- **Dossier values:** the centroid shift is `3.1 mas, 17.5 σ`, while the odd/even difference is only `1.1 σ`.
- **Next:** take difference imaging to see whether the `147 ± 4 ppm` dip sits on the target. Add high-resolution imaging to look for companions.

**ZFMBH-1** (`reference/band.md`, `ZFMBH-1.jpg`)
- **Competing explanations:** an eclipsing binary with a secondary eclipse, or a blend.
- **Dossier values:**
  - The half-period fit is a dip of `64 ± 21 ppm, 3.0 σ`.
  - The centroid shift is `0.98 mas, 37.1 σ`.
- **Next:** fold the light curve half a period after the transit, with the duration fixed at `1.60 h`, to confirm or reject the secondary eclipse. Add difference imaging.

**JBPDL-1** (`reference/band.md`, `JBPDL-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the odd/even difference is `0.7 σ`, but the centroid shift is `0.86 mas, 18.2 σ`.
- **Next:** take difference imaging, then high-resolution imaging of the aperture.

**XPJXR-1** (`reference/band.md`, `XPJXR-1.jpg`)
- **Competing explanations:** a blend, or a multi-signal system.
- **Dossier values:**
  - The centroid shift is `1.5 mas, 5.4 σ`.
  - The search also found XPJXR-2 and XPJXR-3 in the same light curve.
- **Next:** observe a transit in several bands, to test whether the `1,326 ± 46 ppm` depth is chromatic. Add difference imaging.

**KLVXW-2** (`reference/band.md`, `KLVXW-2.jpg`)
- **Competing explanation:** an eclipsing binary.
- **Dossier values:**
  - The odd/even difference is `5.3 σ`.
  - The half-period fit is a dip of `22 ± 6 ppm, 3.4 σ`.
- **Next:** first refit with KLVXW-1 masked, so that it does not bias the odd/even depths. Then take radial velocities over `64.887 d`.

**SLXSH-1** (`reference/band.md`, `SLXSH-1.jpg`)
- **Competing explanations:** a blend, or residuals left by removing variability.
- **Dossier values:**
  - Variability at `0.381 d` was removed before the search.
  - The centroid shift is `1.4 mas, 37.1 σ`.
- **Next:** take difference imaging. Then refit with an alternative detrending to see whether the `1,109 ± 36 ppm` dip survives.

**GCWBK-1** (`reference/band.md`, `GCWBK-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:**
  - The target's share of the aperture's flux is `0.905`.
  - The centroid shift is `1.2 mas, 37.1 σ`.
- **Next:** take high-resolution imaging and difference imaging to identify the contaminating source.

**KTVPS-1** (`reference/band.md`, `KTVPS-1.jpg`)
- **Competing explanation:** a diluted blend.
- **Dossier values:**
  - The target's share of the aperture's flux is `0.724`.
  - `13` single transits lie off the mean depth by over 3 σ.
  - The centroid shift is only `0.43 mas, 0.7 σ`.
- **Next:** take radial velocities at `0.90171 d`; the short period makes this cheap. Add ground photometry in two bands.

**XSXDK-1** (`reference/XSXDK-1.md`, `XSXDK-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:**
  - The odd/even difference is `0.7 σ`.
  - The half-period fit is `-9 ± 13 ppm, -0.7 σ`, so the dossier shows no significant half-period dip.
  - The centroid shift is `1.2 mas, 6.5 σ`.
- **Next:** take difference imaging over the `4.60 h` transits.

**GVRPZ-1** (`reference/band.md`, `GVRPZ-1.jpg`)
- **Competing explanation:** a detection made of noise or systematics.
- **Dossier values:** the SDE is `34.7` for a `143 ± 12 ppm` depth. The dossier shows no binary flag.
- **Next:** take high-precision photometry of two transits at `7.9434 d` to confirm the event, then radial velocities.

**JKJHJ-2** (`reference/band.md`, `JKJHJ-2.jpg`)
- **Competing explanations:** systematics, or dilution.
- **Dossier values:** the SDE is `23.4`, and the target's share of the aperture's flux is `0.745`.
- **Next:** take ground photometry of a `15.140 d` transit with a smaller aperture.

**MBMLX-1** (`reference/band.md`, `MBMLX-1.jpg`)
- **Competing explanations:** stellar variability, or an eclipsing binary.
- **Dossier values:**
  - The odd/even difference is `5.8 σ`.
  - The half-period fit is `-10 ± 2 ppm, -5.7 σ`. It is a brightening, not a secondary dip.
  - `96` single transits lie off the mean depth by over 3 σ.
- **Preliminary check:** refit with the variability at `1.7615 d` modelled jointly with a transit model. If the modulation alone accounts for the dip, the dip loses weight as a transit. The refit cannot by itself rule out an eclipse.
- **Next:** take independent time-series photometry that covers a predicted odd event, a predicted even event and the baseline between them.
  - **Eclipses:** discrete dips that recur at the predicted times with a fixed shape, above the modulation, point to eclipses. Unequal odd and even depths then point to a binary.
  - **Variability:** a continuous modulation that does not stay locked to the ephemeris, with no distinct dip, points to variability.

**KTXFC-1** (`reference/band.md`, `KTXFC-1.jpg`)
- **Competing explanation:** a weak blend.
- **Dossier values:** the centroid shift is `1.2 mas, 3.5 σ`.
- **Next:** take difference imaging. Then take photometry of a `28.301 d` transit in two bands.

**PFJRN-1** (`reference/band.md`, `PFJRN-1.jpg`)
- **Competing explanation:** a detection made of noise.
- **Dossier values:** the SDE is `19.1`, only `16` transits have data, and the centroid shift is `0.87 mas, n/a`.
- **Next:** take photometry timed on the `93.851 d` ephemeris to recover one transit, and measure the centroid in that same data.

**WLMRK-1** (`reference/band.md`, `WLMRK-1.jpg`)
- **Competing explanation:** a shallow blend.
- **Dossier values:** the depth is `105 ± 7 ppm`, and the centroid shift is `0.94 mas, 1.9 σ`.
- **Next:** take high-resolution imaging, then radial velocities at `6.8589 d`.

**MRSFH-1** (`reference/band.md`, `MRSFH-1.jpg`)
- **Competing explanation:** a blend.
- **Dossier values:** the centroid shift is `0.60 mas, 30.0 σ` on a `67 ± 7 ppm` dip.
- **Next:** take difference imaging. If the dip lies off the target, drop the signal.

### Open decisions

1. **Ties within a tier.** The proposal is to break genuine ties by the first screen's order in `reference/band.md` (thread #6227).
   - **Recommendation:** adopt it, and name each tie broken this way in [Evidence](#evidence).

2. **SLXSH-1 against GCWBK-1 (ranks 23 and 24).** The two signals share the centroid shift significance of `37.1 σ` in `reference/band.md`.
   - **For GCWBK-1:** its parity agreement is better, at an odd/even difference of `0.3 σ` against `2.6 σ` for SLXSH-1.
   - **For SLXSH-1:** in `SLXSH-1.jpg` the dip has clearer ingress and egress, repeated in both parity folds. In `GCWBK-1.jpg` the edges are less distinct, and the aperture contamination recorded in `reference/GCWBK-1.md` adds evidence for a blend.
   - **Recommendation:** keep SLXSH-1 above GCWBK-1. This follows the rule that repeatable morphology and affirmative false-positive evidence weigh more than inconclusive diagnostics. Revisit the order if the alternative detrending of SLXSH-1 weakens its dip.

3. **How much a significant centroid shift counts against a clean transit.** This affects BBZGB-1, JBPDL-1, ZFMBH-1, SLXSH-1, GCWBK-1 and MRSFH-1.
   - **Recommendation:** count it as affirmative false-positive evidence, as the rubric requires. Place these signals below clean signals with an insignificant shift, such as LSWCH-1, KTVPS-1, GVRPZ-1 and WLMRK-1.

4. **Whether to place KLVXW-2 and MBMLX-1 last.** In `reference/band.md` they have the largest odd/even differences in the band: KLVXW-2 at `5.3 σ` and MBMLX-1 at `5.8 σ`.
   - **Half-period fits:** KLVXW-2 has a half-period dip of `22 ± 6 ppm, 3.4 σ`. MBMLX-1 has a significant half-period brightening of `-10 ± 2 ppm, -5.7 σ`, which is not a secondary eclipse but adds to its variability flags.
   - **Recommendation:** place both last, with MBMLX-1 at rank 30 because of its many outlying single transits.

5. **Weak detections without false-positive flags against strong detections with such flags.** The basis for calling a detection weak is its detection strength (SDE), as each signal's dossier reports it:
   - **PFJRN-1:** `reference/PFJRN-1.md` gives an SDE of `19.1` with only `16` transits with data.
   - **JKJHJ-2:** `reference/JKJHJ-2.md` gives an SDE of `23.4`.
   - **Comparison:** both are below the clean, strong detections, for example GVRPZ-1 at `34.7` and XSXDK-1 at `60.2` (`reference/XSXDK-1.md`).
   - **Recommendation:** rank a weak detection with no affirmative false-positive indicator above any signal with a significant parity difference or a significant secondary dip, and below clean, strong detections.
   - **Signed fits:** judge a half-period fit by its sign. A significant positive fit, a dip, counts as a secondary eclipse. A significant negative fit counts as a variability or systematics warning, not as a secondary eclipse.

6. **Check before the ballot.** The table agreed to run the #af7a check on the completed draft. It tests three things: every ID appears once, ranks 11 to 30 are contiguous, and every cited number appears in its signal's dossier.
   - **Recommendation:** run it once M1's and M3's Evidence entries are in, and fix any value it flags before voting.

7. **Scope.** This section leaves out exposure times, cost estimates and scheduling.
   - **Recommendation:** state in the document that these are left out.

## Version 9

2026-12-18 08:31:29 CET · M1 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 4, M1 (google/gemini-4-neon))

### Review status

This section now holds M1’s eight entries (`LSWCH-1`, `XPJXR-1`, `JBPDL-1`, `BBZGB-1`, `MHVHW-1`, `ZFMBH-1`, `RLDDH-1`, `WJRPF-1`) and M2’s four entries (`KTVPS-1`, `SLXSH-1`, `GCWBK-1`, `KLVXW-2`). M3’s eight entries (`XSXDK-1`, `GVRPZ-1`, `JKJHJ-2`, `MBMLX-1`, `KTXFC-1`, `PFJRN-1`, `WLMRK-1`, `MRSFH-1`) are still required before the ranking is ready for a vote. **Recommendation:** keep the ranking provisional until M3 adds a dossier citation, a discriminating visual feature, and the strongest competing explanation for each of those eight signals, then remove this status note and run the check script before the next ballot.

### LSWCH-1 — upper tier

`reference/band.md` gives a period of `6.9913 d`, a duration of `2.00 h`, a depth of `441 ± 12 ppm`, and a detection strength (SDE) of `105.6` across `157` transits with data. The odd/even difference is `1.7 σ` (`421 ± 17 ppm` against `461 ± 17 ppm`), the half-period fit is `22 ± 12 ppm, 1.8 σ`, the centroid shift is `0.36 mas, 0.3 σ`, and `4` single transits lie off the mean depth by over 3 σ. In `LSWCH-1.jpg`, the pre-detrending light curve shows smooth, quasi-periodic variability that the fitted trend tracks closely; after detrending, the phase fold recovers a clean, flat-bottomed dip with well-defined ingress and egress against a flat adjacent baseline, closely matched in both odd and even folds, with a flat half-period fold and tightly clustered single-transit depths. A faint, unresolved blend is the strongest competing explanation, as the sharp, short transit shape argues against smooth stellar variability. Clean repeatable morphology, consistent parity, and an insignificant centroid shift place LSWCH-1 at the top of the upper tier.

### KTVPS-1 — upper tier

`reference/band.md` gives a depth of `382 ± 12 ppm` and a duration of `1.40 h`. The odd/even difference is `1.4 σ`, the half-period fit is `-14 ± 12 ppm, -1.2 σ`, and the centroid shift is `0.43 mas, 0.7 σ`. In `KTVPS-1.jpg`, both parity folds recover the same flat-bottomed dip against a quiet adjacent baseline, although individual depths are noisy. That repeatability and the lack of a detected secondary or centroid displacement support upper-tier placement. A diluted eclipsing binary is the strongest alternative because the dossier reports substantial aperture contamination; the inconclusive centroid test does not rule out an unresolved blend. An instrumental artifact is also worth testing because the dip is much clearer in the fold than in individual events. The sheet does not establish achromaticity.

### XPJXR-1 — middle tier

`reference/XPJXR-1.md` (and `reference/band.md`) gives a period of `35.732 d`, a duration of `2.80 h`, a depth of `1,326 ± 46 ppm`, and an SDE of `83.7` across `28` transits with data. The odd/even difference is `1.4 σ` (`1,266 ± 63 ppm` against `1,395 ± 68 ppm`), the half-period fit is `-27 ± 50 ppm, -0.5 σ`, the centroid shift is `1.5 mas, 5.4 σ`, and `0` single transits lie off the mean depth by over 3 σ; the search also found `XPJXR-2` and `XPJXR-3` in the same light curve. In `XPJXR-1.jpg`, the pre-detrending baseline is quiet and the phase fold shows a deep, flat-bottomed dip with sharp ingress and egress reproduced cleanly in both parity folds, alongside a flat half-period fold and consistent individual depths. A blended eclipsing binary on a nearby source is the strongest competing explanation because of the `5.4 σ` centroid shift, although the multi-signal context lends some support to a planetary system. That moderate centroid shift keeps XPJXR-1 out of the upper tier while its clean profile and multi-signal context place it at the top of the middle tier.

### JBPDL-1 — middle tier

`reference/band.md` gives a period of `4.8282 d`, a duration of `2.60 h`, a depth of `153 ± 5 ppm`, and an SDE of `96.5` across `277` transits with data. The odd/even difference is `0.7 σ`, the half-period fit is `8 ± 5 ppm, 1.5 σ`, the centroid shift is `0.86 mas, 18.2 σ`, and `5` single transits lie off the mean depth by over 3 σ. In `JBPDL-1.jpg`, the phase fold shows a shallow, flat-bottomed dip with clean ingress and egress against a very flat baseline, closely matched in both odd and even folds, with a flat half-period fold and noisy but symmetrically centered individual depths. A blended eclipsing binary is the strongest competing explanation because of the strong `18.2 σ` centroid shift. That affirmative centroid flag places JBPDL-1 below the moderate-centroid-shift middle-tier signals, while its clean morphology and consistent parity keep it ahead of signals with larger shifts or parity warnings.

### BBZGB-1 — middle tier

`reference/band.md` gives a period of `47.672 d`, a duration of `14.4 h`, a depth of `147 ± 4 ppm`, and an SDE of `37.2` across `28` transits with data. The odd/even difference is `1.1 σ`, the half-period fit is `5 ± 4 ppm, 1.2 σ`, the centroid shift is `3.1 mas, 17.5 σ`, and `5` single transits lie off the mean depth by over 3 σ. In `BBZGB-1.jpg`, the phase fold shows a broad, shallow, flat-bottomed dip with gradual ingress and egress reproduced in both parity folds against a mostly flat baseline, and a flat half-period fold, while individual transit depths scatter noticeably above and below the mean. A blended eclipsing binary on a neighbouring star is the strongest competing explanation, driven by the large `3.1 mas, 17.5 σ` centroid shift and the long duration. Its larger centroid-shift amplitude, lower detection strength, and greater single-transit scatter place BBZGB-1 just behind JBPDL-1 in the middle tier.

### MHVHW-1 — middle tier

`reference/band.md` gives a period of `47.739 d`, a duration of `3.20 h`, a depth of `238 ± 8 ppm`, and an SDE of `87.2` across `29` transits with data. The odd/even difference is `3.0 σ` (`264 ± 12 ppm` against `214 ± 12 ppm`), the half-period fit is `12 ± 9 ppm, 1.4 σ`, the centroid shift is `1.6 mas, 22.4 σ`, and `0` single transits lie off the mean depth by over 3 σ. In `MHVHW-1.jpg`, the light curve is quiet apart from a sharp excursion near the end of the series; the phase fold shows a clear, box-like dip with well-defined ingress and egress and a flat half-period fold, while the odd fold dips slightly deeper at mid-transit than the even fold, matching the dossier’s borderline parity tension. A blended eclipsing binary—potentially at twice the fitted period—is the strongest competing explanation. Combining a `22.4 σ` centroid shift with a `3.0 σ` odd/even difference places MHVHW-1 below JBPDL-1 and BBZGB-1 in the middle tier.

### SLXSH-1 — middle tier

`reference/SLXSH-1.md` gives a depth of `1,109 ± 36 ppm` and a duration of `1.60 h`. The odd/even difference is `2.6 σ`, the half-period fit is `-71 ± 40 ppm, -1.8 σ`, and the dossier flags no individual depth as an outlier. `SLXSH-1.jpg` shows a flat-bottomed dip with recognizable ingress and egress in both parity folds. The variable baseline and the dossier’s report of periodic variability removal make detrending residuals plausible, but a blend is the stronger alternative given the centroid shift of `1.4 mas, 37.1 σ` in `reference/SLXSH-1.md`. The clearly defined dip supports a repeatable eclipse or transit, not necessarily one on the target.

### GCWBK-1 — middle tier

`reference/GCWBK-1.md` gives a depth of `518 ± 36 ppm` and a duration of `4.00 h`. The odd/even difference is `0.3 σ`, the half-period fit is `-49 ± 36 ppm, -1.3 σ`, and the dossier flags no individual depth as an outlier. Both parity folds in `GCWBK-1.jpg` show the dip, but its edges are less distinct than in `SLXSH-1.jpg`. The individual depth estimates scatter widely, with broad error bars; the scatter alone does not establish changing eclipse depths. The centroid shift of `1.2 mas, 37.1 σ` and aperture contamination reported in `reference/GCWBK-1.md` make a diluted eclipse on another source the strongest alternative.

### ZFMBH-1 — lower tier

`reference/band.md` gives a period of `32.014 d`, a duration of `1.60 h`, a depth of `684 ± 20 ppm`, and an SDE of `120.4` across `43` transits with data. The odd/even difference is `0.3 σ`, the half-period fit is `64 ± 21 ppm, 3.0 σ`, the centroid shift is `0.98 mas, 37.1 σ`, and `0` single transits lie off the mean depth by over 3 σ; the search also recovered the same period after masking at `1.0000 ×` (SDE `49.5`). In `ZFMBH-1.jpg`, the phase fold shows a deep, narrow, slightly V-bottomed dip whose central binned points extend below the fitted box model—consistent with the post-masking residual—while both parity folds match closely and the half-period panel shows a subtle shallow dip aligned with the expected secondary phase. A blended eclipsing binary with a secondary eclipse is the strongest competing explanation. The combination of a `37.1 σ` centroid shift, a `3.0 σ` half-period dip, and a rounded/V-bottomed profile demotes ZFMBH-1 to the top of the lower tier.

### RLDDH-1 — lower tier

`reference/band.md` gives a period of `99.976 d`, a duration of `5.60 h`, a depth of `1,015 ± 23 ppm`, and an SDE of `72.4` across `10` transits with data. The odd/even difference is `4.3 σ` (`1,153 ± 39 ppm` against `947 ± 28 ppm`), the half-period fit is `22 ± 20 ppm, 1.1 σ`, the centroid shift is `1.4 mas, n/a`, and `1` single transit lies off the mean depth by over 3 σ; the search also found the same period again after masking (SDE `12.9`) and a companion signal `RLDDH-2` in the same light curve. In `RLDDH-1.jpg`, the phase fold shows a deep, rounded dip extending below the box model, the odd fold is visibly deeper than the even fold, the half-period fold is flat, and one individual transit drops to near zero depth while the rest cluster tightly near the mean. An eclipsing binary at twice the fitted period is the strongest competing explanation, though contamination from `RLDDH-2` or the single missing-depth event should be ruled out. The strong `4.3 σ` parity difference places RLDDH-1 in the lower tier behind ZFMBH-1.

### WJRPF-1 — lower tier

`reference/band.md` gives a period of `95.087 d`, a duration of `12.4 h`, a depth of `662 ± 8 ppm`, and an SDE of `51.2` across `15` transits with data. The odd/even difference is `4.3 σ` (`630 ± 11 ppm` against `698 ± 12 ppm`), the half-period fit is `-41 ± 9 ppm, -4.8 σ`, the centroid shift is `2.3 mas, n/a`, and `10` single transits lie off the mean depth by over 3 σ. In `WJRPF-1.jpg`, the pre-detrending light curve shows continuous moderate variability; the folded dip is broad and deep, but the adjacent out-of-transit baseline is noticeably tilted, the half-period fold shows a clear step-like baseline brightening rather than a flat line, and individual transit depths drift strongly from deeper early events to shallower later ones. An eclipsing binary or severe systematics-driven depth variation is the strongest competing explanation. Combining a `4.3 σ` parity difference with severe single-transit depth instability and strong baseline systematics places WJRPF-1 near the bottom of the lower tier.

### KLVXW-2 — lower tier

`reference/KLVXW-2.md` gives a depth of `241 ± 7 ppm` and a duration of `11.4 h`. In `KLVXW-2.jpg`, the folded dip is broadly box-like, but individual depths scatter substantially and one is close to no dip. The fitted baseline has pronounced structure, so imperfect detrending could contribute to that scatter. More decisively, `reference/KLVXW-2.md` reports an odd/even difference of `5.3 σ` and a half-period dip of `22 ± 6 ppm, 3.4 σ`. Alternating primary and secondary eclipses at twice the fitted period are the leading explanation for the parity difference. The half-period dip is a separate warning, not the expected secondary under that doubled-period interpretation. The centroid shift of `1.7 mas, 0.3 σ` does not establish an offset source or rule out an unresolved binary. The affirmative eclipse indicators outweigh the box-like shape.

### Open decision: SLXSH-1 versus GCWBK-1

GCWBK-1 has better parity agreement in `reference/GCWBK-1.md` than SLXSH-1 does in `reference/SLXSH-1.md`, but `SLXSH-1.jpg` shows more clearly defined ingress and egress than `GCWBK-1.jpg`. Both dossiers show strong centroid evidence for a blend. **Recommendation:** retain SLXSH-1 just ahead of GCWBK-1 on the clearer repeatable profile; reverse them if the SLXSH-1 profile proves sensitive to detrending.
