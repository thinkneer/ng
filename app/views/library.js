// Library: English and Hindi shelves (Class 9–12 and Beyond school), writers with bios, and the full text of free works.
// Routes: #/library · #/library/book/<id> · #/library/writer/<id> · #/library/read/<id> (full-screen reader)
// Data: data/library.json (CLAUDE.md §4g). A work's full text lives in its chapter (chapter.json → full_text) or in
// content/library/<id>/fulltext.md. Copyright is worked out here from the years, so a work frees itself on 1 January.
import { html, raw, esc, icon, largeTitle, emptyState, ensureCss } from '../ui.js';
import { store } from '../store.js';

let LIB = null;
const load = () => (LIB ||= fetch('data/library.json', { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).then((d) => {
  d.authorById = new Map(d.authors.map((a) => [a.id, a]));
  d.workById = new Map(d.works.map((w) => [w.id, w]));
  return d;
}).catch((e) => { LIB = null; throw e; }));

const T = {
  en: { lang: 'English', writers: 'Poets and writers', works: 'Works', read: 'Read the full text', notes: 'Study notes for this chapter', free: 'Free to read', soon: 'Free to read: the full text is being added.', by: 'by', shelf: 'On the shelves' },
  hi: { lang: 'हिन्दी', writers: 'कवि और लेखक', works: 'रचनाएँ', read: 'पूरा पाठ पढ़ें', notes: 'इस पाठ के नोट्स', free: 'पढ़ने के लिए मुक्त', soon: 'मुक्त रचना: पूरा पाठ जल्द जोड़ा जाएगा।', by: '', shelf: 'किन अलमारियों में' },
};
const KIND = {
  en: { poem: 'Poem', story: 'Story', stories: 'Stories', novel: 'Novel', play: 'Play', essay: 'Essay', memoir: 'Memoir', history: 'History', interview: 'Interview', letter: 'Letter', travel: 'Travel', epic: 'Epic' },
  hi: { poem: 'कविता', story: 'कहानी', stories: 'कहानियाँ', novel: 'उपन्यास', play: 'नाटक', essay: 'निबंध', memoir: 'संस्मरण', history: 'इतिहास', interview: 'साक्षात्कार', letter: 'पत्र', travel: 'यात्रा-वृत्तांत', epic: 'महाकाव्य' },
};

/** Is this work free to show in full? India: 60 years after the author's (and translator's) death; US: 95 years after publication. */
export function rights(w, lib) {
  const a = w.by ? lib.authorById.get(w.by) : null;
  const year = new Date().getFullYear();
  if (w.rights === 'unknown') return { free: false, why: 'Its source and date are not clear, so we treat it as in copyright.' };
  if (w.rights === 'translation') return { free: false, why: 'The original may be old, but the English version used in class is a modern translation, which is in copyright.' };
  const died = a ? a.died : w.died;
  if (died === null || (died === undefined && w.by_name && !w.year)) return { free: false, why: 'The writer is living or recent, so the work is in copyright.' };
  const india = Math.max(died != null ? died + 61 : 0, w.t_died ? w.t_died + 61 : 0);
  const pub = w.t_year || w.year;
  const us = pub ? pub + 96 : (died != null && died < 1930 ? 0 : Infinity);
  const from = Math.max(india, us);
  if (from <= year) return { free: true };
  if (from === Infinity) return { free: false, why: 'In copyright.' };
  const parts = [];
  if (india > year) parts.push(`in India until the end of ${india - 1}`);
  if (us > year) parts.push(us === Infinity ? 'in the US' : `in the US (where this site is served) until the end of ${us - 1}`);
  return { free: false, from, why: `In copyright ${parts.join(' and ')}.${from !== Infinity ? ` It can be read in full here from 1 January ${from}.` : ''}` };
}

const initials = (name) => name.replace(/['‘’"]/g, '').split(/[\s.]+/).filter(Boolean).map((p) => p[0]).slice(0, 2).join('').toUpperCase();
const years = (a) => `${a.born < 1500 ? 'c. ' : ''}${a.born}–${a.died == null ? '' : a.died}`;
const authorName = (w, lib) => (w.by ? lib.authorById.get(w.by)?.name : w.by_name) || '';
const colourOf = (w, lib) => (w.by && lib.authorById.get(w.by)?.colour) || (w.lang === 'hi' ? '8D5524' : '34495E');
const hasText = (w) => !!w.text;
const textHref = (w) => (w.chapter && !w.full_text ? `${w.chapter}/text` : `#/library/read/${w.id}`);
const linked = (w) => hasText(w) || !!w.chapter;

function bookCover(w, lib, { big = false } = {}) {
  const r = rights(w, lib);
  const badge = hasText(w) ? `<span class="lb-badge lb-badge--text">${w.lang === 'hi' ? 'पूरा पाठ' : 'Full text'}</span>` : r.free ? `<span class="lb-badge">${w.lang === 'hi' ? 'मुक्त' : 'Free'}</span>` : '<span class="lb-badge lb-badge--c" title="In copyright">©</span>';
  return `<span class="lb-cover${big ? ' lb-cover--big' : ''}${w.lang === 'hi' ? ' lb-cover--hi' : ''}" style="--c:#${colourOf(w, lib)}">
    <span class="lb-cover__frame"><span class="lb-cover__orn" aria-hidden="true">❦</span>
    <span class="lb-cover__title">${esc(w.title)}</span>
    <span class="lb-cover__rule" aria-hidden="true"></span>
    <span class="lb-cover__by">${esc(authorName(w, lib))}</span></span>${badge}</span>`;
}

function avatar(a, size = '') {
  if (a.portrait) return `<span class="lb-av ${size}" style="--c:#${a.colour}"><img src="${esc(a.portrait.file)}" alt="${esc(a.name)}" loading="lazy" decoding="async"></span>`;
  return `<span class="lb-av ${size}" style="--c:#${a.colour}" aria-hidden="true">${esc(initials(a.native && a.lang === 'hi' ? a.native : a.name))}</span>`;
}

export async function library(route) {
  await ensureCss('styles/library.css');
  const lib = await load().catch(() => null);
  if (!lib) return { title: 'Library', html: emptyState({ icon: 'book', title: 'The Library could not load', text: navigator.onLine ? 'Please try again in a moment.' : 'You are offline. Open the Library once while online and it works offline after that.' }) };
  const [, kind, id] = route.seg;
  if (kind === 'book' && id) return bookPage(lib, id);
  if (kind === 'writer' && id) return writerPage(lib, id);
  if (kind === 'read' && id) return readPage(lib, id);
  return shelves(lib, route.sub === 'hi' || route.sub === 'en' ? route.sub : null);
}

function shelves(lib, forced) {
  const lang = forced || store.get('library.lang', 'en');
  const t = T[lang];
  const free = lib.works.filter((w) => hasText(w)).length;
  const shelfHtml = lib.shelves.filter((s) => s.lang === lang).map((s) => {
    const works = lib.works.filter((w) => w.shelves.includes(s.id));
    return `<section class="lb-shelf" aria-label="${esc(s.title)}">
      <div class="lb-shelf__head"><h2 class="t-title3">${esc(lang === 'hi' && /^\d/.test(s.level) ? `कक्षा ${s.level}` : lang === 'hi' && s.level === 'beyond' ? 'स्कूल के आगे' : s.title)}</h2><span class="t-footnote t-2">${works.length || ''}</span></div>
      ${s.note ? `<p class="t-footnote t-2 lb-shelf__note">${esc(s.note).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</p>` : ''}
      ${works.length ? `<div class="lb-row">${works.map((w) => linked(w) || rights(w, lib).free ? `<a class="lb-book pressable" href="#/library/book/${w.id}">${bookCover(w, lib)}</a>` : `<a class="lb-book lb-book--c pressable" href="#/library/book/${w.id}">${bookCover(w, lib)}</a>`).join('')}</div><div class="lb-plank" aria-hidden="true"></div>` : '<div class="lb-empty t-footnote t-3">This shelf is being filled.</div>'}
    </section>`;
  }).join('');
  const writers = lib.authors.filter((a) => a.lang === lang);
  return {
    title: 'Library', largeTitle: true, back: '#/classes',
    html: html`${largeTitle('Library', { eyebrow: `${lib.works.length} works · ${lib.authors.length} poets and writers · ${free} to read in full` })}
      <p class="t-2 mb-4">Books and poems worth reading for their own sake, beside the ones in your syllabus. Works that are free of copyright open in full; the rest have the writer's story and our notes.</p>
      <div class="segmented mb-6" role="tablist" aria-label="Language">
        ${['en', 'hi'].map((l) => raw(`<a class="segmented__btn" role="tab" href="#/library/${l}" data-lang="${l}" aria-selected="${l === lang}">${T[l].lang}</a>`))}
      </div>
      ${raw(shelfHtml)}
      <section class="lb-writers" aria-label="${t.writers}">
        <h2 class="t-title3 mb-3">${t.writers}</h2>
        <div class="lb-wgrid">${raw(writers.map((a) => `<a class="lb-w pressable" href="#/library/writer/${a.id}">${avatar(a)}<span class="lb-w__name">${esc(a.name)}</span><span class="lb-w__yrs t-footnote t-2">${years(a)}</span></a>`).join(''))}</div>
      </section>
      <p class="t-footnote t-3 mt-8">${esc(lib.rule || '')} Portraits are added as they are checked.</p>`,
    mount(el) { el.querySelectorAll('[data-lang]').forEach((b) => b.addEventListener('click', () => store.set('library.lang', b.dataset.lang))); },
  };
}

async function md(src) {
  const { renderMarkdown } = await import('../markdown.js');
  return renderMarkdown(src, { eager: true });
}

function bookPage(lib, id) {
  const w = lib.workById.get(id);
  if (!w) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No such book in the Library' }) };
  const t = T[w.lang], a = w.by ? lib.authorById.get(w.by) : null, r = rights(w, lib);
  const shelfNames = w.shelves.map((s) => lib.shelves.find((x) => x.id === s)).filter(Boolean).map((s) => `${s.lang === 'hi' ? 'हिन्दी' : 'English'} · ${s.title}`);
  const actions = [
    hasText(w) ? `<a class="btn btn--unit" style="--unit:#${colourOf(w, lib)}" href="${textHref(w)}">${icon('book')} ${t.read}</a>` : '',
    w.chapter ? `<a class="btn btn--secondary" href="${w.chapter}">${icon('note')} ${t.notes}</a>` : '',
  ].join('');
  const status = hasText(w) ? '' : r.free ? `<p class="lb-status lb-status--free">${t.soon}</p>` : `<p class="lb-status">© ${esc(r.why)}${w.chapter ? ' Our own notes are open.' : ''}</p>`;
  return {
    title: w.title, back: '#/library/' + w.lang, backLabel: 'Library',
    html: html`<div class="lb-bookpage">
      <div class="lb-bookpage__cover">${raw(bookCover(w, lib, { big: true }))}</div>
      <div class="lb-bookpage__body">
        <p class="eyebrow">${KIND[w.lang][w.kind] || w.kind}${w.year ? ` · ${w.year}` : ''}</p>
        <h1 class="t-title lb-bookpage__title">${w.title}</h1>
        <p class="t-headline">${a ? raw(`<a href="#/library/writer/${a.id}">${esc(a.name)}</a>`) : authorName(w, lib)}${w.translator ? raw(` <span class="t-2 t-subhead">· translated by ${esc(w.translator)}</span>`) : ''}</p>
        ${w.note ? raw(`<div class="lb-note" data-note></div>`) : ''}
        ${raw(status)}
        <div class="row mt-4" style="gap:var(--s-2);flex-wrap:wrap">${raw(actions)}</div>
        <p class="t-footnote t-3 mt-6">${t.shelf}: ${shelfNames.join(' · ')}</p>
      </div></div>`,
    async mount(el) { const n = el.querySelector('[data-note]'); if (n) n.appendChild(await md(w.note)); },
  };
}

function writerPage(lib, id) {
  const a = lib.authorById.get(id);
  if (!a) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No such writer in the Library' }) };
  const t = T[a.lang];
  const works = lib.works.filter((w) => w.by === a.id);
  const item = (w) => {
    const r = rights(w, lib);
    const tag = hasText(w) ? `<span class="lb-tag lb-tag--text">${a.lang === 'hi' ? 'पूरा पाठ' : 'Full text'}</span>` : r.free ? `<span class="lb-tag">${a.lang === 'hi' ? 'मुक्त' : 'Free'}</span>` : `<span class="lb-tag lb-tag--c">©${r.from && r.from !== Infinity ? ' ' + r.from : ''}</span>`;
    const body = `<span class="lb-wk__title">${esc(w.title)}</span><span class="lb-wk__meta t-footnote t-2">${esc(KIND[a.lang][w.kind] || w.kind)}${w.year ? ' · ' + w.year : ''}</span>`;
    // Protected works without our notes are listed without a link for now (admin decision, 8 Dec 2026).
    return linked(w) || r.free ? `<a class="lb-wk pressable" href="#/library/book/${w.id}">${body}${tag}</a>` : `<div class="lb-wk lb-wk--plain">${body}${tag}</div>`;
  };
  return {
    title: a.name, back: '#/library/' + a.lang, backLabel: 'Library',
    html: html`<header class="lb-hero" style="--c:#${a.colour}">
        ${raw(avatar(a, 'lb-av--big'))}
        <div><h1 class="t-title">${a.name}</h1>${a.native ? raw(`<p class="t-subhead t-2">${esc(a.native)}</p>`) : ''}<p class="t-footnote t-2">${years(a)}</p></div>
      </header>
      <p class="lb-line">${a.line.replace(/\*([^*]+)\*/g, '$1')}</p>
      <div class="lb-bio" data-bio></div>
      ${a.portrait ? raw(`<p class="t-footnote t-3">Portrait: ${esc(a.portrait.title)}, ${esc(a.portrait.creator)}${a.portrait.date ? ', ' + esc(a.portrait.date) : ''}. Public domain, via Wikimedia Commons.</p>`) : ''}
      <h2 class="t-title3 mt-6 mb-2">${t.works}</h2>
      <div class="lb-wks">${raw(works.map(item).join(''))}</div>`,
    async mount(el) { el.querySelector('[data-bio]').appendChild(await md(a.bio)); },
  };
}

async function readPage(lib, id) {
  const w = lib.workById.get(id);
  if (!w || !hasText(w)) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No full text for this book yet' }) };
  if (w.chapter && !w.full_text) { location.replace(`${w.chapter}/text`); return { title: w.title, html: '' }; }
  const base = `content/library/${w.id}`;
  const { reader } = await import('./reader.js');
  return reader({ lib: { key: w.id, title: w.full_text?.title || w.title, ft: w.full_text || {}, colour: colourOf(w, lib), back: `#/library/book/${w.id}`, artBase: base, load: () => fetch(`${base}/fulltext.md`).then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); }) } });
}
