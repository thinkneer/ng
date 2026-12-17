// My books (#/books, #/books/<id>) and a chapter's book (#/…/<chapter>/book[/<where>]).
// The student adds their own NCERT chapter PDF; it is read on this device and kept only here (app/books.js).
// The book opens in the same reader as the notes, with "In one breath" from our notes after each matching section
// and one tap to switch between the book and our notes at the same place.
import { html, raw, icon, esc, emptyState, largeTitle, openSheet, toast, haptic, listItem } from '../ui.js';
import { data, routeFor, className } from '../data.js';
import { books, bookHref, readPdf, reflow, fileCode, guessChapter, allChapters, notesSections, matchSections, slug, openPdf, ncertPdfUrl, ncertDirect, fetchNcert, pageImages, cropPage, mergeBoxes, applyMap } from '../books.js';
import { session } from '../auth.js';
import { db, errText } from '../db.js';

const NCERT = 'https://ncert.nic.in/textbook.php';
const MB = (n) => `${(n / 1048576).toFixed(n < 10485760 ? 1 : 0)} MB`;
const SCHOOL = /^(9|10|11|12)$/;

/* ---------- #/books ---------- */
export async function booksRoute(route) {
  if (route.sub) return openStandalone(route.sub, route.seg[2]);
  const list = await books.list();
  const idx = await data.index();
  const name = (b) => { const L = b.link; if (!L) return null; const c = idx.classes.find((x) => x.id === L.cls); const st = c?.streams.find((s) => s.id === L.stream); const sub = st?.subjects.find((s) => s.id === L.sub); if (!sub) return null; for (const u of sub.units) { const ch = u.chapters.find((x) => x.id === L.ch); if (ch) return { c, sub, ch, u }; } return null; };
  let est = '';
  try { const e = await navigator.storage?.estimate?.(); if (e?.usage) est = `${MB(e.usage)} used on this phone`; } catch { /* ignore */ }
  return {
    title: 'My books', largeTitle: true, tab: 'more', back: '#/more', backLabel: 'More',
    html: html`${largeTitle('My books', { eyebrow: 'Your NCERT chapters, read inside ng' })}
      <div class="card bk-intro">
        <p>Download a chapter PDF from NCERT, then add it here. ng turns it into clean pages in the reader you know (text size, dark mode, full screen) and puts our <strong>In one breath</strong>, Must know and practice beside each section.</p>
        <p class="t-footnote t-2">${raw(icon('lock'))} The PDF stays on this phone. Nothing is uploaded or shared, and it works offline.</p>
        <div class="row mt-3" style="gap:var(--s-2);flex-wrap:wrap"><button class="btn btn--unit" type="button" data-add style="--unit:#2F6FDE">${raw(icon('plusSquare'))} Add a chapter PDF</button><a class="btn btn--plain" href="${NCERT}" target="_blank" rel="noopener">${raw(icon('external'))} Get PDFs from NCERT</a></div>
      </div>
      <div data-shares></div>
      ${list.length ? raw(`<div class="list__header">On this phone</div><div class="list" data-shelf>${list.map((b) => { const n = name(b); return listItem({ href: bookHref(b), title: n ? n.ch.title : b.title || b.name, sub: esc([n ? `${className(n.c.id)} · ${n.sub.name} · Ch ${n.ch.number}` : 'Not linked to a chapter', `${b.pages} pages`, MB(b.size)].join(' · ')), leading: n ? String(n.ch.number) : icon('book'), leadingStyle: `background:#${n?.u.colour || '5A3A22'};color:#fff`, trailing: `<button class="icon-btn" type="button" data-menu="${esc(b.id)}" aria-label="Options for ${esc(b.title || b.name)}">${icon('more')}</button>`, chevron: false }); }).join('')}</div>${est ? `<p class="t-footnote t-3 mt-2">${esc(est)}</p>` : ''}`) : ''}
      <p class="t-footnote t-3 mt-6">Tip: on NCERT's site pick your class, subject and book, then download one chapter at a time (or the whole book and add the chapters you need). Scanned PDFs with no text can still be read page by page.</p>
      <input type="file" accept="application/pdf,.pdf,application/zip,.zip" multiple hidden data-file>`,
    mount(el) {
      wireAdd(el);
      showShares(el.querySelector('[data-shares]'), list);
      el.querySelector('[data-shelf]')?.addEventListener('click', (e) => {
        const m = e.target.closest('[data-menu]'); if (!m) return;
        e.preventDefault(); e.stopPropagation();
        const b = list.find((x) => x.id === m.dataset.menu); if (b) bookMenu(b);
      });
    },
  };
}

const go = (h) => { if (location.hash === h) dispatchEvent(new HashChangeEvent('hashchange')); else location.hash = h; };

function wireAdd(el, preset = null) {
  const input = el.querySelector('[data-file]');
  el.querySelectorAll('[data-add]').forEach((btn) => btn.addEventListener('click', () => input.click()));
  input.addEventListener('change', async () => {
    const files = [...input.files]; input.value = '';
    if (files.some(isZip) || files.length > 3) { const last = await importFiles(files); if (last) go(preset ? bookHref(last) : '#/books'); return; }
    let last = null;
    for (const f of files) last = (await addOne(f, files.length === 1 ? preset : null)) || last;
    if (last) go(bookHref(last));
  });
}

/** Read one PDF, find which of our chapters it holds (a recipe names its file, or ask), save it. Returns the meta to open (or null). */
async function addOne(file, preset) {
  if (!/pdf$/i.test(file.type) && !/\.pdf$/i.test(file.name)) { toast(`${file.name} is not a PDF`); return null; }
  const s = openSheet({ title: 'Adding your book', content: `<p class="t-subhead"><strong>${esc(file.name)}</strong> · ${MB(file.size)}</p><div class="bk-prog mt-3"><span></span></div><p class="t-footnote t-2 mt-2" data-msg>Opening the PDF on this phone…</p>` });
  const bar = s.body.querySelector('.bk-prog span'), msg = s.body.querySelector('[data-msg]');
  let pages;
  try {
    pages = await readPdf(file, (n, N) => { bar.style.width = `${Math.round((n / N) * 100)}%`; msg.textContent = `Reading page ${n} of ${N}…`; });
  } catch (e) {
    console.error(e);
    msg.textContent = /password/i.test(e?.message || '') ? 'This PDF is locked with a password.' : navigator.onLine ? 'This PDF could not be opened.' : 'The PDF reader is not saved on this phone yet. Open My books once while online.';
    return null;
  }
  s.close();
  const parsed = reflow(pages);
  const chars = parsed.blocks.reduce((n, b) => n + b.t.length, 0);
  const code = fileCode(file.name);
  const pdfId = 'f' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
  const base = { pdf: pdfId, file: code, name: file.name, size: file.size, pages: parsed.pages, added: Date.now(), label: parsed.label, chars };
  const newId = (k) => 'b' + Date.now().toString(36) + k + Math.random().toString(36).slice(2, 5);
  // An NCERT unit PDF our recipes know: link every chapter it holds (a story and its poem) without asking
  const known = code ? (await allChapters()).filter((g) => g.ch.book?.file === code) : [];
  if (known.length) {
    const metas = await saveKnown(file, pages, parsed, code, known);
    if (!metas) return null;
    if (known.length > 1) toast(`Added to ${known.length} chapters: ${known.map((g) => g.ch.title).join(' · ')}`, { duration: 6000 });
    return metas.find((m) => preset && m.link.ch === preset.ch && m.link.sub === preset.sub) || metas[0];
  }
  const guesses = await guessChapter(parsed, file.name);
  if (preset && !guesses.some((g) => g.link.ch === preset.ch && g.link.sub === preset.sub)) {
    const all = await allChapters(); const p = all.find((g) => g.link.ch === preset.ch && g.link.sub === preset.sub); if (p) guesses.unshift(p);
  } else if (preset) guesses.sort((a, b) => (b.link.ch === preset.ch && b.link.sub === preset.sub) - (a.link.ch === preset.ch && a.link.sub === preset.sub));
  const link = await pickChapter({ title: parsed.title || file.name, guesses, scanned: chars < 300 });
  if (link === undefined) return null; // closed without choosing
  const meta = { ...base, id: newId(0), title: parsed.title || file.name.replace(/\.pdf$/i, ''), link };
  return (await keep([meta], pdfId, pages, file)) ? meta : null;
}
async function keep(metas, pdfId, pages, file) {
  try {
    const old = await books.list();
    for (const m of metas) if (m.link) for (const o of old) if (o.link?.sub === m.link.sub && o.link?.ch === m.link.ch) { if (o.file && o.file === m.file) await books.remove(o.id); else await books.relink(o.id, null); } // the same file again replaces it
    await books.save(metas, pdfId, pages, file);
  } catch (e) { console.error(e); toast('Not enough space on this phone to keep this PDF'); return false; }
  haptic('success');
  return true;
}

