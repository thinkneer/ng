// Reading mode: full-screen, distraction-free view of a chapter's notes (+ formula sheet).
// Route: #/<class>/<stream>/<subject>/<chapter>/read
// Full text (#/…/<chapter>/text): the same reader showing the whole original work (fulltext.md), opened full screen.
// When NCERT prints only a part of the work (full_text.textbook), /text shows that part, and /text/full the whole work
// (/text/on: the whole work, opened where the textbook stops).
// Three controls only: Contents, Aa (size · font · paper · layout) and Full screen. Scroll or Pages layout.
import { html, raw, icon, esc, emptyState, haptic, openSheet, paperBox, mostlyHindi } from '../ui.js';
import { data, routeFor, unitTag, depthFirst } from '../data.js';
import { store } from '../store.js';
import { colourDialogue, isLanguage, applyDialoguePref } from '../dialogue.js';
import { state } from '../steps.js';
import { extract } from '../extract.js';
import { adminFold, foldStories, readEnd } from './steps.js';

const SIZES = [15, 16, 17, 18, 19, 21, 23, 26];
const PAPERS = [['auto', 'Auto'], ['light', 'Light'], ['sepia', 'Sepia'], ['gray', 'Gray'], ['dark', 'Dark'], ['night', 'Night'], ['bedtime', 'Dim']];
const DEFAULTS = { size: 18, font: 'serif', paper: 'auto', mode: 'scroll', align: 'justify', spacing: 'normal' };
const prefs = () => ({ ...DEFAULTS, ...store.get('reader', {}) });
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

