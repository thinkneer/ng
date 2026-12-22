import { html, raw, icon, esc, emptyState, skeletonList, toast, haptic, openSheet, unitBar } from '../ui.js';
import { data, routeFor, unitTag, className, depthFirst, LEVELS, hindiBook } from '../data.js';
import { store } from '../store.js';
import { preloadMarkdown } from '../markdown.js';
import { locked, lockedPage, memberEnd } from '../locks.js';
import { chapterSteps } from '../steps.js';

// Three tabs only: Read (full notes), Must know (recall lines), Practice (questions). Highlights + My notes live in a sheet.
const TABS = [{ id: 'notes', label: 'Read' }, { id: 'mustknow', label: 'Must know' }, { id: 'practice', label: 'Practice' }];
const TRACK = [['L', 'Learnt'], ['R1', 'Revised 1'], ['PYQ', 'PYQ set'], ['R2', 'Revised 2'], ['E', 'Exam-ready']];

export async function chapter(route) {
  preloadMarkdown(); // fetch the renderer in parallel with the index lookup
  const { cls, stream, subject: sub } = await data.resolve(route.classId, route.streamId, route.subjectId);
  if (!sub) return { title: 'Not found', tab: 'subjects', html: emptyState({ icon: 'alert', title: 'No such subject' }) };
  const deep = depthFirst(cls.id);
  // Depth-first books (after Class 12) have no exam pages: old links land on the book's page.
  if (deep && ['exam', 'exam-eve'].includes(route.chapterId)) { const { subject } = await import('./subject.js'); return subject(route); }
  if (route.chapterId === 'handbook' && sub.handbook) { const { handbookRoute } = await import('./handbook.js'); return handbookRoute({ cls, stream, sub, chId: route.tab }); }
  if (route.chapterId === 'roadmap' && sub.roadmap) { const { subjectRoadmap } = await import('./extras.js'); return subjectRoadmap({ cls, stream, sub }); }
  if (route.chapterId === 'formulas' && route.tab === 'drill') { const { recallFormulas } = await import('./recall.js'); return recallFormulas({ cls, stream, sub }); }
  if (route.chapterId === 'formulas') { const { formulaSheet } = await import('./formulas.js'); return formulaSheet({ cls, stream, sub }); }
  if (route.chapterId === 'cards') { const { unitDeck } = await import('./cards.js'); return unitDeck({ cls, stream, sub, unitId: route.tab }); }
  if (route.chapterId === 'exam') { const [{ examRoute }] = await Promise.all([import('./exam.js'), import('../exam-builder.js'), data.pattern(cls.id, sub.id).catch(() => null)]); return examRoute({ cls, stream, sub, paperId: route.tab, extra: route.extra }); }
  if (route.chapterId === 'timeline' && sub.timeline) { const { subjectTimeline } = await import('./extras.js'); return subjectTimeline({ cls, stream, sub }); }
  if (route.chapterId === 'stories' && sub.stories?.length) { const { subjectStories } = await import('./extras.js'); return subjectStories({ cls, stream, sub }); }
  if (route.chapterId === 'exam-eve') { const { examEve } = await import('./exameve.js'); return examEve({ cls, stream, sub }); }
  const { unit, chapter: ch } = data.chapterOf(sub, route.chapterId);
  if (!ch) return { title: 'Not found', tab: 'subjects', back: routeFor(cls.id, stream.id, sub.id), html: emptyState({ icon: 'alert', title: 'No such chapter', action: `<a class="btn btn--secondary" href="${routeFor(cls.id, stream.id, sub.id)}">Back to ${esc(sub.name)}</a>` }) };
  // Books after Class 12 are read in order (app/locks.js): a chapter not opened yet shows where to go instead.
  if (locked(cls, sub, ch)) return { title: `Ch ${ch.number} · ${ch.title}`, tab: 'subjects', back: routeFor(cls.id, stream.id, sub.id), backLabel: sub.name, html: lockedPage({ cls, stream, sub, ch }) };
  if (route.tab === 'read') { const { reader } = await import('./reader.js'); return reader({ cls, stream, sub, unit, ch, jump: route.extra }); }
  if (route.tab === 'book' || route.tab === 'mixed') { const { chapterBook } = await import('./books.js'); return chapterBook({ cls, stream, sub, unit, ch, where: route.extra, view: route.tab }); }
  if (route.tab === 'text' && ch.items?.fulltext) { const { reader } = await import('./reader.js'); return reader({ cls, stream, sub, unit, ch, text: true }); }
  if (route.tab === 'sheets' && ch.items?.sheets) { const { chapterSheets } = await import('./extras.js'); return chapterSheets({ cls, stream, sub, unit, ch }); }
  if (route.tab === 'paper') { const { paperChapter } = await import('./paper.js'); return paperChapter({ cls, stream, sub, unit, ch }); }
  if (route.tab === 'cards') { const { chapterDeck } = await import('./cards.js'); return chapterDeck({ cls, stream, sub, unit, ch }); }
  if (route.tab === 'recall') { const { recallChapter } = await import('./recall.js'); return recallChapter({ cls, stream, sub, unit, ch, quick: route.extra === 'quick' }); }
  if (route.tab === 'quiz') { const { quizChapter } = await import('./quiz.js'); return quizChapter({ cls, stream, sub, unit, ch, type: route.extra || 'all' }); }
  if (route.tab === 'formulas') route = { ...route, tab: 'mustknow' }; // old links
  if (route.tab === 'mynotes') route = { ...route, tab: null, openHighlights: true }; // old links: the sheet now
  const defaultTab = ch.items?.notes ? 'notes' : ch.items?.mustknow ? 'mustknow' : 'notes';
  const tab = TABS.some((t) => t.id === route.tab) ? route.tab : defaultTab;
  const key = `${sub.id}/${ch.id}`;
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  // Previous / next follow the book's order and skip chapters that are not written yet.
  const all = data.bookOrder(sub).filter((c) => c.id === ch.id || (data.chapterReady(c) && !locked(cls, sub, c)));
  const i = all.findIndex((c) => c.id === ch.id);
  const prev = all[i - 1], next = all[i + 1];
  const ctx = { sub, ch, unit, key, cls, stream, base, deep };
  const HI = { notes: 'पढ़ें', mustknow: 'ज़रूरी बातें', practice: 'प्रश्न' };
  const tabs = hindiBook(sub) ? TABS.map((t) => ({ ...t, label: HI[t.id] })) : deep ? TABS.map((t) => (t.id === 'practice' ? { ...t, label: 'Problems' } : t)) : TABS;

  return {
    title: `Ch ${ch.number} · ${ch.title}`, tab: 'subjects', back: routeFor(cls.id, stream.id, sub.id), backLabel: sub.name, unitColour: unit.colour, wide: true,
    actions: `<button class="icon-btn" type="button" data-highlights aria-label="Highlights and my notes" title="Highlights and my notes">${icon('highlight')}</button><button class="icon-btn hide-phone" type="button" data-print aria-label="Print" title="Print">${icon('print')}</button>`,
    html: html`
      ${raw(unitBar(unit, { href: unit.chapters.some((c) => c.items?.cards) ? routeFor(cls.id, stream.id, sub.id, 'cards', unit.id) : null, label: `${esc(sub.name)} · ${esc(unitTag(unit))}${esc(unit.name)}`, ...(deep || sub.verbatim ? { marks: '' } : {}), style: 'margin-top:var(--s-3)' }))}
      <h1 class="t-title" style="margin:var(--s-2) 0 var(--s-3)"><span class="t-2" style="font-weight:600">${ch.number}.</span> ${ch.title}</h1>
      <div class="segmented" role="tablist" aria-label="Chapter sections" style="--unit:#${unit.colour}">
        ${tabs.map((t) => raw(`<a class="segmented__btn" role="tab" href="${base}/${t.id}" aria-selected="${t.id === tab}" ${t.id === tab ? 'aria-current="page"' : ''}>${t.label}</a>`))}
      </div>
      <div class="with-rail mt-4">
        <section id="tab-content" role="tabpanel" aria-label="${tabs.find((t) => t.id === tab).label}" style="--unit:#${unit.colour};min-height:100vh">${skeletonList(3)}</section>
        <aside class="rail only-desktop" id="rail"></aside>
      </div>
      <div class="row row--between mt-8" style="gap:var(--s-3)">
        ${prev ? raw(`<a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, prev.id, tab)}">${icon('chevronLeft')} Ch ${prev.number}</a>`) : raw('<span></span>')}
        ${next ? raw(`<a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, next.id, tab)}">Ch ${next.number} ${icon('chevronRight')}</a>`) : ''}
      </div>`,
    async mount(el) {
      document.querySelector('[data-print]')?.addEventListener('click', async () => { const { printWithBlocks } = await import('../blocks/engine.js'); printWithBlocks(); });
      document.querySelector('[data-highlights]')?.addEventListener('click', () => openHighlights(ctx));
      if (route.openHighlights) setTimeout(() => openHighlights(ctx), 50);
      const panel = el.querySelector('#tab-content');
      const rail = el.querySelector('#rail');
      await renderTab(tab, { ...ctx, panel, rail });
      panel.style.minHeight = ''; // held the page height while loading so the Ch ‹ › row didn't jump
    },
  };
}

/** End of the Read tab. Admin: read and request (app/requests.js), an upgrade and, after the last written chapter, the next.
 *  Members, in books read in order (app/locks.js): open the next chapter. */
function requestEnd(ctx, panel) {
  const host = document.createElement('div'); host.className = 'req-end'; panel.appendChild(host);
  if (store.get('session', null)?.role === 'admin') import('../requests.js').then((m) => m.chapterEnd(host, ctx)).catch(() => {});
  else memberEnd(host, ctx); // books read in order: open the next chapter here
}

async function renderTab(tab, ctx) {
  const { panel, rail, sub, ch, unit, key } = ctx;
  const requestLink = ''; // empty chapters just say they are coming
  if (tab === 'notes' || tab === 'mustknow') {
    const exists = tab === 'notes' ? ch.items?.notes : ch.items?.mustknow;
    const src = !exists ? null : tab === 'notes' ? await data.notes(sub, ch.id) : await data.mustknow(sub, ch.id);
    if (!src) {
      const other = tab === 'notes' && ch.items?.mustknow ? `<a class="btn btn--secondary" href="${routeFor(ctx.cls.id, ctx.stream.id, sub.id, ch.id, 'mustknow')}">Open Must know</a>` : requestLink;
      panel.innerHTML = String(emptyState({ icon: tab === 'notes' ? 'book' : 'bolt', title: tab === 'notes' ? 'The full explanation for this chapter is being written' : 'Must-know lines for this chapter are coming', text: tab === 'notes' ? 'Read is the chapter explained like a tutor would; it is added chapter by chapter.' : 'Short lines and boxed formulas you can turn into flashcards.', action: other }));
      return;
    }
    const hlP = import('../highlights.js'); // in parallel: the notes go on screen without waiting for it
    const { renderMarkdown, headings } = await import('../markdown.js');
    const node = await renderMarkdown(src, { unitColour: unit.colour, ctx: { key, base: ctx.base, layer: tab } });
    if (tab === 'mustknow') {
      const { cardsFrom, summary } = await import('../recall.js');
      const n = cardsFrom(src, { subject: sub.id, chapter: ch.id }).length;
      const due = summary().byChapter[key]?.due || 0;
      panel.innerHTML = `<div class="card card--tint row mb-4" style="--unit:#${unit.colour}"><span class="list__leading">${icon('bolt')}</span><div class="grow"><div class="t-headline">${hindiBook(sub) ? 'झटपट पंक्तियाँ' : 'Quick lines'}</div><div class="t-2 t-footnote">${n} lines${n > 25 ? ', 25 a round' : ''}${due ? ` · <strong>${due} due today</strong>` : ''} · about ${Math.max(1, Math.ceil(Math.min(n, 25) / 4))} min</div></div><a class="btn btn--unit btn--sm" href="${routeFor(ctx.cls.id, ctx.stream.id, sub.id, ch.id, 'recall')}">Start</a></div>${ch.items?.cards ? `<div class="row mb-4" style="gap:var(--s-2)">${cardsButton(ctx)}</div>` : ''}`;
      if (ctx.deep) dropSection(node, /^Most-repeated/i);
      // School years (Class 9, 11) have no board paper: the same section reads "Most-asked questions" there.
      else if (/^(9|11)$/.test(ctx.cls.id)) for (const h of node.querySelectorAll('h2')) if (/^Most-repeated board questions/i.test(h.textContent)) h.textContent = 'Most-asked questions';
      panel.appendChild(node);
      if (!ctx.deep) panel.insertAdjacentHTML('beforeend', '<p class="legend"><span><span class="stars">★★★</span> most years</span><span><span class="stars">★★</span> often</span><span><span class="stars">★</span> sometimes</span><span>· estimates</span></p>');
      panel.insertAdjacentHTML('beforeend', progressSection(key, ctx.deep));
      mountProgress(panel, key);
    } else {
      // The chapter's doors as small tiles, like the subject page (Niyaz, 13 Dec 2026: no wall of buttons, no More sheet).
      panel.innerHTML = chapterTiles(ctx);
      bookButton(ctx, panel.querySelector('[data-bookbtn]'));
      panel.querySelector('[data-hl]')?.addEventListener('click', () => openHighlights(ctx));
      linksTile(ctx, panel, node, src);
      const breath = breathMarkdown(src);
      if (breath.count) {
        const open = !!store.get('breath.open', false);
        const det = document.createElement('details'); det.className = 'breath'; det.open = open;
        det.innerHTML = `<summary><span class="breath__title">${icon('bolt')} 2-minute version</span><span class="t-footnote t-2">${breath.count} sections · tap to ${open ? 'hide' : 'show'}</span></summary>`;
        // Rendered the first time it is opened (most visits leave it shut, so the page doesn't pay for it).
        let built = null;
        const build = () => (built ||= renderMarkdown(breath.md, { unitColour: unit.colour, eager: true }).then((b) => { b.classList.add('breath__body'); det.appendChild(b); hlP.then((m) => m.attach(b, `${sub.id}/${ch.id}/breath`)); }));
        if (open) await build();
        det.addEventListener('toggle', () => { if (det.open) build(); store.set('breath.open', det.open); det.querySelector('summary .t-footnote').textContent = `${breath.count} sections · tap to ${det.open ? 'hide' : 'show'}`; });
        panel.appendChild(det);
      }
      panel.appendChild(node);
      requestEnd(ctx, panel);
      // English and Hindi chapters: the words inside quotation marks in gold, as in the reader (Aa → Colour dialogue)
      if (/^(english|hindi)/.test(sub.id)) import('../dialogue.js').then((m) => m.colourDialogue(node)).catch(() => {});
    }
    const { attach } = await hlP;
    attach(node, `${sub.id}/${ch.id}/${tab}`);
    const hs = headings(node);
    if (hs.length && rail) {
      rail.innerHTML = `<h4>On this page</h4>${hs.map((h) => `<a href="#${h.id}" data-anchor>${esc(h.text)}</a>`).join('')}`;
      rail.addEventListener('click', (e) => { const a = e.target.closest('[data-anchor]'); if (!a) return; e.preventDefault(); document.getElementById(a.getAttribute('href').slice(1))?.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    }
    return;
  }
  if (tab === 'practice') {
    const q = ch.items?.questions ? await data.questions(sub, ch.id).catch(() => null) : null;
    if (!q?.length) { panel.innerHTML = String(emptyState({ icon: 'practice', title: 'No practice questions yet', text: 'Each question comes with a hint, a model answer and a step-mark scheme so you can mark yourself.', action: requestLink })); return; }
    if (ctx.deep) { problemsPanel(ctx, q); return; }
    const { typeLabel } = await import('./quiz.js');
    const counts = {}, marksOf = {}; for (const x of q) { counts[x.type] = (counts[x.type] || 0) + 1; (marksOf[x.type] ||= new Set()).add(x.marks); }
    const caseMarks = [...(marksOf.case || [4])].sort((a, b) => a - b); const caseLine = caseMarks.length > 1 ? `${caseMarks[0]}–${caseMarks.at(-1)}` : caseMarks[0];
    const order = ['mcq', 'ar', 'case', 'vsa2', 'sa3', 'la5'].filter((t) => counts[t]);
    const attempts = store.progress().attempts || [];
    const done = new Set(attempts.filter((a) => a.key === key).map((a) => a.id)).size;
    const wrong = store.mistakes().filter((m) => m.key === key).length;
    const quiz = (t) => routeFor(ctx.cls.id, ctx.stream.id, sub.id, ch.id, 'quiz') + '/' + t;
    panel.innerHTML = `<div class="card card--tint mb-4" style="--unit:#${unit.colour}">
        <div class="row"><span class="list__leading">${icon('practice')}</span><div class="grow"><div class="t-headline">${q.length} questions</div><div class="t-2 t-footnote">${done ? `${done} attempted` : 'One at a time, hint first, mark yourself'}${wrong ? ` · <strong>${wrong} in Mistakes</strong>` : ''}</div></div><a class="btn btn--unit btn--sm" href="${quiz('all')}">Start</a></div>
      </div>
      <div class="list__header" style="padding-left:0">By type</div>
      <div class="list">${order.map((t) => `<a class="list__item has-leading pressable" href="${quiz(t)}" style="--unit:#${unit.colour}"><span class="list__leading">${counts[t]}</span><span class="list__body"><span class="list__title">${typeLabel(t, marksOf[t]?.size === 1 ? [...marksOf[t]][0] : 0)}</span><span class="list__sub">${{ mcq: '1 mark · marked for you', ar: 'Assertion–Reason · 1 mark · marked for you', case: `Case / source-based · ${caseLine} marks · mark yourself`, vsa2: 'Very short answer · mark yourself', sa3: 'Short answer · step marks', la5: 'Long answer · step marks' }[t]}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`).join('')}</div>
      ${wrong ? `<div class="list mt-4"><a class="list__item has-leading pressable" href="#/practice/retry" style="--unit:var(--danger)"><span class="list__leading">${icon('flag')}</span><span class="list__body"><span class="list__title">Retry mistakes</span><span class="list__sub">All chapters in your Mistakes list</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a></div>` : ''}`;
  }
}

/** "Cards" button at the top of Read and Must know (only when the chapter has a deck). */
// Full text: the whole original work, only where it is public domain or openly licensed (chapter.json → full_text).
/** NCERT book button: "Book" when this phone has the chapter's PDF, "Add NCERT book" otherwise (Classes 9–12). */
async function bookButton({ cls, stream, sub, ch, unit }, slot) {
  if (!slot || !/^(9|10|11|12)$/.test(cls.id)) return;
  const bk = await import('../books.js').then((m) => m.books.forChapter(sub.id, ch.id)).catch(() => null);
  slot.outerHTML = chTile(routeFor(cls.id, stream.id, sub.id, ch.id, 'book'), bk ? 'book' : 'plusSquare', 'NCERT book', bk ? 'On this phone' : 'Add the chapter PDF', unit);
}

const chTile = (href, ic, title, line, unit, extra = '') => `<${href ? `a href="${href}"` : 'button type="button"'} class="tool pressable" style="--unit:#${unit.colour}" ${extra}><span class="tool__ic">${icon(ic, { size: 18 })}</span><span class="tool__txt"><span class="tool__t">${title}</span><span class="tool__s">${line}</span></span></${href ? 'a' : 'button'}>`;

/** Read, cards, paper work, full text, sheets, the NCERT book, highlights and share as one grid of small tiles. */
function chapterTiles(ctx) {
  const { cls, stream, sub, ch, unit } = ctx;
  const r = (tab) => routeFor(cls.id, stream.id, sub.id, ch.id, tab);
  const hi = hindiBook(sub);
  const ft = ch.full_text || {};
  const t = [
    chTile(r('read'), 'book', hi ? 'पढ़ें' : 'Read', ch.read_minutes ? (hi ? `लगभग ${ch.read_minutes} मिनट` : `About ${ch.read_minutes} min, full screen`) : (hi ? 'पूरे पन्ने पर' : 'Full screen'), unit),
    ch.items?.cards ? chTile(r('cards'), 'cards', hi ? 'कार्ड' : 'Cards', hi ? `${ch.cards} कार्ड` : `${ch.cards} to swipe`, unit) : '',
    chapterSteps(sub, ch).includes('paper') ? chTile(r('paper'), 'paper', hi ? 'काग़ज़ पर' : 'On paper', hi ? 'बनाइए, लिखिए, हल कीजिए' : 'A few tasks with a pen', unit) : '',
    ch.items?.fulltext ? chTile(r('text'), 'note', 'Full text', esc(ft.author || 'The whole work'), unit) : '',
    ch.items?.sheets ? chTile(r('sheets'), 'paper', 'Sheets', 'Derivations to print', unit) : '',
    /^(9|10|11|12)$/.test(cls.id) ? '<span data-bookbtn></span>' : '',
    '<span data-linksbtn hidden></span>',
    chTile(null, 'highlight', hi ? 'हाइलाइट' : 'My highlights', hi ? 'आपके नोट्स' : 'And my notes', unit, 'data-hl'),
    chTile(null, 'share', hi ? 'भेजें' : 'Share', hi ? 'किसी दोस्त को' : 'Send to a friend', unit, `data-share="page" data-share-title="${esc(`Ch ${ch.number} · ${ch.title} (${sub.name}, ${className(cls.id)})`)}"`),
  ].filter(Boolean);
  return `<div class="tools mb-4">${t.join('')}</div>`;
}

/* ---------- Links: every video and outside link in the chapter's notes, listed under the tiles (Niyaz, 15 Dec 2026) ---------- */
// Built from the rendered notes, so whatever this member may not see (admin-only videos, X cards) is already gone.
function videoMeta(src) {
  const out = {};
  for (const m of src.matchAll(/^```ng-video\s*\n([\s\S]*?)^```/gm)) {
    const v = {}; for (const l of m[1].split('\n')) { const k = l.match(/^(\w+):\s*(.*)$/); if (k) v[k[1]] = k[2].trim(); }
    if (v.id) out[v.id] = v;
  }
  return out;
}
const ytId = (s = '') => (s.match(/(?:v=|youtu\.be\/|embed\/|shorts\/)([\w-]{11})/) || s.match(/^([\w-]{11})$/) || [])[1] || '';
const host = (u) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return ''; } };

function linksTile(ctx, panel, node, src) {
  const slot = panel.querySelector('[data-linksbtn]'); if (!slot) return;
  const hi = hindiBook(ctx.sub), unit = ctx.unit;
  const meta = videoMeta(src);
  const videos = [...node.querySelectorAll('.ngb--video[id]')].map((el) => ({ el, ...(meta[el.id.replace(/^ngb-/, '')] || {}) })).filter((v) => v.title);
  const seen = new Set(), links = [];
  for (const a of node.querySelectorAll('a[href^="http"]')) {
    if (a.closest('.ngb') || seen.has(a.href)) continue;
    seen.add(a.href);
    const card = a.closest('aside');
    const kind = card?.querySelector('b')?.textContent.replace(/:$/, '').trim();
    links.push({ href: a.href, title: a.textContent.trim() || host(a.href), sub: [kind && kind !== a.textContent.trim() ? kind : '', host(a.href)].filter(Boolean).join(' · ') });
  }
  if (!videos.length && !links.length) { slot.remove(); return; }
  const n = (k, one, many) => (k ? `${k} ${k === 1 ? one : many}` : '');
  const line = hi ? [videos.length ? `${videos.length} वीडियो` : '', links.length ? `${links.length} लिंक` : ''].filter(Boolean).join(' · ') : [n(videos.length, 'video', 'videos'), n(links.length, 'link', 'links')].filter(Boolean).join(' · ');
  slot.outerHTML = chTile(null, 'play', hi ? 'लिंक' : 'Links', line, unit, 'data-links aria-expanded="false" aria-controls="ch-links"');
  const fmt = (t) => { if (!t) return ''; if (/:/.test(t)) return t; const s = Number(t); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
  const box = document.createElement('div');
  box.id = 'ch-links'; box.className = 'ch-links mb-4'; box.hidden = true; box.style.setProperty('--unit', `#${unit.colour}`);
  box.innerHTML = `${videos.length ? `<div class="list__header" style="padding-left:0">${hi ? 'वीडियो' : 'Videos'}</div>
    <div class="list">${videos.map((v, i) => `<button type="button" class="list__item has-leading pressable ch-links__v" data-v="${i}"><img class="ch-links__thumb" src="https://i.ytimg.com/vi/${encodeURIComponent(ytId(v.youtube))}/mqdefault.jpg" alt="" loading="lazy" width="80" height="45"><span class="list__body"><span class="list__title">${esc(v.title)}</span><span class="list__sub">${esc(v.channel || 'YouTube')}${v.start ? ` · ${esc(fmt(v.start))}${v.end ? `–${esc(fmt(v.end))}` : ''}` : ''}</span></span><span class="list__trailing">${icon('play', { class: 'chev' })}</span></button>`).join('')}</div>` : ''}
    ${links.length ? `<div class="list__header" style="padding-left:0;margin-top:var(--s-3)">${hi ? 'लिंक' : 'Links'}</div>
    <div class="list">${links.map((l) => `<a class="list__item has-leading pressable" href="${esc(l.href)}" target="_blank" rel="noopener noreferrer"><span class="list__leading">${icon('external')}</span><span class="list__body"><span class="list__title">${esc(l.title)}</span><span class="list__sub">${esc(l.sub)}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`).join('')}</div>` : ''}`;
  const tools = panel.querySelector('.tools');
  tools.after(box);
  const btn = tools.querySelector('[data-links]');
  btn.addEventListener('click', () => { box.hidden = !box.hidden; btn.setAttribute('aria-expanded', String(!box.hidden)); haptic(); });
  // A video row opens the video where it sits in the notes and starts it.
  box.addEventListener('click', (e) => {
    const b = e.target.closest('[data-v]'); if (!b) return;
    const el = videos[Number(b.dataset.v)].el;
    const go = () => el.scrollIntoView({ block: 'center' });
    go();
    // The block renders once it is near the screen; then scroll again (sections above may have grown) and start it.
    const play = () => { go(); el.querySelector('.ngv__play')?.click(); };
    if (el.querySelector('.ngv__play')) play();
    else new MutationObserver((_, o) => { if (el.querySelector('.ngv__play')) { o.disconnect(); play(); } }).observe(el, { childList: true, subtree: true });
  });
}

