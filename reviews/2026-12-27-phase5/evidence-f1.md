# Evidence for follow-up F1

What the room cannot run or read, because it needs the record store of the machine. Sums only.

## Digests (P1)

```
$ python -c "from transitsieve.evaluate_tess.run import evaluator_digest; print(evaluator_digest())"
55129b31bbb6
$ sha256sum (configurations)
c44947b0970c3d164cecc9e57d59c8d3e8252fe72f7843908f66660bdb5f3772  config/sample-tess-phase5.toml
932ca3aa68b6ac1da581a1dede4053c8fb09f5a7f80057c23d9a308921b9c18b  config/tess-catalogs.toml
a4f86a96cfdbbe662a9cc8fc0bbc9938abfc058cf243f3232625600b2d6271ea  config/tess-inject-eval.toml
beff59438f601385825b9a26a287cd1966321bb29adfd340409f78de2bd28fe6  config/method-tess-4.toml
c96139e2d0195a2bf978548ec58e32471fd6a0f87f7f34bbd465973e60f11b52  config/a-plus-1.toml
81b91d5d8537103dce38c49bb0e08273816184d1d6461fd1d84dfe90b933e7a6  config/arm-b-p5-01-25.toml
b4db4694b8c1042b7eb42fbe16b5a1d2bd2f82079d8b2be0e5090dd7baf0f054  config/arm-b-p5-26-50.toml
145342d920b07e385e11cc2fbf53f83b932be5595083f0e655af0b2d0a6a44dc  config/phase5-exclude-kic.txt
```

`exclude_kic_sha256` in `config/sample-tess-phase5.toml` is the last line's value.

## Rosters (S4, S5)

- The public `Sample` records list the reserve stars. Checked against `SplitAssignment`: every star of every split is in
  `payload["stars"]`: dev-pilot 895 + 100 reserve = 995, dev-threshold 840 + 94 = 934, short-inj 200, eval 1,574 + 176 = 1,750.
- No star has a fetched, injected or withheld file without being in one of these samples: 0.
- `config/phase5-exclude-kic.txt` equals the union of the stars of all Kepler `Sample` records (sample-40 and phase1): 5,040.
- Of the pool, 206 stars lie in the Kepler field; 186 have a KIC number, 20 have none and are now left out. One star is one of the
  5,040. No star of the pool lacks a TIC row. No star has three sectors in both years.

## The draw with another seed (counts of the pool only)

`{'pool': 36658, 'hosts_in_pool': 28346, 'left_out_kepler': {'unknown': 20, 'used': 1}, 'pool_sha256': '426f9ac43a19447a5c84f556f7dd5cf03f2c37156f5f9c3ded1f28f94b28a6f1'}`

## The searched sectors (R4-1)

The new check in `analyse_star`, applied to Phase 3's evaluation field: of 1,574 fetched stars none has other files than its
searched sectors.

## The choice of A+ (A2)

Every star of a TESS sample has exactly one task (`tess_field.Star.task`), so a TIC never has signals of both variants in one
sample, and no star is in two of the open samples. The join now names the variant as well. All three choices were run again: the
files are equal but for the script's digest.

## Phase 3's assent (E1)

The record `ReviewAssent tess-4` names `70f311a6005f574f598f1e48c1f630f3eebc9fcf`; records are written once, so it cannot be
moved to a later build. The command line now refuses the sample as well.

## Arm B's bookings (A3, P6)

`B/p5dev-1` 0.00 (stopped before its first call: the room was full), `B/p5dev-1-r2` 1.666413, `B/p5dev-2` 1.665993,
`B/p5dev-1-r2-again` 0.464100; together 3.796506 USD. All 24 calls were answered as `anthropic/claude-opus-5-5`.

## Tests at the follow-up build

`uv run pytest -q`: 346 passed, 7 skipped (428.24 s).