// lib (Library books, #/library/read/<id>): { key, title, ft, load, artBase, back, colour } in place of a chapter.
// book (My books, the student's own PDF read on this device; app/views/books.js): { key, back, title, topLabel, head, foot, render, switch, jump }.
// jump: where to open instead of the saved place (an element id, or the slug of a notes heading).
// The three ways to read a chapter that has its NCERT book: our notes, the textbook itself, or both together
const VIEWS = {
  notes: { label: 'Notes', icon: 'note', sub: 'Our notes, explained like a friend' },
  book: { label: 'Textbook', icon: 'book', sub: 'The NCERT text, with In one breath after each part' },
  mixed: { label: 'Mixed', icon: 'layers', sub: 'Each part of the textbook, then our notes on it' },
};
export async function reader({ cls, stream, sub, unit, ch, text = false, whole = null, lib = null, book = null, jump = null }) {
  if (lib) { text = true; unit = { colour: lib.colour, id: '', name: '' }; ch = { id: lib.key, title: lib.title, number: '' }; }
  if (book) jump = book.jump;
  const BOOK = book; // (inside mount, `book` is the page element)
  // Our notes ↔ the student's NCERT book: one tap switches, at the same section
  let sw = book?.switch || null;
  if (!book && !lib && !text && /^(9|10|11|12)$/.test(cls.id)) {
    const B = await import('../books.js').catch(() => null);
    const bk = B && await B.books.forChapter(sub.id, ch.id).catch(() => null);
    // Notes · Textbook · Mixed when the chapter has a reading recipe or the book is on this phone
    if (bk || ch.book) {
      const at = (tab) => (h) => routeFor(cls.id, stream.id, sub.id, ch.id, tab) + (h && bk ? '/n-' + B.slug(h.textContent) : '');
      sw = { current: 'notes', views: { notes: () => null, book: at('book'), mixed: at('mixed') } };
    }
  }
  const all = lib || book ? [] : data.allChapters(sub);
  const i = all.findIndex((c) => c.id === ch.id);
  const prev = all[i - 1];
  let next = all[i + 1];
  if (next && cls) { const { locked } = await import('../locks.js'); if (locked(cls, sub, next)) next = null; }
  const base = lib ? lib.back : book ? book.back : routeFor(cls.id, stream.id, sub.id, ch.id);
  const K = lib ? `library/${lib.key}` : book ? book.key : `${sub.id}/${ch.id}`;
  const posKey = `reader.pos.${K}${text ? (ch.full_text?.textbook && !whole && !lib ? '/textbook' : '/text') : book ? '/book' : ''}`;
  const ft = lib ? lib.ft : text ? (ch.full_text || {}) : null;
  // tb: this chapter's textbook part, when it is shorter than the full text; part: showing only that
  const tb = text && !lib ? ft.textbook || null : null, part = !!tb && !whole;
  if (tb && whole === 'on') jump = 'after-textbook';
  const p = prefs();
  // English, Hindi and Library reading: the words inside quotation marks in gold (Aa → Colour dialogue)
  const lit = !!lib || isLanguage(sub);

  return {
    title: book ? `${book.title} · book` : part ? `${tb.title} · textbook text` : text ? `${ft.title || ch.title} · full text` : `${ch.title} · reading`, tab: 'subjects', fullscreen: true, unitColour: unit.colour,
    html: html`<div class="rd${text ? ' rd--text' : ''}" id="rd" data-paper="${p.paper}" data-font="${p.font}" data-mode="${p.mode}" data-align="${p.align}" data-spacing="${p.spacing}" style="--unit:#${unit.colour};--rd-size:${p.size}px">
      <header class="rd__top" id="rd-top">
        <a class="icon-btn" href="${base}" aria-label="Close reading mode">${raw(icon('x'))}</a>
        <div class="rd__title truncate">${book ? raw(`<span class="rd__title-sub">${esc(book.topLabel)}</span>${esc(book.title)}`) : part ? raw(`<span class="rd__title-sub">NCERT text · </span>${esc(tb.title)}`) : text ? raw(`<span class="rd__title-sub">${ft.form === 'summary' ? 'Summary' : 'Full text'} · </span>${esc(ft.title || ch.title)}`) : raw(`<span class="rd__title-sub">Ch ${ch.number} · </span>${esc(ch.title)}`)}</div>
        <div class="row" style="gap:0">
          ${sw ? raw(`<button class="rd__switch" type="button" data-switch title="Read as notes, textbook or both, at the same place">${icon(VIEWS[sw.current].icon)}<span>${VIEWS[sw.current].label}</span>${icon('chevronDown')}</button>`) : ''}
          <button class="icon-btn rd__blind-go" type="button" data-blind aria-label="Rolling page: read hands-free" title="Rolling page">${raw(icon('play'))}</button>
          <button class="icon-btn" type="button" data-contents aria-label="Contents">${raw(icon('menu'))}</button>
          <button class="icon-btn" type="button" data-aa aria-label="Text and page settings"><span class="rd__aa">Aa</span></button>
        </div>
      </header>
      <div class="rd__stage" id="rd-stage">
        <article class="rd__book" id="rd-book">
          ${book ? raw(book.head) : part ? raw(partHead(ft)) : text ? raw(fullTextHead(ft, ch, lib ? lib.artBase : `${sub.path}/${ch.id}`)) : raw(`<div class="rd__unit">${esc(sub.name)} · ${esc(unitTag(unit))}${esc(unit.name)}</div><h1 class="rd__h1">${esc(ch.title)}</h1>`)}
          <div id="rd-content"><div class="skeleton" style="height:1.2em;width:80%"></div><div class="skeleton mt-2" style="height:1.2em;width:95%"></div><div class="skeleton mt-2" style="height:1.2em;width:70%"></div></div>
          ${book ? raw(book.foot) : ''}${part ? raw(partFoot(ft, `${sub.path}/${ch.id}`, (x) => routeFor(cls.id, stream.id, sub.id, ch.id, x))) : text ? raw(fullTextFoot(ft, lib ? lib.back : routeFor(cls.id, stream.id, sub.id, ch.id, 'notes'), lib ? 'Back to the book' : 'Back to the notes')) : ''}
          ${!book && (lib || !text) ? raw('<div class="req-end" id="rd-req"></div>') : ''}
          <nav class="rd__nav" aria-label="Chapters"${text || book || !state(sub, ch).open.extras ? ' hidden' : ''}>
            ${prev ? raw(`<a class="btn btn--plain" href="${routeFor(cls.id, stream.id, sub.id, prev.id, 'read')}">${icon('chevronLeft')}<span class="truncate">Ch ${prev.number} · ${esc(prev.title)}</span></a>`) : raw('<span></span>')}
            ${next ? raw(`<a class="btn btn--plain" href="${routeFor(cls.id, stream.id, sub.id, next.id, 'read')}"><span class="truncate">Ch ${next.number} · ${esc(next.title)}</span>${icon('chevronRight')}</a>`) : ''}
          </nav>
          <span class="rd__end" id="rd-end"></span>
        </article>
      </div>
      <footer class="rd__foot" id="rd-foot">
        <div class="rd__track"><span id="rd-bar"></span></div>
        <span class="tnum" id="rd-left"></span>
        <button class="rd__full" type="button" data-full aria-label="Full screen" title="Full screen (f)">${raw(icon('expand'))}</button>
        <span class="tnum" id="rd-right"></span>
      </footer>
      <button class="rd__exit" type="button" data-exit hidden aria-label="Exit full screen">${raw(icon('x'))}</button>
    </div>`,
    async mount(el) {
      // The end of Read: one button on to the next step (./steps.js). Folded, for the admin only: an upgrade, and the next
      // chapter or a book like this one (app/requests.js), and the Explained on X cards of the notes.
      const rq = el.querySelector('#rd-req');
      const tools = (n = null) => adminFold(rq, (root) => import('../requests.js').then((m) => (lib ? m.libraryEnd(root, { key: lib.key, title: lib.title }) : m.chapterEnd(root, { cls, stream, sub, ch }))).catch(() => {}), n);
      if (rq && !lib) readEnd(rq, { cls, stream, sub, ch }, { reader: true });
      tools();
      const rd = el.querySelector('#rd'), stage = el.querySelector('#rd-stage'), book = el.querySelector('#rd-book'), content = el.querySelector('#rd-content');
      const left = el.querySelector('#rd-left'), right = el.querySelector('#rd-right'), bar = el.querySelector('#rd-bar');
      const R = { pages: 1, page: 0, W: 0, minutes: 1, headings: [] };
      applyPaper(rd, prefs().paper);

      // ----- content -----
      const [notes, formulas] = BOOK ? [null, null] : text ? [await (lib ? lib.load() : data.fulltext(sub, ch.id)).then((t) => (part ? extract(t, tb) : t)).catch(() => null), null] : await Promise.all([ch.items?.notes ? data.notes(sub, ch.id) : ch.items?.mustknow ? data.mustknow(sub, ch.id) : null, ch.items?.formulas ? data.formulas(sub, ch.id) : null]);
      if (BOOK) {
        const { attach } = await import('../highlights.js');
        const n = await BOOK.render();
        content.replaceChildren(n); attach(n, `${K}/book`);
        R.headings = [...content.querySelectorAll('h2')].map((h) => ({ id: h.id, text: h.textContent }));
        R.minutes = Math.max(1, Math.round((content.textContent.match(/\S+/g) || []).length / 200));
      } else if (!notes && !formulas) {
        content.innerHTML = String(emptyState({ icon: 'book', title: 'Nothing to read yet', text: 'Notes for this chapter are on their way.', action: `<a class="btn btn--secondary" href="${base}">Back to chapter</a>` }));
      } else {
        const [{ renderMarkdown, typesetAll }, { attach }] = await Promise.all([import('../markdown.js'), import('../highlights.js')]);
        let formulasReady = Promise.resolve();
        R.typesetAll = async () => { await formulasReady; await Promise.all([...content.querySelectorAll('.prose')].map((n) => typesetAll(n))); };
        const measure = () => {
          R.headings = [...content.querySelectorAll('h2')].map((h) => ({ id: h.id, text: h.textContent }));
          R.minutes = Math.max(1, Math.round((content.textContent.match(/\S+/g) || []).length / 200));
        };
        content.replaceChildren();
        if (notes) {
          const n = await renderMarkdown(notes, { unitColour: unit.colour, ctx: { key: K, base }, imgBase: text ? (lib ? lib.artBase : `${sub.path}/${ch.id}`) : null });
          // pictures in fulltext.md are written art/<file>; they live in the chapter folder
          if (text) { const ab = `${lib ? lib.artBase : `${sub.path}/${ch.id}`}/art/`; n.querySelectorAll('img').forEach((img) => { if (!(img.getAttribute('src') || '').startsWith(ab)) img.remove(); }); }
          if (lib?.breaths) await addBreaths(n, await lib.breaths(), lib.breathWords || {}, rd);
          if (lib?.audio) (await import('../listen.js')).addListen(n, lib.audio, { key: lib.key, title: lib.title, rd });
          if (lib) (await import('../locks.js')).libChapters(n, lib.key, lib.title);
          if (mostlyHindi(n.textContent)) n.lang = 'hi'; // no hyphenation for Devanagari (styles/reader.css)
          if (text) { if (HI(ft.title)) n.lang = 'hi'; if (ft.ornaments) n.classList.add('ce-orn'); dropCaps(n); n.querySelectorAll('h2').forEach((h) => { if (h !== n.firstElementChild) h.insertAdjacentHTML('beforebegin', fleuron('ce-orn-rule ce-orn-rule--h')); }); poetCard(el, { lib, chRoute: lib ? null : routeFor(cls.id, stream.id, sub.id, ch.id) }); await chapterOpeners(n, lib?.openers ? await lib.openers().catch(() => null) : null, lib ? lib.artBase : `${sub.path}/${ch.id}`); splitParts(n); }
          if (tb) part ? deeperLink(el, routeFor(cls.id, stream.id, sub.id, ch.id)) : markTextbookEnd(n, tb);
          if (!text) { tools(n); foldStories(n, { sub, ch }, jump); }
          content.appendChild(n); attach(n, `${K}/${part ? 'textbook' : text ? 'text' : ch.items?.notes ? 'notes' : 'mustknow'}`);
        }
        if (formulas) {
          const h = document.createElement('h2'); h.className = 'rd__divider'; h.id = 'formula-sheet'; h.textContent = depthFirst(cls.id) ? (cls.id === 'languages' ? 'Key rules' : 'Key equations') : 'Formula sheet';
          const holder = document.createElement('div');
          content.append(h, holder);
          const build = async () => { const fm = await renderMarkdown(formulas, { unitColour: unit.colour }); holder.replaceWith(fm); attach(fm, `${sub.id}/${ch.id}/formulas`); measure(); };
          // The formula sheet sits at the end: on a fresh open it is built once the notes are on screen. When the
          // student resumes part-way, it is built first so the saved position lands exactly where they left off.
          if (store.get(posKey, 0) > 0.02 || !notes) await build();
          else formulasReady = new Promise((done) => (window.requestIdleCallback || setTimeout)(() => build().then(done, done), { timeout: 2500 }));
        }
        measure();
      }

      if (lit) colourDialogue(content);

      // ----- layout: scroll or pages -----
      const fraction = () => (prefs().mode === 'pages' ? (R.pages > 1 ? R.page / (R.pages - 1) : 0) : (rd.scrollHeight - rd.clientHeight > 0 ? rd.scrollTop / (rd.scrollHeight - rd.clientHeight) : 0));
      const foot = () => {
        let done;
        if (prefs().mode === 'pages') { done = R.pages > 1 ? (R.page + 1) / R.pages : 1; left.textContent = `${R.page + 1} of ${R.pages}`; }
        else { done = fraction(); left.textContent = `${Math.round(done * 100)}%`; }
        const mn = Math.ceil(R.minutes * (1 - done)), pl = (R.starts && R.starts[R.part + 1] != null ? R.starts[R.part + 1] : R.pages) - R.page - 1, hi = rd.querySelector('#rd-content > [lang="hi"]');
        const where = paged() ? (hi ? ' इस भाग में' : ' in chapter') : '';
        right.textContent = prefs().mode === 'pages' && R.pages > 1
          ? (pl > 0 ? (hi ? `${pl} पृष्ठ बाक़ी${where}` : `${pl} page${pl > 1 ? 's' : ''} left${where}`) : (hi ? 'अंतिम पृष्ठ' : 'Last page'))
          : mn > 0 ? (hi ? `${mn} मिनट बाक़ी${where}` : `${mn} min left${where}`) : 'Done';
        bar.style.width = (done * 100).toFixed(1) + '%';
      };
      let saveT;
      // One chapter at a time (Niyaz, 19 Dec 2026: "chapter must not scroll up or after current chapter"): a full text in
      // parts shows only the part being read; its end card, Contents or the Previous link change part, each opening at the top.
      const parts = [...content.querySelectorAll('.ch-part')];
      const around = parts.length ? [...book.children].filter((x) => x !== content && !x.matches('.rd__nav, .rd__end')) : [];
      const before = around.filter((x) => x.compareDocumentPosition(content) & Node.DOCUMENT_POSITION_FOLLOWING);
      const after = around.filter((x) => !before.includes(x));
      R.part = parts.length ? Math.max(0, Math.min(parts.length - 1, store.get(`${posKey}.part`, 0))) : 0;
      // The whole book flows as one, every part opening on a fresh page (Niyaz, 19 Dec 2026: going back between parts
      // got stuck on his phone; "remove lock … just ensure that new chapter starts at new page"). One place per layout.
      const paged = () => parts.length && prefs().mode === 'pages';
      const flow = () => parts.length > 0;
      const pk = () => (!parts.length ? posKey : paged() ? `${posKey}.pages` : `${posKey}.flow`);
      const showPart = (i) => {
        R.part = i; store.set(`${posKey}.part`, i);
        const all = flow();
        parts.forEach((x, k) => { x.hidden = !all && k !== i; });
        before.forEach((x) => { x.hidden = !all && i !== 0; });
        after.forEach((x) => { x.hidden = !all && i !== parts.length - 1; });
        R.headings.length && (R.minutes = Math.max(1, Math.round(((paged() ? parts[i] : content).textContent.match(/\S+/g) || []).length / 200)));
      };
      if (parts.length) {
        showPart(R.part);
      }
      const savePos = () => { clearTimeout(saveT); saveT = setTimeout(() => { const f = fraction(); store.set(pk(), f); if (!text && cls) store.set('reader.last', { cls: cls.id, stream: stream.id, sub: sub.id, ch: ch.id, title: ch.title, number: ch.number, subject: sub.name, colour: unit.colour, f, t: Date.now() }); }, 300); };
      const goTo = (n, animate = true) => {
        // turning past the last page of a part opens the next part (and before the first, the end of the one before)
        R.page = Math.max(0, Math.min(R.pages - 1, n));
        if (paged() && R.starts) { let i = 0; R.starts.forEach((p, k) => { if (p <= R.page) i = k; }); if (i !== R.part) { R.part = i; store.set(`${posKey}.part`, i); R.minutes = Math.max(1, Math.round((parts[i].textContent.match(/\S+/g) || []).length / 200)); } }
        book.style.transition = animate && !reduced() ? '' : 'none';
        book.style.transform = `translate3d(${-R.page * R.W}px,0,0)`;
        foot(); savePos();
      };
      let typesetDone = false, blind = null, held = null;
      const layout = (f = fraction()) => {
        rd.dataset.mode = prefs().mode;
        if (prefs().mode === 'pages' && blind?.active()) blind.stop();
        if (parts.length) showPart(R.part); // also sets the minutes for this layout (a part in Pages, the book in Scroll)
        if (prefs().mode === 'pages' && !typesetDone && R.typesetAll) { typesetDone = true; R.typesetAll().then(() => layout()); } // relayout at the current place, not the one from before typesetting
        if (prefs().mode !== 'pages') {
          ['width', 'height', 'columnWidth', 'columnGap', 'transition', 'transform'].forEach((k) => { book.style[k] = ''; });
          R.pages = 1; R.page = 0;
          requestAnimationFrame(() => { if (f > 0 || rd.scrollTop > 0) rd.scrollTo({ top: f * (rd.scrollHeight - rd.clientHeight), behavior: 'instant' }); foot(); });
          return;
        }
        rd.scrollTo({ top: 0, behavior: 'instant' });
        const W = stage.clientWidth, H = stage.clientHeight, M = W < 520 ? 20 : 48;
        const colW = W - 2 * M;
        Object.assign(book.style, { width: colW + 'px', height: H + 'px', columnWidth: colW + 'px', columnGap: (2 * M) + 'px', transition: 'none', transform: 'translate3d(0,0,0)' });
        R.W = W;
        const end = el.querySelector('#rd-end'); if (!end) return; // the reader was left while a re-layout was waiting
        const pr = book.getBoundingClientRect(), er = end.getBoundingClientRect();
        R.pages = Math.max(1, Math.floor((er.left - pr.left + 1) / W) + 1);
        R.starts = paged() ? parts.map((x) => pageOf(x.querySelector(':scope > .ch-open') || x)) : null;
        const at = held && el.querySelector('#' + CSS.escape(held)); // fonts and pictures still settling: stay on the place asked for
        goTo(at ? pageOf(at.closest('.ch-open') || at) : Math.round(f * (R.pages - 1)), false);
      };
      const pageOf = (node) => Math.max(0, Math.floor((node.getBoundingClientRect().left - book.getBoundingClientRect().left + 2) / (R.W || 1)));
      // A jump lands on the section itself (a chapter's opening page when it has one) and is pinned there for a
      // moment, so pictures or fonts settling above it can't push it away; any touch or wheel lets go at once.
      let unpin = () => {}, lastY = 0;
      const jumpTo = (id) => {
        let node = el.querySelector('#' + CSS.escape(id)); if (!node) return;
        node = node.closest('.ch-open') || node;
        unpin();
        const inPart = node.closest('.ch-part');
        if (inPart && inPart.hidden) { showPart(parts.indexOf(inPart)); if (prefs().mode === 'pages') layout(0); }
        if (prefs().mode === 'pages') { goTo(pageOf(node), false); return; }
        rd.classList.add('is-immersed');
        const gap = node.matches('.discovery--story') ? 72 : 0; // a story card has no heading above it: keep it clear of the top bar
        const off = () => node.getBoundingClientRect().top - rd.getBoundingClientRect().top - gap;
        const pin = () => { rd.scrollTo({ top: rd.scrollTop + off(), behavior: 'instant' }); lastY = rd.scrollTop; };
        pin();
        let n = 0; const iv = setInterval(() => { if (++n > 16) unpin(); else if (Math.abs(off()) > 1) pin(); }, 125);
        const stop = () => unpin();
        unpin = () => { clearInterval(iv); rd.removeEventListener('touchstart', stop); rd.removeEventListener('wheel', stop); unpin = () => {}; foot(); savePos(); };
        rd.addEventListener('touchstart', stop, { passive: true }); rd.addEventListener('wheel', stop, { passive: true });
      };
      // a notes heading named by its slug (from the book's "Notes" switch or an In one breath link)
      const jumpId = !jump ? null : el.querySelector('#' + CSS.escape(jump)) ? jump : [...content.querySelectorAll('h2')].find((h) => slugOf(h.textContent) === jump)?.id || null;
      held = jumpId;
      const letGo = () => { held = null; };
      ['pointerdown', 'touchstart'].forEach((t) => rd.addEventListener(t, letGo, { passive: true }));

      // first layout at the remembered position; again when fonts / maths settle and on resize
      const fresh = flow() && store.get(pk(), null) == null && R.part > 0; // first open since the change: at the part last read
      const was = R.part, saved = jumpId || fresh ? 0 : store.get(pk(), 0);
      requestAnimationFrame(() => { layout(saved); if (fresh) jumpTo((parts[was].querySelector(':scope > .ch-open h2') || parts[was].querySelector('h2'))?.id || ''); if (jumpId) requestAnimationFrame(() => jumpTo(jumpId)); });
      // fonts still arriving (KaTeX, a web font): lay out again once they are in, in a frame, not mid-task
      if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(() => requestAnimationFrame(() => layout()));
      let rt; const onResize = () => { clearTimeout(rt); rt = setTimeout(() => layout(), 120); };
      window.addEventListener('resize', onResize);
      const ro = new ResizeObserver(() => { if (prefs().mode === 'pages') { clearTimeout(rt); rt = setTimeout(() => layout(), 150); } });
      ro.observe(content); if (rq) ro.observe(rq);

      // scroll: progress, auto-hide bars, position
      rd.addEventListener('scroll', () => {
        if (prefs().mode === 'pages') return;
        const y = rd.scrollTop;
        if (y > lastY + 8 && y > 80) rd.classList.add('is-immersed'); else if (y < lastY - 8) rd.classList.remove('is-immersed');
        lastY = y; foot(); savePos();
      }, { passive: true });

      // tap: in Pages the left / right third turns a page, the middle toggles the bars; in Scroll a tap toggles the bars
      // Rolling page (Scroll mode): the text stays still and the next page's lines take the place of read ones
      blind = (await import('../blind.js')).setupBlind({ rd, stage });
      el.querySelector('[data-blind]').addEventListener('click', () => { if (prefs().mode === 'pages') return; blind?.active() ? blind.stop() : blind.start(); });
      stage.addEventListener('click', (e) => {
        if (e.target.closest('a, button, select, input, textarea, summary, mark.hl')) return;
        if (blind?.active()) { blind.toggle(); return; }
        if (!window.getSelection()?.isCollapsed) return; // selecting text to highlight
        if (prefs().mode === 'pages') {
          const x = (e.clientX - stage.getBoundingClientRect().left) / stage.clientWidth;
          if (x < 0.3) { goTo(R.page - 1); return; }
          if (x > 0.7) { goTo(R.page + 1); return; }
        }
        rd.classList.toggle('is-immersed');
      });
      let sx = null, sy = 0;
      stage.addEventListener('touchstart', (e) => { sx = e.touches.length > 1 ? null : e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
      stage.addEventListener('touchend', (e) => {
        if (sx == null || prefs().mode !== 'pages' || !window.getSelection()?.isCollapsed) return;
        const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) goTo(R.page + (dx < 0 ? 1 : -1));
      }, { passive: true });

      // ----- sheets -----
      el.querySelector('[data-contents]').addEventListener('click', () => {
        if (!R.headings.length) return;
        let pick = null;
        const s = openSheet({ title: 'Contents', onClose: () => { if (pick) requestAnimationFrame(() => jumpTo(pick)); }, content: `<div class="list">${R.headings.map((h) => `<button class="list__item" type="button" data-id="${esc(h.id)}"><span class="list__body"><span class="list__title">${esc(h.text)}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></button>`).join('')}</div>` });
        s.body.addEventListener('click', (e) => { const b = e.target.closest('[data-id]'); if (!b) return; pick = b.dataset.id; s.close(); });
      });
      // Book ⇄ Notes: the section heading on screen now decides where the other one opens
      el.querySelector('[data-switch]')?.addEventListener('click', () => {
        const top = (rd.querySelector('#rd-top')?.getBoundingClientRect().bottom || 0) + 8;
        const hs = [...content.querySelectorAll('h2, h3')].filter((h) => h.id);
        let cur = null;
        if (prefs().mode === 'pages') { for (const h of hs) if (pageOf(h) <= R.page) cur = h; }
        else for (const h of hs) if (h.getBoundingClientRect().top <= top + rd.clientHeight / 3) cur = h;
        if (!BOOK) cur = cur && cur.tagName === 'H3' ? [...content.querySelectorAll('h2')].filter((h) => h.compareDocumentPosition(cur) & Node.DOCUMENT_POSITION_FOLLOWING).pop() || null : cur;
        const s = openSheet({ title: 'Read as', content: `<div class="list">${Object.entries(VIEWS).map(([k, v]) => `<button class="list__item has-leading" type="button" data-view="${k}"${k === sw.current ? ' aria-current="true"' : ''}><span class="list__leading" style="background:var(--accent-soft);color:var(--accent-text)">${icon(v.icon)}</span><span class="list__body"><span class="list__title">${v.label}</span><span class="list__sub">${v.sub}</span></span>${k === sw.current ? `<span class="list__trailing">${icon('check')}</span>` : ''}</button>`).join('')}</div>` });
        s.body.addEventListener('click', (e) => { const b = e.target.closest('[data-view]'); if (!b) return; s.close(); if (b.dataset.view !== sw.current) location.hash = sw.views[b.dataset.view](cur); });
      });
      el.querySelector('[data-aa]').addEventListener('click', () => openAa({ rd, relayout: () => layout(fraction()), breaths: !!rd.querySelector('.ft-breath'), dialogue: lit }));

      // ----- full screen (immersive): browser full screen where allowed, screen kept awake where allowed -----
      const exitBtn = el.querySelector('[data-exit]'), fullBtn = el.querySelector('[data-full]');
      let wake = null;
      const isFull = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
      const keepAwake = async () => { try { if ('wakeLock' in navigator && document.visibilityState === 'visible') wake = await navigator.wakeLock.request('screen'); } catch { wake = null; } };
      const setImmersive = (on) => {
        rd.classList.toggle('is-full', on); exitBtn.hidden = !on;
        document.documentElement.classList.toggle('rd-full', on); // hides the offline pill (styles/layout.css)
        fullBtn.innerHTML = icon(on ? 'collapse' : 'expand'); fullBtn.setAttribute('aria-label', on ? 'Exit full screen' : 'Full screen');
        if (on) { rd.classList.add('is-immersed'); keepAwake(); } else { rd.classList.remove('is-immersed'); wake?.release?.(); wake = null; }
        requestAnimationFrame(() => layout(fraction()));
      };
      const enter = async () => {
        const docEl = document.documentElement;
        const fs = docEl.requestFullscreen || docEl.webkitRequestFullscreen;
        if (fs) { try { await fs.call(docEl, { navigationUI: 'hide' }); } catch { /* iPhone Safari refuses; the in-page full view still applies */ } }
        setImmersive(true);
      };
      const leave = async () => { if (isFull()) { try { await (document.exitFullscreen?.() || document.webkitExitFullscreen?.()); } catch { /* ignore */ } } setImmersive(false); };
      fullBtn.addEventListener('click', () => (rd.classList.contains('is-full') ? leave() : enter()));
      exitBtn.addEventListener('click', leave);
      // Full text opens full screen: the browser's full screen where the tap that opened it still allows it, the in-page view anyway.
      if (text) enter();
      const onFsChange = () => { if (!isFull() && rd.classList.contains('is-full')) setImmersive(false); };
      document.addEventListener('fullscreenchange', onFsChange);
      document.addEventListener('webkitfullscreenchange', onFsChange);
      // Full screen is a pure page (Niyaz, 19 Dec 2026): the ✕ and the bars appear only on a tap and fade again after
      // a few seconds; never while a sheet is open.
      let fadeT = 0;
      const fadeLater = () => {
        clearTimeout(fadeT);
        if (!rd.classList.contains('is-full') || rd.classList.contains('is-immersed')) return;
        fadeT = setTimeout(() => { if (document.querySelector('dialog[open]') || rd.querySelector(':focus-visible')) fadeLater(); else rd.classList.add('is-immersed'); }, 3500);
      };
      new MutationObserver(fadeLater).observe(rd, { attributes: true, attributeFilter: ['class'] });
      const onVis = () => { if (document.visibilityState === 'visible' && rd.classList.contains('is-full')) keepAwake(); };
      document.addEventListener('visibilitychange', onVis);

      // ----- keys -----
      const onKey = (e) => {
        held = null;
        if (/^(input|textarea|select)$/i.test(e.target.tagName) || document.querySelector('dialog[open]')) return;
        const pages = prefs().mode === 'pages';
        if (e.key === 'Escape') { if (rd.classList.contains('is-full')) leave(); else location.hash = base; }
        else if (pages && ['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); goTo(R.page + 1); }
        else if (pages && ['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); goTo(R.page - 1); }
        else if (!pages && !text && e.key === 'ArrowRight' && next) location.hash = routeFor(cls.id, stream.id, sub.id, next.id, 'read');
        else if (!pages && !text && e.key === 'ArrowLeft' && prev) location.hash = routeFor(cls.id, stream.id, sub.id, prev.id, 'read');
        else if (e.key === 'f') fullBtn.click();
      };
      document.addEventListener('keydown', onKey);

      return () => {
        document.removeEventListener('keydown', onKey); document.removeEventListener('fullscreenchange', onFsChange); document.removeEventListener('webkitfullscreenchange', onFsChange); document.removeEventListener('visibilitychange', onVis);
        window.removeEventListener('resize', onResize); ro.disconnect(); wake?.release?.(); blind?.cleanup();
        clearTimeout(fadeT); document.documentElement.classList.remove('rd-full');
        if (isFull()) document.exitFullscreen?.().catch(() => {});
        document.querySelector('meta[name="theme-color"]:not([media])')?.remove();
      };
    },
  };
}

export const slugOf = (t) => String(t || '').toLowerCase().replace(/[^a-z0-9\u0900-\u097f]+/g, ' ').trim().replace(/ /g, '-').slice(0, 48);

/* ---------- full text: title page and source note ---------- */
/* ---------- Full text: a collector's edition (CLAUDE.md §4f) ----------
   An opening plate (framed title, the plate picture with its credit), the writer's medallion (portrait from the Library,
   or a monogram), "About this poem" in our own words, then the text with drop caps, stanza ornaments and a tailpiece. */
const HI = (s) => /[ऀ-ॿ]/.test(s || '');
const FORMS = { poem: ['poem', 'कविता'], story: ['story', 'कहानी'], essays: ['essays', 'संस्मरण'], book: ['book', 'पुस्तक'], play: ['play', 'नाटक'], summary: ['summary', 'सार'] };
const credit = (i) => i ? `${esc(i.title)}, ${esc(i.creator)}${i.date ? ', ' + esc(i.date) : ''}. ${i.licence === 'public-domain' ? 'Public domain' : i.licence === 'cc0' ? 'CC0' : esc(i.licence.toUpperCase())}, via ${viaSite(i.source_url)}.` : '';
// where a picture came from, named from its source page (most come from Wikimedia Commons)
export const viaSite = (u = '') => /gutenberg\.org/.test(u) ? 'Project Gutenberg' : /standardebooks\.org/.test(u) ? 'Standard Ebooks' : 'Wikimedia Commons';
const corner = (c) => `<svg class="ce-ft__corner ce-ft__corner--${c}" viewBox="0 0 40 40" aria-hidden="true"><path d="M2 38V14C2 7 7 2 14 2h24M8 38V18c0-6 4-10 10-10h20" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="14" cy="14" r="2.4" fill="currentColor"/></svg>`;
export const fleuron = (cls = 'ce-orn-rule') => `<div class="${cls}" aria-hidden="true"><svg viewBox="0 0 120 16"><path d="M0 8h44M76 8h44" stroke="currentColor" stroke-width="0.8"/><path d="M60 2c4 3 8 4 12 6-4 2-8 3-12 6-4-3-8-4-12-6 4-2 8-3 12-6z" fill="currentColor"/><circle cx="40" cy="8" r="1.6" fill="currentColor"/><circle cx="80" cy="8" r="1.6" fill="currentColor"/></svg></div>`;

// Themed title pages (Niyaz, 19 Dec 2026: "the first page can be inspired by the story, not the same template").
const WIRE = `<div class="ce-ft__wire" aria-hidden="true"><svg viewBox="0 0 240 16"><path d="M0 8.5C20 6 40 10.5 60 8s40 2.5 60 0 40 2.5 60 0 40 2 60 .5" fill="none" stroke="currentColor" stroke-width="1"/><path d="M0 7.5C20 10 40 5.5 60 8s40-2.5 60 0 40-2.5 60 0 40-2 60-.5" fill="none" stroke="currentColor" stroke-width=".8"/>${[30, 75, 120, 165, 210].map((x) => `<path d="M${x - 5} 3l10 10M${x + 5} 3l-10 10" stroke="currentColor" stroke-width="1.1"/>`).join('')}</svg></div>`;
const PARAPET = `<svg class="ce-ft__parapet" viewBox="0 0 320 90" aria-hidden="true"><g fill="#E0B400"><circle cx="258" cy="14" r="9" opacity=".18"/><path d="M258 6.5l1.9 5.2 5.5.2-4.3 3.4 1.5 5.3-4.6-3.1-4.6 3.1 1.5-5.3-4.3-3.4 5.5-.2z"/></g><path d="M257 24c-2 12-7 22-15 30" fill="none" stroke="#E0B400" stroke-width="1" stroke-dasharray="2 3"/><g fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"><path d="M-6.0 70.4c10.0 -2.5 19.9 -2.5 25.2 0c4 0 5 3.7 5 6.2s-1 6.2-5 6.2c-10.0 1.5 -19.9 1.5 -25.2 0c-4 0-5-3.7-5-6.2s1-6.2 5-6.2z"/><path class="h" d="M-4.0 78.0h19.2"/><path class="h" d="M-2.0 79.6h15.2"/><path class="h" d="M0.0 81.2h11.2"/><path class="h" d="M6.6 71.9l-1.5 3"/><path d="M27.8 68.9c10.6 -2.5 21.2 -2.5 27.4 0c4 0 5 3.8 5 6.4s-1 6.4-5 6.4c-10.6 1.5 -21.2 1.5 -27.4 0c-4 0-5-3.8-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M29.8 76.8h21.4"/><path class="h" d="M31.8 78.4h17.4"/><path class="h" d="M33.8 80.0h13.4"/><path class="h" d="M41.5 70.4l-1.5 3"/><path d="M64.5 69.0c9.1 -2.5 18.2 -2.5 22.4 0c4 0 5 3.9 5 6.4s-1 6.4-5 6.4c-9.1 1.5 -18.2 1.5 -22.4 0c-4 0-5-3.9-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M66.5 76.9h16.4"/><path class="h" d="M68.5 78.5h12.4"/><path class="h" d="M70.5 80.1h8.4"/><path class="h" d="M75.7 70.5l-1.5 3"/><path d="M95.5 69.1c10.3 -2.5 20.5 -2.5 26.2 0c4 0 5 4.1 5 6.8s-1 6.8-5 6.8c-10.3 1.5 -20.5 1.5 -26.2 0c-4 0-5-4.1-5-6.8s1-6.8 5-6.8z"/><path class="h" d="M97.5 77.6h20.2"/><path class="h" d="M99.5 79.2h16.2"/><path class="h" d="M101.5 80.8h12.2"/><path class="h" d="M108.6 70.6l-1.5 3"/><path d="M130.6 70.2c10.9 -2.5 21.8 -2.5 28.3 0c4 0 5 4.2 5 6.9s-1 6.9-5 6.9c-10.9 1.5 -21.8 1.5 -28.3 0c-4 0-5-4.2-5-6.9s1-6.9 5-6.9z"/><path class="h" d="M132.6 78.8h22.3"/><path class="h" d="M134.6 80.4h18.3"/><path class="h" d="M136.6 82.0h14.3"/><path class="h" d="M144.7 71.7l-1.5 3"/><path d="M167.9 70.9c11.9 -2.5 23.9 -2.5 31.8 0c4 0 5 3.6 5 6.0s-1 6.0-5 6.0c-11.9 1.5 -23.9 1.5 -31.8 0c-4 0-5-3.6-5-6.0s1-6.0 5-6.0z"/><path class="h" d="M169.9 78.4h25.8"/><path class="h" d="M171.9 80.0h21.8"/><path class="h" d="M173.9 81.6h17.8"/><path class="h" d="M183.8 72.4l-1.5 3"/><path d="M208.6 69.5c9.4 -2.5 18.9 -2.5 23.4 0c4 0 5 3.7 5 6.1s-1 6.1-5 6.1c-9.4 1.5 -18.9 1.5 -23.4 0c-4 0-5-3.7-5-6.1s1-6.1 5-6.1z"/><path class="h" d="M210.6 77.1h17.4"/><path class="h" d="M212.6 78.7h13.4"/><path class="h" d="M214.6 80.3h9.4"/><path class="h" d="M220.3 71.0l-1.5 3"/><path d="M241.8 70.3c9.5 -2.5 19.1 -2.5 23.8 0c4 0 5 3.9 5 6.6s-1 6.6-5 6.6c-9.5 1.5 -19.1 1.5 -23.8 0c-4 0-5-3.9-5-6.6s1-6.6 5-6.6z"/><path class="h" d="M243.8 78.5h17.8"/><path class="h" d="M245.8 80.1h13.8"/><path class="h" d="M247.8 81.7h9.8"/><path class="h" d="M253.7 71.8l-1.5 3"/><path d="M274.7 68.9c10.6 -2.5 21.3 -2.5 27.5 0c4 0 5 3.6 5 6.1s-1 6.1-5 6.1c-10.6 1.5 -21.3 1.5 -27.5 0c-4 0-5-3.6-5-6.1s1-6.1 5-6.1z"/><path class="h" d="M276.7 76.5h21.5"/><path class="h" d="M278.7 78.1h17.5"/><path class="h" d="M280.7 79.7h13.5"/><path class="h" d="M288.4 70.4l-1.5 3"/><path d="M310.9 69.6c11.0 -2.5 22.1 -2.5 28.8 0c4 0 5 3.9 5 6.4s-1 6.4-5 6.4c-11.0 1.5 -22.1 1.5 -28.8 0c-4 0-5-3.9-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M312.9 77.5h22.8"/><path class="h" d="M314.9 79.1h18.8"/><path class="h" d="M316.9 80.7h14.8"/><path class="h" d="M325.3 71.1l-1.5 3"/><path d="M3.0 55.7c10.4 -2.5 20.7 -2.5 26.5 0c4 0 5 3.6 5 6.0s-1 6.0-5 6.0c-10.4 1.5 -20.7 1.5 -26.5 0c-4 0-5-3.6-5-6.0s1-6.0 5-6.0z"/><path class="h" d="M5.0 63.2h20.5"/><path class="h" d="M7.0 64.8h16.5"/><path class="h" d="M9.0 66.4h12.5"/><path class="h" d="M16.3 57.2l-1.5 3"/><path d="M39.1 55.1c9.7 -2.5 19.5 -2.5 24.4 0c4 0 5 3.8 5 6.3s-1 6.3-5 6.3c-9.7 1.5 -19.5 1.5 -24.4 0c-4 0-5-3.8-5-6.3s1-6.3 5-6.3z"/><path class="h" d="M41.1 62.9h18.4"/><path class="h" d="M43.1 64.5h14.4"/><path class="h" d="M45.1 66.1h10.4"/><path class="h" d="M51.3 56.6l-1.5 3"/><path d="M73.3 56.2c11.2 -2.5 22.4 -2.5 29.3 0c4 0 5 3.6 5 6.0s-1 6.0-5 6.0c-11.2 1.5 -22.4 1.5 -29.3 0c-4 0-5-3.6-5-6.0s1-6.0 5-6.0z"/><path class="h" d="M75.3 63.6h23.3"/><path class="h" d="M77.3 65.2h19.3"/><path class="h" d="M79.3 66.8h15.3"/><path class="h" d="M88.0 57.7l-1.5 3"/><path d="M111.3 54.2c10.3 -2.5 20.5 -2.5 26.2 0c4 0 5 3.9 5 6.5s-1 6.5-5 6.5c-10.3 1.5 -20.5 1.5 -26.2 0c-4 0-5-3.9-5-6.5s1-6.5 5-6.5z"/><path class="h" d="M113.3 62.2h20.2"/><path class="h" d="M115.3 63.8h16.2"/><path class="h" d="M117.3 65.4h12.2"/><path class="h" d="M124.4 55.7l-1.5 3"/><path d="M146.7 55.6c9.1 -2.5 18.2 -2.5 22.4 0c4 0 5 3.9 5 6.4s-1 6.4-5 6.4c-9.1 1.5 -18.2 1.5 -22.4 0c-4 0-5-3.9-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M148.7 63.6h16.4"/><path class="h" d="M150.7 65.2h12.4"/><path class="h" d="M152.7 66.8h8.4"/><path class="h" d="M157.9 57.1l-1.5 3"/><path d="M178.5 55.5c11.6 -2.5 23.3 -2.5 30.8 0c4 0 5 3.6 5 6.1s-1 6.1-5 6.1c-11.6 1.5 -23.3 1.5 -30.8 0c-4 0-5-3.6-5-6.1s1-6.1 5-6.1z"/><path class="h" d="M180.5 63.0h24.8"/><path class="h" d="M182.5 64.6h20.8"/><path class="h" d="M184.5 66.2h16.8"/><path class="h" d="M193.8 57.0l-1.5 3"/><path d="M218.6 55.8c10.7 -2.5 21.5 -2.5 27.8 0c4 0 5 3.7 5 6.2s-1 6.2-5 6.2c-10.7 1.5 -21.5 1.5 -27.8 0c-4 0-5-3.7-5-6.2s1-6.2 5-6.2z"/><path class="h" d="M220.6 63.5h21.8"/><path class="h" d="M222.6 65.1h17.8"/><path class="h" d="M224.6 66.7h13.8"/><path class="h" d="M232.5 57.3l-1.5 3"/><path d="M256.3 53.9c10.4 -2.5 20.8 -2.5 26.7 0c4 0 5 3.8 5 6.4s-1 6.4-5 6.4c-10.4 1.5 -20.8 1.5 -26.7 0c-4 0-5-3.8-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M258.3 61.9h20.7"/><path class="h" d="M260.3 63.5h16.7"/><path class="h" d="M262.3 65.1h12.7"/><path class="h" d="M269.7 55.4l-1.5 3"/><path d="M292.6 55.8c10.9 -2.5 21.9 -2.5 28.5 0c4 0 5 4.0 5 6.7s-1 6.7-5 6.7c-10.9 1.5 -21.9 1.5 -28.5 0c-4 0-5-4.0-5-6.7s1-6.7 5-6.7z"/><path class="h" d="M294.6 64.1h22.5"/><path class="h" d="M296.6 65.7h18.5"/><path class="h" d="M298.6 67.3h14.5"/><path class="h" d="M306.9 57.3l-1.5 3"/><path d="M330.0 53.9c10.2 -2.5 20.3 -2.5 25.9 0c4 0 5 3.9 5 6.4s-1 6.4-5 6.4c-10.2 1.5 -20.3 1.5 -25.9 0c-4 0-5-3.9-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M332.0 61.8h19.9"/><path class="h" d="M334.0 63.4h15.9"/><path class="h" d="M336.0 65.0h11.9"/><path class="h" d="M343.0 55.4l-1.5 3"/><path d="M-2.0 38.9c9.5 -2.5 19.0 -2.5 23.7 0c4 0 5 3.4 5 5.6s-1 5.6-5 5.6c-9.5 1.5 -19.0 1.5 -23.7 0c-4 0-5-3.4-5-5.6s1-5.6 5-5.6z"/><path class="h" d="M0.0 45.9h17.7"/><path class="h" d="M2.0 47.5h13.7"/><path class="h" d="M4.0 49.1h9.7"/><path class="h" d="M9.8 40.4l-1.5 3"/><path d="M31.3 39.7c9.4 -2.5 18.8 -2.5 23.3 0c4 0 5 3.4 5 5.7s-1 5.7-5 5.7c-9.4 1.5 -18.8 1.5 -23.3 0c-4 0-5-3.4-5-5.7s1-5.7 5-5.7z"/><path class="h" d="M33.3 46.9h17.3"/><path class="h" d="M35.3 48.5h13.3"/><path class="h" d="M37.3 50.1h9.3"/><path class="h" d="M43.0 41.2l-1.5 3"/><path d="M64.4 40.1c9.2 -2.5 18.5 -2.5 22.8 0c4 0 5 3.6 5 5.9s-1 5.9-5 5.9c-9.2 1.5 -18.5 1.5 -22.8 0c-4 0-5-3.6-5-5.9s1-5.9 5-5.9z"/><path class="h" d="M66.4 47.5h16.8"/><path class="h" d="M68.4 49.1h12.8"/><path class="h" d="M70.4 50.7h8.8"/><path class="h" d="M75.8 41.6l-1.5 3"/><path d="M97.1 39.5c11.5 -2.5 22.9 -2.5 30.2 0c4 0 5 3.8 5 6.4s-1 6.4-5 6.4c-11.5 1.5 -22.9 1.5 -30.2 0c-4 0-5-3.8-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M99.1 47.4h24.2"/><path class="h" d="M101.1 49.0h20.2"/><path class="h" d="M103.1 50.6h16.2"/><path class="h" d="M112.2 41.0l-1.5 3"/><path d="M136.4 41.1c10.1 -2.5 20.2 -2.5 25.6 0c4 0 5 3.8 5 6.4s-1 6.4-5 6.4c-10.1 1.5 -20.2 1.5 -25.6 0c-4 0-5-3.8-5-6.4s1-6.4 5-6.4z"/><path class="h" d="M138.4 49.0h19.6"/><path class="h" d="M140.4 50.6h15.6"/><path class="h" d="M142.4 52.2h11.6"/><path class="h" d="M149.2 42.6l-1.5 3"/><path d="M170.7 39.4c9.5 -2.5 19.1 -2.5 23.8 0c4 0 5 3.4 5 5.7s-1 5.7-5 5.7c-9.5 1.5 -19.1 1.5 -23.8 0c-4 0-5-3.4-5-5.7s1-5.7 5-5.7z"/><path class="h" d="M172.7 46.5h17.8"/><path class="h" d="M174.7 48.1h13.8"/><path class="h" d="M176.7 49.7h9.8"/><path class="h" d="M182.6 40.9l-1.5 3"/><path d="M203.7 38.8c10.8 -2.5 21.5 -2.5 27.9 0c4 0 5 3.5 5 5.8s-1 5.8-5 5.8c-10.8 1.5 -21.5 1.5 -27.9 0c-4 0-5-3.5-5-5.8s1-5.8 5-5.8z"/><path class="h" d="M205.7 46.0h21.9"/><path class="h" d="M207.7 47.6h17.9"/><path class="h" d="M209.7 49.2h13.9"/><path class="h" d="M217.6 40.3l-1.5 3"/><path d="M240.7 41.1c10.1 -2.5 20.2 -2.5 25.7 0c4 0 5 3.6 5 6.1s-1 6.1-5 6.1c-10.1 1.5 -20.2 1.5 -25.7 0c-4 0-5-3.6-5-6.1s1-6.1 5-6.1z"/><path class="h" d="M242.7 48.6h19.7"/><path class="h" d="M244.7 50.2h15.7"/><path class="h" d="M246.7 51.8h11.7"/><path class="h" d="M253.5 42.6l-1.5 3"/><path d="M275.9 40.4c10.5 -2.5 21.1 -2.5 27.2 0c4 0 5 3.7 5 6.1s-1 6.1-5 6.1c-10.5 1.5 -21.1 1.5 -27.2 0c-4 0-5-3.7-5-6.1s1-6.1 5-6.1z"/><path class="h" d="M277.9 48.0h21.2"/><path class="h" d="M279.9 49.6h17.2"/><path class="h" d="M281.9 51.2h13.2"/><path class="h" d="M289.5 41.9l-1.5 3"/><path d="M311.7 40.9c11.7 -2.5 23.4 -2.5 31.0 0c4 0 5 3.8 5 6.3s-1 6.3-5 6.3c-11.7 1.5 -23.4 1.5 -31.0 0c-4 0-5-3.8-5-6.3s1-6.3 5-6.3z"/><path class="h" d="M313.7 48.7h25.0"/><path class="h" d="M315.7 50.3h21.0"/><path class="h" d="M317.7 51.9h17.0"/><path class="h" d="M327.2 42.4l-1.5 3"/></g></svg>`;
const THEMES = {
  war: { kicker: ['Full text · From the trenches, 1915', 'पूरा पाठ · ख़न्दक़ों से, 1915'], rule: WIRE, foot: PARAPET, corner: (c) => `<svg class="ce-ft__corner ce-ft__corner--${c}" viewBox="0 0 40 40" aria-hidden="true"><path d="M2 38V2h36" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="9" cy="9" r="2.6" fill="currentColor"/></svg>` },
};

function fullTextHead(ft, ch, artBase) {
  const hi = HI(ft.title), th = THEMES[ft.theme];
  const by = [ft.translator ? (ft.translator === 'anonymous' ? 'anonymous translation' : `translated by ${ft.translator}`) : '', ft.published].filter(Boolean).map(esc).join(' · ');
  const plateImg = ft.plate && (ft.images || []).find((i) => i.file === ft.plate);
  const plate = ft.plate && /^art\/[\w.-]+$/.test(ft.plate) ? `<figure class="ce-ft__art"><img src="${esc(artBase)}/${esc(ft.plate)}" alt="${esc(plateImg?.title || '')}"${plateImg?.width ? ` width="${plateImg.width}" height="${plateImg.height}"` : ''} decoding="async" fetchpriority="high"><figcaption>${credit(plateImg)}</figcaption></figure>` : '';
  const form = FORMS[ft.form] || FORMS.book;
  const about = (ft.about || []).length ? `<section class="ce-ft__about"${hi ? ' lang="hi"' : ''}><h2 class="ce-ft__label">${hi ? `इस ${form[1]} के बारे में` : `About this ${form[0]}`}</h2>${ft.about.map((p) => `<p>${esc(p).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</p>`).join('')}${ft.relation ? `<p class="ce-ft__rel">${esc(ft.relation)}</p>` : ''}</section>` : (ft.relation ? `<p class="rd__rel">${esc(ft.relation)}</p>` : '');
  const cn = th?.corner || corner;
  return `<header class="ce-ft${th ? ` ce-ft--${esc(ft.theme)}` : ''}"${hi ? ' lang="hi"' : ''}>
    <div class="ce-ft__plate">${cn('tl')}${cn('tr')}${cn('bl')}${cn('br')}
      <p class="ce-ft__kicker">${th ? th.kicker[hi ? 1 : 0] : ft.form === 'summary' ? (hi ? 'सार · हमारे अपने शब्दों में' : 'Summary · In our own words') : hi ? 'पूरा पाठ · संग्रह संस्करण' : 'Full text · Collector’s edition'}</p>
      ${(() => { const parts = String(ft.title || ch.title).split(' · '); return parts.length > 1 ? `<h1 class="ce-ft__title ce-ft__title--parts">${parts.map((x) => `<span>${esc(x)}</span>`).join('')}</h1>` : `<h1 class="ce-ft__title">${esc(parts[0])}</h1>`; })()}
      ${th ? th.rule : fleuron()}
      <p class="ce-ft__by">${esc(ft.author || '')}</p>
      ${by ? `<p class="ce-ft__pub">${by}</p>` : ''}
      ${plate}${th?.foot || ''}
    </div>
    <div class="ce-ft__poet" data-poet hidden></div>
    ${about}
    ${fleuron('ce-orn-rule ce-orn-rule--big')}
  </header>`;
}
// The textbook's part of a longer work: its title, where it comes from, then straight to the text.
function partHead(ft) {
  const tb = ft.textbook, hi = HI(ft.title);
  return `<header class="ce-ft ce-ft--part"${hi ? ' lang="hi"' : ''}><div class="ce-ft__plate">${corner('tl')}${corner('tr')}${corner('bl')}${corner('br')}
    <p class="ce-ft__kicker">${hi ? 'जितना आपकी किताब में है' : 'As in your textbook'}</p><h1 class="ce-ft__title">${esc(tb.title)}</h1>
    <p class="ce-ft__by">${esc(ft.author || '')}</p><p class="ce-ft__pub">${esc(tb.where)}</p></div></header>`;
}
// Where the textbook stops: a door to the whole work and to its book in the Library, then the source.
function partFoot(ft, artBase, to) {
  const tb = ft.textbook, hi = HI(ft.title), pic = ft.plate && (ft.images || []).find((i) => i.file === ft.plate);
  const src = `<a href="${esc(ft.source_url)}" target="_blank" rel="noopener">${esc(ft.source)}</a>`;
  return `<div class="ce-tail" aria-hidden="true">❧</div>${tb.note ? `<p class="rd__rel">${esc(tb.note)}</p>` : ''}
    <section class="rd__deeper" aria-label="${hi ? 'और गहराई में' : 'Go deeper'}"${hi ? ' lang="hi"' : ''}>
      ${pic && /^art\/[\w.-]+$/.test(pic.file) ? `<img src="${esc(artBase)}/${esc(pic.file)}" alt="${esc(pic.title)}" width="${pic.width}" height="${pic.height}" loading="lazy" decoding="async">` : ''}
      <p class="ce-ft__label">${hi ? 'और गहराई में' : 'Go deeper'}</p><p class="rd__deeper-t">${esc(ft.title)}</p><p>${esc(tb.deeper)}</p>
      <p class="rd__deeper-go"><a class="btn btn--unit" href="${to(tb.after === false ? 'text/full' : 'text/on')}">${icon('book')} ${tb.after === false ? (hi ? 'पूरा संस्करण खोलें' : 'Open the full edition') : hi ? 'यहाँ से आगे पढ़ें' : 'Read on from here'}</a><a class="btn btn--secondary" data-libbook hidden>${icon('book')} ${hi ? 'पुस्तकालय में देखें' : 'See it in the Library'}</a></p>
      ${pic ? `<p class="ce-ft__credit">${credit(pic)}</p>` : ''}
    </section>
    <footer class="rd__source"><p><strong>${hi ? 'स्रोत' : 'Source'}:</strong> ${src}.</p><p><a class="btn btn--plain btn--sm" href="${to('notes')}">${hi ? 'नोट्स पर वापस' : 'Back to the notes'}</a></p></footer>`;
}
async function deeperLink(el, chRoute) {
  const a = el.querySelector('[data-libbook]'), L = a && await fetch('data/library.json').then((r) => r.json()).catch(() => null);
  const w = L?.works.find((x) => x.chapter === chRoute);
  if (w) { a.href = `#/library/book/${w.id}`; a.hidden = false; }
}
// In the whole work, a quiet line marks where the textbook stops (its words come from CSS, so highlights keep their place).
function markTextbookEnd(root, tb) {
  const key = (s) => s.replace(/[^\p{L}\p{N}]+/gu, '').toLowerCase(), last = key(tb.to);
  const p = [...root.querySelectorAll('p')].find((x) => key(x.textContent).includes(last));
  if (!p?.nextElementSibling && !p?.parentElement.nextElementSibling) return;
  const m = document.createElement('div'); m.id = 'after-textbook'; m.className = 'rd__stop'; m.setAttribute('role', 'separator');
  m.setAttribute('aria-label', 'Your textbook stops here'); m.dataset.label = HI(tb.title) ? 'आपकी किताब यहाँ रुकती है' : 'Your textbook stops here';
  p.after(m);
}
function fullTextFoot(ft, notesHref, backLabel = 'Back to the notes') {
  const hi = HI(ft.title), own = ft.licence === 'own';
  const src = ft.source_url && /^https:\/\//.test(ft.source_url) ? `<a href="${esc(ft.source_url)}" target="_blank" rel="noopener">${esc(ft.source || 'source')}</a>` : esc(ft.source || '');
  const pics = (ft.images || []).length ? `<p><strong>Pictures:</strong> ${ft.images.map(credit).join(' ')}</p>` : '';
  return `<div class="ce-tail" aria-hidden="true">❧</div><footer class="rd__source"><p><strong>${own ? (hi ? 'आधार' : 'Based on') : hi ? 'स्रोत' : 'Source'}:</strong> ${src}.</p><p><strong>${own ? (hi ? 'यह पाठ' : 'This text') : hi ? 'यह पाठ मुक्त क्यों है' : 'Why it is free to read'}:</strong> ${esc(ft.reason || '')}</p>${pics}<p><a class="btn btn--plain btn--sm" href="${notesHref}">${backLabel}</a></p></footer>`;
}

// The writer's medallion under the plate: portrait from the Library (data/library.json), else a monogram.
async function poetCard(el, { lib, chRoute }) {
  const box = el.querySelector('[data-poet]'); if (!box) return;
  const L = await fetch('data/library.json').then((r) => r.json()).catch(() => null); if (!L) return;
  const w = L.works.find((x) => (lib ? x.id === lib.key : x.chapter === chRoute)); const a = w && L.authors.find((x) => x.id === w.by);
  if (!a) return;
  const hi = a.lang === 'hi', name = a.name;
  const years = `${a.born || ''}–${a.died || ''}`;
  const g1 = (x) => (window.Intl?.Segmenter ? [...new Intl.Segmenter().segment(x)][0]?.segment : [...x][0]) || '';
  const mono = a.name.split(/\s+/).filter(Boolean).slice(0, 2).map(g1).join('');
  const face = a.portrait ? `<img src="${esc(a.portrait.file)}" alt="${esc(a.name)}" loading="lazy" decoding="async">` : `<span class="ce-ft__mono" aria-hidden="true">${esc(mono)}</span>`;
  box.innerHTML = `<a class="ce-ft__medal" href="#/library/writer/${esc(a.id)}" style="--c:#${esc(a.colour || '8A6D3B')}">${face}</a><div class="ce-ft__who"${hi ? ' lang="hi"' : ''}><p class="ce-ft__label">${hi ? 'रचनाकार' : 'The writer'}</p><p class="ce-ft__name"><a href="#/library/writer/${esc(a.id)}">${esc(name)}</a> <span class="tnum">${esc(years)}</span></p><p class="ce-ft__line">${esc((a.line || '').replace(/\*([^*]+)\*/g, '$1'))}</p>${a.portrait ? `<p class="ce-ft__credit">Portrait: ${credit(a.portrait)}</p>` : ''}</div>`;
  box.hidden = false;
}

// Chapter openers (Niyaz, 19 Dec 2026): in a full text of three or more parts, every part starts on a fresh page.
// A book may draw its own opener for each chapter (content/…/openers.json → { openers: [{ after, svg, line }] },
// our own SVG where the title's type carries the chapter's idea); any other part gets a plain numbered opener.
// The heading stays inside the opener, so Contents, Listen and In one breath still find it.
const ROMAN = /^(?:(chapter|part|book|act|canto|scene)\s+)?([ivxlcdm]+|\d+|[०-९]+)(?=$|[\s.:])[.:]?\s*(.*)$/i;
async function chapterOpeners(root, spec, artBase) {
  const heads = [...root.querySelectorAll(':scope > h2')];
  if (heads.length < 3) return;
  const norm = (x) => String(x || '').replace(/\s+/g, ' ').trim().toLowerCase();
  const list = spec?.openers || [];
  const ok = (f) => /^openers\/[\w.-]+\.svg$/.test(f || '');
  const P = list.some((o) => ok(o.svg)) ? (await import('../../vendor/purify.es.mjs')).default : null;
  const arts = await Promise.all(heads.map((h) => { const o = list.find((x) => norm(x.after) === norm(h.textContent)); return o && ok(o.svg) && P ? fetch(`${artBase}/${o.svg}`).then((r) => (r.ok ? r.text() : '')).catch(() => '').then((t) => ({ o, svg: t ? P.sanitize(t, { USE_PROFILES: { svg: true }, ADD_ATTR: ['href', 'startOffset', 'textLength', 'lengthAdjust'] }) : '' })) : { o }; }));
  heads.forEach((h, i) => {
    const { o, svg } = arts[i];
    const prev = h.previousElementSibling; if (prev?.classList.contains('ce-orn-rule--h')) prev.remove();
    const chip = h.nextElementSibling?.classList.contains('ft-listen') ? h.nextElementSibling : null;
    const sec = document.createElement('section');
    sec.className = `ch-open${svg ? ' ch-open--art' : ''}${i === 0 ? ' ch-open--first' : ''}`;
    h.before(sec);
    if (svg) {
      sec.insertAdjacentHTML('beforeend', `<div class="ch-open__art">${svg}</div>`);
      sec.querySelector('svg')?.setAttribute('aria-hidden', 'true');
      h.classList.add('sr-only'); sec.append(h);
    } else {
      const m = h.textContent.trim().match(ROMAN);
      const kick = m?.[1] || '', num = m?.[2] || '', title = m?.[3] || '';
      // the number large, its word ("Part", "Chapter") small above it, the title under it; the real heading stays for screen readers
      const show = m ? title : h.textContent.trim();
      sec.insertAdjacentHTML('beforeend', `${kick && num ? `<p class="ch-open__k" aria-hidden="true">${esc(kick)}</p>` : ''}${num ? `<p class="ch-open__num" aria-hidden="true">${esc(num)}</p>` : ''}${show ? `<p class="ch-open__title" aria-hidden="true">${esc(show)}</p>` : ''}`);
      h.classList.add('sr-only'); sec.append(h);
    }
    if (o?.line) sec.insertAdjacentHTML('beforeend', `<p class="ch-open__line">${esc(o.line)}</p>`);
    sec.insertAdjacentHTML('beforeend', fleuron('ce-orn-rule ch-open__orn'));
    // Listen sits on the opening page itself (Niyaz, 19 Dec 2026)
    if (chip) sec.append(chip);
    // a plate that came straight after the heading waits until the reader is a few paragraphs in
    const lead = [];
    for (let x = sec.nextElementSibling; x && x.matches('figure.art'); x = x.nextElementSibling) lead.push(x);
    if (lead.length) {
      let at = null, n = 0;
      for (let x = lead[lead.length - 1].nextElementSibling; x && !x.matches('h2, h3, .ch-open, figure, .ft-breath'); x = x.nextElementSibling) {
        if (x.matches('p, .verse, blockquote')) { at = x; if (++n === 3) break; }
      }
      if (at && n >= 2) at.after(...lead);
    }
  });
}

// Wrap each part of a full text (from its opener up to the next one) in .ch-part, and end every part with a card that
// opens the next one (and a quiet link back). Words come from the heading, so Hindi books get Hindi labels.
function splitParts(root) {
  const opens = [...root.querySelectorAll(':scope > .ch-open')];
  if (opens.length < 3) return;
  opens.forEach((o, i) => {
    const w = document.createElement('div'); w.className = 'ch-part'; w.dataset.i = i;
    let x = i === 0 ? root.firstChild : o;
    root.insertBefore(w, i === 0 ? root.firstChild : o);
    const stop = opens[i + 1] || null;
    while (x && x !== stop) { const nx = x.nextSibling; w.appendChild(x); x = nx; }
  });
}

// Drop caps: the first paragraph of the text and of every section. Latin script gets a three-line initial;
// Devanagari (where a letter is a cluster) gets its first word set large in the unit colour.
function dropCaps(root) {
  const firsts = new Set();
  const isDedication = (p) => p.children.length === 1 && p.firstElementChild.tagName === 'EM' && p.textContent.trim() === p.firstElementChild.textContent.trim();
  const firstP = (from) => { for (let n = from; n; n = n.nextElementSibling) { if (/^H[23]$/.test(n.tagName) && n !== from) return null; const p = n.matches('p') ? n : n.matches('.verse') ? n.querySelector('p') : null; if (p && !isDedication(p) && p.textContent.trim().length > 20) return p; } return null; };
  const top = root.firstElementChild; const f0 = top && firstP(top); if (f0) firsts.add(f0);
  root.querySelectorAll(':scope > h2, :scope > h3').forEach((h) => { const p = firstP(h); if (p) firsts.add(p); });
  for (const p of firsts) {
    const tw = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); let t = tw.nextNode(); while (t && !t.nodeValue.trim()) t = tw.nextNode(); if (!t) continue;
    const v = t.nodeValue, lead = v.match(/^\s*/)[0].length;
    const m = HI(v) ? v.slice(lead).match(/^[^\s,।]+/) : v.slice(lead).match(/^[“"‘'(]*[A-Za-z]/);
    if (!m) continue;
    const span = document.createElement('span'); span.className = HI(v) ? 'ce-dw' : 'ce-dc';
    const rest = t.splitText(lead); rest.splitText(m[0].length); span.textContent = rest.nodeValue; rest.replaceWith(span);
    p.classList.add('ce-first');
  }
}

// Our "In one breath" notes inside a Library book (content/library/<id>/breaths.json: { notes: [{ after, text }] }).
// Each note goes at the end of the section whose heading reads `after`, set apart from the original text, so nobody
// takes our words for the writer's. Aa → "Our notes" hides them for a pure reading.
async function addBreaths(root, data, words, rd) {
  const notes = data?.notes || [];
  if (!notes.length && !data?.paper) return;
  const heads = [...root.querySelectorAll(':scope > h2, :scope > h3')];
  const norm = (x) => x.replace(/\s+/g, ' ').trim().toLowerCase();
  for (const b of notes) {
    const h = heads.find((x) => norm(x.textContent) === norm(b.after));
    if (!h) continue;
    const level = Number(h.tagName[1]);
    let end = h.nextElementSibling;
    while (end && !(/^H[23]$/.test(end.tagName) && Number(end.tagName[1]) <= level)) end = end.nextElementSibling;
    const box = document.createElement('aside');
    box.className = 'ft-breath';
    box.innerHTML = `<p class="ft-breath__k">${esc(words.breath || 'In one breath')} <span>· ${esc(words.ours || 'our note')}</span></p><p>${esc(b.text).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</p>`;
    root.insertBefore(box, end);
  }
  rd.dataset.breaths = prefs().breaths === 'off' ? 'off' : 'on';
  // One question to answer on paper closes a piece (collector's pieces, 17 Dec 2026)
  if (data.paper) root.insertAdjacentHTML('beforeend', paperBox(data.paper, { label: words.paper || 'Try this on paper', cls: 'ft-paper' }));
}

/* ---------- Aa sheet: size · font · paper · layout ---------- */
function openAa({ rd, relayout, breaths = false, dialogue = false }) {
  const p = prefs();
  const seg = (name, opts, cur) => `<div class="segmented" style="position:static" role="group" data-seg="${name}">${opts.map(([v, l]) => `<button class="segmented__btn" type="button" data-v="${v}" aria-selected="${v === cur}">${l}</button>`).join('')}</div>`;
  const s = openSheet({
    title: 'Text & page',
    content: `
      <div class="rd__size"><button class="btn btn--plain" type="button" data-step="-1" aria-label="Smaller text" style="font-size:.9rem">A</button><output id="rd-size-out" class="tnum">${p.size} pt</output><button class="btn btn--plain" type="button" data-step="1" aria-label="Larger text" style="font-size:1.25rem">A</button></div>
      <p class="list__header" style="padding-left:0">Font</p>${seg('font', [['serif', '<span class="rd__f-serif">Serif</span>'], ['sans', 'Sans']], p.font)}
      <p class="list__header" style="padding-left:0">Page</p>
      <div class="rd__papers" data-seg="paper">${PAPERS.map(([v, l]) => `<button class="rd__paper" type="button" data-v="${v}" aria-pressed="${v === p.paper}"><span class="rd__sw rd__sw--${v}">Aa</span>${l}</button>`).join('')}</div>
      <p class="list__header" style="padding-left:0">Layout</p>${seg('mode', [['scroll', 'Scroll'], ['pages', 'Pages']], p.mode)}
      <p class="list__header" style="padding-left:0">Lines</p>${seg('spacing', [['compact', 'Compact'], ['normal', 'Normal'], ['airy', 'Airy']], p.spacing)}
      <p class="list__header" style="padding-left:0">Text edge</p>${seg('align', [['justify', 'Justified'], ['left', 'Ragged']], p.align)}
      ${dialogue ? `<p class="list__header" style="padding-left:0">Colour dialogue</p>${seg('dialogue', [['on', 'On'], ['off', 'Off']], p.dialogue === 'off' ? 'off' : 'on')}` : ''}
      ${breaths ? `<p class="list__header" style="padding-left:0">Our In one breath notes</p>${seg('breaths', [['on', 'Show'], ['off', 'Hide']], p.breaths === 'off' ? 'off' : 'on')}` : ''}
      <p class="t-footnote t-3 mt-4">${dialogue ? 'Colour dialogue: the words inside quotation marks in gold. ' : ''}Auto follows the app's light / dark setting. Pages: swipe or tap the edges to turn; ← → on a keyboard.</p>`,
  });
  const save = (patch) => { store.set('reader', { ...prefs(), ...patch }); };
  s.body.querySelectorAll('[data-step]').forEach((b) => b.addEventListener('click', () => {
    const cur = prefs().size, i = SIZES.indexOf(cur), j = Math.max(0, Math.min(SIZES.length - 1, (i < 0 ? 3 : i) + Number(b.dataset.step)));
    save({ size: SIZES[j] }); rd.style.setProperty('--rd-size', SIZES[j] + 'px'); s.body.querySelector('#rd-size-out').textContent = `${SIZES[j]} pt`; haptic(); relayout();
  }));
  s.body.addEventListener('click', (e) => {
    const b = e.target.closest('[data-seg] [data-v]'); if (!b) return;
    const name = b.closest('[data-seg]').dataset.seg, v = b.dataset.v;
    save({ [name]: v }); haptic();
    b.closest('[data-seg]').querySelectorAll('[data-v]').forEach((x) => { x.setAttribute(name === 'paper' ? 'aria-pressed' : 'aria-selected', String(x === b)); });
    if (name === 'paper') applyPaper(rd, v); else if (name === 'font') { rd.dataset.font = v; relayout(); } else if (name === 'mode') { rd.dataset.mode = v; relayout(); } else if (name === 'breaths') { rd.dataset.breaths = v; relayout(); } else if (name === 'dialogue') applyDialoguePref(v !== 'off'); else if (name === 'spacing' || name === 'align') { rd.dataset[name] = v; relayout(); }
  });
}

function applyPaper(rd, paper) {
  rd.dataset.paper = paper;
  const dark = document.documentElement.dataset.theme === 'dark' || (!document.documentElement.dataset.theme && matchMedia('(prefers-color-scheme: dark)').matches);
  const eff = paper === 'auto' ? (dark ? 'dark' : 'light') : paper;
  const colours = { light: '#FFFFFF', sepia: '#F8F1E3', gray: '#48484A', dark: '#101418', night: '#000000', bedtime: '#000000' };
  let meta = document.querySelector('meta[name="theme-color"]:not([media])');
  if (!meta) { meta = document.createElement('meta'); meta.name = 'theme-color'; document.head.appendChild(meta); }
  meta.content = colours[eff];
}
