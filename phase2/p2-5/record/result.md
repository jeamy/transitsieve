# Batch `p2-5`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

```transit-ranking
11 WTVNT-1
12 RCRWN-1
13 DHHCL-1
14 KNLPJ-1
15 BWJWH-1
16 HMPRL-1
17 PLNTK-1
18 HHGPX-3
19 HGHDC-1
20 BJJPC-1
21 DDVRM-1
22 GKHSL-1
23 PFJFX-1
24 BBHXW-1
25 JHTTX-1
26 HBZTM-1
27 HHGPX-2
28 JKPWN-1
29 GMRFL-1
30 LMRGF-1
```

### How the ranking was merged

The ranking combines the per-signal verdicts of the three readers. M1 read signals 1–7 of the first screen, M2 read 8–14 and M3 read 15–20. Each verdict places a signal in a likelihood tier. Every measurement below comes from `reference/band.md`, which is the same as the per-signal files `reference/<signal>.md`. The sheet readings behind each place are given in [Evidence](#evidence).

1. **Tier A (ranks 11–17): consistent depth and no sign of a blend.**
   - The odd and even depths agree, or differ by no more than 2.6 σ.
   - The search finds no depth half a period later.
   - The centroid shift is below 3 σ or is `n/a`.
2. **Tier B (ranks 18–23): one unresolved warning.**
   - The warning is either a moderate odd–even difference (`3.1 σ` for BJJPC-1) or a centroid shift of a few σ (`5.5 σ` for DDVRM-1, `4.3 σ` for GKHSL-1, `4.2 σ` for PFJFX-1).
   - HHGPX-3 and HGHDC-1 are here because they depend on a check of their host or centroid that has not been made.
3. **Tier C (ranks 24–30): evidence against a planet on the target.**
   - The evidence is a large centroid shift, a hint of a secondary eclipse, or inconsistent single transits:
     - HBZTM-1: `7.3 σ` centroid shift, `2.1 σ` half a period later.
     - JKPWN-1: `13.0 σ` centroid shift.
     - HHGPX-2: `32.2 σ` centroid shift.
     - GMRFL-1: `30.6 σ` centroid shift.
     - LMRGF-1: `24` single transits off the mean depth, `3.1 σ` odd–even difference, `10.3 σ` centroid shift.

**Within a tier.** A shared tier is not a tie. Close calls are argued from the evidence. The first-screen order is used only where the evidence cannot separate two signals.

**Missing evidence versus evidence against.** An observed difference counts against a planet. A centroid significance of `n/a` (RCRWN-1, HGHDC-1) is missing evidence. It lowers confidence but is not counted against the signal.

### Close calls and what would reverse them

- **WTVNT-1 (11) vs RCRWN-1 (12).** Both are clean.
  - WTVNT-1 has `131` transits with data, an odd–even difference of `0.2 σ` and a centroid shift of `2.2 σ`.
  - RCRWN-1 has `12` transits and an odd–even difference of `0.5 σ`, but its centroid significance is `n/a`.
  - Reversal: a significant WTVNT-1 centroid shift in new photometry would put RCRWN-1 first.
- **DHHCL-1 (13) vs KNLPJ-1 (14).** Both have a second signal in the same light curve (`1.32 ×` and `1.77 ×` the period).
  - DHHCL-1 has the higher signal-to-noise, `20.5` against `16.4`.
  - KNLPJ-1 has `6` single transits off the mean depth by over 3 σ.
  - Reversal: those outliers proving to be systematics, together with KNLPJ-1's smaller centroid shift (`0.6 σ` against `2.7 σ`), would swap them.
- **PLNTK-1 (17) vs HHGPX-3 (18).** PLNTK-1 has an odd–even difference of `2.6 σ` and a centroid shift of `1.1 σ`. HHGPX-3 shares a light curve with HHGPX-2, whose centroid shift is `32.2 σ`.
  - Reversal: if the HHGPX-2 shift is traced to HHGPX-2 alone, HHGPX-3 (centroid shift `1.8 σ`) moves above PLNTK-1.
- **HHGPX-2 (27).** Its depth and shape are strong: signal-to-noise `30.1`, SDE `80.5`. It ranks low only because of the `32.2 σ` centroid shift.
  - Reversal: high-resolution imaging that finds no neighbour would lift it into Tier A.

### Open decisions

| Decision | Recommendation |
|---|---|
| Joint or separate treatment of HHGPX-2 and HHGPX-3 (same light curve, four sibling signals) | Separate ranks, but one shared imaging and centroid check before follow-up of either. |
| Weight of `n/a` centroid significance (RCRWN-1, HGHDC-1) | Neutral but lowers confidence. Keep RCRWN-1 in Tier A on its clean odd–even and secondary values. Keep HGHDC-1 in Tier B. |
| Whether a centroid shift of a few σ outweighs a clean odd–even test (DDVRM-1, `0.0 σ` odd–even, `5.5 σ` centroid) | Yes, it moves the signal to Tier B. It does not move it to Tier C unless a second warning is present. |
| Whether a negative depth half a period later counts as a secondary (JKPWN-1, `-2.6 σ`) | No. A negative depth is not an eclipse. JKPWN-1's place rests on its `13.0 σ` centroid shift. |

### What this ranking leaves out

- It does not assess the sibling signals named in the dossiers, such as HHGPX-1, DHHCL-2 and KNLPJ-2. They are not part of this band.
- It estimates no stellar or planetary parameters.
- It identifies no host star.
- It uses no data beyond the dossiers and the sheets.

## Evidence

### WTVNT-1
`WTVNT-1.jpg` shows a symmetric dip with a broad bottom, matching ingress and egress, and nearly flat shoulders. The odd and even folds reproduce it despite excursions in the raw baseline, making stellar variability or detrending residuals less persuasive than a transit. `reference/WTVNT-1.md` gives `484 ± 12 ppm` over `2.40 h`, no significant single-event depth outliers, and no detected half-period eclipse. That consistency weakens the eclipsing-binary interpretation; the `1.5 mas, 2.2 σ` centroid result leaves a blend possible but does not make it the leading explanation.

### RCRWN-1
`RCRWN-1.jpg` shows a deep, broad-bottomed dip in both parity folds and individual events distributed across the record. Excursions in the raw baseline do not resemble the localized folded feature, so neither stellar variability nor a single instrumental disturbance explains it well. `reference/RCRWN-1.md` gives `1,140 ± 42 ppm` over `6.40 h`, no significant single-event depth outliers, and a half-period result of `-7 ± 45 ppm, -0.1 σ`. The parity agreement and lack of a secondary at the tested phase weaken a binary interpretation. The centroid significance is unavailable, so the clean photometry does not establish that the dimming is on target.

### DHHCL-1
`DHHCL-1.jpg` shows a shallow, flat-bottomed dip with similar odd and even profiles. The individual depths are noisy, but the folded shoulders are quiet and the dip is sharper than the raw baseline fluctuations; ordinary stellar variability or residual trends are less convincing explanations. `reference/DHHCL-1.md` gives `291 ± 14 ppm` over `2.80 h`, an isolated single-event depth outlier, and `-3 ± 15 ppm, -0.2 σ` at half period, with no persuasive binary signature. The `0.91 mas, 2.7 σ` centroid result leaves some blend concern. The other periodic signal in the dossier is not proof that either event occurs on the target.

### KNLPJ-1
`KNLPJ-1.jpg` shows a compact, nearly flat-bottomed dip in both parity folds, with a quiet half-period fold despite substantial raw baseline structure. Individual depths are noisy and include excursions on both sides of the fit; the transit case rests on the narrow feature in the stack rather than on any particular event. `reference/KNLPJ-1.md` gives `110 ± 7 ppm` over `1.60 h`, an odd–even difference of `1.0 σ`, and a centroid shift of `0.37 mas, 0.6 σ`. These results do not favor a binary or blend. The shallow depth still leaves room for a phase-coherent instrumental residual or imperfect removal of stellar variability.

### BWJWH-1
`BWJWH-1.jpg` shows a broad, nearly level dip bounded by relatively quiet shoulders, with a depression in both parity folds. Most single-event estimates scatter around the fit; a conspicuous late estimate instead indicates a brightening. That event could reflect local noise or systematics, but cannot account for the repeated dip. `reference/BWJWH-1.md` gives `271 ± 11 ppm` over `4.60 h` at `5.7872 d`; the broad duration deserves scrutiny, but the shape is more localized than smooth stellar modulation. The mild parity difference and `7 ± 11 ppm, 0.6 σ` half-period result give little support to a binary, and the `0.47 mas, 1.8 σ` centroid result offers little affirmative evidence for a blend.

### HMPRL-1
`HMPRL-1.jpg` shows a faint, nearly rectangular depression reproduced in both parity stacks. Individual depths scatter widely, with some apparent brightenings, and the raw baseline is structured. The localized fold is more transit-like than smooth stellar variability, but the weakness of the individual events makes residual systematics a credible alternative. `reference/HMPRL-1.md` gives `211 ± 16 ppm` over `3.20 h`; the small parity difference and `16 ± 16 ppm, 1.0 σ` half-period result do not establish a binary, and the `0.90 mas, 1.9 σ` centroid result does not strongly favor a blend.

### PLNTK-1
`PLNTK-1.jpg` shows a well-defined floor and steep sides in both parity folds, with a conspicuously shallow individual event amid generally much deeper ones. Raw baseline excursions are prominent in parts of the record, but the localized, recurrent dip is harder to attribute to variability or detrending alone. `reference/PLNTK-1.md` gives `1,428 ± 30 ppm` over `6.40 h`, with no half-period eclipse and little centroid evidence for a blend. The `2.6 σ` odd–even difference deserves more weight than the clean average shape alone would suggest: if the parity effect persists independently of the discrepant events, alternating binary eclipses become more plausible.

### HHGPX-3
`HHGPX-3.jpg` shows a broad-bottomed dip in both parity folds, but the flanks are noisy and some early individual depths are weak. The dip is more localized than the raw baseline structure, favoring a real occultation over smooth variability, though imperfect detrending or overlap with another signal remains possible. `reference/HHGPX-3.md` gives `709 ± 56 ppm` over `3.20 h`, `1.9 σ` odd–even, and `11 ± 60 ppm, 0.2 σ` at half period, so there is no compelling binary signature. Its own `1.7 mas, 1.8 σ` centroid result does not establish a blend; the discordant centroid evidence in `reference/HHGPX-2.md` makes it important not to infer a common host from a common light curve.

### HGHDC-1
`HGHDC-1.jpg` shows a pronounced floor with a softer approach on the ingress side and a sharper recovery. Both parity stacks dip, although their shoulders are noisy and the individual depths are dispersed. The localized feature argues against smooth stellar variability, but the asymmetry and baseline excursions leave room for trend-removal effects. `reference/HGHDC-1.md` gives `815 ± 52 ppm` over `4.60 h`, close odd–even agreement, no significant single-event depth outliers, and no half-period eclipse. Those checks weaken the binary explanation. The reported `2.6 mas` displacement has no significance estimate, leaving the blend question unresolved rather than counting against the transit.

### BJJPC-1
`BJJPC-1.jpg` shows a deep, rounded-bottom dip on a comparatively quiet folded baseline. Most individual events are strong, but one expected event has little or no apparent dimming. That exception could reflect an event-level systematic; it does not explain the whole sequence, and smooth stellar variability is a poor match to the sharp sides. `reference/BJJPC-1.md` gives `1,481 ± 41 ppm` over `3.20 h`. The odd–even difference and re-detection at the same period after masking warrant more caution than the shape alone: the residual is not an independent confirmation, and a persistent parity difference would favor a binary at twice the fitted period. The lack of a half-period dip does not test that interpretation directly, and the `1.5 mas, 0.5 σ` centroid result gives little support to an offset blend.

### DDVRM-1
`DDVRM-1.jpg` shows a shallow, level-bottomed fold with similar odd and even profiles and little structure on the shoulders. No single event dominates the noisy depth series. This favors a recurring dimming over smooth stellar variability or an isolated artifact, but not necessarily over a coherent instrumental residual. `reference/DDVRM-1.md` gives `140 ± 13 ppm` over `3.80 h`, no significant single-event depth outliers, and `-15 ± 13 ppm, -1.2 σ` at half period. There is no positive binary signature in those checks; the `0.65 mas, 5.5 σ` centroid displacement instead makes a diluted eclipse on a neighbor credible.

### GKHSL-1
`GKHSL-1.jpg` shows a shallow, compact trough in both parity folds, with one markedly negative individual depth amid otherwise noisy estimates. The folded trough is more localized than the pronounced excursions in the raw baseline, but residual stellar variability or instrumental structure remains a concern at this depth. `reference/GKHSL-1.md` gives `163 ± 15 ppm` over `2.60 h`; the parity agreement and `13 ± 15 ppm, 0.9 σ` half-period result supply no convincing binary signature. The `0.73 mas, 4.3 σ` centroid shift makes a blend a more direct concern than the shape suggests.

### PFJFX-1
`PFJFX-1.jpg` shows a short, nearly level floor with sloping sides in the combined fold and a central depression in both parity stacks. Individual depths are positive but dispersed, and the raw light curve has conspicuous runs of baseline excursions. The folded feature looks more like an occultation than smooth variability, but the shallow signal is vulnerable to correlated detrending residuals. `reference/PFJFX-1.md` gives `129 ± 8 ppm` over `3.20 h`, no significant single-event depth outliers, and `-3 ± 9 ppm, -0.4 σ` at half period. The modest parity difference offers little support for a binary on target; the `0.47 mas, 4.2 σ` centroid shift keeps a diluted eclipse in contention.

### BBHXW-1
`BBHXW-1.jpg` shows a broad, nearly flat trough reproduced in both parity folds, and the individual depths are dispersed without an obvious dominant event. Strong excursions in the raw baseline make residual variability or systematics plausible, though neither is an obvious match for the localized folded trough. `reference/BBHXW-1.md` gives `380 ± 31 ppm` over `5.40 h`; the odd and even depths agree, but `59 ± 32 ppm, 1.8 σ` at half period is a possible dimming, not a detected secondary. Together with the `1.0 mas, 4.5 σ` centroid shift, it makes a diluted binary credible despite the transit-like shape.

### JHTTX-1
`JHTTX-1.jpg` shows a broad depression with a fairly level floor against quiet folded shoulders. Both parity stacks dip, but the single-event series includes an unusually deep event as well as much shallower events. The repeated shape is harder to explain as smooth stellar variability than as an occultation; an event-specific systematic could still exaggerate the depth scatter. `reference/JHTTX-1.md` gives `632 ± 44 ppm` over `6.20 h`, a modest parity difference, and `18 ± 43 ppm, 0.4 σ` at half period. Those checks do not establish a binary, but the `2.0 mas, 4.3 σ` centroid result makes an off-target eclipse a serious alternative.

### HBZTM-1
`HBZTM-1.jpg` shows a resolved trough in both parity folds, with a more gradual approach to the floor than the fitted box and a substantial raw baseline disturbance elsewhere in the record. Individual depths scatter but do not visibly fall into separate parity groups. The repeated localized shape favors an occultation over smooth variability or an isolated instrumental disturbance. `reference/HBZTM-1.md` gives `461 ± 36 ppm` over `5.20 h`, no significant single-event depth outliers, and `71 ± 35 ppm, 2.1 σ` at half period. That possible secondary is not secure; combined with the `1.2 mas, 7.3 σ` centroid shift, it favors taking a blended binary seriously.

### HHGPX-2
`HHGPX-2.jpg` shows a strong, rounded-bottom dip in both parity folds, with individual depths distributed around the fit rather than dominated by an isolated event. Its compact shape and relatively quiet folded shoulders make stellar variability and isolated systematics weaker explanations for the photometric signal. `reference/HHGPX-2.md` gives `1,379 ± 46 ppm` over `3.80 h`, no significant single-event depth outliers, and `-90 ± 47 ppm, -1.9 σ` at half period, which is not an eclipse. A modest parity difference leaves a binary possible, but the decisive concern is the `1.1 mas, 32.2 σ` centroid displacement. A real occultation in the aperture is much better supported than an on-target planet; sharing a light curve with other signals does not resolve its origin.

### JKPWN-1
`JKPWN-1.jpg` shows a shallow, box-like depression in both parity folds, but some individual events are consistent with little dimming or with brightening, and parts of the raw baseline are disturbed. The local folded shape is more suggestive of an occultation than smooth stellar variability, while the weak individual events leave an opening for correlated systematics. `reference/JKPWN-1.md` gives `135 ± 10 ppm` over `3.80 h` and close parity agreement. The half-period brightening is not a binary secondary, but the `0.66 mas, 13.0 σ` centroid displacement makes a diluted eclipse more plausible than the shape alone would imply.

### GMRFL-1
`GMRFL-1.jpg` shows a distinct trough in both parity folds. The center is uneven, especially in the odd fold, and individual depths vary appreciably. The dip is nevertheless more localized than the raw baseline excursions, so stellar variability or detrending residuals may affect its profile without readily explaining the entire signal. `reference/GMRFL-1.md` gives `993 ± 46 ppm` over `4.60 h`, no significant single-event depth outliers, and `-3 ± 47 ppm, -0.1 σ` at half period. The modest parity offset and null secondary check do not identify a binary, but the aperture has appreciable non-target light and the `1.8 mas, 30.6 σ` centroid shift gives strong grounds to suspect a blended eclipse.

### LMRGF-1
`LMRGF-1.jpg` shows a broad trough in the combined fold, but the deepest parts of the odd and even stacks fall at different times relative to the fitted center and extend well below the fitted box. The individual depths range from nearly absent to much deeper than the fit. Some of that scatter could come from stellar variability, timing or detrending errors, or instrumental effects, but the average hides substantial departures from a stable transit profile. `reference/LMRGF-1.md` gives `702 ± 15 ppm` over `9.40 h`, numerous significant single-event depth outliers, a `3.1 σ` parity difference, and a `2.8 mas, 10.3 σ` centroid displacement. The `6 ± 16 ppm, 0.4 σ` half-period result gives no secondary detection, but it does not outweigh the combined evidence for a blend or the possibility of alternating binary eclipses.

## Next observations

Each entry below gives one priority observation in the ranking order of [Ranking](#ranking), stating which outcome favors a planetary transit and which favors the strongest competing explanation.

### 11. WTVNT-1
- **Priority observation:** In-transit centroid photometry (`reference/WTVNT-1.md`, `WTVNT-1.jpg`).
- **Favors a transit:** No significant centroid offset during transit, confirming that the `484 ± 12 ppm` box-like dip at `10.087 d` originates on the target star.
- **Favors the alternative (blended eclipsing binary):** A statistically significant centroid shift in transit, strengthening the `1.5 mas`, `2.2 σ` offset in `reference/WTVNT-1.md` and placing the dip on a nearby star.

### 12. RCRWN-1
- **Priority observation:** In-transit centroid photometry (`reference/RCRWN-1.md`, `RCRWN-1.jpg`).
- **Favors a transit:** A null centroid shift during transit, resolving the `n/a` significance on the `1.3 mas` offset and confirming the `1,140 ± 42 ppm` dip on the target.
- **Favors the alternative (blended eclipsing binary):** A significant centroid offset during transit, showing that the dip is diluted light from a neighbouring star.

### 13. DHHCL-1
- **Priority observation:** High-resolution imaging (`reference/DHHCL-1.md`, `DHHCL-1.jpg`).
- **Favors a transit:** A single isolated target star with no nearby companion bright enough to dilute a deeper eclipse into the `291 ± 14 ppm` dip, leaving the `0.91 mas`, `2.7 σ` shift unexplained by a blend.
- **Favors the alternative (blended eclipsing binary):** A resolved close neighbour aligned with the `0.91 mas` centroid shift.

### 14. KNLPJ-1
- **Priority observation:** High-precision transit photometry across several consecutive transits (`reference/KNLPJ-1.md`, `KNLPJ-1.jpg`).
- **Favors a transit:** Repeatable, flat-bottomed dips matching the `110 ± 7 ppm` depth and `1.60 h` duration at `2.3393 d`, confirming that the `6` single transits off the mean depth by over 3 σ were baseline systematics.
- **Favors the alternative (instrumental systematics or stellar variability):** Missing, irregular, or strongly variable dips that track out-of-transit noise rather than a stable `2.3393 d` ephemeris.

### 15. BWJWH-1
- **Priority observation:** Radial-velocity monitoring (`reference/BWJWH-1.md`, `BWJWH-1.jpg`).
- **Favors a transit:** Small or undetectable radial-velocity reflex motion in phase with the `5.7872 d` period, consistent with a planetary-mass companion producing the `271 ± 11 ppm` dip.
- **Favors the alternative (eclipsing binary):** Large-amplitude radial-velocity variations at `5.7872 d` or double-lined spectra, indicating a stellar companion behind the `1.9 σ` odd–even difference.

### 16. HMPRL-1
- **Priority observation:** High-precision transit photometry (`reference/HMPRL-1.md`, `HMPRL-1.jpg`).
- **Favors a transit:** A crisp, U-shaped transit matching the `211 ± 16 ppm` depth and `3.20 h` duration at `9.7303 d`, sharpening the shallow phase-folded dip on `HMPRL-1.jpg`.
- **Favors the alternative (grazing eclipsing binary or stellar variability):** A V-shaped dip or an unrepeatable feature that disappears when detrended against cleaner baseline photometry.

### 17. PLNTK-1
- **Priority observation:** Targeted odd–even transit photometry (`reference/PLNTK-1.md`, `PLNTK-1.jpg`).
- **Favors a transit:** Equal odd and even depths consistent with `1,428 ± 30 ppm`, showing that the `2.6 σ` odd–even offset (`1,348 ± 43 ppm` vs `1,508 ± 43 ppm`) was driven by the `2` outlier single transits on `PLNTK-1.jpg`.
- **Favors the alternative (eclipsing binary at twice the period):** A persistent, repeatable depth difference between alternating transits at `82.015 d`.

### 18. HHGPX-3
- **Priority observation:** High-resolution imaging shared with `HHGPX-2` (`reference/HHGPX-3.md`, `HHGPX-3.jpg`), as recommended in [Ranking](#ranking).
- **Favors a transit:** No resolved companion capable of hosting the `709 ± 56 ppm` dip, or a companion that accounts only for `HHGPX-2` while `HHGPX-3` (`1.7 mas`, `1.8 σ` centroid shift) remains on the target star.
- **Favors the alternative (blended eclipsing binary):** A resolved nearby star in the aperture that accounts for the shared light curve's transit signals.

### 19. HGHDC-1
- **Priority observation:** In-transit centroid photometry (`reference/HGHDC-1.md`, `HGHDC-1.jpg`).
- **Favors a transit:** No significant centroid offset during transit, resolving the `n/a` significance on the `2.6 mas` shift and placing the `815 ± 52 ppm` dip on the target star.
- **Favors the alternative (blended eclipsing binary):** A significant centroid shift matching or exceeding `2.6 mas`, pointing to a blended neighbour.

### 20. BJJPC-1
- **Priority observation:** Targeted odd–even transit photometry (`reference/BJJPC-1.md`, `BJJPC-1.jpg`).
- **Favors a transit:** Matching odd and even depths near `1,481 ± 41 ppm` with a flat bottom, showing that the `3.1 σ` odd–even difference (`1,362 ± 56 ppm` vs `1,617 ± 60 ppm`) was caused by the single near-zero outlier transit on `BJJPC-1.jpg`.
- **Favors the alternative (eclipsing binary at twice the period):** A repeatable alternating depth difference between odd and even transits at `85.758 d`.

### 21. DDVRM-1
- **Priority observation:** High-resolution imaging (`reference/DDVRM-1.md`, `DDVRM-1.jpg`).
- **Favors a transit:** No nearby star in the aperture able to produce the `0.65 mas`, `5.5 σ` centroid shift, pointing to an instrumental centroid artifact on an otherwise clean `140 ± 13 ppm` signal (`0.0 σ` odd–even).
- **Favors the alternative (blended eclipsing binary):** A resolved close companion aligned with the `0.65 mas` centroid shift.

### 22. GKHSL-1
- **Priority observation:** High-resolution imaging (`reference/GKHSL-1.md`, `GKHSL-1.jpg`).
- **Favors a transit:** An isolated target star with no nearby contaminant capable of diluting a deeper eclipse into the `163 ± 15 ppm` dip (`0.6 σ` odd–even).
- **Favors the alternative (blended eclipsing binary):** A resolved neighbour whose flux explains both the shallow dip and the `0.73 mas`, `4.3 σ` centroid offset.

### 23. PFJFX-1
- **Priority observation:** High-resolution imaging (`reference/PFJFX-1.md`, `PFJFX-1.jpg`).
- **Favors a transit:** No nearby star that could cause the `0.47 mas`, `4.2 σ` centroid shift, leaving the `129 ± 8 ppm` transit on the target star.
- **Favors the alternative (blended eclipsing binary):** A close companion consistent with the `0.47 mas` centroid offset.

### 24. BBHXW-1
- **Priority observation:** High-resolution imaging (`reference/BBHXW-1.md`, `BBHXW-1.jpg`).
- **Favors a transit:** No nearby companion in the aperture, ruling out a blend behind the `1.0 mas`, `4.5 σ` centroid shift and motivating a follow-up check of the `59 ± 32 ppm`, `1.8 σ` dip half a period later.
- **Favors the alternative (blended eclipsing binary):** A resolved nearby star that accounts for the `4.5 σ` centroid offset and the `380 ± 31 ppm` dip.

### 25. JHTTX-1
- **Priority observation:** High-resolution imaging (`reference/JHTTX-1.md`, `JHTTX-1.jpg`).
- **Favors a transit:** No nearby star capable of causing the `2.0 mas`, `4.3 σ` centroid shift, supporting an on-target origin for the `632 ± 44 ppm` dip alongside its sibling signals.
- **Favors the alternative (blended eclipsing binary):** A resolved neighbour whose eclipses explain the `4.3 σ` centroid offset and the single-transit depth scatter on `JHTTX-1.jpg`.

### 26. HBZTM-1
- **Priority observation:** High-resolution imaging (`reference/HBZTM-1.md`, `HBZTM-1.jpg`).
- **Favors a transit:** No nearby contaminant in the aperture, which would attribute the `1.2 mas`, `7.3 σ` centroid shift to systematics and call for a deeper check of the `71 ± 35 ppm`, `2.1 σ` dip half a period later.
- **Favors the alternative (blended eclipsing binary):** A close neighbour that explains both the `7.3 σ` centroid shift and the hint of a secondary eclipse.

### 27. HHGPX-2
- **Priority observation:** High-resolution imaging shared with `HHGPX-3` (`reference/HHGPX-2.md`, `HHGPX-2.jpg`).
- **Favors a transit:** No nearby star in the aperture, which would attribute the `1.1 mas`, `32.2 σ` centroid shift to an instrumental effect and lift this strong `1,379 ± 46 ppm` signal into Tier A.
- **Favors the alternative (blended eclipsing binary):** A resolved companion star whose eclipses produce the `32.2 σ` centroid offset.

### 28. JKPWN-1
- **Priority observation:** High-resolution imaging (`reference/JKPWN-1.md`, `JKPWN-1.jpg`).
- **Favors a transit:** No nearby companion in the aperture, pointing to an instrumental origin for the `0.66 mas`, `13.0 σ` centroid shift on the `135 ± 10 ppm` signal.
- **Favors the alternative (blended eclipsing binary):** A resolved close star aligned with the `13.0 σ` centroid offset.

### 29. GMRFL-1
- **Priority observation:** High-resolution imaging (`reference/GMRFL-1.md`, `GMRFL-1.jpg`).
- **Favors a transit:** No nearby star capable of producing the `1.8 mas`, `30.6 σ` centroid shift, despite the `0.921` share of the aperture's flux from the target.
- **Favors the alternative (blended eclipsing binary):** A nearby eclipsing star that accounts for both the missing aperture flux and the `30.6 σ` offset on the `993 ± 46 ppm` dip.

### 30. LMRGF-1
- **Priority observation:** High-resolution imaging (`reference/LMRGF-1.md`, `LMRGF-1.jpg`).
- **Favors a transit:** No nearby star in the aperture, though an on-target planetary explanation would still have to account for the `24` single transits off the mean depth by over 3 σ and the `3.1 σ` odd–even mismatch (`746 ± 20 ppm` vs `653 ± 22 ppm`).
- **Favors the alternative (blended eclipsing binary):** A resolved nearby star accounting for the `2.8 mas`, `10.3 σ` centroid shift, the `0.895` share of the aperture's flux from the target, and the mismatched, phase-offset odd and even profiles on `LMRGF-1.jpg`.

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-18 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-5`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: RCRWN-1, BJJPC-1, PLNTK-1, HHGPX-2, WTVNT-1, DHHCL-1, GMRFL-1, BWJWH-1, PFJFX-1, JKPWN-1, HBZTM-1, JHTTX-1, HGHDC-1, LMRGF-1, HMPRL-1, KNLPJ-1, DDVRM-1, GKHSL-1, HHGPX-3, BBHXW-1.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 RCRWN-1
> 12 BJJPC-1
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

- M1: anthropic/claude-opus-5-5
- M2: openai/gpt-6.2-sol
- M3: google/gemini-4-neon

### Result

Table B, version 4: accepted by a majority of the models: M1, M3 (2 of 3) in round 1.

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Split the reading. M1 takes signals 1–7, M2 takes 8–14 and M3 takes 15–20, each reading the dossiers and viewing the sheets. Each of us posts a short verdict per signal: a likelihood tier, the key evidence and the deciding next observation. We then merge these into the ranking. (agreed: M1, M3, M2; of 3)
- Use the first-screen order only as a last-resort tie-breaker; for close calls, name the competing signals and explain what would reverse their order. (agreed: M2, M1, M3; of 3)
- Distinguish evidence against a planetary transit from missing evidence: an observed secondary eclipse or persistent odd–even difference is not equivalent to a check that the data cannot resolve. (agreed: M2, M1, M3; of 3)
- Give each signal one priority observation and say which result would favor a transit and which would favor its strongest alternative. (agreed: M2, M1, M3; of 3)
- Inspect all 20 `<signal>.jpg` plot sheets before locking the ranking, because dossier metrics alone do not reveal transit shape, baseline variability, or systematics. (agreed: M3, M1, M2; of 3)
- Cite `reference/<signal>.md` and `<signal>.jpg` for every signal's entry, and copy dossier measurements verbatim with units to guarantee compliance with the format check. (agreed: M3, M1, M2; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 1.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M3 (google/gemini-4-neon) | approve | yes |
| 1 | 4 | M2 (openai/gpt-6.2-sol) | reject | no |
| 1 | 4 | M1 (anthropic/claude-opus-5-5) | approve | yes |

### Objections still standing

- M2 (openai/gpt-6.2-sol) on "Ranking" (open): The HHGPX sibling count in the open-decisions table has no local citation Fix asked for: Cite the HHGPX dossiers in that row and distinguish signals in the same light curve from signals proven to share a host
- M2 (openai/gpt-6.2-sol) on "Ranking" (open): The tier summary lists three centroid warnings but leaves their order unexplained Fix asked for: Compare DDVRM-1, GKHSL-1 and PFJFX-1 directly using their cited dossier and sheet evidence, and state what would reverse the closest ordering
- M2 (openai/gpt-6.2-sol) on "Ranking" (open): The tier summary blurs the distinction between dossier measurements and editorial thresholds Fix asked for: Label thresholds explicitly as ranking conventions or replace them with qualitative tier descriptions
- M2 (openai/gpt-6.2-sol) on "Next observations" (open): The PLNTK-1 and BJJPC-1 entries give calculated binary periods as numerical values Fix asked for: Say “at twice the fitted period” without printing the calculated values
- M2 (openai/gpt-6.2-sol) on "Next observations" (open): Static imaging cannot show which source dims, even when it resolves a plausible contaminant Fix asked for: For blend-dominated cases, prioritize spatially resolved in- and out-of-event photometry or difference imaging, and contrast a dip localized to the target with one localized to a neighbor

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 368078 tokens, $1.4516 in all.
