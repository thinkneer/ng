import { html, raw, icon, largeTitle, listItem, esc, toast, haptic, cover } from '../ui.js';
import { data, routeFor, streamless, CAREER, doorOf, toolsOf } from '../data.js';
import { store } from '../store.js';
import { chapterRows } from './steps.js';
import { access, classLocked, subjectAllowed } from '../access.js';

// Footnote under the subject shelf of each class after Class 12.
const AFTER_12_NOTES = {
  hvac: 'Books for HVAC engineers and students. Each book names its sources on its subject page.',
  feynman: 'Our own study notes on The Feynman Lectures on Physics, lecture by lecture. Every chapter links to the free original on Caltech\'s site.',
  languages: 'Grammar and the craft of a language, step by step: letters and sounds, words, rules, sentences, style and poetry. Every example is our own; every step links to Library works that show it in use.',
  economics: 'Economics from First Principles: how people, firms and countries choose when they cannot have everything. Every idea is built from a few principles and tried on real numbers, on paper.',
  ielts: 'Our own guide to the IELTS test for study abroad: the format, a study roadmap and every module explained. Official practice material is on ielts.org.',
};

// Language subjects (English, Hindi, …) are taken by every stream, so the stream pages list them on their own, below
// the stream's subjects (admin request, 17 Dec 2026: "Science is only Physics, Chemistry, Maths, Bio"). Data and routes
// are unchanged: a language still lives in each stream's subject list.
export const isLanguage = (id) => /^(english|hindi|sanskrit|urdu)(-|$)/.test(id);
// Core, Elective… are CBSE's course names; students know the books. So a class shows one tile per language
// ("English"), and its page lists the books by name with a small Core / Elective tag (admin decision, 17 Dec 2026).
const family = (id) => id.split('-')[0];
const familyName = (f) => ({ english: 'English', hindi: 'हिन्दी', sanskrit: 'संस्कृत', urdu: 'Urdu' }[f] || f);
const courseTag = (sub) => sub.name.replace(/^(English|Hindi|Sanskrit|Urdu)\s*/i, '') || sub.name;
/** A unit's book: "Literature: Flamingo (prose)" → Flamingo · prose; "Kaleidoscope: poetry" → Kaleidoscope · poetry.
 *  Units without a book name (Reading Skills, Writing, Fiction) return book null. */
