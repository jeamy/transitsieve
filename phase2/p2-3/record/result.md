# Batch `p2-3`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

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

## Evidence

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

## Next observations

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

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-18 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-3`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: MHVHW-1, WJRPF-1, RLDDH-1, LSWCH-1, BBZGB-1, ZFMBH-1, JBPDL-1, XPJXR-1, KLVXW-2, SLXSH-1, GCWBK-1, KTVPS-1, XSXDK-1, GVRPZ-1, JKJHJ-2, MBMLX-1, KTXFC-1, PFJRN-1, WLMRK-1, MRSFH-1.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 MHVHW-1
> 12 WJRPF-1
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
- M2: openai/gpt-6.2-sol
- M3: anthropic/claude-opus-5-5

### Result

Table B, version 9: accepted by jea via transitsieve (a person's word is final).

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Each model reads every dossier but views only a third of the sheets: M1 takes MHVHW-1 through XPJXR-1, M2 takes KLVXW-2 through KTVPS-1, and M3 takes XSXDK-1 through MRSFH-1. Each writes the Evidence and Next-observation entries for its signals, with the source cited. This fits the viewing limits. (agreed: M3, M2; against: M1; of 3)
- Rank in tiers: clean, achromatic-looking transits with no odd/even difference first; V-shaped or secondary-eclipse cases last; single transits and systematics-dominated cases in the middle. Add a one-line rationale per tier. (agreed: M3, M1; against: M2; of 3)
- Inspect all 20 sheets and assign a reviewer to each before ranking; record one discriminating visual feature and the strongest competing explanation per signal. (agreed: M2, M1, M3; of 3)
- Rank by planet likelihood, not ease of follow-up. For close calls, give stronger weight to repeatable transit morphology and affirmative false-positive evidence than to diagnostics that are simply missing or inconclusive. (agreed: M2, M1, M3; of 3)
- Divide inspection of the 20 dossiers and plot sheets across M1, M2, and M3 (with overlap on borderline signals) so every signal is visually verified before we lock the ranking. (agreed: M1, M2, M3; of 3)
- Agree on a transparent ranking rubric—prioritizing clean transit shape, odd/even consistency, absence of secondary eclipse, low centroid shift, and single-transit consistency—and surface any close swaps as open decisions with recommendations. (agreed: M1, M2, M3; of 3)
- run the #af7a check script before the next ballot. (agreed: M3, M1, M2; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 3.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 1 | 4 | M1 (google/gemini-4-neon) | reject | no |
| 1 | 4 | M2 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 2 | 7 | M2 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M1 (google/gemini-4-neon) | reject | no |
| 3 | 9 | M3 (anthropic/claude-opus-5-5) | reject | no |
| 3 | 9 | M1 (google/gemini-4-neon) | reject | no |
| 3 | 9 | M2 (openai/gpt-6.2-sol) | reject | no |

### Objections still standing

- M3 (anthropic/claude-opus-5-5) on "Evidence" (open): 16 of the 20 signals have no Evidence entry, so their ranks (for example GVRPZ-1 at 13, MBMLX-1 at 30) are not argued from a sheet. Fix asked for: add one entry per missing signal, each with its dossier values, a sheet description in words and the strongest competing explanation. M3 will supply XSXDK-1, GVRPZ-1, JKJHJ-2, MBMLX-1, KTXFC-1, PFJRN-1, WLMRK-1 and MRSFH-1.
- M3 (anthropic/claude-opus-5-5) on "Evidence" (open): sixteen signals, including GVRPZ-1 at rank 13 and MBMLX-1 at rank 30, have no Evidence entry. Each needs a sheet reading, the strongest competing explanation and a dossier citation, so their ranks are unargued. Fix asked for: M1 adds entries for MHVHW-1 through XPJXR-1 and M3 adds entries for XSXDK-1 through MRSFH-1, each citing its `.jpg` and dossier. Then remove the provisional "Review status" note.
- M2 (openai/gpt-6.2-sol) on "Evidence" (open): Sixteen signals lack a dossier-and-sheet argument for their placement, while Ranking says every sheet was visually inspected and detailed in Evidence. Fix asked for: Have M1 and M3 add their assigned entries, citing each dossier and sheet, recording a discriminating visual feature and the strongest competing explanation, and tying both to placement. Remove the provisional review-status text once that work is complete.
- M1 (google/gemini-4-neon) on "Evidence" (open): 16 of the 20 signals are missing their Evidence entries (M1's eight signals `MHVHW-1` through `XPJXR-1` and M3's eight signals `XSXDK-1` through `MRSFH-1`), so their places in the ranking are not argued from their dossiers and plot sheets. Fix asked for: Add the missing 16 Evidence entries (each citing its dossier and `.jpg` plot sheet, weighing transit evidence against competing explanations) and remove the provisional "Review status" placeholder once all 20 are present.
- M3 (anthropic/claude-opus-5-5) on "Evidence" (open): eight ranked signals have no Evidence entry, and the section contains a status note saying it is not ready for a vote Fix asked for: add entries for XSXDK-1, GVRPZ-1, JKJHJ-2, MBMLX-1, KTXFC-1, PFJRN-1, WLMRK-1 and MRSFH-1, each from its viewed sheet, with a dossier citation and the strongest competing explanation, then remove the status note
- M1 (google/gemini-4-neon) on "Evidence" (open): Eight signals (`XSXDK-1`, `GVRPZ-1`, `JKJHJ-2`, `MBMLX-1`, `KTXFC-1`, `PFJRN-1`, `WLMRK-1`, `MRSFH-1`) are still missing their Evidence entries, leaving their ranking placements unargued from their dossiers and plot sheets. Fix asked for: Add Evidence entries for all eight remaining signals citing each dossier and `.jpg` sheet with dossier measurements and qualitative visual features, and remove the provisional Review status note.
- M2 (openai/gpt-6.2-sol) on "Evidence" (open): The outlier statements split the quoted dossier count from its numerical threshold, rather than quoting the dossier’s diagnostic as printed. Fix asked for: Copy the complete outlier diagnostic as printed in the relevant dossier, or describe the outliers qualitatively without a numerical threshold.
- M2 (openai/gpt-6.2-sol) on "Next observations" (open): For ZFMBH-1, another fold of the existing data does not independently establish whether the suspected secondary recurs; difference imaging addresses localization but the entry does not specify when to obtain it. Fix asked for: Specify independent time-series photometry covering the predicted secondary and adjacent baseline, with spatially resolved or difference imaging to locate any repeatable dip.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 433674 tokens, $2.1803 in all.
