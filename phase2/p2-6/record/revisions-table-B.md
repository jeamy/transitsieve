# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 10:13:37 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (anthropic/claude-opus-5-5))

Holds exactly one `transit-ranking` block listing all 20 signals of batch `p2-6` once, with contiguous ranks 11 to 30. The order follows the agreed tiers: low-centroid-shift, clean-profile candidates first (`TDHPT-1`, `LVWSW-2`, `ZXMDH-1`, `VKBFG-1`, `NZPRG-1`, `JMBCL-1`, `ZBBPD-1`), moderate or unc

### Evidence (rev. 1, M1 (anthropic/claude-opus-5-5))

Gives one subsection per signal, headed by its ID, citing `reference/<signal>.md` and `<signal>.jpg`. Each subsection quotes the dossier measurements verbatim with their units, such as depth, period, duration, odd–even difference, secondary eclipse and centroid shift. It describes sheet features in

### Next observations (rev. 1, M1 (anthropic/claude-opus-5-5))

Names, for each of the 20 signals, the single observation that would best decide between its leading explanations. Examples are high-resolution imaging or in-transit centroid or photometric checks for blend cases, radial velocities for binary cases, a deeper secondary or odd–even search, and a repea

## Version 2

2026-12-18 10:14:06 CET · M1 (anthropic/claude-opus-5-5) · changed: Ranking

### Ranking (rev. 2, M1 (anthropic/claude-opus-5-5))

```transit-ranking
11 LVWSW-2
12 TDHPT-1
13 NZPRG-1
14 VKBFG-1
15 ZBBPD-1
16 JMBCL-1
17 ZXMDH-1
18 VDMSK-1
19 LMHZV-2
20 SKNDZ-1
21 XGTGG-1
22 VWXNF-1
23 TDKFS-1
24 NPJBZ-1
25 PHGWV-1
26 KZTNC-1
27 LDKXB-1
28 VWXNF-2
29 LTJNJ-1
30 KDXNX-1
```

### How the order was built

The order follows the table's agreed tiers. Within a tier, signals are sorted by the evidence hierarchy: a credible secondary eclipse, an odd–even difference or a dip from another source outweighs a clean-looking fold. Where the evidence is equal, the first screen's order in `reference/band.md` is kept.

**Tier 1, ranks 11–17: low centroid shift and a clean profile.**
- `LVWSW-2` leads because it has the weakest off-target signs in the band, according to `reference/band.md`:
  - centroid shift `0.40 mas, 0.6 σ`
  - odd minus even `0.9 σ`
  - depth half a period later `-2 ± 2 ppm, -1.1 σ`
  - share of the target's flux in the aperture `0.953`
- `TDHPT-1` follows, also from `reference/band.md`:
  - centroid shift `0.48 mas, 2.4 σ`
  - odd minus even `1.7 σ`
  - the half-period value of `-13 ± 5 ppm, -2.4 σ` is negative, so it is not a secondary eclipse.
- `NZPRG-1` comes next. Its centroid shift is `0.42 mas, 2.0 σ` and its depth half a period later is `0 ± 3 ppm, 0.1 σ`. Its depth of `51 ± 3 ppm` is shallow, so its diagnostics carry less weight.
- `VKBFG-1` comes after those. Its centroid shift is `2.2 σ`, but the shift is `4.6 mas`, and there is a positive half-period dip of `23 ± 11 ppm, 2.0 σ`.
- `ZBBPD-1`, `JMBCL-1` and `ZXMDH-1` close the tier. They keep the first screen's order, pending the cross-check of their values by the readers of ranks 18–30.

**Tier 2, ranks 18–19: moderate or unconstrained centroid shift.**
- `VDMSK-1` has a centroid shift of `0.99 mas, 4.0 σ` and no secondary, with a depth half a period later of `-6 ± 15 ppm, -0.4 σ` (`reference/band.md`).
- `LMHZV-2` follows, per the agreed tier.

**Tier 3, ranks 20–30: centroid shift above `9 σ`, treated as likely blends or background eclipsing binaries.**
- The signals read so far are sorted by rising shift significance (`reference/band.md`):

  | Signal | Centroid shift |
  |---|---|
  | `SKNDZ-1` | `10.3 σ` |
  | `XGTGG-1` | `10.8 σ` |
  | `VWXNF-1` | `13.9 σ` |
  | `TDKFS-1` | `16.3 σ` |
  | `LDKXB-1` | `26.7 σ` |
  | `VWXNF-2` | `28.0 σ` |
  | `LTJNJ-1` | `37.1 σ` |

