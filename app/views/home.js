// Home (#/, #/home; old #/today and #/plan links land here): one next task, Continue reading, then three doors,
// School, Library and Career, and the member's goal grid under them (25 Dec 2026) (admin decisions, 22 Dec 2026: "one home page, one task", then Career as the third door). Everything else is one door away.
import { html, raw, icon, largeTitle, esc, cover, today as todayDate, parseDate, daysBetween, fmtDate } from '../ui.js';
import { data, routeFor, className, isCareer } from '../data.js';
import { store } from '../store.js';
import { pwa } from '../pwa.js';
import { pile } from '../pile.js';
import { locked } from '../locks.js';
import { glance, state } from '../steps.js';
import * as T from '../timetable.js';
import { todaysRead } from '../daily.js';
import { goalGrid, miniGrid } from '../goal.js';
import * as GW from '../goal-week.js';
import { canSee as admin, mayRead, mayHelp, guideName, guideTile, freshDoor } from '../guide.js';

function greeting() {
  const h = new Date().getHours();
  return h < 5 ? 'Late night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening';
}

/** A chapter's next step as the one task (app/steps.js): Read, then Cards, then Paper. `fresh` = the kicker of a
 *  chapter not begun; `begun` = it was opened, even at 0 %. */
function stepTask({ cls, stream, sub, ch }, fresh = 'Next chapter', begun = false) {
  const at = `${sub.short || sub.name} Ch ${ch.number}`, st = state(sub, ch), page = { read: 'read', cards: 'cards', paper: 'paper' }[st.next];
  const task = { href: routeFor(cls.id, stream.id, sub.id, ch.id, page), colour: ch.unitObj?.colour, reading: true };
  if (st.next === 'cards') return { ...task, kicker: 'Next · cards', title: ch.title, sub: `You have read ${at}. Go through its ${ch.cards} cards, then put it on paper.` };
  if (st.next === 'paper') return { ...task, kicker: 'Next · on paper', title: 'Now put it on paper', sub: `${at}, ${ch.title}. Take a pen, do a few tasks, then check here.` };
  const f = readSoFar(sub, ch);
  if (begun || glance(sub, ch) !== 'new') return { ...task, kicker: 'Continue reading', title: ch.title, sub: `${at} · ${Math.round(f * 100)}% read. Then close the phone and write what you remember.` };
  return { ...task, kicker: fresh, title: ch.title, sub: `${at}${ch.read_minutes ? ` · about ${ch.read_minutes} min` : ''}. Read it once, then write what you remember on paper.` };
}
const readSoFar = (sub, ch) => Number(store.get(`reader.pos.${sub.id}/${ch.id}`, 0)) || 0;

/** The chapter worked on last: the one open in the reader, or one of the member's own with a newer tick (read on the chapter
 *  page, cards or paper finished). → { cls, stream, sub, ch } or null. */
async function currentChapter(s, mine) {
  const last = store.get('reader.last', null), tracker = store.progress().tracker || {};
  let at = last?.t || 0, own = null;
  for (const sub of mine) for (const ch of data.allChapters(sub)) {
    const t = Date.parse(tracker[`${sub.id}/${ch.id}`]?.updated || '') || 0;
    if (t > at) { at = t; own = { sub, ch }; }
  }
  const where = own ? [s.class, s.stream, own.sub.id, own.ch.id] : last ? [last.cls, last.stream, last.sub, last.ch] : null;
  if (!where) return null;
  const { cls, stream, subject: sub } = await data.resolve(...where).catch(() => ({}));
  const ch = cls && stream && sub ? data.chapterOf(sub, where[3]).chapter : null;
  return ch ? { cls, stream, sub, ch: { unitObj: data.chapterOf(sub, ch.id).unit, ...ch } } : null;
}

