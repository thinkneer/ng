// The goal grid (#/goal, a door on Home; Niyaz, 25 Dec 2026): one goal, eight things it depends on, eight small steps for
// each, on a 9 × 9 grid. A member's own words: saved on the device with their progress (so export carries them), never in
// the summary teachers see (app/sync.js), never sent anywhere.
import { store } from './store.js';

export const MAX = 40; // characters in one cell: a few words, never an essay on a phone
/** Colours of the eight blocks, in the order of the cells around the goal (white text reads on each). */
export const COLOURS = ['4B4FA8', '1F5FAD', '2B6F8F', '0B7468', '2E7D3A', '7F6400', 'B4501A', 'B0204F'];

const strings = (list) => Array.from({ length: 8 }, (_, i) => (typeof list?.[i] === 'string' ? list[i].slice(0, MAX) : ''));
export function tidy(g) { return { goal: typeof g?.goal === 'string' ? g.goal.slice(0, MAX) : '', areas: strings(g?.areas), steps: Array.from({ length: 8 }, (_, i) => strings(g?.steps?.[i])) }; }
export const goalGrid = () => tidy(store.progress().goal_grid);
export function saveGrid(g) { store.saveProgress((p) => ({ ...p, goal_grid: tidy(g) })); }
export const isEmpty = (g) => !g.goal.trim() && !g.areas.some((x) => x.trim()) && !g.steps.flat().some((x) => x.trim());

/** Position 0–8 inside a 3 × 3 block ↔ index 0–7 around its centre (null = the centre itself). */
export const ringOf = (pos) => (pos === 4 ? null : pos < 4 ? pos : pos - 1);
export const posOf = (ring) => (ring < 4 ? ring : ring + 1);

/** What a cell is: { kind: 'goal' } · { kind: 'area', area } · { kind: 'step', area, step }. block, pos: 0–8, row by row. */
export function cellAt(block, pos) {
  const b = ringOf(block), c = ringOf(pos);
  if (b == null) return c == null ? { kind: 'goal' } : { kind: 'area', area: c };
  return c == null ? { kind: 'area', area: b } : { kind: 'step', area: b, step: c };
}
export const textOf = (g, c) => (c.kind === 'goal' ? g.goal : c.kind === 'area' ? g.areas[c.area] : g.steps[c.area][c.step]);
export function setText(g, c, text) {
  if (c.kind === 'goal') g.goal = text; else if (c.kind === 'area') g.areas[c.area] = text; else g.steps[c.area][c.step] = text;
}

/** The whole grid as a small picture for Home: a written cell is lit, an empty one faint, the goal gold; a step turns gold as it
 *  is kept up (`depthOf('<area>-<step>')` → 0–3, app/goal-week.js). */
export function miniGrid(g, depthOf = () => 0) {
  let out = '';
  for (let b = 0; b < 9; b++) for (let p = 0; p < 9; p++) {
    const c = cellAt(b, p), x = (b % 3) * 31 + (p % 3) * 10, y = Math.floor(b / 3) * 31 + Math.floor(p / 3) * 10;
    out += `<rect x="${x}" y="${y}" width="8.6" height="8.6" rx="1.6"${c.kind === 'goal' ? ' class="g"' : textOf(g, c).trim() ? ` class="${c.kind === 'area' ? 'a' : `s d${depthOf(`${c.area}-${c.step}`)}`}"` : ''}/>`;
  }
  return `<svg viewBox="0 0 90.6 90.6" aria-hidden="true" focusable="false">${out}</svg>`;
}

/** A filled grid to look at before writing one's own (our own words). */
export const EXAMPLE = tidy({
  goal: 'My best year yet',
  areas: ['Sleep', 'Paper practice', 'Weak subjects', 'Body', 'Phone', 'Reading', 'People', 'Calm mind'],
  steps: [
    ['Bed by 10:30', 'Same wake-up', 'Phone outside', 'Dark room', 'No late tea', 'Bag packed early', 'Read, then sleep', 'Nap 20 min only'],
    ['One page a day', 'Draw from memory', 'Timed answer', 'Mistakes notebook', 'Redo wrong sums', 'Full paper Sunday', 'Neat steps', 'Box the answer'],
    ['Start with these', 'Ask one doubt', 'Basics first', '5 sums daily', 'Teach a friend', 'Old test again', 'Formula sheet', 'One topic a week'],
    ['Walk after school', 'Play on Sunday', 'Water bottle', 'Eat breakfast', 'Fruit daily', 'Sit straight', 'Stretch', 'Less packet food'],
    ['Alerts off', 'Study in another room', 'No phone at meals', '30 min limit', 'Delete one app', 'Not in bed', 'Reply once a day', 'One free evening'],
    ['10 pages a day', 'One poem a week', 'New word daily', 'Hindi and English', 'Carry a book', 'Library card', 'Note good lines', 'Finish one book'],
    ['Dinner together', 'Help at home', 'Call Grandma', 'Thank a teacher', 'Study partner', 'Listen first', 'Say sorry early', 'Make a new friend'],
    ['5 slow breaths', 'Write worries down', 'One thing at a time', 'Sit outside', 'Music, no screen', 'Plan tomorrow', 'Half day off', 'Ask for help'],
  ],
});
