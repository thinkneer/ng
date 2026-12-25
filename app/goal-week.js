// Following the goal grid (Niyaz, 25 Dec 2026: "how it helps me follow it? … shows score at top"): up to five steps for this
// week, one point for each day a step is done, up to the days planned. No streaks and nothing is ever taken away: a day or a
// week without points simply has none. No DOM here, so tests/goal.mjs runs it in node.
//   progress.goal_plan = { weeks: { <Monday>: { '<area>-<step>': { days: 1–7, auto?: 'study' | 'pile' | 'paper' } } }, looked: <Monday> }
//   progress.goal_log  = { <day>: ['<area>-<step>', …] }
import { store } from './store.js';
import { tidy } from './goal.js';

export const MOST = 5; // steps in one week
export const STUDY = 20, LINES = 5; // minutes of study, lines recalled: what ng counts as a day's work
/** What ng can count by itself, from what the app already saves on this device. */
export const AUTO = { study: `${STUDY} minutes of study in ng`, pile: `${LINES} lines of Today’s pile`, paper: 'a paper task ticked in a chapter' };

export const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const shift = (day, n) => { const [y, m, d] = day.split('-').map(Number); return iso(new Date(y, m - 1, d + n)); };
export function monday(now = new Date()) { return shift(iso(now), -((now.getDay() + 6) % 7)); }
export const daysOf = (start) => Array.from({ length: 7 }, (_, i) => shift(start, i));
export const idOf = (area, step) => `${area}-${step}`;
const split = (id) => id.split('-').map(Number);
export const wordOf = (g, id) => { const [a, s] = split(id); return (g.steps[a]?.[s] || '').trim(); };
export const areaOf = (id) => split(id)[0];

const save = (patch) => store.saveProgress((p) => ({ ...p, ...patch(p) }));
export const planOf = (start, p = store.progress()) => p.goal_plan?.weeks?.[start] || {};
const did = (p, day, id) => (p.goal_log?.[day] || []).includes(id);

/** Did ng itself see this kind of work on that day? */
function seen(p, kind, day) {
  if (kind === 'study') return new Set(Object.values(p.activity?.[day] || {}).flat()).size >= STUDY;
  if (kind === 'pile') return p.pile?.date === day && p.pile.n >= LINES;
  if (kind === 'paper') return Object.values(p.paper || {}).some((m) => Object.values(m).some((d) => typeof d === 'string' && d.slice(0, 10) === day));
  return false;
}

/** Bring the record up to date: a new week starts with the steps of the last one, and ng adds the days it can count itself. */
export function catchUp(now = new Date()) {
  const p = store.progress(), g = tidy(p.goal_grid), start = monday(now), today = iso(now);
  const weeks = { ...(p.goal_plan?.weeks || {}) }, log = { ...(p.goal_log || {}) };
  let changed = false;
  if (!weeks[start]) {
    const last = Object.keys(weeks).filter((w) => w < start).sort().pop();
    const kept = Object.entries(last ? weeks[last] : {}).filter(([id]) => wordOf(g, id));
    if (kept.length) { weeks[start] = Object.fromEntries(kept); changed = true; }
  }
  for (const [id, x] of Object.entries(weeks[start] || {})) if (x.auto) for (const day of daysOf(start)) {
    if (day <= today && !(log[day] || []).includes(id) && seen(p, x.auto, day)) { log[day] = [...(log[day] || []), id]; changed = true; }
  }
  if (changed) save((q) => ({ goal_plan: { ...q.goal_plan, weeks }, goal_log: log }));
}

/** One week's score: { got, of, by: { id: days done } }. Days beyond the plan are kept in the record but add no points. */
export function score(start, p = store.progress()) {
  const plan = planOf(start, p), days = daysOf(start), by = {};
  let got = 0, of = 0;
  for (const [id, x] of Object.entries(plan)) { by[id] = days.filter((d) => did(p, d, id)).length; got += Math.min(by[id], x.days); of += x.days; }
  return { got, of, by };
}
export const done = (id, day, p = store.progress()) => did(p, day, id);

/** Days each step was done in the last four weeks: { id: days }. */
export function lately(p = store.progress(), now = new Date()) {
  const from = shift(iso(now), -27), out = {};
  for (const [day, ids] of Object.entries(p.goal_log || {})) if (day >= from) for (const id of ids) out[id] = (out[id] || 0) + 1;
  return out;
}
/** How deep a square is coloured: 0 none, 1 begun, 2 often (4 days), 3 kept up (10 days or more in four weeks). */
export const depth = (n = 0) => (n >= 10 ? 3 : n >= 4 ? 2 : n >= 1 ? 1 : 0);
/** The eight parts, last four weeks: [days done]. */
export function byArea(p, now) { const sum = Array(8).fill(0); for (const [id, n] of Object.entries(lately(p, now))) sum[areaOf(id)] += n; return sum; }

export function toggle(id, day) {
  save((p) => {
    const list = p.goal_log?.[day] || [], next = list.includes(id) ? list.filter((x) => x !== id) : [...list, id];
    const log = { ...p.goal_log, [day]: next };
    if (!next.length) delete log[day];
    return { goal_log: log };
  });
}
/** Put a step in this week's plan, change it, or take it out (x = null). False when the week is full. */
export function setStep(id, x, now = new Date()) {
  const start = monday(now), plan = { ...planOf(start) };
  if (x == null) delete plan[id];
  else { if (!plan[id] && Object.keys(plan).length >= MOST) return false; plan[id] = { days: 3, ...plan[id], ...x }; if (!plan[id].auto) delete plan[id].auto; }
  save((p) => ({ goal_plan: { looked: start, ...p.goal_plan, weeks: { ...p.goal_plan?.weeks, [start]: plan } } }));
  return true;
}
/** A square was emptied: its days belonged to the old words, so they go with them. */
export function forget(id) {
  save((p) => ({
    goal_log: Object.fromEntries(Object.entries(p.goal_log || {}).map(([d, l]) => [d, l.filter((x) => x !== id)]).filter(([, l]) => l.length)),
    ...(p.goal_plan ? { goal_plan: { ...p.goal_plan, weeks: Object.fromEntries(Object.entries(p.goal_plan.weeks || {}).map(([w, plan]) => [w, Object.fromEntries(Object.entries(plan).filter(([k]) => k !== id))])) } } : {}),
  }));
}

/** At the first opening of a new week: { start, got, of, best, quiet } of the last planned one, or null. best / quiet = area numbers. */
export function lookBack(now = new Date(), p = store.progress()) {
  const start = monday(now), plan = p.goal_plan;
  if (!plan || plan.looked === start) return null;
  const last = Object.keys(plan.weeks || {}).filter((w) => w < start && Object.keys(plan.weeks[w]).length).sort().pop();
  if (!last) return null;
  const g = tidy(p.goal_grid), { got, of, by } = score(last, p), sum = Array(8).fill(0);
  for (const [id, n] of Object.entries(by)) sum[areaOf(id)] += n;
  const top = Math.max(...sum);
  return { start: last, got, of, best: top ? sum.indexOf(top) : null, quiet: sum.map((n, i) => i).filter((i) => !sum[i] && g.steps[i].some((x) => x.trim())) };
}
export const looked = (now = new Date()) => save((p) => ({ goal_plan: { ...p.goal_plan, looked: monday(now) } }));
/** Every planned week, newest first: [{ start, got, of }]. */
export const weeks = (p = store.progress()) => Object.keys(p.goal_plan?.weeks || {}).sort().reverse().map((start) => ({ start, ...score(start, p) })).filter((w) => w.of);
