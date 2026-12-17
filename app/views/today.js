import { html, raw, icon, largeTitle, esc, cover, today as todayDate, parseDate, daysBetween, fmtDate } from '../ui.js';
import { data, routeFor, className } from '../data.js';
import { store } from '../store.js';
import { pwa } from '../pwa.js';
import { summary as recallSummary } from '../recall.js';
import * as T from '../timetable.js';

/** Today's timetable at a glance: the session now or next, with one tap to start or to say it's done. */
async function timetableCard(tt, s) {
  if (!tt) return `<a class="card continue pressable mb-4" href="#/timetable"><span class="list__leading" style="--unit:var(--accent)">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">Make your timetable</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">Three questions about your free time. We plan the subjects and chapters, and track your streak.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  const ctx = await T.context();
  const { now, next, plan } = T.nowAndNext(tt, ctx);
  const sc = T.score(tt, ctx);
  const p = now || next;
  const streak = `<span class="badge tt-badge">${sc.streak ? `${icon('flame')} ${sc.streak}-day streak` : `${sc.points} pts`}</span>`;
  if (!plan.length) return `<a class="card continue pressable mb-4" href="#/timetable"><span class="list__leading" style="--unit:#8795AB">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">No sessions today ${streak}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">A day off on your timetable. Rest is part of revision.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  if (!p) return `<a class="card continue pressable mb-4" href="#/timetable"><span class="list__leading" style="--unit:var(--success)">${icon('check')}</span><span class="continue__main"><span class="continue__title">Today's sessions are over ${streak}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${sc.keptToday} of ${sc.totalToday} kept. Tap to mark any you did on paper.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  const end = T.toHHMM(T.toMin(p.start) + p.mins);
  const what = p.task === 'exam' ? 'Exam eve + timed paper' : p.ch ? `Ch ${p.ch.number} · ${esc(p.ch.title)}` : '';
  return `<a class="card continue pressable mb-4" href="#/timetable" style="--unit:#${p.sub?.colour || '8795AB'}"><span class="list__leading">${icon('calendar')}</span><span class="continue__main"><span class="continue__title">${now ? 'Now' : `Next at ${T.fmtTime(p.start)}`} · ${esc(p.sub?.name || 'Free session')} ${streak}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${what}${what ? ' · ' : ''}until ${T.fmtTime(end)} · ${sc.keptToday}/${sc.totalToday} kept today</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
}

function greeting() {
  const h = new Date().getHours();
  return h < 5 ? 'Late night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening';
}

export async function today() {
  const s = store.settings;
  if (!s.class) return welcome();
  const [subjects, exams] = await Promise.all([data.liveSubjects(s.class, s.stream), data.examsFor(s.class, s.stream).catch(() => null)]);
  const order = (id) => { const p = exams?.papers?.find((x) => x.subject === id); return p ? p.date : '9999'; };
  const mine = subjects.filter((x) => store.isMine(x.id)).sort((a, b) => order(a.id).localeCompare(order(b.id)));
  const t0 = todayDate();
  const papers = (exams?.papers || []).filter((p) => mine.some((m) => m.id === p.subject)).map((p) => ({ ...p, days: daysBetween(t0, parseDate(p.date)) })).filter((p) => p.days >= 0).sort((a, b) => a.days - b.days);
  const next = papers[0];
  const boardYear = (await data.index()).classes.find((c) => c.id === s.class)?.board_year;
  const nextSubj = next && mine.find((m) => m.id === next.subject);
  const progress = store.progress();
  const todayStr = fmtDate(t0, { weekday: 'long', day: 'numeric', month: 'long' });
  const last = store.get('reader.last', null);
  const rs = recallSummary();
  // Cards for today: the chapter being read + picture cards due on the Leitner schedule
  const lastSub = last && mine.find((m) => m.id === last.sub);
  const lastCh = lastSub && data.chapterOf(lastSub, last.ch).chapter;
  const curCards = lastCh?.items?.cards ? lastCh.cards : 0;
  const saved = (progress.mycards || []).length;
  const trick = trickOfTheDay(mine, progress, last, t0);
  if (!subjects.length) return nothingYet(s);
  const tt = T.getTimetable();
  const ttCard = await timetableCard(tt, s);
  // First visit: one tap to the first chapter instead of instructions (review 13 Dec 2026).
  const started = last || mine.some((m) => Object.keys(progress.tracker || {}).some((k) => k.startsWith(`${m.id}/`)));
  const firstSub = !started && mine.find((m) => data.allChapters(m).some((c) => c.items?.notes));
  const firstCh = firstSub && data.bookOrder(firstSub).find((c) => c.items?.notes);
  const startCard = firstCh ? `<a class="card continue pressable mb-4" href="${routeFor(s.class, s.stream, firstSub.id, firstCh.id, 'read')}" style="--unit:#${firstCh.unitObj.colour}"><span class="list__leading">${icon('book')}</span><span class="continue__main"><span class="continue__title">Start here · ${esc(firstSub.short || firstSub.name)} Ch ${esc(String(firstCh.number))}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${esc(firstCh.title)}. Read it once${firstCh.read_minutes ? ` (about ${firstCh.read_minutes} min)` : ''}, then close the phone and write what you remember on paper.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>` : '';

  return {
    title: 'Today', largeTitle: true, tab: 'today',
    html: html`${largeTitle(greeting(), { eyebrow: todayStr })}
      ${raw(startCard)}
      ${raw(ttCard)}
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
      ${last ? raw(`<div class="section-head"><h2>Continue reading</h2></div>
      <a class="card continue pressable" href="${routeFor(last.cls, last.stream, last.sub, last.ch, 'read')}" style="--unit:#${last.colour}">
        ${String(cover({ colour: last.colour, name: last.subject }, { small: true }))}
        <span class="continue__main"><span class="continue__title truncate" style="display:block">Ch ${last.number} · ${esc(last.title)}</span><span class="continue__sec">${esc(last.subject)} · ${Math.round((last.f || 0) * 100)}% read</span><span class="bar"><span style="width:${Math.round((last.f || 0) * 100)}%"></span></span></span>
        ${icon('chevronRight', { class: 'chev', size: 20 })}
      </a>`) : ''}

      <div class="section-head"><h2>Your subjects</h2><a href="#/subjects">Add or remove</a></div>
      <div class="shelf rise">
        ${mine.map((sub) => {
          const chapters = data.allChapters(sub);
          const withNotes = chapters.filter((c) => c.items?.notes || c.items?.mustknow).length;
          const revised = chapters.filter((c) => progress.tracker?.[`${sub.id}/${c.id}`]?.R1).length;
          const paper = papers.find((p) => p.subject === sub.id);
          return cover({ ...sub, metaLeft: withNotes ? `${withNotes}/${chapters.length} notes` : `${chapters.length} chapters` }, { href: routeFor(s.class, s.stream, sub.id), sub: paper ? `${paper.days} days` : className(s.class), pct: revised ? Math.round((revised / chapters.length) * 100) : null });
        })}
      </div>
      ${pwa.installable && !store.flag('install-dismissed') ? raw(`<div class="card mt-6 install-banner" id="install-card"><div class="row"><span class="list__leading list__leading--soft">${icon('install')}</span><div class="grow"><div class="t-headline">Install ng on this device</div><div class="t-2 t-footnote">Opens full-screen and works offline.</div></div></div><div class="row mt-4"><button class="btn btn--sm" type="button" data-install>Install</button><button class="btn btn--sm btn--ghost" type="button" data-install-later>Not now</button></div></div>`) : ''}
      ${boardYear ? raw(`<p class="t-footnote t-3 mt-8">Board dates from the CBSE date sheet${exams?.date_checked ? `, checked ${fmtDate(exams.date_checked, { day: 'numeric', month: 'short', year: 'numeric' })}` : ''}. Recheck on cbse.gov.in.</p>`) : ''}`,
    mount(el) {
      if (trick) fillTrick(el.querySelector('#trick'), trick);
      el.querySelector('[data-install]')?.addEventListener('click', () => pwa.promptInstall());
      el.querySelector('[data-install-later]')?.addEventListener('click', () => { store.setFlag('install-dismissed', true); el.querySelector('#install-card')?.remove(); });
    },
  };
}