function cardsButton({ cls, stream, sub, ch, unit }) {
  if (!ch.items?.cards) return '';
  return `<a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id, ch.id, 'cards')}" style="--unit:#${unit.colour}">${icon('cards')} Cards <span class="t-2 tnum">${ch.cards}</span></a>`;
}

/* ---------- 2-minute version: the "In one breath" paragraphs of notes.md, in order ---------- */
function breathMarkdown(src) {
  const out = []; let heading = '';
  for (const raw of src.replace(/\r\n/g, '\n').split('\n')) {
    const h = raw.match(/^##\s+(.+)$/); if (h) { heading = h[1].trim(); continue; }
    const m = raw.match(/^\*\*(?:In one breath|एक साँस में):\*\*\s*(.+)$/);
    if (m) out.push(`- **${heading.replace(/\*\*/g, '')}** — ${m[1].trim()}`);
  }
  return { md: out.join('\n'), count: out.length };
}

/* ---------- Depth-first books: problems by level, no marks or types ---------- */
function problemsPanel(ctx, q) {
  const { panel, sub, ch, unit, key } = ctx;
  const attempts = store.progress().attempts || [];
  const done = new Set(attempts.filter((a) => a.key === key).map((a) => a.id)).size;
  const wrong = store.mistakes().filter((m) => m.key === key).length;
  const quiz = (t) => routeFor(ctx.cls.id, ctx.stream.id, sub.id, ch.id, 'quiz') + '/' + t;
  const levels = LEVELS.map((l) => ({ ...l, n: q.filter((x) => l.types.includes(x.type)).length })).filter((l) => l.n);
  panel.innerHTML = `<div class="card card--tint mb-4" style="--unit:#${unit.colour}">
      <div class="row"><span class="list__leading">${icon('practice')}</span><div class="grow"><div class="t-headline">${q.length} problems, easy to deep</div><div class="t-2 t-footnote">${done ? `${done} worked through` : 'No clock. Work each one on paper, then compare with the worked solution'}${wrong ? ` · <strong>${wrong} to revisit</strong>` : ''}</div></div><a class="btn btn--unit btn--sm" href="${quiz('all')}">Start</a></div>
    </div>
    <div class="list__header" style="padding-left:0">By depth</div>
    <div class="list">${levels.map((l) => `<a class="list__item has-leading pressable" href="${quiz(l.id)}" style="--unit:#${unit.colour}"><span class="list__leading">${l.n}</span><span class="list__body"><span class="list__title">${l.label}</span><span class="list__sub">${l.sub}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`).join('')}</div>
    ${wrong ? `<div class="list mt-4"><a class="list__item has-leading pressable" href="#/practice/retry" style="--unit:var(--danger)"><span class="list__leading">${icon('flag')}</span><span class="list__body"><span class="list__title">Revisit</span><span class="list__sub">Problems you checked off at under half</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a></div>` : ''}`;
}

/** Remove a "## …" section (heading and everything up to the next h2) from rendered Markdown. */
function dropSection(node, re) {
  const h = [...node.querySelectorAll('h2')].find((x) => re.test(x.textContent.trim()));
  if (!h) return;
  let n = h.nextSibling;
  while (n && !(n.nodeType === 1 && n.tagName === 'H2')) { const nx = n.nextSibling; n.remove(); n = nx; }
  h.remove();
}

/* ---------- Progress (small section at the foot of Must know) ---------- */
// Depth-first books keep the same keys (saved progress stays) but name the steps for understanding.
const TRACK_DEEP = { PYQ: 'Problems worked', E: 'Can explain it' };
function progressSection(key, deep) {
  const t = store.tracker(key);
  return `<div class="card mt-6" data-tracker>
    <div class="t-headline">Progress</div>
    <div class="row mt-3" style="gap:var(--s-1);flex-wrap:wrap">${TRACK.map(([k, label]) => `<button class="chip" type="button" data-track="${k}" aria-pressed="${!!t[k]}" title="${deep ? TRACK_DEEP[k] || label : label}">${deep && k === 'PYQ' ? 'P' : k}</button>`).join('')}<span class="grow"></span>
      <label class="row t-footnote t-2" style="margin:0;gap:var(--s-2)">Confidence <select data-conf aria-label="Confidence 1 to 5" style="width:auto;min-height:2rem;padding:0.2rem 1.6rem 0.2rem 0.6rem;font-size:0.875rem"><option value="">–</option>${[1, 2, 3, 4, 5].map((n) => `<option value="${n}" ${t.confidence === n ? 'selected' : ''}>${n}</option>`).join('')}</select></label></div>
    <p class="t-footnote t-3 mt-2">${deep ? 'L learnt · R1, R2 revised · P problems worked on paper · E can explain it to a friend' : 'L learnt · R1, R2 revised · PYQ past-paper set done · E exam-ready'}</p>
  </div>`;
}
function mountProgress(panel, key) {
  const box = panel.querySelector('[data-tracker]'); if (!box) return;
  box.addEventListener('click', (e) => {
    const b = e.target.closest('[data-track]'); if (!b) return;
    const on = !store.tracker(key)[b.dataset.track];
    store.setTracker(key, { [b.dataset.track]: on }); b.setAttribute('aria-pressed', String(on)); haptic(on ? 'success' : 'light');
  });
  box.querySelector('[data-conf]').addEventListener('change', (e) => { store.setTracker(key, { confidence: e.target.value ? Number(e.target.value) : undefined }); haptic(); });
}

/* ---------- Highlights + My notes sheet ---------- */
async function openHighlights({ key, sub, ch, cls, stream }) {
  const { listForChapter, jumpTo } = await import('../highlights.js');
  const hs = listForChapter(key);
  const layerName = { notes: 'Read', mustknow: 'Must know', formulas: 'Formula sheet', breath: '2-minute version', exameve: 'Exam eve', book: 'NCERT book (on this phone)' };
  const list = hs.length
    ? `<div class="list">${hs.map((h) => { const layer = h.layer.split('/').pop(); const target = layer === 'formulas' ? routeFor(cls.id, stream.id, sub.id, 'formulas') : layer === 'exameve' ? routeFor(cls.id, stream.id, sub.id, 'exam-eve') : routeFor(cls.id, stream.id, sub.id, ch.id, layer === 'breath' ? 'notes' : layer); return `<a class="list__item hl-item" href="${target}" data-jump="${esc(h.id)}"><span class="hl-item__bar hl-bg--${h.color}"></span><span class="list__body"><span class="list__title hl-item__q">${esc(h.exact)}</span>${h.note ? `<span class="list__sub hl-item__n">${esc(h.note)}</span>` : ''}<span class="list__sub">${layerName[layer] || layer}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`; }).join('')}</div>`
    : `<div class="notice">${icon('highlight')}<div>Select any words in Read, Must know or the formula sheet, then pick a colour. Add a note if you like. They collect here.</div></div>`;
  const s = openSheet({
    title: 'Highlights', closeLabel: 'Done',
    content: `${list}
      <div class="list__header" style="padding-left:0;margin-top:var(--s-4)">My notes</div>
      <div class="mynotes"><label for="mynote" class="sr-only">Your notes for this chapter</label><textarea id="mynote" rows="5" placeholder="Formulas you keep forgetting, traps from your tests, things your teacher stressed…"></textarea>
      <div class="row row--between mt-2"><span class="t-footnote t-3" id="mynote-status">Saved on this device</span><button class="btn btn--sm btn--ghost" type="button" id="mynote-clear">Clear</button></div></div>`,
  });
  s.body.addEventListener('click', (e) => { const a = e.target.closest('[data-jump]'); if (!a) return; s.close(); jumpTo(a.dataset.jump, a.getAttribute('href')); e.preventDefault(); });
  const ta = s.body.querySelector('#mynote'); const status = s.body.querySelector('#mynote-status');
  ta.value = store.myNote(key);
  let t;
  ta.addEventListener('input', () => { status.textContent = 'Saving…'; clearTimeout(t); t = setTimeout(() => { store.setMyNote(key, ta.value); status.textContent = 'Saved on this device'; }, 400); });
  s.body.querySelector('#mynote-clear').addEventListener('click', () => {
    const old = ta.value; if (!old) return; ta.value = ''; store.setMyNote(key, '');
    toast('Notes cleared', { action: 'Undo', onAction: () => { store.setMyNote(key, old); } });
  });
}
