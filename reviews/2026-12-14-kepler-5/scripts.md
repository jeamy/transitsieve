# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s914017bb"></a>
## `s914017bb`

2026-12-14 20:53:02 CET · run by M2 (openai/gpt-6.2-sol) · Table B

```js
const s = await read("repo:config/method-kepler-5.toml");
const b = [];
for (const c of s) {
  const x = c.codePointAt(0);
  if (x < 128) b.push(x);
  else if (x < 2048) b.push(192 | x >> 6, 128 | x & 63);
  else if (x < 65536) b.push(224 | x >> 12, 128 | x >> 6 & 63, 128 | x & 63);
  else b.push(240 | x >> 18, 128 | x >> 12 & 63, 128 | x >> 6 & 63, 128 | x & 63);
}
const byteLength = b.length;
const bits = byteLength * 8;
b.push(128);
while (b.length % 64 !== 56) b.push(0);
b.push(0, 0, 0, 0, bits >>> 24, bits >>> 16 & 255, bits >>> 8 & 255, bits & 255);
const h = [], k = [];
for (let n = 2; k.length < 64; n++) {
  let prime = true;
  for (let d = 2; d * d <= n; d++) if (n % d === 0) { prime = false; break; }
  if (!prime) continue;
  if (h.length < 8) h.push(Math.floor((Math.sqrt(n) % 1) * 2**32) >>> 0);
  k.push(Math.floor((Math.cbrt(n) % 1) * 2**32) >>> 0);
}
const r = (x, n) => (x >>> n) | (x << (32 - n));
for (let i = 0; i < b.length; i += 64) {
  const w = [];
  for (let j = 0; j < 16; j++) {
    const p = i + 4*j;
    w.push((b[p]<<24 | b[p+1]<<16 | b[p+2]<<8 | b[p+3]) >>> 0);
  }
  for (let j = 16; j < 64; j++) {
    const x = w[j-15], y = w[j-2];
    w.push((w[j-16] + (r(x,7)^r(x,18)^(x>>>3)) + w[j-7] + (r(y,17)^r(y,19)^(y>>>10))) >>> 0);
  }
  let [a,c,d,e,f,g,m,n] = h;
  for (let j = 0; j < 64; j++) {
    const t = (n + (r(f,6)^r(f,11)^r(f,25)) + ((f&g)^(~f&m)) + k[j] + w[j]) >>> 0;
    const u = ((r(a,2)^r(a,13)^r(a,22)) + ((a&c)^(a&d)^(c&d))) >>> 0;
    [a,c,d,e,f,g,m,n] = [(t+u)>>>0,a,c,d,(e+t)>>>0,f,g,m];
  }
  [a,c,d,e,f,g,m,n].forEach((x,j) => h[j] = (h[j]+x)>>>0);
}
const sha256 = h.map(x => x.toString(16).padStart(8,"0")).join("");
const p = await read("repo:preregistrations/phase1/2026-12-14.md");
const recorded = p.match(/Method file SHA-256\s*\|\s*`([0-9a-f]{64})`/)?.[1];
return {byteLength, sha256, recorded, matches: sha256 === recorded};
```

Result:

```
{
 "ok": true,
 "value": "{\"byteLength\":6233,\"sha256\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"recorded\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"matches\":true}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:preregistrations/phase1/2026-12-14.md"
 ],
 "ms": 0
}
```

<a id="s58c61085"></a>
## `s58c61085`

2026-12-14 20:54:27 CET · run by M3 (anthropic/claude-opus-5-5) · Table B

