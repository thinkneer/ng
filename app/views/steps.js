// The chapter page as steps (status/site-trim.md, block 4): Read, then Cards, then Paper, each shown once the one before is
// finished (app/steps.js). Here: the list of steps with its milestone line, the one button at the end of Read (chapter page
// and full-screen reader), "Show everything", the Extras, and the folded Admin line. Nothing is locked: every route still opens.
import { icon, esc, haptic } from '../ui.js';
import { data, routeFor, className, depthFirst, hindiBook } from '../data.js';
import { store } from '../store.js';
import { chapterSteps, glance, mark, setShowAll, showAll, state } from '../steps.js';
import { locked, memberEnd } from '../locks.js';

const WORDS = {
  en: {
    read: 'Read', cards: 'Cards', paper: 'Paper', done: 'done',
    sub: { read: (ch) => (ch.read_minutes ? `About ${ch.read_minutes} min` : 'The chapter, explained'), cards: (ch) => `${ch.cards} to go through`, paper: () => 'A few tasks with a pen' },
    first: { cards: 'Read it first. The cards come next.', paper: 'Read it first. A few tasks for paper come next.' },
    then: { cards: 'Paper comes next, a few tasks with a pen.', paper: 'This is the last step.' },
    readTo: { cards: 'I have read this · go to Cards', paper: 'I have read this · go to Paper' }, to: { cards: 'Go to Cards', paper: 'Go to Paper' }, readOnly: 'I have read this',
    all: 'Show everything', less: 'Show it step by step', more: 'More in this chapter',
    marks: { new: 'not started', doing: 'in progress', done: 'done', lock: 'opens in its turn' }, nDone: (n) => (n === 1 ? '1 chapter done' : `${n} chapters done`),
    extras: 'Extras', story: 'True story', ideas: 'Big ideas', guide: 'Timeline guide', ideasSub: 'Where these ideas came from', sheets: 'Sheets', sheetsSub: 'To work out by hand', links: 'Links', nLinks: (n) => `${n} to read outside ng`, share: 'Share', shareSub: 'Send to a friend',
  },
  hi: {
    read: 'पढ़ें', cards: 'कार्ड', paper: 'काग़ज़ पर', done: 'पूरा',
    sub: { read: (ch) => (ch.read_minutes ? `लगभग ${ch.read_minutes} मिनट` : 'पूरा अध्याय, समझाकर'), cards: (ch) => `${ch.cards} कार्ड`, paper: () => 'क़लम से कुछ काम' },
    first: { cards: 'पहले पढ़ें। कार्ड इसके बाद आएँगे।', paper: 'पहले पढ़ें। काग़ज़ के काम इसके बाद आएँगे।' },
    then: { cards: 'इसके बाद काग़ज़ पर कुछ काम।', paper: 'यह आख़िरी क़दम है।' },
    readTo: { cards: 'मैंने पढ़ लिया · अब कार्ड', paper: 'मैंने पढ़ लिया · अब काग़ज़ पर' }, to: { cards: 'कार्ड पर जाएँ', paper: 'काग़ज़ पर जाएँ' }, readOnly: 'मैंने पढ़ लिया',
    all: 'सब कुछ दिखाएँ', less: 'क़दम-क़दम दिखाएँ', more: 'इस अध्याय में और',
    marks: { new: 'अभी शुरू नहीं', doing: 'चल रहा है', done: 'पूरा', lock: 'अपनी बारी पर खुलेगा' }, nDone: (n) => `${n} पाठ पूरे`,
    extras: 'और भी', story: 'सच्ची कहानी', ideas: 'बड़े विचार', guide: 'समयरेखा', ideasSub: 'ये विचार कहाँ से आए', sheets: 'शीट', sheetsSub: 'हाथ से हल करने के लिए', links: 'लिंक', nLinks: (n) => `${n} बाहर के पन्ने`, share: 'भेजें', shareSub: 'किसी दोस्त को',
  },
};
export const stepWords = (sub) => WORDS[hindiBook(sub) ? 'hi' : 'en'];
const PAGE = { read: 'notes', cards: 'cards', paper: 'paper' };
const isAdmin = () => store.get('session', null)?.role === 'admin';

