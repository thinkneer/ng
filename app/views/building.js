// #/hvac (= #/hvac/building[/<part>]): the HVAC building cut open (admin decision, 22 Dec 2026). HVAC is not a road but a
// system: tap or pinch a place and it opens as its own drawing, then its parts, then theirs, with no fixed bottom.
//   - content/class-hvac/building/<id>.json (+ <id>.svg, or a drawing of a book page) = one drawn part; everything it lists in
//     `parts` can be opened too. A part without a file of its own shows its place in the drawing above it and can be asked for;
//     the run that builds the request adds its file, and the map grows by that alone (rules: status/class-hvac/building.md).
//   - data/hvac-building.json (built) = every part's name, line and place, the walk order, and the book sections with their
//     "In one breath" lines. The books themselves stay as they are, on #/hvac/books.
//   - A part is inked in colour once the reader ticks its paper task (progress.building[id] = date). No percentages.
import { html, raw, icon, esc, largeTitle, listItem, paperBox, emptyState, ensureCss, haptic, toast } from '../ui.js';
import { data, routeFor } from '../data.js';
import { store } from '../store.js';
import { resolveRef, viewBox } from '../blocks/parse.js';
import { askedParts, canRequest, partRequest, request, upgradeBox } from '../requests.js';

const DIR = 'content/class-hvac/building/';
const BOOKS = { 'hvac-mastery': ['Mastery', '1F6FB2'], 'rac-iitkgp': ['IIT KGP', '8E2B1E'], 'hvac-history': ['History', '8A5A2B'], 'ahu-book': ['AHU', '1F6FB2'], 'chiller-book': ['Chillers', '0E7C66'], 'ashrae-companion': ['ASHRAE notes', '1F5F99'] };
const link = (id) => `#/hvac/building${id === 'building' ? '' : `/${id}`}`;
const getJSON = (p) => fetch(p, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${p}`); return r.json(); });
const getText = (p) => fetch(p, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${p}`); return r.text(); });

let last = null; // the part open before this one: going back out zooms the other way

/** From the building down to this part. */
function trailOf(map, id) { const out = []; for (let k = id; k && map.parts[k] && !out.includes(k); k = map.parts[k].in) out.unshift(k); return out; }
/** The drawing of a drawn part: its own file, or a figure of a book page. */
async function drawing(node) {
  const { cleanSvg } = await import('../markdown.js');
  if (!node.figure) return cleanSvg((await getText(`${DIR}${node.id}.svg`)).replace('<svg ', '<svg class="hb-svg" '));
  const src = await getText(`content/class-hvac/general/${node.figure.at}/notes.md`);
  return cleanSvg(resolveRef(node.figure.id, src));
}
const learnt = () => store.progress().building || {};

