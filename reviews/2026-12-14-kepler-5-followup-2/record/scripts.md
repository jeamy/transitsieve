# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s0d88d607"></a>
## `s0d88d607`

2026-12-15 17:12:48 CET · run by M1 (google/gemini-4-neon) · Table A

```js
async function sha256(bytes) {
  const buf = await crypto.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, "0")).join("");
}

const enc = new TextEncoder();

const files = [
  "config/method-kepler-5.toml",
  "src/transitsieve/analysis/bls.cu",
  "scripts/build-cuda.sh",
  "uv.lock",
];

const hashes = {};
for (const f of files) {
  const txt = await read("repo:" + f);
  hashes[f] = await sha256(enc.encode(txt));
}

const evalFiles = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py",
].sort();

const chunks = [];
let totalLen = 0;
for (const name of evalFiles) {
  const nameBytes = enc.encode(name + "\0");
  const bodyBytes = enc.encode(await read("repo:src/transitsieve/evaluate/" + name));
  chunks.push(nameBytes, bodyBytes);
  totalLen += nameBytes.length + bodyBytes.length;
}
const combined = new Uint8Array(totalLen);
let off = 0;
for (const c of chunks) {
  combined.set(c, off);
  off += c.length;
}
const evalFull = await sha256(combined);

return {
  hashes,
  evaluator_digest: evalFull.slice(0, 12),
  evaluator_full: evalFull,
};
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [],
 "ms": 0
}
```

<a id="s547a5332"></a>
## `s547a5332`

2026-12-15 17:13:11 CET · run by M1 (google/gemini-4-neon) · Table A

```js
function utf8(str) {
  const out = [];
  for (let i = 0; i < str.length; i++) {
    let c = str.charCodeAt(i);
    if (c < 0x80) out.push(c);
    else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
    else if (c >= 0xd800 && c <= 0xdbff && i + 1 < str.length) {
      const cp = 0x10000 + ((c - 0xd800) << 10) + (str.charCodeAt(++i) - 0xdc00);
      out.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 0x3f), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
    } else out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
  }
  return out;
}

const K = [
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
];

function sha256(bytes) {
  const len = bytes.length;
  const padLen = ((len + 9 + 63) & ~63);
  const m = new Uint8Array(padLen);
  m.set(bytes);
  m[len] = 0x80;
  const hi = Math.floor((len * 8) / 0x100000000);
  const lo = (len * 8) >>> 0;
  m[padLen - 8] = (hi >>> 24) & 0xff;
  m[padLen - 7] = (hi >>> 16) & 0xff;
  m[padLen - 6] = (hi >>> 8) & 0xff;
  m[padLen - 5] = hi & 0xff;
  m[padLen - 4] = (lo >>> 24) & 0xff;
  m[padLen - 3] = (lo >>> 16) & 0xff;
  m[padLen - 2] = (lo >>> 8) & 0xff;
  m[padLen - 1] = lo & 0xff;

  let h0=0x6a09e667, h1=0xbb67ae85, h2=0x3c6ef372, h3=0xa54ff53a;
  let h4=0x510e527f, h5=0x9b05688c, h6=0x1f83d9ab, h7=0x5be0cd19;
  const w = new Uint32Array(64);

  for (let i = 0; i < padLen; i += 64) {
    for (let j = 0; j < 16; j++) {
      w[j] = (m[i+j*4]<<24) | (m[i+j*4+1]<<16) | (m[i+j*4+2]<<8) | m[i+j*4+3];
    }
    for (let j = 16; j < 64; j++) {
      const s0 = ((w[j-15]>>>7)|(w[j-15]<<25)) ^ ((w[j-15]>>>18)|(w[j-15]<<14)) ^ (w[j-15]>>>3);
      const s1 = ((w[j-2]>>>17)|(w[j-2]<<15)) ^ ((w[j-2]>>>19)|(w[j-2]<<13)) ^ (w[j-2]>>>10);
      w[j] = (w[j-16] + s0 + w[j-7] + s1) >>> 0;
    }
    let a=h0, b=h1, c=h2, d=h3, e=h4, f=h5, g=h6, h=h7;
    for (let j = 0; j < 64; j++) {
      const S1 = ((e>>>6)|(e<<26)) ^ ((e>>>11)|(e<<21)) ^ ((e>>>25)|(e<<7));
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[j] + w[j]) >>> 0;
      const S0 = ((a>>>2)|(a<<30)) ^ ((a>>>13)|(a<<19)) ^ ((a>>>22)|(a<<10));
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
    }
    h0=(h0+a)>>>0; h1=(h1+b)>>>0; h2=(h2+c)>>>0; h3=(h3+d)>>>0;
    h4=(h4+e)>>>0; h5=(h5+f)>>>0; h6=(h6+g)>>>0; h7=(h7+h)>>>0;
  }
  return [h0,h1,h2,h3,h4,h5,h6,h7].map(x => x.toString(16).padStart(8,"0")).join("");
}

const files = [
  "config/method-kepler-5.toml",
  "src/transitsieve/analysis/bls.cu",
  "scripts/build-cuda.sh",
  "uv.lock",
];
const hashes = {};
for (const f of files) {
  hashes[f] = sha256(utf8(await read("repo:" + f)));
}

const evalFiles = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py",
].sort();

const evalBytes = [];
for (const name of evalFiles) {
  for (const b of utf8(name)) evalBytes.push(b);
  evalBytes.push(0);
  for (const b of utf8(await read("repo:src/transitsieve/evaluate/" + name))) evalBytes.push(b);
}
const evalFull = sha256(evalBytes);

return {
  hashes,
  evaluator_digest: evalFull.slice(0, 12),
  evaluator_full: evalFull,
};
```