/* ---------- Trick of the day: one memory trick from a chapter already read (changes daily) ---------- */
function trickOfTheDay(mine, progress, last, t0) {
  const pool = [];
  for (const sub of mine) for (const c of data.allChapters(sub)) {
    if (!c.mnemonics) continue;
    const key = `${sub.id}/${c.id}`;
    const read = progress.tracker?.[key]?.L || store.get(`reader.pos.${key}`, 0) >= 0.25 || (last && last.sub === sub.id && last.ch === c.id);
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
async function nothingYet(s) {
  const idx = await data.index();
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
    title: 'Today', largeTitle: true, tab: 'today',
    html: html`${largeTitle(greeting(), { eyebrow: fmtDate(todayDate(), { weekday: 'long', day: 'numeric', month: 'long' }) })}
      <div class="notice mb-4">${raw(icon('clock'))}<div><strong>${esc(cls?.name || 'Your class')} notes are not written yet.</strong> They are added subject by subject. Until then, these help: every class stays open to you.</div></div>
      ${near.length ? raw(`<div class="section-head"><h2>Nearby classes</h2></div><div class="list">${near.slice(0, 6).map(item).join('')}</div>`) : ''}
      <div class="section-head"><h2>Read and think</h2></div>
      <div class="list">${raw(more.map(item).join(''))}</div>
      <p class="t-footnote t-3 mt-6">Picked the wrong class? Change it under More → Class, subjects &amp; appearance.</p>`,
  };
}

async function welcome() {
  const idx = await data.index();
  return {
    title: 'ng', largeTitle: true, tab: 'today',
    html: html`${largeTitle('Board prep that fits in your pocket', { eyebrow: 'Free · members only' })}
      <p class="t-2 mb-4">Must-have notes, formula sheets, practice by question type, timed papers and a countdown to each of your papers. Pick your class to start.</p>
      <div class="option-grid">
        ${idx.classes.map((c) => raw(`<a class="option pressable" href="#/${c.id}">
          <span class="num">${c.id}</span>
          <span><span class="t-subhead" style="font-weight:600">${esc(c.name)}</span><br>${c.status === 'live' ? '<span class="badge badge--live">Live</span>' : '<span class="badge badge--soon">Coming soon</span>'}</span></a>`))}
      </div>
      <div class="list mt-6">
        ${raw(`<div class="list__item"><span class="list__leading list__leading--soft">${icon('book')}</span><span class="list__body"><span class="list__title">Notes written for marks</span><span class="list__sub">Most-repeated questions, answer skeletons with step marks, traps</span></span></div>`)}
        ${raw(`<div class="list__item"><span class="list__leading list__leading--soft">${icon('timer')}</span><span class="list__body"><span class="list__title">Practice and timed papers</span><span class="list__sub">On the CBSE 2026–27 pattern, with marking schemes</span></span></div>`)}
        ${raw(`<div class="list__item"><span class="list__leading list__leading--soft">${icon('plan')}</span><span class="list__body"><span class="list__title">Board plan</span><span class="list__sub">Days left to each of your papers</span></span></div>`)}
      </div>
      <p class="t-footnote t-3 mt-6">Your study data saves on this device. Nothing here asks for your real name or school.</p>`,
  };
}