function bookOf(u) {
  if (u.book) return { book: u.book, part: u.part || '' };
  const n = String(u.name || '').replace(/^Literature:\s*/i, '');
  const m = n.match(/^([^:(]+?)\s*(?::\s*(.+)|\((.+)\))?$/);
  if (!m || !/^Literature:|:/.test(u.name)) return { book: null, part: '' };
  return { book: m[1].trim(), part: (m[2] || m[3] || '').trim() };
}
/** Every language subject of a class, one entry per family: { f, name, subs: [{ sub, stream }] } (live stream first). */
function languagesOf(cls) {
  const out = [];
  const mine = store.settings.stream;
  const streams = [...cls.streams].sort((a, b) => (b.status === 'live') - (a.status === 'live') || (b.id === mine) - (a.id === mine));
  for (const st of streams) for (const x of st.subjects) {
    if (!isLanguage(x.id)) continue;
    let g = out.find((o) => o.f === family(x.id));
    if (!g) out.push(g = { f: family(x.id), name: familyName(family(x.id)), subs: [] });
    const have = g.subs.find((s) => s.sub.id === x.id);
    const better = x.status === 'live' && st.status === 'live';
    if (!have) g.subs.push({ sub: x, stream: st });
    else if (better && !(have.sub.status === 'live' && have.stream.status === 'live')) Object.assign(have, { sub: x, stream: st });
  }
  const pos = (id) => cls.streams.flatMap((st) => st.subjects.map((x) => x.id)).indexOf(id);
  for (const g of out) {
    g.subs.sort((a, b) => pos(a.sub.id) - pos(b.sub.id));
    g.live = g.subs.some((s) => s.sub.status === 'live' && s.stream.status === 'live');
    g.books = [...new Set(g.subs.flatMap((s) => (s.sub.units || []).map((u) => bookOf(u).book).filter(Boolean)))];
  }
  return out;
}

const streamName = (id) => ({ general: 'All subjects', science: 'Science', commerce: 'Commerce', humanities: 'Humanities' }[id] || id);

/** #/classes — pick a class. */
export async function classes() {
  if (classLocked()) return subjectsTab(); // the admin set this member's class
  const idx = await data.index();
  const chosen = store.settings.class;
  const at = (door) => idx.classes.filter((c) => doorOf(c.id) === door);
  const groups = [{ list: at('school') }, { title: 'Career', list: CAREER.flatMap((g) => g.classes).map((id) => idx.classes.find((c) => c.id === id)).filter(Boolean) }, { title: 'Library', list: at('library') }].filter((g) => g.list.length);
  return {
    title: 'Choose your class', largeTitle: true, tab: 'classes', back: chosen ? `#/${toolsOf(chosen)}` : '#/school',
    html: html`${largeTitle('Choose your class', { eyebrow: 'CBSE' })}
      <p class="t-2 t-subhead mb-4">Your class sets your next task, your subjects and your plan. You can still open every other class.</p>
      ${groups.map((g) => raw(`${g.title ? `<div class="section-head"><h2>${g.title}</h2></div>` : ''}<div class="option-grid">${g.list.map((c) => `<a class="option pressable" href="#/${c.id}" ${chosen === c.id ? 'aria-current="true"' : ''}>
          <span class="num ${/^\d+$/.test(c.id) ? '' : 'num--word'}">${/^\d+$/.test(c.id) ? c.id : esc(c.name)}</span>
          <span>${/^\d+$/.test(c.id) ? `<span class="t-subhead" style="font-weight:600">${esc(c.name)}</span><br>` : ''}
          ${c.status === 'live' ? '<span class="badge badge--live">Live</span>' : '<span class="badge badge--soon">Coming soon</span>'}${c.board_year ? ' <span class="badge">Board year</span>' : ''}</span>
        </a>`).join('')}</div>`))}
      <a class="lb-tile pressable" href="#/library"><span class="lb-tile__books" aria-hidden="true"><span style="--c:#8A3B6B"></span><span style="--c:#2E6B4F"></span><span style="--c:#B5651D"></span><span style="--c:#2C5F8A"></span><span style="--c:#C0392B"></span></span><span><span class="lb-tile__t">Library</span><br><span class="lb-tile__s">English and हिन्दी books, poets and writers, Class 9 to beyond school</span></span></a>
      <p class="t-footnote t-3 mt-6">Classes and subjects open as their material is ready; the ones marked Live have content now.</p>`,
  };
}

/** #/11 or #/12 — pick a stream. */
export async function streams(route) {
  const { cls } = await data.resolve(route.classId);
  if (!cls) return notFound();
  if (streamless(cls.id)) return subjectsOf({ ...route, streamId: 'general' });
  const langs = languagesOf(cls);
  return {
    title: `${cls.name}`, largeTitle: true, tab: 'subjects', back: '#/school',
    html: html`${largeTitle(cls.name, { eyebrow: 'Choose your stream' })}
      <div class="list">
        ${cls.streams.map((s) => listItem({
          href: `#/${cls.id}/${s.id}`, title: s.name,
          sub: s.subjects.filter((x) => !isLanguage(x.id)).map((x) => x.short).join(' · '),
          leading: icon('layers'), leadingStyle: s.status === 'live' ? '' : 'background:var(--surface-2);color:var(--text-2)',
          trailing: s.status === 'live' ? '<span class="badge badge--live">Live</span>' : '<span class="badge badge--soon">Coming soon</span>',
        }))}
      </div>
      ${langs.length ? raw(`<div class="section-head"><h2>Languages</h2></div>
      <div class="list">${langs.map((g) => String(listItem({
        href: `#/${cls.id}/${g.f}`, title: g.name, sub: g.books.length ? esc(g.books.join(' · ')) : (g.live ? 'Every stream' : 'Coming soon'),
        leading: icon('book'), leadingStyle: g.live ? '' : 'background:var(--surface-2);color:var(--text-2)',
        trailing: g.live ? '<span class="badge badge--live">Live</span>' : '<span class="badge badge--soon">Coming soon</span>',
      }))).join('')}</div>`) : ''}`,
  };
}