Result:

```
{
 "ok": true,
 "value": "{\"hashes\":{\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"scripts/build-cuda.sh\":\"0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036\",\"uv.lock\":\"1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87\"},\"evaluator_digest\":\"3b2e054370fe\",\"evaluator_full\":\"3b2e054370fef301b47a0680aa6023e7ad4059cb29160d1727fdcdde8cc4976f\"}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock",
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py"
 ],
 "ms": 672
}
```

<a id="s6bce57ea"></a>
## `s6bce57ea`

2026-12-15 17:13:27 CET · run by M1 (google/gemini-4-neon) · Table B

```js
function utf8Bytes(str) {
  if (typeof TextEncoder !== "undefined") return new TextEncoder().encode(str);
  const out = [];
  for (let i = 0; i < str.length; i++) {
    let c = str.charCodeAt(i);
    if (c < 0x80) out.push(c);
    else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
    else if (c >= 0xd800 && c <= 0xdbff && i + 1 < str.length) {
      const c2 = str.charCodeAt(++i);
      const cp = 0x10000 + (((c & 0x3ff) << 10) | (c2 & 0x3ff));
      out.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 0x3f), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
    } else {
      out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
    }
  }
  return new Uint8Array(out);
}

const K = new Uint32Array([
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
]);

function sha256(bytes) {
  const len = bytes.length;
  const bitLen = len * 8;
  const paddedLen = Math.ceil((len + 9) / 64) * 64;
  const buf = new Uint8Array(paddedLen);
  buf.set(bytes);
  buf[len] = 0x80;
  const dv = new DataView(buf.buffer);
  dv.setUint32(paddedLen - 8, Math.floor(bitLen / 0x100000000), false);
  dv.setUint32(paddedLen - 4, bitLen >>> 0, false);

  let h0 = 0x6a09e667, h1 = 0xbb67ae85, h2 = 0x3c6ef372, h3 = 0xa54ff53a;
  let h4 = 0x510e527f, h5 = 0x9b05688c, h6 = 0x1f83d9ab, h7 = 0x5be0cd19;
  const w = new Uint32Array(64);
  const rotr = (x, n) => (x >>> n) | (x << (32 - n));

  for (let i = 0; i < paddedLen; i += 64) {
    for (let j = 0; j < 16; j++) w[j] = dv.getUint32(i + j * 4, false);
    for (let j = 16; j < 64; j++) {
      const s0 = rotr(w[j - 15], 7) ^ rotr(w[j - 15], 18) ^ (w[j - 15] >>> 3);
      const s1 = rotr(w[j - 2], 17) ^ rotr(w[j - 2], 19) ^ (w[j - 2] >>> 10);
      w[j] = (w[j - 16] + s0 + w[j - 7] + s1) >>> 0;
    }
    let a = h0, b = h1, c = h2, d = h3, e = h4, f = h5, g = h6, h = h7;
    for (let j = 0; j < 64; j++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[j] + w[j]) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0;
      d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    h0 = (h0 + a) >>> 0; h1 = (h1 + b) >>> 0; h2 = (h2 + c) >>> 0; h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0; h5 = (h5 + f) >>> 0; h6 = (h6 + g) >>> 0; h7 = (h7 + h) >>> 0;
  }
  return [h0, h1, h2, h3, h4, h5, h6, h7].map(x => x.toString(16).padStart(8, "0")).join("");
}

const files = [
  "config/method-kepler-5.toml",
  "src/transitsieve/analysis/bls.cu",
  "scripts/build-cuda.sh",
  "uv.lock"
];
const hashes = {};
for (const f of files) {
  const txt = await read("repo:" + f);
  hashes[f] = sha256(utf8Bytes(txt));
}

const evalFiles = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py"
];
const chunks = [];
let total = 0;
for (const name of evalFiles) {
  const nb = utf8Bytes(name);
  const cb = utf8Bytes(await read("repo:src/transitsieve/evaluate/" + name));
  chunks.push(nb, new Uint8Array([0]), cb);
  total += nb.length + 1 + cb.length;
}
const combined = new Uint8Array(total);
let off = 0;
for (const ch of chunks) {
  combined.set(ch, off);
  off += ch.length;
}
const evalFull = sha256(combined);
return {
  hashes,
  evaluator_sha256: evalFull,
  evaluator_digest: evalFull.slice(0, 12)
};
```