/** A chapter list (block 6): the number, the name and one mark. Done chapters fold into one line that opens on a tap.
 *  `list` = [{ ch, unit }] in the order to show. */
export function chapterRows({ cls, stream, sub }, list) {
  if (!list.length) return '';
  const T = stepWords(sub), p = store.progress(), done = [], open = [];
  for (const { ch, unit } of list) {
    const shut = locked(cls, sub, ch), at = shut ? 'lock' : glance(sub, ch, p);
    const mark = shut ? icon('lock', { size: 16 }) : `<span class="ch-mark ch-mark--${at}">${at === 'done' ? icon('check', { size: 18 }) : ''}</span>`;
    (at === 'done' ? done : open).push(`<a class="list__item has-leading pressable${shut ? ' is-locked' : ''}" href="${routeFor(cls.id, stream.id, sub.id, ch.id)}" data-ch="${esc(ch.id)}" style="--unit:#${unit.colour || sub.colour || '7A8699'}">
      <span class="list__leading">${esc(String(ch.number ?? ''))}</span><span class="list__body"><span class="list__title">${esc(ch.title)}</span></span>
      <span class="list__trailing">${mark}<span class="sr-only">${T.marks[at]}</span></span></a>`);
  }
  return `${done.length ? `<details class="done-fold"><summary><span class="ch-mark ch-mark--done">${icon('check', { size: 18 })}</span><span class="grow">${T.nDone(done.length)}</span>${icon('chevronRight', { size: 16, class: 'chev' })}</summary><div class="list">${done.join('')}</div></details>` : ''}${open.length ? `<div class="list">${open.join('')}</div>` : ''}`;
}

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
  if (!next && was) { finish(box, { ...ctx, away: reader }); return; }
  box.innerHTML = `<button class="btn btn--block" type="button" data-read-done>${next ? (was ? T.to : T.readTo)[next] : T.readOnly}</button><div data-box></div>`;
  box.querySelector('[data-read-done]').addEventListener('click', () => {
    mark(sub, ch, 'read'); haptic('success');
    if (next) location.hash = routeFor(cls.id, stream.id, sub.id, ch.id, PAGE[next]);
    else if (reader) finish(box, { ...ctx, away: true });
    else { const base = routeFor(cls.id, stream.id, sub.id, ch.id); if (location.hash === base) window.dispatchEvent(new HashChangeEvent('hashchange')); else location.hash = base; } // the chapter page, now with its Extras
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

/* ---------- Extras (block 5): shown at the end of the chapter once it is Done, or with "Show everything" ---------- */
/** A small tile: a link, or a button when there is no href. */
export const chTile = (href, ic, title, line, unit, extra = '') => `<${href ? `a href="${href}"` : 'button type="button"'} class="tool pressable" style="--unit:#${unit.colour}" ${extra}><span class="tool__ic">${icon(ic, { size: 18 })}</span><span class="tool__txt"><span class="tool__t">${title}</span><span class="tool__s">${line}</span></span></${href ? 'a' : 'button'}>`;

/** Does the chapter have a story, a timeline or sheets to go on to? (Links and Share alone are not worth a line.) */
export const hasExtras = (sub, ch) => !!(sub.timeline || ch.items?.sheets || (sub.stories || []).some((s) => s.chapter === ch.id));
/** True stories, Big ideas, sheets, outside links and Share, at the end of the chapter page and of Read. */
export function extras(host, ctx) {
  const { cls, stream, sub, ch, unit } = ctx, T = stepWords(sub);
  if (!host || !chapterSteps(sub, ch).length || !state(sub, ch).open.extras) return;
  const r = (t) => routeFor(cls.id, stream.id, sub.id, ch.id, t);
  const stories = (sub.stories || []).filter((s) => s.chapter === ch.id);
  const box = document.createElement('section'); box.className = 'extras mt-6'; box.id = 'extras';
  box.innerHTML = `<h2 class="t-headline">${T.extras}</h2><div class="tools">${[
    ...stories.map((s) => chTile(`${r('read')}/${esc(s.id)}`, 'book', T.story, esc(s.title), unit)),
    sub.timeline ? chTile(`${routeFor(cls.id, stream.id, sub.id, 'timeline')}/${ch.id}`, 'clock', depthFirst(cls.id) && !sub.roadmap ? T.guide : T.ideas, T.ideasSub, unit) : '',
    ch.items?.sheets ? chTile(r('sheets'), 'paper', T.sheets, T.sheetsSub, unit) : '',
    '<span data-linksbtn hidden></span>',
    chTile(null, 'share', T.share, T.shareSub, unit, `data-share="page" data-share-title="${esc(`Ch ${ch.number} · ${ch.title} (${sub.name}, ${className(cls.id)})`)}"`),
  ].join('')}</div>`;
  host.appendChild(box);
  if (ch.items?.notes) data.notes(sub, ch.id).then((src) => linksTile(box, outsideLinks(src), T, unit)).catch(() => {});
}

const siteOf = (u) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return ''; } };
/** Every outside link of a chapter's notes, read from the Markdown: once each, in order, without the blocks (videos stay in
 *  Read) and without the link cards only the admin sees (they sit in the Admin fold). → [{ href, title, sub }] */
