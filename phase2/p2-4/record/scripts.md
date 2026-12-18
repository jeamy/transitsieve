# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s611f2400"></a>
## `s611f2400`

2026-12-18 08:43:40 CET · run by M2 (anthropic/claude-opus-5-5) · Room

```js
const doc = await read("files:project/document.md").catch(()=>null);
const band = await read("files:reference/band.md");
return {hasDoc: !!doc, bandLen: band.length, sample: band.slice(0,3000)};
```

Result:

```
{
 "ok": true,
 "value": "{\"hasDoc\":false,\"bandLen\":20287,\"sample\":\"# Band\\n\\nThe dossiers in this file, in order: CHZKN-1, VTBRH-1, JFJTL-2, ZCRPX-1, RMBTK-1, LRTLM-1, DJMNL-1, KRXND-1, JPJTN-2, WKGSV-1, XJHLT-1, JGSDX-1, VTBRH-4, BXGPK-1, JPJTN-3, MDBKG-1, CDPFX-2, PTHMT-1, SFXBZ-1, XJHLT-2.\\n\\n---\\n\\n## Signal CHZKN-1\\n\\nPicture: CHZKN-1.jpg\\n\\n| Measurement | Value |\\n|---|---|\\n| Period | 33.944 d |\\n| Duration | 4.60 h |\\n| Depth | 492 ± 17 ppm |\\n| Signal-to-noise of the depth | 28.5 |\\n| Detection strength (SDE) | 74.7 |\\n| Transits with data | 40 |\\n| Odd transits' depth | 494 ± 24 ppm |\\n| Even transits' depth | 491 ± 24 ppm |\\n| Odd minus even | 0.1 σ |\\n| Depth half a period later | -29 ± 18 ppm, -1.6 σ |\\n| Share of the aperture's flux from the target | 0.993 |\\n| Share of the target's flux in the aperture | 0.829 |\\n| Centroid shift in transit | 1.00 mas, 7.8 σ |\\n| Median depth of single transits | 486 ppm |\\n| Single transits off the mean depth by over 3 σ | 0 |\\n\\n### Alternatives found by the search\\n\\n- Other signal CHZKN-2 in the same light curve, at 0.653 × this period\\n- Other signal CHZKN-3 in the same light curve, at 1.85 × this period\\n\\n### Data and cuts\\n\\n- Points used: 64,797 of 69,302 read (the rest cut by quality flags or without time or flux)\\n- Upward outliers clipped: 188\\n\\n---\\n\\n## Signal VTBRH-1\\n\\nPicture: VTBRH-1.jpg\\n\\n| Measurement | Value |\\n|---|---|\\n| Period | 51.539 d |\\n| Duration | 6.00 h |\\n| Depth | 2,915 ± 19 ppm |\\n| Signal-to-noise of the depth | 151.9 |\\n| Detection strength (SDE) | 61.2 |\\n| Transits with data | 28 |\\n| Odd transits' depth | 2,834 ± 28 ppm |\\n| Even transits' depth | 2,988 ± 26 ppm |\\n| Odd minus even | 4.0 σ |\\n| Depth half a period later | 27 ± 20 ppm, 1.4 σ |\\n| Share of the aperture's flux from the target | 0.991 |\\n| Share of the target's flux in the aperture | 0.794 |\\n| Centroid shift in transit | 2.0 mas, 37.1 σ |\\n| Median depth of single transits | 2,963 ppm |\\n| Single transits off the mean depth by over 3 σ | 11 |\\n\\n### Alternatives found by the search\\n\\n- Other signal VTBRH-2 in the same light curve, at 0.513 × this period\\n- Other signal VTBRH-3 in the same light curve, at 0.115 × this period\\n- Other signal VTBRH-4 in the same light curve, at 0.0462 × this period\\n\\n### Data and cuts\\n\\n- Points used: 64,793 of 69,302 read (the rest cut by quality flags or without time or flux)\\n- Upward outliers clipped: 152\\n\\n---\\n\\n## Signal JFJTL-2\\n\\nPicture: JFJTL-2.jpg\\n\\n| Measurement | Value |\\n|---|---|\\n| Period | 29.727 d |\\n| Duration | 3.80 h |\\n| Depth | 1,355 ± 35 ppm |\\n| Signal-to-noise of the depth | 39.2 |\\n| Detection strength (SDE) | 63.9 |\\n| Transits with data | 37 |\\n| Odd transits' depth | 1,329 ± 48 ppm |\\n| Even transits' depth | 1,383 ± 49 ppm |\\n| Odd minus even | 0.8 σ |\\n| Depth half a period later | 46 ± 38 ppm, 1.2 σ |\\n| Share of the aperture's flux from the target | 0.961 |\\n| Share of the target's flux in the aperture | 0.821 |\\n| Centroid shift in transit | 1.9 mas, 24.1 σ |\\n| Median depth of single transits | 1,311 ppm |\\n| Single transits off the mean depth by over 3 σ | 3 |\\n\\n### Alternatives \"}",
 "reads": [
  "files:project/document.md",
  "files:reference/band.md"
 ],
 "ms": 0
}
```