/** #/12/science or #/10 — subject list for a class (+ stream). Also sets this as the student's class. */
export async function subjectsOf(route) {
  const { cls, stream } = await data.resolve(route.classId, route.streamId);
  if (!cls || !stream) return notFound();
  const exams = await data.examsFor(cls.id, stream.id).catch(() => null);
  const live = stream.status === 'live';
  const settings = store.settings;
  const isCurrent = settings.class === cls.id && settings.stream === stream.id;
  const shown = stream.subjects.filter((s) => subjectAllowed(cls.id, stream.id, s.id));
  const hidden = stream.subjects.length - shown.length;
  const title = streamless(cls.id) ? cls.name : `${cls.name} ${stream.name}`;
  // Streams list only their own subjects; languages sit on a shelf of their own below (classes 9–10 keep one shelf).
  const split = !streamless(cls.id) && /^\d+$/.test(cls.id);
  const langs = split ? languagesOf(cls).filter((g) => g.subs.some((x) => x.stream.id === stream.id)) : [];
  const core = split ? shown.filter((s) => !isLanguage(s.id)) : shown;
  const shelf = (list) => list.map((s) => {
    const paper = exams?.papers?.find((p) => p.subject === s.id);
    const chapters = s.units?.reduce((n, u) => n + u.chapters.length, 0) || 0;
    const liveS = s.status === 'live';
    return cover({ ...s, colour: s.colour || '7A8699', metaLeft: liveS ? (s.counts?.notes ? `${s.counts.notes}/${chapters} notes` : `${chapters} chapters`) : '' }, { href: liveS || store.get('session', null)?.role === 'admin' ? routeFor(cls.id, stream.id, s.id) : '', sub: paper ? `Paper ${fmt(paper.date)}` : (liveS ? cls.name : 'Soon'), soon: !liveS, toggle: liveS && isCurrent ? { on: store.isMine(s.id) } : null });
  });
  return {
    title, largeTitle: true, tab: 'subjects', back: ['hvac', 'economics'].includes(cls.id) ? `#/${cls.id}` : streamless(cls.id) ? `#/${doorOf(cls.id)}` : `#/${cls.id}`,
    html: html`${largeTitle(title, { eyebrow: live ? 'Subjects' : 'Coming soon' })}
      ${!live ? raw(`<div class="notice notice--warn mb-4">${icon('clock')}<div><strong>Coming soon.</strong> This class is set up but has no content yet. You can still choose it so the app is ready when material lands.</div></div>`) : ''}
      ${!isCurrent && !classLocked() ? raw(`<button class="btn btn--block mb-4" type="button" data-choose>${icon('check')} Make this my class</button>`) : raw(`<p class="t-2 t-subhead mb-4">Tap <span class="pin-demo">${icon('check')}</span> to drop a subject from Today, Practice, Recall and your plan; tap <span class="pin-demo pin-demo--off">${icon('plusSquare')}</span> to bring it back. Every subject stays readable here.</p>`)}
      <div class="shelf rise">${shelf(core)}</div>
      ${langs.length ? raw(`<div class="section-head"><h2>Languages</h2></div><div class="shelf rise">${langs.map((g) => String(cover({ id: g.f, name: g.name, colour: g.subs[0].sub.colour || '7A8699', metaLeft: g.books.join(' · ') }, { href: g.live ? `#/${cls.id}/${g.f}` : '', sub: g.live ? `${g.books.length || g.subs.length} books` : 'Soon', soon: !g.live }))).join('')}</div>`) : ''}
      ${shown.some((x) => data.allChapters(x).some((c) => c.items?.likely)) ? raw(`<a class="card continue pressable mt-6" href="#/${cls.id}/${stream.id}/likely"><span class="list__leading" style="--unit:var(--accent)">${icon('sparkle')}</span><span class="continue__main"><span class="continue__title">Likely board questions</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">Every subject and chapter, on one page</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}
      ${cls.id === 'hvac' ? raw(`<div class="list mt-4">${String(listItem({ href: '#/glossary', title: 'HVAC glossary', sub: 'Every term you can tap in the HVAC books · only you see it', leading: icon('book'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' }))}</div>`) : ''}
      ${hidden ? raw(`<p class="t-footnote t-2 mt-4">${hidden} more subject${hidden > 1 ? 's are' : ' is'} not open for you yet. Your admin decides which subjects you see.</p>`) : ''}
      ${/^\d+$/.test(cls.id) ? '' : raw(`<p class="t-footnote t-3 mt-4">${esc(AFTER_12_NOTES[cls.id] || 'Books after Class 12. Each book names its sources on its subject page.')}</p>`)}${!/^\d+$/.test(cls.id) ? '' : raw(`<p class="t-footnote t-3 mt-4">Syllabus: the current rationalised CBSE syllabus${stream.subjects.find((s) => s.syllabus_year) ? ` (${esc(stream.subjects.find((s) => s.syllabus_year).syllabus_year)})` : ''}. Links to NCERT and CBSE are on each subject page.</p>`)}`,
    mount(el) {
      const liveIds = shown.filter((x) => x.status === 'live').map((x) => x.id);
      el.addEventListener('click', (e) => {
        const b = e.target.closest('[data-toggle-subject]'); if (!b) return;
        e.preventDefault();
        const id = b.dataset.toggleSubject, name = stream.subjects.find((x) => x.id === id)?.name || id;
        const on = store.toggleSubject(id, liveIds);
        if (on === null) { toast('Keep at least one subject'); haptic('medium'); return; }
        b.setAttribute('aria-pressed', String(on)); b.innerHTML = icon(on ? 'check' : 'plusSquare');
        b.setAttribute('aria-label', `${on ? 'Remove' : 'Add'} ${name} ${on ? 'from' : 'to'} my subjects`);
        b.closest('.book-wrap').classList.toggle('is-off', !on); haptic(on ? 'success' : 'light');
        toast(on ? `${name} added to your subjects` : `${name} removed from Today and your plan`, { action: 'Undo', onAction: () => { store.toggleSubject(id, liveIds); location.reload(); } });
      });
      el.querySelector('[data-choose]')?.addEventListener('click', () => {
        store.setSettings({ class: cls.id, stream: stream.id, subjects: shown.filter((s) => s.status === 'live').map((s) => s.id) });
        haptic('success');
        toast(`${title} is now your class`, { action: 'Open', onAction: () => { location.hash = `#/${toolsOf(cls.id)}`; } });
        location.hash = `#/${toolsOf(cls.id)}`;
      });
    },
  };
}

