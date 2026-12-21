// Home (#/ and #/home): everything ng has, for every member. The member's own class stays saved; opening another
// class from here only browses it (its page offers "Make this my class").
import { html, raw, icon, largeTitle, esc, listItem, cover } from '../ui.js';
import { data, routeFor, className } from '../data.js';
import { store } from '../store.js';
import { classAllowed } from '../access.js';
import { summary as recallSummary } from '../recall.js';
import { mindTools, toolOfTheDay } from './mind.js';

const AFTER_LINE = { hvac: 'Refrigeration and air conditioning', feynman: 'Physics, lecture by lecture', ielts: 'English test for study abroad', languages: 'Grammar, style and poetry craft', ai: 'From the mathematics of learning to the frontier', economics: 'Scarcity, markets, money and growth from first principles' };
const soft = 'background:var(--accent-soft);color:var(--accent-text)';

function classTile(c, mine) {
  const open = classAllowed(c.id);
  const school = /^\d+$/.test(c.id);
  const badges = [
    mine ? '<span class="badge badge--new">Your class</span>' : '',
    !open ? `<span class="badge">${icon('lock', { size: 12 })} Not open</span>` : c.status === 'live' ? '<span class="badge badge--live">Live</span>' : '<span class="badge badge--soon">Coming soon</span>',
    school && c.board_year ? '<span class="badge">Board year</span>' : '',
  ].filter(Boolean).join(' ');
  return `<a class="option pressable" href="#/${esc(c.id)}" ${mine ? 'aria-pressed="true"' : ''}>
    <span class="num">${school ? esc(c.id) : esc(c.name)}</span>
    <span><span class="t-subhead" style="font-weight:600">${school ? esc(c.name) : esc(AFTER_LINE[c.id] || 'Book after Class 12')}</span><br>${badges}</span></a>`;
}

export async function home() {
  const s = store.settings;
  const [idx, tools] = await Promise.all([data.index(), mindTools().catch(() => [])]);
  const tool = toolOfTheDay(tools);
  const school = idx.classes.filter((c) => /^\d+$/.test(c.id));
  const after = idx.classes.filter((c) => !/^\d+$/.test(c.id) && c.id !== 'languages');
  const lang = idx.classes.find((c) => c.id === 'languages' && c.status === 'live');
  const last = store.get('reader.last', null);
  const rs = recallSummary();
  const mineName = s.class ? `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + s.stream[0].toUpperCase() + s.stream.slice(1) : ''}` : '';
  const subjects = s.class ? (await data.liveSubjects(s.class, s.stream)).filter((x) => store.isMine(x.id)) : [];

  return {
    title: 'Home', largeTitle: true, tab: 'home', wide: true, noTopbar: true,
    html: html`${largeTitle('Home', { eyebrow: 'Everything to read, for every class' })}
      <button class="home-search pressable" type="button" data-search data-search-all>${raw(icon('search'))}<span>Search chapters, books and words</span><span class="kbd hide-phone">/</span></button>

      <div class="section-head"><h2>Your class</h2>${s.class ? raw('<a href="#/today">Today</a>') : ''}</div>
      ${s.class ? raw(`<a class="card continue pressable" href="#/today">
          <span class="list__leading" style="--unit:var(--accent)">${icon('today')}</span>
          <span class="continue__main"><span class="continue__title">${esc(mineName)}</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">${subjects.map((x) => esc(x.short || x.name)).join(' · ') || 'Your subjects'}${rs.due ? ` · ${rs.due} recall lines due` : ''}</span></span>
          ${icon('chevronRight', { class: 'chev', size: 20 })}</a>`)
        : raw(`<a class="card continue pressable" href="#/classes"><span class="list__leading" style="--unit:var(--accent)">${icon('layers')}</span><span class="continue__main"><span class="continue__title">Choose your class</span><span class="continue__sec" style="color:var(--text-2);font-weight:500">It sets Today, your subjects and your plan. You can still read every class.</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`)}
      ${last ? raw(`<a class="card continue pressable mt-3" href="${routeFor(last.cls, last.stream, last.sub, last.ch, 'read')}" style="--unit:#${esc(last.colour)}">
        ${String(cover({ colour: last.colour, name: last.subject }, { small: true }))}
        <span class="continue__main"><span class="continue__sec">Continue reading</span><span class="continue__title truncate" style="display:block">Ch ${esc(String(last.number))} · ${esc(last.title)}</span><span class="continue__sec">${esc(last.subject)} · ${Math.round((last.f || 0) * 100)}% read</span></span>
        ${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}

      <div class="section-head"><h2>Classes</h2></div>
      <div class="option-grid">${raw(school.map((c) => classTile(c, c.id === s.class)).join(''))}</div>

      <div class="section-head"><h2>After Class 12</h2></div>
      <div class="option-grid">${raw(after.map((c) => classTile(c, c.id === s.class)).join(''))}</div>

      <div class="section-head"><h2>Read for its own sake</h2></div>
      <a class="lb-tile pressable" href="#/library" style="margin-top:0"><span class="lb-tile__books" aria-hidden="true"><span style="--c:#8A3B6B"></span><span style="--c:#2E6B4F"></span><span style="--c:#B5651D"></span><span style="--c:#2C5F8A"></span><span style="--c:#C0392B"></span></span><span><span class="lb-tile__t">Library</span><br><span class="lb-tile__s">English and हिन्दी books, poets and writers, Class 9 to beyond school</span></span></a>
      <div class="list mt-4">
        ${lang ? listItem({ href: '#/languages', title: 'Language Foundations', sub: 'हिन्दी: वर्णमाला से रस तक, with a roadmap of where you have reached', leading: icon('layers'), leadingStyle: soft }) : ''}
        ${listItem({ href: '#/dictionary', title: 'Dictionary', sub: 'Every word you can tap in the notes, for all classes', leading: icon('book'), leadingStyle: soft })}
        ${listItem({ href: tool ? `#/mind/${tool.id}` : '#/mind', title: 'How to study', sub: tool ? `Today: ${tool.title} · ${tools.length} ideas, each with a task on paper` : 'Ideas that change how you study, each with a task on paper', leading: icon('mind'), leadingStyle: soft })}
        ${store.get('session', null)?.role === 'admin' ? listItem({ href: '#/write', title: 'Writing', sub: 'Your own book: roadmap, chapters, ideas. Only you can see this', leading: icon('note'), leadingStyle: soft }) : ''}
        ${listItem({ href: '#/books', title: 'My books', sub: 'Read your own NCERT chapter PDF beside our notes', leading: icon('layers'), leadingStyle: soft })}
      </div>
      <p class="t-footnote t-3 mt-6">Opening another class here only lets you look around. Your class changes only when you tap “Make this my class” on its page.</p>`,
  };
}