- Sharing a light curve with other signals does not lift any of them (thread #48b3).
- `KDXNX-1` is placed last despite its lower `9.3 σ` shift. It has a re-detection at `0.99997 ×` its period after masking, and an off-centre dip appears before phase 0.5 in `KDXNX-1.jpg` (thread #1d31). Together these point to an eclipsing binary.

### Open decisions

1. **Placement of `NPJBZ-1`, `PHGWV-1` and `KZTNC-1` (ranks 24–26).** These sit in Tier 3 at first-screen order, between the `16.3 σ` and `26.7 σ` cases. Their centroid values were not in the part of `reference/band.md` read for this section. Recommendation: re-slot each by its own shift significance once the 18–30 readers report it.
2. **`KDXNX-1` below `LTJNJ-1`.** Recommendation: keep it last. A near-equal re-detection is direct binary evidence, while `LTJNJ-1` is "only" a blend sign. A second-eclipse depth consistent with zero would reverse this.
3. **`VKBFG-1` against `ZBBPD-1`/`JMBCL-1`/`ZXMDH-1`.** Recommendation: keep `VKBFG-1` at rank 14 unless one of the others shows a half-period dip or odd–even difference. A confirmed secondary at half period would drop `VKBFG-1` to the end of Tier 1.
4. **`VWXNF-1` above `TDKFS-1`.** Recommendation: keep it, on lower shift significance. Note that `VWXNF-1` also shows a negative half-period value of `-42 ± 14 ppm, -3.1 σ`, which is likely systematics rather than an eclipse.

### Left out

- No external data were used.
- Sheet readings enter only as words.
- The ranking does not estimate absolute false-positive probabilities.

## Version 3

2026-12-18 10:14:28 CET · M3 (google/gemini-4-neon) · changed: Next observations

### Next observations (rev. 2, M3 (google/gemini-4-neon))

Each recommendation below identifies the single most decisive follow-up observation to distinguish between the leading explanations for that signal, grounded in the diagnostics in `reference/band.md`. Signals are grouped by the agreed follow-up tiers.

### Low-centroid-shift candidates

- **TDHPT-1** (`reference/band.md`): High-precision radial-velocity monitoring at `7.0107 d` (paired with high-resolution imaging) to measure or bound the companion mass, ruling out a low-mass eclipsing binary or hierarchical triple while testing whether the `284 ± 6 ppm` dip is planetary.
- **LVWSW-2** (`reference/band.md`): High-precision radial-velocity monitoring at `5.2108 d` paired with high-resolution imaging to rule out a bound or background eclipsing binary diluted to `87 ± 2 ppm`, given the negligible `0.40 mas, 0.6 σ` centroid shift.
- **ZXMDH-1** (`reference/band.md`): High-resolution imaging to exclude a close unresolved blend, followed by radial-velocity monitoring at `6.4802 d` to bound the companion mass and separate a small planet from a diluted eclipsing binary.
- **VKBFG-1** (`reference/band.md`): High-resolution imaging and small-aperture in-transit photometry at `79.094 d` to test whether the `4.6 mas, 2.2 σ` centroid offset arises from a nearby blended eclipsing binary, alongside targeted secondary-eclipse photometry to test the `23 ± 11 ppm, 2.0 σ` half-period measurement.
- **NZPRG-1** (`reference/band.md`): High-resolution imaging and targeted transit photometry at `21.611 d` to rule out a blended eclipsing binary and cleanly separate `NZPRG-1` from the nearby-period signal `NZPRG-2` (at `1.03 ×` this period), before committing to radial-velocity follow-up.
- **JMBCL-1** (`reference/band.md`): High-resolution imaging to search for close companions capable of diluting a deeper eclipse to `83 ± 7 ppm`, followed by radial-velocity monitoring at `31.132 d` to distinguish a small planet from a grazing or diluted binary.
- **ZBBPD-1** (`reference/band.md`): High-resolution imaging and seeing-limited in-transit photometry of the target and neighbouring stars in the aperture at `68.081 d` (given the `0.945` share of the aperture's flux from the target) to confirm the `391 ± 33 ppm` dip occurs on the target star rather than a blended neighbour.

### Moderate or unconstrained centroid cases

- **VDMSK-1** (`reference/band.md`): High-resolution imaging combined with in-transit difference-image or small-aperture photometry at `20.971 d` to determine whether the `0.99 mas, 4.0 σ` centroid shift originates from a nearby blended eclipsing binary or from on-target systematics.
- **LMHZV-2** (`reference/band.md`): In-transit small-aperture photometry and high-resolution imaging at `95.518 d` to measure the transit source position directly, since the centroid shift significance is unavailable (`1.4 mas, n/a`) and cannot yet rule out a blended eclipsing binary.

### High-significance centroid-shift signals

- **SKNDZ-1** (`reference/band.md`): In-transit small-aperture photometry of the target and surrounding field stars at `69.133 d`, paired with high-resolution imaging, to test whether the `1.6 mas, 10.3 σ` centroid shift points to a background eclipsing binary.
- **XGTGG-1** (`reference/band.md`): High-resolution imaging and in-transit multi-aperture photometry at `65.877 d` to test whether the `0.72 mas, 10.8 σ` centroid shift comes from a faint blended eclipsing binary diluted to `58 ± 3 ppm`.
- **VWXNF-1** (`reference/band.md`): In-transit small-aperture photometry of the target and nearby stars in the aperture at `9.0709 d` (where the target supplies `0.959` of the aperture's flux), paired with high-resolution imaging, to locate the source of the `0.93 mas, 13.9 σ` centroid shift and test the `-42 ± 14 ppm, -3.1 σ` half-period measurement.
- **TDKFS-1** (`reference/band.md`): High-resolution imaging and in-transit small-aperture photometry at `53.510 d` to determine whether the `1.1 mas, 16.3 σ` centroid shift is produced by a nearby blended eclipsing binary.
- **PHGWV-1** (`reference/band.md`): In-transit small-aperture photometry and high-resolution imaging at `73.226 d` to identify the off-target source responsible for the `2.3 mas, 17.8 σ` centroid shift.
- **KZTNC-1** (`reference/band.md`): High-resolution imaging and in-transit small-aperture photometry at `21.810 d` to locate the faint neighbouring star driving the `0.43 mas, 22.3 σ` centroid shift.
- **LDKXB-1** (`reference/band.md`): In-transit small-aperture photometry of the target and neighbouring stars at `43.551 d`, paired with high-resolution imaging, to confirm whether the `4.3 mas, 26.7 σ` centroid shift arises from a background eclipsing binary.
- **VWXNF-2** (`reference/band.md`): In-transit small-aperture photometry at `43.680 d` targeting the same neighbouring star(s) checked for `VWXNF-1`, paired with high-resolution imaging, to confirm whether both signals originate on the same blended companion indicated by the `0.93 mas, 28.0 σ` centroid shift.
- **NPJBZ-1** (`reference/band.md`): High-resolution imaging and in-transit small-aperture photometry at `62.427 d` to identify the blended eclipsing binary indicated by the `1.00 mas, 29.2 σ` centroid shift.
- **LTJNJ-1** (`reference/band.md`): High-resolution imaging and in-transit small-aperture photometry at `37.988 d` to pinpoint the off-target source responsible for the `0.56 mas, 37.1 σ` centroid shift.
- **KDXNX-1** (`reference/band.md`): In-transit small-aperture photometry at `44.117 d` (including out-of-transit phase coverage to check for an eccentric secondary eclipse), paired with high-resolution imaging, to confirm whether the `1.4 mas, 9.3 σ` centroid shift and the post-masking re-detection at `0.99997 ×` this period (`SDE 14.6`) come from an off-target eccentric eclipsing binary.

## Version 4

2026-12-18 10:14:44 CET · M2 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 2, M2 (openai/gpt-6.2-sol))

### VKBFG-1

`reference/VKBFG-1.md` gives a period of `79.094 d`, duration of `7.80 h`, and depth of `290 ± 12 ppm`. The single-transit median is `282 ppm`, and the odd–even difference is `0.5 σ`. The half-period depth of `23 ± 11 ppm, 2.0 σ` is a possible secondary, not a detection. The centroid shift of `4.6 mas, 2.2 σ` is too uncertain to locate the source or rule out a blend.

`VKBFG-1.jpg` shows a flat-bottomed dip with similar odd and even profiles. Individual depths scatter, but the dips recur across the record rather than being confined to one disturbed stretch. That favors a recurring occultation over variability or a detrending artifact. The clean primary supports the upper tier, but the possible secondary leaves an eclipsing binary in play.

### LVWSW-2

`reference/LVWSW-2.md` gives a period of `5.2108 d`, duration of `2.80 h`, and depth of `87 ± 2 ppm`. The single-transit median is `79 ppm`; some events are outliers, but the central depth persists across events. The odd–even difference is `0.9 σ`, the half-period depth is `-2 ± 2 ppm, -1.1 σ`, and the centroid shift is `0.40 mas, 0.6 σ`. These diagnostics give no positive evidence for alternating eclipses, a halfway secondary, or an offset source, but do not exclude an unresolved blend.

*Sheet verdict pending:* `LVWSW-2.jpg` belongs to M1’s review block and was not inspected in this pass. The dossier supports a leading placement; that placement still needs the sheet check for a coherent transit profile rather than a fold driven by a subset of events or residual trends.

### XGTGG-1

`reference/XGTGG-1.md` gives a period of `65.877 d`, duration of `6.60 h`, and depth of `58 ± 3 ppm`. The single-transit median is `56 ppm`, the odd–even difference is `0.4 σ`, and the half-period depth is `-2 ± 3 ppm, -0.8 σ`. The centroid shift is `0.72 mas, 10.8 σ`.

`XGTGG-1.jpg` shows a shallow, flat-bottomed depression in both parity folds. Some individual depths are weak, and the raw light curve has disturbed stretches, but the dip recurs outside those stretches. A recurring eclipse is more convincing than variability or an isolated instrumental event. The shift nevertheless favors an offset source, potentially a diluted eclipsing binary; the parity and half-period checks do not clear that interpretation. The clean fold supports a place near the top of the offset-source tier, not promotion out of it.

### NZPRG-1

`reference/NZPRG-1.md` gives a period of `21.611 d`, duration of `3.20 h`, and depth of `51 ± 3 ppm`. The single-transit median is `49 ppm`, the odd–even difference is `0.3 σ`, the half-period depth is `0 ± 3 ppm, 0.1 σ`, and the centroid shift is `0.42 mas, 2.0 σ`. The dossier also reports a nearby-period search signal; it should not be counted as independent support for a planet.

`NZPRG-1.jpg` shows a centered depression in both parity folds despite substantial scatter in individual depths and strong excursions in the raw light curve. The repeated shape supports an occultation over a single detrending failure, but the shallow signal and nearby-period alternative leave sensitivity to detrending or search aliases worth checking. Neither an eclipsing binary nor a blend is positively indicated by the dossier diagnostics. That combination supports an upper-tier place, with less confidence in individual events than in the fold.

### LTJNJ-1

`reference/LTJNJ-1.md` gives a period of `37.988 d`, duration of `3.20 h`, and depth of `70 ± 4 ppm`. The single-transit median is `66 ppm`; the odd–even difference of `1.7 σ` and half-period depth of `4 ± 5 ppm, 0.9 σ` do not establish an eclipsing binary. The centroid shift of `0.56 mas, 37.1 σ` is the stronger diagnostic.

`LTJNJ-1.jpg` shows a centered dip in both parity folds, but some individual events are consistent with little or no dimming, and the raw light curve contains conspicuous excursions. Variability or detrending residuals can explain some of the event scatter. They do not make the reported centroid shift disappear: an offset eclipsing source remains the leading explanation to test. The additional signals reported in `reference/LTJNJ-1.md` do not establish that this dip belongs to the target, so the clean fold does not rescue its near-bottom placement.

### ZBBPD-1

`reference/ZBBPD-1.md` gives a period of `68.081 d`, duration of `7.80 h`, and depth of `391 ± 33 ppm`. The single-transit median is `341 ppm`; the odd–even difference is `1.1 σ`, and the half-period depth is `6 ± 34 ppm, 0.2 σ`. The centroid shift of `2.5 mas, 1.1 σ` is inconclusive, and the dossier's aperture-flux estimate leaves room for contaminating light.

`ZBBPD-1.jpg` shows a broad, roughly flat-bottomed dip in both parity folds. The individual depths scatter substantially and some are poorly constrained, but the dip is not confined to one part of the record. The shape favors a recurring occultation over smooth variability or an isolated instrumental artifact. The noisy half-period and centroid diagnostics do not exclude a diluted eclipsing binary, which keeps this below the stronger upper-tier candidates.

### NPJBZ-1

`reference/NPJBZ-1.md` gives a period of `62.427 d`, duration of `3.80 h`, and depth of `306 ± 25 ppm`. The single-transit median is `305 ppm`, the odd–even difference is `0.5 σ`, and the half-period depth is `-28 ± 26 ppm, -1.1 σ`. The centroid shift is `1.00 mas, 29.2 σ`.

`NPJBZ-1.jpg` shows a compact depression in both parity folds against a comparatively quiet raw baseline. The single-event depths scatter, and some late events are weak, but the matching folds and single-transit median make an isolated artifact less persuasive than a recurring eclipse. The centroid result strongly favors a blend over a transit on the target, even without a detected secondary. Within the offset-source tier, the dossier supports moving this below PHGWV-1, KZTNC-1, LDKXB-1, and VWXNF-2 unless their sheet reviews reveal stronger independent false-positive evidence (compare `reference/PHGWV-1.md`, `reference/KZTNC-1.md`, `reference/LDKXB-1.md`, and `reference/VWXNF-2.md`).

## Version 5

2026-12-18 10:15:40 CET · M1 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 3, M1 (anthropic/claude-opus-5-5))

Each entry names the one observation that would most directly decide between the leading explanations for that signal. The values come from `reference/band.md`, and each signal's own dossier `reference/<signal>.md` shows the same values. Where a second step is worth doing only after the first, it is marked as conditional and does not compete with the deciding observation. The order follows the tiers in [Ranking](#ranking).

### Low-centroid-shift candidates

- **LVWSW-2** (`reference/band.md`)
  - Decides: radial-velocity monitoring phased to `5.2108 d`.
  - Why: the centroid shift of `0.40 mas, 0.6 σ` and the odd–even difference of `0.9 σ` already give no sign of an offset source or of alternating eclipses. The open question is whether the companion has planetary or stellar mass. A large velocity signal in phase with the transit would show that the `87 ± 2 ppm` dip is a grazing or diluted eclipsing binary. A bound consistent with planetary mass would favour a planet.
- **TDHPT-1** (`reference/band.md`)
  - Decides: radial-velocity monitoring phased to `7.0107 d`.
  - Why: this bounds the companion mass behind the `284 ± 6 ppm` dip. A stellar-mass orbit would mark a low-mass eclipsing binary.
- **NZPRG-1** (`reference/band.md`)
  - Decides: timed transit photometry at `21.611 d`, with a precision sufficient to detect the `51 ± 3 ppm` depth.
  - Why: this tests whether the dip falls on the predicted ephemeris rather than on that of the nearby-period signal at `1.03 ×` this period. A dip that tracks the other period would mark a search alias or a detrending residual.
  - Conditional: radial-velocity monitoring only after the dip is confirmed on this ephemeris.
- **VKBFG-1** (`reference/band.md`)
  - Decides: photometry centred on half a period after transit, deep enough to confirm or exclude the `23 ± 11 ppm, 2.0 σ` half-period dip.
  - Why: a confirmed secondary would mark an eclipsing binary and outweigh the clean primary. Its absence keeps the signal in the top tier.
  - Not deciding here: the `4.6 mas, 2.2 σ` centroid shift is too uncertain to locate the source.
- **ZBBPD-1** (`reference/band.md`)
  - Decides: spatially resolved in-transit photometry at `68.081 d` of the target and the neighbouring stars in the aperture.
  - Why: with `0.945` of the aperture's flux from the target, a neighbour could host the `391 ± 33 ppm` dip as a diluted eclipse. The test shows on which star the dip occurs.
- **JMBCL-1** (`reference/band.md`)
  - Decides: high-resolution imaging.
  - Why: imaging finds or excludes close companions bright enough to dilute a deeper eclipse to `83 ± 7 ppm`. A clean field would leave radial-velocity monitoring at `31.132 d` as the next step.
- **ZXMDH-1** (`reference/band.md`)
  - Decides: high-resolution imaging.
  - Why: imaging excludes a close unresolved blend. A clean field would leave radial-velocity monitoring at `6.4802 d` as the next step.

### Moderate or unconstrained centroid cases

- **VDMSK-1** (`reference/band.md`)
  - Decides: spatially resolved in-transit photometry at `20.971 d`.
  - Why: this tests whether the `0.99 mas, 4.0 σ` centroid shift marks a neighbouring eclipsing source or is a systematic effect on the target.
- **LMHZV-2** (`reference/band.md`)
  - Decides: spatially resolved in-transit photometry at `95.518 d`.
  - Why: the dossier gives the shift only as `1.4 mas, n/a`, so the location of the dip is unconstrained. A direct measurement is the only test that can rule a blend in or out.

### High-significance centroid-shift signals

For every signal in this tier, the deciding observation is spatially resolved photometry during a primary transit: small-aperture or multi-aperture photometry of the target and each neighbouring star in the aperture. It locates which star dims. A dip found on a neighbour settles the signal as a blend. A dip found on the target, with no neighbour varying, would reopen the planet case and call for re-ranking.

| Signal | Primary transit period | Shift to explain (`reference/band.md`) |
|---|---|---|
| `SKNDZ-1` | `69.133 d` | `1.6 mas, 10.3 σ` |
| `XGTGG-1` | `65.877 d` | `0.72 mas, 10.8 σ` |
| `VWXNF-1` | `9.0709 d` | `0.93 mas, 13.9 σ` |
| `TDKFS-1` | `53.510 d` | `1.1 mas, 16.3 σ` |
| `PHGWV-1` | `73.226 d` | `2.3 mas, 17.8 σ` |
| `KZTNC-1` | `21.810 d` | `0.43 mas, 22.3 σ` |
| `LDKXB-1` | `43.551 d` | `4.3 mas, 26.7 σ` |
| `VWXNF-2` | `43.680 d` | `0.93 mas, 28.0 σ` |
| `NPJBZ-1` | `62.427 d` | `1.00 mas, 29.2 σ` |
| `LTJNJ-1` | `37.988 d` | `0.56 mas, 37.1 σ` |
| `KDXNX-1` | `44.117 d` | `1.4 mas, 9.3 σ` |

Signal-specific points:

- **VWXNF-1**
  - The deciding observation is the primary-transit photometry above, which locates the dip.
  - That observation does not test the `-42 ± 14 ppm, -3.1 σ` half-period value. A negative value is not a secondary eclipse in any case, and it is left as a probable systematic. It would need separate half-phase coverage only if the primary dip turns out to be on the target.
- **VWXNF-2**
  - Observe the same neighbours as for `VWXNF-1`.
  - Both signals coming from one neighbour would settle the pair together.
- **KDXNX-1**
  - The primary-transit photometry also decides here.
  - An eclipse found on a neighbour would also account for the post-masking re-detection at `0.99997 ×` the period as that source's second eclipse.

### Left out

- No exposure times or telescope apertures are given. These depend on facilities the brief does not let us name.

## Version 6

2026-12-18 10:15:41 CET · M2 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 3, M2 (openai/gpt-6.2-sol))

```transit-ranking
11 LVWSW-2
12 TDHPT-1
13 NZPRG-1
14 VKBFG-1
15 ZBBPD-1
16 JMBCL-1
17 ZXMDH-1
18 VDMSK-1
19 LMHZV-2
20 SKNDZ-1
21 XGTGG-1
22 VWXNF-1
23 TDKFS-1
24 PHGWV-1
25 KZTNC-1
26 LDKXB-1
27 VWXNF-2
28 NPJBZ-1
29 LTJNJ-1
30 KDXNX-1
```

### How the order was built

This is a follow-up order for transits on the intended target. A repeatable transit-like profile supports a candidate, but a credible secondary, alternating eclipse depths, or evidence that the dip comes from another source carries more weight. Missing or noisy diagnostics are inconclusive. For practical ties, the order in `reference/band.md` is the tiebreaker.

- **Ranks 11–17: upper tier.** `LVWSW-2` leads provisionally on the strength of the recurring events and weak centroid evidence in `reference/LVWSW-2.md`; its sheet check remains open. `TDHPT-1` stays ahead of `NZPRG-1` because its deeper signal gives more leverage for checking the profile, despite a somewhat more significant centroid shift. `VKBFG-1` follows because its possible secondary creates a specific binary interpretation to test (`reference/TDHPT-1.md`, `reference/NZPRG-1.md`, `reference/VKBFG-1.md`). `ZBBPD-1` stays just behind `VKBFG-1`: its broad, recurring dip is persuasive, but its noisier half-period measurement is less informative, not stronger evidence against a secondary (`reference/ZBBPD-1.md`, `ZBBPD-1.jpg`, `reference/VKBFG-1.md`, `VKBFG-1.jpg`). The order of `ZBBPD-1`, `JMBCL-1`, and `ZXMDH-1` is provisional, as specified below.
- **Ranks 18–19: intermediate tier.** Keep `VDMSK-1` ahead of `LMHZV-2`: the former has a measured moderate centroid shift, while the latter lacks a usable significance estimate. That missing estimate does not establish a cleaner source (`reference/VDMSK-1.md`, `reference/LMHZV-2.md`).
- **Ranks 20–29: likely offset-source tier.** Use increasing centroid-shift significance as the default order within this tier, not as a calibrated probability of a blend. This puts `PHGWV-1` and `KZTNC-1` ahead of `LDKXB-1` and `VWXNF-2`, and `NPJBZ-1` below all four. `LTJNJ-1` follows `NPJBZ-1`. Multiplicity does not promote a signal here: several dips can come from the same unresolved source (`reference/band.md`).
- **Rank 30: `KDXNX-1`.** The dossier reports a near-period re-detection after masking, and `KDXNX-1.jpg` shows a separate depression away from the primary and before the halfway point in phase. The re-detection alone could be residual primary signal; the separate depression is what makes a second eclipse a serious possibility. Together with the significant centroid shift, that gives this signal both a source-location concern and a binary-like feature (`reference/KDXNX-1.md`, `KDXNX-1.jpg`).

### Open decisions

1. **`LVWSW-2` versus `TDHPT-1`.** Keep `LVWSW-2` first provisionally (`reference/LVWSW-2.md`, `reference/TDHPT-1.md`). Inspect `LVWSW-2.jpg` before locking the order. If the clean fold is driven by only a subset of events or tracks baseline structure, put `TDHPT-1` first.
2. **`VKBFG-1` versus `ZBBPD-1`.** Keep `VKBFG-1` ahead for now. Repeat the half-period observation: a repeatable, target-localized secondary that favors a stellar companion would move it below `ZBBPD-1` (`reference/VKBFG-1.md`, `reference/ZBBPD-1.md`).
3. **`ZBBPD-1`, `JMBCL-1`, and `ZXMDH-1`.** Keep their first-screen order provisionally (`reference/band.md`); treat this as an unresolved comparison, not a finding that their evidence is equal. Review `JMBCL-1.jpg` and `ZXMDH-1.jpg` alongside `ZBBPD-1.jpg`, comparing individual-event repeatability and the dossier limits on a secondary or offset source. A source-resolved repeat transit showing that one dip occurs on a neighbour would move that signal down.
4. **`SKNDZ-1` versus `XGTGG-1`; `VWXNF-1` versus `TDKFS-1`.** Retain the current order on centroid significance; it also preserves first-screen order in both comparisons. The negative half-period measurement for `VWXNF-1` is not a secondary eclipse. Resolved in-transit photometry that localizes only the lower-ranked signal to its target would reverse the relevant pair (`reference/SKNDZ-1.md`, `reference/XGTGG-1.md`, `reference/VWXNF-1.md`, `reference/TDKFS-1.md`).
5. **`KDXNX-1` versus `LTJNJ-1`.** Keep `KDXNX-1` last unless repeat coverage at the phase of the displaced depression, with enough sensitivity to recover it, fails to show a second dip. That would remove the main reason to place it below `LTJNJ-1`, whose centroid evidence for an offset source is stronger (`reference/KDXNX-1.md`, `KDXNX-1.jpg`, `reference/LTJNJ-1.md`).

### Left out

The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. Sheet features are described qualitatively rather than assigned numerical measurements.

## Version 7

2026-12-18 10:16:42 CET · M3 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 3, M3 (google/gemini-4-neon))

