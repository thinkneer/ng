// Read in order (admin decision, 19 Dec 2026): the books after Class 12 (AI, Feynman, HVAC) and the Library's whole
// books (Alice) open one chapter at a time. A member unlocks the next chapter at the end of the one they have read,
// at most 2 unlocks in any 4 hours, so the app is read, not wandered. NCERT classes never lock (Niyaz: "we want
// available data at all times for all"). Admins and teachers are never locked; chapters already read stay open;
// nobody's progress is reset: a chapter the member has opened before (reading position, ticks, highlights) counts
// as read the first time the lock is worked out. Saved on this device under the nickname.
import { store } from './store.js';
import { data, routeFor } from './data.js';
import { esc, icon, toast, haptic } from './ui.js';
import { state as stepsOf } from './steps.js';

export const LOCKED_CLASSES = ['ai', 'feynman', 'hvac', 'economics'];
export const PER_WINDOW = 2;
export const WINDOW_MS = 4 * 3600 * 1000;

function exempt() { const s = store.get('session', null) || {}; return s.role === 'admin' || s.role === 'teacher'; }
/** Does this book read in order for this member? */
export function inOrder(cls) { return LOCKED_CLASSES.includes(String(cls?.id ?? cls)) && !exempt(); }
const key = (bookKey) => `unlock.${store.nickname}.${bookKey}`;
const recent = (st, now = Date.now()) => (st.at || []).filter((t) => now - t < WINDOW_MS);

/** Was this chapter opened before the locks came (reading position, ticks or highlights)? */
function touched(sub, ch) {
  const k = `${sub.id}/${ch.id}`;
  if (store.get(`reader.pos.${k}`, null) != null) return true;
  const p = store.progress();
  const tr = p.tracker?.[k];
  if (tr && Object.keys(tr).length) return true;
  return Object.keys(p.highlights || {}).some((l) => l.startsWith(`${k}/`) && Object.keys(p.highlights[l] || {}).length);
}

/** State for a list of chapter-like items: { n } = how many are open, counted from the first. */
function state(bookKey, seed) {
  let st = store.get(key(bookKey), null);
  if (!st) { st = { n: Math.max(1, seed()), at: [] }; store.set(key(bookKey), st); }
  return st;
}

/* ---------- subjects (AI, Feynman, HVAC) ---------- */
const order = (sub) => data.bookOrder(sub);
function subState(sub) {
  return state(sub.id, () => { const o = order(sub); let last = -1; o.forEach((c, i) => { if (touched(sub, c)) last = i; }); return last + 1; });
}
/** Is this chapter still locked for this member? */
export function locked(cls, sub, ch) {
  if (!inOrder(cls)) return false;
  const i = order(sub).findIndex((c) => c.id === ch.id);
  return i >= subState(sub).n;
}
/** The last open chapter (where the member is). */
export function current(sub) { const o = order(sub); return o[Math.min(subState(sub).n, o.length) - 1] || o[0]; }
/** What the end of `ch` offers: null (not the last open one) or { next, ready, wait } (wait = ms until an unlock is free). */
export function nextFor(cls, sub, ch) {
  if (!inOrder(cls)) return null;
  const o = order(sub), st = subState(sub), i = o.findIndex((c) => c.id === ch.id);
  if (i !== st.n - 1 || i >= o.length - 1) return null;
  const next = o[i + 1];
  return { next, ready: data.chapterReady(next), wait: waitFor(st) };
}
export function unlockNext(sub) { return bump(sub.id, subState(sub)); }

/* ---------- Library whole books (Alice): chapters = the ## sections of fulltext.md ---------- */
const libSt = (id, count) => state(`library/${id}`, () => {
  const f = Number(store.get(`reader.pos.library/${id}`, 0)) || 0; // read before the locks came: keep that much open
  return Math.ceil(f * (count || 1));
});
/** How many chapters of a Library book are open (Infinity when it does not lock for this member). */
export function libOpen(id, count) { return !exempt() ? libSt(id, count).n : Infinity; }
export function libWait(id, count) { return waitFor(libSt(id, count)); }
export function libUnlock(id, count) { return bump(`library/${id}`, libSt(id, count)); }

function waitFor(st) { const r = recent(st); return r.length < PER_WINDOW ? 0 : Math.max(0, Math.min(...r) + WINDOW_MS - Date.now()); }
function bump(bookKey, st) {
  if (waitFor(st)) return false;
  const next = { n: st.n + 1, at: [...recent(st), Date.now()] };
  store.set(key(bookKey), next);
  return true;
}
/** "2:40 pm" when the next unlock is free. */
export const freeAt = (wait) => new Date(Date.now() + wait).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' });