/** #/12/english — one page for a language: every book of every course (Core, Elective…), by book name. */
export async function language(route) {
  const { cls } = await data.resolve(route.classId);
  if (!cls) return notFound();
  const g = languagesOf(cls).find((x) => x.f === route.lang);
  if (!g) return notFound();
  const books = []; // { book, tag, parts: [{ part, unit, chapters }], sub, stream }
  const other = [];
  for (const { sub, stream } of g.subs) {
    const tag = courseTag(sub);
    for (const u of sub.units || []) {
      const { book, part } = bookOf(u);
      const list = book ? books : other;
      const key = book || u.name;
      let b = list.find((x) => x.book === key && x.sub.id === sub.id);
      if (!b) list.push(b = { book: key, tag, parts: [], sub, stream });
      b.parts.push({ part: book ? part : '', unit: u });
    }
  }
  const live = (sub, stream) => sub.status === 'live' && stream.status === 'live';
  const section = (b) => {
    const coming = [];
    // a book in parts (prose, poetry) names each part above its own chapters
    const lists = b.parts.map(({ part, unit }) => {
      const ready = [];
      for (const c of unit.chapters) (data.chapterReady(c) && live(b.sub, b.stream) ? ready : coming).push({ ch: c, c, unit });
      return ready.length ? `${part && b.parts.length > 1 ? `<h3 class="list__header">${esc(part)}</h3>` : ''}${chapterRows({ cls, stream: b.stream, sub: b.sub }, ready)}` : '';
    }).join('');
    return `<div class="section-head"><h2>${esc(b.book)} <span class="badge">${esc(b.tag)}</span></h2></div>
      ${lists}
      ${coming.length ? `<p class="coming-line t-footnote t-2"><span class="badge badge--soon">Coming</span> ${coming.map(({ c }) => esc(c.title)).join(' &nbsp;·&nbsp; ')}</p>` : ''}`;
  };
  const exams = await data.examsFor(cls.id, g.subs[0].stream.id).catch(() => null);
  const papers = g.subs.map(({ sub, stream }) => {
    const paper = exams?.papers?.find((p) => p.subject === sub.id);
    return String(listItem({ href: live(sub, stream) ? routeFor(cls.id, stream.id, sub.id) : '', title: `${courseTag(sub)} paper`, sub: esc([sub.name, paper && `Paper ${fmt(paper.date)}`, live(sub, stream) ? 'units and marks, exam mode, timeline' : 'Coming soon'].filter(Boolean).join(' · ')), leading: icon('clock'), leadingStyle: `--unit:#${sub.colour || '7A8699'}` }));
  }).join('');
  const back = cls.streams.some((s) => s.id === store.settings.stream) ? `#/${cls.id}/${store.settings.stream}` : `#/${cls.id}`;
  return {
    title: g.name, largeTitle: true, tab: 'subjects', back, wide: true,
    html: html`${largeTitle(g.name, { eyebrow: cls.name })}
      <p class="t-2 t-subhead mb-2">Every ${esc(g.name)} book for ${esc(cls.name)}, by name. The tag says which paper it is for: <span class="badge">Core</span> (every stream) or <span class="badge">Elective</span> (if you took it).</p>
      ${raw(books.map(section).join(''))}
      ${raw(other.map(section).join(''))}
      <div class="section-head mt-6"><h2>Papers and marks</h2></div>
      <div class="list">${raw(papers)}</div>`,
  };
}

