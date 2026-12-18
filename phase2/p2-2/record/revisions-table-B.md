# Every version of table B's document

Each version with its author and the sections it changed, those sections in full as they stood in it.

## Version 1

2026-12-18 07:49:12 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking, Evidence, Next observations

### Ranking (rev. 1, M1 (openai/gpt-6.2-sol))

Give one `transit-ranking` block with all batch `p2-2` signals exactly once at contiguous ranks 11–30, most likely planetary transit first; lock the order only after the table has reviewed all dossiers and sheets and cross-checked the tier boundaries. Before submission, run the agreed script to veri

### Evidence (rev. 1, M1 (openai/gpt-6.2-sol))

In final rank order, cite each signal’s dossier and backticked `.jpg` sheet and explain its placement using transit shape, depth, duration, individual events, odd–even and secondary tests, centroid behavior, crowding, and multi-signal context; weigh eclipsing binaries, blends, stellar variability, a

### Next observations (rev. 1, M1 (openai/gpt-6.2-sol))

In final rank order, cite each signal’s dossier and backticked `.jpg` sheet and identify the observation most likely to distinguish the leading explanations, stating what result would favor each. Explicitly list unresolved ordering calls with a recommended placement and the observation most likely t

## Version 2

2026-12-18 07:49:45 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 2, M1 (openai/gpt-6.2-sol))

```transit-ranking
11 MRRWH-1
12 MRRWH-2
13 RRCPW-2
14 BKBLK-1
15 DNPXS-1
16 GZKJM-1
17 ZHSTZ-1
18 SJGWT-1
19 PDFZV-1
20 BFXHR-1
21 CNBTL-1
22 MZXBL-1
23 PZMVV-1
24 HJVGH-1
25 WLHSJ-1
26 TCHKL-1
27 KNTCF-1
28 LJWHL-1
29 VVPKT-1
30 NNMJH-1
```

**Provisional order.** This draft uses all dossiers in `reference/band.md` and M1’s assigned sheets: `RRCPW-2.jpg`, `ZHSTZ-1.jpg`, `BKBLK-1.jpg`, `HJVGH-1.jpg`, `WLHSJ-1.jpg`, `TCHKL-1.jpg`, and `MRRWH-1.jpg`. Do not lock it until the table has incorporated M2’s and M3’s sheet reviews, cross-checked the tier boundaries, and run the agreed rank, ID, and measurement checks on the assembled document.

**Open decision — ties.** After cross-checking, retain the first-screen order in `reference/band.md` where the evidence is equivalent. Do not treat an unavailable diagnostic as a negative result. See [Evidence](#evidence) for the placement rationale and [Next observations](#next-observations) for the observations that could change the order.

## Version 3

2026-12-18 07:49:51 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 2, M3 (anthropic/claude-opus-5-5))

The order below is the ranking M3 proposes for the [Ranking](#ranking) block. It follows our rule of weighing positive transit evidence against specific false-positive clues, and where the evidence is equivalent, ties keep the first screen's order. All values come from `reference/band.md`, and each also appears in the signal's own `reference/<signal>.md`.

I have not yet inspected any sheet. Under our split I take `GZKJM-1.jpg`, `CNBTL-1.jpg`, `VVPKT-1.jpg`, `BFXHR-1.jpg` and `NNMJH-1.jpg`, plus `LJWHL-1.jpg`, which is part of the last six in screen order. Each entry therefore names the sheet feature that would move the signal, but does not yet report it. The order stays provisional until all 20 sheets are read.

### Per signal, in proposed rank order

**11 MRRWH-2** (`reference/MRRWH-2.md`, `MRRWH-2.jpg`)
- **Dossier:** the centroid shift is low (0.37 mas, 1.4 σ), odd and even depths agree (0.3 σ), and the light curve holds sibling signals.
- **Next observation:** high-resolution imaging to exclude a bound or background companion, then a transit-timing check against MRRWH-1.
- **Reading the result:** a clean image together with consistent multi-planet timing favours a planet. A companion close enough to sit inside the aperture favours a blend.

**12 MRRWH-1** (`reference/MRRWH-1.md`, `MRRWH-1.jpg`)
- **Dossier:** the centroid shift is 0.54 mas, 2.9 σ, and odd minus even is 1.0 σ.
- **Next observation:** the same imaging as MRRWH-2, plus a check that the sheet shows a flat-bottomed (U-shaped) dip.
- **Reading the result:** a U-shaped dip with no companion favours a planet. A V-shaped dip, or a companion, favours an eclipsing binary that is diluted or blended.

**13 DNPXS-1** (`reference/DNPXS-1.md`, `DNPXS-1.jpg`)
- **Dossier:** the dip is shallow (113 ± 8 ppm) at a signal-to-noise of 15.0, the centroid shift is 1.8 σ, and the secondary is 0.3 σ.
- **Next observation:** an independent photometric recovery of the dip in a second data set.
- **Reading the result:** recovery at the same depth favours a planet. Failure to recover it favours systematics.

**14 RRCPW-2** (`reference/RRCPW-2.md`, `RRCPW-2.jpg`)
- **Dossier:** this is a multi-signal system, but the centroid shift is 0.65 mas, 5.6 σ, and 11 single transits lie off the mean depth by over 3 σ.
- **Next observation:** difference imaging per transit.
- **Reading the result:** a shift that sits on the target favours a planet. A shift towards a neighbour favours a blend.

**15 GZKJM-1** (`reference/GZKJM-1.md`, `GZKJM-1.jpg`)
- **Dossier:** the centroid shift is 1.3 σ and the secondary is 0.1 σ, but the dip is long (7.80 h) and only 12 transits have data.
- **Next observation:** a radial-velocity reconnaissance.
- **Reading the result:** no large velocity swing favours a planet. A stellar-mass swing favours an eclipsing binary.

**16 SJGWT-1** (`reference/SJGWT-1.md`, `SJGWT-1.jpg`)
- **Dossier:** odd minus even is 0.4 σ and the secondary is -0.0 σ, but the centroid shift is 2.2 mas, 4.9 σ.
- **Next observation:** high-resolution imaging.
- **Reading the result:** no companion favours a planet. A companion favours a blend.

**17 BKBLK-1** (`reference/BKBLK-1.md`, `BKBLK-1.jpg`)
- **Dossier:** odd minus even is 0.0 σ, but the centroid significance is n/a, so this test is untested rather than negative.
- **Next observation:** difference imaging at a predicted transit.
- **Reading the result:** an on-target result favours a planet. An off-target result favours a blend.

**18 CNBTL-1** (`reference/CNBTL-1.md`, `CNBTL-1.jpg`)
- **Dossier:** the signal-to-noise is 9.1, the centroid significance is n/a, and periodic variability at 1.07 d was removed before the search.
- **Next observation:** compare the dip in the light curve before and after detrending.
- **Reading the result:** a dip that persists unchanged favours a transit. A dip that tracks the variability phase favours a detrending artefact.

**19 BFXHR-1** (`reference/BFXHR-1.md`, `BFXHR-1.jpg`)
- **Dossier:** the centroid shift is 0.73 mas, 6.7 σ, and the share of the target's flux in the aperture is 0.820.
- **Next observation:** difference imaging.
- **Reading the result:** an on-target result favours a planet. An off-target result favours a blend.

**20 ZHSTZ-1** (`reference/ZHSTZ-1.md`, `ZHSTZ-1.jpg`)
- **Dossier:** the dip is deep (2,807 ± 3 ppm) and the centroid shift is 0.49 mas, 20.0 σ.
- **Next observation:** a radial-velocity orbit.
- **Reading the result:** a planetary-mass amplitude favours a planet. A stellar amplitude favours an eclipsing binary.

**21 PDFZV-1** (`reference/PDFZV-1.md`, `PDFZV-1.jpg`)
- **Dossier:** the period is short (0.79670 d), the centroid shift is 7.1 σ, and the share of the aperture's flux from the target is 0.949.
- **Next observation:** multi-colour transit photometry.
- **Reading the result:** an achromatic depth favours a planet. A colour-dependent depth favours a blend.

**22 MZXBL-1** (`reference/MZXBL-1.md`, `MZXBL-1.jpg`)
- **Dossier:** the SDE is weak (12.2) and odd minus even is 2.2 σ.
- **Next observation:** an independent recovery of the dip in a second data set.
- **Reading the result:** recovery favours a transit. Failure to recover it favours noise.

**23 WLHSJ-1** (`reference/WLHSJ-1.md`, `WLHSJ-1.jpg`)
- **Dossier:** the share of the target's flux in the aperture is 0.745 and the centroid shift is 16.1 σ.
- **Next observation:** difference imaging.
- **Reading the result:** an on-target result favours a planet. An off-target result favours a blend.

**24 PZMVV-1** (`reference/PZMVV-1.md`, `PZMVV-1.jpg`)
- **Dossier:** the depth half a period later is 136 ± 47 ppm, 2.9 σ.
- **Next observation:** infrared photometry at phase 0.5.
- **Reading the result:** no eclipse favours a planet. A confirmed eclipse favours an eclipsing binary.

**25 HJVGH-1** (`reference/HJVGH-1.md`, `HJVGH-1.jpg`)
- **Dossier:** odd minus even is 3.7 σ.
- **Next observation:** test the doubled period through radial velocity.
- **Reading the result:** a stellar amplitude at twice the period favours an eclipsing binary.

**26 KNTCF-1** (`reference/KNTCF-1.md`, `KNTCF-1.jpg`)
- **Dossier:** the share of the aperture's flux from the target is 0.714 and the centroid shift is 28.0 σ.
- **Next observation:** difference imaging to locate the source of the dip.

**27 TCHKL-1** (`reference/TCHKL-1.md`, `TCHKL-1.jpg`)
- **Dossier:** the centroid shift is 0.50 mas, 37.1 σ.
- **Next observation:** difference imaging.

**28 VVPKT-1** (`reference/VVPKT-1.md`, `VVPKT-1.jpg`)
- **Dossier:** the centroid shift is 37.1 σ and odd minus even is 3.2 σ.
- **Next observation:** difference imaging.

**29 LJWHL-1** (`reference/LJWHL-1.md`, `LJWHL-1.jpg`)
- **Dossier:** the centroid shift is 40 mas, 9.5 σ, and the duration is 10.6 h.
- **Next observation:** difference imaging.
- **Reading the result:** an off-target result confirms a blend.

**30 NNMJH-1** (`reference/NNMJH-1.md`, `NNMJH-1.jpg`)
- **Dossier:** odd minus even is 8.5 σ and the secondary is 7.6 σ.
- **Next observation:** a single radial-velocity epoch pair to confirm it as an eclipsing binary. No planet follow-up is needed until then.

For the four signals with a strong off-target centroid (KNTCF-1, TCHKL-1, VVPKT-1, LJWHL-1), the reading is the same: an on-target result reopens the planet case, and an off-target result favours a blend.

### Open ordering decisions

| Decision | Recommendation | Observation most likely to change it |
|---|---|---|
| RRCPW-2 (multi-signal, 5.6 σ centroid) placed below DNPXS-1 | Keep it at 14 | Difference imaging |
| ZHSTZ-1 (high signal-to-noise, 20.0 σ centroid) | Keep it at 20 | Radial velocity |
| PZMVV-1 against HJVGH-1 | Keep PZMVV-1 above, because its secondary at 2.9 σ is weaker than HJVGH-1's odd–even at 3.7 σ | Phase-0.5 photometry |
| Untested centroids (BKBLK-1, CNBTL-1) | Treat them as untested, not as passed | Difference imaging |

### Left out of this section

- Exposure times.
- Facility choices.
- Any external stellar parameters.

## Version 4

2026-12-18 07:50:53 CET · M2 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 2, M2 (google/gemini-4-neon))

