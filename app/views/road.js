// The AI road (#/ai): the milestone the reader is on, and a picture they dive into, one colour per step (./dive.js).
// #/ai/<mile> = its five steps, #/ai/<mile>/<step> = one step. Rules and state: app/road.js.
import { html, raw, icon, largeTitle, esc, haptic, emptyState } from '../ui.js';
import { store } from '../store.js';
import { classLocked } from '../access.js';
import { ROAD, STEPS, loadRoad, mileState, onRoad, ahead, finish, setTicks, ask, mileHref, mileParts } from '../road.js';
import { dive, LEVELS } from './dive.js';

const UNIT = '1B7A43';
const again = () => window.dispatchEvent(new HashChangeEvent('hashchange'));
const text = (path) => fetch(path, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${path}`); return r.text(); });

/** The marker in the picture's quiet corner: the milestone, the step this colour stands for, and where the reader is. */
function marker(l) {
  const st = mileState(l.m.id), open = isOpen(st, l.s), i = STEPS.indexOf(l.s);
  const tag = st.passed ? `<span class="road__tag road__tag--done">${icon('check', { size: 14 })} Passed</span>` : l.s.id === st.next ? '<span class="road__tag">You are here</span>' : st.done[l.s.id] ? `<span class="road__tag road__tag--done">${icon('check', { size: 14 })} Done</span>` : `<span class="road__tag road__tag--later">After ${esc(STEPS[i - 1].name)}</span>`;
  return `<a class="road__stone pressable" href="${mileHref(l.m.id, open ? l.s.id : null)}" aria-label="Milestone ${l.m.number}: ${esc(l.m.title)}, ${esc(l.s.name)}">
    <span class="road__n">${l.m.number}</span><span class="road__step">${esc(l.s.name)}</span>${tag}</a>`;
}
const isOpen = (st, s) => st.passed || st.done[s.id] || s.id === st.next;
let lastAt = null; // the level the reader last stood on in this visit: coming back after a step flies on from there

export async function road() {
  const r = await loadRoad();
  const seen = onRoad(r), cur = seen[seen.length - 1], st = mileState(cur.id), next = ahead(r);
  // one level of the dive per step, milestone after milestone: the gold gate of one leads into the green of the next
  const levels = seen.flatMap((m) => STEPS.map((s) => ({ m, s })));
  const here = (seen.length - 1) * STEPS.length + (st.passed ? STEPS.length - 1 : STEPS.findIndex((s) => s.id === st.next));
  const step = STEPS.find((s) => s.id === st.next), begun = STEPS.some((s) => st.done[s.id]);
  const passed = seen.filter((m) => mileState(m.id).passed);
  const mine = store.settings.class === 'ai';
  return {
    title: 'AI', largeTitle: true, tab: 'career', back: '#/career', unitColour: UNIT,
    html: html`${largeTitle('AI', { eyebrow: 'One long road' })}
      <p class="t-2 mb-4">${r.line}</p>
      ${step ? raw(`<a class="card card--hero pressable home-task road-now" href="${mileHref(cur.id, step.id)}" style="--unit:#${UNIT}">
        <span class="home-task__kicker">Milestone ${cur.number}</span><span class="home-task__title">${esc(cur.title)}</span>
        <span class="home-task__sub">${begun ? `Go on with: ${step.name}. ${step.sub}.` : esc(cur.line)}</span><span class="home-task__go">${icon('arrowRight', { size: 24 })}</span></a>`) : ''}
      ${next ? raw('<div data-ahead></div>') : ''}
      <div class="road mt-4"><div class="dive" data-dive><div data-marker>${raw(marker(levels[here]))}</div></div>
        <div class="road__bar" role="group" aria-label="The five steps: fly to one">${raw(STEPS.map((s, i) => `<button type="button" data-level="${i}" style="--lv:${LEVELS[i].code}">${esc(s.name)}</button>`).join(''))}</div></div>
      <p class="t-2 t-footnote mt-3 road__hint">Tap the door, or pinch, to go in. Each colour is one step; tap its name in the picture to open it.</p>
      ${passed.length ? raw(`<div class="section-head"><h2>What you can do now</h2></div><ul class="road-can">${passed.map((m) => `<li>${icon('check', { size: 18 })}<a href="${mileHref(m.id)}">${esc(m.can)}</a></li>`).join('')}</ul>`) : ''}
      ${!mine && !classLocked() ? raw(`<p class="mt-6"><button class="btn btn--ghost btn--sm" type="button" data-choose>Make AI my class</button></p>`) : ''}
      <div data-admin></div>`,
    mount(el) {
      el.querySelector('[data-choose]')?.addEventListener('click', () => { store.setSettings({ class: 'ai', stream: 'general', subjects: [] }); haptic('success'); again(); });
      if (next) aheadBox(el.querySelector('[data-ahead]'), next);
      adminTools(el.querySelector('[data-admin]'), cur);
      scene(el, levels, here);
    },
  };
}

/** The picture, its marker and the five buttons under it. Without the picture the buttons still move the marker. */
async function scene(el, levels, here) {
  const host = el.querySelector('[data-dive]'), mark = el.querySelector('[data-marker]'), bar = [...el.querySelectorAll('[data-level]')], n = STEPS.length;
  const from = lastAt !== null && lastAt < here ? lastAt : here;
  let at = from, flight = null;
  const show = (i) => {
    at = lastAt = i; mark.innerHTML = marker(levels[i]);
    host.parentElement.style.setProperty('--lv', LEVELS[i % n].code);
    bar.forEach((b, k) => b.setAttribute('aria-pressed', String(k === i % n)));
  };
  show(from);
  const go = (i) => { haptic(); if (flight) flight.go(i); else show(i); };
  bar.forEach((b, k) => b.addEventListener('click', () => go(at - (at % n) + k)));
  flight = await dive(host, { count: levels.length, start: here, from, onLevel: show, onMove: (m) => host.classList.toggle('is-flying', m), onDoor: () => mark.querySelector('a')?.click() }).catch(() => null);
}

/** After the last milestone is passed: ask for the next one. Built already → it joins the road; not built → the admin's
 *  request goes to the 4-hourly run, and everyone else is told plainly that the road stops here for now. */
async function aheadBox(host, next) {
  if (next.mile) {
    host.innerHTML = '<button class="btn btn--block" type="button" data-ask>Ask for the next milestone</button>';
    host.querySelector('[data-ask]').addEventListener('click', () => { ask(next.id); haptic('success'); again(); });
    return;
  }
  host.innerHTML = '<p class="card t-2">You have walked all the road there is for now. When the next milestone is built, you can ask for it here.</p>';
  const R = await import('../requests.js');
  if (R.canRequest()) await R.nextMile(host, next, () => ask(next.id));
}

function adminTools(host, cur) {
  import('./steps.js').then(({ adminFold }) => adminFold(host, async (box) => {
    box.innerHTML = '<div data-up></div><p class="t-2">The two earlier AI books are off this page, not removed: <a href="#/ai/pursuit-ai">The Pursuit of AI</a> · <a href="#/ai/ng-llm">ng: Build Your Own AI Worker</a></p>';
    const { upgradeBox } = await import('../requests.js');
    upgradeBox(box.querySelector('[data-up]'), { cls: { id: 'ai' }, stream: { id: 'general' }, sub: { id: 'road' }, ch: { id: cur.id }, label: `milestone ${cur.number}`, title: `Upgrade the AI road · Milestone ${cur.number} · ${cur.title}` });
  })).catch(() => {});
}

/** #/ai/<mile>[/<step>]. A milestone not on this reader's road yet is not named: the page only leads back to the road. */
export async function mile(route) {
  const r = await loadRoad(), m = onRoad(r).find((x) => x.id === route.mile);
  if (!m) return { title: 'AI', tab: 'career', back: '#/ai', html: emptyState({ icon: 'route', title: 'Not on your road yet', text: 'Each milestone appears after you pass the one before it and ask for the next.', action: '<a class="btn btn--secondary" href="#/ai">Back to the road</a>' }) };
  const st = mileState(m.id), i = STEPS.findIndex((s) => s.id === route.step);
  const open = (s) => isOpen(st, s);
  if (i < 0 || !open(STEPS[i])) return mileSteps(m, st, open);
  return mileStep(m, STEPS[i], st);
}

function mileSteps(m, st, open) {
  const rows = STEPS.filter(open).map((s) => {
    const now = s.id === st.next, ok = st.done[s.id];
    return `<li><a class="step pressable${now ? ' step--now' : ''}" href="${mileHref(m.id, s.id)}"${now ? ' aria-current="step"' : ''}><span class="step__n${ok ? ' is-done' : ''}">${ok ? icon('check', { size: 18 }) : STEPS.indexOf(s) + 1}</span><span class="grow"><span class="step__t">${s.name}${ok ? '<span class="sr-only">, done</span>' : ''}</span><span class="step__s">${s.sub}</span></span>${icon('chevronRight', { size: 18, class: 'chev' })}</a></li>`;
  });
  const left = STEPS.filter((s) => !open(s)).map((s) => s.name.toLowerCase());
  return {
    title: m.title, largeTitle: true, tab: 'career', back: '#/ai', unitColour: UNIT,
    html: html`${largeTitle(m.title, { eyebrow: `Milestone ${m.number}` })}
      <p class="mb-4">${m.line}</p>
      <ol class="steps" style="--unit:#${UNIT}">${raw(rows.join(''))}</ol>
      ${left.length ? html`<p class="t-2 t-footnote mt-3">Then: ${left.join(', ')}.</p>` : ''}
      <p class="t-2 mt-6"><strong>${st.passed ? 'You can now say:' : 'Pass it and you can say:'}</strong> ${m.can}</p>`,
  };
}

function mileStep(m, s, st) {
  const i = STEPS.indexOf(s), after = STEPS[i + 1], gate = s.id === 'gate';
  return {
    title: s.name, largeTitle: true, tab: 'career', back: mileHref(m.id), unitColour: UNIT,
    html: html`${largeTitle(s.name, { eyebrow: `Milestone ${m.number} · step ${i + 1} of ${STEPS.length}` })}
      <div data-step><div class="skeleton" style="height:12rem"></div></div>
      <div class="read-end"><button class="btn btn--block" type="button" data-done disabled>${raw(esc(st.done[s.id] ? (after ? `Go to ${after.name}` : 'Back to the road') : after ? `${s.to} · go to ${after.name}` : s.to))}</button></div>`,
    async mount(el) {
      const host = el.querySelector('[data-step]'), btn = el.querySelector('[data-done]');
      const src = await text(`${ROAD}/${m.id}/mile.md`);
      const { renderMarkdown } = await import('../markdown.js');
      const node = await renderMarkdown(mileParts(src)[s.id] || '', { unitColour: UNIT, ctx: { src } });
      host.replaceChildren(node);
      if (gate && !st.passed) gateTicks(node, m, btn); else btn.disabled = false;
      btn.addEventListener('click', () => { finish(m.id, s.id); haptic(gate ? 'success' : 'light'); location.hash = after ? mileHref(m.id, after.id) : '#/ai'; });
    },
  };
}

/** The gate's lines become real check boxes; the milestone passes when every one is ticked. */
function gateTicks(node, m, btn) {
  const boxes = [...node.querySelectorAll('li > input[type=checkbox], li > p > input[type=checkbox]')], had = mileState(m.id).ticks;
  boxes.forEach((b, k) => {
    const li = b.closest('li'), label = document.createElement('label');
    label.className = 'road-gate__line'; b.disabled = false; b.checked = had.includes(k);
    const words = document.createElement('span'); words.append(...[...li.childNodes].filter((x) => x !== b));
    label.append(b, words); li.replaceChildren(label); li.parentElement.classList.add('road-gate');
  });
  const upd = () => { btn.disabled = !boxes.length || !boxes.every((b) => b.checked); };
  node.addEventListener('change', () => { setTicks(m.id, boxes.flatMap((b, k) => (b.checked ? [k] : []))); upd(); haptic(); });
  upd();
}