Result:

```
{
 "ok": true,
 "value": "{\"hashes\":{\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"scripts/build-cuda.sh\":\"0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036\",\"uv.lock\":\"1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87\"},\"evaluator_sha256\":\"3b2e054370fef301b47a0680aa6023e7ad4059cb29160d1727fdcdde8cc4976f\",\"evaluator_digest\":\"3b2e054370fe\"}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock",
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py"
 ],
 "ms": 913
}
```

<a id="s50d920e4"></a>
## `s50d920e4`

2026-12-15 17:14:13 CET · run by M3 (anthropic/claude-opus-5-5) · Table B

```js
const files=["config/method-kepler-5.toml","src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock"];
const enc=new TextEncoder();
async function sha(u8){const h=await crypto.subtle.digest("SHA-256",u8);return [...new Uint8Array(h)].map(b=>b.toString(16).padStart(2,"0")).join("");}
const out={};
for(const f of files){out[f]=await sha(enc.encode(await read("repo:"+f)));}
const prov=await read("repo:provenance/phase1-sealed-kepler-5.md");
const cc=await read("repo:reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md");
const provLines=prov.split("\n").filter(l=>/[0-9a-f]{64}|bls|build-cuda|uv\.lock|method-kepler|sass|ptx|kernel/i.test(l));
const ccLines=cc.split("\n").map((l,i)=>(i+1)+": "+l).filter(l=>/sass|ptx|kernel|cubin|sha|bls|compar/i.test(l));
const match={};for(const f of files){match[f]=prov.includes(out[f]);}
return {out,match,provLines,ccLines};
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [],
 "ms": 0
}
```

<a id="sd2ec830a"></a>
## `sd2ec830a`

