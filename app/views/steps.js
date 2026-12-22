// The chapter page as steps (status/site-trim.md, block 4): Read, then Cards, then Paper, each shown once the one before is
// finished (app/steps.js). Here: the list of steps with its milestone line, the one button at the end of Read (chapter page
// and full-screen reader), "Show everything", and the folded Admin line. Nothing is locked: every route still opens.
import { icon, esc, haptic } from '../ui.js';
import { routeFor, hindiBook } from '../data.js';
import { store } from '../store.js';
import { chapterSteps, mark, setShowAll, showAll, state } from '../steps.js';
import { memberEnd } from '../locks.js';

const WORDS = {
  en: {
    read: 'Read', cards: 'Cards', paper: 'Paper', done: 'done',
    sub: { read: (ch) => (ch.read_minutes ? `About ${ch.read_minutes} min` : 'The chapter, explained'), cards: (ch) => `${ch.cards} to go through`, paper: () => 'A few tasks with a pen' },
    first: { cards: 'Read it first. The cards come next.', paper: 'Read it first. A few tasks for paper come next.' },
    then: { cards: 'Paper comes next, a few tasks with a pen.', paper: 'This is the last step.' },
    readTo: { cards: 'I have read this · go to Cards', paper: 'I have read this · go to Paper' }, to: { cards: 'Go to Cards', paper: 'Go to Paper' }, readOnly: 'I have read this',
    all: 'Show everything', less: 'Show it step by step', more: 'More in this chapter',
  },
  hi: {
    read: 'पढ़ें', cards: 'कार्ड', paper: 'काग़ज़ पर', done: 'पूरा',
    sub: { read: (ch) => (ch.read_minutes ? `लगभग ${ch.read_minutes} मिनट` : 'पूरा अध्याय, समझाकर'), cards: (ch) => `${ch.cards} कार्ड`, paper: () => 'क़लम से कुछ काम' },
    first: { cards: 'पहले पढ़ें। कार्ड इसके बाद आएँगे।', paper: 'पहले पढ़ें। काग़ज़ के काम इसके बाद आएँगे।' },
    then: { cards: 'इसके बाद काग़ज़ पर कुछ काम।', paper: 'यह आख़िरी क़दम है।' },
    readTo: { cards: 'मैंने पढ़ लिया · अब कार्ड', paper: 'मैंने पढ़ लिया · अब काग़ज़ पर' }, to: { cards: 'कार्ड पर जाएँ', paper: 'काग़ज़ पर जाएँ' }, readOnly: 'मैंने पढ़ लिया',
    all: 'सब कुछ दिखाएँ', less: 'क़दम-क़दम दिखाएँ', more: 'इस अध्याय में और',
  },
};
export const stepWords = (sub) => WORDS[hindiBook(sub) ? 'hi' : 'en'];
const PAGE = { read: 'notes', cards: 'cards', paper: 'paper' };
const isAdmin = () => store.get('session', null)?.role === 'admin';

/** The line above the notes of a chapter not read yet: what comes after reading. */
export function firstLine(sub, ch) {
  const next = chapterSteps(sub, ch).find((s) => s !== 'read');
  return next && !state(sub, ch).read ? `<p class="t-2 t-subhead mb-4">${stepWords(sub).first[next]}</p>` : '';
}

/** The steps open now: finished ones as quiet rows with a tick, the next one as the page's one filled row. */
export function stepsList({ cls, stream, sub, unit, ch }) {
  const T = stepWords(sub), st = state(sub, ch), steps = chapterSteps(sub, ch);
  const rows = steps.filter((s) => st.open[s]).map((s) => {
    const now = s === st.next;
    return `<li><a class="step pressable${now ? ' step--now' : ''}" href="${routeFor(cls.id, stream.id, sub.id, ch.id, PAGE[s])}"${now ? ' aria-current="step"' : ''}>
      <span class="step__n${st[s] ? ' is-done' : ''}">${st[s] ? icon('check', { size: 18 }) : steps.indexOf(s) + 1}</span>
      <span class="grow"><span class="step__t">${T[s]}${st[s] ? `<span class="sr-only">, ${T.done}</span>` : ''}</span><span class="step__s">${esc(T.sub[s](ch))}</span></span>${icon('chevronRight', { size: 18, class: 'chev' })}</a></li>`;
  });
  const line = st.next === 'read' ? T.first[steps.find((s) => s !== 'read')] : st.next === steps[steps.length - 1] ? T.then.paper : T.then[st.next];
  return `<ol class="steps" style="--unit:#${unit.colour}">${rows.join('')}</ol>${st.done ? '<div data-finish></div>' : line && steps.length > 1 ? `<p class="t-2 t-footnote mt-3">${line}</p>` : ''}`;
}

