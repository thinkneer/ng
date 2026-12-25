// The goal grid (#/goal): a 9 × 9 board you zoom like a map. Whole grid ↔ one 3 × 3 block ↔ closer still.
// The board is laid out three times as wide as its window, so one block at scale 1 is sharp and the whole grid is scale 1/3.
// Pinch, drag, + and −, or a tap on a block; inside a block a tap on a cell writes in it (the line above the grid).
import { html, raw, icon, esc, toast, haptic, ensureCss, paperBox } from '../ui.js';
import { follow } from './goal-week.js';
import { lately, depth, idOf, planOf, monday, setStep, forget, MOST } from '../goal-week.js';
import { store } from '../store.js';
import { goalGrid, saveGrid, isEmpty, cellAt, textOf, setText, posOf, COLOURS, EXAMPLE, MAX } from '../goal.js';

const WHOLE = 1 / 3, BLOCK = 1, CLOSE = 1.7;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

/** Largest text size (as a share of the cell's width) at which the words fit the cell. */
let ruler = null;
function fit(text, big) {
  ruler ||= document.createElement('canvas').getContext('2d');
  ruler.font = `${big ? 600 : 500} 100px ${getComputedStyle(document.body).fontFamily}`;
  const widths = text.trim().split(/\s+/).map((w) => ruler.measureText(w).width / 100), space = ruler.measureText(' ').width / 100;
  for (let k = big ? 0.23 : 0.19; k > 0.1; k -= 0.005) {
    let lines = 1, x = 0, ok = true;
    for (const w of widths) {
      if (w * k > 0.88) { ok = false; break; }
      if (x && (x + space + w) * k > 0.86) { lines++; x = w; } else x += (x ? space : 0) + w;
    }
    if (ok && lines * 1.25 * k <= 0.86) return k;
  }
  return 0.1;
}

export async function goal(route) {
  await ensureCss('styles/goal.css');
  const example = route.sub === 'example';
  const g = example ? structuredClone(EXAMPLE) : goalGrid();
  const cells = (b) => Array.from({ length: 9 }, (_, p) => {
    const c = cellAt(b, p);
    return `<button type="button" class="gg__cell gg__cell--${c.kind}${p === 4 ? ' is-mid' : ''}" data-b="${b}" data-p="${p}" tabindex="-1"${c.kind === 'goal' ? '' : ` style="--c:#${COLOURS[c.area]}"`}><span></span></button>`;
  }).join('');
  const nine = Array.from({ length: 9 }, (_, b) => b);
  return {
    title: 'Goal grid', tab: 'home', wide: !example, back: example ? '#/goal' : '#/home',
    html: html`<div class="${example ? '' : 'gf'}"><div class="gf__top no-print" data-top></div><div class="gg">
      <h1 class="sr-only">Goal grid</h1>
      <div class="gg__head">
        <div class="gg__hint" aria-live="polite"></div>
        <form class="gg__edit" hidden autocomplete="off">
          <label for="gg-in" class="gg__label"></label>
          <div class="gg__row"><input id="gg-in" type="text" maxlength="${MAX}" enterkeyhint="next" autocapitalize="sentences"><button class="btn" type="submit">Next</button></div>
        </form>
      </div>
      <div class="gg__win" role="group" aria-label="${example ? 'Example goal grid' : 'Your goal grid'}: arrow keys move, Enter opens, Escape shows the whole grid"><div class="gg__board">${raw(nine.map((b) => `<div class="gg__block${b === 4 ? ' gg__block--mid' : ''}">${cells(b)}</div>`).join(''))}</div></div>
      <div class="gg__bar no-print">
        <button class="btn btn--plain" type="button" data-whole>Whole grid</button>
        <div class="gg__map" role="group" aria-label="Go to a block">${raw(nine.map((b) => `<button type="button" data-go="${b}" style="--c:${b === 4 ? '#E0B400' : `#${COLOURS[cellAt(b, 4).area]}`}"></button>`).join(''))}</div>
        <div class="gg__zoom"><button class="btn btn--plain" type="button" data-zoom="-1" aria-label="Zoom out">−</button><button class="btn btn--plain" type="button" data-zoom="1" aria-label="Zoom in">+</button></div>
      </div>
      <div class="gg__more no-print">${example
        ? raw('<a class="btn" href="#/goal">Write my own</a>')
        : raw(`<button class="btn btn--ghost btn--sm" type="button" data-print>${icon('print')} Print</button><a class="btn btn--ghost btn--sm" href="#/goal/example">See an example</a><button class="btn btn--ghost btn--sm" type="button" data-clear hidden>Start again</button>`)}</div>
      <div class="no-print">${raw(paperBox('Draw the finished grid by hand on one page and put it where you study. Each morning, pick one small step from it.'))}
      <p class="t-footnote t-2 mt-4">Shohei Ohtani, the baseball player, filled in a grid like this as a schoolboy in Japan.${example ? '' : ' Your grid stays on this device. Teachers cannot see it, and Progress & backup carries it to a new phone.'}</p></div>
    </div><div class="gf__foot no-print" data-foot></div></div>`,
    mount: (el) => mount(el, g, example),
  };
}

