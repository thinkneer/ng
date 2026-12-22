// Home (#/, #/home; old #/today and #/plan links land here): one next task, Continue reading, then three doors,
// School, Library and Career (admin decisions, 22 Dec 2026: "one home page, one task", then Career as the third door). Everything else is one door away.
import { html, raw, icon, largeTitle, esc, cover, today as todayDate, parseDate, daysBetween, fmtDate } from '../ui.js';
import { data, routeFor, className, isCareer } from '../data.js';
import { store } from '../store.js';
import { pwa } from '../pwa.js';
import { summary as recallSummary } from '../recall.js';
import { locked } from '../locks.js';
import * as T from '../timetable.js';

function greeting() {
  const h = new Date().getHours();
  return h < 5 ? 'Late night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening';
}

const PAPER_BLOCKS = ['figure', 'draw', 'derive', 'numerical', 'explain'];

/** The one thing to do next: { kicker, title, sub, href, colour?, reading? }. First match wins. */
async function nextTask(s, mine, last) {
  if (!s.class) return { kicker: 'Start here', title: 'Choose your class', sub: 'It sets your subjects and your next task. You can still read every class.', href: '#/school' };

  // 1. a timetable session happening now
  const tt = T.getTimetable();
  let over = false;
  if (tt) {
    const { now, plan } = T.nowAndNext(tt, await T.context());
    if (now?.sub && !T.kept(T.status(now, new Date()))) {
      const ch = now.ch && now.task !== 'exam' ? now.ch : null;
      const tab = { revise: 'mustknow', practise: 'practice' }[now.task] || 'read';
      return { kicker: `Now · until ${T.fmtTime(T.toHHMM(T.toMin(now.start) + now.mins))}`, title: ch ? ch.title : now.sub.name, sub: `${ch ? `${now.sub.short || now.sub.name} Ch ${ch.number}. ` : ''}${T.taskText(now)}`,
        href: now.task === 'exam' ? routeFor(s.class, s.stream, now.sub.id, 'exam-eve') : ch ? routeFor(s.class, s.stream, now.sub.id, ch.id, tab) : routeFor(s.class, s.stream, now.sub.id), colour: now.sub.colour };
    }
    over = T.dayDone(plan);
  }

  // 2. lines or cards due back today
  const rs = recallSummary();
  if (rs.due) return { kicker: 'Next', title: `Recall ${rs.due} ${rs.due === 1 ? 'line' : 'lines'}`, sub: `About ${rs.minutes} min. Say each answer before you tap, then write the ones you missed on paper.`, href: '#/recall' };
  if (rs.cardsDue) return { kicker: 'Next', title: `Go through ${rs.cardsDue} ${rs.cardsDue === 1 ? 'card' : 'cards'}`, sub: 'Then draw one of them on paper from memory.', href: '#/cards/today' };

  // 3. today's sessions were all kept and nothing is due: a quiet finish (time that passed without work is not "done")
  if (over) return { done: true, title: 'Done for today', sub: 'You kept today’s sessions and nothing is due. Close the phone.', href: '#/timetable' };

  // 4. the chapter being read: finish it, put it on paper, then the next one
  const roadTask = s.class === 'ai' ? await import('../road.js').then(async (R) => R.roadTask(await R.loadRoad())).catch(() => null) : null;
  if (roadTask && !(last && (last.f || 0) < 0.95)) return roadTask; // AI is walked milestone by milestone, not chapter by chapter
  if (last) {
    const { cls, subject: sub } = await data.resolve(last.cls, last.stream, last.sub).catch(() => ({}));
    const ch = cls && sub ? data.chapterOf(sub, last.ch).chapter : null;
    if (ch) {
      const name = sub.short || sub.name;
      const go = (c, tab) => routeFor(last.cls, last.stream, last.sub, c.id, tab);
      if ((last.f || 0) < 0.95) return { kicker: 'Continue reading', title: ch.title, sub: `${name} Ch ${ch.number} · ${Math.round((last.f || 0) * 100)}% read. Then close the phone and write what you remember.`, href: go(ch, 'read'), colour: last.colour, reading: true };
      if (PAPER_BLOCKS.some((k) => ch.blocks?.[k]) && !Object.values(store.progress().paper?.[`${sub.id}/${ch.id}`] || {}).some(Boolean)) return { kicker: 'Next · on paper', title: 'Now put it on paper', sub: `You have read ${name} Ch ${ch.number}, ${ch.title}. Take a pen: draw, derive and solve, then check here.`, href: go(ch, 'paper'), colour: last.colour, reading: true };
      const order = data.bookOrder(sub);
      const nx = order.slice(order.findIndex((c) => c.id === ch.id) + 1).find((c) => c.items?.notes);
      // books read in order: the next chapter is opened by hand at the end of this one
      if (nx && locked(cls, sub, nx)) return { kicker: 'Next chapter', title: nx.title, sub: `Open it at the end of ${name} Ch ${ch.number}.`, href: go(ch, 'notes'), colour: last.colour, reading: true };
      if (nx) return { kicker: 'Next chapter', title: nx.title, sub: `${name} Ch ${nx.number}${nx.read_minutes ? ` · about ${nx.read_minutes} min` : ''}. Read it once, then write what you remember on paper.`, href: go(nx, 'read'), colour: nx.unitObj?.colour, reading: true };
    }
  }

  // 5. first visit, or a finished book: the first chapter not read yet
  const tracker = store.progress().tracker || {};
  for (const sub of mine) {
    const ch = data.bookOrder(sub).find((c) => c.items?.notes && !locked(s.class, sub, c) && !tracker[`${sub.id}/${c.id}`]?.L && store.get(`reader.pos.${sub.id}/${c.id}`, 0) < 0.95);
    if (ch) return { kicker: 'Start here', title: ch.title, sub: `${sub.short || sub.name} Ch ${ch.number}${ch.read_minutes ? ` · about ${ch.read_minutes} min` : ''}. Read it once, then close the phone and write what you remember on paper.`, href: routeFor(s.class, s.stream, sub.id, ch.id, 'read'), colour: ch.unitObj?.colour };
  }
  return { kicker: 'Next', title: 'Read something good', sub: 'A story, a poem or a big idea from the Library.', href: '#/library' };
}