<a id="sc08b61d8"></a>
## `sc08b61d8`

2026-12-18 08:43:46 CET · run by M1 (google/gemini-4-neon) · Room

```js
const band = await read("files:reference/band.md");
// Split band by signal headings
const sections = {};
const parts = band.split(/\n(?=##\s+)/);
for (const p of parts) {
  const m = p.match(/^##\s+(?:\d+\.\s+)?([A-Z0-9-]+)/);
  if (m) sections[m[1]] = p;
}

const checks = {
  "ZCRPX-1": ["300 ± 16 ppm", "7.60 h", "69.805 d", "19", "298 ± 23 ppm", "302 ± 23 ppm", "0.1 σ", "28 ± 17 ppm", "1.7 σ", "1.1 mas", "13.7 σ", "1.000"],
  "RMBTK-1": ["319 ± 20 ppm", "6.00 h", "29.036 d", "0.4 σ", "4 ± 16 ppm", "0.3 σ", "1.0 mas", "10.5 σ", "1.02"],
  "CHZKN-1": ["492 ± 17 ppm", "4.60 h", "28.5", "0.1 σ", "-29 ± 18 ppm", "-1.6 σ", "486 ppm", "1.00 mas", "7.8 σ"],
  "LRTLM-1": ["262 ± 21 ppm", "5.40 h", "91.556 d", "15", "0.2 σ", "0.9 σ", "0.68 mas", "12.5"],
  "DJMNL-1": ["306 ± 24 ppm", "6.80 h", "75.092 d", "0.7 σ", "-1.4 σ", "1.5 mas", "0.6 σ", "0.728"],
  "JFJTL-2": ["1,355 ± 35 ppm", "3.80 h", "39.2", "0.8 σ", "1.2 σ", "1.9 mas", "24.1 σ"],
  "SFXBZ-1": ["171 ± 11 ppm", "2.00 h", "3.5828 d", "377", "0.2 σ", "1.4 σ", "0.59 mas", "1.3 σ", "0.876"],
  "VTBRH-4": ["230 ± 7 ppm", "2.00 h", "2.3830 d", "0.5 σ", "-0.3 σ", "0.28 mas", "0.7 σ"],
  "JPJTN-3": ["200 ± 12 ppm", "3.20 h", "0.7 σ", "-23 ± 12 ppm", "-1.8 σ", "0.55 mas", "7.4 σ", "0.953"],
  "MDBKG-1": ["158 ± 11 ppm", "4.40 h", "0.5 σ", "-0.2 σ", "3.6 mas", "9.4 σ"],
  "KRXND-1": ["424 ± 19 ppm", "4.00 h", "11.419 d", "372 ± 27 ppm", "472 ± 26 ppm", "2.7 σ", "0.60 mas", "1.2 σ"],
  "JPJTN-2": ["419 ± 20 ppm", "2.40 h", "1.7 σ", "0.80 mas", "7.2 σ", "0.953"],
  "BXGPK-1": ["118 ± 11 ppm", "11.2", "35.1", "134 ± 14 ppm", "99 ± 15 ppm", "1.7 σ", "1.6 mas", "10.6 σ"],
  "CDPFX-2": ["435 ± 26 ppm", "1.60 h", "4.5370 d", "1.2 σ", "33 ± 27 ppm", "1.3 σ", "391 ppm", "0.72 mas", "1.4 σ", "0.732", "35.2"],
  "XJHLT-2": ["154 ± 15 ppm", "10.5", "22.0", "0.65 mas", "12.7 σ"],
  "VTBRH-1": ["2,915 ± 19 ppm", "6.00 h", "2,834 ± 28 ppm", "2,988 ± 26 ppm", "4.0 σ", "2.0 mas", "37.1 σ", "11", "27 ± 20 ppm", "1.4 σ"],
  "PTHMT-1": ["147 ± 9 ppm", "17.8 h", "81.053 d", "13", "117 ± 14 ppm", "167 ± 11 ppm", "2.8 σ", "19 ± 8 ppm", "2.2 σ", "10 mas"],
  "JGSDX-1": ["81 ± 1 ppm", "14.4 h", "3.4 σ", "117 mas", "9.6 σ", "22"],
  "WKGSV-1": ["315 ± 2 ppm", "10.8 h", "331 ± 3 ppm", "300 ± 3 ppm", "6.8 σ", "91 mas", "5.5 σ", "48"],
  "XJHLT-1": ["206 ± 5 ppm", "0.68368 d", "218 ± 5 ppm", "47.5 σ"]
};

const missing = {};
for (const [sig, vals] of Object.entries(checks)) {
  const txt = sections[sig] || "";
  if (!txt) { missing[sig] = ["NO SECTION"]; continue; }
  const m = vals.filter(v => !txt.includes(v));
  if (m.length) missing[sig] = m;
}
return { foundSections: Object.keys(sections).length, missing };
```

