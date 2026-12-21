// Dictionary: every word and term linked from the notes, for all classes and subjects, in one book.
// Routes: #/dictionary (search, A–Z, filter by kind) · #/dictionary/<id> (one entry, all its meanings, where it appears)
// The HVAC glossary (#/glossary[/<id>], admin only; main.js turns it into "not found" for everyone else) uses the same pages.
import { html, raw, esc, icon, largeTitle, emptyState, listItem } from '../ui.js';
import { className } from '../data.js';
import { getIndex, getEntry, entryHtml, KINDS, subjectName, BOOKS } from '../dictionary.js';

export const dictionary = (route) => wordBook(route, 'dictionary');
export const glossary = (route) => wordBook(route, 'hvac');

async function wordBook(route, book) {
  const B = BOOKS[book];
  if (route.sub) return entryPage(route.sub, book);
  const all = await getIndex(book).catch(() => null);
  if (!all) return { title: B.title, html: emptyState({ icon: 'book', title: `The ${B.title} could not load`, text: navigator.onLine ? 'Please try again in a moment.' : `You are offline. Open the ${B.title} once while online and it will work offline after that.` }) };
  const kinds = Object.keys(KINDS).filter((k) => all.some((e) => e.k === k));
  const intro = book === 'hvac'
    ? 'Every term you can tap in the HVAC books, with its meaning in field and design terms and where it appears. Only you see this glossary. Write the terms you keep forgetting on a card with a sketch or a number from a real job.'
    : 'Every word you can tap in the notes, with its meaning, an example and where it appears, plus great lines from the books you read. Write new words in your notebook and use five of them in sentences each week; open your next article or speech with a great line.';
  return {
    title: B.title, largeTitle: true,
    html: html`${largeTitle(B.title, { eyebrow: book === 'hvac' ? `${all.length} terms · HVAC books` : `${all.length} words, terms and great lines · every class` })}
      <p class="t-2 mb-4">${intro}</p>
      ${book === 'dictionary' ? raw('<div data-wotd></div>') : ''}
      <label class="dict-search"><span class="sr-only">Search the ${B.title}</span>${raw(icon('search'))}<input type="search" placeholder="Search a word or meaning" autocomplete="off" autocapitalize="none" spellcheck="false" data-q></label>
      <div class="chips chips--scroll dict-chips mt-2 mb-4" role="group" aria-label="Filter by kind">
        <button class="chip" type="button" aria-pressed="true" data-k="">All</button>
        ${kinds.map((k) => raw(`<button class="chip" type="button" aria-pressed="false" data-k="${k}">${esc(KINDS[k])}</button>`))}
      </div>
      <div data-list></div>`,
    mount(el) {
      const q = el.querySelector('[data-q]');
      const listEl = el.querySelector('[data-list]');
      let kind = '';
      const draw = () => {
        const term = q.value.trim().toLowerCase();
        const hits = all.filter((e) => (!kind || e.k === kind) && (!term || [e.w, e.s, e.by, e.from, ...(e.y || [])].some((x) => x && x.toLowerCase().includes(term))));
        hits.sort((a, b) => (term ? (b.w.toLowerCase().startsWith(term) - a.w.toLowerCase().startsWith(term)) : 0) || a.w.localeCompare(b.w, 'en', { sensitivity: 'base' }));
        if (!hits.length) { listEl.innerHTML = `<p class="t-2">No word matches "${esc(q.value)}" yet.</p>`; return; }
        let last = '';
        listEl.innerHTML = hits.map((e) => {
          const l = term ? '' : e.w[0].toUpperCase();
          const head = l && l !== last ? `${last ? '</div>' : ''}<div class="list__header">${esc(l)}</div><div class="list">` : '';
          if (l) last = l;
          return head + listItem({ href: `${B.route}/${e.id}`, title: e.k === 'quote' ? `“${e.w}”` : e.w, sub: e.k === 'quote' ? `${esc(KINDS.quote)} · ${esc(e.by || '')}, ${esc(e.from || '')}` : `${esc(KINDS[e.k] || '')} · ${esc(e.s)}` });
        }).join('') + (term ? '' : '</div>');
        if (term) listEl.innerHTML = `<div class="list">${listEl.innerHTML}</div>`;
      };
      q.addEventListener('input', draw);
      const wotd = el.querySelector('[data-wotd]');
      if (wotd) wordOfTheDay(all).then((h) => { wotd.innerHTML = h; }).catch(() => {});
      el.querySelector('[role="group"]').addEventListener('click', (ev) => {
        const b = ev.target.closest('[data-k]'); if (!b) return;
        kind = b.dataset.k;
        for (const c of el.querySelectorAll('[data-k]')) c.setAttribute('aria-pressed', String(c === b));
        draw();
      });
      draw();
    },
  };
}