/** The one thing to do next: { kicker, title, sub, href, colour?, reading? }. First match wins. */
async function nextTask(s, mine, cur) {
  if (!s.class) return { kicker: 'Start here', title: 'Choose your class', sub: 'It sets your subjects and your next task. You can still read every class.', href: '#/school' };

  // 1. a timetable session happening now
  const tt = T.getTimetable();
  let over = false;
  if (tt) {
    const { now, plan } = T.nowAndNext(tt, await T.context());
    if (now?.sub && !T.kept(T.status(now, new Date()))) {
      const ch = now.ch && now.task !== 'exam' ? now.ch : null;
      const tab = T.taskPage(now.task);
      return { kicker: `Now · until ${T.fmtTime(T.toHHMM(T.toMin(now.start) + now.mins))}`, title: ch ? ch.title : now.sub.name, sub: `${ch ? `${now.sub.short || now.sub.name} Ch ${ch.number}. ` : ''}${T.taskText(now)}`,
        href: now.task === 'exam' ? routeFor(s.class, s.stream, now.sub.id, 'exam-eve') : ch ? routeFor(s.class, s.stream, now.sub.id, ch.id, tab) : routeFor(s.class, s.stream, now.sub.id), colour: now.sub.colour };
    }
    over = T.dayDone(plan);
  }

  // 2. today's pile: lines and cards due back, and a few new ones
  const today = await pile(mine).catch(() => ({ n: 0 }));
  if (today.n) return { kicker: 'Next', title: 'Today’s pile', sub: `${today.n} to recall, about ${today.minutes} min. Say each answer before you tap, then write the ones you missed on paper.`, href: '#/recall' };

  // 3. today's sessions were all kept and nothing is due: a quiet finish (time that passed without work is not "done")
  if (over) return { done: true, title: 'Done for today', sub: 'You kept today’s sessions and nothing is due. Close the phone.', href: '#/timetable' };

  // 4. AI is walked milestone by milestone (app/road.js), unless a chapter is half read
  const roadTask = s.class === 'ai' ? await import('../road.js').then(async (R) => R.roadTask(await R.loadRoad())).catch(() => null) : null;
  if (roadTask && !(cur && state(cur.sub, cur.ch).next === 'read')) return roadTask;

  // 5. the chapter being worked on, at its next step; once it is done, the next one in the book that is not
  if (cur) {
    const { cls, stream, sub, ch } = cur, go = (c, tab) => routeFor(cls.id, stream.id, sub.id, c.id, tab);
    if (state(sub, ch).next) return stepTask(cur, '', true);
    const order = data.bookOrder(sub);
    const nx = order.slice(order.findIndex((c) => c.id === ch.id) + 1).find((c) => state(sub, c).next);
    // books read in order: the next chapter is opened by hand at the end of this one
    if (nx && locked(cls, sub, nx)) return { kicker: 'Next chapter', title: nx.title, sub: `Open it at the end of ${sub.short || sub.name} Ch ${ch.number}.`, href: go(ch), colour: nx.unitObj?.colour, reading: true };
    if (nx) return stepTask({ cls, stream, sub, ch: nx }, 'Next chapter');
  }

  // 6. first visit, or a finished book: the first chapter not done yet
  for (const sub of mine) {
    const ch = data.bookOrder(sub).find((c) => state(sub, c).next && !locked(s.class, sub, c));
    if (ch) return { ...stepTask({ cls: { id: s.class }, stream: { id: s.stream }, sub, ch }, 'Start here'), reading: false };
  }
  return { kicker: 'Next', title: 'Read something good', sub: 'A story, a poem or a big idea from the Library.', href: '#/library' };
}

/** The daily read, under the doors: one article a day (app/daily.js). */
async function dailyCard() {
  const d = await todaysRead().catch(() => null);
  if (!d) return '';
  const { piece: p, topic } = d;
  return `<section class="card daily" aria-labelledby="daily-t"><h2 class="daily__h" id="daily-t">Daily read</h2>
    <a class="daily__main pressable" href="${esc(p.href)}"><span class="daily__t">${esc(p.title)}</span><span class="daily__s">${[topic?.name, p.by, p.minutes ? `about ${p.minutes} min` : '', p.mine ? 'only you see this' : ''].filter(Boolean).map(esc).join(' · ')}</span></a>
    <a class="daily__all" href="#/topics">All articles by topic</a></section>`;
}