Result:

```
{
 "ok": true,
 "value": "{\"foundSections\":1,\"missing\":{\"ZCRPX-1\":[\"NO SECTION\"],\"RMBTK-1\":[\"NO SECTION\"],\"CHZKN-1\":[\"NO SECTION\"],\"LRTLM-1\":[\"NO SECTION\"],\"DJMNL-1\":[\"NO SECTION\"],\"JFJTL-2\":[\"NO SECTION\"],\"SFXBZ-1\":[\"NO SECTION\"],\"VTBRH-4\":[\"NO SECTION\"],\"JPJTN-3\":[\"NO SECTION\"],\"MDBKG-1\":[\"NO SECTION\"],\"KRXND-1\":[\"NO SECTION\"],\"JPJTN-2\":[\"NO SECTION\"],\"BXGPK-1\":[\"NO SECTION\"],\"CDPFX-2\":[\"NO SECTION\"],\"XJHLT-2\":[\"NO SECTION\"],\"VTBRH-1\":[\"NO SECTION\"],\"PTHMT-1\":[\"NO SECTION\"],\"JGSDX-1\":[\"NO SECTION\"],\"WKGSV-1\":[\"NO SECTION\"],\"XJHLT-1\":[\"NO SECTION\"]}}",
 "reads": [
  "files:reference/band.md"
 ],
 "ms": 0
}
```

<a id="s186de346"></a>
## `s186de346`

2026-12-18 08:43:55 CET · run by M2 (anthropic/claude-opus-5-5) · Room

