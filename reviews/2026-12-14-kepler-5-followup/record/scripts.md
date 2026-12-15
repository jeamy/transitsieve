# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s0ddc26e8"></a>
## `s0ddc26e8`

2026-12-14 22:47:59 CET · run by M1 (anthropic/claude-opus-5-5) · Table B

```js
const files=["config/method-kepler-5.toml","src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock"];
const out={};
for(const f of files){
  try{
    const t=await read("repo:"+f);
    const b=new TextEncoder().encode(t);
    const h=await crypto.subtle.digest("SHA-256",b);
    out[f]={bytes:b.length,sha256:[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,"0")).join("")};
  }catch(e){out[f]="ERR "+e.message}
}
return out;
```

Result:

```
{
 "ok": true,
 "value": "{\"config/method-kepler-5.toml\":\"ERR TextEncoder is not defined\",\"src/transitsieve/analysis/bls.cu\":\"ERR TextEncoder is not defined\",\"scripts/build-cuda.sh\":\"ERR TextEncoder is not defined\",\"uv.lock\":\"ERR TextEncoder is not defined\"}",
 "reads": [
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock"
 ],
 "ms": 0
}
```

<a id="s511e4227"></a>
## `s511e4227`

2026-12-14 22:48:54 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();
const enc=new TextEncoder();let parts=[];const texts={};
for(const n of names){const t=await read("repo:src/transitsieve/evaluate/"+n);texts[n]=t;parts.push(enc.encode(n),new Uint8Array([0]),enc.encode(t));}
let len=parts.reduce((a,p)=>a+p.length,0);let buf=new Uint8Array(len);let o=0;for(const p of parts){buf.set(p,o);o+=p.length;}
const h=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",buf))).map(b=>b.toString(16).padStart(2,"0")).join("");
const m=await read("repo:config/method-kepler-5.toml");
const mh=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",enc.encode(m)))).map(b=>b.toString(16).padStart(2,"0")).join("");
const grep=(n,re)=>texts[n].split("\n").map((l,i)=>(i+1)+": "+l).filter(l=>re.test(l));
return {digest:h.slice(0,12),method:mh,
elig:grep("eligibility.py",/def |>= ?3|10|30|i_dor|i_ror|0\.5|half|mad|MAD/),
ref:grep("references.py",/def |Expected_MES|N_Transit|100|same_trains|unfiltered|physical/),
run:grep("run.py",/def evaluator_digest|sha256|\\0|x00|sorted|same_trains|unfiltered|physical|dr25|EvaluationRow|EvaluationIndex/).slice(0,40)};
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

<a id="s007dd14c"></a>
## `s007dd14c`