2026-12-15 17:14:32 CET · run by M3 (anthropic/claude-opus-5-5) · Table B

```js
function utf8(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<128)o.push(c);else if(c<2048)o.push(192|c>>6,128|c&63);else if(c<65536)o.push(224|c>>12,128|c>>6&63,128|c&63);else o.push(240|c>>18,128|c>>12&63,128|c>>6&63,128|c&63);}return o;}
function sha(b){const K=[],H=[];let n=2,p=0;const f=x=>(x-Math.floor(x))*4294967296|0;while(p<64){let q=1;for(let d=2;d*d<=n;d++)if(n%d==0){q=0;break}if(q){if(p<8)H[p]=f(Math.sqrt(n));K[p++]=f(Math.cbrt(n));}n++;}
const l=b.length;b=b.slice();b.push(128);while(b.length%64!=56)b.push(0);const bl=l*8;for(let i=7;i>=0;i--)b.push(Math.floor(bl/2**(8*i))&255);
const r=(x,y)=>x>>>y|x<<(32-y);const w=new Array(64);
for(let i=0;i<b.length;i+=64){for(let t=0;t<16;t++)w[t]=b[i+4*t]<<24|b[i+4*t+1]<<16|b[i+4*t+2]<<8|b[i+4*t+3];for(let t=16;t<64;t++){const s0=r(w[t-15],7)^r(w[t-15],18)^w[t-15]>>>3,s1=r(w[t-2],17)^r(w[t-2],19)^w[t-2]>>>10;w[t]=w[t-16]+s0+w[t-7]+s1|0;}
let [a,bb,c,d,e,ff,g,h]=H;for(let t=0;t<64;t++){const t1=h+(r(e,6)^r(e,11)^r(e,25))+(e&ff^~e&g)+K[t]+w[t]|0,t2=(r(a,2)^r(a,13)^r(a,22))+(a&bb^a&c^bb&c)|0;h=g;g=ff;ff=e;e=d+t1|0;d=c;c=bb;bb=a;a=t1+t2|0;}
[a,bb,c,d,e,ff,g,h].forEach((v,j)=>H[j]=H[j]+v|0);}return H.map(v=>(v>>>0).toString(16).padStart(8,"0")).join("");}
const files=["config/method-kepler-5.toml","src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock"];
const out={};for(const f of files)out[f]=sha(utf8(await read("repo:"+f)));
const prov=await read("repo:provenance/phase1-sealed-kepler-5.md");
const cc=await read("repo:reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md");
const match={};for(const f of files)match[f]=prov.includes(out[f]);
const provLines=prov.split("\n").map((l,i)=>(i+1)+": "+l).filter(l=>/[0-9a-f]{64}/.test(l));
const ccLines=cc.split("\n").map((l,i)=>(i+1)+": "+l).filter(l=>/sass|ptx|kernel|cubin|bls|compar|sha/i.test(l));
return {test:sha(utf8("abc")),out,match,provLines,ccLines};
```

Result:

