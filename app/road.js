// The AI road (admin decision, 22 Dec 2026): AI is not a shelf of books but one long road, milestone after milestone.
// A milestone is one idea in five steps: watch, read, on paper, build, gate. The next milestone is not shown at all until
// the one before it is passed AND the reader has asked for it (Niyaz: "second mile not visible until first mile is done and
// next is requested"). Milestones live in content/class-ai/road/ (road.json + <mile>/mile.md). No DOM here: tests/road.mjs.
// State: progress.road = { "<mile>": { watch: date, …, gate: date, ticks: [0, 2] }, asked: ["mile-2"] }.
import { store } from './store.js';

export const ROAD = 'content/class-ai/road';
/** The five steps, in order; `head` = the ## heading in mile.md. */
export const STEPS = [
  { id: 'watch', name: 'Watch', head: 'Watch', sub: 'One short video', to: 'I have watched it' },
  { id: 'read', name: 'Read', head: 'Read', sub: 'A page or two', to: 'I have read it' },
  { id: 'paper', name: 'On paper', head: 'On paper', sub: 'Work it out by hand', to: 'It is on paper' },
  { id: 'build', name: 'Build', head: 'Build', sub: 'On your own laptop', to: 'It works on my laptop' },
  { id: 'gate', name: 'Gate', head: 'Gate', sub: 'Do it again without the page', to: 'Pass this milestone' },
];
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

let roadP = null;
/** road.json, or a rejected promise when it cannot be read (tried again next time). */
export function loadRoad() {
  roadP ||= fetch(`${ROAD}/road.json`, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`${r.status} ${ROAD}/road.json`); return r.json(); });
  roadP.catch(() => { roadP = null; });
  return roadP;
}

const all = (p = store.progress()) => p.road || {};
/** Where the reader is in one milestone: { done: { watch: true … }, next: '<step>' | null, passed, ticks }. */
export function mileState(id, p) {
  const m = all(p)[id] || {};
  const next = STEPS.find((s) => !m[s.id])?.id || null;
  return { done: Object.fromEntries(STEPS.map((s) => [s.id, !!m[s.id]])), next, passed: !!m.gate, ticks: m.ticks || [] };
}
/** The milestones on the road for this reader: the first, then each one asked for after passing the one before it. */
export function onRoad(road, p) {
  const asked = all(p).asked || [], out = [];
  for (const m of road.miles) {
    const before = out[out.length - 1];
    if (before && !(mileState(before.id, p).passed && asked.includes(m.id))) break;
    out.push(m);
  }
  return out;
}
/** What follows the last milestone on the road: null while it is not passed, else { number, id, mile } (mile = null: not built). */
export function ahead(road, p) {
  const seen = onRoad(road, p), last = seen[seen.length - 1];
  if (!last || !mileState(last.id, p).passed) return null;
  const number = last.number + 1;
  return { number, id: `mile-${number}`, mile: road.miles[seen.length] || null };
}
const save = (id, f) => store.saveProgress((p) => { const r = { ...(p.road || {}) }; r[id] = f(r[id]); p.road = r; return p; });
/** Finish a step; a first date is kept. */
export function finish(id, step) { save(id, (m = {}) => (m[step] ? m : { ...m, [step]: today() })); }
export function setTicks(id, ticks) { save(id, (m = {}) => ({ ...m, ticks })); }
/** Ask for the next milestone: it joins the road now, or as soon as it is built. */
export function ask(id) { save('asked', (l = []) => (l.includes(id) ? l : [...l, id])); }

export const mileHref = (id, step) => `#/ai/${id}${step ? `/${step}` : ''}`;
/** Home's next task for a reader whose class is AI: the next step of the milestone they are on. */
export function roadTask(road) {
  const seen = onRoad(road), m = seen[seen.length - 1], st = mileState(m.id), s = STEPS.find((x) => x.id === st.next);
  if (!s) return { kicker: `Milestone ${m.number} passed`, title: 'Look back down the road', sub: m.can, href: '#/ai', road: true };
  return { kicker: `The AI road · milestone ${m.number}`, title: m.title, sub: `Next: ${s.name}. ${s.sub}.`, href: mileHref(m.id, s.id), road: true };
}
/** mile.md → { watch: '…markdown…', … } */
export function mileParts(src) {
  const out = {};
  let cur = null, fence = false;
  for (const line of String(src).split('\n')) {
    if (/^```/.test(line)) fence = !fence;
    const h = !fence && line.match(/^## (.+?)\s*$/), s = h && STEPS.find((x) => x.head === h[1]);
    if (s) { cur = s.id; out[cur] = ''; } else if (cur) out[cur] += `${line}\n`;
  }
  return out;
}
