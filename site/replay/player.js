'use strict';
const D = JSON.parse(document.getElementById('data').textContent);
const $ = s => document.querySelector(s), VIDEO = location.hash.includes('video'), CUTTING = location.hash.includes('cut');
let L = /\bde\b/.test(location.hash) ? 'de' : 'en';
const li = () => L === 'de' ? 0 : 1, t2 = (a, b) => L === 'de' ? a : b;
// R.run: what the export's snapshot.run would say of this run (aliases, budget, usage, tables), where the run is not the room's last and the export holds only the last one's
Object.assign(D.run, R.run); if (!D.run.aliases) throw new Error('The export holds the state of another run of this room: state this run in R.run (README)');
const AL = D.run.aliases, al = m => AL[m] || m, name = m => m === 'human' ? t2('Person', 'person') + ' (jea)' : m === 'table' ? t2('der Tisch', 'the table') : AL[m] ? `${AL[m]} · ${m}` : m;
const num = n => n.toLocaleString(t2('de-DE', 'en-US')), usd = (n, f = 2) => t2(n.toFixed(f).replace('.', ',') + ' $', '$' + n.toFixed(f));
const hms = ts => new Date(ts).toLocaleTimeString('de-AT', { timeZone: 'Europe/Vienna', hour12: false });
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const cut = (s, n) => s.length > n ? s.slice(0, n - 1) + '…' : s;
// The wording of FORUM's own interface
const UI = {
  de: { files: 'Dateien', repo: 'Repository', scripts: 'Skripte', table: 'Tisch', plan: 'Plan', which: 'Welcher Tisch', run: 'Lauf', at: 'Am Tisch', start: 'Lauf starten', active: 'läuft', ended: 'beendet', talk: 'Diskussion', decided: 'Beschlossen', und: 'So verstehen die Modelle den Auftrag', ballots: 'Abstimmungen', obj: 'Einwände', fix: 'Änderung', doc: 'Dokument', noDoc: 'Noch kein Dokument. Es beginnt mit dem ersten Lauf auf dieser Aufgabe.', version: 'Fassung', rev: 'Rev.', changed: 'geändert', intent: 'noch nicht geschrieben; soll sagen:', outcome: 'Vergleich der beiden Tische', accept: '👍 Diese Fassung annehmen', waiting: 'noch keine Antwort', me: 'Antworten', dl: 'Herunterladen', adopt: 'Ergebnis übernehmen', toQ: 'Zur Frage', toP: 'Zum Plan', kind: { understanding: 'Verständnis', question: 'Frage', answer: 'Antwort', proposal: 'Vorschlag', vote: 'Stimme', note: 'Notiz' }, agree: 'dafür', disagree: 'dagegen', approve: 'stimmt zu', reject: 'lehnt ab', forYou: 'Frage an dich', all: 'alle', to: 'an', noTalk: 'Noch nichts gesagt. Die Modelle sprechen beim Auftakt eines Laufs.', unchecked: 'nicht geprüft', ok: 'Prüfung bestanden', bad: 'Befund der Prüfung', bads: 'Befunde der Prüfung', open: 'offen', resolved: 'erledigt', lost: 'nicht gezählt', after: 'Nach dem Lauf', ws: 'Arbeitsbereich', pics: 'Bilder der Aufgabe, in der Wiedergabe nicht gezeigt' },
  en: { files: 'Files', repo: 'Repository', scripts: 'Scripts', table: 'Table', plan: 'Plan', which: 'Which table', run: 'Run', at: 'At the table', start: 'Start run', active: 'running', ended: 'ended', talk: 'Discussion', decided: 'Decided', und: 'How the models understand the brief', ballots: 'Ballots', obj: 'Objections', fix: 'fix', doc: 'Document', noDoc: 'No document yet. It begins with the first run on this task.', version: 'Version', rev: 'rev.', changed: 'changed', intent: 'not written yet; it is to say:', outcome: 'Comparison of the two tables', accept: '👍 Accept this version', waiting: 'no answer yet', me: 'Send', dl: 'Download', adopt: 'Take the result over', toQ: 'To the question', toP: 'To the plan', kind: { understanding: 'understanding', question: 'question', answer: 'answer', proposal: 'proposal', vote: 'vote', note: 'note' }, agree: 'agrees', disagree: 'disagrees', approve: 'approves', reject: 'rejects', forYou: 'Question to you', all: 'all', to: 'to', noTalk: 'Nothing said yet. The models speak at the kickoff of a run.', unchecked: 'not checked', ok: 'checks passed', bad: 'finding of the check', bads: 'findings of the check', open: 'open', resolved: 'resolved', lost: 'not counted', after: 'After the run', ws: 'Workspace', pics: 'pictures of the task, not shown in the replay' } };
const u = k => UI[L][k], tn = T => t2('Tisch ', 'table ') + T;
// What a room's R may leave out. TS: the tables that have a record; a room of ONE table has no comparison and no final round
for (const [k, v] of Object.entries({ view: {}, plan: [], look: {}, spot: {}, slow: [], drop: [], after: [], where: {}, sum: {} })) R[k] ??= v;
const TS = ['A', 'B'].filter(T => D.plans[T].length || D.talk[T].msgs.length), ONE = TS.length === 1;
// NONE: two tables that ended without a comparison. There is no result and nothing to accept; why(T) says how a table ended
const NONE = !ONE && !D.stat, why = T => ({ budget: t2('Budget verbraucht', 'budget used up'), rounds: t2('keine Mehrheit', 'no majority') })[D.run.tables[T].ended] || u('ended');
const stop = () => TS.every(T => D.run.tables[T].ended === 'budget') ? t2('beide Tische haben ihr Budget verbraucht', 'both tables used up their budget') : TS.map(T => `${tn(T)}: ${why(T)}`).join(', ');
// who accepted the version: the export's own words ("jea via transitsieve": a program in the owner's name)
const BY = (m => m ? [`${m[1]}, im Namen des Eigentümers`, `${m[1]}, in the owner’s name`] : ['von jea', 'by jea'])(/^\S+ via (\S+)$/.exec(D.accept?.who || ''));
const pl = (n, de, en) => t2(`${n} ${de}${n === 1 ? '' : 'n'}`, `${n} ${en}${n === 1 ? '' : 's'}`), clk = e => e.clock ? e.clock[li()] : hms(e.ts);

