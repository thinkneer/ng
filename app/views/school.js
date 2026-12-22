// School (#/school): the member's class. Subjects first, then paper dates, recall, cards and the timetable; Classes 9–12 sit
// at the foot. A member whose class is a Career one finds the same tools on Career (career.js). Home carries the one next task.
import { html, raw, icon, largeTitle, esc, cover, today as todayDate, parseDate, daysBetween, fmtDate } from '../ui.js';
import { data, routeFor, className, isCareer } from '../data.js';
import { store } from '../store.js';
import { state } from '../steps.js';
import { summary as recallSummary } from '../recall.js';
import * as T from '../timetable.js';

/** Today's timetable at a glance: the session now or next, with one tap to start or to say it's done. */
async function timetableCard(tt, s) {
  if (!tt) return `<a class="card continue pressable" href="#/timetable"><span class="list__leading" style="--unit:var(--accent)">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">Make your timetable</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">Three questions about your free time. We plan the subjects and chapters.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  const ctx = await T.context();
  const { now, next, plan } = T.nowAndNext(tt, ctx);
  const sc = T.score(tt, ctx);
  const p = now || next;
  if (!plan.length) return `<a class="card continue pressable" href="#/timetable"><span class="list__leading" style="--unit:#8795AB">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">No sessions today</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">A day off on your timetable. Rest is part of revision.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  if (!p) return `<a class="card continue pressable" href="#/timetable"><span class="list__leading" style="--unit:var(--success)">${icon('check')}</span><span class="continue__main"><span class="continue__title">Today's sessions are over</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${sc.keptToday === sc.totalToday ? 'All kept.' : 'Tap to mark any you did on paper.'}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  const end = T.toHHMM(T.toMin(p.start) + p.mins);
  const what = p.task === 'exam' ? 'Exam eve + timed paper' : p.ch ? `Ch ${p.ch.number} · ${esc(p.ch.title)}` : '';
  return `<a class="card continue pressable" href="#/timetable" style="--unit:#${p.sub?.colour || '8795AB'}"><span class="list__leading">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">${now ? 'Now' : `Next at ${T.fmtTime(p.start)}`} · ${esc(p.sub?.name || 'Free session')}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${what}${what ? ' · ' : ''}until ${T.fmtTime(end)} · ${sc.keptToday}/${sc.totalToday} kept today</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
}

/** Classes 9–12, the member's own marked. Opening another class only browses it. */
function allClasses(idx, mine) {
  const tile = (c) => {
    const badges = [c.id === mine ? '<span class="badge badge--new">Your class</span>' : '', c.status === 'live' ? '' : '<span class="badge badge--soon">Coming soon</span>'].filter(Boolean).join(' ');
    return `<a class="option pressable" href="#/${esc(c.id)}" ${c.id === mine ? 'aria-pressed="true"' : ''}><span class="num">${esc(c.id)}</span><span><span class="t-subhead" style="font-weight:600">${esc(c.name)}</span>${badges ? `<br>${badges}` : ''}</span></a>`;
  };
  return `<div class="section-head"><h2>Classes</h2></div>
      <div class="option-grid">${idx.classes.filter((c) => /^\d+$/.test(c.id)).map(tile).join('')}</div>
      <p class="t-footnote t-3 mt-6">Opening another class only lets you look around. Your class changes only when you tap “Make this my class” on its page.</p>`;
}
const mineName = (s) => `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + s.stream[0].toUpperCase() + s.stream.slice(1) : ''}`;

export async function school() {
  const s = store.settings;
  const idx = await data.index();
  if (!s.class) return welcome(idx);
  if (isCareer(s.class)) return { title: 'School', largeTitle: true, tab: 'school', back: '#/home', html: html`${largeTitle('School', { eyebrow: 'Classes 9 to 12' })}${raw(allClasses(idx, s.class))}` };
  const tools = await classTools(s);
  if (!tools) return nothingYet(s, idx);
  return {
    title: 'School', largeTitle: true, tab: 'school', back: '#/home',
    html: html`${largeTitle('School', { eyebrow: mineName(s) })}
      ${raw(tools.html)}
      ${raw(allClasses(idx, s.class))}
      ${raw(tools.foot)}`,
    mount: tools.mount,
  };
}

