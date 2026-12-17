# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="sad908a32"></a>
## `sad908a32`

2026-12-17 20:51:41 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length,n=((l+9+63)>>6)<<6,m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<8;i++)m[n-1-i]=Math.floor(bl/2**(8*i))&255;const w=new Uint32Array(64);const r=(x,k)=>(x>>>k)|(x<<(32-k));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0}let[a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0,t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}H=H.map((x,i)=>(x+[a,b,c,d,e,f,g,h][i])>>>0)}return H.map(x=>x.toString(16).padStart(8,'0')).join('')}
const enc=new TextEncoder();
const m=await read("repo:config/method-kepler-5.toml");
const mb=enc.encode(m);
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();
const parts=[];const sizes={};
for(const nm of names){const t=enc.encode(await read("repo:src/transitsieve/evaluate/"+nm));sizes[nm]=t.length;parts.push(enc.encode(nm),new Uint8Array([0]),t);}
const tot=parts.reduce((s,p)=>s+p.length,0);const all=new Uint8Array(tot);let o=0;for(const p of parts){all.set(p,o);o+=p.length}
const ms=sha256(mb),ed=sha256(all);
return {method_sha256:ms,method_bytes:mb.length,method_ok:ms.startsWith("ec929fbda170"),eval_digest:ed.slice(0,12),eval_ok:ed.startsWith("3b2e054370fe"),sizes};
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

<a id="s618756a6"></a>
## `s618756a6`

2026-12-17 20:51:45 CET · run by M2 (google/gemini-4-neon) · Table B

```js
const enc = new TextEncoder();

async function sha256Hex(bytes) {
  const buf = await crypto.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, "0")).join("");
}

const filesToHash = [
  "config/method-kepler-5.toml",
  "scripts/build-cuda.sh",
  "uv.lock",
  "src/transitsieve/analysis/bls.cu",
];

const fileHashes = {};
for (const path of filesToHash) {
  const text = await read("repo:" + path);
  fileHashes[path] = await sha256Hex(enc.encode(text));
}

const evalFiles = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py",
];

const parts = [];
let totalLen = 0;
for (const name of evalFiles) {
  const text = await read("repo:src/transitsieve/evaluate/" + name);
  const nameBytes = enc.encode(name);
  const nul = new Uint8Array([0]);
  const bodyBytes = enc.encode(text);
  parts.push(nameBytes, nul, bodyBytes);
  totalLen += nameBytes.length + 1 + bodyBytes.length;
}
const combined = new Uint8Array(totalLen);
let offset = 0;
for (const p of parts) {
  combined.set(p, offset);
  offset += p.length;
}
const evalFull = await sha256Hex(combined);

return {
  fileHashes,
  evaluator_files: evalFiles,
  evaluator_sha256: evalFull,
  evaluator_digest_12: evalFull.slice(0, 12),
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

<a id="sc6d61f18"></a>
## `sc6d61f18`

2026-12-17 20:51:59 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length,n=((l+9+63)>>6)<<6,m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<8;i++)m[n-1-i]=Math.floor(bl/2**(8*i))&255;const w=new Uint32Array(64);const r=(x,k)=>(x>>>k)|(x<<(32-k));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0}let[a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0,t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}H=H.map((x,i)=>(x+[a,b,c,d,e,f,g,h][i])>>>0)}return H.map(x=>x.toString(16).padStart(8,'0')).join('')}
function enc(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<0x80)o.push(c);else if(c<0x800)o.push(0xc0|c>>6,0x80|c&63);else if(c<0x10000)o.push(0xe0|c>>12,0x80|(c>>6)&63,0x80|c&63);else o.push(0xf0|c>>18,0x80|(c>>12)&63,0x80|(c>>6)&63,0x80|c&63);}return o;}
const mb=enc(await read("repo:config/method-kepler-5.toml"));
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();
let all=[];const sizes={};
for(const nm of names){const t=enc(await read("repo:src/transitsieve/evaluate/"+nm));sizes[nm]=t.length;all=all.concat(enc(nm),[0],t);}
const ms=sha256(Uint8Array.from(mb)),ed=sha256(Uint8Array.from(all));
return {method_sha256:ms,method_bytes:mb.length,method_ok:ms.startsWith("ec929fbda170"),eval_digest:ed.slice(0,12),eval_ok:ed.startsWith("3b2e054370fe"),sizes};
```

Result:

```
{
 "ok": true,
 "value": "{\"method_sha256\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"method_bytes\":6233,\"method_ok\":true,\"eval_digest\":\"3b2e054370fe\",\"eval_ok\":true,\"sizes\":{\"__init__.py\":94,\"eligibility.py\":5674,\"intervals.py\":929,\"match.py\":5393,\"references.py\":3491,\"run.py\":20656}}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py"
 ],
 "ms": 0
}
```

