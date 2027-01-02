import { createRouter } from './router.js';
import { store } from './store.js';
import { data, className, streamless, doorOf, toolsOf } from './data.js';
import { initTheme } from './theme.js';
import { initPWA } from './pwa.js';
import { $, $$, html, raw, icon, esc, openSheet, emptyState } from './ui.js';
import { views, prefetchView } from './views/index.js';
import { verifySession, verifyDbSession, isDbMode } from './auth.js';
import { classAllowed, subjectAllowed, classVisible } from './access.js';
import { parseHash } from './router.js';
import { MAPS, partHref } from './maps.js';

const PUBLIC_ROUTES = new Set(['signin', 'request', 'access', 'login', 'awaiting', 'reset']);
let sessionChecked = null;
window.addEventListener('ng:auth', () => { sessionChecked = null; }); // sign-in / sign-out: re-check next render

const main = $('#main');
const viewEl = $('#view');
const topbar = $('#topbar');
const topbarTitle = $('#topbar-title');
const topbarStart = $('#topbar-start');
const topbarEnd = $('#topbar-end');

const TABS = [
  { id: 'home', label: 'Home', href: '#/home', icon: 'home' },
  { id: 'practice', label: 'Practice', href: '#/practice', icon: 'practice' },
  { id: 'more', label: 'More', href: '#/more', icon: 'more' },
];
/** Which tab / side link a screen belongs to. */
const TAB_OF = { subjects: 'school', timetable: 'school', recall: 'home', cards: 'home', progress: 'more', mind: 'more', library: 'library', dictionary: 'dictionary', glossary: 'dictionary', books: 'more', classes: 'school', write: 'write', requests: 'more', articles: 'articles', topics: 'home', goal: 'home', works: 'home' };

function renderTabbar(active) {
  const a = { school: 'home', career: 'home', library: 'home', dictionary: 'more', write: 'more', articles: 'more' }[active] || active;
  $('#tabbar').innerHTML = TABS.map((t) => `<a class="tab" href="${t.href}" ${a === t.id ? 'aria-current="page"' : ''}>${icon(t.icon)}<span class="tab__label">${t.label}</span></a>`).join('');
}

async function renderSidebar(active, route) {
  const s = store.settings;
  const subjects = s.class ? (await data.liveSubjects(s.class, s.stream)).filter((x) => store.isMine(x.id)) : [];
  const link = (href, label, ic, id, extra = '') => `<a class="side-link" href="${href}" ${active === id ? 'aria-current="page"' : ''} ${extra}>${icon(ic)}<span>${esc(label)}</span></a>`;
  const door = (id, label, ic) => `<a class="side-link" href="#/${id}" ${active === id && !route?.subjectId ? 'aria-current="page"' : ''}>${icon(ic)}<span class="side-link__two"><span>${label}</span>${toolsOf(s.class) === id ? '<span class="side-link__sub" data-tt-side></span>' : ''}</span></a>`; // the session now or next sits under the door of the member's own class
  $('#sidebar').innerHTML = `
    <div class="sidebar__brand"><img src="assets/icons/icon-64.png" alt="" width="32" height="32"><div><div class="name">ng</div><div class="sub">Study app · read, recall, write</div></div></div>
    <button class="side-search" type="button" data-search>${icon('search')}<span>Search</span><span class="kbd">/</span></button>
    ${link('#/home', 'Home', 'home', 'home')}
    ${door('school', 'School', 'layers')}
    ${link('#/library', 'Library', 'book', 'library')}
    ${door('career', 'Career', 'route')}
    ${link('#/practice', 'Practice', 'practice', 'practice')}
    ${link('#/dictionary', 'Dictionary', 'note', 'dictionary')}
    ${store.get('session', null)?.role === 'admin' ? link('#/articles', 'My articles', 'note', 'articles') + link('#/write', 'Writing', 'note', 'write') : ''}
    <div class="sidebar__section">${s.class ? `${esc(className(s.class))}${s.stream && s.stream !== 'general' ? ' · ' + esc(s.stream) : ''}` : 'Your class'}</div>
    ${s.class === 'ai' ? link('#/ai', 'The AI road', 'route', 'road') : subjects.length ? subjects.map((sub) => `<a class="side-link" href="${routeOf(s.class, s.stream, sub.id)}" ${route?.subjectId === sub.id ? 'aria-current="page"' : ''}><span class="dot" style="--unit:#${sub.colour}"></span><span>${esc(sub.name.length > 26 && sub.short ? sub.short : sub.name)}</span></a>`).join('') : link('#/classes', 'Choose your class', 'layers', 'classes')}
    ${s.class && s.class !== 'ai' ? link('#/subjects', 'All subjects', 'subjects', 'subjects') : ''}
    <div class="sidebar__spacer"></div>
    <a class="side-link" href="#/more" data-share="app" role="button">${icon('share')}<span>Share ng with friends</span></a>
    ${link('#/more', 'Settings & account', 'settings', 'more')}
    <div class="sidebar__foot">Free · members only · no ads</div>`;
  fillSideTimetable();
}
/** Side panel: the session now / next, under School or Career. */
async function fillSideTimetable() {
  const slot = $('#sidebar [data-tt-side]'); if (!slot) return;
  try {
    const T = await import('./timetable.js');
    const tt = T.getTimetable();
    if (!tt) { slot.textContent = ''; return; }
    const ctx = await T.context();
    const { now, next, plan } = T.nowAndNext(tt, ctx);
    const p = now || next;
    slot.textContent = p ? `${now ? 'Now' : T.fmtTime(p.start)} · ${p.sub?.short || p.sub?.name || 'Free'}` : T.dayDone(plan) ? 'Done for today' : '';
  } catch { slot.textContent = ''; }
}