/* ---------- Markdown (the subset the documents use) ---------- */
function inl(s) {
  const code = [];
  s = esc(s).replace(/`([^`]+)`/g, (_, c) => `\u0001${code.push(c) - 1}\u0001`);
  s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<u>$1</u>').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[^\w*])\*([^*\s][^*]*)\*/g, '$1<em>$2</em>');
  return s.replace(/\u0001(\d+)\u0001/g, (_, i) => `<code>${code[i]}</code>`);
}
function md(src) {
  const a = src.split('\n'), o = []; let i = 0, m;
  const cells = r => r.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => inl(c.trim().replace(/\\\|/g, '|')));
  const isLi = l => /^\s*([-*]|\d+\.)\s+/.test(l);
  while (i < a.length) {
    const l = a[i];
    if (!l.trim()) { i++; continue; }
    if (/^```/.test(l)) { const b = []; i++; while (i < a.length && !/^```/.test(a[i])) b.push(a[i++]); i++; o.push(`<pre><code>${esc(b.join('\n'))}</code></pre>`); continue; }
    if (m = l.match(/^(#{1,6})\s+(.*)/)) { o.push(`<h4>${inl(m[2])}</h4>`); i++; continue; }
    if (l.trim().startsWith('|') && /^\s*\|?[\s:|-]+$/.test(a[i + 1] || '')) {
      const h = cells(l), rows = []; i += 2; while (i < a.length && a[i].trim().startsWith('|')) rows.push(cells(a[i++]));
      o.push(`<table><thead><tr>${h.map(c => `<th>${c}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`); continue;
    }
    if (/^>\s?/.test(l)) { const b = []; while (i < a.length && /^>/.test(a[i])) b.push(a[i++].replace(/^>\s?/, '')); o.push(`<blockquote>${b.map(inl).join('<br>')}</blockquote>`); continue; }
    if (isLi(l)) { // an item owns the lines indented below it, so lists and paragraphs inside it stay inside it
      const ind = x => x.match(/^\s*/)[0].length, base = ind(l), num = /^\s*\d/.test(l), tag = num ? 'ol' : 'ul', b = [], start = num ? +l.match(/\d+/)[0] : 1;
      while (i < a.length) {
        const x = a[i];
        if (isLi(x) && ind(x) <= base) { if (/^\s*\d/.test(x) !== num) break; b.push([x.replace(/^\s*([-*]|\d+\.)\s+/, '')]); i++; }
        else if (!x.trim()) { let n = i; while (n < a.length && !a[n].trim()) n++; if (n < a.length && (ind(a[n]) > base || (isLi(a[n]) && ind(a[n]) === base && /^\s*\d/.test(a[n]) === num))) { b.at(-1).push(''); i++; } else break; }
        else if (ind(x) > base) { b.at(-1).push(x); i++; } else break;
      }
      const item = x => { const r = x.slice(1), d = Math.min(...r.filter(y => y.trim()).map(ind)); let h = x[0]; while (r.length && r[0].trim() && !isLi(r[0]) && !/^\s*(>|\||```)/.test(r[0])) h += ' ' + r.shift().trim(); return inl(h) + (r.some(y => y.trim()) ? md(r.map(y => y.slice(d)).join('\n')) : ''); };
      o.push(`<${tag}${start > 1 ? ` start="${start}"` : ''}>${b.map(x => `<li>${item(x)}</li>`).join('')}</${tag}>`); continue;
    }
    const b = []; while (i < a.length && a[i].trim() && !/^(#{1,6}\s|```|>|\s*\|)/.test(a[i]) && !(b.length && isLi(a[i]))) b.push(a[i++]);
    if (!b.length) b.push(a[i++]); o.push(`<p>${inl(b.join(' '))}</p>`);
  }
  return o.join('');
}
const mdCache = {}, sec = k => mdCache[k] ||= md(D.texts[k]);

/* ---------- The film: every record of the export, in order of its time stamp ---------- */
const raw = [];
D.lines.forEach((x, i) => raw.push({ ts: x.ts, o: x, key: R.lines ? R.lines[i] : 'L' + i, type: 'line' })); // R.lines: the part each line plays, where a run went another way
D.roll.forEach(x => raw.push({ ts: x.ts, o: x, key: 'r:' + x.alias, type: 'roll' }));
for (const T of TS) {
  for (const x of D.talk[T].msgs) if (!R.drop.includes(`${T}:${x.msgId}`)) raw.push({ ts: x.ts, o: x, key: 'm:' + x.msgId, type: 'msg', T });
  for (const x of D.talk[T].decisions) raw.push({ ts: x.ts, o: x, type: 'dec', T });
  for (const x of D.talk[T].ballots) raw.push({ ts: x.ts, o: x, type: 'bal', T });
  for (const x of D.talk[T].objections) raw.push({ ts: x.ts, o: x, type: 'obj', T });
  for (const x of D.plans[T]) raw.push({ ts: x.ts, o: x, key: `v:${T}${x.n}`, type: 'ver', T });
}
D.compares.forEach((x, i) => raw.push({ ts: x.ts, o: x, type: 'cmp' }));
D.scripts.forEach(x => raw.push({ ts: x.ts, o: x, key: 's:' + x.scriptId, type: 'script', T: x.runId.endsWith('-A') ? 'A' : 'B' }));
raw.sort((a, b) => a.ts - b.ts);
const film = []; let view = 'B', pend = [], cn = 0, bn = {}, dn = {};
const add = e => { e.i = film.length; film.push(e); return e; };
const sw = (T, ts) => { if (T && T !== view) { add({ key: 'switch', type: 'switch', ts, T: view, to: T, dur: 1.5, click: '#tsel', pane: 'plan' }); view = T; } };
for (const r of raw) {
  if (r.type === 'obj' && r.o.model !== 'table') { pend.push(r); continue; }
  if (r.type === 'obj') { r.o.at = film.length - 1; continue; }
  if (r.key === 'v:A1' || r.key === (R.lines ? 'skip' : 'L9')) { r.o.at = film.length - 1; continue; }
  if (r.type === 'dec') {
    const last = film[film.length - 1];
    if (last.type === 'dec' && last.T === r.T) { r.o.at = last.i; continue; }
    r.key = `d:${r.T}:${dn[r.T] = (dn[r.T] || 0) + 1}`;
  }
  if (r.type === 'bal') { const n = `${r.T}:${r.o.round}`; bn[n] ??= 0; r.key = `b:${n}:${bn[n]++}`; }
  if (r.type === 'cmp') r.key = 'c:' + cn++;
  const viewFor = R.view[r.key] || r.T;
  if (r.key === 'X1') add({ key: 'go0', type: 'click', ts: r.ts, dur: 1.6, click: '#startbtn', pane: 'table', T: view });
  if (r.key === 'L1') add({ key: 'go', type: 'click', ts: r.ts, dur: 1.6, click: '#startbtn', pane: 'table', T: view });
  sw(viewFor, r.ts);
  if (r.key === 'L8') add({ key: 'go2', type: 'click', ts: r.ts, dur: 1.8, click: '#acceptbtn', pane: 'plan', T: view });
  const e = add({ key: r.key, type: r.type, ts: r.ts, o: r.o, T: view });
  r.o.at = e.i;
  // objections come with the ballot, or with the message of a review turn, that follows them
  if (r.type === 'bal' || (r.type === 'msg' && pend.length && pend[0].T === r.T && pend[0].o.model === r.o.model)) { pend.forEach(p => p.o.at = e.i); pend = []; }
}
const lastTs = film[film.length - 1].ts;
add({ key: 'end', type: 'end', ts: lastTs, T: R.base });
// R.after: what was done with the result after the run, outside the room (its clock is written out, the export has no record of it)
for (const s of R.after) { if (s.key === 'L8') add({ key: 'go2', type: 'click', ts: lastTs, clock: s.clock, dur: 1.8, click: '#acceptbtn', pane: 'plan', T: R.base }); s.at = add({ key: s.key, type: 'after', ts: lastTs, clock: s.clock, o: s, T: R.base }).i; }
add({ key: 'sum', type: 'sum', ts: lastTs, clock: R.after.at(-1)?.clock, T: R.base });
const words = s => s.split(/\s+/).length;
const CHAT = R.chap;
let T0 = 0, ch = 0;
film.forEach((e, i) => {
  // a view switch belongs to the chapter of the event it leads to
  const nx = e.type === 'switch' ? film[i + 1] : e; if (CHAT[nx.key]) ch = CHAT[nx.key]; e.ch = ch;
  e.pane ||= { roll: 'table', msg: 'table', dec: 'table', bal: 'table', ver: 'plan', cmp: 'plan', end: 'plan', sum: 'plan', script: 'files', line: 'table', after: 'plan' }[e.type];
  if (R.plan.includes(e.key)) e.pane = 'plan';
  if (!e.dur) {
    const c = CAP[e.key] ? words(CAP[e.key][0]) * .3 + 1.2 : 0;
    const body = e.type === 'msg' ? (e.o.kind === 'vote' ? 1.2 + words(e.o.text) * .035 : Math.min(6, 1.3 + words(e.o.text) * .05)) : e.type === 'ver' ? 4 : 2.6;
    e.dur = Math.max(c, body); if (e.key === 'end') e.dur = 17; if (e.key === 'sum') e.dur = 14; if (R.slow.includes(e.key)) e.dur += 4;
  }
  if (CUTTING) e.dur = CUT[e.key] || 0; // skipped scenes last 0 s: their records still count, at() lands on the next kept scene
  e.t = T0; T0 += e.dur;
});
if (!CUTTING && !location.hash.includes('full')) {
  const pass = e => PASS.includes(e.key) || (!CAP[e.key] && (e.type === 'msg' && (e.o.kind !== 'proposal' || e.o.model === 'table') || e.type === 'script'));
  film.forEach((e, i) => { if (pass(e)) e.dur = 0; else if (!CAP[e.key]) e.dur = { msg: 1.5, ver: 2, roll: 1.5 }[e.type] || 1.2; });
  // a view switch whose scenes are all passed over is passed over too
  let open = null; for (const e of film) { if (e.type === 'switch') { if (open) open.dur = 0; open = e; } else if (e.dur) open = null; }
  // and so is one that leads to the table already on screen
  let seen = film[0].T; for (const e of film) if (e.type === 'switch' && e.dur) { if (e.to === seen) e.dur = 0; else seen = e.to; }
  const own = film.filter(e => CAP[e.key] && e.dur), sum = a => a.reduce((n, e) => n + e.dur, 0), f = (FIVE - (sum(film) - sum(own))) / sum(own);
  own.forEach(e => e.dur *= f); T0 = 0; for (const e of film) { e.t = T0; T0 += e.dur; }
}
const OTHER = R.base === 'A' ? 'B' : 'A';
const TOTAL = T0, byKey = Object.fromEntries(film.map(e => [e.key, e]));
function caption(e) {
  if (CUTTING && CUTCAP[e.key]) return CUTCAP[e.key][li()];
  if (VIDEO && e.key === 'sum') return R.sum.video ? R.sum.video[li()] : t2('Der Weg zum Verdikt auf einen Blick.', 'The way to the verdict at a glance.');
  if (CAP[e.key]) return CAP[e.key][li()];
  if (e.key === 'go' || e.key === 'go0') return t2('Der Lauf wird gestartet.', 'The run is started.');
  if (e.key === 'go2') return t2('Der Eigentümer übernimmt das Ergebnis.', 'The owner takes the result over.');
  if (e.type === 'switch') return t2(`Die Ansicht wechselt zu Tisch ${e.to}.`, `The view switches to table ${e.to}.`);
  if (e.type === 'after') return e.o.text[li()];
  if (!e.o) return '';
  if (e.type === 'roll') return t2(`Appell: ${e.o.alias} (${e.o.model}) meldet sich.`, `Roll call: ${e.o.alias} (${e.o.model}) reports in.`);
  const m = al(e.o.model), th = '#' + e.o.thread;
  if (e.type === 'msg') {
    if (e.o.kind === 'vote') return e.o.stance === 'agree' ? t2(`${m} stimmt für ${th}.`, `${m} votes for ${th}.`) : t2(`${m} stimmt gegen ${th}.`, `${m} votes against ${th}.`);
    if (e.o.model === 'table') return t2(`Vorschlag aus dem Vergleich: „${e.o.text.match(/section "([^"]+)"/)[1]}“ von Tisch ${OTHER} übernehmen.`, `Proposal from the comparison: take over “${e.o.text.match(/section "([^"]+)"/)[1]}” from table ${OTHER}.`);
    return { understanding: t2(`${m} fasst den Auftrag zusammen.`, `${m} sums up the brief.`), proposal: t2(`${m} macht einen Vorschlag (${th}).`, `${m} makes a proposal (${th}).`), question: t2(`${m} stellt eine Frage an alle (${th}).`, `${m} asks everyone a question (${th}).`), answer: t2(`${m} antwortet auf ${th}.`, `${m} answers ${th}.`), note: t2(`${m} hält eine Notiz fest.`, `${m} leaves a note.`) }[e.o.kind];
  }
  if (e.type === 'ver') { const s = e.o.secs.find(s => s.id === e.o.changed[0]); return t2(`${m} schreibt „${s.title}“ (Tisch ${e.T}, Fassung ${e.o.n}).`, `${m} writes “${s.title}” (table ${e.T}, version ${e.o.n}).`); }
  if (e.type === 'bal' && e.o.vote === 'approve' && e.o.counts === false) return t2(`${m} stimmt Fassung ${e.o.version} zu, FORUM zählt die Zustimmung aber nicht (Runde ${e.o.round}).`, `${m} approves version ${e.o.version}, but FORUM does not count the approval (round ${e.o.round}).`);
  if (e.type === 'bal' && e.o.vote === 'approve') return t2(`${m} stimmt Fassung ${e.o.version} von Tisch ${e.T} zu (Runde ${e.o.round}).`, `${m} approves version ${e.o.version} of table ${e.T} (round ${e.o.round}).`);
  if (e.type === 'bal') return t2(`${m} lehnt Fassung ${e.o.version} von Tisch ${e.T} ab (Runde ${e.o.round}).`, `${m} rejects version ${e.o.version} of table ${e.T} (round ${e.o.round}).`);
  if (e.type === 'script') return e.o.result.ok ? t2(`Skript ${e.o.scriptId} liefert ein Ergebnis.`, `Script ${e.o.scriptId} returns a result.`) : /TextEncoder/.test(e.o.result.error) ? t2(`Skript ${e.o.scriptId} scheitert an der Sandbox: kein TextEncoder.`, `Script ${e.o.scriptId} fails in the sandbox: no TextEncoder.`) : t2(`Skript ${e.o.scriptId} scheitert.`, `Script ${e.o.scriptId} fails.`);
  return '';
}

/* ---------- The room at event k ---------- */
let K = -1;
const on = key => byKey[key] && byKey[key].i <= K, vis = a => a.filter(x => x.at <= K), nu = x => x.at === K ? ' data-new' : '';
const panel = (h, b) => `<div class="panel"><h2>${h}</h2>${b}</div>`;
// where a table stands; in a room of one table also the revision between two rounds and the closing ballot after the last
const phase = T => {
  if (on(T === 'A' ? 'L3' : 'L2')) return (NONE ? why(T) : t2('beendet', 'ended')) + ' · ' + num(D.run.tables[T].usage.tokens) + ' Tokens';
  const r = vis(D.talk[T].ballots).at(-1), v = vis(D.plans[T]).at(-1), N = D.run.rounds;
  if (ONE && r) return v.n > r.version ? t2(`Überarbeitung nach Runde ${r.round}`, `revision after round ${r.round}`) : r.round > N ? t2(`Schlussabstimmung (Runde ${r.round})`, `closing ballot (round ${r.round})`) : t2(`Abstimmung · Runde ${r.round} von ${N}`, `ballots · round ${r.round} of ${N}`);
  return r ? r.round > 2 ? t2(`Abstimmung · Runde ${r.round}`, `ballots · round ${r.round}`) : t2(`Abstimmung · Runde ${r.round} von 2`, `ballots · round ${r.round} of 2`) : v ? t2('Entwurf', 'draft') : t2('Auftakt', 'kickoff');
};
const noMaj = () => ONE && D.run.ended === 'rounds' && !R.byTable ? t2(`keine Mehrheit in ${pl(D.run.rounds, 'Runde', 'round')}`, `no majority within ${pl(D.run.rounds, 'Runde', 'round')}`) : '';
function status() {
  const b = (c, txt) => `<button class="b ${c}" type="button" tabindex="-1">${txt}</button>`;
  const row = (tone, line, btn = '') => `<div class="fp-status fp-status--${tone}"><span class="fp-status__line">${esc(line)}</span>${btn}</div>`;
  if (on('X1') && !on('X4')) return row('work', t2('Die KIs arbeiten · Appell', 'The models are at work · Roll call'), b('', u('toP')));
  if (!on('L1')) return row('idle', t2('Die Aufgabe steht. Wähle die Modelle und starte einen Lauf.', 'The task is set. Choose the models and start a run.'), b('b--primary', u('start')));
  const asked = R.ask && on(R.ask.q) && !on(R.ask.a);
  if (!on('L7')) {
    const n = vis(D.roll).length, busy = t2('Die KIs arbeiten', 'The models are at work');
    const ph = !on(R.first) ? D.roll.length ? t2(`Appell: ${n} von 3 Modellen da`, `Roll call: ${n} of 3 models here`) : t2('Appell', 'Roll call') : t2('Lauf: ', 'Run: ') + (ONE ? phase(TS[0]) : on('L5') ? t2('gemeinsame Schlussrunde', 'joint final round') : on('L4') ? t2('Blindvergleich', 'blind comparison') : t2('beide Tische arbeiten', 'both tables at work'));
    return row(asked ? 'ask' : 'work', `${busy} · ${ph}` + (asked ? t2(' · 1 Frage an dich', ' · 1 question for you') : ''), asked ? b('', u('toQ')) : b('', u('toP')));
  }
  if (asked) { const q = D.talk.A.msgs.find(m => 'm:' + m.msgId === R.ask.q).text; return row('ask', t2(`Wartet auf deine Antwort: M3 fragt: „${cut(q, 80)}“`, `Waiting for your answer: M3 asks: "${cut(q, 80)}"`), b('', u('toQ'))); }
  if (NONE) return row('idle', t2(`Lauf beendet, ${stop()}: kein Vergleich, kein Ergebnis, nichts anzunehmen.`, `Run ended, ${stop()}: no comparison, no result, nothing to accept.`));
  if (R.byTable) return row('done', t2(`Fassung ${R.ver} angenommen, vom Tisch (2 von 3).`, `Version ${R.ver} accepted, by the table (2 of 3).`), `<span class="toplink toplink--primary">${u('dl')}</span>`);
  if (!on('L8') && noMaj()) return row('idle', t2(`Lauf beendet, ${noMaj()}. Fassung ${R.ver} liegt vor, nicht angenommen.`, `Run ended, ${noMaj()}. Version ${R.ver} is there, not accepted.`), b('', u('adopt')));
  if (!on('L8')) return row('idle', t2(`Fassung ${R.ver} liegt vor, noch nicht angenommen.`, `Version ${R.ver} is there, not accepted yet.`), b('', u('adopt')));
  return row('done', t2(`Fassung ${R.ver} angenommen.`, `Version ${R.ver} accepted.`), `<span class="toplink toplink--primary">${u('dl')}</span>`);
}
function runPanel() {
  const p = (x, a) => `<span class="pill${a ? ' pill--accent' : ''}">${x}</span>`, f = D.forecast, out = [];
  const fc = f ? p(t2('erwartet: ', 'expected: ') + `${usd(f.usd.low)}–${usd(f.usd.high)} · ${num(f.tokens.low)}–${num(f.tokens.high)} Tokens`) : '';
  if (on('X1') && !on('X4')) return panel(u('run'), `<div class="runline" data-id="run0">${p(u('active'), 1)}${fc}</div>`);
  if (on('X4') && !on('L1')) return panel(u('run'), `<div class="runline" data-id="run0"${D.lines[R.lines.indexOf('X4')].at === K ? ' data-new' : ''}>${p(u('ended'))}${p(t2(...R.failed))}${fc}</div><button class="b b--primary" id="startbtn" type="button" tabindex="-1">${u('start')}</button>`);
  if (!on('L1')) return panel(u('run'), `<div class="runline">${fc}</div><button class="b b--primary" id="startbtn" type="button" tabindex="-1">${u('start')}</button>`);
  const done = on('L7'); out.push(p(done ? u('ended') : u('active'), !done));
  const B = D.run.budget; // a budget is in tokens, in dollars, or both
  if (done) out.push(p(usd(D.run.usage.costUsd) + (B.tokens ? '' : ' / ' + usd(B.usd))), p(num(D.run.usage.tokens) + (B.tokens ? ` / ${num(B.tokens)}` : '') + ' Tokens')); else out.push(p('Budget ' + (B.tokens ? num(B.tokens) + ' Tokens' : usd(B.usd))));
  out.push(fc);
  if (on(R.first)) for (const T of TS) out.push(p(`${tn(T)}: ${phase(T)}`));
  if (on('L5')) out.push(p(t2(`Basis: Tisch ${R.base} (von ${D.stat.prefer[R.base]} von 3 Modellen bevorzugt)`, `base: table ${R.base} (preferred by ${D.stat.prefer[R.base]} of 3 models)`)));
  const a = D.run.accepted;
  if (done && ONE) out.push(p(a ? t2(`vom Tisch angenommen in Runde ${a.round} (${a.approvals} von ${a.of})`, `accepted by the table in round ${a.round} (${a.approvals} of ${a.of})`) : noMaj() || u('ended')), p(a ? t2(`Ergebnis: Fassung ${R.ver}`, `result: version ${R.ver}`) : t2(`neueste Fassung: ${R.ver}`, `newest version: ${R.ver}`), 1));
  if (done && NONE) out.push(p(stop()), p(t2('kein Vergleich, kein Ergebnis', 'no comparison, no result'), 1));
  else if (done && !ONE) out.push(p(t2(`Schlussrunde: ${D.stat.final.agreed} von ${D.stat.final.points} Punkten übernommen, ${D.stat.final.accepted ? 'angenommen' : 'nicht angenommen: die Basis bleibt'}`, `final round: ${D.stat.final.agreed} of ${D.stat.final.points} points taken over, ${D.stat.final.accepted ? 'accepted' : 'not accepted: the base stays'}`)), p(t2(`Ergebnis: Tisch ${R.base}, Fassung ${R.ver}`, `result: table ${R.base}, version ${R.ver}`), 1));
  // without a roll call (R.run: an earlier run of the room) the panel names who sits at the table
  const who = ['M1', 'M2', 'M3'].map(a => { const r = D.roll.find(x => x.alias === a) || { model: Object.keys(AL).find(m => AL[m] === a), text: '', at: -1 }, y = r.at <= K; return `<div class="answer${y ? '' : ' answer--waiting'}" data-id="r:${a}"${nu(r)}><div class="answer__who"><b>${a}</b><span>${r.model}</span></div><div>${y ? esc(r.text) : u('waiting')}</div></div>`; }).join('');
  return panel(u('run'), `<div class="runline">${out.join('')}</div><div class="fieldlabel">${u('at')}</div><div class="answers">${who}</div>`);
}
const title = (T, id) => D.plans[T][0].secs.find(s => s.id === id).title;
const chip = (c, x) => `<span class="chip ${c}">${x}</span> `;
const settled = (T, o) => ['resolved', 'confirmed', 'withdrawn'].includes(o.state) && o.revisedIn && on(`v:${T}${o.revisedIn}`);
function objHtml(T, o) {
  const st = settled(T, o) ? 'resolved' : 'open';
  return `${chip(st === 'open' ? 'chip--wait' : 'chip--ok', u(st))}<i>${title(T, o.sectionId)}:</i> ${inl(o.defect)} <span class="muted">${u('fix')}: ${inl(o.fix)}</span>`;
}
function talkPanel(T) {
  const k = D.talk[T], ms = vis(k.msgs), de = vis(k.decisions), ba = vis(k.ballots), ob = vis(k.objections), h = [];
  de.forEach((d, i) => h.push(`<div class="talk__decision"${i === de.findIndex(x => x.at === K) ? ` data-id="dec"` : ''}${nu(d)}><b>${u('decided')}</b> ${inl(d.text)} <span class="muted">(${t2(`${d.agreed.length} von ${d.of} einig`, `${d.agreed.length} of ${d.of} agreed`)})</span></div>`));
  const un = ms.filter(m => m.kind === 'understanding');
  if (un.length) h.push(`<details${un.some(m => m.at === K) ? ' open' : ''}><summary>${u('und')}</summary>${un.map(m => `<div class="msg" data-id="m:${m.msgId}"${nu(m)}><b>${name(m.model)}</b>${inl(m.text)}</div>`).join('')}</details>`);
  if (ba.length) {
    // the final round counts its rounds from 1 again, so ballots are told apart by round and version
    const id = b => b.round + ':' + b.version, vers = [...new Set(ba.map(id))], of = v => ba.filter(b => id(b) === v), acc = ONE ? D.run.accepted : D.accept?.by === 'majority' && T === D.accept.table && D.accept, final = v => acc && v === acc.round + ':' + acc.version, lost = b => b.vote === 'approve' && b.counts === false;
    const head = v => ONE ? of(v)[0].round > D.run.rounds ? t2(`Schlussabstimmung (Runde ${of(v)[0].round})`, `closing ballot (round ${of(v)[0].round})`) : `${t2('Runde', 'round')} ${of(v)[0].round}` : final(v) ? t2('Schlussrunde', 'final round') : `${t2('Runde', 'round')} ${of(v)[0].round}`;
    h.push(`<details open data-id="bal"><summary>${u('ballots')}</summary>${vers.map(v => `<div class="msg"><b>${head(v)} · ${u('version')} ${of(v)[0].version}</b>${of(v).map(b => `<span class="chip ${lost(b) ? 'chip--wait' : b.vote === 'approve' ? 'chip--ok' : 'chip--bad'}" data-id="bal${b.at}"${nu(b)}>${name(b.model)}: ${u(b.vote)}${lost(b) ? ' · ' + u('lost') : ''}</span>`).join(' ')}</div>`).join('')}</details>`);
    const v = vers.at(-1), no = of(v).filter(b => b.vote === 'reject' || lost(b));
    if (!on('L8') && no.length) {
      const r = no[0].round, yes = of(v).filter(b => b.vote === 'approve' && !lost(b)).sort((a, b) => al(a.model).localeCompare(al(b.model))), doc = D.plans[T].find(x => x.n === no[0].version), n = yes.length;
      // a majority of counted approvals and still no acceptance: every approver had written a section of the version (FORUM's rule until deviation 3 of Phase 2)
      const own = ONE && !final(v) && of(v).length === Object.keys(AL).length && n * 2 > of(v).length && yes.every(b => doc.secs.some(s => s.model === b.model)), secs = own && doc.secs.map(s => `${esc(s.title)}: ${al(s.model)}`).join(', '), who = yes.map(b => al(b.model)).join(t2(' und ', ' and '));
      const auth = own ? `<div class="msg" data-id="whyauth"${nu(of(v).at(-1))}><b>FORUM</b>${t2(`${n} gezählte Zustimmungen, von ${who}. ${n === 2 ? 'Beide' : 'Alle'} haben Abschnitte dieser Fassung geschrieben (${secs}). Allein auf die Zustimmung der Verfasser nahm FORUM damals keine Fassung an.`, `${n} counted approvals, by ${who}. ${n === 2 ? 'Both' : 'All'} wrote sections of this version (${secs}). At that time FORUM did not accept a version on its authors’ approval alone.`)}</div>` : '';
      h.push(`<div class="whynot"><b>${final(v) ? t2('Was gegen die Fassung spricht', 'What speaks against the version') : ONE && r > D.run.rounds ? t2('Warum die Schlussabstimmung nicht angenommen hat', 'Why the closing ballot did not accept') : t2(`Warum Runde ${r} nicht angenommen hat`, `Why round ${r} did not accept`)}</b>${auth}${no.map(b => `<div class="msg" data-id="why${b.at}"${nu(b)}><b>${name(b.model)}</b>${lost(b) ? chip('chip--wait', `${u('approve')} · ${u('lost')}`) : chip('chip--bad', u('reject'))}<ul>${lost(b) ? (b.why ? `<li>FORUM: ${esc(b.why)}</li>` : '') + b.criteria.filter(c => c.backed === false).map(c => `<li>${t2('Kriterium', 'criterion')} ${c.n} ("${esc(cut(k_crit(c.n), 60))}"), ${t2('die angeführten Worte', 'the words it gives')}: <code>${esc(c.text)}</code></li>`).join('') : ''}${b.criteria.filter(c => !c.met).map(c => `<li>${t2('Kriterium', 'criterion')} ${c.n} ("${esc(cut(k_crit(c.n), 60))}"): ${inl(c.text)}</li>`).join('')}${ob.filter(o => o.model === b.model && o.round === b.round && o.at === b.at).map(o => `<li><i>${title(T, o.sectionId)}:</i> ${inl(o.defect)} <span class="muted">${u('fix')}: ${inl(o.fix)}</span></li>`).join('')}</ul></div>`).join('')}</div>`);
    }
  }
  if (ob.length) h.push(`<details><summary>${u('obj')} (${ob.length})</summary>${ob.map(o => `<div class="msg"><b>${name(o.model)}</b>${objHtml(T, o)}</div>`).join('')}</details>`);
  for (const m of ms.filter(m => m.thread === m.msgId && m.kind !== 'understanding')) {
    const re = ms.filter(x => x.thread === m.msgId && x !== m), mine = m.to === 'person', open = mine && !re.length;
    h.push(`<div class="talk__thread${open ? ' is-open' : ''}"><div class="msg" data-id="m:${m.msgId}"${nu(m)}><b>${name(m.model)}</b>${chip('', open ? u('forYou') : u('kind')[m.kind] + (m.to ? ` ${u('to')} ${mine ? t2('die Person', 'the person') : u('all')}` : ''))}<span class="muted">#${m.msgId}</span> ${inl(m.text)}</div>${re.map(x => `<div class="msg talk__reply" data-id="m:${x.msgId}"${nu(x)}><b>${name(x.model)}</b>${x.kind === 'vote' ? chip(x.stance === 'agree' ? 'chip--ok' : 'chip--bad', u(x.stance)) : ''}${inl(x.text)}</div>`).join('')}</div>`);
  }
  return panel(`${u('talk')} · ${tn(T)}`, `<div class="talk">${h.join('') || `<div class="empty">${u('noTalk')}</div>`}</div>`);
}
const k_crit = n => D.criteria[n - 1];
function tablePane(T) {
  return `<h2>${u('table')}</h2><div class="fp-brief" data-id="brief"><p>${esc(D.brief)}</p><ul>${D.own.map(c => `<li>${esc(c)}</li>`).join('')}</ul></div>${runPanel()}${on('L1') ? talkPanel(T) : ''}`;
}
function planPane(T) {
  const vs = vis(D.plans[T]), fin = on('L7'), h = [];
  const opt = fin && !NONE && T === R.base && (!ONE || R.byTable || on('L8')) ? `${tn(T)} · ${t2('Ergebnis', 'result')}` : tn(T);
  h.push(`<div class="rp-planhead"><h2>${u('plan')}</h2>${ONE ? '' : `<div class="fieldlabel" style="margin-top:0">${u('which')}</div><select id="tsel" tabindex="-1"><option>${opt}</option></select>`}</div>`);
  const af = vis(R.after), tone = { ok: 'chip--ok', bad: 'chip--bad' };
  if (af.length) h.push(`<div data-id="after">` + panel(R.afterTitle ? R.afterTitle[li()] : u('after'), `<div class="talk rp-check">${af.map(s => `<div class="msg" data-id="${s.key}"${nu(s)}><span class="rp-when">${s.clock[li()]}</span>${s.chip ? chip(tone[s.tone] || 'chip--wait', s.chip[li()]) : ''}${inl(s.text[li()])}</div>`).join('')}</div>`) + '</div>');
  const cs = vis(D.compares);
  if (on('L4')) {
    const st = D.stat.tables, yes = t2('nein', 'no');
    h.push(`<div data-id="cmp">` + panel(u('outcome'), (fin ? `<div class="runline"><span class="pill pill--accent">${t2(`Ergebnis: Tisch ${R.base}, Fassung ${R.ver}`, `result: table ${R.base}, version ${R.ver}`)}</span>${R.byTable ? `<span class="pill">${t2('vom Tisch angenommen (2 von 3)', 'accepted by the table (2 of 3)')}</span>` : on('L8') ? `<span class="pill">${t2('von einer Person angenommen', 'accepted by a person')}</span>` : ''}</div>` : '') +
      `<table class="stats"><thead><tr>${(L === 'de' ? ['Tisch', 'Runden', 'Tokens', 'Kosten', 'einig', 'Zustimmungen', 'Basis'] : ['Table', 'Rounds', 'Tokens', 'Cost', 'agreed', 'Approvals', 'Base']).map(x => `<th>${x}</th>`).join('')}</tr></thead><tbody>${['A', 'B'].map(x => `<tr><td>${x}</td><td>${st[x].rounds}</td><td>${num(st[x].tokens)}</td><td>${usd(st[x].costUsd, 4)}</td><td>${yes}</td><td>${st[x].approvals}</td><td>${x === R.base && on('L5') ? `✓ (${D.stat.prefer[x]} / 3)` : ''}</td></tr>`).join('')}</tbody></table>` +
      cs.map(c => `<details class="compare" data-id="c${c.at}"${c.at === K ? ' open' : ''}${nu(c)}><summary><b>${name(c.model)}</b> ${t2(`bevorzugt Tisch ${c.prefer}`, `prefers table ${c.prefer}`)}</summary><ul>${c.criteria.map(x => `<li>${chip('', `${x.n}: ${tn(x.prefer)}`)}${inl(x.text)}</li>`).join('')}</ul></details>`).join('')) + '</div>');
  }
  if (!vs.length) return h.join('') + panel(u('doc'), `<div class="empty">${u('noDoc')}</div>`);
  const v = fin && T === R.base ? vs.find(x => x.n === R.ver) : vs.at(-1);
  // FORUM's own check of a version: from R.checks (with the event it shows from), else as the export has it with the version
  const c0 = R.checks && R.checks.find(c => c[0] === T && c[1] === v.n && on(c[2])), ck = R.checks ? c0 ? c0[3] ? 'ok' : 'bad' : 'unchecked' : v.chk ? v.chk.ok ? 'ok' : 'bad' : 'unchecked', bad = R.checks ? D.checks[T] : v.chk ? v.chk.failures : [];
  const obs = vis(D.talk[T].objections);
  h.push(`<div data-id="doc">` + panel(`${u('doc')} · ${opt}`, `<div class="row"><span class="pill pill--accent">${u('version')} ${v.n} · ${al(v.model)}</span><span class="pill">${num(+(v.bytes / 1e3).toFixed(1))} kB</span>${chip(ck === 'ok' ? 'chip--ok' : ck === 'bad' ? 'chip--bad' : 'chip--wait', ck === 'bad' ? `${bad.length} ${u(bad.length > 1 ? 'bads' : 'bad')}` : u(ck))}${R.byTable && fin && T === R.base ? chip('chip--ok', t2(`Fassung ${R.ver} angenommen (vom Tisch)`, `version ${R.ver} accepted (by the table)`)) : on('L8') && T === R.base ? chip('chip--ok', t2(`Fassung ${R.ver} angenommen (${BY[0]})`, `version ${R.ver} accepted (${BY[1]})`)) : fin && NONE ? chip('chip--wait', t2('kein Ergebnis: nichts anzunehmen', 'no result: nothing to accept')) : ''}</div>${ck === 'bad' ? `<div class="findings" data-id="chk" data-new><ul>${bad.map(f => `<li><b>${title(T, f.sectionId)}</b> ${inl(f.text)}</li>`).join('')}</ul></div>` : ''}${fin && !NONE && T === R.base && !R.byTable && !(ONE && on('L8')) ? `<div class="row"><button class="b" id="acceptbtn" type="button" tabindex="-1">${u('accept')}</button></div>` : ''}
    <div class="doc">${v.secs.map(s => { const c = v.changed.includes(s.id), so = obs.filter(o => o.sectionId === s.id), op = so.filter(o => !settled(T, o));
    return `<section class="doc__section${c ? ' is-changed' : ''}" data-id="${s.id}"${c && v.at === K ? ' data-new' : ''}><h3>${esc(s.title)} <span class="muted">${u('rev')} ${s.rev} · ${name(s.model)}${c ? ' · ' + u('changed') : ''}</span></h3>${op.map(o => `<div class="doc__objection">${chip('chip--wait', u('open'))}<b>${name(o.model)}</b> ${inl(o.defect)}</div>`).join('')}${so.length > op.length ? `<div class="muted doc__settled">${t2(`${so.length - op.length} erledigte${so.length - op.length > 1 ? ' Einwände' : 'r Einwand'}`, `${so.length - op.length} settled objection${so.length - op.length > 1 ? 's' : ''}`)}</div>` : ''}${s.rev === 1 ? `<p class="muted">${u('intent')} ${inl(D.texts[s.k])}</p>` : sec(s.k)}</section>`; }).join('')}</div>`) + '</div>');
  return h.join('');
}
function filesPane() {
  const ss = vis(D.scripts).slice().reverse(), now = film[K].type === 'script';
  const pics = D.images && (!byKey.P0 || on('P0')) ? `<div class="fp-meta" data-id="pics"${byKey.P0 && byKey.P0.i === K ? ' data-new' : ''}>${D.images} ${u('pics')}</div>` : '';
  return `<h2>${u('files')}</h2><b>${D.src.commit ? `${u('repo')}<br>${D.src.name}` : u('ws')}</b><div class="fp-meta">${D.src.files} ${t2('Dateien', 'files')} · ${num(+(D.src.bytes / 1e3).toFixed(1))} kB${D.src.commit ? ' · ' + D.src.commit.slice(0, 12) : ''}</div>${pics}
  <details class="fp-fold"${now ? ' open' : ''}><summary>${u('scripts')}${ss.length ? ` (${ss.length})` : ''}</summary><ul class="fp-runs">${ss.slice(0, now ? 1 : 9).map(s => `<li class="fp-run fp-run--${s.result.ok ? 'ok' : 'bad'}" data-id="s:${s.scriptId}"${nu(s)}><code>script:${s.scriptId}</code> <span class="muted">${esc(s.by.slice(0, 2))} · ${s.result.ok ? t2('lieferte', 'returned') : t2('scheiterte', 'failed')}</span><pre class="fp-result">${esc(cut(String(s.result.ok ? s.result.value : s.result.error), 420))}</pre></li>`).join('')}</ul></details>`;
}
function chapPane() {
  const c = film[K].ch;
  return `<h2>${t2('Wiedergabe', 'Replay')}</h2><ol class="rp-steps">${CH.map((x, i) => { const e = film.find(e => e.ch === i); return `<li><button type="button" class="fp-guidestep ${i === c ? 'fp-guidestep--now' : i < c ? 'fp-guidestep--done' : ''}" data-go="${e.i}"><span class="fp-guiden">${i < c ? '✓' : i + 1}</span><span>${x[li()]}</span></button></li>`; }).join('')}</ol>`;
}
const last = {};
function put(id, html) { if (last[id] !== html) { $(id).innerHTML = html; last[id] = html; return true; } }
function target(e) {
  const id = { brief: 'brief' }[e.key] || ({ roll: e.key, msg: e.key, dec: 'dec', script: e.key, end: R.verdict, sum: R.verdict }[e.type]);
  if (e.click) return e.click;
  if (e.type === 'bal') return `[data-id="${e.o.vote === 'approve' && e.o.counts !== false ? 'bal' : 'why'}${e.i}"]`;
  if (e.type === 'cmp') return `[data-id="c${e.i}"]`;
  if (e.type === 'ver') return `#planPane [data-id="${R.look[e.key] || e.o.changed[0]}"]`;
  if (id) return `[data-id="${id}"]`;
  if (R.look[e.key] || e.type === 'after') return `[data-id="${R.look[e.key] || e.key}"]`;
  return { X1: '[data-id="run0"]', X4: '[data-id="run0"]', LA: '[data-id="bal"]', L0: '[data-id="brief"]', L1: '[data-id="r:M1"]', L2: `[data-id="${R.look.L2}"]`, L3: `[data-id="${R.look.L3}"]`, L4: '[data-id="cmp"]', L5: '[data-id="cmp"]', L6: `[data-id="${R.look.L6}"]`, L7: NONE ? '#tablePane .runline' : '[data-id="cmp"]', L8: '#acceptbtn' }[e.key];
}
const PANES = ['#tablePane', '#planPane', '#filesPane'];
let shot = null, cur = { x: innerWidth * .5, y: innerHeight * .55 };
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
function enter(k, snap) {
  const e = film[K = k], keep = PANES.map(p => $(p).scrollTop);
  $('#room').className = `fp-main fp-room fp-room--${e.pane === 'plan' ? 'plan' : 'table'}`;
  put('#roombar', `<span class="fp-live is-live">live</span><span class="fp-meta">${t2('Eigentümer', 'owner')}</span>${status()}`);
  put('#filesPane', filesPane()); put('#chap', chapPane()); put('#tablePane', tablePane(e.T)); put('#planPane', planPane(e.T));
  PANES.forEach((p, i) => $(p).scrollTop = keep[i]);
  $('#clock').textContent = clk(e); $('#cap').textContent = caption(e);
  $('#where').textContent = R.where[e.key] ? R.where[e.key][li()] : ONE ? e.type === 'sum' ? t2('Rückblick', 'Summary') : e.clock ? 'transitsieve' : ['line', 'roll', 'click'].includes(e.type) ? 'FORUM' : tn(e.T).replace(/^t/, 'T') : ['L0', 'L1', 'go', 'go0', 'X1', 'X4'].includes(e.key) || e.type === 'roll' || e.ch === 6 ? 'FORUM' : e.ch === 7 || e.ch === 8 && R.byTable ? t2('Schlussrunde', 'Final round') : e.ch === 8 ? 'jea' : t2('Tisch ', 'Table ') + (e.to || e.T);
  // camera
  const sel = target(e); let el = sel && $(sel);
  const spot = R.spot[e.key]; // the passage the caption speaks of
  if (el && spot) el = [...el.querySelectorAll('p,h4,li')].find(x => x.textContent.startsWith(spot)) || el;
  const pane = el && el.closest('.fp-pane');
  shot = { e, el, pane, from: pane ? pane.scrollTop : 0, to: 0, pan: 0, news: [...document.querySelectorAll('[data-new]')] };
  if (pane) {
    const y = el.getBoundingClientRect().top - pane.getBoundingClientRect().top + pane.scrollTop, H = pane.clientHeight, max = pane.scrollHeight - H, head = pane.id === 'planPane' ? $('.rp-planhead').offsetHeight + 10 : 12;
    const want = e.type === 'roll' || el.offsetHeight > H * .6 ? y - head : y - Math.max(head, H * .32);
    shot.to = Math.max(0, Math.min(max, e.click === '#tsel' ? pane.scrollTop : want));
    if (spot && e.key !== 'end') shot.to = Math.min(max, y - head - 8);
    else if (e.key === 'end') { shot.to = Math.min(max, y - head - 8); shot.pan = Math.min(max - shot.to, (e.dur - 1.6) * 100); }
    else if (['ver', 'cmp', 'bal'].includes(e.type)) shot.pan = Math.max(0, Math.min(max - shot.to, el.offsetHeight - H * .75, (e.dur - 1.6) * (e.key === 'end' ? 130 : 110)));
  }
  shot.c0 = snap ? null : { ...cur };
  const on2 = e.type === 'sum'; $('#sum').classList.toggle('on', on2);
  if (on2) put('#sum', `<div class="fp-card"><h1>${R.sum.title ? R.sum.title[li()] : t2('Wie es zum Verdikt kam', 'How the verdict came about')}</h1><ol>${SUM.map(s => `<li><button class="link" type="button" data-go="${byKey[s[0]].i}">${clk(byKey[s[0]])}</button>${s[1 + li()]}</li>`).join('')}</ol><p class="fp-meta">${t2('Nachgestellt aus export.json. Texte, Stimmen, Fassungen und Uhrzeiten sind original; Mauszeiger, Kamerafahrten, Tempo und Untertitel sind hinzugefügt.', 'Re-enacted from export.json. Texts, votes, versions and times are original; pointer, camera moves, pace and captions were added.')}${R.sum.note ? ' ' + R.sum.note[li()] : ''}</p></div>`);
  // where the pointer goes, measured with the pane at its final position
  if (el && !on2) {
    if (pane) pane.scrollTop = shot.to;
    const r = el.getBoundingClientRect(); shot.c1 = e.click ? { x: r.left + Math.min(r.width * .5, 160), y: r.top + r.height * .55 } : { x: Math.min(r.right - 30, r.left + r.width * .86), y: Math.min(innerHeight - 170, r.top + Math.min(r.height * .5, 60)) };
    if (pane && !snap) pane.scrollTop = shot.from;
  } else shot.c1 = { ...cur };
}
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
function draw(loc, force) {
  const s = shot, e = s.e, p = reduce ? 1 : ease(loc / Math.min(.8, (e.dur || 1) * .5));
  if (s.pane && (loc < 1 || force)) s.pane.scrollTop = s.from + (s.to - s.from) * p;
  if (s.pan && loc > 1.2) s.pane.scrollTop = s.to + s.pan * ease((loc - 1.2) / Math.max(1, e.dur - 1.6));
  const o = reduce ? 1 : ease((loc - .3) / .4); for (const n of s.news) { n.style.opacity = o; n.style.translate = `0 ${(1 - o) * 8}px`; }
  const c0 = s.c0 || s.c1; cur = { x: c0.x + (s.c1.x - c0.x) * p, y: c0.y + (s.c1.y - c0.y) * p };
  $('#cursor').style.transform = `translate(${cur.x}px,${cur.y}px)`;
  const q = e.click ? (loc - .9) / .45 : 2; $('#ripple').style.cssText = q > 0 && q < 1 ? `opacity:${1 - q};transform:translate(${cur.x}px,${cur.y}px) scale(${.4 + q})` : '';
}
/* ---------- Transport ---------- */
let now = 0, playing = false, prev = 0;
const mmss = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
const at = t => { let k = film.length - 1; while (k && film[k].t > t) k--; return k; };
function show(t, snap, only) { // only: the index of a scene that playing passes over
  now = Math.max(0, Math.min(TOTAL - .01, t)); const k = only ?? at(now);
  if (k !== K || snap) enter(k, snap || k < K || film.slice(K + 1, k).some(e => e.dur));
  draw(only === undefined ? now - film[k].t : 1.1, snap);
  if (!VIDEO) { $('#seek').value = now; $('#time').textContent = `${mmss(now)} / ${mmss(TOTAL)}`; }
}
function tick(ts) { if (!playing) return; const dt = Math.min(.1, (ts - prev) / 1000) * +$('#speed').value; prev = ts; if (now + dt >= TOTAL) { show(TOTAL); play(false); return; } show(now + dt); requestAnimationFrame(tick); }
function play(v) { if (v && now >= TOTAL - .05) show(0, true); playing = v; $('#play').textContent = v ? '⏸' : '▶'; $('#play').setAttribute('aria-label', v ? 'Pause' : t2('Abspielen', 'Play')); if (v) { prev = performance.now(); requestAnimationFrame(tick); } }
// jumping to a step shows it settled, so that its text can be read at once
const go = (k, settled = true) => { k = Math.max(0, Math.min(film.length - 1, k)); if (!film[k].dur) { play(false); show(film[k].t, true, k); } else show(film[k].t + (settled && !playing ? Math.min(1.1, film[k].dur * .9) : 0), true); };
const step = d => { let k = K + d; while (film[k] && (CUTTING && !film[k].dur || ['switch', 'click'].includes(film[k].type))) k += d; go(k); };
function lang(l) { L = l; document.documentElement.lang = l; for (const k in last) delete last[k]; document.querySelectorAll('[data-l]').forEach(b => b.classList.toggle('is-active', b.dataset.l === l)); $('#tag').textContent = t2('● Nachgestellt aus dem Protokoll', '● Re-enacted from the record'); $('#prev').title = t2('Schritt zurück (←)', 'Step back (←)'); $('#next').title = t2('Schritt vor (→)', 'Step forward (→)'); $('#play').title = t2('Abspielen/Pause (Leertaste)', 'Play/pause (space)'); $('#seek').setAttribute('aria-label', t2('Position', 'Position')); $('#speed').setAttribute('aria-label', t2('Tempo', 'Speed')); K >= 0 && !film[K].dur ? go(K) : show(now, true); }
$('#crumb').textContent = D.room; $('#seek').max = TOTAL; if (VIDEO) document.body.classList.add('video'); if (VIDEO && CUTTING) document.body.classList.add('cut');
$('#play').onclick = () => play(!playing); $('#prev').onclick = () => step(-1); $('#next').onclick = () => step(1);
$('#seek').oninput = e => show(+e.target.value, true);
document.addEventListener('click', e => { const g = e.target.closest('[data-go]'), l = e.target.closest('[data-l]'), m = e.target.closest('[data-m]'); if (g) go(+g.dataset.go); if (l) lang(l.dataset.l); if (m) { document.documentElement.dataset.mode = m.dataset.m; document.querySelectorAll('[data-m]').forEach(b => b.classList.toggle('is-active', b === m)); } });
document.addEventListener('keydown', e => { if (e.target.matches?.('select')) return; if (e.key === ' ' && e.target.matches?.('button')) return; if (e.key === ' ') { e.preventDefault(); play(!playing); } if (e.key === 'ArrowRight') { e.preventDefault(); step(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); } });
addEventListener('resize', () => film[K].dur ? show(now, true) : go(K));
document.querySelector('[data-m=dark]').classList.add('is-active');
lang(L); play(false);
window.REPLAY = { film, TOTAL, show, caption };