```js
const band = await read("files:reference/band.md");
const parts = band.split("## Signal ").slice(1);
const d={}; for(const p of parts){d[p.split("\n")[0].trim()]=p;}
const checks={ZCRPX:["300 ± 16","7.60","69.805","1.1 mas, 13.7","1.000"],RMBTK:["319 ± 20","29.036","1.0 mas, 10.5","1.02 ×"],LRTLM:["262 ± 21","91.556","0.68","12.5"],DJMNL:["306 ± 24","75.092","1.5 mas, 0.6","0.728"],SFXBZ:["171 ± 11","3.5828","377","0.876","0.59 mas, 1.3"],VTBRH4:["230 ± 7","2.3830","0.28 mas, 0.7"],JPJTN3:["200 ± 12","-23 ± 12","0.55 mas, 7.4","0.953"],MDBKG:["158 ± 11","3.6 mas, 9.4"],KRXND:["372 ± 27","472 ± 26","2.7 σ","0.60 mas, 1.2"],JPJTN2:["419 ± 20","1.7 σ","0.80 mas, 7.2"],BXGPK:["118 ± 11","11.2","35.1","134 ± 14","1.6 mas, 10.6"],CDPFX:["435 ± 26","4.5370","391","0.732","35.2","0.72 mas, 1.4"],XJHLT2:["154 ± 15","10.5","22.0","0.65 mas, 12.7"],PTHMT:["147 ± 9","17.8","81.053","117 ± 14","19 ± 8","10 mas"],JGSDX:["81 ± 1","14.4","117 mas, 9.6"],WKGSV:["315 ± 2","10.8","331 ± 3","91 mas, 5.5"],XJHLT1:["206 ± 5","0.68368","218 ± 5"]};
const map={VTBRH4:"VTBRH-4",JPJTN3:"JPJTN-3",JPJTN2:"JPJTN-2",XJHLT2:"XJHLT-2",XJHLT1:"XJHLT-1",CDPFX:"CDPFX-2"};
const miss={};for(const k in checks){const id=map[k]||k+"-1";const t=d[id]||"";for(const s of checks[k])if(!t.includes(s))(miss[id]=miss[id]||[]).push(s);}
return miss;
```

Result:

```
{
 "ok": true,
 "value": "{}",
 "reads": [
  "files:reference/band.md"
 ],
 "ms": 0
}
```

<a id="sfa6b5f72"></a>
## `sfa6b5f72`

2026-12-18 08:44:07 CET · run by M1 (google/gemini-4-neon) · Room