/** Sheet: "Which chapter is this?" Resolves to a link, null (not one of ours) or undefined (closed). */
function pickChapter({ title, guesses, scanned }) {
  return new Promise((done) => {
    let result;
    const row = (g, i) => `<button class="list__item has-leading" type="button" data-i="${i}"><span class="list__leading" style="background:#${g.unit.colour};color:#fff">${esc(g.ch.number)}</span><span class="list__body"><span class="list__title">${esc(g.ch.title)}</span><span class="list__sub">${esc(className(g.cls.id))} · ${esc(g.sub.name)}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></button>`;
    const s = openSheet({
      title: 'Which chapter is this?',
      onClose: () => done(result),
      content: `${scanned ? `<div class="notice notice--warn mb-3">${icon('alert')}<div>This PDF has little or no text (a scan), so it opens page by page.</div></div>` : ''}<p class="t-footnote t-2 mb-3">Found: <strong>${esc(title)}</strong>. Link it to our chapter to get In one breath, Must know and practice beside the book.</p>
        <div class="list" data-list>${guesses.map(row).join('') || '<div class="list__item t-2">No close match. Pick it from the list below.</div>'}</div>
        <div class="list mt-3"><button class="list__item" type="button" data-other><span class="list__body"><span class="list__title">Another chapter…</span></span></button><button class="list__item" type="button" data-none><span class="list__body"><span class="list__title">Not one of ng's chapters</span><span class="list__sub">Keep it in My books only</span></span></button></div>`,
    });
    let pool = guesses;
    s.body.addEventListener('click', async (e) => {
      const b = e.target.closest('[data-i]');
      if (b) { result = pool[Number(b.dataset.i)].link; s.close(); return; }
      if (e.target.closest('[data-none]')) { result = null; s.close(); return; }
      if (e.target.closest('[data-other]')) {
        pool = await allChapters();
        const box = s.body.querySelector('[data-list]');
        box.insertAdjacentHTML('beforebegin', '<input type="search" placeholder="Search chapter or subject…" aria-label="Search chapters" data-q class="mb-2">');
        const q = s.body.querySelector('[data-q]');
        const show = () => { const w = q.value.toLowerCase().split(/\s+/).filter(Boolean); box.innerHTML = pool.map((g, i) => [g, i]).filter(([g]) => w.every((x) => `${g.ch.title} ${g.sub.name} ${className(g.cls.id)} ${g.ch.number}`.toLowerCase().includes(x))).slice(0, 40).map(([g, i]) => row(g, i)).join('') || '<div class="list__item t-2">No chapter matches</div>'; };
        q.addEventListener('input', show); show(); q.focus();
        e.target.closest('[data-other]').remove();
      }
    });
  });
}

function bookMenu(b) {
  const s = openSheet({
    title: b.title || b.name,
    content: `<div class="list"><a class="list__item" href="${bookHref(b)}" data-close><span class="list__body"><span class="list__title">Open</span></span></a>${canShare(b) ? '<button class="list__item" type="button" data-bkshare><span class="list__body"><span class="list__title">Share with members</span><span class="list__sub">Sends NCERT’s link, not your file</span></span></button>' : ''}<button class="list__item" type="button" data-relink><span class="list__body"><span class="list__title">Link to another chapter</span></span></button><button class="list__item" type="button" data-del><span class="list__body"><span class="list__title" style="color:var(--danger)">Remove from this phone</span><span class="list__sub">Your highlights in it stay; add the PDF again to see them</span></span></button></div>`,
  });
  s.body.querySelector('[data-bkshare]')?.addEventListener('click', () => { s.close(); shareSheet(b.file, b.title || b.name); });
  s.body.querySelector('[data-relink]').addEventListener('click', async () => {
    s.close();
    const all = await allChapters();
    const head = { blocks: [{ t: b.title }, { t: b.label || '' }], title: b.title, chapterNo: null };
    const guesses = await guessChapter(head, b.name);
    const link = await pickChapter({ title: b.title, guesses: guesses.length ? guesses : all.slice(0, 0) });
    if (link === undefined) return;
    await books.relink(b.id, link); toast('Linked'); go('#/books');
  });
  s.body.querySelector('[data-del]').addEventListener('click', async () => {
    s.close(); await books.remove(b.id); toast('Removed from this phone'); go('#/books');
  });
}

/* ---------- a book not linked to a chapter: #/books/<id> ---------- */
async function openStandalone(id, where) {
  const meta = await books.meta(id).catch(() => null);
  if (!meta) return { title: 'Not on this phone', tab: 'more', back: '#/books', html: emptyState({ icon: 'book', title: 'This book is not on this phone', text: 'Books you add stay on the phone you added them on.', action: '<a class="btn btn--secondary" href="#/books">My books</a>' }) };
  if (meta.link) { location.replace(bookHref(meta, where)); return { title: '', html: '' }; }
  return bookReader({ meta, where });
}

/* ---------- a chapter's book: #/…/<chapter>/book[/<where>] ---------- */
export async function chapterBook({ cls, stream, sub, unit, ch, where, view = 'book' }) {
  const meta = await books.forChapter(sub.id, ch.id).catch(() => null);
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  if (!meta && sub.handbook) return handbookBook({ cls, stream, sub, unit, ch, where, view });
  if (!meta) {
    const code = ch.book?.file;
    const buttons = code
      ? `<button class="btn btn--unit" type="button" data-get>${icon('download')} Get it from NCERT</button><button class="btn btn--plain" type="button" data-add>${icon('plusSquare')} Add a PDF you have</button>`
      : `<button class="btn btn--unit" type="button" data-add>${icon('plusSquare')} Add the PDF</button><a class="btn btn--plain" href="${NCERT}" target="_blank" rel="noopener">${icon('external')} Get it from NCERT</a>`;
    return {
      title: `Ch ${ch.number} · NCERT book`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour,
      html: html`<div class="bk-empty" style="--unit:#${unit.colour}">
        ${raw(emptyState({ icon: 'book', title: `Read the NCERT chapter here`, text: `${code ? `Get “${ch.title}” from NCERT` : `Add the PDF of “${ch.title}” from NCERT`}. ng reads it on this phone, in the same reader as our notes, with In one breath after each section. The file is never uploaded.`, action: `<div class="row" style="gap:var(--s-2);flex-wrap:wrap;justify-content:center">${buttons}</div>` }))}
        <input type="file" accept="application/pdf,.pdf" hidden data-file></div>`,
      mount(el) { wireAdd(el, { sub: sub.id, ch: ch.id }); el.querySelector('[data-get]')?.addEventListener('click', () => getFromNcert(code, { sub: sub.id, ch: ch.id })); },
    };
  }
  return bookReader({ meta, where, cls, stream, sub, unit, ch, view });
}

