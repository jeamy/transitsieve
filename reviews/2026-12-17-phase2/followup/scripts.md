# Scripts the models ran

Each script ran in FORUM's sandbox against the repository at the pinned commit.

<a id="s9f1e2915"></a>
## `s9f1e2915`

2026-12-17 21:34:26 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length;const n=((l+9+63)>>6)<<6;const m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<4;i++)m[n-1-i]=(bl>>>(8*i))&255;const w=new Array(64);const r=(x,s)=>(x>>>s)|(x<<(32-s));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)|0;}let [a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;}H=[a,b,c,d,e,f,g,h].map((x,i)=>(H[i]+x)|0);}return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');}
const cfg=await read("repo:config/arm-b-p2.toml");
const pre=await read("repo:preregistrations/phase2/2026-12-17-draft.md");
const b=await read("repo:src/transitsieve/arms/b.py");
const t=await read("repo:tests/test_arm_b.py");
const h=sha256(new TextEncoder().encode(cfg));
const named=[...new Set(pre.match(/[0-9a-f]{64}/g)||[])];
const num=(s,re)=>s.split("\n").map((x,i)=>(i+1)+": "+x).filter(x=>re.test(x));
return {h,named,match:named.includes(h),cfg,preLines:num(pre,/arm-b-p2|sha|SHA/),
bLines:num(b,/def |p2-|PHASE2|phase2|subscri|oauth|sign|api_key|raise|batch|cap|class /),
tLines:num(t,/def test|sha|SHA|p2-|subscri|raises|batch/)};
```

Result:

```
{
 "ok": false,
 "error": "ReferenceError: TextEncoder is not defined",
 "kind": "script",
 "reads": [
  "repo:config/arm-b-p2.toml",
  "repo:preregistrations/phase2/2026-12-17-draft.md",
  "repo:src/transitsieve/arms/b.py",
  "repo:tests/test_arm_b.py"
 ],
 "ms": 0
}
```

<a id="s57dae875"></a>
## `s57dae875`

2026-12-17 21:34:42 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function utf8(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<128)o.push(c);else if(c<2048)o.push(192|c>>6,128|c&63);else if(c<65536)o.push(224|c>>12,128|c>>6&63,128|c&63);else o.push(240|c>>18,128|c>>12&63,128|c>>6&63,128|c&63);}return o;}
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length;const n=((l+9+63)>>6)<<6;const m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<4;i++)m[n-1-i]=(bl>>>(8*i))&255;const w=new Array(64);const r=(x,s)=>(x>>>s)|(x<<(32-s));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)|0;}let [a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;}H=[a,b,c,d,e,f,g,h].map((x,i)=>(H[i]+x)|0);}return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');}
const cfg=await read("repo:config/arm-b-p2.toml");
const pre=await read("repo:preregistrations/phase2/2026-12-17-draft.md");
const b=await read("repo:src/transitsieve/arms/b.py");
const t=await read("repo:tests/test_arm_b.py");
const h=sha256(utf8(cfg));
const named=[...new Set(pre.match(/[0-9a-f]{64}/g)||[])];
const num=(s,re)=>s.split("\n").map((x,i)=>(i+1)+": "+x).filter(x=>re.test(x));
return {h,named,match:named.includes(h),cfg,preLines:num(pre,/arm-b-p2|sha|SHA/),
bLines:num(b,/def |p2-|PHASE2|phase2|subscri|oauth|sign|api_key|raise|batch|cap|class /),
tLines:num(t,/def test|sha|SHA|p2-|subscri|raises|batch|arm-b-p2/)};
```

Result:

```
{
 "ok": false,
 "error": "its result has 19754 bytes, more than 16384",
 "kind": "result",
 "reads": [
  "repo:config/arm-b-p2.toml",
  "repo:preregistrations/phase2/2026-12-17-draft.md",
  "repo:src/transitsieve/arms/b.py",
  "repo:tests/test_arm_b.py"
 ],
 "ms": 0
}
```

<a id="sb2808cf8"></a>
## `sb2808cf8`

2026-12-17 21:34:57 CET · run by M1 (anthropic/claude-opus-5-5) · Table A

