// Management (#/management, admin only: app/access.js): two drawn maps behind two doors, each shown by the top of its own
// drawing (app/maps.js, drawn by building.js). Porter's value chain, and one working day in seventeen business books.
import { html, raw, esc, largeTitle, ensureCss } from '../ui.js';
import { MAPS } from '../maps.js';
import { store } from '../store.js';

const DOORS = [
  { map: MAPS.lessons, crop: '0 0 360 252', line: 'Seventeen business books, each at the hour you would need it: roof, factory, quotation, tea.', done: 'used at work' },
  { map: MAPS.management, crop: '0 0 360 270', line: 'Porter’s one idea, to mastery: where a firm’s money goes and where its margin comes from.', done: 'worked out on paper' },
];

export async function management() {
  const [{ cleanSvg }] = await Promise.all([import('../markdown.js'), ensureCss('styles/building.css')]);
  const cards = await Promise.all(DOORS.map(async ({ map: m, crop, line, done }) => {
    const svg = await fetch(`${m.dir}${m.root}.svg`, { cache: 'no-cache' }).then((r) => (r.ok ? r.text() : '')).catch(() => '');
    const pic = svg && await cleanSvg(svg.replace('<svg ', '<svg class="hb-svg" ').replace(/viewBox="[^"]*"/, `viewBox="${crop}"`).replace(/ data-part="[^"]*"/g, '').replace(/role="img" aria-label="[^"]*"/, 'aria-hidden="true"'));
    const n = Object.keys(store.progress()[m.progress] || {}).length;
    return `<a class="card mg__door pressable" href="${m.base}" style="--unit:#${m.colour}">${pic}<span class="t-headline">${esc(m.title)}</span>
      <span class="career-row__s">${esc(line)}</span>${n ? `<span class="career-row__b">${n} ${done}</span>` : ''}</a>`;
  }));
  return {
    title: 'Management', largeTitle: true, tab: 'career', back: '#/career', backLabel: 'Career',
    html: html`<div class="hb">${largeTitle('Management', { eyebrow: 'Only you can see this' })}${raw(cards.join(''))}</div>`,
  };
}