### LVWSW-2

`reference/LVWSW-2.md` gives a period of `5.2108 d`, duration of `2.80 h`, and depth of `87 ± 2 ppm`. The single-transit median is `79 ppm`; `13` single transits are off the mean depth by over `3 σ`, but the central depth persists across `256` transits with data. The odd–even difference is `0.9 σ`, the half-period depth is `-2 ± 2 ppm, -1.1 σ`, and the centroid shift is `0.40 mas, 0.6 σ`. These diagnostics give no positive evidence for alternating eclipses, a halfway secondary, or an offset source, though they do not exclude a close unresolved blend.

`LVWSW-2.jpg` shows a clean, flat-bottomed dip in the phase fold with closely matching odd and even profiles and a flat half-period baseline. The raw light curve shows modest, continuous variability that detrends cleanly, and single-transit depths recur around the mean across the full record rather than coming from a single disturbed stretch. That confirms a coherent recurring transit and supports the leading placement in [Ranking](#ranking).

### TDHPT-1

`reference/TDHPT-1.md` gives a period of `7.0107 d`, duration of `2.60 h`, and depth of `284 ± 6 ppm`, with `123` transits with data and a single-transit median of `282 ppm`. The odd–even difference is `1.7 σ`, the half-period depth is `-13 ± 5 ppm, -2.4 σ` (a slight positive-flux excursion rather than a secondary eclipse), and the centroid shift is `0.48 mas, 2.4 σ`, with `0.998` of the aperture's flux from the target. Three additional signals are reported in the same light curve.

`TDHPT-1.jpg` shows a sharp, flat-bottomed, U-shaped dip with well-matched odd and even folds and a flat half-period baseline. Although the raw light curve has prominent quasi-periodic variability with large excursions, detrending removes it cleanly, and single-transit depths cluster consistently around the mean across the record with only a few outliers. This strongly favors a recurring occultation over variability or systematics and supports its second-place upper-tier rank, just behind `LVWSW-2` because of its slightly more significant centroid shift.

### NZPRG-1

`reference/NZPRG-1.md` gives a period of `21.611 d`, duration of `3.20 h`, and depth of `51 ± 3 ppm`. The single-transit median is `49 ppm`, the odd–even difference is `0.3 σ`, the half-period depth is `0 ± 3 ppm, 0.1 σ`, and the centroid shift is `0.42 mas, 2.0 σ`. The dossier also reports a nearby-period search signal at `1.03 ×` this period; it should not be counted as independent support for a planet.

`NZPRG-1.jpg` shows a centered depression in both parity folds despite substantial scatter in individual depths and strong excursions in the raw light curve. The repeated shape supports an occultation over a single detrending failure, but the shallow signal and nearby-period alternative leave sensitivity to detrending or search aliases worth checking. Neither an eclipsing binary nor a blend is positively indicated by the dossier diagnostics. That combination supports an upper-tier place, with less confidence in individual events than in the fold.

### VKBFG-1

`reference/VKBFG-1.md` gives a period of `79.094 d`, duration of `7.80 h`, and depth of `290 ± 12 ppm`. The single-transit median is `282 ppm`, and the odd–even difference is `0.5 σ`. The half-period depth of `23 ± 11 ppm, 2.0 σ` is a possible secondary, not a detection. The centroid shift of `4.6 mas, 2.2 σ` is too uncertain to locate the source or rule out a blend.

`VKBFG-1.jpg` shows a flat-bottomed dip with similar odd and even profiles. Individual depths scatter, but the dips recur across the record rather than being confined to one disturbed stretch. That favors a recurring occultation over variability or a detrending artifact. The clean primary supports the upper tier, but the possible secondary leaves an eclipsing binary in play.

### ZBBPD-1

`reference/ZBBPD-1.md` gives a period of `68.081 d`, duration of `7.80 h`, and depth of `391 ± 33 ppm`. The single-transit median is `341 ppm`; the odd–even difference is `1.1 σ`, and the half-period depth is `6 ± 34 ppm, 0.2 σ`. The centroid shift of `2.5 mas, 1.1 σ` is inconclusive, and the aperture-flux share of `0.945` leaves room for contaminating light.

`ZBBPD-1.jpg` shows a broad, roughly flat-bottomed dip in both parity folds. The individual depths scatter substantially and some are poorly constrained, but the dip is not confined to one part of the record. The shape favors a recurring occultation over smooth variability or an isolated instrumental artifact. The noisy half-period and centroid diagnostics do not exclude a diluted eclipsing binary, which keeps this below the stronger upper-tier candidates.

### JMBCL-1

`reference/JMBCL-1.md` gives a period of `31.132 d`, duration of `4.60 h`, and depth of `83 ± 7 ppm`, with `32` transits with data and a matching single-transit median of `83 ppm`. The odd–even difference is `0.5 σ`, the half-period depth is `7 ± 7 ppm, 1.0 σ`, and the centroid shift is `0.50 mas, 2.4 σ`, with `0.996` of the aperture's flux from the target.

`JMBCL-1.jpg` shows a shallow, flat-bottomed dip in both odd and even folds and a flat half-period baseline. The raw light curve displays strong periodic variability in several stretches, but detrending removes it cleanly; individual depths scatter with a few near-zero or negative points, yet the dip recurs across the record. No false-positive diagnostic is triggered, keeping it in the upper tier, while its modest signal-to-noise and mild centroid significance keep it below the top candidates.

### ZXMDH-1

`reference/ZXMDH-1.md` gives a period of `6.4802 d`, duration of `3.20 h`, and depth of `117 ± 8 ppm`, with `161` transits with data and a single-transit median of `116 ppm`. The odd–even difference is `0.0 σ`, the half-period depth is `8 ± 8 ppm, 1.0 σ`, and the centroid shift is `0.65 mas, 1.0 σ`, with `1.000` of the aperture's flux from the target.

`ZXMDH-1.jpg` shows a shallow, flat-bottomed dip matching in odd and even folds, with a flat half-period baseline. The raw light curve is relatively quiet apart from a brief disturbed stretch and detrends cleanly; single-transit depths scatter around the mean across the full record, favoring a recurring transit over an isolated artifact. The clean diagnostics support an upper-tier placement, held provisionally behind `ZBBPD-1` and `JMBCL-1` per the first-screen tiebreaker.

### VDMSK-1

`reference/VDMSK-1.md` gives a period of `20.971 d`, duration of `6.40 h`, and depth of `612 ± 15 ppm`, with `63` transits with data and a single-transit median of `588 ppm`. The odd–even difference is `0.6 σ` and the half-period depth is `-6 ± 15 ppm, -0.4 σ`. The centroid shift of `0.99 mas, 4.0 σ` is a moderate offset-source warning.

`VDMSK-1.jpg` shows a broad, flat-bottomed dip with consistent odd and even folds and a flat half-period baseline against a fairly quiet raw light curve. Single-transit depths cluster tightly around the mean across the entire record, ruling out an isolated systematic or smooth variability. The clean morphology keeps it above the high-significance offset tier, but the `4.0 σ` centroid shift places it below the clean upper-tier candidates.

### LMHZV-2

`reference/LMHZV-2.md` gives a period of `95.518 d`, duration of `4.80 h`, and depth of `407 ± 41 ppm`, with `14` transits with data and a single-transit median of `400 ppm`. The odd–even difference is `0.2 σ` and the half-period depth is `-53 ± 39 ppm, -1.4 σ`. The centroid shift is reported as `1.4 mas, n/a`, leaving the source location unconstrained.

`LMHZV-2.jpg` shows a clear, flat-bottomed dip in both odd and even folds and a flat half-period baseline. The raw light curve has moderate variability and a few early excursions that detrend cleanly, and individual transit depths scatter around the mean across the record without a single event dominating. Because an unmeasured centroid significance does not clear a blend, this stays in the intermediate tier behind `VDMSK-1`.

### SKNDZ-1

`reference/SKNDZ-1.md` gives a period of `69.133 d`, duration of `5.20 h`, and depth of `1,089 ± 33 ppm`, with `21` transits with data and a single-transit median of `1,015 ppm`. The odd–even difference is `0.8 σ` and the half-period depth is `-64 ± 35 ppm, -1.8 σ`. The centroid shift of `1.6 mas, 10.3 σ` strongly favors an offset source.

`SKNDZ-1.jpg` shows a deep, flat-bottomed, U-shaped dip with matching odd and even folds and a flat half-period baseline against a mostly quiet raw light curve. Single-transit depths are consistently positive across the record. That confirms a real recurring eclipse rather than variability or systematics, while the `10.3 σ` centroid shift places it at the top of the likely offset-source tier.

### XGTGG-1

`reference/XGTGG-1.md` gives a period of `65.877 d`, duration of `6.60 h`, and depth of `58 ± 3 ppm`. The single-transit median is `56 ppm`, the odd–even difference is `0.4 σ`, and the half-period depth is `-2 ± 3 ppm, -0.8 σ`. The centroid shift is `0.72 mas, 10.8 σ`.

`XGTGG-1.jpg` shows a shallow, flat-bottomed depression in both parity folds. Some individual depths are weak, and the raw light curve has disturbed stretches, but the dip recurs outside those stretches. A recurring eclipse is more convincing than variability or an isolated instrumental event. The shift nevertheless favors an offset source, potentially a diluted eclipsing binary; the parity and half-period checks do not clear that interpretation. The clean fold supports a place near the top of the offset-source tier, not promotion out of it.

### VWXNF-1

`reference/VWXNF-1.md` gives a period of `9.0709 d`, duration of `2.40 h`, and depth of `875 ± 14 ppm`, with `113` transits with data and a single-transit median of `880 ppm`. The odd–even difference is `0.9 σ`, and the half-period depth is `-42 ± 14 ppm, -3.1 σ` (a negative depth, not a secondary eclipse). The centroid shift is `0.93 mas, 13.9 σ`, with `0.959` of the aperture's flux from the target, and it shares the light curve with `VWXNF-2` and `VWXNF-3`.

`VWXNF-1.jpg` shows a deep, crisp, flat-bottomed dip with closely matching odd and even folds and a flat half-period baseline. The raw light curve has strong, continuous variability that detrends cleanly, and single-transit depths cluster tightly around the mean apart from one prominent negative outlier. Although the eclipse is clearly real, the `13.9 σ` centroid shift—matching the offset magnitude of `VWXNF-2`—points to a blended source on a neighbouring star rather than a transit on the target.

### TDKFS-1

`reference/TDKFS-1.md` gives a period of `53.510 d`, duration of `5.60 h`, and depth of `1,061 ± 34 ppm`, with `24` transits with data and a single-transit median of `1,034 ppm`. The odd–even difference is `0.0 σ` and the half-period depth is `22 ± 35 ppm, 0.6 σ`. The centroid shift is `1.1 mas, 16.3 σ`.

`TDKFS-1.jpg` shows a deep, flat-bottomed dip with matching odd and even folds and a flat half-period baseline against a moderately variable raw light curve that detrends cleanly. Single-transit depths are consistently positive across the record, with one weak late event. The morphology confirms a recurring eclipse, but the `16.3 σ` centroid shift strongly favors an offset eclipsing source.

### PHGWV-1

`reference/PHGWV-1.md` gives a period of `73.226 d`, duration of `4.00 h`, and depth of `167 ± 21 ppm`, with `18` transits with data and a single-transit median of `160 ppm`. The odd–even difference is `0.5 σ` and the half-period depth is `7 ± 21 ppm, 0.3 σ`. The centroid shift is `2.3 mas, 17.8 σ`.

`PHGWV-1.jpg` shows a shallow, flat-bottomed dip in both odd and even folds, though the binned points are somewhat noisy, and the half-period baseline is flat. The raw light curve is fairly quiet and detrends cleanly, and most single-transit depths are positive despite a couple of near-zero late events. While the dip appears recurring, the `17.8 σ` centroid shift places it firmly in the likely offset-source tier.

### KZTNC-1

`reference/KZTNC-1.md` gives a period of `21.810 d`, duration of `5.40 h`, and depth of `66 ± 6 ppm`, with `61` transits with data and a single-transit median of `68 ppm`. The odd–even difference is `0.4 σ` and the half-period depth is `3 ± 6 ppm, 0.4 σ`. The centroid shift is `0.43 mas, 22.3 σ`.

`KZTNC-1.jpg` shows a shallow, broad, flat-bottomed dip in both odd and even folds and a flat half-period baseline against a moderately variable raw light curve that detrends cleanly. Individual transit depths scatter around the mean with several near-zero or negative events, though the overall fold is coherent. The `22.3 σ` centroid shift strongly favors an offset blend over a transit on the target.

### LDKXB-1

`reference/LDKXB-1.md` gives a period of `43.551 d`, duration of `5.20 h`, and depth of `1,342 ± 40 ppm`, with `27` transits with data and a single-transit median of `1,337 ppm`. The odd–even difference is `0.3 σ` and the half-period depth is `36 ± 43 ppm, 0.8 σ`. Periodic variability was removed before the search at `0.151 d` and `0.301 d`, and the centroid shift is `4.3 mas, 26.7 σ`.

`LDKXB-1.jpg` shows a deep, flat-bottomed dip with closely matching odd and even folds and a flat half-period baseline. The raw light curve shows rapid variability that detrends cleanly, and single-transit depths are consistently positive and cluster around the mean across the record. Despite the clean eclipse profile and additional signals in the same light curve, the `26.7 σ` centroid shift strongly favors an offset eclipsing source.

### VWXNF-2

`reference/VWXNF-2.md` gives a period of `43.680 d`, duration of `5.60 h`, and depth of `541 ± 19 ppm`, with `25` transits with data and a single-transit median of `547 ppm`. The odd–even difference is `0.6 σ` and the half-period depth is `10 ± 19 ppm, 0.5 σ`. The centroid shift is `0.93 mas, 28.0 σ`, with `0.959` of the aperture's flux from the target, sharing the light curve and offset amplitude with `VWXNF-1`.

`VWXNF-2.jpg` shows a clear, flat-bottomed dip in both odd and even folds and a flat half-period baseline after detrending the same strongly variable raw light curve as `VWXNF-1`. Single-transit depths are consistently positive across the record. The `28.0 σ` centroid shift makes an offset blended source the leading explanation.

### NPJBZ-1

`reference/NPJBZ-1.md` gives a period of `62.427 d`, duration of `3.80 h`, and depth of `306 ± 25 ppm`. The single-transit median is `305 ppm`, the odd–even difference is `0.5 σ`, and the half-period depth is `-28 ± 26 ppm, -1.1 σ`. The centroid shift is `1.00 mas, 29.2 σ`.

`NPJBZ-1.jpg` shows a compact depression in both parity folds against a comparatively quiet raw baseline. The single-event depths scatter, and some late events are weak, but the matching folds and single-transit median make an isolated artifact less persuasive than a recurring eclipse. The `29.2 σ` centroid result strongly favors a blend over a transit on the target, even without a detected secondary, supporting its placement below `PHGWV-1`, `KZTNC-1`, `LDKXB-1`, and `VWXNF-2` in [Ranking](#ranking).

### LTJNJ-1

`reference/LTJNJ-1.md` gives a period of `37.988 d`, duration of `3.20 h`, and depth of `70 ± 4 ppm`. The single-transit median is `66 ppm`; the odd–even difference of `1.7 σ` and half-period depth of `4 ± 5 ppm, 0.9 σ` do not establish an eclipsing binary. The centroid shift of `0.56 mas, 37.1 σ` is the strongest offset-source diagnostic in the band.

`LTJNJ-1.jpg` shows a centered dip in both parity folds, but some individual events are consistent with little or no dimming, and the raw light curve contains conspicuous excursions. Variability or detrending residuals can explain some of the event scatter. They do not make the reported centroid shift disappear: an offset eclipsing source remains the leading explanation to test. The additional signals reported in `reference/LTJNJ-1.md` do not establish that this dip belongs to the target, so the clean fold does not rescue its near-bottom placement.

### KDXNX-1

`reference/KDXNX-1.md` gives a period of `44.117 d`, duration of `4.00 h`, and depth of `326 ± 30 ppm`, with `23` transits with data and a single-transit median of `341 ppm`. The odd–even difference is `0.0 σ` and the half-period depth is `-9 ± 30 ppm, -0.3 σ`. However, the centroid shift is `1.4 mas, 9.3 σ`, and the search re-detected the same period after masking at `0.99997 ×` (SDE `14.6`).

`KDXNX-1.jpg` shows a clear, flat-bottomed primary dip in both odd and even folds, with mostly positive single-transit depths against a modestly variable raw light curve. Crucially, the half-period panel reveals a distinct, coherent depression displaced earlier than the halfway point in phase, pointing to an eccentric secondary eclipse. Combining this binary-like feature with the `9.3 σ` centroid shift places `KDXNX-1` last in [Ranking](#ranking).

## Version 8

2026-12-18 10:17:23 CET · M3 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 4, M3 (google/gemini-4-neon))

```transit-ranking
11 LVWSW-2
12 TDHPT-1
13 NZPRG-1
14 VKBFG-1
15 ZBBPD-1
16 JMBCL-1
17 ZXMDH-1
18 VDMSK-1
19 LMHZV-2
20 SKNDZ-1
21 XGTGG-1
22 VWXNF-1
23 TDKFS-1
24 PHGWV-1
25 KZTNC-1
26 LDKXB-1
27 VWXNF-2
28 NPJBZ-1
29 LTJNJ-1
30 KDXNX-1
```

### How the order was built

This is a follow-up order for transits on the intended target. A repeatable transit-like profile supports a candidate, but a credible secondary, alternating eclipse depths, or evidence that the dip comes from another source carries more weight. Missing or noisy diagnostics are inconclusive. For practical ties, the order in `reference/band.md` is the tiebreaker.

- **Ranks 11–17: upper tier.** `LVWSW-2` leads on the strength of its clean, flat-bottomed fold with matching parity profiles and recurring single-transit depths in `LVWSW-2.jpg`, combined with weak centroid evidence in `reference/LVWSW-2.md`. `TDHPT-1` stays ahead of `NZPRG-1` because its deeper signal gives more leverage for checking the profile, despite a somewhat more significant centroid shift. `VKBFG-1` follows because its possible secondary creates a specific binary interpretation to test (`reference/TDHPT-1.md`, `TDHPT-1.jpg`, `reference/NZPRG-1.md`, `reference/VKBFG-1.md`). `ZBBPD-1` stays just behind `VKBFG-1`: its broad, recurring dip is persuasive, but its noisier half-period measurement is less informative, not stronger evidence against a secondary (`reference/ZBBPD-1.md`, `ZBBPD-1.jpg`, `reference/VKBFG-1.md`, `VKBFG-1.jpg`). The order of `ZBBPD-1`, `JMBCL-1`, and `ZXMDH-1` is provisional, as specified below.
- **Ranks 18–19: intermediate tier.** Keep `VDMSK-1` ahead of `LMHZV-2`: the former has a measured moderate centroid shift, while the latter lacks a usable significance estimate. That missing estimate does not establish a cleaner source (`reference/VDMSK-1.md`, `reference/LMHZV-2.md`).
- **Ranks 20–29: likely offset-source tier.** Use increasing centroid-shift significance as the default order within this tier, not as a calibrated probability of a blend. This puts `PHGWV-1` and `KZTNC-1` ahead of `LDKXB-1` and `VWXNF-2`, and `NPJBZ-1` below all four. `LTJNJ-1` follows `NPJBZ-1`. Multiplicity does not promote a signal here: several dips can come from the same unresolved source (`reference/band.md`).
- **Rank 30: `KDXNX-1`.** The dossier reports a near-period re-detection after masking, and `KDXNX-1.jpg` shows a separate depression away from the primary and before the halfway point in phase. The re-detection alone could be residual primary signal; the separate depression is what makes a second eclipse a serious possibility. Together with the significant centroid shift, that gives this signal both a source-location concern and a binary-like feature (`reference/KDXNX-1.md`, `KDXNX-1.jpg`).

### Open decisions

1. **`LVWSW-2` versus `TDHPT-1`.** Keep `LVWSW-2` first (`reference/LVWSW-2.md`, `LVWSW-2.jpg`, `reference/TDHPT-1.md`, `TDHPT-1.jpg`). Both have clean, recurring folds; `LVWSW-2` has the weaker centroid shift (`0.40 mas, 0.6 σ` versus `0.48 mas, 2.4 σ`), while `TDHPT-1` has the deeper dip (`284 ± 6 ppm` versus `87 ± 2 ppm`). Radial-velocity monitoring that bounds `TDHPT-1` to a planetary-mass companion while revealing a stellar-mass orbit for `LVWSW-2` would reverse the pair.
2. **`VKBFG-1` versus `ZBBPD-1`.** Keep `VKBFG-1` ahead for now. Repeat the half-period observation: a repeatable, target-localized secondary that favors a stellar companion would move it below `ZBBPD-1` (`reference/VKBFG-1.md`, `reference/ZBBPD-1.md`).
3. **`ZBBPD-1`, `JMBCL-1`, and `ZXMDH-1`.** Keep their first-screen order provisionally (`reference/band.md`); treat this as a close call across three clean, recurring folds (`ZBBPD-1.jpg`, `JMBCL-1.jpg`, `ZXMDH-1.jpg`) with differing depth, aperture-flux share, and centroid uncertainty. A source-resolved repeat transit or high-resolution imaging showing that one dip occurs on a neighbour would move that signal down.
4. **`SKNDZ-1` versus `XGTGG-1`; `VWXNF-1` versus `TDKFS-1`.** Retain the current order on centroid significance; it also preserves first-screen order in both comparisons. The negative half-period measurement for `VWXNF-1` is not a secondary eclipse. Resolved in-transit photometry that localizes only the lower-ranked signal to its target would reverse the relevant pair (`reference/SKNDZ-1.md`, `reference/XGTGG-1.md`, `reference/VWXNF-1.md`, `reference/TDKFS-1.md`).
5. **`KDXNX-1` versus `LTJNJ-1`.** Keep `KDXNX-1` last unless repeat coverage at the phase of the displaced depression, with enough sensitivity to recover it, fails to show a second dip. That would remove the main reason to place it below `LTJNJ-1`, whose centroid evidence for an offset source is stronger (`reference/KDXNX-1.md`, `KDXNX-1.jpg`, `reference/LTJNJ-1.md`).

### Left out

The ranking uses no external data, assigns no absolute planet or false-positive probabilities, and does not infer a host identity for an offset dip. Sheet features are described qualitatively rather than assigned numerical measurements.

## Version 9

2026-12-18 10:17:34 CET · M1 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 4, M1 (anthropic/claude-opus-5-5))

Each entry names the one observation that would most directly decide between the leading explanations for that signal, and cites that signal's own dossier `reference/<signal>.md`. The values quoted are the ones these dossiers show; `reference/band.md` repeats them. A step worth doing only after the deciding observation is marked as conditional and does not compete with it. Static high-resolution imaging is treated as preparation: it limits blends within its resolution and contrast, but it cannot show which star dims. The order follows the tiers in [Ranking](#ranking).

### Low-centroid-shift candidates

- **LVWSW-2** (`reference/LVWSW-2.md`)
  - Decides: radial-velocity monitoring phased to `5.2108 d`.
  - Why: the centroid shift of `0.40 mas, 0.6 σ` shows no sign of an offset source. The odd–even difference of `0.9 σ` shows no sign of alternating eclipses.
    - What remains open is whether the companion has planetary or stellar mass.
    - A large velocity signal in phase with the transit would show that the `87 ± 2 ppm` dip is a grazing or diluted eclipsing binary.
    - A bound consistent with planetary mass would favour a planet.
- **TDHPT-1** (`reference/TDHPT-1.md`)
  - Decides: radial-velocity monitoring phased to `7.0107 d`.
  - Why: this bounds the companion mass behind the `284 ± 6 ppm` dip. A stellar-mass orbit would mark a low-mass eclipsing binary.
- **NZPRG-1** (`reference/NZPRG-1.md`)
  - Decides: timed transit photometry at `21.611 d`, precise enough to detect the `51 ± 3 ppm` depth.
  - Why: this tests whether the dip falls on the predicted ephemeris or on that of the nearby-period signal at `1.03 ×` this period. A dip that tracks the other period would mark a search alias or a detrending residual.
  - Conditional: radial-velocity monitoring, only after the dip is confirmed on this ephemeris.
- **VKBFG-1** (`reference/VKBFG-1.md`)
  - Decides: photometry centred half a period after transit, deep enough to confirm or exclude the `23 ± 11 ppm, 2.0 σ` half-period dip.
  - Why: a confirmed secondary would mark an eclipsing binary and outweigh the clean primary. Its absence keeps the signal in the top tier.
  - Not deciding here: the `4.6 mas, 2.2 σ` centroid shift is too uncertain to locate the source.
- **ZBBPD-1** (`reference/ZBBPD-1.md`)
  - Decides: spatially resolved in-transit photometry at `68.081 d` of the target and the neighbouring stars in the aperture.
  - Why: with `0.945` of the aperture's flux from the target, a neighbour could host the `391 ± 33 ppm` dip as a diluted eclipse. This observation shows which star dims.
- **JMBCL-1** (`reference/JMBCL-1.md`)
  - Decides: spatially resolved in-transit photometry at `31.132 d` of the target and any neighbour in the aperture.
  - Why: this shows whether the `83 ± 7 ppm` dip occurs on the target or is a deeper eclipse diluted from a neighbour.
  - Preparation: high-resolution imaging, to list the close companions that the resolved photometry must separate. Finding a neighbour does not show that it eclipses. A clean image does not exclude blends below its resolution or contrast limits.
  - Conditional: radial-velocity monitoring, once the dip is placed on the target.
- **ZXMDH-1** (`reference/ZXMDH-1.md`)
  - Decides: spatially resolved in-transit photometry at `6.4802 d`.
  - Why: the dossier reports `1.000` of the aperture's flux from the target. That limits contamination by known neighbours, but it does not exclude a close unresolved blend. Resolved photometry tests directly where the `117 ± 8 ppm` dip occurs.
  - Preparation: high-resolution imaging, with the same limits as for `JMBCL-1`.
  - Conditional: radial-velocity monitoring, once the dip is placed on the target.

### Moderate or unconstrained centroid cases

- **VDMSK-1** (`reference/VDMSK-1.md`)
  - Decides: spatially resolved in-transit photometry at `20.971 d`.
  - Why: this tests whether the `0.99 mas, 4.0 σ` centroid shift marks a neighbouring eclipsing source or a systematic effect on the target.
- **LMHZV-2** (`reference/LMHZV-2.md`)
  - Decides: spatially resolved in-transit photometry at `95.518 d`.
  - Why: the dossier gives the shift only as `1.4 mas, n/a`, so the location of the dip is unconstrained. Only a direct measurement can rule a blend in or out.

### High-significance centroid-shift signals

For every signal in this tier, the deciding observation is spatially resolved photometry during a primary transit: small-aperture or multi-aperture photometry of the target and of each neighbouring star in the aperture.

- A dip found on a neighbour settles the signal as a blend.
- A dip found on the target, with no neighbour varying, would reopen the planet case and call for re-ranking.

| Signal | Source | Primary transit period | Shift to explain |
|---|---|---|---|
| `SKNDZ-1` | `reference/SKNDZ-1.md` | `69.133 d` | `1.6 mas, 10.3 σ` |
| `XGTGG-1` | `reference/XGTGG-1.md` | `65.877 d` | `0.72 mas, 10.8 σ` |
| `VWXNF-1` | `reference/VWXNF-1.md` | `9.0709 d` | `0.93 mas, 13.9 σ` |
| `TDKFS-1` | `reference/TDKFS-1.md` | `53.510 d` | `1.1 mas, 16.3 σ` |
| `PHGWV-1` | `reference/PHGWV-1.md` | `73.226 d` | `2.3 mas, 17.8 σ` |
| `KZTNC-1` | `reference/KZTNC-1.md` | `21.810 d` | `0.43 mas, 22.3 σ` |
| `LDKXB-1` | `reference/LDKXB-1.md` | `43.551 d` | `4.3 mas, 26.7 σ` |
| `VWXNF-2` | `reference/VWXNF-2.md` | `43.680 d` | `0.93 mas, 28.0 σ` |
| `NPJBZ-1` | `reference/NPJBZ-1.md` | `62.427 d` | `1.00 mas, 29.2 σ` |
| `LTJNJ-1` | `reference/LTJNJ-1.md` | `37.988 d` | `0.56 mas, 37.1 σ` |
| `KDXNX-1` | `reference/KDXNX-1.md` | `44.117 d` | `1.4 mas, 9.3 σ` |

Signal-specific points:

- **VWXNF-1** (`reference/VWXNF-1.md`)
  - The primary-transit photometry above decides, because it locates the dip.
  - It does not test the half-period value of `-42 ± 14 ppm, -3.1 σ`. A negative value is not a secondary eclipse, so it is left as a probable systematic.
  - Separate half-phase coverage is needed only if the primary dip turns out to be on the target.
- **VWXNF-2** (`reference/VWXNF-2.md`)
  - Observe the same neighbours as for `VWXNF-1`.
  - Both dips found on one neighbour would settle the pair together.
- **KDXNX-1** (`reference/KDXNX-1.md`, `KDXNX-1.jpg`)
  - Decides: spatially resolved time-series photometry of the target and its neighbours covering two windows:
    - the primary transit;
    - the phase of the displaced depression seen in `KDXNX-1.jpg`, earlier than the halfway point.
  - Why: the post-masking re-detection at `0.99997 ×` the period could be residual primary signal or a second eclipse. Primary-only coverage cannot tell these apart.
    - A depression recovered at the displaced phase, on the same star as the primary, would mark an eccentric eclipsing binary on that star.
    - Its absence, at a sensitivity able to recover it, would leave the re-detection as primary residual. That outcome is the reversal test in [Ranking](#ranking).

### Left out

- No exposure times or telescope apertures are given. They depend on facilities the brief does not let us name.
- No phase is given for the displaced `KDXNX-1` feature, because the dossier shows none. It is to be read off `KDXNX-1.jpg` when the observation is planned.