/** Tab "Subjects": the student's own class, or the class picker. */
export async function subjectsTab() {
  const s = store.settings;
  if (!s.class) return classes();
  if (s.class === 'ai') return (await import('./road.js')).road(); // AI has a road, not a shelf
  const r = await subjectsOf({ classId: s.class, streamId: s.stream || 'general' });
  r.back = null;
  r.actions = `${classLocked() ? '' : `<a class="icon-btn" href="#/classes" aria-label="Change class">${icon('layers')}</a>`}<button class="icon-btn" type="button" data-search aria-label="Search">${icon('search')}</button>`;
  return r;
}

/** A class or subject the admin has not opened for this member. */
export async function locked(route) {
  const a = access();
  const { cls, subject } = await data.resolve(route.classId, route.streamId || undefined, route.subjectId || undefined).catch(() => ({}));
  const what = subject?.name || (route.subjectId ? 'This subject' : cls?.name || 'This class');
  const text = a.cls && String(route.classId) !== a.cls
    ? `Your admin has set your class to Class ${a.cls}. Ask them if you need another class.`
    : 'Your admin decides which subjects you see. Ask them on WhatsApp if you need this one opened.';
  return { title: 'Not open for you', tab: 'subjects', back: '#/subjects',
    html: html`<div class="empty">${raw(icon('lock'))}<h3 class="t-headline">${what} is not open for you yet</h3><p class="t-subhead mt-2">${text}</p><a class="btn btn--secondary mt-4" href="#/subjects">My subjects</a></div>` };
}

function fmt(iso) { const [y, m, d] = iso.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }); }
function notFound() { return { title: 'Not found', tab: 'subjects', html: html`<div class="empty">${raw(icon('alert'))}<h3 class="t-headline">No such class or stream</h3><a class="btn btn--secondary mt-4" href="#/classes">Choose a class</a></div>` }; }
export { streamName };