/* Minutes of study the app can see: one per minute while a subject page is open, visible and touched in the
   last 3 minutes. The timetable uses them to tick a session as kept ("Seen"). */
let lastTouch = Date.now();
for (const ev of ['pointerdown', 'keydown', 'scroll', 'wheel', 'touchstart']) addEventListener(ev, () => { lastTouch = Date.now(); }, { passive: true, capture: true });
setInterval(async () => {
  if (document.visibilityState !== 'visible' || Date.now() - lastTouch > 3 * 60000 || !store.get('session', null)) return;
  const r = parseHash();
  if (!r.subjectId) return;
  try { (await import('./timetable.js')).logMinute(r.subjectId); } catch { /* ignore */ }
}, 60000);

function routeOf(cls, stream, subject) { return `#/${cls}${streamless(cls) ? '' : '/' + stream}/${subject}`; }

let titleObserver = null;
let currentCleanup = null;
let renderSeq = 0;
let syncStarted = false;

async function render(route) {
  const seq = ++renderSeq;
  prefetchView(route.name); // fetch the screen's code in parallel with the session check below
  // Members-only: anyone without an approved session sees Sign in (or Request access).
  const dbMode = await isDbMode();
  const check = () => (sessionChecked ||= dbMode ? verifyDbSession() : verifySession());
  if (!PUBLIC_ROUTES.has(route.name)) {
    const s = await check();
    if (!s) { sessionChecked = null; route = { name: 'signin', next: location.hash || '#/home', seg: [] }; }
    else if (s.pending) { sessionChecked = null; route = { name: 'awaiting', profile: s.pending, seg: [] }; }
    else if (s.must_change) { location.replace('#/reset'); return; } // temporary password from the admin: choose your own first
    else if (dbMode && !syncStarted) { syncStarted = true; import('./sync.js').then((m) => m.startSync()).catch(() => {}); } // progress summary for teachers
  } else if (['signin', 'login', 'request', 'access', 'awaiting'].includes(route.name) && (dbMode || store.get('session', null))) {
    const s = await check();
    if (s && !s.pending) { location.replace('#/home'); return; }
    if (s?.pending && route.name !== 'awaiting') { sessionChecked = null; route = { name: 'awaiting', profile: s.pending, seg: [] }; }
    if (!s) sessionChecked = null;
  }
  // Admin-only classes (HVAC), their glossary and the admin's writing space do not exist for anyone else
  if ((route.classId && !classVisible(route.classId)) || (route.name === 'glossary' && !classVisible('hvac'))
    || (['write', 'requests', 'articles'].includes(route.name) && store.get('session', null)?.role !== 'admin')) route = { name: 'not-found', seg: route.seg };
  // Class and subject access set by the admin (db mode; admins are never limited)
  else if (route.classId && !PUBLIC_ROUTES.has(route.name)
    && (!classAllowed(route.classId, route.streamId) || (route.subjectId && !subjectAllowed(route.classId, route.streamId, route.subjectId)))) {
    route = { name: 'locked', classId: route.classId, streamId: route.streamId, subjectId: route.subjectId, seg: [] };
  }
  const view = views[route.name] || views['not-found'];
  let result;
  try {
    result = await view(route, { store, data });
  } catch (e) {
    console.error(e);
    result = { title: 'Something went wrong', html: emptyState({ icon: 'alert', title: 'This page could not load', text: navigator.onLine ? e.message : 'You are offline and this page is not saved yet.', action: `<a class="btn btn--secondary" href="#/home">Go to Home</a>` }) };
  }
  if (seq !== renderSeq) return; // a newer navigation started while this one loaded
  for (const d of $$('#sheets dialog')) { try { d.close(); } catch { /* ignore */ } d.remove(); }
  currentCleanup?.();
  currentCleanup = null;
  // Tab / sidebar
  let tab = TAB_OF[result.tab || route.name] || result.tab || route.name;
  if (tab === 'school' && route.classId) tab = doorOf(route.classId); // a class after Class 12 sits behind Career, a language book behind the Library
  else if (tab === 'school' && route.name !== 'school') tab = toolsOf(store.settings.class);
  renderTabbar(tab);
  renderSidebar(tab, route);
  // Top bar
  topbarTitle.textContent = result.title || '';
  topbarStart.innerHTML = result.back ? `<a class="back" href="${esc(result.back)}" aria-label="Back">${icon('chevronLeft')}<span class="hide-phone">${esc(result.backLabel || 'Back')}</span></a>` : '';
  topbarEnd.innerHTML = result.actions || `<button class="icon-btn" type="button" data-search aria-label="Search">${icon('search')}</button>`;
  topbar.classList.toggle('no-large-title', !result.largeTitle);
  topbar.classList.remove('is-scrolled');
  topbar.style.setProperty('--unit', result.unitColour ? `#${result.unitColour}` : '');
  // View
  $('#app').classList.toggle('is-reading', !!result.fullscreen);
  $('#app').classList.toggle('no-topbar', !!result.noTopbar); // Home: no bar at all, its own large title and search box
  viewEl.className = 'view' + (result.wide ? ' view--wide' : '');
  viewEl.innerHTML = String(result.html || '');
  document.title = (result.title ? result.title + ' · ' : '') + 'ng';
  // Large-title shrink
  titleObserver?.disconnect();
  const sentinel = viewEl.querySelector('.title-sentinel');
  if (sentinel) {
    titleObserver = new IntersectionObserver(([en]) => topbar.classList.toggle('is-scrolled', !en.isIntersecting), { root: main, threshold: 0, rootMargin: `-${topbar.offsetHeight}px 0px 0px 0px` });
    titleObserver.observe(sentinel);
  } else {
    const onScroll = () => topbar.classList.toggle('is-scrolled', main.scrollTop > 4);
    main.addEventListener('scroll', onScroll, { passive: true });
    requestAnimationFrame(onScroll); // read scrollTop in the next frame, not straight after innerHTML (forced layout)
    currentCleanup = () => main.removeEventListener('scroll', onScroll);
  }
  const mountCleanup = await result.mount?.(viewEl);
  if (typeof mountCleanup === 'function') {
    const prev = currentCleanup;
    currentCleanup = () => { prev?.(); mountCleanup(); };
  }
  // Move focus for screen readers / keyboard users after navigation
  if (!document.activeElement || document.activeElement === document.body || viewEl.contains(document.activeElement) === false) main.focus({ preventScroll: true });
}