2026-12-14 22:49:25 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function utf8(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<128)o.push(c);else if(c<2048)o.push(192|c>>6,128|c&63);else if(c<65536)o.push(224|c>>12,128|c>>6&63,128|c&63);else o.push(240|c>>18,128|c>>12&63,128|c>>6&63,128|c&63);}return o;}
function sha(b){const K=[];const H=[];let n=2,k=0;const f=x=>(x-Math.floor(x))*4294967296|0;while(k<64){let p=true;for(let d=2;d*d<=n;d++)if(n%d==0){p=false;break}if(p){if(k<8)H[k]=f(Math.sqrt(n));K[k++]=f(Math.cbrt(n));}n++;}
const m=b.slice();const l=m.length*8;m.push(128);while(m.length%64!=56)m.push(0);for(let i=7;i>=0;i--)m.push(Math.floor(l/Math.pow(2,i*8))&255);
const W=new Array(64);const r=(x,y)=>x>>>y|x<<(32-y);
for(let i=0;i<m.length;i+=64){for(let t=0;t<16;t++)W[t]=m[i+4*t]<<24|m[i+4*t+1]<<16|m[i+4*t+2]<<8|m[i+4*t+3];for(let t=16;t<64;t++){const s0=r(W[t-15],7)^r(W[t-15],18)^W[t-15]>>>3,s1=r(W[t-2],17)^r(W[t-2],19)^W[t-2]>>>10;W[t]=W[t-16]+s0+W[t-7]+s1|0;}
let [a,bb,c,d,e,ff,g,h]=H;for(let t=0;t<64;t++){const t1=h+(r(e,6)^r(e,11)^r(e,25))+(e&ff^~e&g)+K[t]+W[t]|0;const t2=(r(a,2)^r(a,13)^r(a,22))+(a&bb^a&c^bb&c)|0;h=g;g=ff;ff=e;e=d+t1|0;d=c;c=bb;bb=a;a=t1+t2|0;}
[a,bb,c,d,e,ff,g,h].forEach((v,j)=>H[j]=H[j]+v|0);}return H.map(v=>(v>>>0).toString(16).padStart(8,"0")).join("");}
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();let buf=[];const tx={};
for(const nm of names){const t=await read("repo:src/transitsieve/evaluate/"+nm);tx[nm]=t;buf.push(...utf8(nm),0,...utf8(t));}
const m=await read("repo:config/method-kepler-5.toml");
const g=(n,re)=>tx[n].split("\n").map((l,i)=>(i+1)+": "+l).filter(l=>re.test(l));
return {digest:sha(buf).slice(0,12),method:sha(utf8(m)),
elig:g("eligibility.py",/def |>=|<=|> |30|i_dor|i_ror|0\.5|mad|1\.4826|sqrt/),
ref:g("references.py",/def |Expected_MES|N_Transit|100|same_trains|unfiltered|physical/),
run:g("run.py",/same_trains|unfiltered|"physical|EvaluationRow|EvaluationIndex|def aggregate|def evaluator_digest|sorted/).slice(0,30)};
```

Result:

```
{
 "ok": true,
 "value": "{\"digest\":\"3b2e054370fe\",\"method\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"elig\":[\"7: - **A physical reference** (decided with the user, 2026-12-08): a duration of at most 30 h, and where the table gives\",\"8:   `i_dor` (a/R*), `i_dor > 1 + i_ror` (the planet's orbit clears the star). Properties of the reference, not of the\",\"9:   method: some injections are unphysical (`i_dor` 0.24 and 0.69, durations of 266 and 396 h in the 40-star sample),\",\"17:   window means, so red noise counts (the point-to-point scatter over sqrt(n) would overstate the SNR).\",\"18: - **Expected SNR** = depth / sigma_D * sqrt(N_in / n_D): N_in the kept in-transit cadences, n_D the cadences per\",\"30: from .match import Train, midpoints\",\"34: MAX_DURATION_HOURS = 30.0\",\"37: def physical(duration_hours: float | None, dor: float | None, ror: float | None) -> str | None:\",\"39:     if duration_hours is not None and duration_hours > MAX_DURATION_HOURS:\",\"41:     if dor is not None and not dor > 1.0 + (ror or 0.0):\",\"46: def _phase_offset(t: np.ndarray, period: float, epoch: float) -> np.ndarray:\",\"47:     return np.abs((t - epoch + 0.5 * period) % period - 0.5 * period)\",\"50: def observed_events(t_cut: np.ndarray, train: Train, duration: float, cadence: float) -> int:\",\"55:     idx = np.searchsorted(t_cut, ref - 0.5 * duration), np.searchsorted(t_cut, ref + 0.5 * duration)\",\"57:     return int((counts >= 0.5 * expected).sum())\",\"60: def noise_at_duration(t: np.ndarray, flat: np.ndarray, trains: list[tuple[float, float, float]], duration: float,\",\"61:                       cadence: float) -> float:\",\"64:         keep &= _phase_offset(t, period, epoch) >= 0.5 * dur + dur\",\"71:     full = count >= 0.5 * duration / cadence\",\"75:     return float(1.4826 * np.median(np.abs(means - np.median(means))))\",\"78: def assess(t_cut: np.ndarray, t: np.ndarray, flat: np.ndarray, train: Train, depth_ppm: float | None,\",\"79:            all_trains: list[Train], dor: float | None = None, ror: float | None = None) -> dict[str, Any]:\",\"90:     inside = (_phase_offset(t, train.period, train.epoch) < 0.5 * duration) & np.isfinite(flat)\",\"95:     if depth_ppm and np.isfinite(sigma) and sigma > 0 and n_in:\",\"96:         out[\\\"expected_snr\\\"] = float(depth_ppm * 1e-6 / sigma * np.sqrt(n_in / (duration / cadence)))\",\"100:     out[\\\"eligible\\\"] = bool(out[\\\"events\\\"] >= MIN_EVENTS and (out[\\\"expected_snr\\\"] or 0) >= MIN_SNR and not unphysical)\"],\"ref\":[\"26: def _same_object(eb: Train, koi: Train) -> bool:\",\"38: def host_trains(rows: dict[str, Any], kind: str) -> list[Train]:\",\"54: def trains_of(rows: dict[str, Any], variant: str) -> list[Train]:\",\"67: def injection_row(rows: dict[str, Any], train: Train, variant: str) -> dict[str, Any] | None:\"],\"run\":[\"6: `EvaluationRow` `<method>/<sample>[/<split>]/<evaluator>/<kic>/<variant>/<train>`, the run's keys in\",\"7: `EvaluationIndex` `<method>/<sample>[/<split>]/<evaluator>`; the public `Evaluation` record of the same key holds\",\"51: def evaluator_digest() -> str:\",\"55:     for f in sorted(Path(__file__).parent.glob(\\\"*.py\\\")):\",\"126:     closed = sorted({v for v in splits.values() if v not in free})\",\"259:     return {\\\"unfiltered\\\": _recovery(rule, usual),\",\"260:             \\\"physical\\\": _recovery(rule + f\\\", duration <= {eligibility.MAX_DURATION_HOURS:g} h, a/R* > 1 + Rp/R*\\\", cut),\",\"261:             \\\"same_trains\\\": _recovery(\\\"the INJ1 trains eligible here\\\", ours)}\",\"300:     splits = splits_of(store, sealed, sample_key, sorted({k for k, _ in tasks + controls}))\",\"306:     controls = sorted(set(controls))\",\"353:             sealed.put(\\\"EvaluationRow\\\", keys[-1], r)\",\"355:     sealed.put(\\\"EvaluationIndex\\\", f\\\"{name}/{label}/{ev}\\\", {\\\"method\\\": sha, \\\"rows\\\": sorted(keys)})\"]}",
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

<a id="s9f6b9827"></a>
## `s9f6b9827`

2026-12-14 22:51:07 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
const enc=new TextEncoder();
async function h(p){const t=await read("repo:"+p);const d=await crypto.subtle.digest("SHA-256",enc.encode(t));return [...new Uint8Array(d)].map(b=>b.toString(16).padStart(2,"0")).join("");}
const r={};
for(const p of ["src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock","config/method-kepler-5.toml"]){try{r[p]=await h(p);}catch(e){r[p]="ERR "+e;}}
return r;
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

<a id="s4a5ea0da"></a>
## `s4a5ea0da`

2026-12-14 22:51:16 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function utf8(s){const b=unescape(encodeURIComponent(s));const a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a;}
async function h(p){const t=await read("repo:"+p);const d=await crypto.subtle.digest("SHA-256",utf8(t));return [...new Uint8Array(d)].map(b=>b.toString(16).padStart(2,"0")).join("");}
const r={};
for(const p of ["src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock","config/method-kepler-5.toml"]){try{r[p]=await h(p);}catch(e){r[p]="ERR "+e;}}
return r;
```

Result:

```
{
 "ok": true,
 "value": "{\"src/transitsieve/analysis/bls.cu\":\"ERR ReferenceError: crypto is not defined\",\"scripts/build-cuda.sh\":\"ERR ReferenceError: crypto is not defined\",\"uv.lock\":\"ERR ReferenceError: crypto is not defined\",\"config/method-kepler-5.toml\":\"ERR ReferenceError: crypto is not defined\"}",
 "reads": [
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock",
  "repo:config/method-kepler-5.toml"
 ],
 "ms": 0
}
```

<a id="s4c83b4a1"></a>
## `s4c83b4a1`

2026-12-14 22:53:26 CET · run by M1 (anthropic/claude-opus-5-5) · Table B

```js
function utf8(s){const o=[];for(let i=0;i<s.length;i++){let c=s.charCodeAt(i);if(c>=0xd800&&c<0xdc00&&i+1<s.length){const d=s.charCodeAt(i+1);if(d>=0xdc00&&d<0xe000){c=0x10000+((c-0xd800)<<10)+(d-0xdc00);i++;}}
if(c<0x80)o.push(c);else if(c<0x800)o.push(0xc0|c>>6,0x80|c&63);else if(c<0x10000)o.push(0xe0|c>>12,0x80|c>>6&63,0x80|c&63);else o.push(0xf0|c>>18,0x80|c>>12&63,0x80|c>>6&63,0x80|c&63);}return o;}
const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function sha(b){b=b.slice();const l=b.length*8;b.push(0x80);while(b.length%64!=56)b.push(0);for(let i=7;i>=0;i--)b.push(Math.floor(l/2**(8*i))&255);
let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const r=(x,n)=>x>>>n|x<<(32-n);const W=new Array(64);
for(let o=0;o<b.length;o+=64){for(let i=0;i<16;i++)W[i]=b[o+4*i]<<24|b[o+4*i+1]<<16|b[o+4*i+2]<<8|b[o+4*i+3];for(let i=16;i<64;i++){const s0=r(W[i-15],7)^r(W[i-15],18)^W[i-15]>>>3,s1=r(W[i-2],17)^r(W[i-2],19)^W[i-2]>>>10;W[i]=W[i-16]+s0+W[i-7]+s1|0;}
let[a,bb,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=h+(r(e,6)^r(e,11)^r(e,25))+(e&f^~e&g)+K[i]+W[i]|0,t2=(r(a,2)^r(a,13)^r(a,22))+(a&bb^a&c^bb&c)|0;h=g;g=f;f=e;e=d+t1|0;d=c;c=bb;bb=a;a=t1+t2|0;}
H=H.map((x,i)=>x+[a,bb,c,d,e,f,g,h][i]|0);}return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');}
const names=["__init__.py","eligibility.py","intervals.py","match.py","references.py","run.py"].sort();let all=[],sizes={};
for(const n of names){const t=utf8(await read("repo:src/transitsieve/evaluate/"+n));sizes[n]=t.length;all.push(...utf8(n),0,...t);}
const out={sizes,evaluator:sha(all).slice(0,12)};
for(const p of["config/method-kepler-5.toml","src/transitsieve/analysis/bls.cu","preregistrations/phase1/2026-12-14.md"])out[p]=sha(utf8(await read("repo:"+p)));
out.abc=sha(utf8("abc"));return out;
```

Result:

```
{
 "ok": true,
 "value": "{\"sizes\":{\"__init__.py\":94,\"eligibility.py\":5674,\"intervals.py\":929,\"match.py\":5393,\"references.py\":3491,\"run.py\":20656},\"evaluator\":\"3b2e054370fe\",\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"preregistrations/phase1/2026-12-14.md\":\"ba2bc8c4c073e4aa5f3c9ec4f06cb197a7b164cb97f4d40460922645c12c551f\",\"abc\":\"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\"}",
 "reads": [
  "repo:src/transitsieve/evaluate/__init__.py",
  "repo:src/transitsieve/evaluate/eligibility.py",
  "repo:src/transitsieve/evaluate/intervals.py",
  "repo:src/transitsieve/evaluate/match.py",
  "repo:src/transitsieve/evaluate/references.py",
  "repo:src/transitsieve/evaluate/run.py",
  "repo:config/method-kepler-5.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:preregistrations/phase1/2026-12-14.md"
 ],
 "ms": 0
}
```

<a id="sb970e0dc"></a>
## `sb970e0dc`

2026-12-14 22:54:58 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length;const n=((l+9+63)>>6)<<6;const m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<8;i++)m[n-1-i]=Math.floor(bl/Math.pow(2,8*i))&255;const w=new Uint32Array(64);const r=(x,k)=>(x>>>k)|(x<<(32-k));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3);const s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0;}let[a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0;}H=H.map((x,i)=>(x+[a,b,c,d,e,f,g,h][i])>>>0);}return H.map(x=>x.toString(16).padStart(8,'0')).join('');}
const enc=s=>new TextEncoder().encode(s);const out={};
for(let k=0;k<=6;k++){const p=`config/method-kepler-${k}.toml`;out[p]=sha256(enc(await read("repo:"+p)));}
for(const p of ["src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock"]){try{out[p]=sha256(enc(await read("repo:"+p)));}catch(e){out[p]="ERR "+e.message}}
const f4=JSON.parse(await read("repo:tests/fixtures/golden-expected-kepler-4.json")),f5=JSON.parse(await read("repo:tests/fixtures/golden-expected-kepler-5.json"));delete f4.method;delete f5.method;out.fixture45_equal=JSON.stringify(f4)===JSON.stringify(f5);
const a=(await read("repo:config/method-kepler-4.toml")).split("\n"),b=(await read("repo:config/method-kepler-5.toml")).split("\n");out.only4=a.filter(x=>!b.includes(x));out.only5=b.filter(x=>!a.includes(x));
out.k6fixture=(await read("repo:tests/test_analysis.py")).split("\n").filter(x=>/kepler-|METHODS|parametrize/.test(x)).slice(0,12);
return out;
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [
  "repo:config/method-kepler-0.toml"
 ],
 "ms": 0
}
```

<a id="sb09eb9d3"></a>
## `sb09eb9d3`

2026-12-14 22:55:42 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function utf8(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<128)o.push(c);else if(c<2048)o.push(192|c>>6,128|c&63);else if(c<65536)o.push(224|c>>12,128|c>>6&63,128|c&63);else o.push(240|c>>18,128|c>>12&63,128|c>>6&63,128|c&63);}return new Uint8Array(o);}
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length;const n=((l+9+63)>>6)<<6;const m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<8;i++)m[n-1-i]=Math.floor(bl/Math.pow(2,8*i))&255;const w=new Uint32Array(64);const r=(x,k)=>(x>>>k)|(x<<(32-k));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3);const s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0;}let[a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])>>>0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))>>>0;h=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0;}H=H.map((x,i)=>(x+[a,b,c,d,e,f,g,h][i])>>>0);}return H.map(x=>x.toString(16).padStart(8,'0')).join('');}
const out={};
for(let k=0;k<=6;k++){const p=`config/method-kepler-${k}.toml`;out[p]=sha256(utf8(await read("repo:"+p)));}
for(const p of ["src/transitsieve/analysis/bls.cu","scripts/build-cuda.sh","uv.lock"]){try{out[p]=sha256(utf8(await read("repo:"+p)));}catch(e){out[p]="ERR "+e.message}}
const f4=JSON.parse(await read("repo:tests/fixtures/golden-expected-kepler-4.json")),f5=JSON.parse(await read("repo:tests/fixtures/golden-expected-kepler-5.json"));delete f4.method;delete f5.method;out.fixture45_equal=JSON.stringify(f4)===JSON.stringify(f5);
const a=(await read("repo:config/method-kepler-4.toml")).split("\n"),b=(await read("repo:config/method-kepler-5.toml")).split("\n");out.only4=a.filter(x=>!b.includes(x));out.only5=b.filter(x=>!a.includes(x));
out.k6fixture=(await read("repo:tests/test_analysis.py")).split("\n").filter(x=>/kepler-|METHODS|parametrize/.test(x)).slice(0,12);
return out;
```

Result:

```
{
 "ok": true,
 "value": "{\"config/method-kepler-0.toml\":\"875639b4d4333d2db7d2024f6a77f46da0ae5d9445251500aa2a44c085d73b38\",\"config/method-kepler-1.toml\":\"7ca14258c2d0b4b1d0f3fc1358cf3e5b86c64ca013616696422706c17396e9c6\",\"config/method-kepler-2.toml\":\"dca05c62f14923a9e4c125bfe50f7d7ffb6d09373a64f2e509ae9bafbaa44c82\",\"config/method-kepler-3.toml\":\"4d01fc7024694173b911d5007c1cc74d17f55aa59466ae0eb9580e57d1df2875\",\"config/method-kepler-4.toml\":\"3c8df110fbab7163f16a90c22eda1838093e62f0e075547fc5b92f1be662d081\",\"config/method-kepler-5.toml\":\"ec929fbda170272a59a3b525eb8d1d90969a4342362a3f661087f0c78fd48fb8\",\"config/method-kepler-6.toml\":\"d43ada454fb3ba36a418934f2e94c64ca5ceb9fa175018cae7bbe6a52c453a61\",\"src/transitsieve/analysis/bls.cu\":\"0697bd2532e1adfb5acadb9cb5de5e2d26817513ac4cc6ad1aa70c4fa8d897be\",\"scripts/build-cuda.sh\":\"0c661dbd54acb8f71f15fa383f13658a98d87dc93a94d231e18915e2dfb6f036\",\"uv.lock\":\"1a1da30d9b9392a98c8e9f60a6f0238b79c66ffb1e72f92bb0953b3190b07b87\",\"fixture45_equal\":true,\"only4\":[\"# Method version kepler-4: a development version of the Kepler search (implementation plan T2).\",\"name = \\\"kepler-4\\\"\",\"sde_threshold = 10.0            # calibrated on kepler-3's T3 controls (kepler-1 to kepler-3: 7, provisional)\"],\"only5\":[\"# Method version kepler-5: a development version of the Kepler search (implementation plan T2).\",\"# kepler-4 -> kepler-5 (2026-12-09): the SDE threshold 10 -> 9.5, by the threshold rule of config/sample-phase1.toml\",\"# (decided with the user 2026-12-08): kepler-4 recovers 142 of the 175 eligible INJ1 trains of the Phase 1 threshold\",\"# split strictly (81.1 %, Clopper-Pearson 74.5-86.6 %), under the rule's 85 %; 19 of the 33 losses are the search's.\",\"# The rule tries 9.5, then 9.0, and keeps the highest threshold that reaches 85 % (or the one with the most).\",\"name = \\\"kepler-5\\\"\",\"sde_threshold = 9.5             # the threshold rule (kepler-4: 10, calibrated on kepler-3's T3 controls)\"],\"k6fixture\":[\"METHOD, METHOD_SHA = load_method(ROOT / \\\"config\\\" / \\\"method-kepler-1.toml\\\")\",\"GOLDEN_METHODS = [\\\"kepler-1\\\", \\\"kepler-2\\\", \\\"kepler-3\\\", \\\"kepler-4\\\", \\\"kepler-5\\\"]\",\"@pytest.fixture(scope=\\\"module\\\", params=GOLDEN_METHODS)\",\"    \\\"\\\"\\\"KIC 6761307 under kepler-2: a later, wider signal at half the period covers every transit of an earlier one.\\\"\\\"\\\"\",\"    \\\"\\\"\\\"kepler-1: a systematic whose period wanders is found again at nearly its period; that pass fills no K_max slot.\\\"\\\"\\\"\",\"    \\\"\\\"\\\"kepler-2: raw power rising towards long periods outranked the planet anchor; normalized, the peak wins.\\\"\\\"\\\"\",\"    \\\"\\\"\\\"kepler-2: a 0.9 d sinusoid whose amplitude and phase change per quarter goes; a 10 d box transit stays.\\\"\\\"\\\"\",\"    method2, _ = load_method(ROOT / \\\"config\\\" / \\\"method-kepler-2.toml\\\")\"]}",
 "reads": [
  "repo:config/method-kepler-0.toml",
  "repo:config/method-kepler-1.toml",
  "repo:config/method-kepler-2.toml",
  "repo:config/method-kepler-3.toml",
  "repo:config/method-kepler-4.toml",
  "repo:config/method-kepler-5.toml",
  "repo:config/method-kepler-6.toml",
  "repo:src/transitsieve/analysis/bls.cu",
  "repo:scripts/build-cuda.sh",
  "repo:uv.lock",
  "repo:tests/fixtures/golden-expected-kepler-4.json",
  "repo:tests/fixtures/golden-expected-kepler-5.json",
  "repo:config/method-kepler-4.toml",
  "repo:config/method-kepler-5.toml",
  "repo:tests/test_analysis.py"
 ],
 "ms": 941
}
```
