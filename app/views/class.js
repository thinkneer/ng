// Class view (admin request, 26 Dec 2026: ng on a TV for live lectures; first try, Class 12 Physics ch 9): …/<chapter>/class[/<lesson>].
// One beam of light in a dark room. The teacher talks, the TV shows, the class writes. It runs from a TV remote, a keyboard,
// a presentation clicker or a mirrored phone:
//   OK / Enter / Space / Page Down / tap   the next thing (an answer, a formula, then the next idea)
//   ▲ ▼ / drag up and down                 moves the light, live
//   ◀ / Page Up / swipe right              one step back          ▶ / swipe left   straight to the next idea
// The words are in the chapter's class.json (schemas/class.schema.json), the drawings in app/class-optics.js. Nothing is saved.
import { esc, icon, ensureCss, emptyState } from '../ui.js';
import { routeFor } from '../data.js';
import { SCENES } from '../class-optics.js';

const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

export async function classView({ cls, stream, sub, ch, lesson }) {
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  const path = `content/class-${cls.id}/${stream.id}/${sub.id}/${ch.id}/class.json`;
  const [deck, { mdInline }] = await Promise.all([fetch(path).then((r) => (r.ok ? r.json() : null)).catch(() => null), import('../blocks/kit.js'), ensureCss('styles/class.css')]);
  if (!deck) return { title: ch.title, back: base, html: emptyState({ icon: 'wifiOff', title: 'Class view needs the internet the first time' }) };
  const L = deck.lessons;
  // Every line is set in advance, so nothing jumps in front of a class.
  const set = new Map();
  await Promise.all(L.flatMap((l) => [...l.screens.flatMap((s) => [s.ask, ...s.steps.map((t) => t.say)]), l.paper.task, l.paper.answer.say]).map(async (t) => set.set(t, await mdInline(t))));

  return {
    title: `${deck.title} · Class view`, tab: 'subjects', fullscreen: true,
    html: `<div class="cv" data-cv>
      <div class="cv__room" data-room>
        <svg class="cv__stage" viewBox="0 0 1600 900" aria-hidden="true"><defs><clipPath id="cv-band"><rect x="0" y="176" width="1600" height="545"/></clipPath><clipPath id="cv-wipe"><rect data-wipe x="0" y="0" width="1600" height="900"/></clipPath></defs><g clip-path="url(#cv-band)"><g clip-path="url(#cv-wipe)" data-board></g></g></svg>
        <div class="cv__menu" data-menu><p class="cv__kicker">${esc(sub.name)} · Chapter ${esc(ch.number)}</p><h1>${esc(deck.title)}</h1><ol>${L.map((l, i) => `<li><button type="button" data-lesson="${i}" style="--beam:#${l.colour}">${esc(l.title)}</button></li>`).join('')}</ol></div>
        <div class="cv__ask" data-ask></div>
        <div class="cv__read" data-read><b></b><span></span></div>
        <div class="cv__say" data-say aria-live="polite"></div>
        <div class="cv__paper" data-paper><p class="cv__kicker">On paper</p><p class="cv__task" data-task></p><p class="cv__clock" data-clock></p><div class="cv__bar"><i data-bar></i></div></div>
        <div class="cv__dots" data-dots aria-hidden="true"></div>
      </div>
      <div class="cv__keys" data-keys>
        <button type="button" data-do="back" aria-label="One step back">${icon('chevronLeft')}</button>
        <button type="button" data-do="down" aria-label="Move the light down">▼</button>
        <span data-moves></span>
        <button type="button" data-do="up" aria-label="Move the light up">▲</button>
        <button type="button" data-do="ok" class="is-ok">OK</button>
        <button type="button" data-do="next" aria-label="Next idea">${icon('chevronRight')}</button>
        <button type="button" data-do="exit" aria-label="Close Class view">${icon('x')}</button>
      </div>
      <p class="cv__turn">Made for a TV. Turn your phone sideways.</p>
    </div>`,
    mount: (el) => run(el.querySelector('[data-cv]'), { L, set, base, start: Math.max(-1, L.findIndex((l) => l.id === lesson)) }),
  };
}

