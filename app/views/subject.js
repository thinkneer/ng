import { html, raw, icon, largeTitle, esc, fmtDate, parseDate, daysBetween, today, toast, haptic, unitBar } from '../ui.js';
import { data, routeFor, unitTag, streamless, patternWord, afterTwelve, depthFirst } from '../data.js';
import { store } from '../store.js';
import { subjectAllowed } from '../access.js';

export async function subject(route) {
  const { cls, stream, subject: sub } = await data.resolve(route.classId, route.streamId, route.subjectId);
  if (!sub || sub.status !== 'live') {
    return { title: 'Coming soon', tab: 'subjects', back: `#/${route.classId}${streamless(route.classId) ? '' : '/' + route.streamId}`,
      html: html`<div class="empty">${raw(icon('clock'))}<h3 class="t-headline">${sub ? sub.name : 'This subject'} is coming soon</h3><p class="t-subhead mt-2">Content is added subject by subject. Ask for it from More → Request something.</p><a class="btn btn--secondary" href="#/more/request">Request it</a></div>` };
  }
  const progress = store.progress();
  const t0 = today();
  const days = sub.exam_date ? daysBetween(t0, parseDate(sub.exam_date)) : null;
  const totalChapters = data.allChapters(sub).length;
  const withNotes = data.allChapters(sub).filter((c) => c.items?.notes).length;
  const deep = depthFirst(cls.id); // books after Class 12: roadmap / timeline guide and worked problems, no exam framing
  const examOk = !!sub.exam_mode && !deep;
  const back = streamless(cls.id) ? `#/${cls.id}` : `#/${cls.id}/${stream.id}`;
  const groups = {};
  for (const u of sub.units) { const g = u.marks_group || u.id; (groups[g] ||= []).push(u); }

  return {
    title: sub.name, largeTitle: true, tab: 'subjects', back, backLabel: streamless(cls.id) ? cls.name : stream.name, unitColour: sub.colour, wide: true,
    html: html`${largeTitle(sub.name, { eyebrow: sub.verbatim || afterTwelve(cls.id) ? `${cls.name} · book` : `${cls.name} · ${sub.theory_marks} + ${sub.internal_marks} marks`, trailing: `<button class="chip ${store.isMine(sub.id) ? 'is-on' : 'chip--outline'}" type="button" data-mine aria-pressed="${store.isMine(sub.id)}">${icon(store.isMine(sub.id) ? 'check' : 'plusSquare')}<span>${store.isMine(sub.id) ? 'My subject' : 'Add to my subjects'}</span></button>` })}
      <div class="stats mb-4">
        ${!deep && days != null && days >= 0 ? raw(`<div class="stat"><div class="stat__value tnum" style="color:#${sub.colour}">${days}</div><div class="stat__label">days to paper · ${fmtDate(sub.exam_date, { day: 'numeric', month: 'short' })}</div></div>`) : ''}
        ${raw(`<div class="stat"><div class="stat__value tnum">${withNotes === totalChapters ? totalChapters : `${withNotes}<span class="t-3" style="font-size:.6em">/${totalChapters}</span>`}</div><div class="stat__label">${withNotes === totalChapters ? 'chapters, all with notes' : 'chapters with notes so far'}</div></div>`)}
      </div>
      ${deep ? raw(guideCards(cls, stream, sub)) : ''}
      ${!deep && data.allChapters(sub).some((c) => c.items?.formulas) ? raw(`<a class="card continue pressable mb-4" href="${routeFor(cls.id, stream.id, sub.id, 'formulas')}" style="--unit:#${sub.colour}"><span class="list__leading">${icon('formula')}</span><span class="continue__main"><span class="continue__title">Formula sheet</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">All chapters on one page · read the day before the paper</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${/^(9|10|11|12)$/.test(cls.id) && data.allChapters(sub).some((c) => c.book) ? raw('<div data-ncertbook></div>') : ''}
      ${!deep && sub.timeline ? raw(`<a class="card continue pressable mb-4" href="${routeFor(cls.id, stream.id, sub.id, 'timeline')}" style="--unit:#${sub.colour}"><span class="list__leading">${icon('clock')}</span><span class="continue__main"><span class="continue__title">Big ideas timeline</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">How the ideas grew, each linked to its chapter</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${sub.stories?.length ? raw(`<a class="card continue pressable mb-4" href="${routeFor(cls.id, stream.id, sub.id, 'stories')}" style="--unit:#${sub.colour}"><span class="list__leading">${icon('book')}</span><span class="continue__main"><span class="continue__title">True stories</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${sub.stories.length} real stories behind the ideas, each in its chapter</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${!deep && data.allChapters(sub).some((c) => c.items?.mustknow) ? raw(`<a class="card continue pressable mb-4" href="${routeFor(cls.id, stream.id, sub.id, 'exam-eve')}" style="--unit:#${sub.colour}"><span class="list__leading">${icon('bolt')}</span><span class="continue__main"><span class="continue__title">Exam eve</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">Every chapter's must-know lines, formula boxes and traps in one calm scroll</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${examOk ? raw(examCard(cls, stream, sub)) : ''}
      ${sub.units.map((u) => raw(`
        ${unitBar(u, { href: u.chapters.some((c) => c.items?.cards) ? routeFor(cls.id, stream.id, sub.id, 'cards', u.id) : null, label: `${esc(unitTag(u))}${esc(u.name)}`, marks: sub.verbatim || deep ? '' : `${!u.marks_group ? '' : /^[IVXLC0-9A-Z][IVXLC0-9A-Z,–\- ]*$/.test(u.marks_group) ? `Units ${esc(u.marks_group)} · ` : 'Shared · '}${u.marks} marks` })}
        <div class="list">
          ${u.chapters.map((c) => {
            const key = `${sub.id}/${c.id}`;
            const tr = progress.tracker?.[key] || {};
            const avail = [c.items?.notes && 'Read', c.items?.mustknow && 'Must know', c.items?.cards && `${c.cards} cards`, c.items?.questions && (deep ? `${c.questions} problems` : `${c.questions} Qs`), c.blocks?.video && `${c.blocks.video} video${c.blocks.video > 1 ? 's' : ''}`].filter(Boolean);
            const conf = tr.confidence ? `<span class="badge" title="Your confidence">${tr.confidence}/5</span>` : '';
            // The coloured number opens the chapter's card deck; the rest of the row opens the chapter.
            const badge = c.items?.cards
              ? `<a class="list__leading deck-badge" href="${routeFor(cls.id, stream.id, sub.id, c.id, 'cards')}" style="--unit:#${u.colour}" title="Cards">${c.number}<span class="sr-only"> · cards</span></a>`
              : `<span class="list__leading" style="--unit:#${u.colour}">${c.number}</span>`;
            return `<div class="list__item has-leading pressable row-link">
              ${badge}
              <a class="list__body row-link__main" href="${routeFor(cls.id, stream.id, sub.id, c.id)}"><span class="list__title">${esc(c.title)}</span><span class="list__sub">${avail.length ? avail.join(' · ') : 'Content coming'}${!deep && shortHint(c.marks_hint, u) ? ' · ' + esc(shortHint(c.marks_hint, u)) : ''}</span></a>
              <span class="list__trailing">${tr.R1 ? `<span class="badge badge--live" title="Revised once">R1</span>` : ''}${conf}${icon('chevronRight', { class: 'chev' })}</span></div>`;
          }).join('')}
        </div>`))}
      ${sub.not_in_syllabus?.length ? raw(`<div class="card mt-6"><div class="t-headline">${/^\d+$/.test(cls.id) ? 'Not in boards (2026–27)' : 'Left out on purpose'}</div><p class="t-2 t-footnote mt-2">${sub.not_in_syllabus.map(esc).join(' · ')}</p></div>`) : ''}
      ${sub.verbatim || (!/^\d+$/.test(cls.id) && sub.content_note) ? raw(`<div class="card mt-6"><div class="t-headline">${sub.verbatim ? 'Source and licence' : 'Source'}</div><p class="t-2 t-footnote mt-2">${esc(sub.content_note || '')}</p>${sub.links?.source ? `<p class="t-footnote mt-2"><a href="${esc(sub.links.source)}" target="_blank" rel="noopener">${'Read the original online'} ${icon('external')}</a></p>` : ''}</div>`) : ''}
      <div class="list mt-6"${/^\d+$/.test(cls.id) ? '' : ' hidden'}>
        ${raw(`<a class="list__item has-leading" href="${esc(sub.links?.ncert || 'https://ncert.nic.in/textbook.php')}" target="_blank" rel="noopener"><span class="list__leading list__leading--soft">${icon('book')}</span><span class="list__body"><span class="list__title">NCERT textbook</span><span class="list__sub">ncert.nic.in</span></span><span class="list__trailing">${icon('external', { class: 'chev' })}</span></a>`)}
        ${raw(`<a class="list__item has-leading" href="${esc(sub.links?.sample_paper || 'https://cbseacademic.nic.in/')}" target="_blank" rel="noopener"><span class="list__leading list__leading--soft">${icon('pdf')}</span><span class="list__body"><span class="list__title">CBSE syllabus & sample paper</span><span class="list__sub">cbseacademic.nic.in</span></span><span class="list__trailing">${icon('external', { class: 'chev' })}</span></a>`)}
      </div>
      <p class="legend"${sub.verbatim || deep ? ' hidden' : ''}>${raw('<span><span class="stars">★★★</span> most years</span><span><span class="stars">★★</span> often</span><span><span class="stars">★</span> sometimes</span><span>· stars are estimates</span>')}</p>`,
    mount(el) {
      const nb = el.querySelector('[data-ncertbook]');
      if (nb) import('./books.js').then((m) => m.subjectBookCard(nb, { cls, stream, sub })).catch(() => {});
      const b = el.querySelector('[data-mine]'); if (!b) return;
      const liveIds = stream.subjects.filter((x) => x.status === 'live' && subjectAllowed(cls.id, stream.id, x.id)).map((x) => x.id);
      b.addEventListener('click', () => {
        const on = store.toggleSubject(sub.id, liveIds);
        if (on === null) { toast('Keep at least one subject'); haptic('medium'); return; }
        b.className = `chip ${on ? 'is-on' : 'chip--outline'}`; b.setAttribute('aria-pressed', String(on));
        b.innerHTML = `${icon(on ? 'check' : 'plusSquare')}<span>${on ? 'My subject' : 'Add to my subjects'}</span>`;
        haptic(on ? 'success' : 'light'); toast(on ? `${sub.name} is back in Today and your plan` : `${sub.name} removed from Today and your plan`);
      });
    },
  };
}

/** Depth-first books: the way in. A timeline guide (HVAC History) and/or a roadmap (HVAC Mastery, the IIT KGP course, Feynman). */
function guideCards(cls, stream, sub) {
  const card = (href, ic, title, line) => `<a class="card continue pressable mb-4" href="${href}" style="--unit:#${sub.colour}"><span class="list__leading">${icon(ic)}</span><span class="continue__main"><span class="continue__title">${title}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${line}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  return [
    sub.timeline ? card(routeFor(cls.id, stream.id, sub.id, 'timeline'), 'clock', 'Timeline guide', 'Start here: the whole story in order, each milestone linked to its chapter') : '',
    sub.roadmap ? card(routeFor(cls.id, stream.id, sub.id, 'roadmap'), 'route', 'Roadmap', 'Start here: what to learn in what order, and the problems you will be able to solve') : '',
  ].join('');
}

const hoursWord = (min = 180) => (min % 60 ? `${min}-minute` : `${min / 60}-hour`);
/** Exam mode entry: a full paper (3 hours for most subjects); shows "running" when one is in progress for this subject. */
function examCard(cls, stream, sub) {
  if (!data.allChapters(sub).some((c) => c.items?.questions) && !sub.papers?.length) return '';
  const run = store.examSession();
  const mine = run && run.subject === sub.id && Date.now() < (run.endedAt || run.endsAt);
  const href = mine ? run.route : routeFor(cls.id, stream.id, sub.id, 'exam');
  return `<a class="card continue pressable mb-4" href="${esc(href)}" style="--unit:${mine ? 'var(--danger)' : '#' + sub.colour}"><span class="list__leading">${icon('timer')}</span><span class="continue__main"><span class="continue__title">${mine ? `Resume paper ${esc(run.paper)}` : 'Exam mode'}</span><span class="continue__sec" style="${mine ? '' : 'color:var(--text-2);font-weight:500'}">${mine ? 'Running · the clock is on' : `A full ${hoursWord(sub.duration_minutes)} paper in the ${patternWord(cls.id)} pattern · write on paper`}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
}

/** The chapter list shows a marks hint only when it is short: its first clause, without editors' notes in brackets
 *  ("placeholder", "estimate"), and not when it only repeats the unit name or runs past one line on a phone. */
function shortHint(hint, unit) {
  if (!hint) return '';
  const h = String(hint).split(';')[0].replace(/\s*\([^)]*(placeholder|estimate|shared)[^)]*\)/gi, '').trim();
  return h.length > 70 || h.toLowerCase() === String(unit?.name || '').toLowerCase() ? '' : h;
}
