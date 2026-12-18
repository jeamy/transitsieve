# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s62cedb75"></a>
## `s62cedb75`

2026-12-18 07:53:29 CET · run by M2 (google/gemini-4-neon) · Room

```js
const ranking = [
  [11, "MRRWH-1"], [12, "MRRWH-2"], [13, "RRCPW-2"], [14, "BKBLK-1"],
  [15, "DNPXS-1"], [16, "GZKJM-1"], [17, "ZHSTZ-1"], [18, "SJGWT-1"],
  [19, "PDFZV-1"], [20, "BFXHR-1"], [21, "CNBTL-1"], [22, "MZXBL-1"],
  [23, "PZMVV-1"], [24, "HJVGH-1"], [25, "WLHSJ-1"], [26, "TCHKL-1"],
  [27, "KNTCF-1"], [28, "LJWHL-1"], [29, "VVPKT-1"], [30, "NNMJH-1"]
];

const indexText = await read("files:reference/index.md");
const expectedIds = [...indexText.matchAll(/\b([A-Z]{5}-\d)\b/g)].map(m => m[1]);
const uniqueExpected = [...new Set(expectedIds)];

const ranks = ranking.map(r => r[0]);
const ids = ranking.map(r => r[1]);
const contiguous = ranks.length === 20 && ranks.every((r, i) => r === 11 + i);
const uniqueIds = new Set(ids).size === 20;
const missing = uniqueExpected.filter(id => !ids.includes(id));
const extra = ids.filter(id => !uniqueExpected.includes(id));

// Measurements cited in Evidence per signal
const cited = {
  "MRRWH-1": ["178 ± 5 ppm", "3.20 h"],
  "MRRWH-2": ["105 ± 4 ppm", "3.20 h"],
  "RRCPW-2": ["262 ± 5 ppm", "4.60 h", "5.6 σ"],
  "BKBLK-1": ["2,152 ± 22 ppm", "6.40 h"],
  "DNPXS-1": ["113 ± 8 ppm", "1.8 σ", "0.3 σ"],
  "GZKJM-1": ["7.80 h", "1.3 σ", "0.1 σ"],
  "ZHSTZ-1": ["2,807 ± 3 ppm", "20.0 σ"],
  "SJGWT-1": ["0.4 σ", "4.9 σ"],
  "PDFZV-1": ["0.79670 d", "7.1 σ"],
  "BFXHR-1": ["6.7 σ"],
  "CNBTL-1": ["1.07 d"],
  "MZXBL-1": ["2.2 σ"],
  "PZMVV-1": ["136 ± 47 ppm", "2.9 σ"],
  "HJVGH-1": ["3.7 σ"],
  "WLHSJ-1": ["16.1 σ"],
  "TCHKL-1": ["0.50 mas", "37.1 σ"],
  "KNTCF-1": ["28.0 σ"],
  "LJWHL-1": ["40 mas", "9.5 σ", "10.6 h"],
  "VVPKT-1": ["37.1 σ", "3.2 σ"],
  "NNMJH-1": ["8.5 σ", "7.6 σ"]
};

const mismatches = [];
for (const [id, vals] of Object.entries(cited)) {
  const dossier = await read(`files:reference/${id}.md`);
  for (const v of vals) {
    if (!dossier.includes(v)) {
      mismatches.push({ id, value: v });
    }
  }
}

return {
  contiguous,
  uniqueIds,
  count: ids.length,
  missing,
  extra,
  totalMeasurementsChecked: Object.values(cited).flat().length,
  mismatches
};
```

Result:

```
{
 "ok": false,
 "error": "Error: a script reads at most 20 files",
 "kind": "script",
 "reads": [
  "files:reference/index.md",
  "files:reference/MRRWH-1.md",
  "files:reference/MRRWH-2.md",
  "files:reference/RRCPW-2.md",
  "files:reference/BKBLK-1.md",
  "files:reference/DNPXS-1.md",
  "files:reference/GZKJM-1.md",
  "files:reference/ZHSTZ-1.md",
  "files:reference/SJGWT-1.md",
  "files:reference/PDFZV-1.md",
  "files:reference/BFXHR-1.md",
  "files:reference/CNBTL-1.md",
  "files:reference/MZXBL-1.md",
  "files:reference/PZMVV-1.md",
  "files:reference/HJVGH-1.md",
  "files:reference/WLHSJ-1.md",
  "files:reference/TCHKL-1.md",
  "files:reference/KNTCF-1.md",
  "files:reference/LJWHL-1.md",
  "files:reference/VVPKT-1.md"
 ],
 "ms": 0
}
```

<a id="s8150c4c2"></a>
## `s8150c4c2`

2026-12-18 07:53:42 CET · run by M2 (google/gemini-4-neon) · Room

```js
const ranking = [
  [11, "MRRWH-1"], [12, "MRRWH-2"], [13, "RRCPW-2"], [14, "BKBLK-1"],
  [15, "DNPXS-1"], [16, "GZKJM-1"], [17, "ZHSTZ-1"], [18, "SJGWT-1"],
  [19, "PDFZV-1"], [20, "BFXHR-1"], [21, "CNBTL-1"], [22, "MZXBL-1"],
  [23, "PZMVV-1"], [24, "HJVGH-1"], [25, "WLHSJ-1"], [26, "TCHKL-1"],
  [27, "KNTCF-1"], [28, "LJWHL-1"], [29, "VVPKT-1"], [30, "NNMJH-1"]
];

const indexText = await read("files:reference/index.md");
const bandText = await read("files:reference/band.md");

const expectedIds = [...new Set([...indexText.matchAll(/\b([A-Z]{5}-\d)\b/g)].map(m => m[1]))];
const ranks = ranking.map(r => r[0]);
const ids = ranking.map(r => r[1]);
const contiguous = ranks.length === 20 && ranks.every((r, i) => r === 11 + i);
const uniqueIds = new Set(ids).size === 20;
const missing = expectedIds.filter(id => !ids.includes(id));
const extra = ids.filter(id => !expectedIds.includes(id));

// Split band.md into per-signal sections
const sections = {};
const parts = bandText.split(/^##\s+/m);
for (const p of parts) {
  const m = p.match(/^([A-Z]{5}-\d)\b/);
  if (m) sections[m[1]] = p;
}

const cited = {
  "MRRWH-1": ["178 ± 5 ppm", "3.20 h"],
  "MRRWH-2": ["105 ± 4 ppm", "3.20 h"],
  "RRCPW-2": ["262 ± 5 ppm", "4.60 h", "5.6 σ"],
  "BKBLK-1": ["2,152 ± 22 ppm", "6.40 h"],
  "DNPXS-1": ["113 ± 8 ppm", "1.8 σ", "0.3 σ"],
  "GZKJM-1": ["7.80 h", "1.3 σ", "0.1 σ"],
  "ZHSTZ-1": ["2,807 ± 3 ppm", "20.0 σ"],
  "SJGWT-1": ["0.4 σ", "4.9 σ"],
  "PDFZV-1": ["0.79670 d", "7.1 σ"],
  "BFXHR-1": ["6.7 σ"],
  "CNBTL-1": ["1.07 d"],
  "MZXBL-1": ["2.2 σ"],
  "PZMVV-1": ["136 ± 47 ppm", "2.9 σ"],
  "HJVGH-1": ["3.7 σ"],
  "WLHSJ-1": ["16.1 σ"],
  "TCHKL-1": ["0.50 mas", "37.1 σ"],
  "KNTCF-1": ["28.0 σ"],
  "LJWHL-1": ["40 mas", "9.5 σ", "10.6 h"],
  "VVPKT-1": ["37.1 σ", "3.2 σ"],
  "NNMJH-1": ["8.5 σ", "7.6 σ"]
};

const mismatches = [];
let sectionsFound = Object.keys(sections).length;
for (const [id, vals] of Object.entries(cited)) {
  const sec = sections[id] || "";
  for (const v of vals) {
    if (!sec.includes(v)) {
      mismatches.push({ id, value: v });
    }
  }
}

return {
  contiguous,
  uniqueIds,
  count: ids.length,
  missing,
  extra,
  sectionsFound,
  totalMeasurementsChecked: Object.values(cited).flat().length,
  mismatches
};
```