// The private guide's door: a large picture when its owner has given it one (kept with the guide, not in the repo), else a quiet strip.
const guideDoor = (line) => {
  const t = guideTile();
  return t ? `<a class="door door--guide door--pic pressable" href="#/guide"><img class="door__pic" alt="" src="data:image/svg+xml,${encodeURIComponent(t.art)}"><span class="door__txt"><span class="door__t">${esc(guideName())}</span><span class="door__s">${esc(t.line || line)}</span></span></a>`
    : quietDoor(line);
};
const OWNER = 'Only you and those you choose';
const quietDoor = (line) => `<a class="door door--guide pressable" href="#/guide"><span class="door__ic">${icon('lock', { size: 22 })}</span><span class="door__txt"><span class="door__t">${esc(guideName())}</span><span class="door__s">${line}</span></span></a>`;

export async function home() {
  const s = store.settings;
  const [subjects, exams] = s.class ? await Promise.all([data.liveSubjects(s.class, s.stream).catch(() => []), data.examsFor(s.class, s.stream).catch(() => null)]) : [[], null];
  const dateOf = (id) => exams?.papers?.find((p) => p.subject === id)?.date || '9999';
  const mine = subjects.filter((x) => store.isMine(x.id)).sort((a, b) => dateOf(a.id).localeCompare(dateOf(b.id)));
  const t0 = todayDate();
  const paper = (exams?.papers || []).filter((p) => mine.some((m) => m.id === p.subject)).map((p) => ({ ...p, days: daysBetween(t0, parseDate(p.date)) })).filter((p) => p.days >= 0).sort((a, b) => a.days - b.days)[0];
  const cur = await currentChapter(s, mine);
  const task = await nextTask(s, mine, cur);
  const step = cur && !task.reading && !task.done && state(cur.sub, cur.ch).next; // the chapter in hand, when the task is something else
  const mineName = s.class ? `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + s.stream[0].toUpperCase() + s.stream.slice(1) : ''}` : 'Classes 9 to 12';
  const career = isCareer(s.class), grid = goalGrid();
  GW.catchUp();
  const week = GW.score(GW.monday()), kept = GW.lately();
  const paperLine = paper ? (paper.days === 0 ? `${paper.name} paper today` : `${paper.name} paper in ${paper.days} ${paper.days === 1 ? 'day' : 'days'}`) : '';

  return {
    title: 'Home', largeTitle: true, tab: 'home', noTopbar: true,
    html: html`${largeTitle(greeting(), { eyebrow: fmtDate(t0, { weekday: 'long', day: 'numeric', month: 'long' }) })}
      <button class="home-search pressable" type="button" data-search data-search-all>${raw(icon('search'))}<span>Search chapters, books and words</span><span class="kbd hide-phone">/</span></button>
      ${raw(`<a class="card card--hero pressable home-task ${task.done ? 'home-task--done' : ''} ${task.road ? 'home-task--road' : ''}" href="${esc(task.href)}" ${task.colour ? `style="--unit:#${esc(task.colour)}"` : ''}>
        ${task.kicker ? `<span class="home-task__kicker">${esc(task.kicker)}</span>` : ''}
        <span class="home-task__title">${esc(task.title)}</span>
        <span class="home-task__sub">${esc(task.sub)}</span>
        <span class="home-task__go">${icon(task.done ? 'check' : 'arrowRight', { size: 24 })}</span></a>`)}
      ${step ? raw(`<a class="card continue pressable mt-4" href="${routeFor(cur.cls.id, cur.stream.id, cur.sub.id, cur.ch.id, step)}" style="--unit:#${esc(cur.ch.unitObj?.colour || cur.sub.colour)}">
        ${String(cover({ colour: cur.ch.unitObj?.colour || cur.sub.colour, name: cur.sub.name }, { small: true }))}
        <span class="continue__main"><span class="continue__sec">${{ read: 'Continue reading', cards: 'Next · cards', paper: 'Next · on paper' }[step]}</span><span class="continue__title truncate" style="display:block">Ch ${esc(String(cur.ch.number))} · ${esc(cur.ch.title)}</span><span class="continue__sec">${esc(cur.sub.name)}${step === 'read' ? ` · ${Math.round(readSoFar(cur.sub, cur.ch) * 100)}% read` : ''}</span></span>
        ${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      <nav class="doors" aria-label="School, Library, Career, Great Works and your goal grid">
        <a class="door door--school pressable" href="#/school"><span class="door__ic">${raw(icon('layers', { size: 26 }))}</span><span class="door__t">School</span><span class="door__s">${career ? 'Classes 9 to 12' : mineName}</span>${paperLine && !career ? raw(`<span class="door__s">${esc(paperLine)}</span>`) : ''}</a>
        <a class="door door--library pressable" href="#/library"><span class="door__ic">${raw(icon('book', { size: 26 }))}</span><span class="door__t">Library</span><span class="door__s">Stories, poems and big ideas</span><span class="door__s">English and हिन्दी</span></a>
        <a class="door door--career pressable" href="#/career"><span class="door__ic">${raw(icon('route', { size: 26 }))}</span><span class="door__txt"><span class="door__t">Career</span><span class="door__s">${career ? `Your class: ${mineName}` : 'Fields to work in, deep study, study abroad'}</span></span></a>
        <a class="door door--career door--works pressable" href="#/works"><span class="door__ic">${raw(icon('pyramid', { size: 26 }))}</span><span class="door__txt"><span class="door__t">Great Works</span><span class="door__s">What humans built, and how we know</span></span></a>
        <a class="door door--goal pressable" href="#/goal"><span class="door__txt"><span class="door__t">Goal grid</span><span class="door__s">${grid.goal.trim() || 'One goal, the eight things it needs, 64 small steps'}</span>${week.of ? raw(`<span class="door__score"><b>${week.got}</b> of ${week.of} this week</span>`) : ''}</span><span class="door__grid">${raw(miniGrid(grid, (id) => GW.depth(kept[id])))}</span></a>
        ${admin() ? raw(guideDoor(OWNER)) : ''}
      </nav>
      ${raw(await dailyCard())}
      ${pwa.installable && !store.flag('install-dismissed') ? raw(`<div class="card mt-6 install-banner" id="install-card"><div class="row"><span class="list__leading list__leading--soft">${icon('install')}</span><div class="grow"><div class="t-headline">Install ng on this device</div><div class="t-2 t-footnote">Opens full-screen and works offline.</div></div></div><div class="row mt-4"><button class="btn btn--sm" type="button" data-install>Install</button><button class="btn btn--sm btn--ghost" type="button" data-install-later>Not now</button></div></div>`) : ''}`,
    mount(el) {
      const fresh = (line) => freshDoor().then(() => { const d = el.querySelector('.door--guide'), now = guideDoor(line); if (d && d.dataset.was !== now) { d.insertAdjacentHTML('afterend', now); d.nextElementSibling.dataset.was = now; d.remove(); } }).catch(() => {});
      if (admin()) fresh(OWNER); else mayRead().then(async (ok) => { if (!ok) return; const help = await mayHelp(), line = help ? 'Today, and how it went' : 'Shared with you'; if (el.isConnected && !el.querySelector('.door--guide')) el.querySelector('.doors').insertAdjacentHTML(help ? 'afterbegin' : 'beforeend', guideDoor(line)); fresh(line); }); // asked after the page shows, so Home never waits for it
      el.querySelector('[data-install]')?.addEventListener('click', () => pwa.promptInstall());
      el.querySelector('[data-install-later]')?.addEventListener('click', () => { store.setFlag('install-dismissed', true); el.querySelector('#install-card')?.remove(); });
    },
  };
}