/* ---------- Search: chapters of every class (yours first), Library books and writers, Dictionary words ---------- */
async function openSearch() {
  const s = store.settings;
  const idx = await data.index();
  const [lib, dict, glossary, ...maps] = await Promise.all([fetch('data/library.json').then((r) => r.json()).catch(() => null), fetch('data/dictionary-index.json').then((r) => r.json()).catch(() => null),
    classVisible('hvac') ? fetch('data/glossary/hvac-index.json').then((r) => r.json()).catch(() => null) : null,
    ...Object.values(MAPS).map((m) => (classVisible(m.cls) ? fetch(m.index).then((r) => r.json()).then((d) => ({ ...m, parts: d.parts })).catch(() => null) : null))]);
  const items = [{ own: s.class === 'ai', kind: 'road', href: '#/ai', icon: 'route', colour: '1B7A43', title: 'The AI road', sub: 'Career · AI, milestone after milestone', hay: 'the ai road artificial intelligence milestone' },
    { kind: 'lib', href: '#/works', icon: 'pyramid', colour: 'A5623A', title: 'How the Great Pyramid rose', sub: 'Great Works · Egypt, layer by layer', hay: 'how the great pyramid rose great works khufu giza egypt ramp civilisation' }];
  for (const c of idx.classes) for (const st of c.streams) {
    if (!classAllowed(c.id, st.id) || !classVisible(c.id)) continue;
    const own = c.id === s.class && (streamless(c.id) || st.id === s.stream);
    for (const sub of st.subjects) {
      if (sub.status !== 'live' || !subjectAllowed(c.id, st.id, sub.id) || !sub.units) continue;
      const where = own ? `${className(c.id)} · ${sub.name}` : `${className(c.id)}${streamless(c.id) ? '' : ' ' + st.name} · ${sub.short || sub.name}`;
      for (const ch of data.allChapters(sub)) items.push({ own, kind: 'ch', href: `${routeOf(c.id, st.id, sub.id)}/${ch.id}`, lead: String(ch.number), colour: ch.unitObj.colour, title: ch.title, sub: `${where} · ${ch.unitObj.name}`, hay: `${sub.name} ${sub.short || ''} ${ch.title} ${ch.unitObj.name} ${className(c.id)}`.toLowerCase() });
    }
  }
  for (const w of lib?.works || []) { const a = lib.authors.find((x) => x.id === w.by); items.push({ kind: 'lib', href: `#/library/book/${w.id}`, icon: 'layers', colour: a?.colour || '5A3A22', title: w.title, sub: `Library · ${a?.name || w.by_name || ''}`, hay: `${w.title} ${a?.name || w.by_name || ''} ${a?.native || ''}`.toLowerCase() }); }
  for (const a of lib?.authors || []) items.push({ kind: 'lib', href: `#/library/writer/${a.id}`, icon: 'user', colour: a.colour || '5A3A22', title: a.name, sub: `Library · writer${a.native ? ' · ' + a.native : ''}`, hay: `${a.name} ${a.native || ''}`.toLowerCase() });
  for (const e of dict?.entries || []) items.push({ kind: 'word', href: `#/dictionary/${e.id}`, icon: 'book', colour: '1F5FAD', title: e.k === 'quote' ? `“${e.w}”` : e.w, sub: `Dictionary · ${e.s || ''}`, hay: `${e.w}`.toLowerCase() });
  for (const e of glossary?.entries || []) items.push({ kind: 'word', href: `#/glossary/${e.id}`, icon: 'book', colour: '0E7C86', title: e.w, sub: `HVAC glossary · ${e.s || ''}`, hay: `${e.w}`.toLowerCase() });
  for (const m of maps) for (const [id, p] of Object.entries(m?.parts || {})) items.push({ kind: 'word', href: partHref(m, id), icon: 'layers', colour: m.colour, title: p.t, sub: `${m.name}${p.in ? ` · ${m.parts[p.in].t}` : ''}`, hay: `${p.t}`.toLowerCase() });
  const panel = document.createElement('div');
  panel.innerHTML = `<input type="search" placeholder="Chapters, books, writers, words…" aria-label="Search everything" autocomplete="off"><div class="list mt-4" id="search-results"></div>`;
  const input = panel.querySelector('input');
  const results = panel.querySelector('#search-results');
  const row = (x) => `<a class="list__item has-leading" href="${esc(x.href)}"><span class="list__leading" style="--unit:#${esc(x.colour || '8795AB')}">${x.lead ? esc(x.lead) : icon(x.icon)}</span><span class="list__body"><span class="list__title">${esc(x.title)}</span><span class="list__sub">${esc(x.sub)}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`;
  const show = (q) => {
    const words = q.toLowerCase().split(/\s+/).filter(Boolean);
    let hits;
    if (!words.length) hits = items.filter((x) => x.own).slice(0, 12);
    else {
      const all = items.filter((x) => words.every((w) => x.hay.includes(w)));
      // your own class's chapters first, then Dictionary and Library, then other classes; a title that starts with the word wins inside each group
      const rank = (x) => (x.own ? 0 : x.kind === 'ch' ? 2 : 1) + (x.title.toLowerCase().startsWith(words[0]) ? 0 : 0.5);
      hits = all.sort((a, b) => rank(a) - rank(b)).slice(0, 20);
    }
    results.innerHTML = hits.length ? hits.map(row).join('') : `<div class="list__item t-2">${words.length ? 'Nothing matches' : 'Type to search every class, the Library and the Dictionary'}</div>`;
  };
  show('');
  input.addEventListener('input', () => show(input.value));
  const sheet = openSheet({ title: 'Search', content: panel });
  results.addEventListener('click', (e) => { if (e.target.closest('a')) sheet.close(); });
  input.addEventListener('keydown', (e) => { if (e.key === 'Enter') { const a = results.querySelector('a'); if (a) { sheet.close(); location.hash = a.getAttribute('href'); } } });
  setTimeout(() => input.focus(), 50);
}

document.addEventListener('click', (e) => {
  if (e.target.closest('[data-search]')) { e.preventDefault(); openSearch(); }
  const sh = e.target.closest('[data-share]');
  if (sh) { e.preventDefault(); import('./share.js').then((m) => m.share({ what: sh.dataset.share, title: sh.dataset.shareTitle || '' })); }
});
document.addEventListener('keydown', (e) => {
  const typing = /^(input|textarea|select)$/i.test(e.target.tagName) || e.target.isContentEditable;
  if (e.key === '/' && !typing && !e.metaKey && !e.ctrlKey) { e.preventDefault(); openSearch(); }
  if (e.key === 'Escape') { const d = $('dialog[open]'); if (d) d.dispatchEvent(new Event('cancel')); }
});

/* ---------- Boot ---------- */
initTheme();
initPWA();
data.index().catch(() => {}); // almost every screen needs it: start the request now, not after the view loads
const router = createRouter({ render, scroller: main });
router.start();
export { router };