const finish = (host, ctx) => import('./paper.js').then((m) => m.chapterFinish(host, ctx)).catch(() => {});
export function mountSteps(root, ctx) { const host = root.querySelector('[data-finish]'); if (host) finish(host, ctx); }

/** The end of Read: one button that finishes the step and goes on to the next one. A chapter with nothing after Read is Done
 *  here. Books read in order (app/locks.js) keep the box that opens the next chapter, once this one has been read. */
export function readEnd(host, ctx, { reader = false } = {}) {
  const { cls, stream, sub, ch } = ctx, steps = chapterSteps(sub, ch);
  if (!host || !steps.includes('read')) return;
  const T = stepWords(sub), next = steps.find((s) => s !== 'read');
  const was = !!store.tracker(`${sub.id}/${ch.id}`).L || state(sub, ch).done;
  const box = document.createElement('div'); box.className = 'read-end'; host.appendChild(box);
  if (!next && was) { finish(box, ctx); return; }
  box.innerHTML = `<button class="btn btn--block" type="button" data-read-done>${next ? (was ? T.to : T.readTo)[next] : T.readOnly}</button><div data-box></div>`;
  box.querySelector('[data-read-done]').addEventListener('click', () => {
    mark(sub, ch, 'read'); haptic('success');
    if (next) location.hash = routeFor(cls.id, stream.id, sub.id, ch.id, PAGE[next]); else finish(box, ctx);
  });
  if (next && state(sub, ch).read) memberEnd(box.querySelector('[data-box]'), ctx, { reader });
}

/** "Show everything" for this chapter, or back to one step at a time. Nothing to show once the chapter is done. */
export function showAllLink(sub, ch) {
  const key = `${sub.id}/${ch.id}`, st = state(sub, ch), T = stepWords(sub);
  if (st.done || chapterSteps(sub, ch).length < 2 || showAll(null)) return '';
  return `<p class="mt-4"><button class="btn btn--ghost btn--sm" type="button" data-showall="${esc(key)}" aria-pressed="${showAll(key)}">${showAll(key) ? T.less : T.all}</button></p>`;
}
export function mountShowAll(root) {
  root.querySelector('[data-showall]')?.addEventListener('click', (e) => {
    setShowAll(e.currentTarget.dataset.showall, e.currentTarget.getAttribute('aria-pressed') !== 'true'); haptic();
    window.dispatchEvent(new HashChangeEvent('hashchange'));
  });
}

/** The admin's tools in one folded line (admin only): `fill(root)` runs on the first open. `notes` = the rendered notes: the
 *  link cards only the admin sees (Explained on X) move out of the page into the fold, so the page is the reader's page. */
export function adminFold(host, fill, notes = null) {
  if (!host || !isAdmin()) return;
  const links = notes ? [...notes.querySelectorAll('aside.x-link, aside.admin-link')] : [];
  let det = host.querySelector(':scope > .admin-fold');
  if (!det) {
    det = document.createElement('details'); det.className = 'admin-fold';
    det.innerHTML = `<summary>${icon('lock', { size: 14 })}<span class="grow">Admin</span>${icon('chevronRight', { size: 16, class: 'chev' })}</summary><div class="admin-fold__links prose"></div><div class="admin-fold__tools"></div>`;
    host.appendChild(det);
    det.addEventListener('toggle', () => fill(det.querySelector('.admin-fold__tools')), { once: true });
  }
  det.querySelector('.admin-fold__links').append(...links);
}