function run(cv, { L, set, base, start }) {
  const $ = (n) => cv.querySelector(`[data-${n}]`);
  const room = $('room'), board = $('board'), wipe = $('wipe'), read = $('read'), menu = $('menu');
  const root = document.documentElement;
  // Where we are: l = lesson, s = screen (the one after the last is the paper), k = steps shown. On the menu, pick is the lesson lit.
  let mode = 'menu', l = 0, s = 0, k = 0, pick = Math.max(0, start), p = 0, scene = null, sceneName = '', show = new Set(), raf = 0;
  let left = 0, total = 0, ends = 0, tick = 0;   // the paper clock: seconds left, seconds given, when it ends
  const lesson = () => L[l], onPaper = () => mode === 'lesson' && s === lesson().screens.length, screen = () => lesson().screens[s];

  /* ---------- the drawing ---------- */
  const paint = () => {
    const d = scene.draw(p, show); board.innerHTML = d.svg;
    read.children[0].textContent = d.read[0]; read.children[1].textContent = d.read[1];
  };
  const stop = () => { cancelAnimationFrame(raf); raf = 0; };
  /** The light walks to its new place, then rests. */
  function moveTo(to, ms = 900) {
    stop(); const from = p; to = clamp(to, scene.min, scene.max);
    if (calm() || Math.abs(to - from) < 1e-6) { p = to; paint(); return; }
    const t0 = performance.now(), dur = Math.min(ms, 250 + 1600 * Math.abs(to - from) / (scene.max - scene.min));
    const frame = (now) => { const t = clamp((now - t0) / dur, 0, 1), e = t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2; p = t === 1 ? to : from + (to - from) * e; paint(); if (t < 1) raf = requestAnimationFrame(frame); };
    raf = requestAnimationFrame(frame);
  }
  /** A new drawing: the beam crosses the room once. */
  function open(name, at, layers = []) {
    stop(); sceneName = name; scene = SCENES[name]; p = at; show = new Set(layers); paint();
    if (calm()) { wipe.setAttribute('width', 1600); return; }
    const t0 = performance.now();
    const frame = (now) => { const t = clamp((now - t0) / 900, 0, 1); wipe.setAttribute('width', (1600 * (1 - (1 - t) ** 2)).toFixed(0)); if (t < 1) wipeRaf = requestAnimationFrame(frame); };
    cancelAnimationFrame(wipeRaf); wipeRaf = requestAnimationFrame(frame);
  }
  let wipeRaf = 0;

  /* ---------- the screens ---------- */
  const colour = (x) => cv.style.setProperty('--beam', `#${x.colour}`);
  const say = (t) => { const n = $('say'); n.innerHTML = t ? `<p>${set.get(t)}</p>` : ''; fit(n, 150); };
  /** A long line steps down in size rather than leaving its place. */
  function fit(n, units) { n.style.fontSize = ''; const max = (units / 900) * room.clientHeight; for (let z = 100; z > 60 && n.firstChild?.offsetHeight > max; z -= 6) n.style.fontSize = `${z}%`; }
  function chrome() {
    cv.dataset.mode = mode === 'menu' ? 'menu' : onPaper() ? (k === 2 ? 'answer' : 'paper') : 'screen';
    $('moves').textContent = mode === 'menu' ? 'Choose a lesson' : onPaper() ? (k === 2 ? '' : 'Minutes') : scene.moves;
    $('dots').innerHTML = mode === 'menu' ? '' : [...lesson().screens, 0].map((_, i) => `<i${i === s ? ' class="is-on"' : i < s ? ' class="is-done"' : ''}></i>`).join('');
  }
  function toMenu(i = pick) {
    clearInterval(tick); mode = 'menu'; pick = clamp(i, 0, L.length - 1); colour(L[pick]); say(''); $('ask').innerHTML = '';
    for (const b of menu.querySelectorAll('[data-lesson]')) b.setAttribute('aria-current', String(Number(b.dataset.lesson) === pick));
    const first = L[pick].screens[0]; open(first.scene, first.steps.find((t) => t.set !== undefined)?.set ?? first.start); chrome();
    history.replaceState(history.state, '', `${base}/class`);
  }
  function toLesson(i) { mode = 'lesson'; l = pick = i; colour(lesson()); history.replaceState(history.state, '', `${base}/class/${lesson().id}`); toScreen(0); }
  function toScreen(i, atEnd = false) {
    clearInterval(tick); s = i; k = 0;
    if (onPaper()) { total = left = lesson().paper.minutes * 60; $('ask').innerHTML = ''; say(''); $('task').innerHTML = set.get(lesson().paper.task); stop(); if (atEnd) k = 1; paperClock(); chrome(); return; }
    const x = screen(); $('ask').innerHTML = `<p>${set.get(x.ask)}</p>`;
    k = atEnd ? x.steps.length : 0;
    open(x.scene, placeOf(k), k ? x.steps[k - 1].show : []); say(k ? x.steps[k - 1].say : ''); chrome();
  }
  /** Where the drawing stands after n steps: the last step that moved it. */
  const placeOf = (n) => { const x = screen(); for (let i = n - 1; i >= 0; i--) if (x.steps[i].set !== undefined) return x.steps[i].set; return x.start; };
  function toStep(n, goingBack) {
    const x = screen(), t = x.steps[n - 1]; k = n; show = new Set(t?.show || []); say(t?.say);
    if (goingBack) moveTo(placeOf(n)); else if (t.set !== undefined) moveTo(t.set); else if (!raf) paint();
  }

  /* ---------- paper: a quiet clock, then the answer ---------- */
  function paperClock() {
    const c = $('clock'), over = left <= 0;
    c.textContent = over ? 'Pens down' : clock(Math.ceil(left)); $('bar').style.width = `${total ? clamp(left / total, 0, 1) * 100 : 0}%`;
    if (over) clearInterval(tick);
  }
  function startClock() { ends = Date.now() + left * 1000; clearInterval(tick); tick = setInterval(() => { left = Math.max(0, (ends - Date.now()) / 1000); paperClock(); }, 250); }
  function answer() { clearInterval(tick); const a = lesson().paper.answer; k = 2; $('ask').innerHTML = '<p>Compare with yours</p>'; open(a.scene, a.at, a.show); say(a.say); chrome(); }

  /* ---------- the remote ---------- */
  const act = {
    ok() {
      if (mode === 'menu') { toLesson(pick); return; }
      if (onPaper()) { if (k === 0) { k = 1; startClock(); chrome(); } else if (k === 1) answer(); else toMenu(l + 1); return; }
      if (k < screen().steps.length) toStep(k + 1); else toScreen(s + 1);
    },
    back() {
      if (mode === 'menu') { act.up(); return; }
      if (onPaper() && k === 2) { toScreen(s, true); startClock(); return; }
      if (!onPaper() && k > 0) { toStep(k - 1, true); return; }
      if (s > 0) toScreen(s - 1, true); else toMenu(l);
    },
    next() {
      if (mode === 'menu') { act.down(); return; }
      if (!onPaper()) toScreen(s + 1); else if (k < 2) answer(); else toMenu(l + 1);
    },
    up() { nudge(1); }, down() { nudge(-1); },
    exit() { if (mode === 'menu') location.hash = base; else toMenu(l); },
  };
  function nudge(d) {
    if (mode === 'menu') { const to = clamp(pick - d, 0, L.length - 1); if (to !== pick) toMenu(to); return; }
    if (onPaper()) { if (k === 2) shift(d); else { const more = clamp(left + d * 60, 60, 1800); total = Math.max(60, total + (more - left)); left = more; if (k === 1) startClock(); paperClock(); } return; }
    shift(d);
  }
  /** One press of ▲ ▼: to the next whole step of the scale, so the numbers on screen stay round. */
  let aim = null;
  function shift(d) {
    if (scene.max === scene.min) return;
    const from = raf && aim !== null ? aim : p, st = scene.step, dir = d * scene.up, n = (from - scene.min) / st;
    aim = clamp(scene.min + (dir > 0 ? Math.floor(n + 1e-6) + 1 : Math.ceil(n - 1e-6) - 1) * st, scene.min, scene.max);
    moveTo(aim, 260);
  }
  const KEYS = { ArrowRight: 'next', ArrowLeft: 'back', ArrowUp: 'up', ArrowDown: 'down', Enter: 'ok', ' ': 'ok', PageDown: 'ok', PageUp: 'back', Escape: 'exit' };
  const CODES = { 13: 'ok', 37: 'back', 38: 'up', 39: 'next', 40: 'down' }; // older TV browsers send numbers only
  function onKey(e) {
    if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector('dialog[open]')) return;
    const what = KEYS[e.key] || CODES[e.keyCode]; if (!what) return;
    if (what === 'ok' && document.activeElement?.closest?.('.cv button')) return; // someone tabbed to a button: let it be pressed
    e.preventDefault(); e.stopPropagation();
    if (e.repeat && !['up', 'down'].includes(what)) return;
    if (what === 'ok') enter(); act[what]();
  }

  // The keys on the screen: for a TV whose remote moves a pointer, and for a mirrored phone. They come with the pointer or a touch and fade; a remote's own keys never bring them up over the words.
  let fade = 0;
  function wakeKeys() { cv.classList.remove('is-quiet'); clearTimeout(fade); fade = setTimeout(() => cv.classList.add('is-quiet'), 3000); }
  let down = null, moved = 0;
  cv.addEventListener('pointerdown', wakeKeys);
  room.addEventListener('pointerdown', (e) => { if (e.target.closest('button')) return; down = { x: e.clientX, y: e.clientY, at: 0 }; moved = 0; room.setPointerCapture?.(e.pointerId); });
  cv.addEventListener('pointermove', (e) => {
    wakeKeys(); if (!down) return;
    const dx = e.clientX - down.x, dy = down.y - e.clientY; moved = Math.max(moved, Math.abs(dx), Math.abs(dy));
    if (mode === 'menu' || onPaper() || Math.abs(dy) < Math.abs(dx)) return;
    const n = Math.trunc(dy / 14); if (n !== down.at) { nudge(Math.sign(n - down.at)); down.at = n; }
  });
  const up = (e) => {
    if (!down) return; const dx = e.clientX - down.x, slid = down.at !== 0; down = null; if (e.type !== 'pointerup') return;
    if (moved < 12) { enter(); act.ok(); } else if (!slid && Math.abs(dx) > 60) act[dx < 0 ? 'next' : 'back']();
  };
  room.addEventListener('pointerup', up); room.addEventListener('pointercancel', up);
  cv.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (e.detail) b.blur();                     // pressed with a pointer: the remote's OK must not press it again
    if (b.dataset.lesson) { enter(); toLesson(Number(b.dataset.lesson)); } else { if (b.dataset.do === 'ok') enter(); act[b.dataset.do](); }
  });

  /* ---------- the room: 16 : 9, as large as the screen allows, awake ---------- */
  function size() {
    const w = cv.clientWidth, h = cv.clientHeight, u = Math.min(w / 16, h / 9);
    room.style.width = `${u * 16}px`; room.style.height = `${u * 9}px`; room.style.fontSize = `${u / 10}px`; $('keys').style.fontSize = `${Math.max(10, u / 10)}px`; // 1em = 10 board units
    if (mode === 'lesson') fit($('say'), 150);
  }
  let asked = false, wake = null;
  function enter() {
    if (asked) return; asked = true;
    const fs = root.requestFullscreen || root.webkitRequestFullscreen;
    Promise.resolve(fs?.call(root, { navigationUI: 'hide' })).then(() => screen_.lock?.('landscape')).catch(() => { /* a TV or an iPhone may refuse: the page still fills its window */ });
  }
  const screen_ = window.screen?.orientation ? { lock: (o) => window.screen.orientation.lock?.(o) } : {};
  const awake = async () => { try { if ('wakeLock' in navigator && document.visibilityState === 'visible') wake = await navigator.wakeLock.request('screen'); } catch { wake = null; } };
  root.classList.add('rd-full');                // hides the offline pill (styles/layout.css)
  document.addEventListener('keydown', onKey, true); document.addEventListener('visibilitychange', awake); addEventListener('resize', size);
  size(); awake(); wakeKeys();
  if (start >= 0) toLesson(start); else toMenu(0);
  return () => {
    stop(); cancelAnimationFrame(wipeRaf); clearInterval(tick); clearTimeout(fade); wake?.release?.();
    document.removeEventListener('keydown', onKey, true); document.removeEventListener('visibilitychange', awake); removeEventListener('resize', size);
    root.classList.remove('rd-full');
    if (document.fullscreenElement || document.webkitFullscreenElement) Promise.resolve((document.exitFullscreen || document.webkitExitFullscreen).call(document)).catch(() => {});
  };
}