```js
const checks = {
  "ZCRPX-1": ["300 ± 16 ppm", "7.60 h", "69.805 d", "19", "298 ± 23 ppm", "302 ± 23 ppm", "0.1 σ", "28 ± 17 ppm", "1.7 σ", "1.1 mas", "13.7 σ", "1.000"],
  "RMBTK-1": ["319 ± 20 ppm", "6.00 h", "29.036 d", "0.4 σ", "4 ± 16 ppm", "0.3 σ", "1.0 mas", "10.5 σ", "1.02"],
  "CHZKN-1": ["492 ± 17 ppm", "4.60 h", "28.5", "0.1 σ", "-29 ± 18 ppm", "-1.6 σ", "486 ppm", "1.00 mas", "7.8 σ"],
  "LRTLM-1": ["262 ± 21 ppm", "5.40 h", "91.556 d", "15", "0.2 σ", "0.9 σ", "0.68 mas", "12.5"],
  "DJMNL-1": ["306 ± 24 ppm", "6.80 h", "75.092 d", "0.7 σ", "-1.4 σ", "1.5 mas", "0.6 σ", "0.728"],
  "JFJTL-2": ["1,355 ± 35 ppm", "3.80 h", "39.2", "0.8 σ", "1.2 σ", "1.9 mas", "24.1 σ"],
  "SFXBZ-1": ["171 ± 11 ppm", "2.00 h", "3.5828 d", "377", "0.2 σ", "1.4 σ", "0.59 mas", "1.3 σ", "0.876"],
  "VTBRH-4": ["230 ± 7 ppm", "2.00 h", "2.3830 d", "0.5 σ", "-0.3 σ", "0.28 mas", "0.7 σ"],
  "JPJTN-3": ["200 ± 12 ppm", "3.20 h", "0.7 σ", "-23 ± 12 ppm", "-1.8 σ", "0.55 mas", "7.4 σ", "0.953"],
  "MDBKG-1": ["158 ± 11 ppm", "4.40 h", "0.5 σ", "-0.2 σ", "3.6 mas", "9.4 σ"],
  "KRXND-1": ["424 ± 19 ppm", "4.00 h", "11.419 d", "372 ± 27 ppm", "472 ± 26 ppm", "2.7 σ", "0.60 mas", "1.2 σ"],
  "JPJTN-2": ["419 ± 20 ppm", "2.40 h", "1.7 σ", "0.80 mas", "7.2 σ", "0.953"],
  "BXGPK-1": ["118 ± 11 ppm", "11.2", "35.1", "134 ± 14 ppm", "99 ± 15 ppm", "1.7 σ", "1.6 mas", "10.6 σ"],
  "CDPFX-2": ["435 ± 26 ppm", "1.60 h", "4.5370 d", "1.2 σ", "33 ± 27 ppm", "1.3 σ", "391 ppm", "0.72 mas", "1.4 σ", "0.732", "35.2"],
  "XJHLT-2": ["154 ± 15 ppm", "10.5", "22.0", "0.65 mas", "12.7 σ"],
  "VTBRH-1": ["2,915 ± 19 ppm", "6.00 h", "2,834 ± 28 ppm", "2,988 ± 26 ppm", "4.0 σ", "2.0 mas", "37.1 σ", "11", "27 ± 20 ppm", "1.4 σ"],
  "PTHMT-1": ["147 ± 9 ppm", "17.8 h", "81.053 d", "13", "117 ± 14 ppm", "167 ± 11 ppm", "2.8 σ", "19 ± 8 ppm", "2.2 σ", "10 mas"],
  "JGSDX-1": ["81 ± 1 ppm", "14.4 h", "3.4 σ", "117 mas", "9.6 σ", "22"],
  "WKGSV-1": ["315 ± 2 ppm", "10.8 h", "331 ± 3 ppm", "300 ± 3 ppm", "6.8 σ", "91 mas", "5.5 σ", "48"],
  "XJHLT-1": ["206 ± 5 ppm", "0.68368 d", "218 ± 5 ppm", "47.5 σ"]
};

const missing = {};
for (const [sig, vals] of Object.entries(checks)) {
  const txt = await read(`files:reference/${sig}.md`);
  const m = vals.filter(v => !txt.includes(v));
  if (m.length) missing[sig] = m;
}
return { checked: Object.keys(checks).length, missing };
```

Result:

```
{
 "ok": true,
 "value": "{\"checked\":20,\"missing\":{}}",
 "reads": [
  "files:reference/ZCRPX-1.md",
  "files:reference/RMBTK-1.md",
  "files:reference/CHZKN-1.md",
  "files:reference/LRTLM-1.md",
  "files:reference/DJMNL-1.md",
  "files:reference/JFJTL-2.md",
  "files:reference/SFXBZ-1.md",
  "files:reference/VTBRH-4.md",
  "files:reference/JPJTN-3.md",
  "files:reference/MDBKG-1.md",
  "files:reference/KRXND-1.md",
  "files:reference/JPJTN-2.md",
  "files:reference/BXGPK-1.md",
  "files:reference/CDPFX-2.md",
  "files:reference/XJHLT-2.md",
  "files:reference/VTBRH-1.md",
  "files:reference/PTHMT-1.md",
  "files:reference/JGSDX-1.md",
  "files:reference/WKGSV-1.md",
  "files:reference/XJHLT-1.md"
 ],
 "ms": 0
}
```