/* ---------- a companion chapter read in the reader's own Handbook PDF (subject.json → handbook) ---------- */
// The chapter's pages are read and reflowed on this phone each time (app/handbook.js readChapter); our notes'
// In one breath goes after each Handbook section whose heading shares words with one of ours. No recipe or map:
// we never read the Handbook ourselves (CLAUDE.md §1b), so matching is by heading words alone.
async function handbookBook({ cls, stream, sub, unit, ch, where, view }) {
  const H = await import('../handbook.js');
  const rec = await H.handbook.get(sub.id).catch(() => null);
  const hbRoute = routeFor(cls.id, stream.id, sub.id, 'handbook');
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  if (!rec?.starts?.[ch.id]) {
    return {
      title: `Ch ${ch.number} · Handbook`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour,
      html: html`<div class="bk-empty" style="--unit:#${unit.colour}">${raw(emptyState({ icon: 'book', title: rec ? 'This chapter was not found in your PDF' : 'Read the Handbook chapter here', text: rec ? `Set the page where “${ch.title}” starts, and it opens here as text with our notes.` : `Add your own Handbook PDF once. ng reads each chapter on this phone as text, with our notes in between. The file is never uploaded.`, action: `<a class="btn btn--unit" href="${hbRoute}">${icon(rec ? 'flag' : 'plusSquare')} ${rec ? 'Set its page' : 'Add your Handbook PDF'}</a>` }))}</div>`,
    };
  }
  const chapters = data.allChapters(sub);
  let got;
  try { got = await H.readChapter(rec, chapters, ch.id); } catch (e) { console.warn('handbook', e); got = null; }
  if (!got) return { title: `Ch ${ch.number} · Handbook`, tab: 'subjects', back: base, html: emptyState({ icon: 'book', title: 'Your Handbook PDF could not be opened', text: 'Remove it and add it again on the Handbook page.', action: `<a class="btn btn--secondary" href="${hbRoute}">Your Handbook PDF</a>` }) };
  const { doc, range, pages } = got;
  const meta = {
    id: `handbook:${sub.id}:${ch.id}`, hb: true, doc, T: { pages }, start: range.start,
    title: ch.title, pages: rec.pages, chars: pages.reduce((n, pg) => n + pg.segs.reduce((m, g) => m + g.t.length, 0), 0),
    source: 'Your Handbook PDF', by: `Pages ${range.start}–${range.end} of your PDF`,
    fix: routeFor(cls.id, stream.id, sub.id, 'handbook', ch.id),
  };
  return bookReader({ meta, where, cls, stream, sub, unit, ch, view, loose: true });
}

