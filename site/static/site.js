// Mode (kept in localStorage), the phone menu, chart tooltips and the videos' landscape/portrait choice.
(() => {
  const root = document.documentElement, set = m => { root.dataset.mode = m; try { localStorage.setItem('mode', m); } catch {}
    document.querySelectorAll('[data-mode-set]').forEach(b => b.setAttribute('aria-pressed', b.dataset.modeSet === m)); };
  let m = 'dark'; try { m = localStorage.getItem('mode') || m; } catch {} set(m);
  document.querySelectorAll('[data-mode-set]').forEach(b => b.onclick = () => set(b.dataset.modeSet));
  const menu = document.getElementById('menu'); if (menu) menu.onclick = () => menu.setAttribute('aria-expanded', document.body.classList.toggle('nav-open'));
  const tip = document.getElementById('tip');
  document.addEventListener('mousemove', e => { const t = e.target.closest && e.target.closest('[data-tip]');
    if (!t) { tip.style.display = 'none'; return; } tip.textContent = t.dataset.tip; tip.style.display = 'block';
    tip.style.left = Math.min(e.clientX + 12, innerWidth - 270) + 'px'; tip.style.top = e.clientY + 14 + 'px'; });
  document.querySelectorAll('.example').forEach(ex => { const v = ex.querySelector('video'); if (!v) return;
    ex.querySelectorAll('[data-format]').forEach(b => b.onclick = () => { const tall = b.dataset.format === 'tall';
      v.pause(); v.src = tall ? v.dataset.tall : v.dataset.wide; v.poster = tall ? v.dataset.tallPoster : v.dataset.widePoster; v.classList.toggle('is-tall', tall);
      ex.querySelectorAll('[data-format]').forEach(x => x.setAttribute('aria-pressed', x === b)); }); });
  document.querySelectorAll('.stepper').forEach(st => { let n = 0, timer = null; const show = k => { n = k; st.dataset.active = k;
      st.querySelectorAll('[data-step-set]').forEach(b => b.setAttribute('aria-pressed', +b.dataset.stepSet === k));
      st.querySelectorAll('[data-step-text]').forEach(p => p.hidden = +p.dataset.stepText !== k); };
    st.querySelectorAll('[data-step-set]').forEach(b => b.onclick = () => { clearInterval(timer); timer = null; show(+b.dataset.stepSet); });
    // the play button walks through the steps; it shows pause while it plays and starts again from 1 at the end
    const play = st.querySelector('[data-step-play]'), de = document.documentElement.lang === 'de';
    const label = on => { play.textContent = on ? '❚❚' : '▶'; play.title = on ? (de ? 'Anhalten' : 'Pause') : (de ? 'Schritte abspielen' : 'Play the steps');
      play.setAttribute('aria-label', play.title); play.setAttribute('aria-pressed', on); };
    const stop = () => { clearInterval(timer); timer = null; label(false); };
    label(false);
    st.querySelectorAll('[data-step-set]').forEach(b => b.addEventListener('click', stop));
    play.onclick = () => { if (timer) return stop();
      show(n === 4 ? 0 : n + 1); label(true); timer = setInterval(() => { if (n === 4) stop(); else show(n + 1); }, 3000); }; });
})();

// the menu keeps its scroll position from page to page; the current entry stays in view
(function () {
  var side = document.getElementById('side');
  if (!side) return;
  var groups = side.querySelectorAll('details.grp');
  try {  // the groups stay as the reader left them; the one of this page is open anyway
    var open = JSON.parse(sessionStorage.getItem('sideOpen') || 'null');
    if (open) groups.forEach(function (d, i) { if (open[i]) d.open = true; });
  } catch (e) {}
  groups.forEach(function (d) { d.addEventListener('toggle', function () {
    try { sessionStorage.setItem('sideOpen', JSON.stringify([].map.call(groups, function (g) { return g.open; }))); } catch (e) {}
  }); });
  try {
    var y = sessionStorage.getItem('sideY');
    if (y !== null) side.scrollTop = +y;
  } catch (e) {}
  var cur = side.querySelector('a[aria-current=page]');
  if (cur) {
    var r = cur.getBoundingClientRect(), s = side.getBoundingClientRect();
    if (r.top < s.top || r.bottom > s.bottom) cur.scrollIntoView({ block: 'center' });
  }
  var keep = function () { try { sessionStorage.setItem('sideY', side.scrollTop); } catch (e) {} };
  side.addEventListener('click', keep);
  window.addEventListener('pagehide', keep);
})();
