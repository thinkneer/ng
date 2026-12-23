// Library: English and Hindi shelves (Class 9–12 and Beyond school), writers with bios, and the full text of free works.
// Routes: #/library · #/library/book/<id> · #/library/writer/<id> · #/library/read/<id>[/<n>] (full-screen reader, at the nth piece of a collection)
//         #/library/cards/<id> (the book's card deck) · #/library/timeline/<id> (the book's timeline)
// Collector's books (admin request, 17 Dec 2026): a work's `companion` says which extras sit in content/library/<id>/:
// breaths.json (our In one breath notes, shown in the reader after the sections they follow), cards.json, timeline.json.
// Data: data/library.json (CLAUDE.md §4g). A work's full text lives in its chapter (chapter.json → full_text) or in
// content/library/<id>/fulltext.md. Copyright is worked out here from the years, so a work frees itself on 1 January.
import { html, raw, esc, icon, largeTitle, emptyState, ensureCss, paperBox } from '../ui.js';
import { store } from '../store.js';
import { rights as sharedRights } from '../library-rights.js';

let LIB = null;
const load = () => (LIB ||= fetch('data/library.json', { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).then((d) => {
  d.authorById = new Map(d.authors.map((a) => [a.id, a]));
  d.workById = new Map(d.works.map((w) => [w.id, w]));
  return d;
}).catch((e) => { LIB = null; throw e; }));

const T = {
  en: { lang: 'English', writers: 'Poets and writers', works: 'Works', read: 'Read the full text', readSummary: 'Read the summary', notes: 'Study notes for this chapter', free: 'Free to read', soon: 'Free to read: the full text is being added.', by: 'by', shelf: 'On the shelves', readOn: 'Read on', lines: 'Famous lines', all: 'All famous lines', away: 'Opens the other site in a new tab. Its text belongs to that site.', offline: 'Not free online yet: read it from a library or a bookshop.', more: 'More about this work', intro: 'Why this book is worth owning', cards: 'Cards', timeline: 'Timeline', breath: 'In one breath', ours: 'our note', paper: 'Answer on paper', contents: 'Contents', min: 'min' },
  hi: { lang: 'हिन्दी', writers: 'कवि और लेखक', works: 'रचनाएँ', read: 'पूरा पाठ पढ़ें', readSummary: 'सार पढ़ें', notes: 'इस पाठ के नोट्स', free: 'पढ़ने के लिए मुक्त', soon: 'मुक्त रचना: पूरा पाठ जल्द जोड़ा जाएगा।', by: '', shelf: 'किन अलमारियों में', readOn: 'पढ़ें', lines: 'प्रसिद्ध पंक्तियाँ', all: 'सारी प्रसिद्ध पंक्तियाँ', away: 'दूसरी साइट नए टैब में खुलेगी। पाठ उसी साइट का है।', offline: 'अभी किसी मुक्त साइट पर नहीं: पुस्तकालय या किताब की दुकान से पढ़ें।', more: 'इस रचना के बारे में', intro: 'यह किताब क्यों पढ़ें', cards: 'कार्ड', timeline: 'समय-रेखा', breath: 'एक साँस में', ours: 'हमारी टिप्पणी', paper: 'काग़ज़ पर उत्तर दीजिए', contents: 'विषय-सूची', min: 'मिनट' },
};
const KIND = {
  en: { poem: 'Poem', story: 'Story', stories: 'Stories', novel: 'Novel', play: 'Play', essay: 'Essay', memoir: 'Memoir', history: 'History', science: 'Science', philosophy: 'Philosophy', mathematics: 'Mathematics', interview: 'Interview', letter: 'Letter', travel: 'Travel', epic: 'Epic' },
  hi: { poem: 'कविता', story: 'कहानी', stories: 'कहानियाँ', novel: 'उपन्यास', play: 'नाटक', essay: 'निबंध', memoir: 'संस्मरण', history: 'इतिहास', science: 'विज्ञान', philosophy: 'दर्शन', mathematics: 'गणित', interview: 'साक्षात्कार', letter: 'पत्र', travel: 'यात्रा-वृत्तांत', epic: 'महाकाव्य' },
};

export const rights = (w, lib) => sharedRights(w, lib.authorById);

const initials = (name) => name.replace(/['‘’"]/g, '').split(/[\s.]+/).filter(Boolean).map((p) => p[0]).slice(0, 2).join('').toUpperCase();
const yr = (y) => (y < 0 ? `${-y} BCE` : y);
const years = (a) => `${a.born < 1500 ? 'c. ' : ''}${yr(a.born)}–${a.died == null ? '' : yr(a.died)}`;
const authorName = (w, lib) => (w.by ? lib.authorById.get(w.by)?.name : w.by_name) || '';
const colourOf = (w, lib) => (w.by && lib.authorById.get(w.by)?.colour) || (w.lang === 'hi' ? '8D5524' : '34495E');
const hasText = (w) => !!w.text;
// A summary in our own words (full_text.form "summary", e.g. Deep Work, 21 Dec 2026) is labelled as one, never as the full text.
const textLabel = (w) => (w.full_text?.form === 'summary' ? (w.lang === 'hi' ? 'सार' : 'Summary') : w.lang === 'hi' ? 'पूरा पाठ' : 'Full text');
const textHref = (w) => (w.chapter && !w.full_text ? `${w.chapter}/text/full` : `#/library/read/${w.id}`);
const linked = (w) => hasText(w) || !!w.chapter || !!w.read_on || !!w.lines;
const inline = (t) => esc(t).replace(/\*([^*]+)\*/g, '<em>$1</em>');
const host = (u) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return ''; } };

/** "Read on Hindwi ↗": the best legitimate reading of the whole work on another site (CLAUDE.md §4g). */
function readOnButtons(w, lib, { first = false } = {}) {
  const t = T[w.lang];
  const list = first ? (w.read_on || []).slice(0, 1) : (w.read_on || []);
  return list.map((r, i) => `<a class="btn ${i === 0 ? 'btn--unit' : 'btn--secondary'} lb-readon" style="--unit:#${colourOf(w, lib)}" href="${esc(r.url)}" target="_blank" rel="noopener noreferrer" title="${esc(host(r.url))}">${w.lang === 'hi' ? `${esc(r.site)} पर ${t.readOn}` : `${t.readOn} ${esc(r.site)}`} ${icon('external')}${r.what ? `<span class="lb-readon__what">${esc(r.what)}</span>` : ''}</a>`).join('');
}

/** One famous line, Goodreads-quotes style, always credited to the writer and the work. */
function quote(q, w, lib, { credit = true } = {}) {
  const lines = esc(q.text).split('\n').join('<br>');
  const cite = `— ${esc(authorName(w, lib))}, <cite>${esc(w.title)}</cite>${q.where ? ` (${esc(q.where)})` : ''}`;
  return `<figure class="lb-q${w.lang === 'hi' ? ' lb-q--hi' : ''}" style="--c:#${colourOf(w, lib)}"><blockquote lang="${w.lang}">${lines}</blockquote>${credit ? `<figcaption>${cite}</figcaption>` : ''}${q.note ? `<p class="lb-q__note">${inline(q.note)}</p>` : ''}</figure>`;
}

// A cover picture (19 Dec 2026, Niyaz: "can't we have cover pages?"): the work's own public-domain plate when it has
// one, else the writer's public-domain portrait; never a modern publisher's cover. Without either, the cloth tile stays.
function coverPic(w, lib) {
  const ft = w.full_text, i = ft?.plate && (ft.images || []).find((x) => x.file === ft.plate);
  if (i && /^art\/[\w.-]+$/.test(i.file)) return `content/library/${w.id}/${i.file}`;
  const a = w.by ? lib.authorById.get(w.by) : null;
  return a?.portrait?.file || '';
}

function bookCover(w, lib, { big = false } = {}) {
  // Our own ink plate drawn in gold lines on the cloth, inside the frame (Niyaz, 19 Dec 2026), comes before any picture.
  // A finished cover picture (art/cover.jpg, title drawn in) is shown as it is.
  const ink = w.cover === 'art/cover.svg' ? `content/library/${w.id}/art/cover.svg` : '';
  const full = w.cover === 'art/cover.jpg' ? `content/library/${w.id}/art/cover.jpg` : '';
  const r = rights(w, lib), pic = ink || full ? '' : coverPic(w, lib);
  const badge = hasText(w) ? `<span class="lb-badge lb-badge--text">${textLabel(w)}</span>` : r.free ? `<span class="lb-badge">${w.lang === 'hi' ? 'मुक्त' : 'Free'}</span>` : '<span class="lb-badge lb-badge--c" title="In copyright">©</span>';
  return `<span class="lb-cover${big ? ' lb-cover--big' : ''}${w.lang === 'hi' ? ' lb-cover--hi' : ''}${pic ? ' lb-cover--pic' : ''}${ink ? ` lb-cover--ink${w.title.length > 20 ? ' lb-cover--long' : ''}` : ''}${full ? ' lb-cover--full' : ''}" style="--c:#${colourOf(w, lib)}">
    ${full ? `<img class="lb-cover__full" src="${esc(full)}" alt="" loading="lazy" decoding="async">` : ''}${pic ? `<img class="lb-cover__img" src="${esc(pic)}" alt="" loading="lazy" decoding="async">` : ''}${ink ? `<img class="lb-cover__ink" src="${esc(ink)}" alt="" loading="lazy" decoding="async">` : ''}<span class="lb-cover__frame"><span class="lb-cover__orn" aria-hidden="true">❦</span>
    <span class="lb-cover__title">${esc(w.title)}</span>
    <span class="lb-cover__rule" aria-hidden="true"></span>
    <span class="lb-cover__by">${esc(authorName(w, lib))}</span></span>${badge}</span>`;
}

// The opening plate of a full text kept in content/library/<id>/ (CLAUDE.md §4f), shown on the book page too.
function platePic(w) {
  const ft = w.full_text, i = ft?.plate && (ft.images || []).find((x) => x.file === ft.plate);
  if (!i || !/^art\/[\w.-]+$/.test(i.file)) return '';
  return `<a class="lb-plate" href="#/library/read/${esc(w.id)}"><img src="content/library/${esc(w.id)}/${esc(i.file)}" alt="${esc(i.title)}"${i.width ? ` width="${i.width}" height="${i.height}"` : ''} loading="lazy" decoding="async"><span>${esc(i.title)}, ${esc(i.creator)}${i.date ? ', ' + esc(i.date) : ''}. Public domain, via ${/gutenberg\.org/.test(i.source_url || '') ? 'Project Gutenberg' : 'Wikimedia Commons'}.</span></a>`;
}

function avatar(a, size = '') {
  if (a.portrait) return `<span class="lb-av ${size}" style="--c:#${a.colour}"><img src="${esc(a.portrait.file)}" alt="${esc(a.name)}" loading="lazy" decoding="async"></span>`;
  return `<span class="lb-av ${size}" style="--c:#${a.colour}" aria-hidden="true">${esc(initials(a.native && a.lang === 'hi' ? a.native : a.name))}</span>`;
}

export async function library(route) {
  await ensureCss('styles/library.css');
  const lib = await load().catch(() => null);
  if (!lib) return { title: 'Library', html: emptyState({ icon: 'book', title: 'The Library could not load', text: navigator.onLine ? 'Please try again in a moment.' : 'You are offline. Open the Library once while online and it works offline after that.' }) };
  const [, kind, id, nth] = route.seg;
  if (kind === 'book' && id) return bookPage(lib, id);
  if (kind === 'writer' && id) return writerPage(lib, id);
  if (kind === 'read' && id) return readPage(lib, id, nth);
  if (kind === 'cards' && id) return bookCards(lib, id);
  if (kind === 'timeline' && id) return bookTimeline(lib, id);
  if (kind === 'shelf' && id) return shelfPage(lib, id);
  return shelves(lib, route.sub === 'hi' || route.sub === 'en' ? route.sub : null);
}

// Shelves by kind (Niyaz, 22 Dec 2026: "Read in one sitting" did not click; "short stories, poems, articles"): every work
// tagged pieces or beyond stands on the shelf of its kind. Nobody writes these shelves into a work: its `kind` decides.
const BY_KIND = {
  stories: ['story', 'stories'], poems: ['poem'], articles: ['essay', 'letter', 'interview'],
  books: ['novel', 'play', 'epic', 'memoir', 'history', 'science', 'philosophy', 'mathematics', 'travel'],
};
const OLD_SHELF = /^(pieces|beyond)$/; // tags only: not shown as shelves, though their old links still open
const tagged = (w) => w.shelves.some((s) => OLD_SHELF.test(s.slice(3)));
const kindShelf = (w) => (w.full_text?.form === 'summary' ? 'books' : Object.keys(BY_KIND).find((k) => BY_KIND[k].includes(w.kind)) || 'books');
const onShelf = (w, s) => (BY_KIND[s.level] ? w.lang === s.lang && tagged(w) && kindShelf(w) === s.level : w.shelves.includes(s.id));

// Whole books you can read here come first, then the short pieces, other full texts and the rest (Niyaz, 19 Dec 2026).
function shelfWorks(lib, s) {
  const rank = (w) => (hasText(w) ? (/^(novel|play|book)$/.test(w.kind) ? 0 : w.shelves.some((x) => x.endsWith('-pieces')) ? 1 : 2) : 3);
  return lib.works.filter((w) => onShelf(w, s)).map((w, i) => [w, i]).sort((a, b) => rank(a[0]) - rank(b[0]) || a[1] - b[1]).map(([w]) => w);
}
// the admin's own pasted links (#/articles) are reached from the Articles shelves; nobody else sees the line
const myArticles = (s) => (s.level === 'articles' && store.get('session', null)?.role === 'admin' ? `<p class="mt-3"><a class="btn btn--secondary btn--sm" href="#/articles">${s.lang === 'hi' ? 'मेरे लेख' : 'My articles'}</a> <span class="t-footnote t-2">${s.lang === 'hi' ? 'सिर्फ़ आपको दिखता है' : 'Only you see this'}</span></p>` : '');
const bookLink = (w, lib) => `<a class="lb-book${linked(w) || rights(w, lib).free ? '' : ' lb-book--c'} pressable" href="#/library/book/${w.id}">${bookCover(w, lib)}</a>`;
const shelfTitle = (s) => (s.lang === 'hi' && /^\d/.test(s.level) ? `कक्षा ${s.level}` : s.lang === 'hi' && s.level === 'beyond' ? 'स्कूल के आगे' : s.title);

// One shelf as a full page: every book in a grid, nothing hidden off to the side.
function shelfPage(lib, id) {
  const s = lib.shelves.find((x) => x.id === id);
  if (!s) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No such shelf in the Library' }) };
  const works = shelfWorks(lib, s);
  return {
    title: shelfTitle(s), back: `#/library/${s.lang}`,
    html: html`${largeTitle(shelfTitle(s), { eyebrow: `${s.lang === 'hi' ? 'हिन्दी' : 'English'} · ${works.length}` })}
      ${s.note ? raw(`<p class="t-2 mb-4">${esc(s.note).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</p>`) : ''}
      <div class="lb-grid">${raw(works.map((w) => bookLink(w, lib)).join(''))}</div>
      ${s.level === 'articles' ? raw(works.map((w) => contentsList(w, { head: false })).join('')) : ''}
      ${raw(myArticles(s))}`,
  };
}

function shelves(lib, forced) {
  const lang = forced || store.get('library.lang', 'en');
  const t = T[lang];
  const free = lib.works.filter((w) => hasText(w)).length;
  const shelfHtml = lib.shelves.filter((s) => s.lang === lang && !OLD_SHELF.test(s.level)).map((s) => {
    // Whole books you can read here come first, then other full texts, then the rest: a long row scrolls sideways
    // with no scrollbar, so a book at the far end was never seen (Niyaz, 19 Dec 2026: Alice and अंधेर नगरी).
    const works = shelfWorks(lib, s);
    if (!works.length) return ''; // an empty shelf waits off-screen until its first book (review 13 Dec 2026)
    return `<section class="lb-shelf" aria-label="${esc(s.title)}">
      <a class="lb-shelf__head pressable" href="#/library/shelf/${s.id}"><span class="lb-shelf__top"><h2 class="t-title3">${esc(shelfTitle(s))}</h2><span class="lb-all t-footnote">${lang === 'hi' ? 'सब देखें' : 'See all'} ${works.length}${icon('chevronRight', { size: 14 })}</span></span>
      ${s.note ? `<span class="t-footnote t-2 lb-shelf__note">${esc(s.note).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</span>` : ''}</a>
      <div class="lb-row">${works.map((w) => bookLink(w, lib)).join('')}</div><div class="lb-plank" aria-hidden="true"></div>
      ${s.level === 'articles' ? works.map((w) => contentsList(w, { head: false })).join('') : ''}
      ${myArticles(s)}
    </section>`;
  }).join('');
  const writers = lib.authors.filter((a) => a.lang === lang);
  return {
    title: 'Library', largeTitle: true, back: '#/home',
    html: html`${largeTitle('Library', { eyebrow: `${lib.works.length} works · ${lib.authors.length} poets and writers · ${free} to read in full` })}
      <p class="t-2 mb-4">Books and poems worth reading for their own sake, beside the ones in your syllabus. Works that are free of copyright open in full; the rest have the writer's story, our notes, their famous lines and a link to read them on a trusted site.</p>
      <div class="segmented mb-6" role="tablist" aria-label="Language">
        ${['en', 'hi'].map((l) => raw(`<a class="segmented__btn" role="tab" href="#/library/${l}" data-lang="${l}" aria-selected="${l === lang}">${T[l].lang}</a>`))}
      </div>
      <div class="section-head"><h2>${lang === 'hi' ? 'भाषा की नींव' : 'Language Foundations'}</h2><a href="#/languages">${lang === 'hi' ? 'दोनों देखें' : 'See both'}</a></div>
      ${lang === 'hi' ? raw(`<a class="card continue pressable" href="#/languages/hindi-foundations/roadmap"><span class="list__leading" style="--unit:#8D5524">${icon('layers')}</span><span class="continue__main"><span class="continue__title">हिन्दी भाषा की नींव</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">वर्णमाला, शब्द, व्याकरण, वाक्य, अलंकार, छंद और रस: छह क़दम, हर क़दम पर यहाँ की रचनाएँ</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : raw(`<a class="card continue pressable" href="#/languages/english-foundations/roadmap"><span class="list__leading" style="--unit:#1F4E5F">${icon('layers')}</span><span class="continue__main"><span class="continue__title">Foundations of English</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">Sounds, words, grammar, the sentence, style and verse: six steps, each with works on these shelves</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`)}
      <div style="height:var(--s-6)"></div>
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

/** Contents on the book's own page (Niyaz, 22 Dec 2026): a collection lists its pieces; each opens the reader at its own opening page. */
function contentsList(w, { head = true } = {}) {
  if (!w.contents || !hasText(w)) return '';
  const t = T[w.lang];
  return `<section class="lb-toc"${w.lang === 'hi' ? ' lang="hi"' : ''} aria-label="${t.contents}">${head ? `<h2 class="lb-intro__k">${t.contents}</h2>` : ''}<ol>${w.contents.map((c, i) => `<li><a class="pressable" href="${textHref(w)}/${i + 1}"><span class="lb-toc__t">${esc(c.title)}</span><span class="lb-toc__by t-footnote t-2">${esc(c.by)} · ${c.minutes} ${t.min}</span>${icon('chevronRight', { class: 'chev' })}</a></li>`).join('')}</ol></section>`;
}

function bookPage(lib, id) {
  const w = lib.workById.get(id);
  if (!w) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No such book in the Library' }) };
  const t = T[w.lang], a = w.by ? lib.authorById.get(w.by) : null, r = rights(w, lib);
  const shelfNames = lib.shelves.filter((s) => !OLD_SHELF.test(s.level) && onShelf(w, s)).map((s) => `${s.lang === 'hi' ? 'हिन्दी' : 'English'} · ${s.title}`);
  const actions = [
    hasText(w) ? `<a class="btn btn--unit" style="--unit:#${colourOf(w, lib)}" href="${textHref(w)}">${icon('book')} ${w.full_text?.form === 'summary' ? t.readSummary : t.read}</a>` : '',
    readOnButtons(w, lib),
    w.companion?.cards ? `<a class="btn btn--secondary" href="#/library/cards/${w.id}">${icon('cards')} ${t.cards}</a>` : '',
    w.companion?.timeline ? `<a class="btn btn--secondary" href="#/library/timeline/${w.id}">${icon('clock')} ${t.timeline}</a>` : '',
    w.chapter ? `<a class="btn btn--secondary" href="${w.chapter}">${icon('note')} ${t.notes}</a>` : '',
  ].join('');
  const famous = w.lines ? `<section class="lb-lines" aria-label="${t.lines}"><h2 class="t-title3 mt-6 mb-3">${t.lines}</h2>${w.lines.map((q) => quote(q, w, lib)).join('')}</section>` : '';
  const status = hasText(w) ? '' : r.free ? (w.read_on ? '' : `<p class="lb-status lb-status--free">${t.soon}</p>`) : `<p class="lb-status">© ${esc(r.why)}${w.chapter ? ' Our own notes are open.' : ''}${w.read_on ? ' Read it in full on the site below.' : ''}</p>`;
  return {
    title: w.title, back: '#/library/' + w.lang, backLabel: 'Library',
    // Share (Niyaz, 19 Dec 2026): a link to this book page; a friend who is not signed in lands on Sign in, then here
    actions: `<button class="icon-btn" type="button" data-share="page" data-share-title="${esc(`${w.title}${a ? ` · ${a.name}` : ''}`)}" aria-label="${w.lang === 'hi' ? 'यह किताब भेजें' : 'Share this book'}">${icon('share')}</button><button class="icon-btn" type="button" data-search aria-label="Search">${icon('search')}</button>`,
    html: html`<div class="lb-bookpage" style="--c:#${colourOf(w, lib)}">
      <div class="lb-bookpage__cover">${raw(bookCover(w, lib, { big: true }))}</div>
      <div class="lb-bookpage__body">
        <p class="eyebrow">${KIND[w.lang][w.kind] || w.kind}${w.year ? ` · ${yr(w.year)}` : ''}</p>
        <h1 class="t-title lb-bookpage__title">${w.title}</h1>
        <p class="t-headline">${a ? raw(`<a href="#/library/writer/${a.id}">${esc(a.name)}</a>`) : authorName(w, lib)}${w.translator ? raw(` <span class="t-2 t-subhead">· translated by ${esc(w.translator)}</span>`) : ''}</p>
        ${w.note ? raw(`<div class="lb-note" data-note></div>`) : ''}
        ${raw(contentsList(w))}
        ${w.intro ? raw(`<section class="lb-intro"${w.lang === 'hi' ? ' lang="hi"' : ''}><h2 class="lb-intro__k">${t.intro}</h2>${w.intro.map((p) => `<p>${inline(p)}</p>`).join('')}</section>`) : ''}
        ${raw(status)}
        <div class="row mt-4" style="gap:var(--s-2);flex-wrap:wrap">${raw(actions)}</div>
        ${w.read_on && !hasText(w) ? raw(`<p class="t-footnote t-3 mt-2">${t.away}</p>`) : ''}
        ${raw(platePic(w))}
        ${raw(famous)}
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
    const tag = hasText(w) ? `<span class="lb-tag lb-tag--text">${textLabel(w)}</span>` : r.free ? `<span class="lb-tag">${a.lang === 'hi' ? 'मुक्त' : 'Free'}</span>` : `<span class="lb-tag lb-tag--c">©${r.from && r.from !== Infinity ? ' ' + r.from : ''}</span>`;
    const head = `<span class="lb-wk__title">${esc(w.title)}</span><span class="lb-wk__meta t-footnote t-2">${esc(KIND[a.lang][w.kind] || w.kind)}${w.year ? ' · ' + w.year : ''}</span>${tag}`;
    if (!w.read_on && !w.lines) return linked(w) || r.free ? `<a class="lb-wk pressable" href="#/library/book/${w.id}">${head}</a>` : `<div class="lb-wk lb-wk--plain">${head}</div>`;
    // A "Read on …" card: title, our note, one or two famous lines, the link out (admin decision, 9 Dec 2026).
    const lines = (w.lines || []).slice(0, 2).map((q) => quote(q, w, lib, { credit: false })).join('');
    const more = (w.lines || []).length > 2 ? `<a class="lb-card__more t-footnote" href="#/library/book/${w.id}">${t.all} (${w.lines.length}) ›</a>` : '';
    return `<article class="lb-card" style="--c:#${colourOf(w, lib)}">
      <a class="lb-wk lb-card__head" href="#/library/book/${w.id}">${head}</a>
      ${w.note ? `<p class="lb-card__note">${inline(w.note)}</p>` : ''}
      ${lines}${more}
      ${!hasText(w) && !w.read_on && !w.chapter ? `<p class="lb-card__off t-footnote t-3">${t.offline}</p>` : ''}
      <div class="lb-card__actions">${hasText(w) ? `<a class="btn btn--unit" style="--unit:#${colourOf(w, lib)}" href="${textHref(w)}">${icon('book')} ${w.full_text?.form === 'summary' ? t.readSummary : t.read}</a>` : readOnButtons(w, lib, { first: true })}${w.chapter ? `<a class="btn btn--secondary" href="${w.chapter}">${icon('note')} ${a.lang === 'hi' ? 'नोट्स' : 'Notes'}</a>` : ''}</div>
    </article>`;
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
      <div class="lb-wks">${raw(works.map(item).join(''))}</div>
      ${works.some((w) => w.read_on) ? raw(`<p class="t-footnote t-3 mt-4">${t.away}</p>`) : ''}`,
    async mount(el) { el.querySelector('[data-bio]').appendChild(await md(a.bio)); },
  };
}

async function readPage(lib, id, nth = null) {
  const w = lib.workById.get(id);
  if (!w || !hasText(w)) return { title: 'Not found', back: '#/library', html: emptyState({ icon: 'alert', title: 'No full text for this book yet' }) };
  if (w.chapter && !w.full_text) { location.replace(`${w.chapter}/text/full`); return { title: w.title, html: '' }; }
  const base = `content/library/${w.id}`;
  const { reader, slugOf } = await import('./reader.js');
  const piece = w.contents?.[nth - 1]; // …/read/<id>/2 opens at the second piece of a collection
  const breaths = w.companion?.breaths ? () => fetch(`${base}/breaths.json`).then((r) => (r.ok ? r.json() : null)).catch(() => null) : null;
  return reader({ jump: piece ? slugOf(piece.title) : null, lib: { key: w.id, title: w.full_text?.title || w.title, ft: w.full_text || {}, colour: colourOf(w, lib), back: `#/library/book/${w.id}`, artBase: base, breaths, audio: w.audio || null, breathWords: T[w.lang], openers: w.companion?.openers ? () => fetch(`${base}/openers.json`).then((r) => (r.ok ? r.json() : null)) : null, load: () => fetch(`${base}/fulltext.md`).then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); }) } });
}

/** The book's card deck (content/library/<id>/cards.json, same schema as a chapter's cards). */
async function bookCards(lib, id) {
  const w = lib.workById.get(id);
  const back = `#/library/book/${id}`;
  const { deck } = await import('./cards.js');
  const list = w?.companion?.cards ? await fetch(`content/library/${id}/cards.json`).then((r) => (r.ok ? r.json() : [])).catch(() => []) : [];
  const colour = w ? colourOf(w, lib) : '34495E';
  const cards = list.map((c) => ({ ...c, cid: c.id, uid: `library/${id}/card:${c.id}`, id: `library/${id}/card:${c.id}`, colour }));
  return { ...deck({ title: w?.title || 'Cards', cards, back, colour, plain: true, empty: 'This book’s cards are being drawn' }), tab: 'library' };
}

/** The book's timeline (content/library/<id>/timeline.json, same schema as a subject's big ideas timeline). */
async function bookTimeline(lib, id) {
  const w = lib.workById.get(id);
  const back = `#/library/book/${id}`;
  const tl = w?.companion?.timeline ? await fetch(`content/library/${id}/timeline.json`).then((r) => (r.ok ? r.json() : null)).catch(() => null) : null;
  const colour = w ? colourOf(w, lib) : '34495E';
  const { timelineList } = await import('./extras.js');
  return {
    title: `${w?.title || 'Book'} · ${T[w?.lang || 'en'].timeline}`, back, backLabel: w?.title || 'Library', unitColour: colour,
    html: html`<div style="--unit:#${colour}"${w?.lang === 'hi' ? raw(' lang="hi"') : ''}>
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${esc(tl?.title || T[w?.lang || 'en'].timeline)}</h1>
      ${tl?.intro ? raw(`<p class="t-2 t-subhead mb-4">${esc(tl.intro)}</p>`) : ''}
      ${tl ? raw(timelineList(tl.events, { colour, picBase: `content/library/${id}` })) : emptyState({ icon: 'clock', title: 'No timeline yet' })}
      ${tl?.paper ? raw(paperBox(tl.paper, { cls: 'mt-6', label: w?.lang === 'hi' ? 'काग़ज़ पर करके देखिए' : 'Try this on paper' })) : ''}
    </div>`,
  };
}