/* ---------- what the member sees ---------- */
const box = (inner) => `<section class="req card lock-box" aria-label="Next chapter"><p class="req__k">${icon('lock', { size: 14 })} Read in order</p>${inner}</section>`;
const rule = `You can open ${PER_WINDOW} new chapters every 4 hours, so each one gets read.`;

/** End of the last open chapter: "I've read this, open the next chapter" (or when it can open, or that it is being written). */
export function memberEnd(host, { cls, stream, sub, ch }, { reader = false } = {}) {
  const f = nextFor(cls, sub, ch);
  if (!host || !f) return;
  const { next, ready, wait } = f;
  const href = routeFor(cls.id, stream.id, sub.id, next.id, reader ? 'read' : null), done = stepsOf(sub, ch).done; // done: no need to ask whether it was read
  host.innerHTML = box(!ready
    ? `<p class="t-headline" role="heading" aria-level="2">Next: Ch ${esc(String(next.number))} · ${esc(next.title)}</p><p class="t-footnote t-2 mt-1">It is being written. It opens here once it is ready.</p>`
    : wait
      ? `<p class="t-headline" role="heading" aria-level="2">Next: Ch ${esc(String(next.number))} · ${esc(next.title)}</p><p class="t-footnote t-2 mt-1">${rule} The next one opens at <b>${freeAt(wait)}</b>. Till then: close the phone and write this chapter's ideas from memory on paper.</p>`
      : `<p class="t-headline" role="heading" aria-level="2">${done ? 'Next:' : 'Read it all? Open'} Ch ${esc(String(next.number))}</p><p class="t-footnote t-2 mt-1">${esc(next.title)}. ${rule}</p><div class="row mt-3"><button class="btn btn--unit btn--sm" type="button" data-unlock>${done ? 'Open the next chapter' : 'I have read this · open the next chapter'}</button></div>`);
  host.querySelector('[data-unlock]')?.addEventListener('click', () => {
    if (!unlockNext(sub)) { toast(`${PER_WINDOW} chapters already opened in the last 4 hours`); return; }
    haptic('success'); toast(`Ch ${next.number} is open`); location.hash = href;
  });
}

/** The page for a chapter that is still locked. */
export function lockedPage({ cls, stream, sub, ch }) {
  const cur = current(sub);
  return box(`<p class="t-headline" role="heading" aria-level="2">Ch ${esc(String(ch.number))} opens in its turn</p>
    <p class="t-footnote t-2 mt-1">This book is read in order. Finish <b>Ch ${esc(String(cur.number))} · ${esc(cur.title)}</b>, then open the next chapter at its end. ${rule}</p>
    <div class="row mt-3"><a class="btn btn--unit btn--sm" href="${routeFor(cls.id, stream.id, sub.id, cur.id)}">Go to Ch ${esc(String(cur.number))}</a></div>`);
}

/** A whole Library book (5 or more "## Chapter …" sections, like Alice) read in order: the chapters not opened yet are
 *  taken out of the page and a box at the cut opens the next one. Short pieces (Parts, one sitting) never lock. */
export function libChapters(root, id, title) {
  const chs = [...root.querySelectorAll('h2')].filter((h) => /^chapter\b/i.test(h.textContent.trim()));
  if (chs.length < 5) return;
  const open = libOpen(id, chs.length);
  if (open >= chs.length) return;
  const cut = chs[open];
  for (let x = cut; x;) { const nx = x.nextSibling; x.remove(); x = nx; }
  const wait = libWait(id, chs.length);
  const name = cut.textContent.trim();
  const host = document.createElement('div'); host.className = 'req-end';
  host.innerHTML = box(wait
    ? `<p class="t-headline lock-box__h" role="heading" aria-level="2">Next: ${esc(name)}</p><p class="t-footnote t-2 mt-1">${rule} The next one opens at <b>${freeAt(wait)}</b>.</p>`
    : `<p class="t-headline lock-box__h" role="heading" aria-level="2">Read it all? Open ${esc(name)}</p><p class="t-footnote t-2 mt-1">${esc(title)} is read a chapter at a time. ${rule}</p><div class="row mt-3"><button class="btn btn--unit btn--sm" type="button" data-unlock>I have read this · open the next chapter</button></div>`);
  root.appendChild(host);
  host.querySelector('[data-unlock]')?.addEventListener('click', () => {
    if (!libUnlock(id, chs.length)) { toast(`${PER_WINDOW} chapters already opened in the last 4 hours`); return; }
    haptic('success'); toast(`${name} is open`); window.dispatchEvent(new HashChangeEvent('hashchange'));
  });
}