```js
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();
const enc=new TextEncoder();let parts=[];let sizes={};
for(const n of names){const t=await read("repo:src/transitsieve/evaluate/"+n);const b=enc.encode(t);sizes[n]=b.length;parts.push(enc.encode(n),new Uint8Array([0]),b);}
let len=parts.reduce((a,p)=>a+p.length,0);let all=new Uint8Array(len);let o=0;for(const p of parts){all.set(p,o);o+=p.length;}
const h=await crypto.subtle.digest("SHA-256",all);
const hex=[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,"0")).join("");
const elig=await read("repo:src/transitsieve/evaluate/eligibility.py");
return {hex,short:hex.slice(0,12),sizes,eligLines:elig.split("\n").length};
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

<a id="s80dd56cd"></a>
## `s80dd56cd`

2026-12-14 20:54:44 CET · run by M3 (anthropic/claude-opus-5-5) · Table B

```js
function utf8(s){const u=unescape(encodeURIComponent(s));const a=new Uint8Array(u.length);for(let i=0;i<u.length;i++)a[i]=u.charCodeAt(i);return a;}
function sha256(m){const K=[];const H=[];let n=2,c=0;const fr=x=>((x-Math.floor(x))*4294967296)>>>0;while(c<64){let p=true;for(let d=2;d*d<=n;d++)if(n%d==0){p=false;break;}if(p){if(c<8)H[c]=fr(Math.sqrt(n));K[c]=fr(Math.cbrt(n));c++;}n++;}
const l=m.length,bl=((l+9+63)>>6)<<6;const b=new Uint8Array(bl);b.set(m);b[l]=0x80;const bits=l*8;const dv=new DataView(b.buffer);dv.setUint32(bl-4,bits>>>0);dv.setUint32(bl-8,Math.floor(bits/4294967296));
const w=new Uint32Array(64);const r=(x,k)=>(x>>>k)|(x<<(32-k));
for(let o=0;o<bl;o+=64){for(let i=0;i<16;i++)w[i]=dv.getUint32(o+4*i);for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0;}
let [a,bb,cc,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&bb)^(a&cc)^(bb&cc)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=cc;cc=bb;bb=a;a=(t1+t2)>>>0;}
H[0]=(H[0]+a)>>>0;H[1]=(H[1]+bb)>>>0;H[2]=(H[2]+cc)>>>0;H[3]=(H[3]+d)>>>0;H[4]=(H[4]+e)>>>0;H[5]=(H[5]+f)>>>0;H[6]=(H[6]+g)>>>0;H[7]=(H[7]+h)>>>0;}
return H.map(x=>x.toString(16).padStart(8,"0")).join("");}
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();
let parts=[],sizes={};for(const nm of names){const t=utf8(await read("repo:src/transitsieve/evaluate/"+nm));sizes[nm]=t.length;parts.push(utf8(nm),new Uint8Array([0]),t);}
let L=parts.reduce((a,p)=>a+p.length,0),all=new Uint8Array(L),o=0;for(const p of parts){all.set(p,o);o+=p.length;}
const ev=sha256(all);const cfg=utf8(await read("repo:config/method-kepler-5.toml"));
return {ev,short:ev.slice(0,12),sizes,cfg:sha256(cfg),cfgLen:cfg.length,abc:sha256(utf8("abc"))};
```

Result:

```
{
 "ok": true,
 "value": "{\"ev\":\"6bc46423f52a0aedd1799fc49fc1f990556244f96a9212884b9bc9e2802f0d7d\",\"short\":\"6bc46423f52a\",\"sizes\":{\"__init__.py\":94,\"eligibility.py\":5682,\"intervals.py\":929,\"match.py\":5175,\"references.py\":3419,\"run.py\":14727},\"cfg\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"cfgLen\":6233,\"abc\":\"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\"}",
 "reads": [
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py",
  "repo:config/method-kepler-5.toml"
 ],
 "ms": 0
}
```

<a id="sd94af59d"></a>
## `sd94af59d`

2026-12-14 20:58:19 CET · run by M1 (google/gemini-4-neon) · Table A

```js
const text = await read("repo:config/method-kepler-5.toml");
const data = new TextEncoder().encode(text);
const hashBuf = await crypto.subtle.digest("SHA-256", data);
const hashHex = Array.from(new Uint8Array(hashBuf)).map(b => b.toString(16).padStart(2, "0")).join("");

const files = [
  "config/method-kepler-0.toml",
  "config/method-kepler-1.toml",
  "config/method-kepler-2.toml",
  "config/method-kepler-3.toml",
  "config/method-kepler-4.toml",
  "config/method-kepler-5.toml",
  "config/method-kepler-6.toml",
];
const hashes = {};
for (const f of files) {
  const t = await read("repo:" + f);
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t));
  hashes[f] = {
    bytes: new TextEncoder().encode(t).length,
    sha256: Array.from(new Uint8Array(b)).map(x => x.toString(16).padStart(2, "0")).join(""),
  };
}
return { kepler5_sha256: hashHex, hashes };
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [
  "repo:config/method-kepler-5.toml"
 ],
 "ms": 0
}
```

<a id="s8466554e"></a>
## `s8466554e`

2026-12-14 20:58:37 CET · run by M1 (google/gemini-4-neon) · Table A

```js
function utf8Bytes(str) {
  const bytes = [];
  for (let i = 0; i < str.length; i++) {
    let c = str.charCodeAt(i);
    if (c < 0x80) bytes.push(c);
    else if (c < 0x800) {
      bytes.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
    } else if (c >= 0xd800 && c <= 0xdbff && i + 1 < str.length) {
      const c2 = str.charCodeAt(++i);
      const cp = 0x10000 + ((c - 0xd800) << 10) + (c2 - 0xdc00);
      bytes.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 0x3f), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
    } else {
      bytes.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
    }
  }
  return bytes;
}