<a id="s49c64c7f"></a>
## `s49c64c7f`

2026-12-17 20:52:36 CET · run by M2 (google/gemini-4-neon) · Table B

```js
function utf8Bytes(str) {
  const bytes = [];
  for (let i = 0; i < str.length; i++) {
    let c = str.charCodeAt(i);
    if (c >= 0xd800 && c <= 0xdbff && i + 1 < str.length) {
      const c2 = str.charCodeAt(++i);
      c = 0x10000 + ((c - 0xd800) << 10) + (c2 - 0xdc00);
    }
    if (c < 0x80) {
      bytes.push(c);
    } else if (c < 0x800) {
      bytes.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
    } else if (c < 0x10000) {
      bytes.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
    } else {
      bytes.push(
        0xf0 | (c >> 18),
        0x80 | ((c >> 12) & 0x3f),
        0x80 | ((c >> 6) & 0x3f),
        0x80 | (c & 0x3f)
      );
    }
  }
  return new Uint8Array(bytes);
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

function sha256Hex(msg) {
  const l = msg.length;
  const bitLenHi = Math.floor(l / 0x20000000);
  const bitLenLo = (l << 3) >>> 0;
  const padLen = ((l + 9 + 63) >> 6) << 6;
  const buf = new Uint8Array(padLen);
  buf.set(msg);
  buf[l] = 0x80;
  const dv = new DataView(buf.buffer);
  dv.setUint32(padLen - 8, bitLenHi, false);
  dv.setUint32(padLen - 4, bitLenLo, false);

  let h0=0x6a09e667, h1=0xbb67ae85, h2=0x3c6ef372, h3=0xa54ff53a;
  let h4=0x510e527f, h5=0x9b05688c, h6=0x1f83d9ab, h7=0x5be0cd19;
  const w = new Uint32Array(64);

  for (let i = 0; i < padLen; i += 64) {
    for (let j = 0; j < 16; j++) w[j] = dv.getUint32(i + j * 4, false);
    for (let j = 16; j < 64; j++) {
      const s0 = ((w[j-15] >>> 7) | (w[j-15] << 25)) ^ ((w[j-15] >>> 18) | (w[j-15] << 14)) ^ (w[j-15] >>> 3);
      const s1 = ((w[j-2] >>> 17) | (w[j-2] << 15)) ^ ((w[j-2] >>> 19) | (w[j-2] << 13)) ^ (w[j-2] >>> 10);
      w[j] = (w[j-16] + s0 + w[j-7] + s1) >>> 0;
    }
    let a=h0, b=h1, c=h2, d=h3, e=h4, f=h5, g=h6, h=h7;
    for (let j = 0; j < 64; j++) {
      const S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[j] + w[j]) >>> 0;
      const S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0;
      d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    h0 = (h0 + a) >>> 0; h1 = (h1 + b) >>> 0; h2 = (h2 + c) >>> 0; h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0; h5 = (h5 + f) >>> 0; h6 = (h6 + g) >>> 0; h7 = (h7 + h) >>> 0;
  }
  return [h0,h1,h2,h3,h4,h5,h6,h7].map(x => x.toString(16).padStart(8, "0")).join("");
}

const filesToHash = [
  "config/method-kepler-5.toml",
  "src/transitsieve/analysis/bls.cu",
  "scripts/build-cuda.sh",
  "uv.lock",
];
const fileHashes = {};
for (const path of filesToHash) {
  const text = await read("repo:" + path);
  fileHashes[path] = sha256Hex(utf8Bytes(text));
}

const evalFiles = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py",
];
const parts = [];
let totalLen = 0;
for (const name of evalFiles) {
  const text = await read("repo:src/transitsieve/evaluate/" + name);
  const nb = utf8Bytes(name);
  const bb = utf8Bytes(text);
  parts.push(nb, new Uint8Array([0]), bb);
  totalLen += nb.length + 1 + bb.length;
}
const combined = new Uint8Array(totalLen);
let off = 0;
for (const p of parts) {
  combined.set(p, off);
  off += p.length;
}
const evalFull = sha256Hex(combined);

return {
  fileHashes,
  evaluator_files: evalFiles,
  evaluator_sha256: evalFull,
  evaluator_digest_12: evalFull.slice(0, 12),
};
```

Result:

```
{
 "ok": true,
 "value": "{\"fileHashes\":{\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"scripts/build-cuda.sh\":\"0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036\",\"uv.lock\":\"1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87\"},\"evaluator_files\":[\"__init__.py\",\"eligibility.py\",\"intervals.py\",\"match.py\",\"references.py\",\"run.py\"],\"evaluator_sha256\":\"3b2e054370fef301b47a0680aa6023e7ad4059cb29160d1727fdcdde8cc4976f\",\"evaluator_digest_12\":\"3b2e054370fe\"}",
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
 "ms": 713
}
```
