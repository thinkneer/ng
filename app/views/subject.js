import { html, raw, icon, largeTitle, esc, fmtDate, parseDate, daysBetween, today, toast, haptic, unitBar } from '../ui.js';
import { chapterRows } from './steps.js';
import { state } from '../steps.js';
import { data, routeFor, unitTag, streamless, afterTwelve, depthFirst, hindiBook } from '../data.js';
import { store } from '../store.js';
import { subjectAllowed } from '../access.js';

export async function subject(route) {
  const { cls, stream, subject: sub } = await data.resolve(route.classId, route.streamId, route.subjectId);
  if (!sub || sub.status !== 'live') {
    return { title: 'Coming soon', tab: 'subjects', back: `#/${route.classId}${streamless(route.classId) ? '' : '/' + route.streamId}`,
      html: html`<div class="empty">${raw(icon('clock'))}<h3 class="t-headline">${sub ? sub.name : 'This subject'} is coming soon</h3><p class="t-subhead mt-2">Content is added subject by subject. If you need it soon, tell your teacher or the admin.</p><a class="btn btn--secondary" href="#/${route.classId}${streamless(route.classId) ? '' : '/' + route.streamId}">See what is ready</a></div><div data-req-start></div>`,
      mount(el) { if (sub && cls && store.get('session', null)?.role === 'admin') import('../requests.js').then((m) => m.subjectStart(el.querySelector('[data-req-start]'), { cls, stream, sub })).catch(() => {}); } };
  }
  const progress = store.progress();
  const t0 = today();
  const days = sub.exam_date ? daysBetween(t0, parseDate(sub.exam_date)) : null;
  const written = data.allChapters(sub).filter((c) => data.chapterReady(c));
  const doneN = written.filter((c) => state(sub, c, progress).done).length;
  const deep = depthFirst(cls.id); // books after Class 12: roadmap / timeline guide and worked problems, no exam framing
  const examOk = !!sub.exam_mode && !deep;
  const back = streamless(cls.id) ? `#/${cls.id}` : `#/${cls.id}/${stream.id}`;
  // New NCERT books number their chapters in teaching order, while CBSE groups them into units for marks:
  // students can see the book's order (what school follows) or the units (what the paper weighs).
  const bookView = data.unitsOutOfBookOrder(sub);
  const bookOrder = bookView && store.get(`order.${cls.id}.${sub.id}`, 'book') === 'book';
  const hi = hindiBook(sub);
  const run = store.examSession(); // a paper with its clock on stays at the top; every other tool sits below the chapters
  const running = examOk && run && run.subject === sub.id && Date.now() < (run.endedAt || run.endsAt);
  const rows = (list) => chapterRows({ cls, stream, sub }, list.filter((c) => data.chapterReady(c)).map((c) => ({ ch: c, unit: c.unitObj })));
  // Chapters not written yet fold into one quiet line, so the ready ones are what the page shows.
  const comingLine = (list) => (list.length ? `<p class="coming-line t-footnote t-2" data-ids="${list.map((c) => esc(c.id)).join(',')}"><span class="badge badge--soon">Coming</span> ${list.map((c) => `Ch ${esc(String(c.number))} · ${esc(c.title)}`).join(' &nbsp;·&nbsp; ')}</p>` : '');

  return {
    title: sub.name, largeTitle: true, tab: 'subjects', back, backLabel: streamless(cls.id) ? cls.name : stream.name, unitColour: sub.colour, wide: true,
    html: html`${largeTitle(sub.name, { eyebrow: sub.verbatim || afterTwelve(cls.id) ? `${cls.name} · book` : `${cls.name} · ${sub.theory_marks} + ${sub.internal_marks} marks`, trailing: `<button class="chip ${store.isMine(sub.id) ? 'is-on' : 'chip--outline'}" type="button" data-mine aria-pressed="${store.isMine(sub.id)}">${icon(store.isMine(sub.id) ? 'check' : 'plusSquare')}<span>${store.isMine(sub.id) ? 'My subject' : 'Add to my subjects'}</span></button>` })}
      <div class="stats mb-4">
        ${!deep && days != null && days >= 0 ? raw(`<div class="stat"><div class="stat__value tnum" style="color:#${sub.colour}">${days}</div><div class="stat__label">days to paper · ${fmtDate(sub.exam_date, { day: 'numeric', month: 'short' })}</div></div>`) : ''}
        ${raw(`<div class="stat"><div class="stat__value tnum">${doneN}<span class="t-3" style="font-size:.6em">/${written.length}</span></div><div class="stat__label">${hi ? 'पाठ पूरे' : 'chapters done'}</div></div>`)}
      </div>
      ${deep ? raw(guideCards(cls, stream, sub)) : ''}
      ${running ? raw(`<div class="tools mb-4">${examTile(cls, stream, sub, toolTile(sub))}</div>`) : ''}
      ${bookView && !deep ? raw(`<div class="segmented order-switch mb-3" role="tablist" aria-label="Chapter order" style="position:static;box-shadow:none"><button class="segmented__btn" type="button" role="tab" data-order="book" aria-selected="${bookOrder}">Book order</button><button class="segmented__btn" type="button" role="tab" data-order="units" aria-selected="${!bookOrder}">By unit and marks</button></div>`) : ''}
      ${bookOrder ? raw(`${rows(data.bookOrder(sub))}${comingLine(data.bookOrder(sub).filter((c) => !data.chapterReady(c)))}`) : ''}
      ${bookOrder ? '' : sub.units.map((u) => raw(`
        ${unitBar(u, { href: u.chapters.some((c) => c.items?.cards) ? routeFor(cls.id, stream.id, sub.id, 'cards', u.id) : null, label: `${esc(unitTag(u))}${esc(u.name)}`, marks: sub.verbatim || deep ? '' : `${!u.marks_group ? '' : /^[IVXLC0-9A-Z][IVXLC0-9A-Z,–\- ]*$/.test(u.marks_group) ? `Units ${esc(u.marks_group)} · ` : 'Shared · '}${u.marks} marks` })}
        ${rows(data.allChapters(sub).filter((c) => c.unitObj.id === u.id))}
        ${comingLine(u.chapters.filter((c) => !data.chapterReady(c)))}`))}
      ${raw(toolTiles(cls, stream, sub, deep, examOk && !running))}
      <div data-req-book class="mt-6"></div>
      ${sub.not_in_syllabus?.length ? raw(`<div class="card mt-6"><div class="t-headline">${/^\d+$/.test(cls.id) ? (cls.board_year ? 'Not in boards (2026–27)' : 'Not in syllabus (2026–27)') : 'Left out on purpose'}</div><p class="t-2 t-footnote mt-2">${sub.not_in_syllabus.map(esc).join(' · ')}</p></div>`) : ''}
      ${sub.verbatim || (!/^\d+$/.test(cls.id) && sub.content_note) ? raw(`<div class="card mt-6"><div class="t-headline">${sub.verbatim ? 'Source and licence' : 'Source'}</div><p class="t-2 t-footnote mt-2">${esc(sub.content_note || '')}</p>${sub.links?.source ? `<p class="t-footnote mt-2"><a href="${esc(sub.links.source)}" target="_blank" rel="noopener">${'Read the original online'} ${icon('external')}</a></p>` : ''}</div>`) : ''}
      <div class="list mt-6"${/^\d+$/.test(cls.id) ? '' : ' hidden'}>
        ${raw(`<a class="list__item has-leading" href="${esc(sub.links?.ncert || 'https://ncert.nic.in/textbook.php')}" target="_blank" rel="noopener"><span class="list__leading list__leading--soft">${icon('book')}</span><span class="list__body"><span class="list__title">NCERT textbook</span><span class="list__sub">ncert.nic.in</span></span><span class="list__trailing">${icon('external', { class: 'chev' })}</span></a>`)}
        ${raw(`<a class="list__item has-leading" href="${esc(sub.links?.sample_paper || 'https://cbseacademic.nic.in/')}" target="_blank" rel="noopener"><span class="list__leading list__leading--soft">${icon('pdf')}</span><span class="list__body"><span class="list__title">CBSE syllabus & sample paper</span><span class="list__sub">cbseacademic.nic.in</span></span><span class="list__trailing">${icon('external', { class: 'chev' })}</span></a>`)}
      </div>
      <p class="legend"${sub.verbatim || deep ? ' hidden' : ''}>${raw('<span><span class="stars">★★★</span> most years</span><span><span class="stars">★★</span> often</span><span><span class="stars">★</span> sometimes</span><span>· stars are estimates</span>')}</p>`,
    mount(el) {
      if (store.get('session', null)?.role === 'admin') import('../requests.js').then((m) => { m.subjectComing(el, { cls, stream, sub }); m.bookUpgrade(el.querySelector('[data-req-book]'), { cls, stream, sub }); }).catch(() => {});
      const nb = el.querySelector('[data-ncertbook]');
      if (nb) import('./books.js').then((m) => m.subjectBookCard(nb, { cls, stream, sub })).catch(() => {});
      for (const o of el.querySelectorAll('[data-order]')) o.addEventListener('click', () => { store.set(`order.${cls.id}.${sub.id}`, o.dataset.order); window.dispatchEvent(new HashChangeEvent('hashchange')); });
      const b = el.querySelector('[data-mine]'); if (!b) return;
      const liveIds = stream.subjects.filter((x) => x.status === 'live' && subjectAllowed(cls.id, stream.id, x.id)).map((x) => x.id);
      b.addEventListener('click', () => {
        const on = store.toggleSubject(sub.id, liveIds);
        if (on === null) { toast('Keep at least one subject'); haptic('medium'); return; }
        b.className = `chip ${on ? 'is-on' : 'chip--outline'}`; b.setAttribute('aria-pressed', String(on));
        b.innerHTML = `${icon(on ? 'check' : 'plusSquare')}<span>${on ? 'My subject' : 'Add to my subjects'}</span>`;
        haptic(on ? 'success' : 'light'); toast(on ? `${sub.name} is back in School and your plan` : `${sub.name} removed from School and your plan`);
      });
    },
  };
}