/** A member's own class: subjects, paper dates, recall, cards, trick of the day and timetable, on School or on Career.
 *  → { html, foot, mount } or null when the class has nothing written yet. */
export async function classTools(s) {
  const idx = await data.index();
  const [subjects, exams] = await Promise.all([data.liveSubjects(s.class, s.stream), data.examsFor(s.class, s.stream).catch(() => null)]);
  const order = (id) => { const p = exams?.papers?.find((x) => x.subject === id); return p ? p.date : '9999'; };
  const mine = subjects.filter((x) => store.isMine(x.id)).sort((a, b) => order(a.id).localeCompare(order(b.id)));
  const t0 = todayDate();
  const papers = (exams?.papers || []).filter((p) => mine.some((m) => m.id === p.subject)).map((p) => ({ ...p, days: daysBetween(t0, parseDate(p.date)) })).filter((p) => p.days >= 0).sort((a, b) => a.days - b.days);
  const next = papers[0];
  const boardYear = idx.classes.find((c) => c.id === s.class)?.board_year;
  const nextSubj = next && mine.find((m) => m.id === next.subject);
  const progress = store.progress();
  const last = store.get('reader.last', null);
  const rs = recallSummary();
  // Cards for today: the chapter being read + picture cards due on the Leitner schedule
  const lastSub = last && mine.find((m) => m.id === last.sub);
  const lastCh = lastSub && data.chapterOf(lastSub, last.ch).chapter;
  const curCards = lastCh?.items?.cards ? lastCh.cards : 0;
  const saved = (progress.mycards || []).length;
  const trick = trickOfTheDay(mine, progress, last, t0);
  if (!subjects.length) return null;
  const tt = T.getTimetable();
  const ttCard = await timetableCard(tt, s);
  return {
    html: String(html`<div class="section-head"><h2>Your subjects</h2><a href="#/subjects">Add or remove</a></div>
      <div class="shelf rise">
        ${mine.map((sub) => {
          const chapters = data.allChapters(sub);
          const withNotes = chapters.filter((c) => c.items?.notes || c.items?.mustknow).length;
          const done = chapters.filter((c) => state(sub, c, progress).done).length;
          const paper = papers.find((p) => p.subject === sub.id);
          return cover({ ...sub, metaLeft: withNotes ? `${withNotes}/${chapters.length} notes` : `${chapters.length} chapters` }, { href: routeFor(s.class, s.stream, sub.id), sub: paper ? `${paper.days} days` : className(s.class), pct: done ? Math.round((done / chapters.length) * 100) : null });
        })}
      </div>
      ${next || boardYear ? raw('<div class="section-head"><h2>Papers</h2></div>') : ''}
      ${next ? raw(`
      <a class="card card--hero pressable" href="${routeFor(s.class, s.stream, next.subject)}" style="--unit:#${nextSubj?.colour || '1F5FAD'}">
        <div class="row row--between">
          <div>
            <div class="t-footnote" style="opacity:.85;font-weight:600;text-transform:uppercase;letter-spacing:.04em">Next paper · ${esc(next.name)}</div>
            <div class="stat__value tnum" style="font-size:3.25rem;margin-top:.25rem">${next.days === 0 ? 'Today' : next.days}</div>
            <div class="t-subhead" style="opacity:.9">${next.days === 0 ? 'All the best.' : `${next.days === 1 ? 'day' : 'days'} left · ${fmtDate(next.date, { weekday: 'short', day: 'numeric', month: 'short' })}`}</div>
          </div>
          ${icon('arrowRight', { size: 28 })}
        </div>
      </a>`) : (boardYear ? raw(`<div class="card"><div class="t-headline">No upcoming papers</div><p class="t-2 t-subhead mt-2">Your board papers are done, or this year's date sheet is not out yet.</p></div>`) : '')}

      ${papers.length > 1 || exams?.practical_window ? raw(`<div class="card card--pad-0" style="margin-top:var(--s-5)"><div class="list" style="box-shadow:none;border:0">${papers.slice(1).map((p) => `<a class="list__item has-leading" href="${routeFor(s.class, s.stream, p.subject)}" style="--unit:#${mine.find((m) => m.id === p.subject)?.colour || '8795AB'}"><span class="list__leading">${icon('calendar')}</span><span class="list__body"><span class="list__title">${esc(p.name)}</span><span class="list__sub">${fmtDate(p.date, { weekday: 'short', day: 'numeric', month: 'short' })}${p.start ? ' · ' + esc(p.start) : ''}</span></span><span class="list__trailing tnum" style="font-weight:700;color:var(--unit)">${p.days} d</span></a>`).join('')}${exams?.practical_window ? `<div class="list__item t-2 t-footnote">Practical window: ${fmtDate(exams.practical_window.start, { day: 'numeric', month: 'short' })} – ${fmtDate(exams.practical_window.end, { day: 'numeric', month: 'short' })}. The gap days before each paper belong to that subject.</div>` : ''}</div></div>`) : ''}

      <div class="section-head"><h2>Recall</h2></div>
      <a class="card continue pressable" href="#/recall">
        <span class="list__leading" style="--unit:${rs.due ? 'var(--accent)' : '#8795AB'}">${raw(icon('bolt'))}</span>
        <span class="continue__main"><span class="continue__title">${rs.due ? `${rs.due} lines due today` : rs.seen ? 'Nothing due today' : 'Start recalling'}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${rs.due ? `about ${rs.minutes} min · tap to go` : rs.seen ? `${rs.seen} cards on your schedule · come back tomorrow` : 'After a chapter: Must know → Recall. Missed lines come back tomorrow.'}</span></span>
        ${raw(icon('chevronRight', { class: 'chev', size: 20 }))}
      </a>
      ${curCards || rs.cardsDue ? raw(`<a class="card continue pressable mt-3" href="#/cards/today" style="--unit:#${curCards ? last.colour : '0E8A7E'}"><span class="list__leading">${icon('cards')}</span><span class="continue__main"><span class="continue__title">Cards for today</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${[rs.cardsDue ? `${rs.cardsDue} due` : '', curCards ? `Ch ${lastCh.number} · ${esc(lastCh.title)}` : ''].filter(Boolean).join(' · ')} · swipe through</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${saved ? raw(`<a class="card continue pressable mt-3" href="#/cards/mine" style="--unit:#B0204F"><span class="list__leading">${icon('heart')}</span><span class="continue__main"><span class="continue__title">My cards</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${saved} saved</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${trick ? raw(`<div class="card trick mt-3" id="trick" style="--unit:#${trick.colour}"><div class="trick__head">${icon('sparkle')}<span>Trick of the day</span><span class="trick__ch">${esc(trick.sub.short || trick.sub.name)} · Ch ${trick.ch.number}</span></div><div class="trick__body" aria-live="polite"><span class="skeleton" style="display:block;height:1.4em;width:70%"></span><span class="skeleton mt-2" style="display:block;height:1em;width:90%"></span></div></div>`) : ''}
      <div class="section-head"><h2>Timetable</h2></div>
      ${raw(ttCard)}`),
    foot: boardYear ? `<p class="t-footnote t-3 mt-8">Board dates from the CBSE date sheet${exams?.date_checked ? `, checked ${fmtDate(exams.date_checked, { day: 'numeric', month: 'short', year: 'numeric' })}` : ''}. Recheck on cbse.gov.in.</p>` : '',
    mount(el) { if (trick) fillTrick(el.querySelector('#trick'), trick); },
  };
}

/* ---------- Trick of the day: one memory trick from a chapter already read (changes daily) ---------- */
function trickOfTheDay(mine, progress, last, t0) {
  const pool = [];
  for (const sub of mine) for (const c of data.allChapters(sub)) {
    if (!c.mnemonics) continue;
    const key = `${sub.id}/${c.id}`;
    const read = state(sub, c, progress).read || store.get(`reader.pos.${key}`, 0) >= 0.25 || (last && last.sub === sub.id && last.ch === c.id);
    if (read) for (let k = 0; k < c.mnemonics; k++) pool.push({ sub, ch: c, k, key, colour: c.unitObj.colour });
  }
  if (!pool.length) return null;
  return pool[Math.floor(t0.getTime() / 86400000) % pool.length];
}
const lite = (t) => esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\$([^$]+)\$/g, '$1');
async function fillTrick(box, trick) {
  const body = box?.querySelector('.trick__body'); if (!body) return;
  const m = (await data.memory())[trick.key]?.[trick.k];
  if (!m) { box.remove(); return; }
  body.innerHTML = `<div class="trick__trick">${lite(m.trick)}</div><div class="trick__meaning">${m.meaning.map(lite).join(' ')}</div>`;
}

/** A class whose subjects are not written yet: say so plainly, then offer what helps now (review 13 Dec 2026). */
function nothingYet(s, idx) {
  const cls = idx.classes.find((c) => c.id === s.class);
  const n = Number(s.class);
  const near = [];
  for (const [id, why] of [[String(n - 1), 'Make the base solid'], [String(n + 1), 'See where it leads']]) {
    const c = idx.classes.find((x) => x.id === id);
    if (!c) continue;
    const st = c.streams.find((x) => x.id === s.stream) || c.streams.find((x) => x.status === 'live') || c.streams[0];
    for (const sub of st?.subjects || []) if (sub.status === 'live') near.push({ href: routeFor(c.id, st.id, sub.id), title: `${c.name} ${sub.name}`, line: why, colour: sub.colour });
  }
  const more = [
    { href: '#/mind', title: 'How to study', line: 'One idea a day, each with a task on paper', ic: 'sparkle' },
    { href: '#/library', title: 'Library', line: 'English and Hindi books worth reading', ic: 'book' },
    { href: '#/languages/hindi-foundations', title: 'Language Foundations', line: 'Hindi and English grammar, step by step', ic: 'note' },
  ];
  const item = (x) => `<a class="list__item has-leading" href="${x.href}"${x.colour ? ` style="--unit:#${x.colour}"` : ''}><span class="list__leading${x.colour ? '' : ' list__leading--soft'}">${icon(x.ic || 'book')}</span><span class="list__body"><span class="list__title">${esc(x.title)}</span><span class="list__sub">${esc(x.line)}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`;
  return {
    title: 'School', largeTitle: true, tab: 'school', back: '#/home',
    html: html`${largeTitle('School', { eyebrow: mineName(s) })}
      <div class="notice mb-4">${raw(icon('clock'))}<div><strong>${esc(cls?.name || 'Your class')} notes are not written yet.</strong> They are added subject by subject. Until then, these help: every class stays open to you.</div></div>
      ${near.length ? raw(`<div class="section-head"><h2>Nearby classes</h2></div><div class="list">${near.slice(0, 6).map(item).join('')}</div>`) : ''}
      <div class="section-head"><h2>Read and think</h2></div>
      <div class="list">${raw(more.map(item).join(''))}</div>
      ${raw(allClasses(idx, s.class))}
      <p class="t-footnote t-3 mt-3">Picked the wrong class? Change it under More → Class, subjects &amp; appearance.</p>`,
  };
}

/** No class chosen yet. */
function welcome(idx) {
  return {
    title: 'School', largeTitle: true, tab: 'school', back: '#/home',
    html: html`${largeTitle('School', { eyebrow: 'Choose your class' })}
      <p class="t-2 mb-4">Open your class and tap “Make this my class”. It sets your subjects and your next task; you can still read every class.</p>
      ${raw(allClasses(idx, null))}`,
  };
}