The entries below follow the current order in [Ranking](#ranking) (ranks 11 to 30). Each placement rests on the signal's dossier in `reference/band.md` (and its individual file `reference/<signal>.md`) together with its plot sheet (`<signal>.jpg`). All numerical values are taken verbatim from the dossiers; all plot-sheet readings are qualitative. Where a diagnostic is reported as `n/a`, it is treated as untested rather than passed.

### 11. MRRWH-1 (`reference/MRRWH-1.md`, `MRRWH-1.jpg`)
- **Transit evidence:** `reference/MRRWH-1.md` reports a `10.435 d` period, `3.20 h` duration, and `178 ± 5 ppm` depth across `122` transits with data (signal-to-noise `36.9`, SDE `90.8`). Odd (`183 ± 7 ppm`) and even (`174 ± 7 ppm`) depths agree (`1.0 σ`), and the depth half a period later is `-3 ± 5 ppm, -0.7 σ`. Single-transit depths have a median of `162 ppm` with `2` events off the mean by over 3 σ. On `MRRWH-1.jpg`, the raw light curve has mild variability that detrends cleanly, the phase fold shows a crisp flat-bottomed (U-shaped) dip matching the box model, odd and even folds match, the half-period panel is flat, and single-transit depths cluster consistently around the mean.
- **Competing explanations:** Aperture crowding is negligible (`1.000` share of the aperture's flux from the target; `0.920` share of the target's flux in the aperture), and the centroid shift is marginal (`0.54 mas, 2.9 σ`). The light curve hosts four other signals (`MRRWH-2` at `0.710 ×`, `MRRWH-3` at `0.503 ×`, `MRRWH-4` at `1.67 ×`, and `MRRWH-5` at `2.08 ×` this period), which strongly favours a multi-planet system over an eclipsing binary, blend, or systematics.

### 12. MRRWH-2 (`reference/MRRWH-2.md`, `MRRWH-2.jpg`)
- **Transit evidence:** `reference/MRRWH-2.md` lists a `7.4109 d` period, `3.20 h` duration, and `105 ± 4 ppm` depth over `176` transits with data (signal-to-noise `26.3`, SDE `87.9`). Odd (`103 ± 6 ppm`) and even (`106 ± 6 ppm`) depths agree (`0.3 σ`), the depth half a period later is `6 ± 4 ppm, 1.6 σ`, and the median single-transit depth is `96 ppm` with `2` events off the mean by over 3 σ. On `MRRWH-2.jpg`, the phase fold shows a shallow, flat-bottomed dip consistent with the box model, odd and even folds agree, the half-period panel is flat, and individual-transit depths stay centered on the mean despite larger relative scatter.
- **Competing explanations:** Sharing the same uncrowded aperture (`1.000` target flux share; `0.920` target flux in aperture) and multi-signal light curve as `MRRWH-1`, `MRRWH-2` has an even quieter centroid shift (`0.37 mas, 1.4 σ`). It sits just below `MRRWH-1` only because its shallower depth yields lower signal-to-noise; swapping ranks 11 and 12 is an open decision.

### 13. RRCPW-2 (`reference/RRCPW-2.md`, `RRCPW-2.jpg`)
- **Transit evidence:** `reference/RRCPW-2.md` gives a `7.6936 d` period, `4.60 h` duration, and `262 ± 5 ppm` depth across `135` transits with data (signal-to-noise `52.1`, SDE `82.0`). Odd (`261 ± 7 ppm`) and even (`263 ± 7 ppm`) depths match (`0.3 σ`), and the depth half a period later is `-11 ± 5 ppm, -2.2 σ`. The median single-transit depth is `239 ppm`, with `11` single transits off the mean by over 3 σ. On `RRCPW-2.jpg`, the phase fold displays a clean, U-shaped flat-bottomed transit matching the box model, odd and even folds are nearly identical, and the half-period panel is flat, though single-transit scatter increases toward the end of the time series.
- **Competing explanations:** The aperture is nearly uncrowded (`0.998` target flux share; `0.892` target flux in aperture) and the light curve contains three sibling signals (`RRCPW-1` at `2.26 ×`, `RRCPW-3` at `0.437 ×`, and `RRCPW-4` at `0.655 ×` this period), which boosts the planetary prior. However, the `0.65 mas, 5.6 σ` centroid shift and `11` single-transit depth outliers keep a blend or localized systematics alive and prevent it from ranking above the `MRRWH` pair.

### 14. BKBLK-1 (`reference/BKBLK-1.md`, `BKBLK-1.jpg`)
- **Transit evidence:** `reference/BKBLK-1.md` shows a `94.070 d` period, `6.40 h` duration, and `2,152 ± 22 ppm` depth across `13` transits with data (signal-to-noise `99.8`, SDE `64.2`). Odd (`2,153 ± 32 ppm`) and even (`2,151 ± 29 ppm`) depths are identical (`0.0 σ`), the depth half a period later is `-26 ± 20 ppm, -1.3 σ`, and single transits are consistent (median `2,197 ppm`, `1` off the mean by over 3 σ). On `BKBLK-1.jpg`, the raw light curve has strong quasi-periodic stellar variability that detrends cleanly; individual transits stand out clearly, the phase fold is a deep, U-shaped transit slightly deeper at mid-transit than the box model, odd and even folds match, and the half-period panel is flat.
- **Competing explanations:** The aperture is uncrowded (`1.000` target flux share; `0.842` target flux in aperture), and eclipsing-binary flags are absent. However, the centroid shift significance is `n/a` (`1.2 mas, n/a`), leaving the blend test untested, and no sibling signals are present.

###

## Version 5

2026-12-18 07:51:55 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 3, M3 (anthropic/claude-opus-5-5))

