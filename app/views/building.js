// The drawn maps (app/maps.js): #/hvac[/building/<part>] = the HVAC building cut open (admin decision, 22 Dec 2026), and
// #/economics[/map/<part>] = one economy on a page (Niyaz, 22 Dec 2026: "like map, macro micro shares … a wholesome view").
// #/hvac/chiller[/<step>] = the air-cooled chiller path, one machine in six levels (Niyaz, 26 Dec 2026: "zero to hero").
// #/management/chain[/<part>] = Porter's value chain (Niyaz, 22 Dec 2026: "only one topic but must make me master"), and
// #/management/lessons[/<book>] = one working day, seventeen business books (Niyaz, 23 Dec 2026: "not just theory").
// A system, not a road: tap or pinch a place and it opens as its own drawing, then its parts, with no fixed bottom.
//   - <map dir>/<id>.json (+ <id>.svg, or a drawing of a book page) = one drawn part; everything it lists in
//     `parts` can be opened too. A part without a file of its own shows its place in the drawing above it and can be asked for;
//     the run that builds the request adds its file, and the map grows by that alone (rules: status/class-hvac/building.md,
//     status/class-economics/map.md).
//   - the map's index in data/ (built) = every part's name, line and place, the walk order, and the book sections with their
//     "In one breath" lines. The books themselves stay as they are, on …/books.
//   - `ripples` on a page: "What happens if…", one change followed from place to place, step by step (ripple() below).
//   - `solve` on a page: problems of its own for paper, each check behind a tap.
//   - A part is inked in colour once the reader ticks its paper task (progress.building / progress.economy [id] = date). No percentages.
import { html, raw, icon, esc, largeTitle, listItem, paperBox, emptyState, ensureCss, haptic, toast } from '../ui.js';
import { data, routeFor } from '../data.js';
import { store } from '../store.js';
import { resolveRef, viewBox } from '../blocks/parse.js';
import { MAPS, partHref } from '../maps.js';
import { askedParts, canRequest, partRequest, request, upgradeBox } from '../requests.js';

const getJSON = (p) => fetch(p, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${p}`); return r.json(); });
const getText = (p) => fetch(p, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${p}`); return r.text(); });

let last = null; // the part open before this one: going back out zooms the other way

/** From the building down to this part. */
function trailOf(map, id) { const out = []; for (let k = id; k && map.parts[k] && !out.includes(k); k = map.parts[k].in) out.unshift(k); return out; }
/** The drawing of a drawn part: its own file, or a figure of a book page. */
async function drawing(M, node) {
  const { cleanSvg } = await import('../markdown.js');
  if (!node.figure) return cleanSvg((await getText(`${M.dir}${node.id}.svg`)).replace('<svg ', '<svg class="hb-svg" '));
  const src = await getText(`${M.content}${node.figure.at}/notes.md`);
  return cleanSvg(resolveRef(node.figure.id, src));
}