Result:

```
{
 "ok": true,
 "value": "{\"contiguous\":true,\"uniqueIds\":true,\"count\":20,\"missing\":[],\"extra\":[],\"sectionsFound\":0,\"totalMeasurementsChecked\":38,\"mismatches\":[{\"id\":\"MRRWH-1\",\"value\":\"178 ± 5 ppm\"},{\"id\":\"MRRWH-1\",\"value\":\"3.20 h\"},{\"id\":\"MRRWH-2\",\"value\":\"105 ± 4 ppm\"},{\"id\":\"MRRWH-2\",\"value\":\"3.20 h\"},{\"id\":\"RRCPW-2\",\"value\":\"262 ± 5 ppm\"},{\"id\":\"RRCPW-2\",\"value\":\"4.60 h\"},{\"id\":\"RRCPW-2\",\"value\":\"5.6 σ\"},{\"id\":\"BKBLK-1\",\"value\":\"2,152 ± 22 ppm\"},{\"id\":\"BKBLK-1\",\"value\":\"6.40 h\"},{\"id\":\"DNPXS-1\",\"value\":\"113 ± 8 ppm\"},{\"id\":\"DNPXS-1\",\"value\":\"1.8 σ\"},{\"id\":\"DNPXS-1\",\"value\":\"0.3 σ\"},{\"id\":\"GZKJM-1\",\"value\":\"7.80 h\"},{\"id\":\"GZKJM-1\",\"value\":\"1.3 σ\"},{\"id\":\"GZKJM-1\",\"value\":\"0.1 σ\"},{\"id\":\"ZHSTZ-1\",\"value\":\"2,807 ± 3 ppm\"},{\"id\":\"ZHSTZ-1\",\"value\":\"20.0 σ\"},{\"id\":\"SJGWT-1\",\"value\":\"0.4 σ\"},{\"id\":\"SJGWT-1\",\"value\":\"4.9 σ\"},{\"id\":\"PDFZV-1\",\"value\":\"0.79670 d\"},{\"id\":\"PDFZV-1\",\"value\":\"7.1 σ\"},{\"id\":\"BFXHR-1\",\"value\":\"6.7 σ\"},{\"id\":\"CNBTL-1\",\"value\":\"1.07 d\"},{\"id\":\"MZXBL-1\",\"value\":\"2.2 σ\"},{\"id\":\"PZMVV-1\",\"value\":\"136 ± 47 ppm\"},{\"id\":\"PZMVV-1\",\"value\":\"2.9 σ\"},{\"id\":\"HJVGH-1\",\"value\":\"3.7 σ\"},{\"id\":\"WLHSJ-1\",\"value\":\"16.1 σ\"},{\"id\":\"TCHKL-1\",\"value\":\"0.50 mas\"},{\"id\":\"TCHKL-1\",\"value\":\"37.1 σ\"},{\"id\":\"KNTCF-1\",\"value\":\"28.0 σ\"},{\"id\":\"LJWHL-1\",\"value\":\"40 mas\"},{\"id\":\"LJWHL-1\",\"value\":\"9.5 σ\"},{\"id\":\"LJWHL-1\",\"value\":\"10.6 h\"},{\"id\":\"VVPKT-1\",\"value\":\"37.1 σ\"},{\"id\":\"VVPKT-1\",\"value\":\"3.2 σ\"},{\"id\":\"NNMJH-1\",\"value\":\"8.5 σ\"},{\"id\":\"NNMJH-1\",\"value\":\"7.6 σ\"}]}",
 "reads": [
  "files:reference/index.md",
  "files:reference/band.md"
 ],
 "ms": 0
}
```

<a id="sfebe1871"></a>
## `sfebe1871`

