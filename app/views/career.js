// Career (#/career): the books after Class 12, in three small groups, each with one honest line on where it leads (admin
// decision, 22 Dec 2026: three doors, School · Library · Career). A member whose own class is one of these finds "Your class"
// and its tools at the top. HVAC and Management are the admin's only: HVAC is dropped by data.index(), Management below, so no list here can hint at them.
import { html, raw, icon, largeTitle, esc } from '../ui.js';
import { data, className, CAREER, isCareer } from '../data.js';
import { store } from '../store.js';
import { classVisible } from '../access.js';
import { classTools } from './school.js';

const LEADS = {
  ai: 'For work in machine learning, data and research',
  economics: 'For banking, policy and business',
  management: 'For running a team, a product or a firm',
  hvac: 'For work in cooling, buildings and energy',
  feynman: 'For physics, engineering and teaching',
  ielts: 'For a place at a university that teaches in English',
};
const LOOK = { ai: ['sparkle', '1B7A43'], economics: ['progress', '2E6B4F'], management: ['layers', '7A3E57'], hvac: ['settings', '0E7C86'], feynman: ['book', 'A24B2A'], ielts: ['note', '6B4A8C'] };

export async function career() {
  const s = store.settings, idx = await data.index();
  // AI has a road instead of subjects: its row below says "Your class"
  const mine = isCareer(s.class) && s.class !== 'ai' ? await classTools(s) : null;
  const byId = new Map(idx.classes.map((c) => [c.id, c]));
  if (classVisible('management')) byId.set('management', { id: 'management', name: className('management'), streams: [] }); // two drawn maps, no subjects (app/maps.js)
  const groups = CAREER.map((g) => ({ ...g, list: g.classes.map((id) => byId.get(id)).filter(Boolean) })).filter((g) => g.list.length);
  const row = (c) => {
    const books = c.streams.flatMap((st) => st.subjects).filter((x) => x.status === 'live');
    return `<a class="card career-row pressable" href="#/${esc(c.id)}" style="--unit:#${LOOK[c.id]?.[1] || '1F5FAD'}"><span class="list__leading">${icon(LOOK[c.id]?.[0] || 'book')}</span><span class="grow"><span class="t-headline">${esc(c.name)}</span>${c.id === s.class ? ' <span class="badge badge--new">Your class</span>' : ''}
      <span class="career-row__s">${esc(LEADS[c.id] || '')}</span><span class="career-row__b">${c.id === 'ai' ? 'One long road, milestone after milestone' : c.id === 'economics' ? 'One map: homes, markets, shares, banks and the whole country' : c.id === 'management' ? 'The value chain, and seventeen books at work' : books.length === 1 ? esc(books[0].name) : `${books.length} books`}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  };
  return {
    title: 'Career', largeTitle: true, tab: 'career', back: '#/home',
    html: html`${largeTitle('Career', { eyebrow: mine ? className(s.class) : 'After school' })}
      ${mine ? raw(mine.html) : raw('<p class="t-2 mb-4">Books for what comes after school. Read in depth, then solve real problems on paper.</p>')}
      ${groups.map((g) => raw(`<div class="section-head"><h2>${esc(g.title)}</h2></div><div class="career-list">${g.list.map(row).join('')}</div>`))}`,
    mount(el) { mine?.mount(el); },
  };
}
