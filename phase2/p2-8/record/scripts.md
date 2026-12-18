# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s270330cc"></a>
## `s270330cc`

2026-12-18 10:55:49 CET · run by M3 (google/gemini-4-neon) · Room

```js
const signals = [
  "ZNZPM-1","ZNZPM-2","FJCVW-1","DWGHM-2","DWGHM-1","CBTVT-1","DWGHM-5",
  "GHWRG-1","LBKPJ-1","DWGHM-3","LBLPZ-1","VGTGS-1","BFXLJ-1","TMTNS-1",
  "DKNVS-1","SFSVV-1","TPDSB-1","BJXGJ-1","HHNNK-1","HNTMP-1"
];

const checks = {
  "ZNZPM-1": ["3.5465 d", "2.00 h", "379 ± 14 ppm", "26.4", "106.1", "368", "0.7 σ", "2 ± 14 ppm", "0.2 σ", "0.42 mas", "378 ppm", "0.740"],
  "ZNZPM-2": ["5.7007 d", "1.60 h", "296 ± 20 ppm", "15.1", "230", "0.5 σ", "-19 ± 21 ppm", "-0.9 σ", "0.56 mas", "0.1 σ", "0.740"],
  "FJCVW-1": ["16.331 d", "3.80 h", "119 ± 8 ppm", "15.7", "66", "0.7 σ", "0.52 mas", "0.0 σ", "-16 ± 8 ppm", "-2.1 σ"],
  "DWGHM-2": ["5.1012 d", "2.40 h", "60 ± 2 ppm", "24.4", "239", "0.5 σ", "-4 ± 2 ppm", "-1.4 σ", "0.18 mas", "0.1 σ", "0.961"],
  "DWGHM-1": ["3.9512 d", "55 ± 2 ppm", "25.9", "312", "1.9 σ", "0 ± 2 ppm", "0.1 σ", "0.20 mas", "1.3 σ"],
  "CBTVT-1": ["97.884 d", "4.80 h", "262 ± 15 ppm", "17.9", "10", "0.5 σ", "-9 ± 14 ppm", "-0.7 σ", "0.62 mas"],
  "DWGHM-5": ["53 ± 3 ppm", "17.6", "33.8", "0.2 σ", "4 ± 3 ppm", "1.5 σ", "0.84 mas", "3.2 σ"],
  "GHWRG-1": ["25.867 d", "6.20 h", "38 ± 3 ppm", "11.7", "11.6", "1.7 σ", "2 ± 3 ppm", "0.5 σ", "0.75 mas", "1.5 σ"],
  "LBKPJ-1": ["162 ± 11 ppm", "5.20 h", "45", "-32 ± 12 ppm", "-2.7 σ", "134 ppm", "1.1 mas", "2.8 σ", "0.445"],
  "DWGHM-3": ["58 ± 3 ppm", "10 ± 3 ppm", "3.7 σ", "0.40 mas", "1.9 σ"],
  "LBLPZ-1": ["7.2155 d", "70 ± 5 ppm", "15.2", "190", "1.8 σ", "61 ± 6 ppm", "78 ± 6 ppm", "0.23 mas", "7.8 σ"],
  "VGTGS-1": ["123 ± 12 ppm", "10.5", "24.6", "0.8 σ", "0.72 mas", "13.0 σ"],
  "BFXLJ-1": ["58.074 d", "2.20 h", "552 ± 14 ppm", "38.1", "1.5 σ", "1.4 mas", "10.9 σ"],
  "TMTNS-1": ["950 ± 25 ppm", "0.6 σ", "-12 ± 25 ppm", "-0.5 σ", "3.3 mas", "11.3 σ", "0.867"],
  "DKNVS-1": ["884 ± 22 ppm", "1.0 σ", "5.4 mas", "13.4 σ", "0.990"],
  "SFSVV-1": ["690 ± 32 ppm", "1.0 σ", "4.1 mas", "20.8 σ", "0.755"],
  "TPDSB-1": ["551 ± 26 ppm", "27", "2.1 mas", "21.8 σ", "0.0116"],
  "BJXGJ-1": ["416 ± 23 ppm", "0.1 σ", "1.3 mas", "29.6 σ", "45 ± 22 ppm", "2.1 σ"],
  "HHNNK-1": ["229 ± 18 ppm", "16.3", "2.0 mas", "37.1 σ", "0.938"],
  "HNTMP-1": ["651 ± 17 ppm", "2.6 σ", "698 ± 25 ppm", "607 ± 24 ppm", "1.7 mas", "37.1 σ"]
};

const missing = {};
for (const sig of signals) {
  const txt = await read(`files:reference/${sig}.md`);
  for (const val of checks[sig]) {
    if (!txt.includes(val)) {
      if (!missing[sig]) missing[sig] = [];
      missing[sig].push(val);
    }
  }
}
return { missingCount: Object.keys(missing).length, missing };
```

Result:

```
{
 "ok": true,
 "value": "{\"missingCount\":0,\"missing\":{}}",
 "reads": [
  "files:reference/ZNZPM-1.md",
  "files:reference/ZNZPM-2.md",
  "files:reference/FJCVW-1.md",
  "files:reference/DWGHM-2.md",
  "files:reference/DWGHM-1.md",
  "files:reference/CBTVT-1.md",
  "files:reference/DWGHM-5.md",
  "files:reference/GHWRG-1.md",
  "files:reference/LBKPJ-1.md",
  "files:reference/DWGHM-3.md",
  "files:reference/LBLPZ-1.md",
  "files:reference/VGTGS-1.md",
  "files:reference/BFXLJ-1.md",
  "files:reference/TMTNS-1.md",
  "files:reference/DKNVS-1.md",
  "files:reference/SFSVV-1.md",
  "files:reference/TPDSB-1.md",
  "files:reference/BJXGJ-1.md",
  "files:reference/HHNNK-1.md",
  "files:reference/HNTMP-1.md"
 ],
 "ms": 0
}
```