/* ---------- the reader, with the book's text ---------- */
async function bookReader({ meta, where, cls, stream, sub, unit, ch, view = 'book', loose = false }) {
  const [{ reader }, T] = await Promise.all([import('./reader.js'), meta.T || books.text(meta)]);
  const linked = !!(sub && ch);
  // the chapter's recipe, when this is the NCERT file it was written for: only the chapter's own text, in our sections
  const ours = linked && ch.book && meta.file === ch.book.file;
  const recipe = ours && ch.book.pages ? ch.book : null;
  const notesSrc = linked && ch.items?.notes ? await data.notes(sub, ch.id).catch(() => null) : null;
  const sections = notesSections(notesSrc);
  // the chapter's layout map, made once from this very file (same SHA-256): every paragraph, picture and equation
  // where the map says, at once; otherwise the recipe and the reflow's own reading of the page
  let flow = null, mapped = false;
  if (ours && ch.book.map && T.pages) {
    const map = await data.bookmap(sub, ch.id).catch(() => null);
    if (map && map.pages === meta.pages && map.sha256 === await books.sha(meta).catch(() => null)) { flow = applyMap(T.pages, map); mapped = true; }
  }
  flow ||= T.pages ? reflow(T.pages, recipe) : { blocks: T.blocks || [] };
  const blocks = flow.blocks;
  // book heading block index → notes section index: the map's or recipe's sections when it has them, else headings that share words
  let match = new Map();
  const noteOf = (t) => sections.findIndex((s) => s.heading.toLowerCase().startsWith(String(t).toLowerCase()));
  if (mapped) {
    blocks.forEach((b, i) => { if (b.k === 'sec') { const j = noteOf(b.t); if (j >= 0) match.set(i, j); } });
    for (const [i, nj] of flow.match) { const j = noteOf(flow.notes?.[nj] ?? ''); if (j >= 0) match.set(i, j); }
  } else if (blocks.some((b) => b.k === 'sec')) blocks.forEach((b, i) => { if (b.k !== 'sec') return; const j = sections.findIndex((s) => s.heading.toLowerCase().startsWith(b.t.toLowerCase())); if (j >= 0) match.set(i, j); });
  else match = matchSections(blocks, sections, { loose });
  const notesHref = (j) => routeFor(cls.id, stream.id, sub.id, ch.id, 'read') + (j != null && sections[j] ? '/' + encodeURIComponent(sections[j].slug) : '');
  // where: "n-<notes slug>" = the book section that matches that notes section; a number = a block
  let jump = null;
  if (where && where.startsWith('n-')) { const j = sections.findIndex((s) => s.slug === where.slice(2)); for (const [i, jj] of match) if (jj === j) jump = `bk-${i}`; }
  else if (where && /^\d+$/.test(where)) jump = `bk-${where}`;
  const colour = unit?.colour || '5A3A22';
  const back = linked ? routeFor(cls.id, stream.id, sub.id, ch.id) : '#/books';

  const book = {
    key: linked ? `${sub.id}/${ch.id}` : `books/${meta.id}`,
    back, colour,
    title: linked ? ch.title : meta.title,
    topLabel: view === 'mixed' && notesSrc ? 'Mixed · ' : 'Book · ',
    head: `<div class="rd__unit">${esc(meta.source || 'NCERT book')}${linked ? ` · ${esc(sub.name)}` : ''} · on this phone</div><h1 class="rd__h1">${esc(linked ? ch.title : meta.title)}</h1><p class="rd__by">${esc(meta.by || (recipe ? `${ch.book.verse || ch.book.stanzas ? 'The poem' : 'The text'} from pages ${recipe.pages[0]}–${recipe.pages[1]} of your PDF` : [meta.label, `${meta.pages} pages`].filter(Boolean).join(' · ')))}</p><p class="bk-head"><button class="bk-see" type="button" data-page="${meta.start || 1}">${icon('eye')} See the pages as printed</button>${meta.fix ? ` <a class="bk-see" href="${meta.fix}">${icon('flag')} Wrong pages?</a>` : ''}</p>`,
    foot: linked ? `<footer class="bk-end hl-skip"><div class="bk-end__k">Done reading? Now on paper</div><p>Close the book, write what you remember on a blank page, then check it.</p><div class="bk-end__row">
        <a class="btn btn--unit btn--sm" href="${routeFor(cls.id, stream.id, sub.id, ch.id, 'recall')}">${icon('bolt')} Must know · recall</a>
        ${ch.items?.cards ? `<a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, ch.id, 'cards')}">${icon('cards')} Cards</a>` : ''}
        <a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, ch.id, 'practice')}">${icon('practice')} Practice</a>
        <a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, ch.id, 'paper')}">${icon('paper')} Practice on paper</a>
        ${notesSrc ? `<a class="btn btn--plain btn--sm" href="${notesHref(null)}">${icon('book')} Our notes</a>` : ''}</div></footer>`
      : `<footer class="bk-end hl-skip"><p class="t-2">Link this PDF to one of our chapters (My books → ⋯) to see In one breath, Must know and practice beside it.</p></footer>`,
    switch: notesSrc ? {
      current: view,
      views: {
        // the notes section that matches the book section on screen (or the nearest one before it)
        notes: (headEl) => { let i = blockAt(headEl); for (; i >= 0; i--) if (match.has(i)) return notesHref(match.get(i)); return notesHref(null); },
        book: (headEl) => routeFor(cls.id, stream.id, sub.id, ch.id, 'book') + (blockAt(headEl) >= 0 ? `/${blockAt(headEl)}` : ''),
        mixed: (headEl) => routeFor(cls.id, stream.id, sub.id, ch.id, 'mixed') + (blockAt(headEl) >= 0 ? `/${blockAt(headEl)}` : ''),
      },
    } : null,
    jump,
    async render() { return renderBlocks(blocks, { meta, sections, match, notesHref: linked ? notesHref : null, colour, stanzas: flow.stanzas, recipe: !!recipe || mapped, mapped, segsOf: T.pages ? (n) => T.pages.find((pg) => pg.n === n)?.segs || [] : null, mixed: view === 'mixed' && notesSrc ? { src: notesSrc, colour, key: `${sub.id}/${ch.id}`, base: routeFor(cls.id, stream.id, sub.id, ch.id) } : null }); },
  };
  return reader({ cls, stream, sub, unit: unit || { colour, id: '', name: '' }, ch: ch || { id: meta.id, title: meta.title, number: '' }, book });
}

/** Names set in small capitals come out of the PDF as "D avID roth" or "bryanna t. PerkIns": on a short line (a
 *  writer's name, a label) close up the split letter and give each such word a capital first letter only. */
function smallCaps(t) {
  if (t.length > 40 || !/[a-z][A-Z]|\b[A-Z] [a-z]/.test(t)) return t;
  return t.replace(/\b([A-Z]) (?=[a-z]+[A-Z])/g, '$1').split(' ').map((w) => /[a-z][A-Z]/.test(w) || (/^[a-z]/.test(w) && /[a-z][A-Z]/.test(t)) ? w[0].toUpperCase() + w.slice(1).toLowerCase() : w).join(' ');
}
/** The book's blocks → one .prose element in sections (data-chunk), ready for highlights. */
async function renderBlocks(blocks, { meta, sections, match, notesHref, colour, stanzas = false, recipe = false, mapped = false, mixed = null, segsOf = null }) {
  const root = document.createElement('div');
  root.className = 'prose bk';
  if (mapped) root.dataset.mapped = '1';
  root.style.setProperty('--unit', `#${colour}`);
  if (!blocks.length || (!recipe && meta.chars < 300)) {
    root.innerHTML = `<div class="notice">${icon('info')}<div>This PDF is a scan with no text to reflow. Read it page by page: <button class="bk-see" type="button" data-page="1">open page 1</button>.</div></div>`;
    wirePages(root, meta);
    return root;
  }
  let chunk = 0, page = 0, html = '';
  const skipTitle = blocks.findIndex((b) => b.k === 'h1');
  // NCERT's own pictures: found in the PDF on this phone and drawn in where they stand on the page
  // (a layout map already placed them: blocks of kind "pic")
  const pics = mapped ? new Map() : await findPictures(blocks, meta, segsOf).catch((e) => { console.warn('pictures', e); return new Map(); });
  const picHtml = (q) => `<figure class="bk-img hl-skip" data-chunk="${chunk}" data-page="${q.p}" data-box="${[q.x0, q.y0, q.x1, q.y1].map((v) => v.toFixed(1)).join(',')}"${q.mask?.length ? ` data-mask="${q.mask.map((r) => r.map((v) => v.toFixed(0)).join(',')).join(';')}"` : ''}><button type="button" class="bk-img__ph" data-page="${q.p}" aria-label="${q.kind === 'eq' ? 'Equation' : 'Picture'} from page ${q.p}" style="aspect-ratio:${(q.x1 - q.x0).toFixed(0)}/${(q.y1 - q.y0).toFixed(0)};max-width:${q.kind === 'eq' ? `min(100%,${Math.round((q.x1 - q.x0) * 1.25)}px)` : `min(100%,max(62%,${Math.round((q.x1 - q.x0) * 1.1)}px))`}"></button></figure>`;
  const flush = (p, y = Infinity) => { const list = pics.get(p) || []; while (list.length && list[0].y1 <= y + 2) html += picHtml(list.shift()); };
  // where each matched book heading's section ends: before the next heading of the same or a higher level
  const ends = new Map();
  for (const i of match.keys()) {
    const lvl = blocks[i].k === 'h3' ? 3 : 2;
    let e = i + 1; while (e < blocks.length && !(['h1', 'h2', 'sec'].includes(blocks[e].k) || (lvl === 3 && blocks[e].k === 'h3'))) e++;
    ends.set(e, [...(ends.get(e) || []), i]);
  }
  const breathNodes = [];
  const used = new Set();
  const aside = (j) => { const s = sections[j]; if (mixed && s) { used.add(j); return `<aside class="bk-mix hl-skip" data-chunk="${chunk}" data-mix="${j}"><div class="bk-mix__k">${icon('note')} Our notes · ${esc(s.heading)}</div><div class="bk-mix__body"></div>${notesHref ? `<a class="bk-link__a" href="${notesHref(j)}">Open in our notes ${icon('chevronRight')}</a>` : ''}</aside>`; } if (!s?.breath) return ''; breathNodes.push(s.breath); return `<aside class="bk-link hl-skip" data-chunk="${chunk}"><div class="bk-link__k">${icon('bolt')} Our notes · in one breath</div><div class="bk-link__t" data-breath="${breathNodes.length - 1}"></div>${notesHref ? `<a class="bk-link__a" href="${notesHref(j)}">${esc(s.heading)} in our notes ${icon('chevronRight')}</a>` : ''}</aside>`; };
  blocks.forEach((b, i) => {
    for (const m of ends.get(i) || []) html += aside(match.get(m));
    if (b.p !== page && page) flush(page);
    if (b.y != null && !(b.k === 'v' && !b.gap)) flush(b.p, b.y); // never inside a stanza
    if (i === skipTitle || b.k === 'label') return;
    if (b.k === 'h2' || b.k === 'h1' || b.k === 'sec') chunk++;
    if (b.p !== page) { const first = !page; page = b.p; if (!first) html += `<div class="bk-pg hl-skip" data-chunk="${chunk}"><button type="button" data-page="${page}">p. ${page}</button></div>`; }
    const t = esc(smallCaps(b.t || "")), c = ` data-chunk="${chunk}"`;
    if (b.k === 'pic') html += picHtml({ ...b.crop, p: b.p, mask: b.mask, kind: b.tab ? 'table' : 'pic' }).replace('<figure class="bk-img', `<figure class="bk-img${b.tab ? ' bk-img--tab' : ''}`);
    else if (b.k === 'fig' && mapped) html += `<p class="bk-cap"${c}>${t}</p>`; // the caption, under its picture
    else if (b.k === 'sec') html += `<h2 id="bk-${i}" class="bk-sec hl-skip"${c}>${t}</h2>`; // our section name, from the recipe
    else if (b.k === 'h2' && /^[IVX]{1,5}$/.test(b.t)) html += `<p class="bk-part"${c}>${t}</p>`; // the story's own part number
    else if (b.k === 'h1' || b.k === 'h2') html += `<h2 id="bk-${i}"${c}>${t}</h2>`;
    else if (b.k === 'h3') html += `<h3 id="bk-${i}"${c}>${t}</h3>`;
    else if (b.k === 'fig') html += `<button type="button" class="bk-fig hl-skip" data-page="${b.p}"${c}>${icon('eye')}<span><span class="bk-fig__t">${t}</span><span class="bk-fig__s">See the figure on page ${b.p}</span></span></button>`;
    else if (b.k === 'eq' && b.crop) html += picHtml({ ...b.crop, p: b.p, kind: 'eq', mask: b.mask }).replace('<figure class="bk-img', '<figure class="bk-img bk-img--eq').replace('</figure>', `<figcaption class="sr-only">${t}</figcaption></figure>`);
    else if (b.k === 'eq') html += `<p class="bk-eq"${c}><span>${t}</span><button type="button" class="bk-see hl-skip" data-page="${b.p}" aria-label="See this on page ${b.p}">p. ${b.p}</button></p>`;
    else if (b.k === 'small') html += `<p class="bk-small"${c}>${t}</p>`;
    else if (b.who) html += `<p class="bk-speech"${c}><b class="bk-who hl-skip">${esc(b.who)}</b> ${t}</p>`; // a play: who speaks, then the speech
    else if (b.k === 'v') html += `<p class="bk-v${b.gap ? ' bk-v--gap' : ''}"${c}>${t}</p>`; // one printed verse line; a gap starts a stanza
    else html += `<p${stanzas ? ' class="bk-stanza"' : ''}${c}>${t}</p>`;
  });
  if (page) flush(page);
  for (const m of ends.get(blocks.length) || []) html += aside(match.get(m));
  // Mixed: our notes sections the textbook has no part for (characters, themes…) come after the text
  if (mixed) { const rest = sections.map((_, j) => j).filter((j) => !used.has(j)); if (rest.length) { html += `<h2 id="bk-more" class="bk-sec hl-skip" data-chunk="${++chunk}">More in our notes</h2>`; for (const j of rest) html += aside(j); } }
  root.innerHTML = html;
  if (mixed) await fillMixed(root, mixed);
  // In one breath lines are our Markdown (maths, bold): rendered small and safe
  if (breathNodes.length) {
    const { inlineHTML } = await import('../markdown.js');
    await Promise.all([...root.querySelectorAll('[data-breath]')].map(async (n) => { const el = await inlineHTML(breathNodes[Number(n.dataset.breath)].replace(/^([a-z])/, (m) => m.toUpperCase()).replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1')); n.replaceChildren(...el.childNodes); }));
  }
  if (root.querySelector('.bk-img')) drawPictures(root, meta);
  root._chunks = chunk + 1; root._done = new Set(Array.from({ length: chunk + 1 }, (_, k) => k));
  wirePages(root, meta);
  return root;
}

function wirePages(root, meta) {
  if (!meta.hb) root.insertAdjacentHTML('beforeend', `<p class="bk-remove hl-skip"><button type="button" class="btn btn--plain btn--sm" data-remove>${icon('trash')} Remove this PDF from this phone</button></p>`);
  root.addEventListener('click', (e) => {
    if (e.target.closest('[data-remove]')) { e.preventDefault(); e.stopPropagation(); confirmRemove(meta); return; }
    const b = e.target.closest('[data-page]'); if (!b) return; e.preventDefault(); e.stopPropagation(); openPage(meta, Number(b.dataset.page));
  });
}
/** Remove a book (to add it again later, or a newer PDF). Other chapters that share the file keep it. */
async function confirmRemove(meta) {
  const shared = (await books.list()).filter((b) => b.id !== meta.id && (b.pdf || b.id) === (meta.pdf || meta.id));
  const s = openSheet({
    title: 'Remove this PDF?',
    content: `<p class="t-subhead">It comes off this phone. You can add it again any time from the chapter's <strong>Add NCERT book</strong> button.${shared.length ? ` The same file stays for ${esc(shared.map((b) => b.title).join(', '))}.` : ''} Your highlights stay and come back when you add it again.</p><div class="row mt-4" style="gap:var(--s-2)"><button class="btn btn--plain" type="button" data-close>Keep it</button><button class="btn" type="button" data-yes style="background:var(--danger);color:#fff">Remove</button></div>`,
  });
  s.body.querySelector('[data-yes]').addEventListener('click', async () => {
    s.close(); await books.remove(meta.id); toast('Removed from this phone');
    go(meta.link ? location.hash.replace(/\/book\/.*$/, '/book') : '#/books');
  });
}

/* ---------- a page as printed (figures, tables, equations) ---------- */
let docCache = null; // { id, doc }
/** opts (Your Handbook PDF, app/views/handbook.js): doc = an open pdf.js document to show instead of the book's file;
 *  head = extra HTML for the header (a Notes link); label(n, total) = the page line. */
export async function openPage(meta, n, opts = {}) {
  const dlg = document.createElement('dialog');
  dlg.className = 'pv';
  dlg.innerHTML = `<header class="pv__top"><button class="icon-btn" type="button" data-x aria-label="Close">${icon('x')}</button><span class="pv__n tnum" aria-live="polite"></span>${opts.head || ''}<span class="row" style="gap:0"><button class="icon-btn" type="button" data-prev aria-label="Previous page">${icon('chevronLeft')}</button><button class="icon-btn" type="button" data-next aria-label="Next page">${icon('chevronRight')}</button><button class="icon-btn" type="button" data-zoom aria-label="Zoom">${icon('expand')}</button></span></header><div class="pv__scroll"><div class="pv__msg t-2">Opening page…</div><canvas hidden></canvas></div>`;
  document.body.appendChild(dlg);
  dlg.showModal();
  const close = () => setTimeout(() => { dlg.close(); dlg.remove(); }, 0); // after this key press has finished, so the reader under it stays open
  dlg.addEventListener('cancel', (e) => { e.preventDefault(); close(); });
  dlg.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); } });
  dlg.querySelector('[data-x]').addEventListener('click', close);
  dlg.querySelectorAll('[data-go]').forEach((x) => x.addEventListener('click', close)); // a link in opts.head leaves the viewer
  const canvas = dlg.querySelector('canvas'), scroller = dlg.querySelector('.pv__scroll'), msg = dlg.querySelector('.pv__msg'), label = dlg.querySelector('.pv__n');
  let zoom = 1, cur = n, task = null;
  let doc = opts.doc;
  if (!doc) {
    try { doc = await getDoc(meta); } catch (e) { msg.textContent = navigator.onLine ? 'The original PDF is not on this phone any more.' : 'The page viewer is not saved on this phone yet. Open it once while online.'; return; }
  }
  const show = async (k) => {
    cur = Math.max(1, Math.min(doc.numPages, k));
    label.textContent = opts.label ? opts.label(cur, doc.numPages) : `Page ${cur} of ${doc.numPages}`;
    const page = await doc.getPage(cur);
    const w = scroller.clientWidth - 16, dpr = Math.min(3, window.devicePixelRatio || 1);
    const base = page.getViewport({ scale: 1 });
    const scale = (w * zoom) / base.width;
    const vp = page.getViewport({ scale: scale * dpr });
    task?.cancel?.();
    canvas.width = vp.width; canvas.height = vp.height;
    canvas.style.width = `${Math.round(base.width * scale)}px`; canvas.style.height = `${Math.round(base.height * scale)}px`;
    task = page.render({ canvasContext: canvas.getContext('2d'), viewport: vp });
    try { await task.promise; msg.hidden = true; canvas.hidden = false; } catch { /* cancelled by a newer page */ }
    dlg.querySelector('[data-prev]').disabled = cur <= 1; dlg.querySelector('[data-next]').disabled = cur >= doc.numPages;
  };
  dlg.querySelector('[data-prev]').addEventListener('click', () => { show(cur - 1); scroller.scrollTo(0, 0); });
  dlg.querySelector('[data-next]').addEventListener('click', () => { show(cur + 1); scroller.scrollTo(0, 0); });
  dlg.querySelector('[data-zoom]').addEventListener('click', (e) => { zoom = zoom === 1 ? 2 : 1; e.currentTarget.innerHTML = icon(zoom === 1 ? 'expand' : 'collapse'); show(cur); });
  dlg.addEventListener('keydown', (e) => { e.stopPropagation(); if (e.key === 'ArrowRight') show(cur + 1); if (e.key === 'ArrowLeft') show(cur - 1); });
  let sx = null;
  scroller.addEventListener('touchstart', (e) => { sx = zoom === 1 && e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  scroller.addEventListener('touchend', (e) => { if (sx == null) return; const dx = e.changedTouches[0].clientX - sx; sx = null; if (Math.abs(dx) > 60) show(cur + (dx < 0 ? 1 : -1)); }, { passive: true });
  await show(n);
}

export { slug };

/* ---------- get a book from NCERT on this phone ---------- */
/** Fetch the NCERT file straight to this phone and add it; if NCERT's site does not allow that, the two-tap way. */
async function getFromNcert(code, preset = null) {
  if (!ncertDirect()) return downloadSheet(code, preset);
  const s = openSheet({ title: 'Getting the book from NCERT', content: `<p class="t-subhead">${esc(code)}.pdf from ncert.nic.in</p><div class="bk-prog mt-3"><span></span></div><p class="t-footnote t-2 mt-2" data-msg>Asking NCERT…</p>` });
  const bar = s.body.querySelector('.bk-prog span'), msg = s.body.querySelector('[data-msg]');
  let file;
  try {
    file = await fetchNcert(code, (got, total) => { if (total) bar.style.width = `${Math.round((got / total) * 100)}%`; msg.textContent = `Downloading ${MB(got)}${total ? ` of ${MB(total)}` : ''}…`; });
  } catch (e) {
    s.close();
    if (e.blocked) return downloadSheet(code, preset);
    toast(e.message || 'Could not get the book', { duration: 5000 }); return;
  }
  s.close();
  const meta = await addOne(file, preset);
  if (meta) go(bookHref(meta));
}
/** NCERT's site does not let other sites download its files, so: open the PDF on NCERT, save it, add it here. */
function downloadSheet(code, preset) {
  const s = openSheet({
    title: 'Two taps to get this book',
    content: `<p class="t-subhead t-2">NCERT’s site doesn’t let apps download its books directly, so get it this way:</p>
      <ol class="bk-steps mt-3"><li><a class="btn btn--unit btn--sm" href="${esc(ncertPdfUrl(code))}" target="_blank" rel="noopener" download>${icon('download')} Download from NCERT</a><span class="t-footnote t-2">Opens ${esc(code)}.pdf on ncert.nic.in. Save or download it to your phone.</span></li>
      <li><button class="btn btn--plain btn--sm" type="button" data-pick>${icon('plusSquare')} Open it here</button><span class="t-footnote t-2">Pick the file you just saved (usually in Downloads).</span></li></ol>
      <p class="t-footnote t-3 mt-3">The book stays on this phone. ng lays it out with its reading recipe, so you see just the chapter’s text.</p>
      <input type="file" accept="application/pdf,.pdf" hidden data-file>`,
  });
  const input = s.body.querySelector('[data-file]');
  s.body.querySelector('[data-pick]').addEventListener('click', () => input.click());
  input.addEventListener('change', async () => {
    const f = input.files[0]; if (!f) return;
    s.close();
    const meta = await addOne(f, preset);
    if (meta) go(bookHref(meta));
  });
}

/* ---------- sharing a book with members (admin and teachers; only NCERT's file code is shared) ---------- */
const canShare = (b) => !!(b.file && session()?.db && /^(admin|teacher)$/.test(session()?.role || ''));
const codeTitle = async (code, fallback = '') => { const g = (await allChapters()).filter((x) => x.ch.book?.file === code); return g.length ? g.map((x) => x.ch.title).join(' · ') : fallback || code; };

async function shareSheet(code, title) {
  const panel = document.createElement('div');
  panel.innerHTML = '<p class="t-subhead t-2">Loading members…</p>';
  const sheet = openSheet({ title: 'Share this book', content: panel });
  const c = await db();
  const { data: list, error } = c ? await c.rpc('book_share_pick', { p_file: code }) : { error: new Error('Sharing needs the online database') };
  if (error) { panel.innerHTML = `<p class="auth__err">${esc(/book_share_pick/.test(error.message || '') ? 'Run migration 012 (book shares) in Supabase first.' : errText(error))}</p>`; return; }
  const name = await codeTitle(code, title);
  const chosen = new Set();
  panel.innerHTML = `<p class="t-subhead t-2">The members you tick see <strong>${esc(name)}</strong> under My books. Their phone gets the book from NCERT and lays it out the same way. Your file is not sent, and nobody else sees the share.</p>
    ${list.length > 8 ? '<input type="search" data-q placeholder="Find a nickname" aria-label="Find a nickname" class="mt-4">' : ''}
    <div data-list class="mt-2">${list.length ? list.map((m) => `<label class="check" data-nick="${esc(m.nickname.toLowerCase())}"><input type="checkbox" value="${esc(m.id)}" ${m.shared ? 'checked disabled' : ''}><span class="grow">${esc(m.nickname)}</span><span class="t-footnote t-3">${m.shared ? 'shared' : esc(m.role === 'student' ? className(m.class) : m.role)}</span></label>`).join('') : '<p class="t-footnote t-2">No other approved members yet.</p>'}</div>
    <button class="btn btn--block mt-4" type="button" data-go disabled>Share</button>`;
  const btn = panel.querySelector('[data-go]');
  panel.querySelector('[data-q]')?.addEventListener('input', (e) => { const q = e.target.value.trim().toLowerCase(); for (const r of panel.querySelectorAll('[data-nick]')) r.hidden = !!q && !r.dataset.nick.includes(q); });
  panel.querySelector('[data-list]').addEventListener('change', (e) => {
    if (e.target.type !== 'checkbox') return;
    if (e.target.checked) chosen.add(e.target.value); else chosen.delete(e.target.value);
    btn.disabled = !chosen.size; btn.textContent = chosen.size ? `Share with ${chosen.size}` : 'Share';
  });
  btn.addEventListener('click', async () => {
    btn.disabled = true; btn.textContent = 'Sharing…';
    const { data: n, error: err } = await c.rpc('book_share', { p_file: code, p_title: name.slice(0, 120), p_to: [...chosen] });
    if (err) { toast(errText(err), { duration: 6000 }); btn.disabled = false; btn.textContent = 'Share'; return; }
    haptic('success'); sheet.close(); toast(`Shared with ${n} member${n === 1 ? '' : 's'}`);
  });
}

/** My books: books the admin or a teacher shared with this member (fetched from NCERT on tap). */
async function showShares(box, onPhone) {
  if (!box || !session()?.db) return;
  try {
    const c = await db(); if (!c) return;
    const me = session().uid;
    const { data: rows, error } = await c.from('book_shares').select('id, from_id, file, title, created_at').eq('to_id', me).order('created_at', { ascending: false });
    if (error || !rows?.length) return;
    const { data: who } = await c.from('members').select('id, nickname').in('id', [...new Set(rows.map((r) => r.from_id))]);
    const nick = new Map((who || []).map((m) => [m.id, m.nickname]));
    const items = await Promise.all(rows.map(async (r) => {
      const have = onPhone.find((b) => b.file === r.file);
      const t = await codeTitle(r.file, r.title);
      const sub = `From ${nick.get(r.from_id) || 'your teacher'} · ${have ? 'on this phone' : 'tap Get to download it from NCERT'}`;
      return `<div class="list__item has-leading"><span class="list__leading" style="background:var(--accent-soft);color:var(--accent-text)">${icon('book')}</span><span class="list__body"><span class="list__title">${esc(t)}</span><span class="list__sub">${esc(sub)}</span></span><span class="list__trailing row" style="gap:var(--s-1)">${have ? `<a class="btn btn--plain btn--sm" href="${bookHref(have)}">Open</a>` : `<button class="btn btn--unit btn--sm" type="button" data-get="${esc(r.file)}" style="--unit:#2F6FDE">Get</button>`}<button class="icon-btn" type="button" data-drop="${esc(r.id)}" aria-label="Remove from Shared with you">${icon('x')}</button></span></div>`;
    }));
    box.innerHTML = `<div class="list__header">Shared with you</div><div class="list">${items.join('')}</div>`;
    box.addEventListener('click', async (e) => {
      const g = e.target.closest('[data-get]'); if (g) return getFromNcert(g.dataset.get);
      const d = e.target.closest('[data-drop]'); if (!d) return;
      const { error: err } = await c.from('book_shares').delete().eq('id', d.dataset.drop);
      if (err) { toast(errText(err)); return; }
      d.closest('.list__item').remove(); if (!box.querySelector('.list__item')) box.innerHTML = '';
    });
  } catch (e) { console.warn('shares', e); }
}

/* ---------- a whole NCERT book at once ---------- */
const isZip = (f) => /zip$/i.test(f.type) || /\.zip$/i.test(f.name);
const newMetaId = (k) => 'b' + Date.now().toString(36) + k + Math.random().toString(36).slice(2, 5);
/** Keep one NCERT file for every chapter whose recipe names it. Returns the metas, or null. */
async function saveKnown(file, pages, parsed, code, known) {
  const pdfId = 'f' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
  const chars = parsed.blocks.reduce((n, b) => n + b.t.length, 0);
  const base = { pdf: pdfId, file: code, name: file.name, size: file.size, pages: parsed.pages, added: Date.now(), label: parsed.label, chars };
  const metas = known.map((g, k) => ({ ...base, id: newMetaId(k), title: g.ch.title, link: g.link }));
  return (await keep(metas, pdfId, pages, file)) ? metas : null;
}
/** Read one NCERT file quietly and keep it for the chapters our recipes give it. Returns the metas (empty if none). */
async function importKnown(file, all) {
  const code = fileCode(file.name);
  const known = code ? all.filter((g) => g.ch.book?.file === code) : [];
  if (!known.length) return [];
  const pages = await readPdf(file);
  return (await saveKnown(file, pages, reflow(pages), code, known)) || [];
}
/** Many PDFs, or NCERT's whole-book zip: every chapter ng has a recipe for, with one progress sheet. */
async function importFiles(files) {
  const s = openSheet({ title: 'Adding the book', content: `<div class="bk-prog mt-1"><span></span></div><p class="t-footnote t-2 mt-2" data-msg>Opening…</p>` });
  const bar = s.body.querySelector('.bk-prog span'), msg = s.body.querySelector('[data-msg]');
  const all = await allChapters();
  const pdfs = [];
  try {
    for (const f of files) {
      if (!isZip(f)) { pdfs.push(f); continue; }
      msg.textContent = `Opening ${f.name}…`;
      const { unzip } = await import('../unzip.js');
      for (const e of await unzip(f)) { const nm = e.name.split('/').pop(); if (/\.pdf$/i.test(nm) && all.some((g) => g.ch.book?.file === fileCode(nm))) pdfs.push({ lazy: e, name: nm }); }
    }
  } catch (e) { msg.textContent = e.message || 'Could not open the zip'; return null; }
  if (!pdfs.length) { msg.textContent = 'None of these files is an NCERT chapter ng has a reading recipe for yet.'; return null; }
  let last = null, done = 0, chapters = 0;
  for (const p of pdfs) {
    msg.textContent = `Reading ${p.name} (${done + 1} of ${pdfs.length})…`;
    try {
      const file = p.lazy ? new File([await p.lazy.read()], p.name, { type: 'application/pdf' }) : p;
      const metas = await importKnown(file, all);
      if (metas.length) { chapters += metas.length; last = metas[0]; }
    } catch (e) { console.warn(p.name, e); }
    done++; bar.style.width = `${Math.round((done / pdfs.length) * 100)}%`;
  }
  s.close();
  toast(chapters ? `Added ${chapters} chapter${chapters === 1 ? '' : 's'} to this phone` : 'Nothing could be added', { duration: 5000 });
  return last;
}

/** Subject page: "Get the NCERT book" for every chapter of this subject that has a reading recipe. */
export async function subjectBookCard(slot, { cls, stream, sub }) {
  const chs = (await allChapters()).filter((g) => g.sub.id === sub.id && g.cls.id === cls.id && g.ch.book?.file);
  if (!chs.length) return;
  const codes = [...new Set(chs.map((g) => g.ch.book.file))].sort();
  const onPhone = new Set((await books.list()).filter((b) => b.link?.sub === sub.id).map((b) => b.file));
  const missing = codes.filter((c) => !onPhone.has(c));
  const n = chs.length;
  const chW = `${n} chapter${n === 1 ? '' : 's'}`;
  // A small tile in the subject page's tool grid.
  slot.outerHTML = `<button class="tool pressable" type="button" data-getbook style="--unit:#${sub.colour}"><span class="tool__ic">${icon(missing.length ? 'download' : 'book', { size: 18 })}</span><span class="tool__txt"><span class="tool__t">${missing.length ? 'NCERT book' : 'NCERT book ✓'}</span><span class="tool__s">${missing.length ? (missing.length < codes.length ? `${codes.length - missing.length} of ${codes.length} files here` : `Get ${chW}, on this phone`) : `${chW} on this phone`}</span></span></button>`;
  document.querySelector('[data-getbook]')?.addEventListener('click', () => { if (missing.length) getWholeBook(missing); else toast('Open a chapter, then tap Notes to switch to the textbook'); });
}
/** Fetch every file of the book from NCERT on this phone; if NCERT refuses, the zip way. */
async function getWholeBook(codes) {
  const zips = [...new Set(codes.map((c) => c.slice(0, 5)))];
  if (!ncertDirect()) return zipSheet(zips);
  const s = openSheet({ title: 'Getting the book from NCERT', content: `<div class="bk-prog mt-1"><span></span></div><p class="t-footnote t-2 mt-2" data-msg>Asking NCERT…</p>` });
  const bar = s.body.querySelector('.bk-prog span'), msg = s.body.querySelector('[data-msg]');
  const all = await allChapters();
  let chapters = 0, done = 0;
  for (const code of codes) {
    msg.textContent = `Downloading ${code}.pdf (${done + 1} of ${codes.length})…`;
    try { chapters += (await importKnown(await fetchNcert(code), all)).length; }
    catch (e) { if (e.blocked) { s.close(); return zipSheet(zips); } console.warn(code, e); }
    done++; bar.style.width = `${Math.round((done / codes.length) * 100)}%`;
  }
  s.close();
  toast(`Added ${chapters} chapter${chapters === 1 ? '' : 's'} to this phone`, { duration: 5000 });
  go(location.hash);
}
/** NCERT's site doesn't let other sites download its files: download the whole book (one zip), then open it here. */
function zipSheet(zips) {
  const s = openSheet({
    title: 'Get the whole book in two taps',
    content: `<p class="t-subhead t-2">NCERT’s site doesn’t let apps download its books directly. This way takes two taps:</p>
      <ol class="bk-steps mt-3"><li>${zips.map((z) => `<a class="btn btn--unit btn--sm" href="${esc(`https://ncert.nic.in/textbook/pdf/${z}dd.zip`)}" target="_blank" rel="noopener">${icon('download')} Download the book from NCERT</a>`).join('')}<span class="t-footnote t-2">One zip file with every chapter (${zips.map((z) => esc(z + 'dd.zip')).join(', ')}). Save it to your phone.</span></li>
      <li><button class="btn btn--plain btn--sm" type="button" data-pick>${icon('plusSquare')} Open it here</button><span class="t-footnote t-2">Pick the zip you just saved (usually in Downloads). ng adds every chapter at once.</span></li></ol>
      <p class="t-footnote t-3 mt-3">The book stays on this phone. Nothing is uploaded.</p>
      <input type="file" accept="application/zip,.zip,application/pdf,.pdf" multiple hidden data-file>`,
  });
  const input = s.body.querySelector('[data-file]');
  s.body.querySelector('[data-pick]').addEventListener('click', () => input.click());
  input.addEventListener('change', async () => { const files = [...input.files]; if (!files.length) return; s.close(); if (await importFiles(files)) go(location.hash); });
}

/** Mixed view: each "Our notes" box gets the whole notes section (blocks, maths, figures), rendered like the notes. */
async function fillMixed(root, { src, colour, key, base }) {
  const bodies = notesBodies(src);
  const { renderMarkdown, typesetAll } = await import('../markdown.js');
  for (const box of root.querySelectorAll('[data-mix]')) {
    const md = bodies[Number(box.dataset.mix)];
    if (!md) continue;
    const n = await renderMarkdown(md, { unitColour: colour, ctx: { key, base } });
    n.querySelectorAll('h2[id], h3[id]').forEach((h) => h.removeAttribute('id')); // the reader's contents and switch use the book's headings
    box.querySelector('.bk-mix__body').replaceChildren(n);
    typesetAll(n).catch(() => {});
  }
}
/** The Markdown under each "## " heading of notes.md, in order (same order as notesSections). */
function notesBodies(src) {
  const out = []; let cur = null;
  for (const line of String(src || '').replace(/\r\n/g, '\n').split('\n')) {
    if (/^##\s+/.test(line)) { cur = []; out.push(cur); continue; }
    if (cur) cur.push(line);
  }
  return out.map((l) => l.join('\n').trim());
}
/** The book block a heading on screen belongs to (-1 when none). */
function blockAt(h) {
  for (let el = h; el; el = el.previousElementSibling || el.parentElement?.closest('.bk-mix')?.previousElementSibling) {
    const m = /^bk-(\d+)$/.exec(el.id || ''); if (m) return Number(m[1]);
    if (el.classList?.contains('prose')) break;
  }
  return -1;
}

/* ---------- NCERT's pictures and equations, cropped from the PDF on this phone ---------- */
async function getDoc(meta) {
  if (meta.doc) return meta.doc; // the Handbook: already open (app/handbook.js)
  const fid = meta.pdf || meta.id;
  if (docCache?.id !== fid) { docCache?.doc.destroy(); const blob = await books.pdf(meta); if (!blob) throw new Error('missing'); docCache = { id: fid, doc: await openPdf(blob) }; }
  return docCache.doc;
}
/** Page → pictures to draw (sorted top to bottom), and a crop box on each equation block. */
async function findPictures(blocks, meta, segsOf) {
  const byPage = new Map();
  for (const b of blocks) if (b.y != null) { const r = byPage.get(b.p) || { top: Infinity, bottom: -Infinity, list: [] }; r.top = Math.min(r.top, b.y - (b.z || 10)); r.bottom = Math.max(r.bottom, b.y1 ?? b.y); r.list.push(b); byPage.set(b.p, r); }
  if (!byPage.size) return new Map();
  const doc = await getDoc(meta);
  const imgs = await pageImages(doc, [...byPage.keys()]);
  // not a picture: a box with lines of text inside it (a page's background panel), or the same box on several pages (decoration)
  const key = (q) => [q.x0, q.y0, q.x1, q.y1].map((v) => Math.round(v / 8)).join(',');
  const seen = new Map(); for (const list of imgs.values()) for (const q of list) seen.set(key(q), (seen.get(key(q)) || 0) + 1);
  const texty = (q, p) => (segsOf ? segsOf(p) : []).filter((g) => g.t.length > 15 && g.x0 >= q.x0 - 2 && g.x1 <= q.x1 + 2 && g.y >= q.y0 && g.y <= q.y1).length > 2;
  for (const [p, list] of imgs) imgs.set(p, mergeBoxes(list.filter((q) => seen.get(key(q)) < 3 && !texty(q, p))));
  const out = new Map();
  for (const [p, r] of byPage) {
    const page = await doc.getPage(p); const { width: W } = page.getViewport({ scale: 1 });
    // only pictures between the chapter's first and last line on this page (not the exercises' pictures)
    const list = (imgs.get(p) || []).filter((q) => q.y1 > r.top - 40 && q.y0 < r.bottom + 40).map((q) => ({ ...q, p }));
    // a figure drawn with lines (no picture inside): the empty band above its caption
    for (const f of r.list.filter((b) => b.k === 'fig')) {
      if (list.some((q) => q.y1 <= f.y && q.y1 > f.y - 60)) continue;
      const above = r.list.filter((b) => b !== f && (b.y1 ?? b.y) < f.y).map((b) => b.y1 ?? b.y);
      const y0 = (above.length ? Math.max(...above) : r.top) + 6, y1 = f.y - (f.z || 10) - 2;
      if (y1 - y0 > 50) list.push({ x0: W * 0.06, x1: W * 0.94, y0, y1, p });
    }
    // equations: the printed line itself, never the extracted text (symbols come out wrong)
    for (const e of r.list.filter((b) => b.k === 'eq')) { const z = e.z || 10; e.crop = { x0: W * 0.06, x1: W * 0.94, y0: e.y - 1.25 * z, y1: (e.y1 ?? e.y) + 0.55 * z }; }
    // the book's own text beside a picture is painted out of the crop (it is already in the reflowed text)
    const segs = segsOf ? segsOf(p) : [];
    for (const q of list) q.mask = segs.filter((g) => g.x1 > q.x0 && g.x0 < q.x1 && g.y + 0.35 * g.size > q.y0 && g.y - g.size < q.y1).map((g) => [g.x0 - 1, g.y - 1.05 * g.size, g.x1 + 1, g.y + 0.4 * g.size]);
    if (list.length) out.set(p, list.sort((a, b) => a.y1 - b.y1));
  }
  return out;
}
/** Draw each picture when it comes near the screen (one page render per picture, kept as a small JPEG). */
function drawPictures(root, meta) {
  const draw = async (fig) => {
    if (fig.dataset.drawn) return; fig.dataset.drawn = '1';
    const [x0, y0, x1, y1] = fig.dataset.box.split(',').map(Number);
    try {
      const doc = await getDoc(meta);
      const mask = (fig.dataset.mask || '').split(';').filter(Boolean).map((r) => r.split(',').map(Number));
      const url = await cropPage(doc, Number(fig.dataset.page), { x0, y0, x1, y1 }, Math.min(720, root.clientWidth || 360), mask);
      if (!url) return;
      const img = new Image(); img.alt = fig.classList.contains('bk-img--eq') ? (fig.querySelector('figcaption')?.textContent || 'Equation') : `Picture from page ${fig.dataset.page}`;
      img.src = url; img.decoding = 'async';
      fig.querySelector('.bk-img__ph').replaceChildren(img); fig.classList.add('is-drawn');
    } catch (e) { console.warn('crop', e); }
  };
  const figs = [...root.querySelectorAll('.bk-img')];
  if (!('IntersectionObserver' in window)) { figs.forEach(draw); return; }
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { io.unobserve(e.target); draw(e.target); } }), { rootMargin: '1200px 0px' });
  figs.forEach((f) => io.observe(f));
}
