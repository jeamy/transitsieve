// Headless capture of the replay named by REPLAY (a path, relative ones from this directory). node shot.mjs stills <outdir> <key[@seconds],key,…> [w] [h] [hash]
// | node shot.mjs video <out.mp4> [hash] [w] [h] [scale] | node shot.mjs eval '<js>' [hash]
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
const here = import.meta.dirname, [mode, out, keys, w = 1600, h = 900, hash = ''] = process.argv.slice(2);
const bin = process.env.CHROME || `${os.homedir()}/.cache/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell`;
const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'replay-')), ch = spawn(bin, ['--remote-debugging-port=0', `--user-data-dir=${prof}`, '--hide-scrollbars', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const url = await new Promise(r => { let b = ''; ch.stderr.on('data', d => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) r(m[0]); }); });
const port = new URL(url).port, tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const wait = new Map(), errs = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { wait.get(d.id)(d.error ? Promise.reject(new Error(JSON.stringify(d.error))) : d.result); wait.delete(d.id); } else if (d.method === 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); };
const cmd = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const ev = async x => { const r = await cmd('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description); return r.result.value; };
const snap = async (o = {}) => Buffer.from((await cmd('Page.captureScreenshot', { format: 'png', ...o })).data, 'base64');
try {
  await cmd('Runtime.enable'); await cmd('Page.enable');
  const video = mode === 'video', vh = keys || 'video';
  await cmd('Emulation.setDeviceMetricsOverride', { width: +w, height: +h, deviceScaleFactor: video ? +(hash || 1.2) : 1, mobile: +w < 700 });
  await cmd('Page.navigate', { url: `file://${path.resolve(here, process.env.REPLAY || 'kepler-5-replay.html')}#${video ? vh : mode === 'eval' ? keys || '' : hash}` }); await new Promise(r => setTimeout(r, 1500));
  if (mode === 'eval') console.log(JSON.stringify(await ev(out), null, 1));
  else if (!video) { fs.mkdirSync(out, { recursive: true }); for (const k of keys.split(',')) { const [key, off = '3'] = k.split('@'); await ev(`(()=>{const e=REPLAY.film.find(e=>e.key==='${key}');REPLAY.show(e.t+${off},true)})()`); fs.writeFileSync(`${out}/${key.replace(/\W/g, '_')}_${w}${hash}.png`, await snap()); } }
  else {
    const fps = 30, film = await ev('REPLAY.film.map(e=>[e.t,e.dur])'), total = await ev('REPLAY.TOTAL'), n = Math.floor(total * fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', fps, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'main', '-preset', 'medium', '-crf', '20', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-f', 'mp4', out + '.part'], { stdio: ['pipe', 'inherit', 'inherit'] });
    const push = b => new Promise(r => ff.stdin.write(b) ? r() : ff.stdin.once('drain', r));
    let sig = '', buf = null, shots = 0;
    for (let f = 0; f < n; f++) {
      // only photograph frames in which something moved
      const s = await ev(`(()=>{REPLAY.show(${f / fps});return [document.getElementById('clock').textContent+document.getElementById('cap').textContent,...['tablePane','planPane','filesPane'].map(i=>Math.round(document.getElementById(i).scrollTop*1.2)),document.getElementById('cursor').style.transform,document.getElementById('ripple').style.cssText,document.querySelector('[data-new]')?.style.opacity].join('|')})()`);
      if (s !== sig) { buf = Buffer.from((await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 93, optimizeForSpeed: true })).data, 'base64'); sig = s; shots++; }
      await push(buf); if (f % 900 === 0) console.log(`${(f / fps).toFixed(0)} / ${total.toFixed(0)} s, ${shots} shots`);
    }
    ff.stdin.end(); const rc = await new Promise(r => ff.on('close', r)); if (rc) throw new Error('ffmpeg ' + rc); fs.renameSync(out + '.part', out); console.log('done', n, 'frames', shots, 'shots');
  }
  if (errs.length) { console.log('PAGE ERRORS', errs); process.exitCode = 1; }
} finally { ws.close(); ch.kill(); await new Promise(r => ch.on('close', r)); fs.rmSync(prof, { recursive: true, force: true }); }