export async function building(route) {
  const M = MAPS[route.map || route.classId], id = route.part || M.root, U = M.colour;
  const link = (k) => partHref(M, k), learnt = () => store.progress()[M.progress] || {};
  const [map] = await Promise.all([getJSON(M.index), ensureCss('styles/building.css')]);
  const me = map.parts[id];
  if (!me) return { title: 'Not found', back: M.home, html: emptyState({ icon: 'alert', title: 'No such part', action: `<a class="btn btn--secondary" href="${M.home}">Back to ${M.it}</a>` }) };
  const parent = me.in || null;
  const node = me.own ? await getJSON(`${M.dir}${id}.json`) : null;
  const above = !node ? await getJSON(`${M.dir}${parent}.json`) : null;
  const svg = await drawing(M, node || above);
  const done = learnt();
  const trail = trailOf(map, id);
  const root = id === M.root;
  const inside = trailOf(map, last || '').includes(id) && last !== id;
  last = id;
  const nextId = map.order.find((k) => !done[k] && k !== id) || null;
  const onWay = nextId ? trailOf(map, nextId) : [];
  const anyInside = (k) => Object.keys(done).some((d) => d !== k && trailOf(map, d).includes(k));
  const state = (k) => [done[k] ? 'is-done' : anyInside(k) ? 'is-part' : '', map.parts[k].own ? 'is-own' : '', map.parts[k].later ? 'is-later' : '', M.pencil && !map.parts[k].own && !map.parts[k].r && !node?.figure ? 'is-new' : '', onWay.includes(k) && k !== id ? 'is-next' : ''].filter(Boolean).join(' ');
  const parts = node?.parts || [];

  const art = node?.figure
    ? (() => {
      const vb = viewBox(svg) || [0, 0, 100, 100];
      return `<div class="hb__book">${svg}</div>${parts.map((p, i) => (p.at ? `<a class="hb__pin ${state(p.id)}" href="${link(p.id)}" data-go="${p.id}" style="left:${((p.at[0] - vb[0]) / vb[2] * 100).toFixed(2)}%;top:${((p.at[1] - vb[1]) / vb[3] * 100).toFixed(2)}%" aria-label="${esc(p.title)}">${i + 1}</a>` : '')).join('')}`;
    })()
    : node ? svg : `<div class="hb__peek">${svg}</div>`;

  const row = (p, i) => {
    const x = map.parts[p.id];
    const n = x.own || x.r || node.figure || x.later || !canRequest() ? '' : 'To request';
    return String(listItem({ href: link(p.id), title: p.title, sub: esc(p.line), leading: done[p.id] ? icon('check') : String(i + 1), leadingStyle: `--unit:#${U}`, trailing: `<span class="t-footnote t-3" data-asked="${p.id}">${n}</span>`, attrs: `data-row="${p.id}"` })).replace('class="list__leading"', `class="list__leading ${done[p.id] ? 'is-done' : x.own ? '' : 'is-new'}"`);
  };
  // what is being studied now, the rest, and what is set aside for later (the numbers stay those of the drawing's pins)
  const rows = parts.map((p, i) => ({ p, html: row(p, i) })), pick = (f) => rows.filter(({ p }) => f(p)).map((r) => r.html);
  const focused = parts.some((p) => p.focus);
  const named = [...new Set(parts.map((p) => p.group).filter(Boolean))]; // places under their own headings (micro, macro…)
  const groups = named.length ? named.map((g) => [g, pick((p) => p.group === g)]) : [['Focus now', pick((p) => p.focus)], [focused ? M.rest : 'Parts inside', pick((p) => !p.focus && !p.later)], [M.later, pick((p) => p.later)]];
  const readRow = (ref, tab = 'read') => {
    const s = map.sections[ref]; if (!s) return '';
    const [book, ch] = ref.split('#')[0].split('/');
    const href = routeFor(M.cls, 'general', book, ch, tab) + (tab === 'read' && s.j ? `/${s.j}` : '');
    const where = `${M.books[book]?.[0] || book} · Ch ${s.n}`;
    return String(listItem({ href, title: tab === 'practice' ? s.t : s.h || s.t, sub: `<span class="t-3">${esc(where)}</span>${tab === 'read' && s.b ? `<span class="hb__breath" data-md="${esc(s.b.charAt(0).toUpperCase() + s.b.slice(1))}"></span>` : ''}`, leading: icon(tab === 'practice' ? 'practice' : 'book'), leadingStyle: `--unit:#${M.books[book]?.[1] || U}` }));
  };
  // a part that is not drawn yet leans on the sections named for it, else on those of the part it sits in
  const own = node ? node.read || [] : me.r || [];
  const borrowed = !node && !own.length ? above.read || [] : [];
  const list = (title, rows, note = '') => (rows.length ? `<div class="section-head mt-6"><h2>${title}</h2></div>${note ? `<p class="t-footnote t-2 mb-2">${note}</p>` : ''}<div class="list">${rows.join('')}</div>` : '');
  const links = [...(node?.links || []), ...(me.by || []).filter((k) => !node?.links?.some((l) => l.to === k) && k !== parent).map((k) => ({ to: k, why: map.parts[k].l }))];
  const paper = node?.paper || M.paper || `Draw the ${/^[A-Z]{2}/.test(me.t) ? me.t : me.t.charAt(0).toLowerCase() + me.t.slice(1)} from memory. Under it, write in three lines what it does, what it connects to and what goes wrong.`;
  const next = nextId ? map.parts[nextId] : null;

  const nextBox = next ? `<a class="hb__next pressable" href="${link(nextId)}" data-next${root || done[id] ? '' : ' hidden'}>${icon('route', { size: 22 })}<span class="grow"><b>${Object.keys(done).length ? 'Next' : 'Start here'}: ${esc(next.t)}</b><span class="t-footnote t-2">${esc(next.l)}</span></span>${icon('chevronRight', { class: 'chev', size: 18 })}</a>` : '';

  return {
    title: me.t, largeTitle: true, tab: 'subjects', back: root ? M.up?.[0] || '#/career' : link(parent), backLabel: root ? M.up?.[1] || 'Career' : map.parts[parent].t, unitColour: U,
    html: html`<div class="hb${inside ? ' from-inside' : ''}" style="--unit:#${U}">
      ${root ? '' : raw(`<nav class="hb__trail" aria-label="Where you are">${trail.slice(0, -1).map((k) => `<a href="${link(k)}">${esc(map.parts[k].t)}</a><span aria-hidden="true">›</span>`).join('')}</nav>`)}
      ${largeTitle(root ? M.title : me.t, root ? { eyebrow: M.eyebrow } : {})}
      <p class="t-2">${me.l}</p>
      <div class="hb__art" role="group" aria-label="${esc(node ? `${me.t}${parts.length ? ': tap a part to open it' : ''}` : `Where ${me.t} sits`)}"><div class="hb__zoom">${raw(art)}</div>${node ? '' : raw(`<p class="hb__peeknote">Its place in: ${esc(map.parts[parent].t)}. Not drawn on its own yet.</p>`)}</div>
      ${next && root ? raw(nextBox) : ''}
      ${M.door?.on.includes(id) ? raw(`<a class="hb__next hb__door pressable" href="${MAPS[M.door.to].base}">${icon('layers', { size: 22 })}<span class="grow"><b>${esc(M.door.title)}</b><span class="t-footnote t-2">${esc(M.door.line)}</span></span>${icon('chevronRight', { class: 'chev', size: 18 })}</a>`) : ''}
      ${node?.ripples ? raw(rippleHtml(node.ripples, M)) : ''}
      ${me.w && !node ? raw('<div class="hb__layer mt-4" data-word hidden></div>') : ''}
      ${node ? '' : raw('<div class="hb__ask" data-ask></div>')}
      ${node?.layers?.length ? raw(`<div class="section-head mt-6"><h2>${(root && M.rootHead) || M.layersHead || 'Layer by layer'}</h2></div>${node.layers.map((l) => `<section class="hb__layer"><h3>${esc(l.title)}</h3><div data-md="${esc(l.text)}"></div>${canRequest() ? `<button class="btn btn--plain btn--sm hb__deeper" type="button" data-deeper="${esc(l.title)}">Go deeper on this</button>` : ''}</section>`).join('')}`) : ''}
      ${node?.solve ? raw(`<div class="section-head mt-6"><h2>${M.solveHead || 'Solve on paper'}</h2></div>${M.solveNote ? `<p class="t-footnote t-2 mb-2">${M.solveNote}</p>` : ''}${node.solve.map((s) => `<section class="hb__layer hb__solve"><h3>${esc(s.title)}</h3><div data-md="${esc(s.q)}"></div><details><summary>Check your working</summary><div data-md="${esc(s.check)}"></div></details></section>`).join('')}`) : ''}
      ${raw(groups.map(([h, l]) => (l.length ? `<div class="section-head mt-6"><h2>${h}</h2></div><div class="list">${l.join('')}</div>` : '')).join(''))}
      ${raw(list('Read about it', own.map((r) => readRow(r))))}
      ${raw(list('Read around it', borrowed.map((r) => readRow(r)), `These sections cover ${esc(map.parts[parent]?.t || '')}, the part it sits in.`))}
      ${raw(list('On site', (node?.site || []).map((r) => readRow(r))))}
      ${raw(list('Problems to solve on paper', (node?.problems || []).map((r) => readRow(r, 'practice'))))}
      ${raw(links.length ? `<div class="section-head mt-6"><h2>Connected to</h2></div><div class="list">${links.map((l) => String(listItem({ href: link(l.to), title: map.parts[l.to].t, sub: esc(l.why), leading: icon('route'), leadingStyle: `--unit:#${U}` }))).join('')}</div>` : '')}
      ${raw(`<div class="mt-6">${paperBox(paper)}</div><button class="btn btn--secondary btn--block hb__tick" type="button" data-tick aria-pressed="${!!done[id]}"></button>${root ? '' : nextBox}`)}
      ${node ? raw('<div class="hb__ask" data-ask></div>') : ''}
      ${root ? raw(`<div class="list mt-6">${M.also.map(([href, title, sub, ic]) => String(listItem({ href, title, sub, leading: icon(ic) }))).join('')}</div>
        <p class="t-footnote t-3 mt-4">${M.foot}</p>`) : ''}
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
      const label = () => { const on = !!learnt()[id]; tick.setAttribute('aria-pressed', String(on)); tick.innerHTML = on ? `${icon('check')} ${M.ticked || 'Done on paper · inked in'}` : M.tick || 'I drew and explained it on paper'; const nx = el.querySelector('[data-next]'); if (nx && !root) nx.hidden = !on; };
      label();
      tick.addEventListener('click', () => {
        store.saveProgress((p) => { const done = { ...(p[M.progress] || {}) }; p[M.progress] = done; if (done[id]) delete done[id]; else done[id] = new Date().toISOString().slice(0, 10); return p; });
        label(); haptic('success'); toast(learnt()[id] ? `${me.t} is inked in` : `${me.t} is back to pencil`);
      });
      box.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-deeper]'); if (!b) return;
        b.disabled = true;
        try { await request({ kind: 'upgrade', cls: M.cls, ref: `${M.ref}${id}`, title: `${M.name} · ${me.t}`, note: `Go deeper: ${b.dataset.deeper}` }); toast('Requested. The next run adds the layer.'); b.textContent = 'Asked for'; } catch (err) { toast(err.message); b.disabled = false; }
      });
      if (node?.ripples) ripple(box, node.ripples, M);
      const word = el.querySelector('[data-word]');
      if (word) import('../dictionary.js').then(async (d) => { const e = await d.getEntry(me.w, M.wordBook); if (e) { word.innerHTML = d.entryHtml(e, { subject: M.wordSubject }); word.hidden = false; } });
      const ask = el.querySelector('[data-ask]');
      if (!node) partRequest(ask, { map: M, id, title: me.t, path: trail.slice(1).map((k) => map.parts[k].t).join(' › ') });
      else upgradeBox(ask, { cls: { id: M.cls }, ref: `${M.ref}${id}`, label: root ? M.it : me.t, title: `${M.name} · ${me.t}`, head: 'Ask for more here', hint: M.moreHint });
      askedParts(M).then((s) => { for (const k of s) { const b = el.querySelector(`[data-asked="${CSS.escape(k)}"]`); if (b) b.textContent = 'Asked for'; } });
    },
  };
}

/* ---------- "What happens if…": one change followed through the whole map ---------- */
function rippleHtml(list, M) {
  return `<section class="hb__ripple" data-ripple aria-label="${M.rippleHead || 'What happens if'}">
    <div data-rp-pick><h2 class="hb__rp-h">${M.rippleHead || 'What happens if'}…</h2><p class="t-footnote t-2">${M.ripplePick || 'Pick one, and follow it from place to place on the map.'}</p>
      <div class="hb__rp-list">${list.map((r, i) => `<button class="hb__rp-go pressable" type="button" data-rp="${i}">${esc(r.title)}${icon('chevronRight', { size: 16 })}</button>`).join('')}</div></div>
    <div class="hb__rp-run" data-rp-run aria-live="polite" hidden></div></section>`;
}
/** Guess on paper first, then one tap per step: the place lights up on the map and the panel stays at the bottom of the screen. */
function ripple(box, list, M) {
  const host = box.querySelector('[data-ripple]'), pickEl = host.querySelector('[data-rp-pick]'), run = host.querySelector('[data-rp-run]'), art = box.querySelector('.hb__zoom');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, how = still ? 'auto' : 'smooth';
  const g = (id) => art.querySelector(`[data-part="${id}"]`);
  let r = null, k = -1;
  const paint = () => {
    art.querySelectorAll('.is-now, .is-past').forEach((x) => x.classList.remove('is-now', 'is-past'));
    art.classList.toggle('is-tracing', !!r && k >= 0);
    if (!r) return;
    r.steps.slice(0, Math.max(0, k)).forEach((s) => g(s.at).classList.add('is-past'));
    if (r.steps[k]) { g(r.steps[k].at).classList.remove('is-past'); g(r.steps[k].at).classList.add('is-now'); g(r.steps[k].at).scrollIntoView({ block: 'center', behavior: how }); }
  };
  const draw = () => {
    host.classList.toggle('is-on', !!r); pickEl.hidden = !!r; run.hidden = !r; paint();
    if (!r) return;
    const n = r.steps.length, end = k >= n;
    const text = k < 0 ? M.rippleGuess || 'Guess first. On paper, write which places will feel it, and in what order.' : end ? r.end : r.steps[k].text;
    run.innerHTML = `<div class="hb__rp-top"><span class="t-footnote t-2">${esc(r.title)}${k >= 0 && !end ? ` · ${k + 1} of ${n}` : ''}</span><button class="btn btn--plain btn--sm" type="button" data-rp-close>Close</button></div>
      <p class="hb__rp-t">${k >= 0 && !end ? `<b>${esc(g(r.steps[k].at).getAttribute('aria-label'))}.</b> ` : end ? '<b>On paper.</b> ' : ''}${esc(text)}</p>
      ${end ? `<p class="t-footnote t-3">${M.rippleNote || 'This is the usual direction, not a law. Real economies get several shocks at once.'}</p>` : ''}
      <div class="hb__rp-nav">${k >= 0 ? '<button class="btn btn--secondary btn--sm" type="button" data-rp-back>Back</button>' : ''}<button class="btn btn--unit btn--sm" type="button" data-rp-next>${k < 0 ? 'Start' : end ? 'Done' : k === n - 1 ? 'And now?' : 'Next'}</button></div>`;
  };
  const close = () => { r = null; k = -1; draw(); pickEl.scrollIntoView({ block: 'center', behavior: how }); };
  host.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    haptic();
    if (b.dataset.rp) { r = list[+b.dataset.rp]; k = -1; draw(); art.scrollIntoView({ block: 'start', behavior: how }); return; }
    if ('rpClose' in b.dataset || ('rpNext' in b.dataset && k >= r.steps.length)) { close(); return; }
    k += 'rpNext' in b.dataset ? 1 : -1; draw();
    run.querySelector('[data-rp-next]').focus({ preventScroll: true });
  });
}