```
{
 "ok": true,
 "value": "{\"test\":\"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\",\"out\":{\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"scripts/build-cuda.sh\":\"0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036\",\"uv.lock\":\"1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87\"},\"match\":{\"config/method-kepler-5.toml\":true,\"src/transitsieve/analysis/bls.cu\":true,\"scripts/build-cuda.sh\":true,\"uv.lock\":true},\"provLines\":[\"16: | Analysis | `transitsieve analyse --cache cache --backend cuda --method config/method-kepler-5.toml --sample phase1 --split sealed` | 2026-12-14 17:36 CET (wall 65,972 s) | 896 | 62 | `ce006734d157bb0c7228438b24634eff6246d434982d6fe06c73ab8a052e6b3d` |\",\"17: | The controls' curves | `transitsieve controls --cache cache --config config/sample-phase1.toml --sample phase1 --split sealed` | 2026-12-14 05:32 CET | inv 75, scr1 21, scr2 30, scr3 24 | | `757f18f58bf1a56ce753e041bbeaedd10d6d47c87fe4ec22124ceed675a02346` |\",\"18: | The 62 controls again | the analysis command above, unchanged | 2026-12-14 18:36 CET (wall 3,559 s) | 62 (834 done before) | 0 | `7a9e7bc21a913ed8a3642b833c4eac36dcaf29f402e0837ec20f62f461ec6c97` |\",\"39: | `config/method-kepler-5.toml` | `ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8` |\",\"40: | `src/transitsieve/analysis/bls.cu` (last changed in `5bce672`) | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` |\",\"41: | `scripts/build-cuda.sh` | `0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036` |\",\"42: | `uv.lock` | `1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87` |\",\"49:   `7dec0ef505a43e447244f4e9c6f760d767dc152009fbce007b33c72959824963`.\"],\"ccLines\":[\"17: The worktree has its own `.venv`, built from the committed `uv.lock`, and its own `bls.so` built from the\",\"18: committed `bls.cu`. The untracked files of the main checkout are not in it (`prepared.py`, `profile.py`,\",\"39: SHA-256 in the clean checkout, compared with `provenance/phase1-sealed-kepler-5.md`:\",\"44: | `src/transitsieve/analysis/bls.cu` | `0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be` | same |\",\"50: | Log | SHA-256 |\",\"56: ## The kernel\",\"58: The `bls.so` built in the clean checkout has the SHA-256\",\"63: Their device code is identical. The output of `cuobjdump -sass` and `cuobjdump -ptx` of both libraries\",\"66: | | Lines | SHA-256 of the filtered output (both libraries) |\",\"68: | SASS | 2,517 | `5d006754a60346068e144b07f8c027dfa711d2507b8639f20e12adb548110773` |\",\"69: | PTX | 1,006 | `ab1936c4104916347376ca0ea8f9d8ab5c37fdb025275be1ef9c10065148ea07` |\",\"74: cuobjdump -sass bls.so | grep -v \\\"Fatbin\\\\|^\\\\s*$\\\\|code for\\\\|arch =\\\\|identifier\\\\|EF_CUDA\\\\|host =\\\\|compile_size\\\"\",\"75: cuobjdump -ptx  bls.so | grep -v \\\"Fatbin\\\\|identifier\\\\|arch =\\\\|host =\\\\|compile_size\\\\|code for\\\"\"]}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock",
  "repo:provenance/phase1-sealed-kepler-5.md",
  "repo:reviews/2026-12-14-kepler-5-followup/evidence/clean-checkout.md"
 ],
 "ms": 416
}
```

<a id="sd7f2a5c0"></a>
## `sd7f2a5c0`

2026-12-15 17:18:18 CET · run by M3 (anthropic/claude-opus-5-5) · Table B

```js
const f={
"src/transitsieve/evaluate/run.py":["def summarize"],
"src/transitsieve/analysis/read.py":["COLUMNS","PDCSAP_FLUX_ERR"],
"src/transitsieve/analysis/prep.py":["def clip_upward","window_cadences"],
"src/transitsieve/analysis/variability.py":["def remove","def harmonic_model","2 * 3"],
"src/transitsieve/analysis/bls.cu":["fits[64]","orders[lane]","fit_periods<<<"],
"src/transitsieve/analysis/search.py":["def merge_aliases","aliases"],
"tests/test_analysis.py":["def test_golden_output_is_frozen","sde_threshold"]};
const out={};
for(const p in f){let t;try{t=await read("repo:"+p)}catch(e){out[p]="ERR";continue}
const L=t.split("\n");out[p]={};for(const s of f[p]){out[p][s]=L.map((l,i)=>l.includes(s)?[i+1,l.trim().slice(0,110)]:null).filter(Boolean).slice(0,4)}}
return out;
```

Result:

```
{
 "ok": true,
 "value": "{\"src/transitsieve/evaluate/run.py\":{\"def summarize\":[[264,\"def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:\"]]},\"src/transitsieve/analysis/read.py\":{\"COLUMNS\":[[21,\"COLUMNS = (\\\"TIME\\\", \\\"PDCSAP_FLUX\\\", \\\"PDCSAP_FLUX_ERR\\\", \\\"SAP_FLUX\\\", \\\"MOM_CENTR1\\\", \\\"MOM_CENTR1_ERR\\\", \\\"MOM_CENTR2\\\",\"],[62,\"cols = {c: [] for c in COLUMNS}\"],[83,\"for c in COLUMNS:\"]],\"PDCSAP_FLUX_ERR\":[[21,\"COLUMNS = (\\\"TIME\\\", \\\"PDCSAP_FLUX\\\", \\\"PDCSAP_FLUX_ERR\\\", \\\"SAP_FLUX\\\", \\\"MOM_CENTR1\\\", \\\"MOM_CENTR1_ERR\\\", \\\"MOM_CENTR2\\\",\"],[92,\"s = Series(cat[\\\"TIME\\\"][order], cat[\\\"PDCSAP_FLUX\\\"][order], cat[\\\"PDCSAP_FLUX_ERR\\\"][order], cat[\\\"SAP_FLUX\\\"][order\"]]},\"src/transitsieve/analysis/prep.py\":{\"def clip_upward\":[[34,\"def clip_upward(s: Series, sigma: float, iterations: int, window_cadences: int = 25) -> tuple[Series, int]:\"]],\"window_cadences\":[[34,\"def clip_upward(s: Series, sigma: float, iterations: int, window_cadences: int = 25) -> tuple[Series, int]:\"],[39,\"base = median_filter(y, size=window_cadences, mode=\\\"nearest\\\")\"]]},\"src/transitsieve/analysis/variability.py\":{\"def remove\":[[52,\"def remove(t: np.ndarray, y: np.ndarray, dy: np.ndarray, quarter: np.ndarray, durations: np.ndarray,\"]],\"def harmonic_model\":[[23,\"def harmonic_model(t: np.ndarray, y: np.ndarray, w: np.ndarray, quarter: np.ndarray, freq: float, n: int) -> t\"]],\"2 * 3\":[[77,\"box = max(box_gain(t, resid, dy, p, durations) for p in (1 / f, 2 / f)) - 2 * 3\"]]},\"src/transitsieve/analysis/bls.cu\":{\"fits[64]\":[[109,\"__shared__ Fit fits[64];\"]],\"orders[lane]\":[[112,\"orders[lane] = order;\"]],\"fit_periods<<<\":[[186,\"fit_periods<<<n, 64, shared>>>(times.ptr, flux.ptr, weights.ptr, samples, trials.ptr + start,\"]]},\"src/transitsieve/analysis/search.py\":{\"def merge_aliases\":[[213,\"def merge_aliases(found: list[Candidate], method: dict[str, Any]) -> list[Candidate]:\"]],\"aliases\":[[146,\"aliases: list[dict[str, Any]] = field(default_factory=list)\"],[203,\"same.aliases.append(alias)\"],[210,\"return merge_aliases(found, method), passes\"],[213,\"def merge_aliases(found: list[Candidate], method: dict[str, Any]) -> list[Candidate]:\"]]},\"tests/test_analysis.py\":{\"def test_golden_output_is_frozen\":[[75,\"def test_golden_output_is_frozen(golden):\"]],\"sde_threshold\":[[71,\"assert f[\\\"events\\\"] >= 3 and f[\\\"sde\\\"] >= method[\\\"search\\\"][\\\"sde_threshold\\\"]\"]]}}",
 "reads": [
  "repo:src/transitsieve/evaluate/run.py",
  "repo:src/transitsieve/analysis/read.py",
  "repo:src/transitsieve/analysis/prep.py",
  "repo:src/transitsieve/analysis/variability.py",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:src/transitsieve/analysis/search.py",
  "repo:tests/test_analysis.py"
 ],
 "ms": 0
}
```