/** Word of the day: the same word for everyone on a calendar day, from the words, phrases and idioms that have a word story. */
async function wordOfTheDay(all) {
  const pool = all.filter((e) => e.o && ['word', 'phrase', 'idiom'].includes(e.k));
  if (!pool.length) return '';
  const d = new Date();
  const day = Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
  const pick = pool[(day * 7919) % pool.length];
  const e = await getEntry(pick.id);
  if (!e) return '';
  return `<a class="card dict-wotd" href="#/dictionary/${esc(e.id)}">
    <span class="dict-wotd__k">Word of the day</span>
    <span class="dict-wotd__w">${esc(e.word)}</span>
    <span class="dict-wotd__s">${esc(e.short)}</span>
    ${e.origin ? `<span class="dict-wotd__o">${esc(e.origin)}</span>` : ''}
    <span class="dict-wotd__p">On paper: write it in a sentence about your own day.</span>
  </a>`;
}

async function entryPage(id, book) {
  const B = BOOKS[book];
  const [e, all] = await Promise.all([getEntry(id, book).catch(() => null), getIndex(book).catch(() => [])]);
  if (!e) return { title: B.title, back: B.route, backLabel: B.title, html: emptyState({ icon: 'book', title: 'Word not found', text: navigator.onLine ? `This word is not in the ${B.title} yet.` : 'You are offline and this word is not saved yet.', action: `<a class="btn btn--secondary" href="${B.route}">Open the ${B.title}</a>` }) };
  const meta = all.find((x) => x.id === id) || {};
  const byId = new Map(all.map((x) => [x.id, x]));
  const related = (e.related || []).map((r) => byId.get(r)).filter(Boolean);
  const byWord = new Map(all.filter((x) => x.k !== 'quote').map((x) => [x.w.toLowerCase(), x.id]));
  const link = (w) => { const hit = byWord.get(String(w).toLowerCase()); return hit && hit !== id ? `${B.route}/${hit}` : null; };
  return {
    title: e.kind === 'quote' ? 'Great line' : e.word, back: B.route, backLabel: B.title,
    html: html`<div class="card dict-page">${raw(entryHtml(e, { full: true, link }))}</div>
      ${meta.seen?.length ? html`<div class="list__header">In the notes</div><div class="list">${meta.seen.map((s) => listItem({ href: s.r, title: s.t, sub: `${esc(className(s.c))} · ${esc(subjectName(s.s))}` }))}</div>` : ''}
      ${related.length ? html`<div class="list__header">Related</div><div class="chips">${related.map((r) => raw(`<a class="chip chip--outline" href="${B.route}/${esc(r.id)}">${esc(r.w)}</a>`))}</div>` : ''}
      <p class="t-footnote t-3 mt-6">${book === 'hvac' ? 'Our own definitions. On paper: write the term, a one-line meaning and where you met it on site.' : 'Our own definitions and examples. On paper: write the word, its meaning and a sentence of your own.'}</p>`,
  };
}
