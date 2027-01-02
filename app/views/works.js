// Great Works (#/works; admin request, 2 Jan 2027): what humans built, and how we know. One story so far, the Great Pyramid, as
// one long scroll that builds it layer by layer (app/pyramid.js). Words, layer heights, dates and sources are in
// content/works/great-pyramid.json; every step says how sure we are. Rules: status/great-works.md.
import { esc, icon, ensureCss, emptyState, paperBox } from '../ui.js';
import { pyramid } from '../pyramid.js';

export async function works() {
  const [d] = await Promise.all([fetch('content/works/great-pyramid.json').then((r) => (r.ok ? r.json() : null)).catch(() => null), ensureCss('styles/works.css')]);
  if (!d) return { title: 'Great Works', tab: 'home', back: '#/home', html: emptyState({ icon: 'wifiOff', title: 'This story needs the internet the first time' }) };
  const step = (s, i) => { const h = i ? 'h2' : 'h1'; return `<article class="wk__c${s.scene && !['white', 'today'].includes(s.scene) ? ' wk__c--up' : ''}"><${h}>${esc(s.title)}</${h}>${s.text ? `<p>${esc(s.text)}</p>` : ''}${s.good ? `<p><b>For:</b> ${esc(s.good)}</p><p><b>Against:</b> ${esc(s.bad)}</p>` : ''}${s.sure ? `<span class="wk__sure${s.kind ? ` is-${s.kind}` : ''}">${esc(s.sure)}</span>` : '<button class="wk__jump" type="button" data-jump="how">Go straight to the ramps</button>'}</article>`; };
  return {
    title: 'Great Works', tab: 'home', fullscreen: true,
    html: `<div class="wk" data-wk tabindex="-1">
      <a class="wk__x" href="#/home" aria-label="Close, back to Home">${icon('x')}</a>
      <div class="wk__track" data-track><div class="wk__stage"><canvas data-cv role="img" aria-label="The Great Pyramid, built layer by layer as you scroll"></canvas>
        <div class="wk__read" aria-hidden="true">${[['layer', 'layer'], ['high', 'high'], ['stone', 'of the stone'], ['year', 'year, if steady']].map(([k, w]) => `<div><b data-n="${k}"></b>${w}</div>`).join('')}</div>
        <div class="wk__cards">${d.steps.map(step).join('')}</div></div></div>
      <section class="wk__after"><div>
        ${paperBox(d.paper.task)}<details><summary>Check your working</summary><p>${esc(d.paper.answer)}</p></details>
        <h2>The dates</h2><ol class="wk__dates">${d.timeline.map(([when, what, how]) => `<li><b>${esc(when)}</b><span>${esc(what)}</span><small>${esc(how)}</small></li>`).join('')}</ol>
        <h2>How sure are we?</h2><dl>${d.sure.map(([a, b]) => `<dt>${esc(a)}</dt><dd>${esc(b)}</dd>`).join('')}</dl>
        <h2>Sources</h2><ul>${d.sources.map(([u, n]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(n)}</a></li>`).join('')}</ul>
        <p><a class="btn btn--secondary" href="#/home">Back to Home</a></p></div></section></div>`,
    mount(el) {
      const box = el.querySelector('[data-wk]'), track = box.querySelector('[data-track]'), cv = box.querySelector('[data-cv]'), cards = [...box.querySelectorAll('.wk__c')], n = Object.fromEntries([...box.querySelectorAll('[data-n]')].map((x) => [x.dataset.n, x]));
      const pic = pyramid(cv, d), len = d.steps.map((s, i) => (i ? 1 + Math.min(1, Math.abs(s.to - s.from) / 40) : 0.7)), sum = len.reduce((a, b) => a + b);
      track.style.height = `${(sum * 0.9 + 1) * 100}vh`;
      let raf = 0;
      const paint = () => {
        raf = 0; let u = Math.min(1, Math.max(0, box.scrollTop / (track.offsetHeight - box.clientHeight))) * sum, k = 0;
        while (k < len.length - 1 && u > len[k]) { u -= len[k]; k++; }
        const t = Math.min(1, u / len[k]), now = pic.draw(k, t); for (const [key, v] of Object.entries(now)) n[key].textContent = v;
        cards.forEach((c, j) => { const o = j === k ? Math.min(j ? Math.min(1, t / 0.1) : 1, j === cards.length - 1 ? 1 : Math.min(1, (1 - t) / 0.08)) : 0; c.style.opacity = o; c.style.visibility = o ? 'visible' : 'hidden'; });
      };
      const ask = () => { raf ||= requestAnimationFrame(paint); };
      const ro = new ResizeObserver(() => { pic.size(); ask(); }); ro.observe(cv);
      box.addEventListener('scroll', ask, { passive: true });
      box.querySelector('[data-jump]').addEventListener('click', (e) => { const k = d.steps.findIndex((s) => s.id === e.target.dataset.jump); box.scrollTop = (len.slice(0, k).reduce((a, b) => a + b, 0) + 0.2) / sum * (track.offsetHeight - box.clientHeight); });
      box.focus({ preventScroll: true }); // arrow keys and Page Down scroll at once
      return () => { ro.disconnect(); cancelAnimationFrame(raf); };
    },
  };
}