```js
function utf8(s){const o=[];for(const ch of s){let c=ch.codePointAt(0);if(c<128)o.push(c);else if(c<2048)o.push(192|c>>6,128|c&63);else if(c<65536)o.push(224|c>>12,128|c>>6&63,128|c&63);else o.push(240|c>>18,128|c>>12&63,128|c&63);}return o;}
function sha256(bytes){const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const l=bytes.length;const n=((l+9+63)>>6)<<6;const m=new Uint8Array(n);m.set(bytes);m[l]=0x80;const bl=l*8;for(let i=0;i<4;i++)m[n-1-i]=(bl>>>(8*i))&255;const w=new Array(64);const r=(x,s)=>(x>>>s)|(x<<(32-s));for(let o=0;o<n;o+=64){for(let i=0;i<16;i++)w[i]=(m[o+4*i]<<24)|(m[o+4*i+1]<<16)|(m[o+4*i+2]<<8)|m[o+4*i+3];for(let i=16;i<64;i++){const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3),s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10);w[i]=(w[i-16]+s0+w[i-7]+s1)|0;}let [a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(r(e,6)^r(e,11)^r(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0;const t2=((r(a,2)^r(a,13)^r(a,22))+((a&b)^(a&c)^(b&c)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;}H=[a,b,c,d,e,f,g,h].map((x,i)=>(H[i]+x)|0);}return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');}
const cfg=await read("repo:config/arm-b-p2.toml");
const pre=await read("repo:preregistrations/phase2/2026-12-17-draft.md");
const b=await read("repo:src/transitsieve/arms/b.py");
const t=await read("repo:tests/test_arm_b.py");
const h=sha256(utf8(cfg));
const named=[...new Set(pre.match(/[0-9a-f]{64}/g)||[])];
const num=(s,re)=>s.split("\n").map((x,i)=>(i+1)+": "+x.slice(0,140)).filter(x=>re.test(x));
return {h,named,match:named.includes(h),crlf:cfg.includes("\r"),preLines:num(pre,/arm-b-p2|SHA-256|[0-9a-f]{64}/).slice(0,8),
bLines:num(b,/def load|class RunConfig|p2-|PHASE2_BATCHES|raise|subscri|oauth|api_key/).slice(0,30),
tLines:num(t,/def test_the_phase2|arm-b-p2|sha256|hexdigest|p2-9|p2-r2|pytest.raises/).slice(0,25)};
```

Result:

```
{
 "ok": true,
 "value": "{\"h\":\"a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6\",\"named\":[\"a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6\",\"72058a1c19a6e304631eb70a17f38b5e65b9dc0334d0ce089e7a2a11987ebc26\"],\"match\":true,\"crlf\":false,\"preLines\":[\"43: `Preregistration` record `phase2` holds this file's SHA-256, and refused a second time.\",\"92:   - **The run file:** `config/arm-b-p2.toml`, one file for every batch (`transitsieve rank-b --config\",\"93:     config/arm-b-p2.toml --batch p2-<n>`): Claude Opus 5.5, the two anchors above, groups of 20, the merge of the top\",\"94:     40, every signal of the batch (`pool_sample = 198`), a cap of 4.0 USD a batch. Its SHA-256 at signature:\",\"95:     `a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6`. The development files\",\"154: 2,000 simulations, seed 20261217, script SHA-256 `72058a1c19a6e304631eb70a17f38b5e65b9dc0334d0ce089e7a2a11987ebc26`\",\"193:   under exactly the draw's batch names, and `config/arm-b-p2.toml` takes no other batch) is admitted only when what the\",\"220: - This file is committed before the first batch is drawn. Its SHA-256 goes into the `Preregistration` record and into\"],\"bLines\":[\"24: providers page, anyone else's their own key. A subscription's sign-in is allowed; FORUM's page says what it means at\",\"67:     \\\"Note: FORUM reaches {model} through a subscription's sign-in. Arm B's calls are then not billed per token: the \\\"\",\"69:     \\\"them; the subscription's limits apply, and its terms may not allow automated use. For a run whose cost the \\\"\",\"85: class RunConfig:\",\"122:     def load(path: Path, batch: str | None = None) -> \\\"RunConfig\\\":\",\"126:             raise ValueError(f\\\"{path.name}: a run file with {{batch}} needs --batch, and only such a file takes it\\\")\",\"129:                 raise ValueError(f\\\"{path.name} serves the Phase 2 batches only (p2-1 to p2-8, p2-r1), not {batch!r}\\\")\",\"148:             raise ValueError(f\\\"a run name is lower case letters, digits and hyphens: {self.run!r}\\\")\",\"150:             raise ValueError(\\\"group_size is 2 to 40\\\")\",\"152:             raise ValueError(\\\"merge_size is 30 to 40 (the merge covers the band 11 to 30)\\\")\",\"154:             raise ValueError(f\\\"pool_sample is 1 to {POOL_MAX} (a FORUM task holds {TASK_PICTURES} pictures, two are the anchors)\\\")\",\"156:             raise ValueError(\\\"dossier_text: FORUM takes at most 40,000 characters a call, fewer than 40 dossiers\\\")\",\"163:         raise ArmBError(f\\\"{md}: not a dossier with its sheet beside it\\\")\",\"249:         raise ValueError(f\\\"not the JSON asked for: {e}\\\") from None\",\"253:             raise ValueError(\\\"a row is not an object\\\")\",\"256:             raise ValueError(f\\\"a signal not in the group: {pid!r}\\\")\",\"258:             raise ValueError(f\\\"{pid} twice\\\")\",\"261:             raise ValueError(f\\\"{pid}: the score {score!r} is not a number from 0 to 100\\\")\",\"263:             raise ValueError(f\\\"{pid}: the rank {rank!r} is not a whole number from 1 up\\\")\",\"266:         raise ValueError(f\\\"signals left out: {sorted(set(pids) - set(got))}\\\")\",\"275:         raise ValueError(f\\\"not the JSON asked for: {e}\\\") from None\",\"277:         raise ValueError(\\\"the order does not hold every signal exactly once\\\")\",\"284:         raise ValueError(f\\\"the high anchor scored {hi:g}, not above the low anchor's {lo:g}\\\")\",\"300:                 raise ArmBError(f\\\"{label} takes no pictures\\\")\",\"303:                 raise ArmBError(f\\\"FORUM takes {d.get('pictures')} pictures a call, fewer than {need}\\\")\",\"305:                 raise ArmBError(f\\\"FORUM takes at most {d.get('maxTokens')} answer tokens a call, max_tokens is {cfg.max_tokens}\\\")\",\"307:                 raise ArmBError(f\\\"FORUM has no list price of {label}, so it cannot hold the calls to the daily cap\\\")\",\"308:         self.access = {\\\"type\\\": \\\"forum\\\", \\\"subscription\\\": bool(d.get(\\\"subscription\\\"))}\",\"315:                 raise ArmBError(f\\\"the price table blends to {blended(price):.4f} USD per million tokens for {label}, \\\"\",\"317:         self.ledger = Ledger(self.store, f\\\"B/{cfg.run}\\\", price, cfg.cap_usd, subscription=self.access[\\\"subscription\\\"])\"],\"tLines\":[\"65:         with pytest.raises(ValueError, match=why):\",\"81:     with pytest.raises(ValueError, match=\\\"not above\\\"):\",\"212:     with pytest.raises(ValueError, match=\\\"pool_sample\\\"):\",\"240:     with pytest.raises(KeyboardInterrupt):\",\"252:     with pytest.raises(b.ArmBError, match=\\\"two attempts\\\"):\",\"272:     with pytest.raises(CapReached):\",\"283:     with pytest.raises(DigestConflict):\",\"291:     with pytest.raises(ValueError, match=\\\"source\\\"):\",\"311:     with pytest.raises(b.ArmBError, match=\\\"stale table\\\"):\",\"334:     with pytest.raises(CapReached):\",\"336:     with pytest.raises(DigestConflict):\",\"343:     with pytest.raises(b.ArmBError, match=\\\"offers no\\\"):\",\"345:     with pytest.raises(b.ArmBError, match=\\\"daily cap\\\"):\",\"437:     with pytest.raises(ProviderError) as e:\",\"457:     with pytest.raises(budget.BudgetStop, match=\\\"no frozen EUR-USD rate\\\"):\",\"464:     with pytest.raises(budget.BudgetStop, match=\\\"the comparison's cap\\\"):  # 64 + 5 > 66\",\"478:     with pytest.raises(b.ArmBError, match=\\\"API key\\\"):\",\"483: def test_the_phase2_run_file_is_the_preregistered_one():\",\"485:     path = Path(__file__).resolve().parents[1] / \\\"config\\\" / \\\"arm-b-p2.toml\\\"\",\"493:     with pytest.raises(ValueError, match=\\\"needs --batch\\\"):\",\"495:     with pytest.raises(ValueError, match=\\\"Phase 2 batches only\\\"):\"]}",
 "reads": [
  "repo:config/arm-b-p2.toml",
  "repo:preregistrations/phase2/2026-12-17-draft.md",
  "repo:src/transitsieve/arms/b.py",
  "repo:tests/test_arm_b.py"
 ],
 "ms": 0
}
```

<a id="s93586c38"></a>
## `s93586c38`

2026-12-17 21:35:23 CET · run by M2 (openai/gpt-6.2-sol) · Table B

```js
const config = await read("repo:config/arm-b-p2.toml");
const prereg = await read("repo:preregistrations/phase2/2026-12-17-draft.md");
const expected = prereg.match(/Its SHA-256 at signature:\s*`([a-f0-9]{64})`/)[1];
const bytes = Array.from(config, c => c.charCodeAt(0));
if (bytes.some(b => b > 127)) throw Error("Expected ASCII TOML");
const bits = bytes.length * 8;
bytes.push(128);
while (bytes.length % 64 !== 56) bytes.push(0);
bytes.push(0, 0, 0, 0, bits >>> 24, (bits >>> 16) & 255, (bits >>> 8) & 255, bits & 255);
const primes = [];
for (let n = 2; primes.length < 64; n++)
  if (!primes.some(p => n % p === 0)) primes.push(n);