export async function building(route) {
  const id = route.part;
  const [map] = await Promise.all([getJSON('data/hvac-building.json'), ensureCss('styles/building.css')]);
  const me = map.parts[id];
  if (!me) return { title: 'Not found', back: '#/hvac', html: emptyState({ icon: 'alert', title: 'No such part', action: '<a class="btn btn--secondary" href="#/hvac">Back to the building</a>' }) };
  const parent = me.in || null;
  const node = me.own ? await getJSON(`${DIR}${id}.json`) : null;
  const above = !node ? await getJSON(`${DIR}${parent}.json`) : null;
  const svg = await drawing(node || above);
  const done = learnt();
  const trail = trailOf(map, id);
  const root = id === 'building';
  const inside = trailOf(map, last || '').includes(id) && last !== id;
  last = id;
  const nextId = map.order.find((k) => !done[k] && k !== id) || null;
  const onWay = nextId ? trailOf(map, nextId) : [];
  const anyInside = (k) => Object.keys(done).some((d) => d !== k && trailOf(map, d).includes(k));
  const state = (k) => [done[k] ? 'is-done' : anyInside(k) ? 'is-part' : '', map.parts[k].own ? 'is-own' : '', map.parts[k].later ? 'is-later' : '', !map.parts[k].own && !map.parts[k].r && !node?.figure ? 'is-new' : '', onWay.includes(k) && k !== id ? 'is-next' : ''].filter(Boolean).join(' ');
  const parts = node ? node.parts : [];

  const art = node?.figure
    ? (() => {
      const vb = viewBox(svg) || [0, 0, 100, 100];
      return `<div class="hb__book">${svg}</div>${parts.map((p, i) => (p.at ? `<a class="hb__pin ${state(p.id)}" href="${link(p.id)}" data-go="${p.id}" style="left:${((p.at[0] - vb[0]) / vb[2] * 100).toFixed(2)}%;top:${((p.at[1] - vb[1]) / vb[3] * 100).toFixed(2)}%" aria-label="${esc(p.title)}">${i + 1}</a>` : '')).join('')}`;
    })()
    : node ? svg : `<div class="hb__peek">${svg}</div>`;

  const row = (p, i) => {
    const x = map.parts[p.id];
    const n = x.own || x.r || node.figure || x.later ? '' : 'To request';
    return String(listItem({ href: link(p.id), title: p.title, sub: esc(p.line), leading: done[p.id] ? icon('check') : String(i + 1), leadingStyle: '--unit:#0E7C86', trailing: `<span class="t-footnote t-3" data-asked="${p.id}">${n}</span>`, attrs: `data-row="${p.id}"` })).replace('class="list__leading"', `class="list__leading ${done[p.id] ? 'is-done' : x.own ? '' : 'is-new'}"`);
  };
  // what is being studied now, the rest, and what is set aside for later (the numbers stay those of the drawing's pins)
  const rows = parts.map((p, i) => ({ p, html: row(p, i) })), pick = (f) => rows.filter(({ p }) => f(p)).map((r) => r.html);
  const focused = parts.some((p) => p.focus);
  const groups = [['Focus now', pick((p) => p.focus)], [focused ? 'The rest of the building' : 'Parts inside', pick((p) => !p.focus && !p.later)], ['Later: water-cooled', pick((p) => p.later)]];
  const readRow = (ref, tab = 'read') => {
    const s = map.sections[ref]; if (!s) return '';
    const [book, ch] = ref.split('#')[0].split('/');
    const href = routeFor('hvac', 'general', book, ch, tab) + (tab === 'read' && s.j ? `/${s.j}` : '');
    const where = `${BOOKS[book]?.[0] || book} · Ch ${s.n}`;
    return String(listItem({ href, title: tab === 'practice' ? s.t : s.h || s.t, sub: `<span class="t-3">${esc(where)}</span>${tab === 'read' && s.b ? `<span class="hb__breath" data-md="${esc(s.b.charAt(0).toUpperCase() + s.b.slice(1))}"></span>` : ''}`, leading: icon(tab === 'practice' ? 'practice' : 'book'), leadingStyle: `--unit:#${BOOKS[book]?.[1] || '0E7C86'}` }));
  };
  // a part that is not drawn yet leans on the sections named for it, else on those of the part it sits in
  const own = node ? node.read || [] : me.r || [];
  const borrowed = !node && !own.length ? above.read || [] : [];
  const list = (title, rows, note = '') => (rows.length ? `<div class="section-head mt-6"><h2>${title}</h2></div>${note ? `<p class="t-footnote t-2 mb-2">${note}</p>` : ''}<div class="list">${rows.join('')}</div>` : '');
  const links = [...(node?.links || []), ...(me.by || []).filter((k) => !node?.links?.some((l) => l.to === k) && k !== parent).map((k) => ({ to: k, why: map.parts[k].l }))];
  const paper = node?.paper || `Draw the ${/^[A-Z]{2}/.test(me.t) ? me.t : me.t.charAt(0).toLowerCase() + me.t.slice(1)} from memory. Under it, write in three lines what it does, what it connects to and what goes wrong.`;
  const next = nextId ? map.parts[nextId] : null;

  const nextBox = next ? `<a class="hb__next pressable" href="${link(nextId)}" data-next${root || done[id] ? '' : ' hidden'}>${icon('route', { size: 22 })}<span class="grow"><b>${Object.keys(done).length ? 'Next' : 'Start here'}: ${esc(next.t)}</b><span class="t-footnote t-2">${esc(next.l)}</span></span>${icon('chevronRight', { class: 'chev', size: 18 })}</a>` : '';

  return {
    title: me.t, largeTitle: true, tab: 'subjects', back: root ? '#/career' : link(parent), backLabel: root ? 'Career' : map.parts[parent].t, unitColour: '0E7C86',
    html: html`<div class="hb${inside ? ' from-inside' : ''}" style="--unit:#0E7C86">
      ${root ? '' : raw(`<nav class="hb__trail" aria-label="Where you are">${trail.slice(0, -1).map((k) => `<a href="${link(k)}">${esc(map.parts[k].t)}</a><span aria-hidden="true">›</span>`).join('')}</nav>`)}
      ${largeTitle(root ? 'HVAC' : me.t, root ? { eyebrow: 'The building, cut open' } : {})}
      <p class="t-2">${me.l}</p>
      <div class="hb__art" role="group" aria-label="${esc(node ? `${me.t}: tap a part to open it` : `Where ${me.t} sits`)}"><div class="hb__zoom">${raw(art)}</div>${node ? '' : raw(`<p class="hb__peeknote">Its place in: ${esc(map.parts[parent].t)}. Not drawn on its own yet.</p>`)}</div>
      ${next && root ? raw(nextBox) : ''}
      ${node ? '' : raw('<div class="hb__ask" data-ask></div>')}
      ${node?.layers?.length ? raw(`<div class="section-head mt-6"><h2>Layer by layer</h2></div>${node.layers.map((l) => `<section class="hb__layer"><h3>${esc(l.title)}</h3><div data-md="${esc(l.text)}"></div>${canRequest() ? `<button class="btn btn--plain btn--sm hb__deeper" type="button" data-deeper="${esc(l.title)}">Go deeper on this</button>` : ''}</section>`).join('')}`) : ''}
      ${raw(groups.map(([h, l]) => (l.length ? `<div class="section-head mt-6"><h2>${h}</h2></div><div class="list">${l.join('')}</div>` : '')).join(''))}
      ${raw(list('Read about it', own.map((r) => readRow(r))))}
      ${raw(list('Read around it', borrowed.map((r) => readRow(r)), `These sections cover ${esc(map.parts[parent]?.t || '')}, the part it sits in.`))}
      ${raw(list('On site', (node?.site || []).map((r) => readRow(r))))}
      ${raw(list('Problems to solve on paper', (node?.problems || []).map((r) => readRow(r, 'practice'))))}
      ${raw(links.length ? `<div class="section-head mt-6"><h2>Connected to</h2></div><div class="list">${links.map((l) => String(listItem({ href: link(l.to), title: map.parts[l.to].t, sub: esc(l.why), leading: icon('route'), leadingStyle: '--unit:#0E7C86' }))).join('')}</div>` : '')}
      ${raw(`<div class="mt-6">${paperBox(paper)}</div><button class="btn btn--secondary btn--block hb__tick" type="button" data-tick aria-pressed="${!!done[id]}"></button>${root ? '' : nextBox}`)}
      ${node ? raw('<div class="hb__ask" data-ask></div>') : ''}
      ${root ? raw(`<div class="list mt-6">${String(listItem({ href: '#/hvac/books', title: 'See as books', sub: 'The six books on their shelf, as before', leading: icon('book') }))}${String(listItem({ href: '#/glossary', title: 'HVAC glossary', sub: 'Every term, in one place', leading: icon('note') }))}</div>
        <p class="t-footnote t-3 mt-4">A part fills with colour once you have drawn and explained it on paper. The gold frame shows where to go next. Our own drawings, not to scale.</p>`) : ''}
    </div>`,
    mount(el) {
      const box = el.querySelector('.hb'), artEl = box.querySelector('.hb__art'), zoom = box.querySelector('.hb__zoom');
      const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
      let gone = false;
      /** Zoom into the tapped part, then open it. */
      const dive = (pid, at) => {
        if (gone) return; gone = true; haptic();
        const go = () => { location.hash = link(pid); };
        if (still || !at) { go(); return; }
        const a = zoom.getBoundingClientRect(), b = at.getBoundingClientRect();
        const s = Math.min(4, Math.max(1.6, 0.8 * Math.min(a.width / Math.max(b.width, 40), a.height / Math.max(b.height, 40))));
        const dx = a.left + a.width / 2 - (b.left + b.width / 2), dy = a.top + a.height / 2 - (b.top + b.height / 2);
        zoom.classList.add('is-diving');
        zoom.style.transform = `translate(${dx * s}px, ${dy * s}px) scale(${s})`; zoom.style.opacity = '0';
        setTimeout(go, 340);
      };
      for (const g of node && !node.figure ? zoom.querySelectorAll('[data-part]') : []) {
        const pid = g.dataset.part, x = map.parts[pid];
        g.setAttribute('class', state(pid)); g.setAttribute('role', 'link'); g.setAttribute('tabindex', '0'); g.setAttribute('aria-label', x.t);
      }
      const spot = (pid) => zoom.querySelector(`[data-part="${pid}"] .hit, [data-go="${pid}"]`);
      artEl.addEventListener('click', (e) => {
        const t = e.target.closest('[data-part], [data-go], [data-label]'); if (!t || !node || e.metaKey || e.ctrlKey) return;
        e.preventDefault(); const pid = t.dataset.part || t.dataset.go || t.dataset.label; dive(pid, spot(pid));
      });
      artEl.addEventListener('keydown', (e) => { const g = e.target.closest?.('[data-part]'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); dive(g.dataset.part, spot(g.dataset.part)); } });
      // two fingers: spread them over a part to go in, close them to come back out
      let pinch = null;
      const span = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
      artEl.addEventListener('touchstart', (e) => { if (e.touches.length === 2) pinch = { d: span(e.touches), x: (e.touches[0].clientX + e.touches[1].clientX) / 2, y: (e.touches[0].clientY + e.touches[1].clientY) / 2, s: 1 }; }, { passive: true });
      artEl.addEventListener('touchmove', (e) => {
        if (!pinch || e.touches.length !== 2 || gone) return;
        e.preventDefault(); pinch.s = span(e.touches) / pinch.d;
        const r = artEl.getBoundingClientRect();
        zoom.style.animation = 'none'; zoom.style.transformOrigin = `${pinch.x - r.left}px ${pinch.y - r.top}px`; zoom.style.transform = `scale(${Math.min(3, Math.max(0.6, pinch.s))})`;
      }, { passive: false });
      artEl.addEventListener('touchend', () => {
        if (!pinch || gone) return;
        const { s, x, y } = pinch; pinch = null;
        zoom.style.transform = ''; zoom.style.transformOrigin = '';
        if (s < 0.75 && !root) { gone = true; location.hash = link(parent); return; }
        if (s < 1.35 || !node) return;
        const near = [...zoom.querySelectorAll('.hit, [data-go]')].map((h) => { const b = h.getBoundingClientRect(); return { h, d: Math.hypot(Math.max(b.left - x, 0, x - b.right), Math.max(b.top - y, 0, y - b.bottom)) }; }).sort((a, b) => a.d - b.d)[0];
        if (near) dive(near.h.dataset.go || near.h.closest('[data-part]').dataset.part, near.h);
      });
      // a part not drawn yet: show the drawing above it, closed in on its place
      if (!node) {
        const s = zoom.querySelector('svg'), vb = viewBox(s.outerHTML), p = above.parts.find((q) => q.id === id);
        const hit = s.querySelector(`[data-part="${id}"] .hit`);
        const b = hit ? hit.getBBox() : p.at ? { x: p.at[0] - 45, y: p.at[1] - 30, width: 90, height: 60 } : null;
        if (b && vb) {
          const w = Math.min(vb[2], Math.max(b.width * 1.5, 120)), h = Math.min(vb[3], Math.max(b.height * 1.3, w * 0.55));
          s.setAttribute('viewBox', `${b.x + b.width / 2 - w / 2} ${b.y + b.height / 2 - h / 2} ${w} ${h}`); s.style.maxHeight = '18rem';
        }
      }
      // short lines from the books and our layers carry bold and formulas
      import('../blocks/kit.js').then(async (k) => { for (const m of el.querySelectorAll('[data-md]')) { const t = m.dataset.md; m.innerHTML = m.tagName === 'SPAN' ? await k.mdInline(t) : await k.md(t); } });
      const tick = el.querySelector('[data-tick]');
      const label = () => { const on = !!learnt()[id]; tick.setAttribute('aria-pressed', String(on)); tick.innerHTML = on ? `${icon('check')} Done on paper · inked in` : 'I drew and explained it on paper'; const nx = el.querySelector('[data-next]'); if (nx && !root) nx.hidden = !on; };
      label();
      tick.addEventListener('click', () => {
        store.saveProgress((p) => { p.building = { ...(p.building || {}) }; if (p.building[id]) delete p.building[id]; else p.building[id] = new Date().toISOString().slice(0, 10); return p; });
        label(); haptic('success'); toast(learnt()[id] ? `${me.t} is inked in` : `${me.t} is back to pencil`);
      });
      box.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-deeper]'); if (!b) return;
        b.disabled = true;
        try { await request({ kind: 'upgrade', cls: 'hvac', ref: `building/${id}`, title: `HVAC building · ${me.t}`, note: `Go deeper: ${b.dataset.deeper}` }); toast('Requested. The next run adds the layer.'); b.textContent = 'Asked for'; } catch (err) { toast(err.message); b.disabled = false; }
      });
      const ask = el.querySelector('[data-ask]');
      if (!node) partRequest(ask, { id, title: me.t, path: trail.slice(1).map((k) => map.parts[k].t).join(' › ') });
      else upgradeBox(ask, { cls: { id: 'hvac' }, ref: `building/${id}`, label: root ? 'the building' : me.t, title: `HVAC building · ${me.t}`, head: 'Ask for more here', hint: 'e.g. a part that is missing here, another layer on how it is made, how to choose one for a coastal job' });
      askedParts().then((s) => { for (const k of s) { const b = el.querySelector(`[data-asked="${CSS.escape(k)}"]`); if (b) b.textContent = 'Asked for'; } });
    },
  };
}