2026-12-18 07:54:01 CET · run by M2 (google/gemini-4-neon) · Room

```js
const ranking = [
  [11, "MRRWH-1"], [12, "MRRWH-2"], [13, "RRCPW-2"], [14, "BKBLK-1"],
  [15, "DNPXS-1"], [16, "GZKJM-1"], [17, "ZHSTZ-1"], [18, "SJGWT-1"],
  [19, "PDFZV-1"], [20, "BFXHR-1"], [21, "CNBTL-1"], [22, "MZXBL-1"],
  [23, "PZMVV-1"], [24, "HJVGH-1"], [25, "WLHSJ-1"], [26, "TCHKL-1"],
  [27, "KNTCF-1"], [28, "LJWHL-1"], [29, "VVPKT-1"], [30, "NNMJH-1"]
];

const indexText = await read("files:reference/index.md");
const bandText = await read("files:reference/band.md");

const expectedIds = [...new Set([...indexText.matchAll(/\b([A-Z]{5}-\d)\b/g)].map(m => m[1]))];
const ranks = ranking.map(r => r[0]);
const ids = ranking.map(r => r[1]);
const contiguous = ranks.length === 20 && ranks.every((r, i) => r === 11 + i);
const uniqueIds = new Set(ids).size === 20;
const missing = expectedIds.filter(id => !ids.includes(id));
const extra = ids.filter(id => !expectedIds.includes(id));

const sections = {};
const parts = bandText.split(/^##\s+Signal\s+/m);
for (const p of parts) {
  const m = p.match(/^([A-Z]{5}-\d)\b/);
  if (m) sections[m[1]] = p;
}

const cited = {
  "MRRWH-1": ["178 ± 5 ppm", "3.20 h"],
  "MRRWH-2": ["105 ± 4 ppm", "3.20 h"],
  "RRCPW-2": ["262 ± 5 ppm", "4.60 h", "5.6 σ"],
  "BKBLK-1": ["2,152 ± 22 ppm", "6.40 h"],
  "DNPXS-1": ["113 ± 8 ppm", "1.8 σ", "0.3 σ"],
  "GZKJM-1": ["7.80 h", "1.3 σ", "0.1 σ"],
  "ZHSTZ-1": ["2,807 ± 3 ppm", "20.0 σ"],
  "SJGWT-1": ["0.4 σ", "4.9 σ"],
  "PDFZV-1": ["0.79670 d", "7.1 σ"],
  "BFXHR-1": ["6.7 σ"],
  "CNBTL-1": ["1.07 d"],
  "MZXBL-1": ["2.2 σ"],
  "PZMVV-1": ["136 ± 47 ppm", "2.9 σ"],
  "HJVGH-1": ["3.7 σ"],
  "WLHSJ-1": ["16.1 σ"],
  "TCHKL-1": ["0.50 mas", "37.1 σ"],
  "KNTCF-1": ["28.0 σ"],
  "LJWHL-1": ["40 mas", "9.5 σ", "10.6 h"],
  "VVPKT-1": ["37.1 σ", "3.2 σ"],
  "NNMJH-1": ["8.5 σ", "7.6 σ"]
};

const mismatches = [];
for (const [id, vals] of Object.entries(cited)) {
  const sec = sections[id] || "";
  for (const v of vals) {
    if (!sec.includes(v)) {
      mismatches.push({ id, value: v });
    }
  }
}

return {
  contiguous,
  uniqueIds,
  count: ids.length,
  missing,
  extra,
  sectionsFound: Object.keys(sections).length,
  totalMeasurementsChecked: Object.values(cited).flat().length,
  mismatches
};
```

Result:

```
{
 "ok": true,
 "value": "{\"contiguous\":true,\"uniqueIds\":true,\"count\":20,\"missing\":[],\"extra\":[],\"sectionsFound\":20,\"totalMeasurementsChecked\":38,\"mismatches\":[]}",
 "reads": [
  "files:reference/index.md",
  "files:reference/band.md"
 ],
 "ms": 0
}
```