const fraction = x => ((x % 1) * 2 ** 32) >>> 0;
const h = primes.slice(0, 8).map(p => fraction(Math.sqrt(p)));
const k = primes.map(p => fraction(Math.cbrt(p)));
const r = (x, n) => (x >>> n) | (x << (32 - n));
for (let i = 0; i < bytes.length; i += 64) {
  const w = [];
  for (let j = 0; j < 16; j++) {
    const z = i + j * 4;
    w.push((bytes[z] << 24) | (bytes[z+1] << 16) | (bytes[z+2] << 8) | bytes[z+3]);
  }
  for (let j = 16; j < 64; j++) {
    const x = w[j-15], y = w[j-2];
    w[j] = (w[j-16] + (r(x,7)^r(x,18)^(x>>>3)) + w[j-7] + (r(y,17)^r(y,19)^(y>>>10))) | 0;
  }
  let [a,b,c,d,e,f,g,t] = h;
  for (let j = 0; j < 64; j++) {
    const u = (t + (r(e,6)^r(e,11)^r(e,25)) + ((e&f)^(~e&g)) + k[j] + w[j]) | 0;
    const v = ((r(a,2)^r(a,13)^r(a,22)) + ((a&b)^(a&c)^(b&c))) | 0;
    [a,b,c,d,e,f,g,t] = [(u+v)|0,a,b,c,(d+u)|0,e,f,g];
  }
  [a,b,c,d,e,f,g,t].forEach((x,j) => { h[j] = (h[j] + x) >>> 0; });
}
const actual = h.map(x => x.toString(16).padStart(8,"0")).join("");
return {actual, expected, match: actual === expected};
```

Result:

```
{
 "ok": true,
 "value": "{\"actual\":\"a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6\",\"expected\":\"a8b793918c46e2d8d7bd3d799d2c2010fe92c7dedfe80913dfe628b0a2089cf6\",\"match\":true}",
 "reads": [
  "repo:config/arm-b-p2.toml",
  "repo:preregistrations/phase2/2026-12-17-draft.md"
 ],
 "ms": 0
}
```

<a id="s5577d296"></a>
## `s5577d296`

2026-12-17 21:36:40 CET · run by M1 (anthropic/claude-opus-5-5) · Table B

```js
const r = await read("repo:reviews/2026-12-17-phase2/record/result.md");
const d = await read("repo:preregistrations/phase2/2026-12-17-draft.md");
const dl = d.split("\n");
const pre = "> `preregistrations/phase2/2026-12-17-draft.md`: ";
const quotes = r.split("\n").filter(l => l.startsWith(pre)).map(l => l.slice(pre.length));
const res = quotes.map(q => {
  const i = dl.findIndex(x => x.trim() === q.trim());
  return {q: q.slice(0,90), line: i < 0 ? null : i + 1};
});
const sec = n => { let s=null; for (let i=0;i<n;i++) if (dl[i].startsWith("## ")) s=dl[i]; return s; };
return {n: quotes.length, missing: res.filter(x=>x.line===null), found: res.filter(x=>x.line!==null).map(x=>({...x, section: sec(x.line)}))};
```

Result:

```
{
 "ok": true,
 "value": "{\"n\":2,\"missing\":[],\"found\":[{\"q\":\"- the exact one-sided McNemar test on the pooled discordant positives gives p < 0.05;\",\"line\":129,\"section\":\"## The decision\"},{\"q\":\"- the exact 2⁸ batch-swap permutation test on the eight paired differences gives p < 0.05;\",\"line\":130,\"section\":\"## The decision\"}]}",
 "reads": [
  "repo:reviews/2026-12-17-phase2/record/result.md",
  "repo:preregistrations/phase2/2026-12-17-draft.md"
 ],
 "ms": 0
}
```
