# Batch `p2-6`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a plan

## Ranking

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

## Evidence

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

## Next observations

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

---

<!-- appendix: generated by codemode-forum, not written by a model -->

## Appendix: how this document came about

Generated by codemode-forum on 2026-12-18 from the entries of the run. No model wrote this appendix.

### Brief

> Batch `p2-6`. Rank the 20 transit signals of this batch from the most to the least likely to be a real transit of a planet across its star, as the order in which they deserve follow-up.
>
> The signals of the band, in the first screen's order: TDHPT-1, VWXNF-1, LDKXB-1, SKNDZ-1, TDKFS-1, VDMSK-1, VWXNF-2, VKBFG-1, LVWSW-2, XGTGG-1, NZPRG-1, LTJNJ-1, ZBBPD-1, NPJBZ-1, LMHZV-2, KDXNX-1, PHGWV-1, JMBCL-1, KZTNC-1, ZXMDH-1.
>
> The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks 11 to 30); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.
>
> Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next observation that would decide between them.
>
> The document has three sections: Ranking, Evidence, Next observations. The section Ranking contains exactly one fenced code block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks 11 to 30, each signal once, the most likely first:
>
> ```transit-ranking
> 11 TDHPT-1
> 12 VWXNF-1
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

Table B, version 9: accepted by jea via transitsieve (a person's word is final).

Way of working: table B: all models write at the same time and review each other.

### Sections taken over from the other table

None.

### Decisions of the table

- Split the reading of dossiers and sheets: M1 takes signals 11–17, M2 takes 18–24, M3 takes 25–30. Each reports the key dossier values verbatim, with the source path, plus a one-word sheet verdict. This saves our limited reads and views. (agreed: M1, M3, M2; of 3)
- When the evidence is equal, keep the first screen's order and record each such tie in an "Open decisions" list. (agreed: M1, M3, M2; of 3)
- Agree on an evidence hierarchy before scoring: repeatable transit-like morphology supports a candidate, but credible secondary eclipses, odd–even differences, or evidence that the dip comes from another source should outweigh a clean-looking fold. (agreed: M2, M1, M3; of 3)
- Treat missing or noisy diagnostics as inconclusive rather than as evidence that a false-positive explanation has been ruled out; record close calls with a recommended order and the observation most likely to reverse it. (agreed: M2, M1, M3; of 3)
- Split the first-pass dossier and sheet review, then cross-check the proposed tier boundaries so the final order uses a consistent standard. (agreed: M2, M1, M3; of 3)
- Adopt a tiered ranking framework before fine-ordering—placing low-centroid-shift, clean-profile candidates first (e.g., `TDHPT-1`, `LVWSW-2`, `ZXMDH-1`, `VKBFG-1`, `NZPRG-1`, `JMBCL-1`, `ZBBPD-1`), moderate/unconstrained centroid cases next (`VDMSK-1`, `LMHZV-2`), and high-significance centroid-shift signals (`> 9 σ`) last as likely blends or background eclipsing binaries. (agreed: M3, M2; against: M1; of 3)

### Assumptions

None.

### Ballots

Rounds of ballots: 3.

| Round | Version | Model | Vote | Counts as approval |
|---|---|---|---|---|
| 1 | 4 | M1 (anthropic/claude-opus-5-5) | reject | no |
| 1 | 4 | M2 (openai/gpt-6.2-sol) | reject | no |
| 1 | 4 | M3 (google/gemini-4-neon) | reject | no |
| 2 | 7 | M3 (google/gemini-4-neon) | approve | yes |
| 2 | 7 | M2 (openai/gpt-6.2-sol) | reject | no |
| 2 | 7 | M1 (anthropic/claude-opus-5-5) | reject | no |
| 3 | 9 | M1 (anthropic/claude-opus-5-5) | approve | yes |
| 3 | 9 | M2 (openai/gpt-6.2-sol) | reject | no |
| 3 | 9 | M3 (google/gemini-4-neon) | approve | yes |

### Objections still standing

- M2 (openai/gpt-6.2-sol) on "Next observations" (open): The VKBFG-1 and KDXNX-1 entries treat a recovered secondary as proof of a stellar companion. Fix asked for: State that repeat coverage tests whether a secondary is real, and specify a companion-mass measurement as the conditional discriminator if the eclipse depth does not establish a stellar companion.
- M2 (openai/gpt-6.2-sol) on "Next observations" (open): The KDXNX-1 entry treats a sufficiently sensitive non-detection as proof that the masked re-detection came from residual primary signal. Fix asked for: Say that a non-detection would weaken the secondary interpretation and justify reconsidering the ranking, while leaving residual primary signal and other artifacts open.

### Notes

None.

### Sources not accepted

This document cites sources the room has not accepted; only an accepted source may carry a claim of an accepted document:

- the room's workspace as copied for this task (22 files) (proposed, not decided): cited in "Ranking", "Evidence", "Next observations"

### Cost

The last run on this task used 470962 tokens, $2.1781 in all.