function mount(el, g, example) {
  const q = (s) => el.querySelector(s), win = q('.gg__win'), board = q('.gg__board'), hint = q('.gg__hint'), form = q('.gg__edit'), input = q('#gg-in'), label = q('.gg__label');
  const cellsEl = [...el.querySelectorAll('.gg__cell')], at = (b, p) => cellsEl[b * 9 + p];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let week = null; // the score card and the week's steps (goal-week.js); the example has none
  let W = 1, view = { s: WHOLE, x: 0, y: 0 }, sel = null, focus = [4, 4], raf = 0;

  /* ---------- text ---------- */
  const areaName = (i) => g.areas[i].trim() || `Part ${i + 1}`;
  function name(c) { return c.kind === 'goal' ? 'Your main goal' : c.kind === 'area' ? `It depends on · ${c.area + 1} of 8` : `${areaName(c.area)} · small step ${c.step + 1} of 8`; }
  function paint(only) {
    const kept = example ? {} : lately(), plan = example ? {} : planOf(monday());
    for (const n of cellsEl) {
      const c = cellAt(+n.dataset.b, +n.dataset.p);
      if (only && !(c.kind === only.kind && c.area === only.area && c.step === only.step)) continue;
      const t = textOf(g, c).trim();
      n.firstChild.textContent = t;
      n.classList.toggle('is-empty', !t);
      n.style.setProperty('--k', t ? fit(t, c.kind !== 'step').toFixed(3) : 0.2);
      const id = c.kind === 'step' ? idOf(c.area, c.step) : '', n28 = kept[id] || 0;
      n.dataset.d = t ? depth(n28) : 0;
      n.classList.toggle('is-week', !!plan[id]);
      n.setAttribute('aria-label', `${name(c)}: ${t || 'empty'}${plan[id] ? ', in this week’s steps' : ''}${n28 ? `, done on ${n28} of the last 28 days` : ''}`);
    }
    for (const n of el.querySelectorAll('[data-go]')) { const c = cellAt(+n.dataset.go, 4); n.setAttribute('aria-label', c.kind === 'goal' ? 'The goal' : areaName(c.area)); }
    const clear = q('[data-clear]'); if (clear) clear.hidden = isEmpty(g);
  }
  function tell() {
    const whole = view.s < 0.7, areas = g.areas.filter((x) => x.trim()).length, b = blockHere(), a = b === 4 ? null : cellAt(b, 4).area;
    const [t, s] = example ? (whole ? ['An example', 'Tap a block to look closer.'] : a == null ? ['The goal in gold', 'Around it, the eight things it depends on.'] : [areaName(a), 'Eight steps small enough to do this week.'])
      : !g.goal.trim() ? ['What do you want most?', whole ? 'Tap the gold square and write one goal.' : 'Tap the gold square. One goal, a few words.']
        : areas < 8 && (whole || a == null) ? [areas ? `${8 - areas} more around the goal` : 'What does it depend on?', whole ? 'Tap the middle block to go on.' : 'Tap the squares around it: eight things your goal needs.']
          : whole ? [g.goal.trim(), 'Tap a block to go in.']
            : a == null ? [g.goal.trim(), 'Tap a square to change it, or go to its own block.']
              : [areaName(a), g.steps[a].every((x) => x.trim()) ? 'Tap a square to change it. Swipe to the next block.' : 'Fill the squares with steps small enough to do this week.'];
    if (hint.dataset.t !== t + s) { hint.dataset.t = t + s; hint.innerHTML = `<b>${esc(t)}</b><span>${esc(s)}</span>`; }
  }

  /* ---------- the view: scale and offset of the board inside its window ---------- */
  const held = ({ s, x, y }) => { s = clamp(s, WHOLE, CLOSE); const min = W - 3 * W * s; return { s, x: clamp(x, min, 0), y: clamp(y, min, 0) }; };
  const blockHere = () => { const i = (v) => clamp(Math.floor((W / 2 - v) / (W * view.s)), 0, 2); return i(view.y) * 3 + i(view.x); };
  function show(v) {
    view = held(v);
    board.style.transform = `translate(${view.x}px, ${view.y}px) scale(${view.s})`;
    const whole = view.s < 0.7, b = blockHere();
    win.classList.toggle('is-whole', whole);
    win.style.touchAction = view.s < WHOLE + 0.01 ? 'pan-y' : 'none'; // the whole grid lets the page scroll under a finger
    for (const n of el.querySelectorAll('[data-go]')) n.setAttribute('aria-pressed', String(!whole && +n.dataset.go === b));
    q('[data-whole]').disabled = q('[data-zoom="-1"]').disabled = view.s < WHOLE + 0.01;
    q('[data-zoom="1"]').disabled = view.s > CLOSE - 0.01;
    tell();
  }
  function fly(to) {
    cancelAnimationFrame(raf);
    const from = view, end = held(to), t0 = performance.now();
    if (calm.matches) return show(end);
    const step = (t) => {
      const f = clamp((t - t0) / 320, 0, 1), e = 1 - (1 - f) ** 3;
      show(f === 1 ? end : { s: from.s + (end.s - from.s) * e, x: from.x + (end.x - from.x) * e, y: from.y + (end.y - from.y) * e });
      if (f < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }
  const blockView = (b) => ({ s: BLOCK, x: -(b % 3) * W, y: -Math.floor(b / 3) * W });
  const toBlock = (b) => { focus = [b, 4]; rove(); fly(blockView(b)); };
  const toWhole = () => { pick(null); fly({ s: WHOLE, x: 0, y: 0 }); };
  /** Zoom to scale s keeping the window point (px, py) still. */
  const about = (v, s, px, py) => { s = clamp(s, WHOLE, CLOSE); const r = s / v.s; return { s, x: px - (px - v.x) * r, y: py - (py - v.y) * r }; };
  const settle = (vx = 0, vy = 0) => { // after a drag or a pinch: rest on the whole grid or square on a block; closer in, stay
    if (view.s < 0.5) return fly({ s: WHOLE, x: 0, y: 0 });
    if (view.s > 1.3) return;
    const i = (o, v) => clamp(Math.round(-(o + v * 160) / (W * view.s)), 0, 2);
    toBlock(i(view.y, vy) * 3 + i(view.x, vx));
  };

  /* ---------- writing ---------- */
  function pick(b, p) {
    if (sel?.c.kind === 'step' && !textOf(g, sel.c).trim()) { forget(idOf(sel.c.area, sel.c.step)); paint(sel.c); }
    if (sel) { week?.render(); }
    for (const n of cellsEl) n.classList.remove('is-on');
    sel = b == null || example ? null : { b, p, c: cellAt(b, p) };
    form.hidden = !sel; hint.hidden = !!sel;
    if (!sel) { input.blur(); return; }
    focus = [b, p]; rove();
    at(b, p).classList.add('is-on');
    label.textContent = name(sel.c);
    input.value = textOf(g, sel.c);
    input.placeholder = sel.c.kind === 'goal' ? 'One goal, in a few words' : sel.c.kind === 'area' ? 'e.g. sleep, maths, health' : 'e.g. one page a day';
    const toSteps = sel.c.kind === 'area' && b === 4;
    form.classList.toggle('has-go', toSteps);
    form.querySelector('[data-steps]')?.remove(); weekButton();
    if (toSteps) label.insertAdjacentHTML('afterend', '<button class="gg__steps" type="button" data-steps>Its eight steps</button>');
    input.focus({ preventScroll: true });
    if (view.s >= 0.7 && view.s <= 1.3) fly(blockView(b));
  }
  /** In a step's square: put it in this week, or take it out. */
  function weekButton() {
    form.querySelector('[data-week]')?.remove();
    if (sel?.c.kind !== 'step' || !textOf(g, sel.c).trim()) return;
    const on = !!planOf(monday())[idOf(sel.c.area, sel.c.step)];
    label.insertAdjacentHTML('afterend', `<button class="gg__steps" type="button" data-week aria-pressed="${on}">${on ? 'In this week ✓' : 'Do it this week'}</button>`);
  }
  /** Next square to write: the goal, then the ring around it; the centre of a block, then its steps. After the last, look at the result. */
  function next() {
    const { b, p } = sel, order = [4, ...Array.from({ length: 8 }, (_, i) => posOf(i))], n = order[order.indexOf(p) + 1];
    if (n != null) return pick(b, n);
    haptic('success');
    toWhole();
  }
  input.addEventListener('input', () => { setText(g, sel.c, input.value); saveGrid(g); paint(sel.c); weekButton(); });
  form.addEventListener('submit', (e) => { e.preventDefault(); next(); });
  form.addEventListener('click', (e) => {
    if (e.target.closest('[data-week]')) {
      const id = idOf(sel.c.area, sel.c.step), on = !!planOf(monday())[id];
      if (!setStep(id, on ? null : {})) return toast(`${MOST} steps are plenty for one week. Take one out first.`);
      haptic(); weekButton(); paint(sel.c); return;
    } if (e.target.closest('[data-steps]')) { const b = posOf(sel.c.area); pick(null); toBlock(b); } });
  input.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); pick(null); at(...focus).focus({ preventScroll: true }); } });

  /* ---------- fingers, mouse, wheel ---------- */
  const down = new Map();
  let drag = null, moved = false;
  const local = (e) => { const r = win.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  const start = () => { const [a, b] = [...down.values()]; drag = { v: view, a: { ...a }, b: b && { ...b }, t: performance.now(), vx: 0, vy: 0, last: { ...a } }; };
  win.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    if (!down.size) moved = false;
    cancelAnimationFrame(raf); down.set(e.pointerId, local(e));
    if (down.size > 2) return;
    if (down.size === 2) { moved = true; for (const id of down.keys()) win.setPointerCapture(id); }
    start();
  });
  win.addEventListener('pointermove', (e) => {
    if (!down.has(e.pointerId) || !drag) return;
    down.set(e.pointerId, local(e));
    const [a, b] = [...down.values()];
    if (b && drag.b) {
      const gap = (p, r) => Math.hypot(p.x - r.x, p.y - r.y) || 1, mid = (p, r) => ({ x: (p.x + r.x) / 2, y: (p.y + r.y) / 2 }), m0 = mid(drag.a, drag.b), m = mid(a, b);
      const v = about(drag.v, (drag.v.s * gap(a, b)) / gap(drag.a, drag.b), m0.x, m0.y);
      return show({ ...v, x: v.x + m.x - m0.x, y: v.y + m.y - m0.y });
    }
    const dx = a.x - drag.a.x, dy = a.y - drag.a.y;
    if (!moved && Math.hypot(dx, dy) < 8) return;
    if (!moved) { moved = true; win.setPointerCapture(e.pointerId); } // only once it is a drag, so a tap still reaches its cell
    const t = performance.now(), dt = Math.max(1, t - drag.t);
    drag.vx = (a.x - drag.last.x) / dt; drag.vy = (a.y - drag.last.y) / dt; drag.t = t; drag.last = { ...a };
    show({ s: drag.v.s, x: drag.v.x + dx, y: drag.v.y + dy });
  });
  const up = (e) => {
    if (!down.delete(e.pointerId) || !drag) return;
    if (down.size) return start(); // one finger left after a pinch: go on dragging from here
    const d = drag; drag = null;
    if (moved) { if (sel) pick(null); const still = performance.now() - d.t > 80; settle(still ? 0 : d.vx, still ? 0 : d.vy); }
  };
  win.addEventListener('pointerup', up);
  win.addEventListener('pointercancel', up);
  let wheelEnd = 0;
  win.addEventListener('wheel', (e) => { // Ctrl + wheel, which is also what a laptop's touchpad pinch sends
    if (!e.ctrlKey) return;
    e.preventDefault(); cancelAnimationFrame(raf);
    const p = local(e);
    show(about(view, view.s * Math.exp(-clamp(e.deltaY, -60, 60) * 0.008), p.x, p.y));
    clearTimeout(wheelEnd); wheelEnd = setTimeout(settle, 260);
  }, { passive: false });
  win.addEventListener('scroll', () => { win.scrollTop = win.scrollLeft = 0; });
  win.addEventListener('click', (e) => {
    const n = e.target.closest('.gg__cell'); if (!n || moved) return;
    const b = +n.dataset.b, p = +n.dataset.p;
    if (view.s < 0.7) { haptic(); return toBlock(b); }
    pick(b, p);
  });

  /* ---------- keys: arrows walk all 81 squares, Enter opens (the button's own click), Escape steps back ---------- */
  function rove() { for (const n of cellsEl) n.tabIndex = -1; at(...focus).tabIndex = 0; }
  win.addEventListener('keydown', (e) => {
    moved = false;
    if (e.key === 'Escape') { e.preventDefault(); return toWhole(); }
    const d = { ArrowLeft: [0, -1], ArrowRight: [0, 1], ArrowUp: [-1, 0], ArrowDown: [1, 0] }[e.key]; if (!d) return;
    e.preventDefault();
    const [b, p] = focus, r = clamp(Math.floor(b / 3) * 3 + Math.floor(p / 3) + d[0], 0, 8), c = clamp((b % 3) * 3 + (p % 3) + d[1], 0, 8);
    const to = [Math.floor(r / 3) * 3 + Math.floor(c / 3), (r % 3) * 3 + (c % 3)];
    if (view.s >= 0.7 && to[0] !== b) fly(blockView(to[0]));
    focus = to; rove(); at(...to).focus({ preventScroll: true });
  });

  /* ---------- buttons ---------- */
  q('[data-whole]').addEventListener('click', toWhole);
  q('.gg__map').addEventListener('click', (e) => { const n = e.target.closest('[data-go]'); if (n) { pick(null); toBlock(+n.dataset.go); } });
  q('.gg__zoom').addEventListener('click', (e) => {
    const n = e.target.closest('[data-zoom]'); if (!n) return;
    const s = view.s;
    if (n.dataset.zoom === '1') return s < 0.95 ? toBlock(blockHere()) : fly(about(view, CLOSE, W / 2, W / 2));
    return s > 1.05 ? toBlock(blockHere()) : toWhole();
  });
  q('[data-print]')?.addEventListener('click', () => { pick(null); print(); });
  q('[data-clear]')?.addEventListener('click', () => {
    const { goal_plan, goal_log } = store.progress(), old = structuredClone(g);
    const put = (x, track) => { Object.assign(g, structuredClone(x)); saveGrid(g); store.saveProgress(track); paint(); tell(); week.render(); };
    pick(null); put({ goal: '', areas: Array(8).fill(''), steps: Array.from({ length: 8 }, () => Array(8).fill('')) }, { goal_plan: undefined, goal_log: undefined }); toBlock(4);
    toast('Grid cleared', { action: 'Undo', duration: 8000, onAction: () => { if (win.isConnected) { pick(null); put(old, { goal_plan, goal_log }); } else { saveGrid(old); store.saveProgress({ goal_plan, goal_log }); } } });
  });

  /* ---------- size: the window is a square as wide as the page allows; a change keeps the same place in view ---------- */
  let first = true;
  const size = () => {
    const w = win.clientWidth; if (!w || w === W) return;
    const r = w / W; W = w;
    board.style.setProperty('--w', `${w}px`);
    cancelAnimationFrame(raf);
    // a new grid opens on its middle block, ready to write; a grid with its eight parts opens whole
    show(first ? (g.areas.every((x) => x.trim()) ? { s: WHOLE, x: 0, y: 0 } : blockView(4)) : { s: view.s, x: view.x * r, y: view.y * r });
    first = false;
  };
  const ro = new ResizeObserver(size); ro.observe(win);
  paint(); rove(); size();
  if (!example) week = follow({ top: q('[data-top]'), foot: q('[data-foot]'), g, changed: () => paint(), open: (a) => { pick(null); toBlock(posOf(a)); win.scrollIntoView({ block: 'nearest', behavior: calm.matches ? 'auto' : 'smooth' }); } });
  paint(); // again: ng may just have counted some days
  return () => { ro.disconnect(); cancelAnimationFrame(raf); clearTimeout(wheelEnd); };
}
