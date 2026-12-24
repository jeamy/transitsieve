# Phase 4: the shortlist against Gaia DR4, sealed run

24 December 2026. Counts only; no star is named. Rules: `preregistrations/phase4/2026-12-23.md` (SHA-256
`4ef17e2dded62473b45ea194ab36e61101beb67c0cfa86d52274f96dc6e8906e`), signed before the first request. Code: the assented
`826d9992a7c121a7e92be8cfcfdb071ca82583f2`. Numbers as the run wrote them: `phase4/result/2026-12-24.json`.
**No deviation** from the preregistration.

## Result

- **Every candidate Gaia could judge is supported**: 5 of 5 (tess-0) and 4 of 4 (tess-4). All of them are confirmed
  planets of the TOI table.
- **Gaia could judge only a minority**: 5 of 21 and 4 of 14. The candidates that are not confirmed planets (5 and 1)
  all have no usable coverage, so Phase 4 says nothing about them, neither for nor against.
- **False support is below the 10 % limit** set beforehand: 2 of 39 (5.1 %) and 2 of 33 (6.1 %) judged nulls. By the
  preregistered rule a support is usable as independent evidence. The intervals reach 17 % and 20 %, so a true rate
  above 10 % is not excluded.

The two methods are not independent: see "Checks made after the counts".

| | tess-0 candidates | tess-0 null | tess-4 candidates | tess-4 null |
|---|---|---|---|---|
| Cases | 21 | 148 | 14 | 143 |
| Supporting dimming | 5 | 2 | 4 | 2 |
| Tension | 0 | 24 | 0 | 20 |
| Ambiguous source | 0 | 11 | 0 | 8 |
| Ambiguous | 0 | 2 | 0 | 3 |
| **Judged** | **5** | **39** | **4** | **33** |
| No usable coverage | 14 | 108 | 8 | 110 |
| Unresolved (no unique Gaia identity) | 2 | 1 | 2 | 0 |
| Supports resting on one visit | 1 | 1 | 0 | 1 |
| Supports / judged nulls, 95 % interval | | 0.6–17.3 % | | 0.7–20.2 % |
| Fisher exact, one-sided (descriptive) | p = 1.9 × 10⁻⁵ | | p = 2.3 × 10⁻⁴ | |
| Scatter of the nulls' depth / error | | 1.17 | | 1.14 |

Candidates by what is known:

| | Cases | Judged | Supporting | In `gaia_exoplanet_candidates` | In `vari_planetary_transit` |
|---|---|---|---|---|---|
| tess-0, TOI confirmed | 16 | 5 | 5 | 7 | 4 |
| tess-0, other TOI | 5 | 0 | 0 | 0 | 0 |
| tess-4, TOI confirmed | 13 | 4 | 4 | 5 | 3 |
| tess-4, not catalogued | 1 | 0 | 0 | 0 | 0 |

No candidate matches a catalogued eclipsing binary. For an unresolved star Gaia's tables were not asked.

Counted apart as preregistered: signals on injected curves that do not match the injected train, 4 for each method, 1
judged and supporting in each. They may be the star's own events and are no null.

## How to read it

- A support means that Gaia saw the star, or a source it does not separate from it, dimmer at the predicted times. It is
  no confirmation of a planet. The one support of tess-0 that rests on a single visit is not claimed as corroboration on
  its own.
- The nulls are typical field stars. More variable stars can have a higher false-support rate; neither the interval nor
  the Fisher test corrects for that.
- Expected were about 4 and 3 judged candidates and about 20 judged nulls for each method. The candidates came out close
  to that; about twice as many nulls were judged (39 and 33).
- The errors are about 15 % too small on the nulls (scatter 1.17 and 1.14 instead of 1).

## Checks made after the counts

Not preregistered. They read the sealed rows, print sums only and change no outcome.

- **The two methods share their evidence.** The 4 supported candidates of tess-4 are on 4 of the 5 stars supported in
  tess-0, and the 2 false supports are on the same 2 stars in both. tess-4 is therefore no second, independent
  confirmation. Of the candidates' stars, 12 are common to both (21 and 14).
- **Why there is no usable coverage.** Candidates: no timed visit in transit 9 and 5, not sensitive enough 5 and 3.
  Nulls: 39 and 41, and 69 and 69.
- **The archive's outage left no trace in the outcomes.** ESA's data server failed often in the first hours. The first
  pass ended with 26 of 173 cases of tess-0 unanswered (HTTP 500: 8, broken connection: 12, HTTP 401: 5, HTTP 400: 1);
  the second pass answered them all, and tess-4 needed one pass. A failed request gives no outcome. None of the 192
  epoch-photometry answers was empty, so none was taken for "no photometry" by mistake.
- The counts were recounted from the sealed rows and agree with the recorded result for both methods.

## The seal

The evaluation field stays sealed (owner's decision, 24 December 2026): there is no named candidate list, and Phase 4 is
closed with these counts. The supported candidates are known planets already, and the one uncatalogued signal got no
judgment.