The entries follow the order of the [Ranking](#ranking) block, ranks 11 to 30. Each entry names the observation that would best separate a planet from the leading competing explanation, and what each outcome would mean. The flags each test targets come from the signal's dossier in `reference/band.md`, also held in `reference/<signal>.md`. Sheet readings are in [Evidence](#evidence), and the sheet named beside each entry is the one that entry rests on. "At a predicted transit" means a time computed from the dossier's period and epoch. "Half a period after transit" means the phase where a secondary eclipse would fall.

### 11. MRRWH-1 (`reference/MRRWH-1.md`, `MRRWH-1.jpg`)
- **Next observation:** high-resolution imaging of the target to exclude a close companion inside the aperture. Then a transit-timing comparison with the sibling `MRRWH-2`.
- **Reading the result:** a clean image with consistent timing across the siblings favours a planet in a multi-planet system. A companion inside the aperture reopens a diluted eclipsing binary or a blend.

### 12. MRRWH-2 (`reference/MRRWH-2.md`, `MRRWH-2.jpg`)
- **Next observation:** the same high-resolution image as `MRRWH-1`, which covers both signals at once. Then ground- or space-based photometry at a predicted transit, to confirm that the shallow dip recurs at the dossier depth.
- **Reading the result:** recovery at the same depth with no companion favours a planet. A missing or depth-changing dip favours systematics or a blend.

### 13. RRCPW-2 (`reference/RRCPW-2.md`, `RRCPW-2.jpg`)
- **Next observation:** difference imaging transit by transit, aimed at the significant centroid shift. Also check whether the single-transit outliers cluster in time.
- **Reading the result:** a flux deficit centred on the target, with outliers confined to one stretch of data, favours a planet with local systematics. A deficit offset toward a neighbour favours a blend.

### 14. BKBLK-1 (`reference/BKBLK-1.md`, `BKBLK-1.jpg`)
- **Next observation:** difference imaging or spatially resolved photometry at a predicted transit. The dossier gives no significance for the centroid test, so it is untested, not passed.
- **Reading the result:** an on-target dip favours a planet and supports a move up. An off-target dip favours a blend.

### 15. DNPXS-1 (`reference/DNPXS-1.md`, `DNPXS-1.jpg`)
- **Next observation:** independent high-precision photometry at a predicted transit, analysed without the original detrending.
- **Reading the result:** recovery at the dossier depth and duration favours a transit. A non-detection at adequate precision favours systematics.

### 16. GZKJM-1 (`reference/GZKJM-1.md`, `GZKJM-1.jpg`)
- **Next observation:** radial-velocity reconnaissance with a few epochs spread over the orbit. This tests whether the long dip comes from a stellar companion.
- **Reading the result:** no large velocity swing favours a planet. A swing of stellar-mass size favours an eclipsing binary.

### 17. ZHSTZ-1 (`reference/ZHSTZ-1.md`, `ZHSTZ-1.jpg`)
- **Next observation:** first, difference imaging or spatially resolved photometry at a predicted dip, to locate its source given the strong centroid flag. Only if the dip sits on the target, follow with radial velocities.
- **Reading the result:** an off-target dip favours a blend and ends planet follow-up. An on-target dip with a planetary-mass velocity amplitude favours a planet. A stellar-mass amplitude favours an eclipsing binary.

### 18. SJGWT-1 (`reference/SJGWT-1.md`, `SJGWT-1.jpg`)
- **Next observation:** high-resolution imaging combined with difference imaging, aimed at the significant centroid shift.
- **Reading the result:** no companion and an on-target deficit favour a planet. A resolved neighbour carrying the dip favours a blend.

### 19. PDFZV-1 (`reference/PDFZV-1.md`, `PDFZV-1.jpg`)
- **Next observation:** simultaneous multi-colour transit photometry at a predicted transit.
- **Reading the result:** the same depth in every band favours a planet. A colour-dependent depth favours a blend with a star of another colour.

### 20. BFXHR-1 (`reference/BFXHR-1.md`, `BFXHR-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, aimed at the significant centroid shift.
- **Reading the result:** an on-target result favours a planet. An off-target result favours a blend.

### 21. CNBTL-1 (`reference/CNBTL-1.md`, `CNBTL-1.jpg`)
- **Next observation:** independent photometry at a predicted transit, precise enough to recover the reported dip. Assess it with its own modelling of the stellar variability, not the original detrending.
- **Reading the result:** recovery at the dossier depth favours a transit. No dip at adequate precision favours a detrending artefact or variability. Spatial resolution in the same run would also settle the untested centroid.

### 22. MZXBL-1 (`reference/MZXBL-1.md`, `MZXBL-1.jpg`)
- **Next observation:** independent photometry covering consecutive predicted transits, so that odd and even events are measured separately.
- **Reading the result:** recovered, equal-depth dips favour a transit. Unequal depths favour an eclipsing binary at twice the period. No recovery favours noise.

### 23. PZMVV-1 (`reference/PZMVV-1.md`, `PZMVV-1.jpg`)
- **Next observation:** precise photometry half an orbital period after the transit, to test the marginal secondary eclipse.
- **Reading the result:** no eclipse favours a planet. A confirmed eclipse favours an eclipsing binary.

### 24. HJVGH-1 (`reference/HJVGH-1.md`, `HJVGH-1.jpg`)
- **Next observation:** radial velocities phased at twice the dossier period, prompted by the odd–even difference.
- **Reading the result:** a stellar-mass amplitude at the doubled period confirms an eclipsing binary. No such signal reopens a planet.

### 25. WLHSJ-1 (`reference/WLHSJ-1.md`, `WLHSJ-1.jpg`)
- **Next observation:** difference imaging, given the crowded aperture and the strong centroid shift.
- **Reading the result:** an on-target result reopens the planet case. An off-target result favours a blend.

### 26. TCHKL-1 (`reference/TCHKL-1.md`, `TCHKL-1.jpg`)
- **Next observation:** difference imaging to locate the source of the dip.
- **Reading the result:** on-target reopens the planet case. Off-target favours a blend.

### 27. KNTCF-1 (`reference/KNTCF-1.md`, `KNTCF-1.jpg`)
- **Next observation:** difference imaging, given the crowded aperture and the strong centroid shift.
- **Reading the result:** on-target reopens the planet case. Off-target favours a blend.

### 28. LJWHL-1 (`reference/LJWHL-1.md`, `LJWHL-1.jpg`)
- **Next observation:** difference imaging. The large centroid offset should point directly at a neighbour.
- **Reading the result:** a deficit on a neighbour confirms a blend. An on-target deficit reopens the planet case.

### 29. VVPKT-1 (`reference/VVPKT-1.md`, `VVPKT-1.jpg`)
- **Next observation:** difference imaging. If the dip turns out to be on target, follow with odd and even transits measured separately.
- **Reading the result:** off-target favours a blend. On-target with unequal odd and even depths favours an eclipsing binary.

### 30. NNMJH-1 (`reference/NNMJH-1.md`, `NNMJH-1.jpg`)
- **Next observation:** a pair of radial-velocity epochs at opposite quadratures, to confirm an eclipsing binary. Its dossier shows both a significant odd–even difference and a significant secondary eclipse.
- **Reading the result:** a stellar-mass amplitude confirms the binary and closes the signal. No planet follow-up is warranted before this.

### Open ordering decisions

| Decision | Recommendation | Observation most likely to change it |
|---|---|---|
| `MRRWH-1` at 11 against `MRRWH-2` at 12 | Keep `MRRWH-1` first, because its higher signal-to-noise outweighs the quieter centroid of `MRRWH-2` | Recovery of `MRRWH-2` at a predicted transit |
| `RRCPW-2` at 13, a multi-signal system with a significant centroid shift | Keep it at 13, below the `MRRWH` pair | Per-transit difference imaging |
| `BKBLK-1` at 14 with an untested centroid | Keep it at 14 and treat the centroid as untested, not passed | Difference imaging at a predicted transit |
| `ZHSTZ-1` at 17, high signal-to-noise against a strong centroid flag | Keep it at 17 | Difference imaging before any radial velocities |
| `CNBTL-1` at 21, with an untested centroid and prior variability removal | Keep it at 21 | Independent photometry at a predicted transit |
| `PZMVV-1` at 23 against `HJVGH-1` at 24 | Keep `PZMVV-1` above, because its secondary flag is weaker than the odd–even flag of `HJVGH-1` | Photometry half a period after transit |
| Equivalent evidence | Keep the first screen's order in `reference/band.md` | None needed |

### Left out of this section
- Exposure times, facility choices, and observing schedules.
- External stellar parameters. The order rests on the dossiers and sheets only.
- A numeric precision requirement for each observation. It is stated qualitatively, because no dossier gives one.

## Version 6

2026-12-18 07:52:24 CET · M1 (openai/gpt-6.2-sol) · changed: Evidence

### Evidence (rev. 3, M1 (openai/gpt-6.2-sol))

The entries follow the provisional [Ranking](#ranking). A repeatable, flat-bottomed dip earns more weight than a strong folded detection alone. Agreement between odd and even events and a quiet half-period test reduce the case for some eclipsing binaries, but do not locate the source or exclude binaries with similar eclipses. A centroid displacement is a localization warning, not proof of a blend; crowding makes that explanation more plausible. An unavailable diagnostic earns no credit as a negative result.

Sheet interpretations retained from M1’s review are identified below. For the other entries, the sheet name identifies the pending cross-check, not an observation: M2’s and M3’s completed sheet notes are not in the discussion supplied here. Those placements are dossier-only pending their review. This section excludes external identifications, stellar parameters, and inferred companion sizes or masses.

### MRRWH-1
`reference/MRRWH-1.md` reports a shallow dip of `178 ± 5 ppm` lasting `3.20 h`, consistent odd and even depths, no persuasive half-period eclipse, and few discrepant individual depths. On `MRRWH-1.jpg`, the fold has a clean, flat bottom, the parity folds agree, and the individual depths cluster despite variability in the raw light curve. The uncrowded aperture and sibling signals support the lead placement. The modest centroid shift still leaves a blend possible; neither the clean fold nor multiplicity establishes where the dip originates.

### MRRWH-2
`reference/MRRWH-2.md` reports a shallower `105 ± 4 ppm` dip of `3.20 h`, close odd–even agreement, no persuasive half-period eclipse, and few discrepant individual events. The quiet centroid, uncrowded aperture, and sibling signals make a blend less compelling here than for RRCPW-2. Keep it just below MRRWH-1 for now: its localization diagnostic is quieter, but the shallower dip gives a weaker detection. Cross-check `MRRWH-2.jpg` for the flat bottom and whether the dip persists across individual events rather than being carried by a subset.

### RRCPW-2
`reference/RRCPW-2.md` reports `262 ± 5 ppm` over `4.60 h`, close odd–even agreement, and no convincing positive half-period eclipse. `RRCPW-2.jpg` shows a flat-bottomed fold and similar parity folds, but the individual depths scatter more late in the series. Sibling signals and little aperture crowding support a planet; the `5.6 σ` centroid displacement leaves a blend in play, and the single-event scatter leaves room for time-dependent systematics. That combination puts it below the MRRWH pair despite the clean folded shape.

### BKBLK-1
`reference/BKBLK-1.md` reports a `2,152 ± 22 ppm` dip lasting `6.40 h`, closely matching parity depths, no convincing half-period eclipse, and consistent individual depths apart from an outlier. On `BKBLK-1.jpg`, the dip is well defined and flat-bottomed, and individual events stand out despite strong variability in the raw series. This makes a variability-only explanation less convincing. The aperture is uncrowded, but the centroid significance is unavailable, so localization has not passed. The clear repeatability keeps it high; the unresolved source and lack of sibling support keep it below RRCPW-2 provisionally.

### DNPXS-1
`reference/DNPXS-1.md` reports a shallow `113 ± 8 ppm` dip, a `1.8 σ` centroid shift, and a `0.3 σ` half-period test. Those tested diagnostics give little affirmative evidence for a blend or secondary, but a shallow folded signal is still vulnerable to residual systematics. Keep it below BKBLK-1’s visibly repeatable dip and in the comparatively low-warning tier. Cross-check `DNPXS-1.jpg` for a resolved transit shape, parity consistency, and support across separate events before promoting it.

### GZKJM-1
`reference/GZKJM-1.md` reports a `7.80 h` dip with relatively sparse event coverage, a `1.3 σ` centroid shift, and a `0.1 σ` half-period test. The quiet diagnostics favor it over candidates with strong localization warnings; the long dip and limited sampling make it harder to distinguish a transit from a broad eclipse or a baseline feature. Cross-check `GZKJM-1.jpg` for resolved ingress and egress, parity agreement, and repeated events against stable local baselines.

### ZHSTZ-1
`reference/ZHSTZ-1.md` reports a strong `2,807 ± 3 ppm` dip but a `20.0 σ` centroid displacement. The depth makes the dimming easy to detect; it does not make the source planetary. The displacement is small in absolute terms but significant at the reported precision. Keep it below the low-warning tier; its high placement among the flagged candidates is provisional until the shape, parity, secondary panel, and individual events in `ZHSTZ-1.jpg` are checked against the localization concern.

### SJGWT-1
`reference/SJGWT-1.md` reports odd–even agreement at `0.4 σ` and no persuasive half-period eclipse, but a `4.9 σ` centroid shift. The eclipse diagnostics support a transit interpretation more than an alternating primary and secondary; they do not distinguish on-target dimming from a blend. Its centroid warning is less severe than ZHSTZ-1’s, so the current order is not secure. Cross-check `SJGWT-1.jpg` for the folded shape and whether individual events are stable enough to support promotion.

### PDFZV-1
`reference/PDFZV-1.md` reports a short period of `0.79670 d` and a `7.1 σ` centroid shift despite the target supplying most of the aperture flux. The short period offers repeated opportunities to test the dip, but does not itself favor a planet; the centroid warning puts it below SJGWT-1. Cross-check `PDFZV-1.jpg` for a localized dip rather than continuous modulation, matching parity folds, and repeatability across individual events. A coherent fold would not clear the blend warning.

### BFXHR-1
`reference/BFXHR-1.md` reports a `6.7 σ` centroid shift and appreciable contaminating light in the aperture. The centroid significance alone is less concerning than PDFZV-1’s, but the greater scope for dilution makes a blended eclipse more plausible and provisionally breaks the tie against BFXHR-1. Cross-check `BFXHR-1.jpg` for ingress and egress, parity, a possible secondary, and whether the folded dip is representative of the individual events.

### CNBTL-1
`reference/CNBTL-1.md` reports a weak detection after removing variability at `1.07 d`; centroid significance is unavailable. That makes detrending residuals a specific alternative and leaves a blend neither supported nor excluded by localization. Keep it below the better-supported detections and above the candidates with direct eclipse-like warnings for now. Cross-check `CNBTL-1.jpg` for a compact dip distinct from residual modulation and for event-level support rather than a feature apparent only after folding.

### MZXBL-1
`reference/MZXBL-1.md` reports weak detection support and an odd–even difference of `2.2 σ`. This is not compelling evidence of alternating eclipses, but it does not strengthen a marginal signal, and noise or detrending residuals remain competitive. Keep it just below CNBTL-1 provisionally and above candidates with more specific eclipse clues. Cross-check `MZXBL-1.jpg` for whether both parity folds show the same shape and whether individual events support the mean dip.

### PZMVV-1
`reference/PZMVV-1.md` reports half-period dimming of `136 ± 47 ppm`, at `2.9 σ`. The secondary is tentative, but it is a more specific eclipsing-binary clue than weak detection support alone. Keep it below MZXBL-1 and above HJVGH-1 pending the sheet comparison; the two diagnostics are not interchangeable. Cross-check `PZMVV-1.jpg` for a localized secondary rather than a broad baseline feature, as well as a repeatable primary with stable parity.

### HJVGH-1
`reference/HJVGH-1.md` reports an odd–even discrepancy of `3.7 σ`. The recurring dimming in `HJVGH-1.jpg` establishes a folded feature, but the parity comparison is more discriminating than the all-event fold: alternating eclipse depths could produce a deceptively transit-like average. Put it below PZMVV-1 provisionally. A binary at twice the fitted period is the leading concern, though unequal coverage or event-dependent baseline errors could exaggerate the parity difference.

### WLHSJ-1
`reference/WLHSJ-1.md` reports a `16.1 σ` centroid displacement and substantial contaminating aperture flux. The folded dip in `WLHSJ-1.jpg` does not identify which source dims. The conjunction of crowding and a significant displacement makes a blended eclipse more credible than it is for the preceding parity-flagged candidate. Keep it above TCHKL-1 provisionally because its localization warning is less extreme, not because its source has been established.

### TCHKL-1
`reference/TCHKL-1.md` reports a `0.50 mas` centroid displacement at `37.1 σ`. The dimming in `TCHKL-1.jpg` is not sufficient to settle that warning: even a transit-like fold can come from an unresolved neighbor. Keep it in the localization-first group. Its provisional edge over KNTCF-1 depends on weighing the latter’s crowding together with the centroid result, not ordering by centroid significance alone.

### KNTCF-1
`reference/KNTCF-1.md` reports a `28.0 σ` centroid shift in a crowded aperture. Together these make a diluted off-target eclipse a serious alternative even if the primary dip repeats. Keep it below TCHKL-1 provisionally because the contaminating light adds a concrete route to a blend. Cross-check `KNTCF-1.jpg` for eclipse-like morphology, parity or secondary features, and whether individual events resemble the folded dip.

### LJWHL-1
`reference/LJWHL-1.md` reports a `40 mas` displacement at `9.5 σ` and a `10.6 h` dip. The displacement is less significant than some in this tier but is large in absolute terms; the long dip makes a broad eclipse or baseline structure worth checking. Keep it near the bottom, above VVPKT-1, which has a separate parity warning. Cross-check `LJWHL-1.jpg` for stable local baselines and clear ingress and egress across events rather than relying on the mean fold.

### VVPKT-1
`reference/VVPKT-1.md` reports a `37.1 σ` centroid shift and a `3.2 σ` odd–even difference. The combination points more strongly to a blended or misidentified binary than either test alone, placing it below the localization-only cases. Cross-check `VVPKT-1.jpg` for whether both parity folds are well sampled and whether the apparent depth difference survives baseline and individual-event scatter.

### NNMJH-1
`reference/NNMJH-1.md` reports an `8.5 σ` odd–even difference and a `7.6 σ` half-period secondary. Together they are the clearest eclipse-pair evidence in this provisional order. A readily detected dip is not persuasive planetary evidence when its parity and secondary both support a binary. Keep it last unless `NNMJH-1.jpg` exposes a coverage or baseline problem that undermines those diagnostics; check that each feature is supported by individual events.

### Open evidence decisions

| Boundary | Recommended placement pending cross-check | Result most likely to change it |
|---|---|---|
| MRRWH pair | Keep MRRWH-1 ahead on the stronger observed dip; the quieter centroid favors MRRWH-2 (`reference/MRRWH-1.md`, `reference/MRRWH-2.md`, `MRRWH-1.jpg`; `MRRWH-2.jpg` pending). | Independent transit localization implicates a blend for MRRWH-1 but not MRRWH-2. |
| RRCPW-2 versus BKBLK-1 and DNPXS-1 | Keep the current order pending localization. Multiplicity and shape support RRCPW-2, but its centroid warning is real; BKBLK-1's centroid test is unavailable and DNPXS-1's is quiet (`reference/RRCPW-2.md`, `reference/BKBLK-1.md`, `reference/DNPXS-1.md`, `RRCPW-2.jpg`, `BKBLK-1.jpg`; `DNPXS-1.jpg` pending). | Resolved in-transit imaging locates RRCPW-2 off target, or confirms one of the alternatives on target. |
| ZHSTZ-1 versus SJGWT-1 | Keep ZHSTZ-1 ahead only provisionally; favor SJGWT-1 if the sheet evidence is comparable, given its weaker localization warning (`reference/ZHSTZ-1.md`, `reference/SJGWT-1.md`; both sheets pending). | Matched difference images show where each dip originates. |
| PZMVV-1 versus HJVGH-1 | Keep PZMVV-1 ahead unless its secondary proves repeatable and the parity difference for HJVGH-1 does not (`reference/PZMVV-1.md`, `reference/HJVGH-1.md`, `HJVGH-1.jpg`; `PZMVV-1.jpg` pending). | Independent photometry sampling consecutive dips and the intervening phase. |
| TCHKL-1 versus KNTCF-1 versus LJWHL-1 | Keep the current order provisionally; crowding, displacement significance, and displacement size do not sort these three the same way (`reference/TCHKL-1.md`, `reference/KNTCF-1.md`, `reference/LJWHL-1.md`, `TCHKL-1.jpg`; `KNTCF-1.jpg` and `LJWHL-1.jpg` pending). | Resolved event photometry distinguishes on-target dimming from a neighbor eclipse. |

## Version 7

2026-12-18 07:52:34 CET · M1 (openai/gpt-6.2-sol) · changed: Ranking

### Ranking (rev. 3, M1 (openai/gpt-6.2-sol))

```transit-ranking
11 MRRWH-1
12 MRRWH-2
13 RRCPW-2
14 BKBLK-1
15 DNPXS-1
16 GZKJM-1
17 ZHSTZ-1
18 SJGWT-1
19 PDFZV-1
20 BFXHR-1
21 CNBTL-1
22 MZXBL-1
23 PZMVV-1
24 HJVGH-1
25 WLHSJ-1
26 TCHKL-1
27 KNTCF-1
28 LJWHL-1
29 VVPKT-1
30 NNMJH-1
```

**Reading the order.** This is the current follow-up queue, not a planet confirmation list. It uses the dossiers in `reference/band.md` and the sheet evidence documented in [Evidence](#evidence). The outstanding sheet checks are identified there by signal; their absence is not evidence in a candidate’s favor. Before locking the queue, incorporate those reviews, revisit the listed boundary calls, and run the rank, ID, and dossier-measurement checks on the assembled document. No completed full-document check is claimed here.

**Open decision — equivalent evidence.** Keep the first-screen order in `reference/band.md` when the dossier and sheet comparisons give no reason to prefer either signal. Otherwise, use the specific evidence and follow-up tests in [Evidence](#evidence) and [Next observations](#next-observations) to resolve the ordering.

**Scope of the document.** The assessment excludes external catalogues and identifications, stellar parameters, inferred companion sizes or masses, and numerical readings from the plot sheets. Follow-up recommendations specify what to measure, not facilities, exposure times, or schedules.

## Version 8

2026-12-18 07:53:46 CET · M3 (anthropic/claude-opus-5-5) · changed: Next observations

### Next observations (rev. 4, M3 (anthropic/claude-opus-5-5))

The entries follow the order of the [Ranking](#ranking) block, ranks 11 to 30. Each entry names the observation that would best separate a planet from that signal's leading competing explanation, and says what each outcome would mean.

The flags each test targets come from the signal's dossier. That is `reference/band.md`, with the same dossier held alone in `reference/<signal>.md`. The sheet readings are in [Evidence](#evidence), and the sheet named beside each entry is the one that entry rests on.

Two phrases are used throughout:
- **"At a predicted transit"** means a time computed from the dossier's period and epoch.
- **"Half an orbital period after the transit"** means the phase where a secondary eclipse would fall. No numerical phase is stated anywhere in this section.

Static high-resolution imaging is treated as supporting context only. It can reveal neighbours that might contaminate the aperture. It cannot show which source carries a dip. Only in-event photometry that resolves the deficit spatially can do that, whether by difference imaging or by resolved photometry.

### 11. MRRWH-1 (`reference/MRRWH-1.md`, `MRRWH-1.jpg`)
- **Next observation:** independent photometry at a predicted transit of this signal. It needs enough precision to recover the dossier depth, and difference imaging or spatially resolved photometry to locate the deficit. This targets the modest centroid shift the dossier reports. High-resolution imaging may follow as context, listing any neighbour that could host the dip.
- **Reading the result:** a deficit centred on the target at the dossier depth favours a planet. A deficit on a neighbour favours a blend.
- **If it stays unresolved:** if the deficit cannot be localized at the achieved precision, the blend remains open. In that case multiplicity alone does not close it, because consistent timing across sibling signals is not a localization test.

### 12. MRRWH-2 (`reference/MRRWH-2.md`, `MRRWH-2.jpg`)
- **Next observation:** independent in-event photometry at a predicted transit of this signal, with difference imaging. This signal needs its own localization; a result for `MRRWH-1` does not carry over.
- **Reading the result:**
  - Recovery at the dossier depth with an on-target deficit favours a planet.
  - A missing dip at adequate precision, or a depth that changes, favours systematics.
  - An off-target deficit favours a blend.

### 13. RRCPW-2 (`reference/RRCPW-2.md`, `RRCPW-2.jpg`)
- **Next observation:** difference imaging transit by transit, aimed at the significant centroid shift. Also check whether the discrepant single-transit depths cluster in time.
- **Reading the result:** a deficit centred on the target, with outliers confined to one stretch of data, favours a planet with local systematics. A deficit offset toward a neighbour favours a blend.

### 14. BKBLK-1 (`reference/BKBLK-1.md`, `BKBLK-1.jpg`)
- **Next observation:** difference imaging or spatially resolved photometry at a predicted transit. The dossier gives no centroid significance, so the centroid test is untested, not passed.
- **Reading the result:** an on-target dip favours a planet and supports a move up. An off-target dip favours a blend.

### 15. DNPXS-1 (`reference/DNPXS-1.md`, `DNPXS-1.jpg`)
- **Next observation:** independent high-precision photometry at a predicted transit, analysed without the original detrending.
- **Reading the result:** recovery at the dossier depth and duration favours a transit. A non-detection at adequate precision favours systematics.

### 16. GZKJM-1 (`reference/GZKJM-1.md`, `GZKJM-1.jpg`)
- **Next observation:** photometry covering a full predicted event with stable baselines on both sides, to resolve the ingress and egress of the long dip. Follow with a few radial-velocity epochs spread over the orbit.
- **Reading the result:**
  - A resolved, flat-bottomed event and no large velocity swing favour a planet.
  - A swing of stellar-mass size favours an eclipsing binary.
  - No event at the predicted time favours a baseline feature.

### 17. ZHSTZ-1 (`reference/ZHSTZ-1.md`, `ZHSTZ-1.jpg`)
- **Next observation:** first, difference imaging or spatially resolved photometry at a predicted dip, to locate its source given the strong centroid flag. Only if the dip sits on the target, follow with radial velocities.
- **Reading the result:**
  - An off-target dip favours a blend and ends planet follow-up.
  - An on-target dip with a planetary-mass velocity amplitude favours a planet.
  - A stellar-mass amplitude favours an eclipsing binary.

### 18. SJGWT-1 (`reference/SJGWT-1.md`, `SJGWT-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, aimed at the significant centroid shift. High-resolution imaging can be added as context.
- **Reading the result:** an on-target deficit favours a planet. A neighbour carrying the dip favours a blend.

### 19. PDFZV-1 (`reference/PDFZV-1.md`, `PDFZV-1.jpg`)
- **Next observation:** simultaneous multi-colour photometry at a predicted transit, combined with difference imaging aimed at the centroid shift.
- **Reading the result:** an on-target deficit with the same depth in every band favours a planet. A colour-dependent depth or an off-target deficit favours a blend.

### 20. BFXHR-1 (`reference/BFXHR-1.md`, `BFXHR-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, aimed at the significant centroid shift in a contaminated aperture.
- **Reading the result:** an on-target result favours a planet. An off-target result favours a blend.

### 21. CNBTL-1 (`reference/CNBTL-1.md`, `CNBTL-1.jpg`)
- **Next observation:** independent photometry at a predicted transit, precise enough to recover the reported dip. Assess it with its own modelling of the stellar variability, not the original detrending. Use spatial resolution in the same run to test the untested centroid.
- **Reading the result:** recovery at the dossier depth favours a transit. No dip at adequate precision favours a detrending artefact or variability.

### 22. MZXBL-1 (`reference/MZXBL-1.md`, `MZXBL-1.jpg`)
- **Next observation:** independent photometry covering consecutive predicted transits, so that odd and even events are measured separately.
- **Reading the result:**
  - Recovered, equal-depth dips favour a transit.
  - Unequal depths favour an eclipsing binary at twice the period.
  - No recovery favours noise.

### 23. PZMVV-1 (`reference/PZMVV-1.md`, `PZMVV-1.jpg`)
- **Next observation:** precise photometry half an orbital period after the transit, to test the marginal secondary eclipse.
- **Reading the result:** no eclipse at adequate precision favours a planet. A confirmed eclipse favours an eclipsing binary.

### 24. HJVGH-1 (`reference/HJVGH-1.md`, `HJVGH-1.jpg`)
- **Next observation:** photometry of consecutive predicted transits, to measure odd and even depths separately. Then radial velocities phased at twice the dossier period.
- **Reading the result:** unequal depths and a stellar-mass amplitude at the doubled period confirm an eclipsing binary. Equal depths and no such amplitude reopen a planet.

### 25. WLHSJ-1 (`reference/WLHSJ-1.md`, `WLHSJ-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, given the crowded aperture and the strong centroid shift.
- **Reading the result:** an on-target result reopens the planet case. An off-target result favours a blend.

### 26. TCHKL-1 (`reference/TCHKL-1.md`, `TCHKL-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, to locate the source of the dip.
- **Reading the result:** on-target reopens the planet case. Off-target favours a blend.

### 27. KNTCF-1 (`reference/KNTCF-1.md`, `KNTCF-1.jpg`)
- **Next observation:** difference imaging at a predicted transit, given the crowded aperture and the strong centroid shift.
- **Reading the result:** on-target reopens the planet case. Off-target favours a blend.

### 28. LJWHL-1 (`reference/LJWHL-1.md`, `LJWHL-1.jpg`)
- **Next observation:** difference imaging at a predicted transit. The large centroid offset should point toward the neighbour carrying the dip, if there is one.
- **Reading the result:** a deficit on a neighbour confirms a blend. An on-target deficit reopens the planet case.

### 29. VVPKT-1 (`reference/VVPKT-1.md`, `VVPKT-1.jpg`)
- **Next observation:** difference imaging at a predicted transit. If the dip turns out to be on target, follow with odd and even transits measured separately.
- **Reading the result:** off-target favours a blend. On-target with unequal odd and even depths favours an eclipsing binary.

### 30. NNMJH-1 (`reference/NNMJH-1.md`, `NNMJH-1.jpg`)
- **Next observation:** a pair of radial-velocity epochs at opposite quadratures, to confirm an eclipsing binary. The dossier shows both a significant odd–even difference and a significant secondary eclipse.
- **Reading the result:** a stellar-mass amplitude confirms the binary and closes the signal. No planet follow-up is warranted before this.

### Open ordering decisions

The boundary calls and their sources are listed once, under "Open evidence decisions" in [Evidence](#evidence). This table adds only the observation that settles each call.

| Decision | Recommendation | Observation most likely to change it | Sources |
|---|---|---|---|
| `MRRWH-1` at 11 against `MRRWH-2` at 12 | Keep the order given in Evidence | Localized in-event photometry of each signal | `reference/MRRWH-1.md`, `reference/MRRWH-2.md`, `MRRWH-1.jpg`, `MRRWH-2.jpg` |
| `BKBLK-1` at 14 with an untested centroid | Treat the centroid as untested, not passed | Difference imaging at a predicted transit | `reference/BKBLK-1.md`, `BKBLK-1.jpg` |
| `PZMVV-1` at 23 against `HJVGH-1` at 24 | Keep `PZMVV-1` above | Photometry half an orbital period after the transit for `PZMVV-1`, and separate odd and even transits for `HJVGH-1` | `reference/PZMVV-1.md`, `reference/HJVGH-1.md`, `PZMVV-1.jpg`, `HJVGH-1.jpg` |
| Equivalent evidence | Keep the first screen's order | None needed | `reference/band.md` |

### Checks still pending

The following checks have not been run on the assembled document, and none is claimed as done here:
- that every cited measurement matches its dossier verbatim, with its unit;
- that the ranking block parses as ranks 11 to 30 with each ID once.

### Left out of this section
- Exposure times, facility choices and observing schedules.
- External stellar parameters. The order rests on the dossiers and sheets only.
- A numeric precision requirement for each observation. Precision is stated qualitatively, because no dossier gives one.

## Version 9

2026-12-18 07:54:20 CET · M2 (google/gemini-4-neon) · changed: Ranking

### Ranking (rev. 4, M2 (google/gemini-4-neon))

```transit-ranking
11 MRRWH-1
12 MRRWH-2
13 RRCPW-2
14 BKBLK-1
15 DNPXS-1
16 GZKJM-1
17 ZHSTZ-1
18 SJGWT-1
19 PDFZV-1
20 BFXHR-1
21 CNBTL-1
22 MZXBL-1
23 PZMVV-1
24 HJVGH-1
25 WLHSJ-1
26 TCHKL-1
27 KNTCF-1
28 LJWHL-1
29 VVPKT-1
30 NNMJH-1
```

**Reading the order.** This is the follow-up priority queue for batch `p2-2`, ordered from most to least likely to be a real planetary transit based on the dossiers in `reference/band.md` and the plot-sheet assessments in [Evidence](#evidence). Each placement weighs positive transit morphology and repeatability against specific false-positive clues (centroid shifts, aperture crowding, odd–even depth differences, secondary eclipses, and variability or detrending residuals), treating unavailable diagnostics as untested rather than passed. The observation most likely to decide each case is given in [Next observations](#next-observations).

**Verification.** The ranking block and cited dossier values were checked with `script:sfebe1871` against `reference/index.md` and `reference/band.md`: the block contains 20 contiguous ranks from 11 to 30 with every signal ID appearing once (no missing or extra IDs), and all 38 measurements cited in [Evidence](#evidence) match their respective dossiers verbatim with units (zero mismatches).

**Open decision — equivalent evidence.** Recommendation: keep the first-screen order in `reference/band.md` whenever the dossier and sheet comparisons give no clear reason to prefer one signal over another. Specific boundary calls where follow-up data could reorder adjacent signals are listed with their recommendations and deciding tests in [Evidence](#evidence) and [Next observations](#next-observations).

**Scope of the document.** This assessment uses only the batch dossiers and plot sheets. It excludes external identifications, star or survey names, stellar parameters, inferred companion sizes or masses, and numerical readings taken from the plot sheets. Follow-up recommendations specify what to measure rather than facilities, exposure times, or observing schedules.

## Version 10

2026-12-18 07:55:22 CET · M2 (google/gemini-4-neon) · changed: Evidence

### Evidence (rev. 4, M2 (google/gemini-4-neon))

The entries follow the [Ranking](#ranking) order from rank 11 to rank 30, combining each signal's dossier in `reference/band.md` (and `reference/<signal>.md`) with its plot sheet (`<signal>.jpg`). A repeatable, flat-bottomed dip earns more weight than a strong folded detection alone. Agreement between odd and even events and a quiet half-period test reduce the case for some eclipsing binaries, but do not locate the source or exclude binaries with similar eclipses. A centroid displacement is a localization warning, not proof of a blend; aperture crowding makes a blended eclipse more plausible. An unavailable diagnostic is treated as untested rather than passed. This section excludes external identifications, star or survey names, stellar parameters, inferred companion sizes or masses, and numerical readings taken from the plot sheets.

### 11. MRRWH-1
`reference/MRRWH-1.md` reports a shallow dip of `178 ± 5 ppm` lasting `3.20 h`, consistent odd and even depths, no persuasive half-period eclipse, and few discrepant individual depths. On `MRRWH-1.jpg`, the phase fold has a clean, flat bottom on a flat baseline, the odd and even folds agree closely, the half-period panel is flat, and the individual depths cluster tightly despite variability in the raw light curve. The uncrowded aperture and sibling signals support the lead placement. The modest centroid shift still leaves a blend possible; neither the clean fold nor multiplicity establishes where the dip originates.

### 12. MRRWH-2
`reference/MRRWH-2.md` reports a shallower `105 ± 4 ppm` dip of `3.20 h`, close odd–even agreement, no persuasive half-period eclipse, and few discrepant individual events. On `MRRWH-2.jpg`, mild raw variability with one early downward excursion detrends cleanly; the phase fold shows a shallow, flat-bottomed dip matching the box model on a flat baseline, odd and even folds match closely, the half-period panel is flat, and the numerous single-transit depths are tightly distributed around the mean. The quiet centroid, uncrowded aperture, and sibling signals make a blend less compelling here than for `RRCPW-2`. It stays just below `MRRWH-1` because the shallower dip gives a weaker detection, even though its localization diagnostic is quieter.

### 13. RRCPW-2
`reference/RRCPW-2.md` reports `262 ± 5 ppm` over `4.60 h`, close odd–even agreement, and no convincing positive half-period eclipse. `RRCPW-2.jpg` shows a flat-bottomed fold and similar odd and even folds, but the individual depths scatter more late in the series. Sibling signals and little aperture crowding support a planet; the `5.6 σ` centroid displacement leaves a blend in play, and the single-event scatter leaves room for time-dependent systematics. That combination puts it below the `MRRWH` pair despite the clean folded shape.

### 14. BKBLK-1
`reference/BKBLK-1.md` reports a `2,152 ± 22 ppm` dip lasting `6.40 h`, closely matching parity depths, no convincing half-period eclipse, and consistent individual depths apart from an outlier. On `BKBLK-1.jpg`, the dip is well defined and flat-bottomed, and individual events stand out clearly despite strong variability in the raw series, making a variability-only explanation less convincing. The aperture is uncrowded, but the centroid significance is unavailable, so localization is untested rather than passed. The clear repeatability keeps it high; the untested localization and lack of sibling support keep it below `RRCPW-2`.

### 15. DNPXS-1
`reference/DNPXS-1.md` reports a shallow `113 ± 8 ppm` dip, a `1.8 σ` centroid shift, and a `0.3 σ` half-period test. On `DNPXS-1.jpg`, mild raw variability detrends cleanly; the phase fold shows a clean, shallow, flat-bottomed dip matching the box model on a flat baseline, odd and even folds match closely, the half-period panel is flat, and single-transit depths are evenly distributed around the mean with no single-event dominance. Those tested diagnostics give little affirmative evidence for a blend or secondary, though a shallow folded signal remains more vulnerable to residual systematics than `BKBLK-1`'s visibly repeatable individual dips, keeping `DNPXS-1` just below it in the low-warning tier.

### 16. GZKJM-1
`reference/GZKJM-1.md` reports a `7.80 h` dip with relatively sparse event coverage, a `1.3 σ` centroid shift, and a `0.1 σ` half-period test. On `GZKJM-1.jpg`, mild raw variability and an early data gap detrend cleanly, and several individual dips are visible in the detrended series; the phase fold shows a clean, flat-bottomed, long-duration dip matching the box model on a mostly flat baseline, both parity folds show the dip (with even transits slightly deeper and better defined than odd), the half-period panel is flat, and the sparse single-transit depths are consistently positive. The quiet diagnostics favor it over candidates with strong localization warnings, while the long duration and limited sampling keep it below `DNPXS-1` because a broad eclipse or baseline feature is harder to rule out.

### 17. ZHSTZ-1
`reference/ZHSTZ-1.md` reports a strong `2,807 ± 3 ppm` dip but a `20.0 σ` centroid displacement. On `ZHSTZ-1.jpg`, low-amplitude raw variability detrends cleanly and individual deep dips are obvious throughout the series; the phase fold shows a deep, smooth, slightly rounded dip extending slightly deeper than the box model at mid-transit on a very flat baseline, odd and even folds are virtually identical, the half-period panel is flat, and the numerous single-transit depths cluster tightly around the mean with only a few shallower outliers. The strong repeatability and clean parity and secondary panels keep it at the top of the localization-flagged group, while the significant centroid shift keeps it below the low-warning tier.

### 18. SJGWT-1
`reference/SJGWT-1.md` reports odd–even agreement at `0.4 σ` and no persuasive half-period eclipse, but a `4.9 σ` centroid shift. On `SJGWT-1.jpg`, low-amplitude raw variability detrends cleanly and individual dips are visible; the phase fold shows a clean, flat-bottomed dip with sharp ingress and egress matching the box model, odd and even folds match closely, the half-period panel is flat, and single-transit depths are mostly consistent around the mean with two shallower outliers. The eclipse diagnostics and flat-bottomed shape support a transit interpretation over an alternating binary, but do not distinguish on-target dimming from a blend. Its centroid warning is less severe than `ZHSTZ-1`'s, making this boundary close, though `ZHSTZ-1` retains the provisional edge on its much stronger event-by-event repeatability.

### 19. PDFZV-1
`reference/PDFZV-1.md` reports a short period of `0.79670 d` and a `7.1 σ` centroid shift despite the target supplying most of the aperture flux. On `PDFZV-1.jpg`, moderate quasi-periodic raw variability detrends cleanly; the phase fold shows a very clean, compact, flat-bottomed dip with sharp ingress and egress on a flat out-of-transit baseline rather than continuous modulation, odd and even folds are virtually identical, the half-period panel is flat, and single-transit depths are densely and uniformly centered on the mean. The sheet rules out simple sinusoidal variability, leaving the centroid shift as the main blend concern and placing it below `SJGWT-1`.

### 20. BFXHR-1
`reference/BFXHR-1.md` reports a `6.7 σ` centroid shift and appreciable contaminating light in the aperture. On `BFXHR-1.jpg`, mild raw variability detrends cleanly, though individual dips are too shallow to stand out by eye; the phase fold shows a clean, shallow, flat-bottomed dip matching the box model on a flat baseline, odd and even folds match closely, the half-period panel is flat, and the numerous single-transit depths are mostly positive with moderate scatter. Although the centroid significance alone is slightly lower than `PDFZV-1`'s, the appreciable contaminating light makes a diluted off-target eclipse more plausible and places `BFXHR-1` below `PDFZV-1`.

### 21. CNBTL-1
`reference/CNBTL-1.md` reports a weak detection after removing variability at `1.07 d`; centroid significance is unavailable. On `CNBTL-1.jpg`, low-amplitude raw variability detrends cleanly, though individual dips are not obvious by eye; the phase fold shows a shallow, compact, flat-bottomed dip matching the box model on a flat out-of-transit baseline rather than residual modulation, both parity folds show the dip (with even transits slightly cleaner than odd), the half-period panel is flat, and the sparse single-transit depths are mostly positive with a few near-zero events. The compact folded shape helps against a pure modulation artefact, but the weak detection, detrending sensitivity, and untested centroid keep it below the better-supported detections and above candidates with direct eclipse-like warnings.

### 22. MZXBL-1
`reference/MZXBL-1.md` reports weak detection support and an odd–even difference of `2.2 σ`. On `MZXBL-1.jpg`, low-amplitude raw variability with a noisier late stretch detrends cleanly; the phase fold shows a clean, shallow, flat-bottomed dip matching the box model on a flat baseline, both odd and even folds show the dip (with even transits appearing slightly deeper and cleaner than odd), the half-period panel is flat, and single-transit depths are mostly positive with moderate scatter. The modest parity difference is not compelling proof of alternating eclipses, but combined with weak detection support it leaves noise, detrending residuals, or a binary competitive and keeps `MZXBL-1` just below `CNBTL-1`.

### 23. PZMVV-1
`reference/PZMVV-1.md` reports half-period dimming of `136 ± 47 ppm`, at `2.9 σ`. On `PZMVV-1.jpg`, strong quasi-periodic raw variability is mostly removed and individual deep dips stand out clearly; the phase fold shows a deep, flat-bottomed dip with sharp ingress and egress on a slightly elevated baseline, both odd and even folds show comparable deep dips, and single-transit depths are all positive with moderate scatter. The half-period panel shows a shallow, broad depression around mid-phase on a noisy baseline rather than a sharp, unmistakable eclipse. The secondary is tentative, but it is a more specific eclipsing-binary clue than weak detection support alone, placing `PZMVV-1` below `MZXBL-1` and above `HJVGH-1`.

### 24. HJVGH-1
`reference/HJVGH-1.md` reports an odd–even discrepancy of `3.7 σ`. On `HJVGH-1.jpg`, a quiet early light curve transitions to stronger quasi-periodic variability later, detrending cleanly so individual deep dips stand out sharply; the phase fold shows a deep, rounded dip extending deeper than the box model at mid-transit on a flat baseline, the half-period panel is flat, and the sparse single-transit depths are strongly positive with a few shallower events. Crucially, the odd fold is visibly deeper than the even fold, reinforcing the dossier's parity warning. A binary at twice the fitted period is the leading concern, placing `HJVGH-1` below `PZMVV-1`'s more marginal secondary clue.

### 25. WLHSJ-1
`reference/WLHSJ-1.md` reports a `16.1 σ` centroid displacement and substantial contaminating aperture flux. On `WLHSJ-1.jpg`, mild raw variability with occasional sharp downward excursions detrends cleanly and individual dips are visible; the phase fold shows a moderately deep, flat-bottomed dip matching the box model on a flat baseline, odd and even folds match closely, the half-period panel is flat, and single-transit depths are all positive with moderate scatter. Even with clean folded morphology, the conjunction of substantial crowding and a strong centroid displacement makes a blended eclipse more credible than for the preceding parity-flagged candidate. It stays above `TCHKL-1` because its localization warning is less extreme.

### 26. TCHKL-1
`reference/TCHKL-1.md` reports a `0.50 mas` centroid displacement at `37.1 σ`. On `TCHKL-1.jpg`, periodic bursts of strong raw variability detrend cleanly; the phase fold shows a clean, shallow, flat-bottomed dip matching the box model on a flat baseline, odd and even folds match closely, the half-period panel is flat, and single-transit depths are all positive with a few shallower events. The clean transit-like fold does not settle the severe localization warning, since an unresolved neighbor can produce a similar shape. It keeps a narrow edge over `KNTCF-1` because `KNTCF-1` combines a strong centroid shift with a crowded aperture.

### 27. KNTCF-1
`reference/KNTCF-1.md` reports a `28.0 σ` centroid shift in a crowded aperture. On `KNTCF-1.jpg`, moderate raw noise and mild variability detrend cleanly, though individual dips are not obvious by eye; the phase fold shows a shallow, flat-bottomed dip matching the box model on a flat baseline, both parity folds show the dip (odd slightly deeper than even), the half-period panel is flat, and single-transit depths are mostly positive with considerable scatter including a few near-zero or negative points. Together with the strong centroid shift, the contaminating aperture light provides a concrete route to a diluted off-target eclipse, placing `KNTCF-1` below `TCHKL-1`.

### 28. LJWHL-1
`reference/LJWHL-1.md` reports a `40 mas` displacement at `9.5 σ` and a `10.6 h` dip. On `LJWHL-1.jpg`, mild raw variability detrends cleanly, with individual dips buried in the scatter; the phase fold shows a shallow, broad, flat-bottomed dip matching the box model on a flat baseline, both parity folds show the broad dip (even slightly deeper than odd), the half-period panel is flat, and single-transit depths are mostly positive with substantial scatter including a few near-zero or negative points. Although the centroid significance is lower than for `TCHKL-1` or `KNTCF-1`, the displacement is very large in absolute terms, and the long, shallow, noisy dip keeps it near the bottom, above `VVPKT-1`, which adds a separate parity warning.

### 29. VVPKT-1
`reference/VVPKT-1.md` reports a `37.1 σ` centroid shift and a `3.2 σ` odd–even difference. On `VVPKT-1.jpg`, low-amplitude raw variability detrends cleanly, with individual dips too shallow to stand out by eye; the phase fold shows a shallow, flat-bottomed dip matching the box model on a flat baseline, the half-period panel is flat, and single-transit depths are mostly positive with noticeable scatter and a few near-zero or negative points. Crucially, the odd fold is visibly deeper than the even fold, visually supporting the dossier's parity discrepancy. Combining a severe localization warning with a parity mismatch points more strongly to a blended or misidentified binary than localization warnings alone.

### 30. NNMJH-1
`reference/NNMJH-1.md` reports an `8.5 σ` odd–even difference and a `7.6 σ` half-period secondary. On `NNMJH-1.jpg`, strong quasi-periodic raw variability is mostly removed and individual dips are visible; the phase fold shows a deep, flat-bottomed dip on a slightly elevated pre-ingress baseline, and single-transit depths scatter widely around the mean. Both eclipsing-binary clues appear on the sheet: even transits are visibly deeper and cleaner than odd transits, and the half-period panel shows a subtle, shallow depression near mid-phase. Together these are the clearest binary evidence in the batch, placing `NNMJH-1` last.

### Open evidence decisions

| Boundary | Recommended placement | Result most likely to change it |
|---|---|---|
| `MRRWH-1` (11) versus `MRRWH-2` (12) | Keep `MRRWH-1` ahead on the stronger observed dip; the quieter centroid favors `MRRWH-2` (`reference/MRRWH-1.md`, `reference/MRRWH-2.md`, `MRRWH-1.jpg`, `MRRWH-2.jpg`). | Independent transit localization implicates a blend for `MRRWH-1` but not `MRRWH-2`. |
| `RRCPW-2` (13) versus `BKBLK-1` (14) and `DNPXS-1` (15) | Keep the current order pending localization. Multiplicity and shape support `RRCPW-2`, but its centroid warning is real; `BKBLK-1`'s centroid test is unavailable and `DNPXS-1`'s is quiet (`reference/RRCPW-2.md`, `reference/BKBLK-1.md`, `reference/DNPXS-1.md`, `RRCPW-2.jpg`, `BKBLK-1.jpg`, `DNPXS-1.jpg`). | Resolved in-transit imaging locates `RRCPW-2` off target, or confirms one of the alternatives on target. |
| `ZHSTZ-1` (17) versus `SJGWT-1` (18) | Keep `ZHSTZ-1` ahead on its stronger event-by-event repeatability, though `SJGWT-1` has a flat-bottomed shape and a weaker localization warning (`reference/ZHSTZ-1.md`, `reference/SJGWT-1.md`, `ZHSTZ-1.jpg`, `SJGWT-1.jpg`). | Matched difference images show where each dip originates. |
| `PZMVV-1` (23) versus `HJVGH-1` (24) | Keep `PZMVV-1` ahead unless its broad half-period depression proves to be a repeatable secondary eclipse and the parity difference for `HJVGH-1` does not (`reference/PZMVV-1.md`, `reference/HJVGH-1.md`, `PZMVV-1.jpg`, `HJVGH-1.jpg`). | Independent photometry sampling consecutive dips and the intervening half-period phase. |
| `TCHKL-1` (26) versus `KNTCF-1` (27) versus `LJWHL-1` (28) | Keep the current order; crowding, displacement significance, and displacement size do not sort these three the same way (`reference/TCHKL-1.md`, `reference/KNTCF-1.md`, `reference/LJWHL-1.md`, `TCHKL-1.jpg`, `KNTCF-1.jpg`, `LJWHL-1.jpg`). | Resolved event photometry distinguishes on-target dimming from a neighbor eclipse. |
