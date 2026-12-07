// Dictionary: every word and term linked from the notes, for all classes and subjects, in one book.
// Routes: #/dictionary (search, A–Z, filter by kind) · #/dictionary/<id> (one entry, all its meanings, where it appears)
import { html, raw, esc, icon, largeTitle, emptyState, listItem } from '../ui.js';
import { className } from '../data.js';
import { getIndex, getEntry, entryHtml, KINDS, subjectName } from '../dictionary.js';

export async function dictionary(route) {
  if (route.sub) return entryPage(route.sub);
  const all = await getIndex().catch(() => null);
  if (!all) return { title: 'Dictionary', html: emptyState({ icon: 'book', title: 'The Dictionary could not load', text: navigator.onLine ? 'Please try again in a moment.' : 'You are offline. Open the Dictionary once while online and it will work offline after that.' }) };
  const kinds = Object.keys(KINDS).filter((k) => all.some((e) => e.k === k));
  return {
    title: 'Dictionary', largeTitle: true,
    html: html`${largeTitle('Dictionary', { eyebrow: `${all.length} words, terms and great lines · every class` })}
      <p class="t-2 mb-4">Every word you can tap in the notes, with its meaning, an example and where it appears, plus great lines from the books you read. Write new words in your notebook and use five of them in sentences each week; open your next article or speech with a great line.</p>
      <label class="dict-search"><span class="sr-only">Search the Dictionary</span>${raw(icon('search'))}<input type="search" placeholder="Search a word or meaning" autocomplete="off" autocapitalize="none" spellcheck="false" data-q></label>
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
        const hits = all.filter((e) => (!kind || e.k === kind) && (!term || [e.w, e.s, e.by, e.from].some((x) => x && x.toLowerCase().includes(term))));
        hits.sort((a, b) => (term ? (b.w.toLowerCase().startsWith(term) - a.w.toLowerCase().startsWith(term)) : 0) || a.w.localeCompare(b.w, 'en', { sensitivity: 'base' }));
        if (!hits.length) { listEl.innerHTML = `<p class="t-2">No word matches "${esc(q.value)}" yet.</p>`; return; }
        let last = '';
        listEl.innerHTML = hits.map((e) => {
          const l = term ? '' : e.w[0].toUpperCase();
          const head = l && l !== last ? `${last ? '</div>' : ''}<div class="list__header">${esc(l)}</div><div class="list">` : '';
          if (l) last = l;
          return head + listItem({ href: `#/dictionary/${e.id}`, title: e.k === 'quote' ? `“${e.w}”` : e.w, sub: e.k === 'quote' ? `${esc(KINDS.quote)} · ${esc(e.by || '')}, ${esc(e.from || '')}` : `${esc(KINDS[e.k] || '')} · ${esc(e.s)}` });
        }).join('') + (term ? '' : '</div>');
        if (term) listEl.innerHTML = `<div class="list">${listEl.innerHTML}</div>`;
      };
      q.addEventListener('input', draw);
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

async function entryPage(id) {
  const [e, all] = await Promise.all([getEntry(id).catch(() => null), getIndex().catch(() => [])]);
  if (!e) return { title: 'Dictionary', back: '#/dictionary', backLabel: 'Dictionary', html: emptyState({ icon: 'book', title: 'Word not found', text: navigator.onLine ? 'This word is not in the Dictionary yet.' : 'You are offline and this word is not saved yet.', action: '<a class="btn btn--secondary" href="#/dictionary">Open the Dictionary</a>' }) };
  const meta = all.find((x) => x.id === id) || {};
  const byId = new Map(all.map((x) => [x.id, x]));
  const related = (e.related || []).map((r) => byId.get(r)).filter(Boolean);
  return {
    title: e.kind === 'quote' ? 'Great line' : e.word, back: '#/dictionary', backLabel: 'Dictionary',
    html: html`<div class="card dict-page">${raw(entryHtml(e, { full: true }))}</div>
      ${meta.seen?.length ? html`<div class="list__header">In the notes</div><div class="list">${meta.seen.map((s) => listItem({ href: s.r, title: s.t, sub: `${esc(className(s.c))} · ${esc(subjectName(s.s))}` }))}</div>` : ''}
      ${related.length ? html`<div class="list__header">Related</div><div class="chips">${related.map((r) => raw(`<a class="chip chip--outline" href="#/dictionary/${esc(r.id)}">${esc(r.w)}</a>`))}</div>` : ''}
      <p class="t-footnote t-3 mt-6">Our own definitions and examples. On paper: write the word, its meaning and a sentence of your own.</p>`,
  };
}