export function outsideLinks(src) {
  const text = String(src || '').replace(/^```[\s\S]*?^```/gm, '').replace(/<!--[\s\S]*?-->/g, '').replace(/<aside class="[^"]*\b(?:x-link|admin-link)\b[\s\S]*?<\/aside>/g, '');
  const plain = (s) => s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/[*_`]/g, '').replace(/\s+/g, ' ').trim();
  const seen = new Set(), out = [];
  for (const m of text.matchAll(/(?<!!)\[([^\]]*)\]\((https?:\/\/(?:[^\s()]|\([^\s()]*\))+)[^)]*\)|<a\b[^>]*?href="(https?:\/\/[^"]+)"[^>]*>([\s\S]*?)<\/a>/g)) {
    const href = (m[2] || m[3]).replace(/&amp;/g, '&');
    if (seen.has(href)) continue;
    seen.add(href);
    const site = siteOf(href), title = plain(m[1] ?? m[4]) || site;
    // the card a link sits in names it: "Read the lecture", "Side note" …
    const card = text.lastIndexOf('<aside', m.index), kind = card > text.lastIndexOf('</aside>', m.index) ? plain(text.slice(card, m.index).match(/<b[^>]*>([\s\S]*?)<\/b>/)?.[1] || '').replace(/:$/, '') : '';
    out.push({ href, title, sub: [kind && kind !== title ? kind : '', site !== title ? site : ''].filter(Boolean).join(' · ') });
  }
  return out;
}
function linksTile(box, links, T, unit) {
  const slot = box.querySelector('[data-linksbtn]');
  if (!links.length) { slot.remove(); return; }
  slot.outerHTML = chTile(null, 'external', T.links, T.nLinks(links.length), unit, 'data-links aria-expanded="false" aria-controls="ch-links"');
  box.insertAdjacentHTML('beforeend', `<div class="ch-links list" id="ch-links" hidden>${links.map((l) => `<a class="list__item pressable" href="${esc(l.href)}" target="_blank" rel="noopener noreferrer"><span class="list__body"><span class="list__title">${esc(l.title)}</span><span class="list__sub">${esc(l.sub)}</span></span><span class="list__trailing">${icon('external', { class: 'chev' })}</span></a>`).join('')}</div>`);
  const btn = box.querySelector('[data-links]'), list = box.querySelector('#ch-links');
  btn.addEventListener('click', () => { list.hidden = !list.hidden; btn.setAttribute('aria-expanded', String(!list.hidden)); haptic(); });
}

/** Read without its true stories until the extras are open. A story stays in its place when a link leads to it (`jump` = its
 *  id) or when the reader has highlighted words in it. Hidden, not removed: highlights near it keep their anchors. */
export function foldStories(node, { sub, ch }, jump = null) {
  if (state(sub, ch).open.extras) return;
  const marked = Object.values(store.progress().highlights?.[`${sub.id}/${ch.id}/notes`] || {});
  for (const s of node.querySelectorAll('aside.discovery--story')) if (s.id !== jump && !marked.some((h) => s.textContent.includes(h.exact))) s.hidden = true;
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