/** Depth-first books: the way in. A timeline guide (HVAC History) and/or a roadmap (HVAC Mastery, the IIT KGP course, Feynman). */
function guideCards(cls, stream, sub) {
  const card = (href, ic, title, line) => `<a class="card continue pressable mb-4" href="${href}" style="--unit:#${sub.colour}"><span class="list__leading">${icon(ic)}</span><span class="continue__main"><span class="continue__title">${title}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${line}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  // A book with a roadmap starts there; its timeline is then the Big ideas story, a tile below the chapters.
  if (!sub.roadmap) return sub.timeline ? card(routeFor(cls.id, stream.id, sub.id, 'timeline'), 'clock', 'Timeline guide', 'Start here: the whole story in order, each milestone linked to its chapter') : '';
  return (hindiBook(sub) ? card(routeFor(cls.id, stream.id, sub.id, 'roadmap'), 'route', 'रोडमैप', 'यहाँ से शुरू करें: क्या किस क्रम में सीखें, और आप कहाँ तक पहुँचे') : card(routeFor(cls.id, stream.id, sub.id, 'roadmap'), 'route', 'Roadmap', 'Start here: what to learn in what order, and the problems you will be able to solve'));
}

const hoursWord = (min = 180) => (min % 60 ? `${min}-minute` : `${min / 60}-hour`);

const toolTile = (sub) => (href, ic, title, line, extra = '') => `<a class="tool pressable" href="${esc(href)}" style="--unit:${extra || '#' + sub.colour}"><span class="tool__ic">${icon(ic, { size: 18 })}</span><span class="tool__txt"><span class="tool__t">${title}</span><span class="tool__s">${line}</span></span></a>`;

/** The subject's tools as one compact grid of small tiles, below the chapter list. */
function toolTiles(cls, stream, sub, deep, examOk) {
  const chs = data.allChapters(sub);
  const tile = toolTile(sub);
  const ielts = cls.id === 'ielts';
  const t = [
    !deep && chs.some((c) => c.items?.formulas) ? tile(routeFor(cls.id, stream.id, sub.id, 'formulas'), 'formula', ielts || /english|hindi|sanskrit|urdu/.test(sub.id) ? 'Key points' : 'Formula sheet', 'All chapters, one page') : '',
    sub.timeline && (!deep || sub.roadmap) ? tile(routeFor(cls.id, stream.id, sub.id, 'timeline'), 'clock', 'Big ideas', 'How the ideas grew') : '',
    sub.handbook ? tile(routeFor(cls.id, stream.id, sub.id, 'handbook'), 'book', 'Your Handbook PDF', 'On this phone, beside the notes') : '',
    sub.stories?.length ? tile(routeFor(cls.id, stream.id, sub.id, 'stories'), 'book', 'True stories', `${sub.stories.length} behind the ideas`) : '',
    !deep && chs.some((c) => c.items?.mustknow) ? tile(routeFor(cls.id, stream.id, sub.id, 'exam-eve'), 'bolt', 'Exam eve', 'Night-before reread') : '',
    chs.some((c) => c.items?.likely) ? tile(routeFor(cls.id, stream.id, sub.id, 'likely'), 'sparkle', 'Likely board questions', 'Every chapter, one page') : '',
    examOk ? examTile(cls, stream, sub, tile) : '',
    /^(9|10|11|12)$/.test(cls.id) && chs.some((c) => c.book) ? '<span data-ncertbook hidden></span>' : '',
  ].filter(Boolean);
  return t.length ? `<div class="section-head"><h2>${hindiBook(sub) ? 'पूरी किताब के लिए' : 'For the whole book'}</h2></div><div class="tools mb-4">${t.join('')}</div>` : '';
}

/** Exam mode tile: a full paper when the bank reaches most of the weightage, else a practice paper from the chapters
 *  written so far (said plainly); "Resume" when one is running for this subject. */
function examTile(cls, stream, sub, tile) {
  if (!data.allChapters(sub).some((c) => c.items?.questions) && !sub.papers?.length) return '';
  const run = store.examSession();
  if (run && run.subject === sub.id && Date.now() < (run.endedAt || run.endsAt)) return tile(run.route, 'timer', `Resume ${esc(run.paper)}`, 'The clock is on', 'var(--danger)');
  const cov = data.blueprintCover(sub);
  const href = routeFor(cls.id, stream.id, sub.id, 'exam');
  return cov.full || sub.papers?.length
    ? tile(href, 'timer', 'Exam mode', `${hoursWord(sub.duration_minutes)} paper, on paper`)
    : tile(href, 'timer', 'Practice paper', 'Only the chapters ready');
}