function sha256(str) {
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
  const bytes = utf8Bytes(str);
  const bitLen = bytes.length * 8;
  bytes.push(0x80);
  while ((bytes.length % 64) !== 56) bytes.push(0);
  const hi = Math.floor(bitLen / 0x100000000);
  const lo = bitLen >>> 0;
  bytes.push((hi>>>24)&255,(hi>>>16)&255,(hi>>>8)&255,hi&255,(lo>>>24)&255,(lo>>>16)&255,(lo>>>8)&255,lo&255);

  let h0=0x6a09e667,h1=0xbb67ae85,h2=0x3c6ef372,h3=0xa54ff53a,h4=0x510e527f,h5=0x9b05688c,h6=0x1f83d9ab,h7=0x5be0cd19;
  const w = new Uint32Array(64);
  const rotr = (x, n) => (x >>> n) | (x << (32 - n));

  for (let i = 0; i < bytes.length; i += 64) {
    for (let j = 0; j < 16; j++) {
      w[j] = ((bytes[i+j*4]<<24)|(bytes[i+j*4+1]<<16)|(bytes[i+j*4+2]<<8)|bytes[i+j*4+3]) >>> 0;
    }
    for (let j = 16; j < 64; j++) {
      const s0 = rotr(w[j-15],7) ^ rotr(w[j-15],18) ^ (w[j-15]>>>3);
      const s1 = rotr(w[j-2],17) ^ rotr(w[j-2],19) ^ (w[j-2]>>>10);
      w[j] = (w[j-16] + s0 + w[j-7] + s1) >>> 0;
    }
    let a=h0,b=h1,c=h2,d=h3,e=h4,f=h5,g=h6,h=h7;
    for (let j = 0; j < 64; j++) {
      const S1 = rotr(e,6) ^ rotr(e,11) ^ rotr(e,25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[j] + w[j]) >>> 0;
      const S0 = rotr(a,2) ^ rotr(a,13) ^ rotr(a,22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
    }
    h0=(h0+a)>>>0; h1=(h1+b)>>>0; h2=(h2+c)>>>0; h3=(h3+d)>>>0;
    h4=(h4+e)>>>0; h5=(h5+f)>>>0; h6=(h6+g)>>>0; h7=(h7+h)>>>0;
  }
  return [h0,h1,h2,h3,h4,h5,h6,h7].map(x => x.toString(16).padStart(8,'0')).join('');
}

const files = [
  "config/method-kepler-0.toml",
  "config/method-kepler-1.toml",
  "config/method-kepler-2.toml",
  "config/method-kepler-3.toml",
  "config/method-kepler-4.toml",
  "config/method-kepler-5.toml",
  "config/method-kepler-6.toml",
];
const out = {};
for (const f of files) {
  const t = await read("repo:" + f);
  out[f] = { bytes: utf8Bytes(t).length, sha256: sha256(t) };
}
return out;
```

Result:

```
{
 "ok": true,
 "value": "{\"config/method-kepler-0.toml\":{\"bytes\":2533,\"sha256\":\"875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38\"},\"config/method-kepler-1.toml\":{\"bytes\":2956,\"sha256\":\"7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6\"},\"config/method-kepler-2.toml\":{\"bytes\":4535,\"sha256\":\"dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82\"},\"config/method-kepler-3.toml\":{\"bytes\":5320,\"sha256\":\"4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875\"},\"config/method-kepler-4.toml\":{\"bytes\":5776,\"sha256\":\"3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081\"},\"config/method-kepler-5.toml\":{\"bytes\":6233,\"sha256\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\"},\"config/method-kepler-6.toml\":{\"bytes\":6564,\"sha256\":\"d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61\"}}",
 "reads": [
  "repo:config/method-kepler-0.toml",
  "repo:config/method-kepler-1.toml",
  "repo:config/method-kepler-2.toml",
  "repo:config/method-kepler-3.toml",
  "repo:config/method-kepler-4.toml",
  "repo:config/method-kepler-5.toml",
  "repo:config/method-kepler-6.toml"
 ],
 "ms": 0
}
```

<a id="s5fddeacb"></a>
## `s5fddeacb`

2026-12-14 21:01:53 CET · run by M1 (google/gemini-4-neon) · Table A

```js
const files = [
  "__init__.py",
  "eligibility.py",
  "intervals.py",
  "match.py",
  "references.py",
  "run.py"
];
const encoder = new TextEncoder();
const chunks = [];
let totalLen = 0;
for (const name of files) {
  const text = await read(`repo:src/transitsieve/evaluate/${name}`);
  const nameBytes = encoder.encode(name);
  const zero = new Uint8Array([0]);
  const contentBytes = encoder.encode(text);
  chunks.push(nameBytes, zero, contentBytes);
  totalLen += nameBytes.length + 1 + contentBytes.length;
}
const all = new Uint8Array(totalLen);
let offset = 0;
for (const c of chunks) {
  all.set(c, offset);
  offset += c.length;
}
const hashBuf = await crypto.subtle.digest("SHA-256", all);
const hex = Array.from(new Uint8Array(hashBuf)).map(b => b.toString(16).padStart(2, "0")).join("");

const preText = await read("repo:preregistrations/phase1/2026-12-14.md");
const preBuf = await crypto.subtle.digest("SHA-256", encoder.encode(preText));
const preHex = Array.from(new Uint8Array(preBuf)).map(b => b.toString(16).padStart(2, "0")).join("");

return { evaluator_digest_12: hex.slice(0, 12), evaluator_digest_full: hex, preregistration_sha256: preHex };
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

<a id="seb44cf3c"></a>
## `seb44cf3c`

2026-12-14 21:02:16 CET · run by M1 (google/gemini-4-neon) · Table A

```js
function utf8Bytes(str) {
  const bytes = [];
  for (let i = 0; i < str.length; i++) {
    let cp = str.codePointAt(i);
    if (cp > 0xffff) i++;
    if (cp < 0x80) bytes.push(cp);
    else if (cp < 0x800) bytes.push(0xc0 | (cp >> 6), 0x80 | (cp & 0x3f));
    else if (cp < 0x10000) bytes.push(0xe0 | (cp >> 12), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
    else bytes.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 0x3f), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
  }
  return bytes;
}

function sha256(bytes) {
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
  let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const l = bytes.length * 8;
  const msg = bytes.slice();
  msg.push(0x80);
  while ((msg.length % 64) !== 56) msg.push(0);
  for (let i = 7; i >= 0; i--) msg.push(i < 4 ? ((l >>> (i * 8)) & 0xff) : Math.floor(l / Math.pow(2, i * 8)) & 0xff);
  const rotr = (x, n) => (x >>> n) | (x << (32 - n));
  for (let off = 0; off < msg.length; off += 64) {
    const W = new Array(64);
    for (let i = 0; i < 16; i++) {
      W[i] = ((msg[off + i*4] << 24) | (msg[off + i*4 + 1] << 16) | (msg[off + i*4 + 2] << 8) | msg[off + i*4 + 3]) >>> 0;
    }
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(W[i-15], 7) ^ rotr(W[i-15], 18) ^ (W[i-15] >>> 3);
      const s1 = rotr(W[i-2], 17) ^ rotr(W[i-2], 19) ^ (W[i-2] >>> 10);
      W[i] = (W[i-16] + s0 + W[i-7] + s1) >>> 0;
    }
    let [a,b,c,d,e,f,g,h] = H;
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[i] + W[i]) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0;
      d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    H = [
      (H[0]+a)>>>0, (H[1]+b)>>>0, (H[2]+c)>>>0, (H[3]+d)>>>0,
      (H[4]+e)>>>0, (H[5]+f)>>>0, (H[6]+g)>>>0, (H[7]+h)>>>0
    ];
  }
  return H.map(x => x.toString(16).padStart(8, "0")).join("");
}

const files = ["__init__.py", "eligibility.py", "intervals.py", "match.py", "references.py", "run.py"];
const buf = [];
for (const name of files) {
  const text = await read(`repo:src/transitsieve/evaluate/${name}`);
  buf.push(...utf8Bytes(name), 0, ...utf8Bytes(text));
}
const evalHex = sha256(buf);
const preText = await read("repo:preregistrations/phase1/2026-12-14.md");
const preHex = sha256(utf8Bytes(preText));
return {
  evaluator_digest_12: evalHex.slice(0, 12),
  evaluator_digest_full: evalHex,
  preregistration_sha256: preHex
};
```

Result:

```
{
 "ok": true,
 "value": "{\"evaluator_digest_12\":\"6bc46423f52a\",\"evaluator_digest_full\":\"6bc46423f52a0aedd1799fc49fc1f990556244f96a9212884b9bc9e2802f0d7d\",\"preregistration_sha256\":\"238a626b5f18e9952388531f01ac313a9a81b3dc6a29182a5e2c5f4cf0bb9eb8\"}",
 "reads": [
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py",
  "repo:preregistrations/phase1/2026-12-14.md"
 ],
 "ms": 0
}
```

<a id="sc8518ff6"></a>
## `sc8518ff6`

2026-12-14 21:05:27 CET · run by M3 (anthropic/claude-opus-5-5) · Final round

```js
const t = await read("repo:preregistrations/phase1/2026-12-14.md");
const b = new TextEncoder().encode(t);
let hex;
try { const d = await crypto.subtle.digest("SHA-256", b); hex=[...new Uint8Array(d)].map(x=>x.toString(16).padStart(2,"0")).join(""); }
catch(e){
 const K=[];for(let i=0,n=2;i<64;n++){let p=1;for(let j=2;j*j<=n;j++)if(n%j==0){p=0;break}if(p){K.push((Math.pow(n,1/3)%1)*2**32|0);i++}}
 let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
 const l=b.length,m=new Uint8Array(((l+9+63)>>6)<<6);m.set(b);m[l]=128;const dv=new DataView(m.buffer);dv.setUint32(m.length-4,l*8);dv.setUint32(m.length-8,Math.floor(l/2**29));
 const r=(x,n)=>(x>>>n)|(x<<(32-n));
 for(let o=0;o<m.length;o+=64){const w=new Array(64);for(let i=0;i<16;i++)w[i]=dv.getUint32(o+4*i);for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)|0}
 let [a,bb,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0,t2=((r(a,2)^r(a,13)^r(a,22))+((a&bb)^(a&c)^(bb&c)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=c;c=bb;bb=a;a=(t1+t2)|0}
 H=H.map((x,i)=>(x+[a,bb,c,d,e,f,g,h][i])|0)}
 hex=H.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");}
return {bytes:b.length, sha256:hex};
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [
  "repo:preregistrations/phase1/2026-12-14.md"
 ],
 "ms": 0
}
```

<a id="s0ea6bb7a"></a>
## `s0ea6bb7a`

2026-12-14 21:05:41 CET · run by M3 (anthropic/claude-opus-5-5) · Final round

```js
const t = await read("repo:preregistrations/phase1/2026-12-14.md");
const s = unescape(encodeURIComponent(t)); const b = new Uint8Array(s.length); for (let i=0;i<s.length;i++) b[i]=s.charCodeAt(i);
const K=[];for(let i=0,n=2;i<64;n++){let p=1;for(let j=2;j*j<=n;j++)if(n%j==0){p=0;break}if(p){K.push((Math.pow(n,1/3)%1)*2**32|0);i++}}
function sha(b){let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
const l=b.length,m=new Uint8Array(((l+9+63)>>6)<<6);m.set(b);m[l]=128;const dv=new DataView(m.buffer);dv.setUint32(m.length-4,(l*8)>>>0);dv.setUint32(m.length-8,Math.floor(l/2**29));
const r=(x,n)=>(x>>>n)|(x<<(32-n));
for(let o=0;o<m.length;o+=64){const w=new Array(64);for(let i=0;i<16;i++)w[i]=dv.getUint32(o+4*i);for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)|0}
let [a,bb,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0,t2=((r(a,2)^r(a,13)^r(a,22))+((a&bb)^(a&c)^(bb&c)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=c;c=bb;bb=a;a=(t1+t2)|0}
H=H.map((x,i)=>(x+[a,bb,c,d,e,f,g,h][i])|0)}
return H.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");}
return {abc:sha(new Uint8Array([97,98,99])), bytes:b.length, sha256:sha(b)};
```

Result:

```
{
 "ok": true,
 "value": "{\"abc\":\"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\",\"bytes\":4941,\"sha256\":\"238a626b5f18e9952388531f01ac313a9a81b3dc6a29182a5e2c5f4cf0bb9eb8\"}",
 "reads": [
  "repo:preregistrations/phase1/2026-12-14.md"
 ],
 "ms": 0
}
```
