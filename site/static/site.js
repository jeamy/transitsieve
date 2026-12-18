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
    const play = st.querySelector('[data-step-play]'); play.onclick = () => { if (timer) { clearInterval(timer); timer = null; return; }
      show(0); timer = setInterval(() => { if (n === 4) { clearInterval(timer); timer = null; } else show(n + 1); }, 3500); }; });
})();