export async function home() {
  const s = store.settings;
  const [subjects, exams] = s.class ? await Promise.all([data.liveSubjects(s.class, s.stream).catch(() => []), data.examsFor(s.class, s.stream).catch(() => null)]) : [[], null];
  const dateOf = (id) => exams?.papers?.find((p) => p.subject === id)?.date || '9999';
  const mine = subjects.filter((x) => store.isMine(x.id)).sort((a, b) => dateOf(a.id).localeCompare(dateOf(b.id)));
  const t0 = todayDate();
  const paper = (exams?.papers || []).filter((p) => mine.some((m) => m.id === p.subject)).map((p) => ({ ...p, days: daysBetween(t0, parseDate(p.date)) })).filter((p) => p.days >= 0).sort((a, b) => a.days - b.days)[0];
  const last = store.get('reader.last', null);
  const task = await nextTask(s, mine, last);
  const mineName = s.class ? `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + s.stream[0].toUpperCase() + s.stream.slice(1) : ''}` : 'Classes 9 to 12';
  const career = isCareer(s.class);
  const paperLine = paper ? (paper.days === 0 ? `${paper.name} paper today` : `${paper.name} paper in ${paper.days} ${paper.days === 1 ? 'day' : 'days'}`) : '';

  return {
    title: 'Home', largeTitle: true, tab: 'home', noTopbar: true,
    html: html`${largeTitle(greeting(), { eyebrow: fmtDate(t0, { weekday: 'long', day: 'numeric', month: 'long' }) })}
      <button class="home-search pressable" type="button" data-search data-search-all>${raw(icon('search'))}<span>Search chapters, books and words</span><span class="kbd hide-phone">/</span></button>
      ${raw(`<a class="card card--hero pressable home-task ${task.done ? 'home-task--done' : ''}" href="${esc(task.href)}" ${task.colour ? `style="--unit:#${esc(task.colour)}"` : ''}>
        ${task.kicker ? `<span class="home-task__kicker">${esc(task.kicker)}</span>` : ''}
        <span class="home-task__title">${esc(task.title)}</span>
        <span class="home-task__sub">${esc(task.sub)}</span>
        <span class="home-task__go">${icon(task.done ? 'check' : 'arrowRight', { size: 24 })}</span></a>`)}
      ${last && !task.reading && !task.done ? raw(`<a class="card continue pressable mt-4" href="${routeFor(last.cls, last.stream, last.sub, last.ch, 'read')}" style="--unit:#${esc(last.colour)}">
        ${String(cover({ colour: last.colour, name: last.subject }, { small: true }))}
        <span class="continue__main"><span class="continue__sec">Continue reading</span><span class="continue__title truncate" style="display:block">Ch ${esc(String(last.number))} · ${esc(last.title)}</span><span class="continue__sec">${esc(last.subject)} · ${Math.round((last.f || 0) * 100)}% read</span></span>
        ${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      <nav class="doors" aria-label="School, Library and Career">
        <a class="door door--school pressable" href="#/school"><span class="door__ic">${raw(icon('layers', { size: 26 }))}</span><span class="door__t">School</span><span class="door__s">${career ? 'Classes 9 to 12' : mineName}</span>${paperLine && !career ? raw(`<span class="door__s">${esc(paperLine)}</span>`) : ''}</a>
        <a class="door door--library pressable" href="#/library"><span class="door__ic">${raw(icon('book', { size: 26 }))}</span><span class="door__t">Library</span><span class="door__s">Stories, poems and big ideas</span><span class="door__s">English and हिन्दी</span></a>
        <a class="door door--career pressable" href="#/career"><span class="door__ic">${raw(icon('route', { size: 26 }))}</span><span class="door__txt"><span class="door__t">Career</span><span class="door__s">${career ? `Your class: ${mineName}` : 'Fields to work in, deep study, study abroad'}</span></span></a>
      </nav>
      ${pwa.installable && !store.flag('install-dismissed') ? raw(`<div class="card mt-6 install-banner" id="install-card"><div class="row"><span class="list__leading list__leading--soft">${icon('install')}</span><div class="grow"><div class="t-headline">Install ng on this device</div><div class="t-2 t-footnote">Opens full-screen and works offline.</div></div></div><div class="row mt-4"><button class="btn btn--sm" type="button" data-install>Install</button><button class="btn btn--sm btn--ghost" type="button" data-install-later>Not now</button></div></div>`) : ''}`,
    mount(el) {
      el.querySelector('[data-install]')?.addEventListener('click', () => pwa.promptInstall());
      el.querySelector('[data-install-later]')?.addEventListener('click', () => { store.setFlag('install-dismissed', true); el.querySelector('#install-card')?.remove(); });
    },
  };
}
