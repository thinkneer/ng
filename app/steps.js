// The steps of a chapter (admin decision, 22 Dec 2026; status/site-trim.md): Read → Cards → Paper → Done.
// Steps hide and show, they never lock: every route still opens, and "Show everything" opens a whole chapter at once.
// No DOM here, so tests/steps.mjs runs it in node. State sits in progress.tracker[<subject>/<chapter>] beside the older
// ticks: L (or a reading position ≥ 95 %) = read; `cards`, `paper`, `done` = the date each was finished; R2 or E = done.
import { store } from './store.js';
import { extractBlocks, refId } from './blocks/parse.js';

export const STEPS = ['read', 'cards', 'paper'];
const WRITTEN = ['vsa2', 'sa3', 'la5', 'case'];
const PAPER_BLOCKS = ['draw', 'figure', 'derive', 'numerical', 'explain'];
const FULL = 5; // the core set is filled up to this many tasks; one written question may join as the sixth
const keyOf = (sub, ch) => `${sub.id}/${ch.id}`;
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

/** Which steps this chapter has, in order (worked out from the built index: no file is loaded). */
export function chapterSteps(sub, ch) {
  const it = ch.items || {};
  const has = {
    read: !!(it.notes || it.mustknow),
    cards: !!it.cards,
    paper: PAPER_BLOCKS.some((k) => ch.blocks?.[k]) || WRITTEN.some((t) => ch.question_types?.[t]),
  };
  return STEPS.filter((s) => has[s]);
}

/** The core paper set, at most 6 tasks, the same on every phone: up to 2 drawings, 1 derivation, up to 2 numericals, then
 *  written questions (short, long, case in turn; at least one when the chapter has any) up to 5, and "explain it" tasks
 *  only when nothing else is left. Always the first ones in file order, because new work is added at the end.
 *  → [{ pid, type: draw | derive | numerical | question | explain, block | question }] ; pid = the "done on paper" tick. */
export function coreSet(ch, src, questions) {
  const blocks = extractBlocks(src).filter((b) => !b.errors.length && b.spec.id);
  const of = (t) => blocks.filter((b) => b.type === t);
  const pads = of('draw');
  const drawn = new Set(pads.map((b) => refId(b.spec.svg)).filter(Boolean));
  const task = (type, pre) => (b) => ({ pid: `${pre}:${b.spec.id}`, type, block: b });
  const out = [
    ...[...pads, ...of('figure').filter((b) => !drawn.has(b.spec.id))].slice(0, 2).map(task('draw', 'draw')),
    ...of('derive').slice(0, 1).map(task('derive', 'derive')),
    ...of('numerical').slice(0, 2).map(task('numerical', 'num')),
  ];
  const qs = written(questions);
  out.push(...qs.slice(0, Math.max(1, FULL - out.length)).map((q) => ({ pid: `q:${q.id}`, type: 'question', question: q })));
  if (out.length < FULL) out.push(...of('explain').slice(0, FULL - out.length).map(task('explain', 'explain')));
  return out;
}

/** Written questions in the order the core set takes them: short, long, case, short, long, case … */
function written(questions) {
  const list = questions || [];
  const of = (t) => list.filter((q) => q.type === t);
  const lanes = [[...of('sa3'), ...of('vsa2')], of('la5'), of('case')];
  const out = [];
  while (lanes.some((l) => l.length)) for (const l of lanes) if (l.length) out.push(l.shift());
  return out;
}

/** Is this task ticked "done on paper"? Numericals ticked on the older page were saved as num:<id>#0, #1 or #2. */
export function ticked(key, pid, p = store.progress()) {
  const t = p.paper?.[key] || {};
  return !!t[pid] || (pid.startsWith('num:') && Object.keys(t).some((k) => t[k] && k.startsWith(`${pid}#`)));
}

/** Where the reader is: { read, cards, paper, done, next, open }. `next` = the next step to do (null when done);
 *  `open` = what the chapter page shows now ({ read, cards, paper, extras }). A step the chapter does not have is false in
 *  both and is skipped. Finishing the last step the chapter has = done. Pass `p` when asking about many chapters. */
export function state(sub, ch, p = store.progress()) {
  const key = keyOf(sub, ch), t = p.tracker?.[key] || {}, steps = chapterSteps(sub, ch);
  const last = steps[steps.length - 1];
  const ok = {
    read: !!t.L || Number(store.get(`reader.pos.${key}`, 0)) >= 0.95,
    cards: !!t.cards,
    paper: !!t.paper,
  };
  const done = !!(t.done || t.R2 || t.E || (last && ok[last]));
  const all = done || showAll(key);
  const out = { done, next: done ? null : steps.find((s) => !ok[s]) || null, open: { extras: all } };
  let reached = true; // every earlier step is finished
  for (const s of STEPS) {
    const has = steps.includes(s);
    out[s] = has && (done || ok[s]);
    out.open[s] = has && (all || reached || ok[s]);
    if (has && !ok[s]) reached = false;
  }
  return out;
}

/** The one mark a chapter list shows: 'done', 'doing' (anything read, ticked or done on paper) or 'new'. */
export function glance(sub, ch, p = store.progress()) {
  const key = keyOf(sub, ch), st = state(sub, ch, p);
  if (st.done) return 'done';
  const { updated, ...ticks } = p.tracker?.[key] || {};
  const begun = st.read || Object.values(ticks).some(Boolean) || Object.values(p.paper?.[key] || {}).some(Boolean) || Number(store.get(`reader.pos.${key}`, 0)) > 0.02;
  return begun ? 'doing' : 'new';
}

/** Finish a step ('read' | 'cards' | 'paper'), or the whole chapter ('done'). A first date is kept, and once a chapter is
 *  done it stays done, even when work is added to it later. Returns the new state. */
export function mark(sub, ch, step) {
  if (![...STEPS, 'done'].includes(step)) throw new Error(`no such step: ${step}`);
  const key = keyOf(sub, ch), t = store.tracker(key), patch = {};
  if (step === 'read') { if (!t.L) patch.L = true; } else if (!t[step]) patch[step] = today();
  if (Object.keys(patch).length) store.setTracker(key, patch);
  if (state(sub, ch).done && !store.tracker(key).done) store.setTracker(key, { done: today() });
  return state(sub, ch);
}

/** Show everything: true when this chapter (or every chapter) is set to show all its parts at once on this phone. */
const showKey = () => `showall.${store.nickname}`;
export function showAll(key) { const s = store.get(showKey(), null) || {}; return !!(s.always || (key && s.chapters?.[key])); }
/** Set it for one chapter, or for every chapter with key = null. */
export function setShowAll(key, on = true) {
  const s = store.get(showKey(), null) || {};
  if (key == null) { store.set(showKey(), { ...s, always: !!on }); return; }
  const chapters = { ...(s.chapters || {}) };
  if (on) chapters[key] = 1; else delete chapters[key];
  store.set(showKey(), { ...s, chapters });
}
