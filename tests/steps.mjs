#!/usr/bin/env node
// Unit tests of app/steps.js (Read → Cards → Paper → Done), then the same rules over every chapter of the built index.
// Usage: node scripts/build-index.mjs && node tests/steps.mjs
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const mem = new Map();
globalThis.localStorage = { getItem: (k) => (mem.has(k) ? mem.get(k) : null), setItem: (k, v) => mem.set(k, String(v)), removeItem: (k) => mem.delete(k) };
const { store } = await import('../app/store.js');
const { chapterSteps, coreSet, glance, state, mark, showAll, setShowAll, ticked } = await import('../app/steps.js');

let n = 0;
const test = (name, fn) => { mem.clear(); try { fn(); n++; } catch (e) { console.error(`FAIL ${name}\n${e.message}`); process.exitCode = 1; } };
const sub = { id: 'physics' };
const full = { id: 'ch-01', items: { notes: true, mustknow: true, cards: true, questions: true }, blocks: { figure: 2, numerical: 1 }, question_types: { mcq: 4, sa3: 2 } };
const K = 'physics/ch-01';
const track = (patch) => store.setTracker(K, patch);
const flags = (s) => [s.read, s.cards, s.paper, s.done, s.next];

const { dayDone, nextChapter, taskPage } = await import('../app/timetable.js');
const { CAREER, AFTER_12, doorOf, toolsOf } = await import('../app/data.js');
const { classVisible } = await import('../app/access.js');
test('done for today only when every session was kept, not when its time has passed', () => {
  const at = new Date(2026, 11, 22, 13, 8), plan = [{ id: 'a', start: '09:00', mins: 45 }, { id: 'b', start: '10:00', mins: 45 }];
  const day = (log) => dayDone(plan, at, { tt_log: { '2026-12-22': log } }, at);
  assert.equal(day({}), false); assert.equal(day({ a: 'done' }), false); assert.equal(day({ a: 'done', b: 'missed' }), false);
  assert.equal(day({ a: 'done', b: 'done' }), true); assert.equal(dayDone([], at, {}, at), false);
});
test('every class sits behind one door', () => {
  // Management sits in Career as one drawn topic (app/maps.js), not a class a member can be in
  assert.deepEqual([...CAREER.flatMap((g) => g.classes), 'languages'].sort(), [...AFTER_12, 'management'].sort());
  assert.equal(AFTER_12.includes('management'), false);
  assert.deepEqual(['9', '12', 'ai', 'hvac', 'languages'].map(doorOf), ['school', 'school', 'career', 'career', 'library']);
  assert.deepEqual(['9', 'hvac', 'languages'].map(toolsOf), ['school', 'career', 'school']);
});
test('Management and HVAC are the admin’s alone', () => {
  for (const [session, sees] of [[{ db: true, role: 'student' }, false], [{ db: true, role: 'teacher' }, false], [{ db: true, role: 'admin' }, true]]) {
    store.set('session', session);
    assert.deepEqual(['management', 'hvac', 'economics'].map(classVisible), [sees, sees, true]);
  }
  store.set('session', null);
});
test('a new chapter opens with Read only', () => {
  const s = state(sub, full);
  assert.deepEqual(flags(s), [false, false, false, false, 'read']);
  assert.deepEqual(s.open, { extras: false, read: true, cards: false, paper: false });
});
test('each finished step opens the next, and the last one makes it Done', () => {
  let s = mark(sub, full, 'read');
  assert.equal(s.next, 'cards'); assert.equal(s.open.cards, true); assert.equal(s.open.paper, false);
  assert.equal(store.tracker(K).L, true); // the older screens read the L tick
  s = mark(sub, full, 'cards');
  assert.equal(s.next, 'paper'); assert.equal(s.open.paper, true); assert.equal(s.open.extras, false); assert.equal(store.tracker(K).done, undefined);
  s = mark(sub, full, 'paper');
  assert.deepEqual(flags(s), [true, true, true, true, null]); assert.equal(s.open.extras, true);
  assert.match(store.tracker(K).done, /^\d{4}-\d\d-\d\d$/);
});
test('old progress counts: L, reading position, R2, E', () => {
  track({ L: true }); assert.equal(state(sub, full).next, 'cards');
  mem.clear(); store.set(`reader.pos.${K}`, 0.94); assert.equal(state(sub, full).read, false);
  store.set(`reader.pos.${K}`, 0.95); assert.equal(state(sub, full).read, true);
  for (const old of ['R2', 'E']) { mem.clear(); track({ [old]: true }); assert.deepEqual(flags(state(sub, full)), [true, true, true, true, null]); }
  for (const old of ['R1', 'PYQ']) { mem.clear(); track({ [old]: true }); assert.equal(state(sub, full).done, false); }
});
test('marking keeps other ticks and the first date', () => {
  track({ R1: true, confidence: 3, cards: '2026-01-02' });
  mark(sub, full, 'cards');
  const t = store.tracker(K);
  assert.equal(t.cards, '2026-01-02'); assert.equal(t.R1, true); assert.equal(t.confidence, 3);
  assert.throws(() => mark(sub, full, 'reed'));
});
test('a chapter without some steps skips them', () => {
  const noCards = { ...full, items: { notes: true } };
  assert.deepEqual(chapterSteps(sub, noCards), ['read', 'paper']);
  const s = mark(sub, noCards, 'read'); assert.equal(s.next, 'paper'); assert.equal(s.open.paper, true); assert.equal(s.open.cards, false);
  const verbatim = { id: 'ch-01', items: { notes: true, cards: true } };
  mem.clear();
  assert.deepEqual(chapterSteps({ id: 'physics', verbatim: true }, verbatim), ['read', 'cards']);
  mark(sub, verbatim, 'read'); assert.equal(mark(sub, verbatim, 'cards').done, true);
  mem.clear(); assert.equal(mark(sub, { id: 'ch-01', items: { notes: true } }, 'read').done, true);
});
test('one mark a chapter: new, in progress, done', () => {
  assert.equal(glance(sub, full), 'new');
  store.set(`reader.pos.${K}`, 0.01); assert.equal(glance(sub, full), 'new'); // only opened
  store.set(`reader.pos.${K}`, 0.3); assert.equal(glance(sub, full), 'doing');
  mem.clear(); track({ L: true }); assert.equal(glance(sub, full), 'doing');
  mem.clear(); track({ L: false }); assert.equal(glance(sub, full), 'new'); // ticked and unticked
  mem.clear(); store.saveProgress((p) => ({ ...p, paper: { [K]: { 'draw:a': '2026-12-01' } } })); assert.equal(glance(sub, full), 'doing');
  mem.clear(); track({ R2: true }); assert.equal(glance(sub, full), 'done');
});
test('the timetable takes the first chapter not done, in book order, at its next step', () => {
  const ch = (n) => ({ ...full, id: `ch-0${n}`, number: n });
  const book = { id: 'physics', units: [{ id: 'a', chapters: [ch(1), ch(3)] }, { id: 'b', chapters: [ch(2), { id: 'ch-04', number: 4 }] }] };
  const next = () => { const x = nextChapter(book); return [x.ch.id, x.step, taskPage(x.step)]; };
  assert.deepEqual(next(), ['ch-01', 'learn', 'read']);
  mark(book, ch(1), 'read'); assert.deepEqual(next(), ['ch-01', 'cards', 'cards']);
  mark(book, ch(1), 'cards'); assert.deepEqual(next(), ['ch-01', 'write', 'paper']);
  mark(book, ch(1), 'paper'); assert.deepEqual(next(), ['ch-02', 'learn', 'read']);
  mark(book, ch(2), 'done'); mark(book, ch(3), 'done'); assert.deepEqual(next(), ['ch-01', 'revise', 'mustknow']);
  assert.equal(nextChapter({ id: 'x', units: [] }), null);
});
test('a chapter still to be written has no steps and is never done', () => {
  const s = state(sub, { id: 'ch-01' });
  assert.deepEqual(flags(s), [false, false, false, false, null]);
});
test('done stays done when the chapter grows later', () => {
  const small = { id: 'ch-01', items: { notes: true, cards: true } };
  mark(sub, small, 'read'); mark(sub, small, 'cards');
  assert.equal(state(sub, full).done, true);
});
test('work done out of order is kept', () => {
  mark(sub, full, 'cards');
  const s = state(sub, full); assert.equal(s.next, 'read'); assert.equal(s.open.cards, true); assert.equal(s.open.paper, false);
  assert.equal(mark(sub, full, 'paper').done, true);
});
test('Show everything: one chapter, or always; it opens parts and marks nothing', () => {
  setShowAll(K); assert.equal(showAll(K), true); assert.equal(showAll('physics/ch-02'), false);
  const s = state(sub, full); assert.deepEqual(s.open, { extras: true, read: true, cards: true, paper: true }); assert.equal(s.done, false); assert.equal(s.next, 'read');
  setShowAll(K, false); assert.equal(showAll(K), false);
  setShowAll(null); assert.equal(showAll('physics/ch-02'), true); setShowAll(null, false); assert.equal(showAll('physics/ch-02'), false);
});

const block = (type, id, extra = '') => `\`\`\`ng-${type}\nid: ${id}\n${extra}\`\`\`\n`;
const q = (type, k) => ({ id: `${type}-${k}`, type });
test('core set: drawings, a derivation, numericals and one written question, six at most', () => {
  const src = block('figure', 'fig-a') + block('figure', 'fig-b') + block('draw', 'pad-b', 'svg: ref: notes#fig-b\n') + block('derive', 'd1') + block('derive', 'd2')
    + block('numerical', 'n1') + block('numerical', 'n2') + block('numerical', 'n3') + block('explain', 'e1');
  const pids = coreSet(full, src, [q('mcq', 1), q('sa3', 1), q('la5', 1)]).map((t) => t.pid);
  assert.deepEqual(pids, ['draw:pad-b', 'draw:fig-a', 'derive:d1', 'num:n1', 'num:n2', 'q:sa3-1']);
});
test('core set: a text chapter takes short, long, case in turn, and new questions at the end change nothing', () => {
  const qs = [q('mcq', 1), q('case', 1), q('vsa2', 1), q('la5', 1), q('sa3', 1), q('sa3', 2), q('la5', 2)];
  const pids = (l) => coreSet(full, '', l).map((t) => t.pid);
  assert.deepEqual(pids(qs), ['q:sa3-1', 'q:la5-1', 'q:case-1', 'q:sa3-2', 'q:la5-2']);
  assert.deepEqual(pids([...qs, q('sa3', 3), q('la5', 3), q('case', 2)]), pids(qs));
});
test('core set: explain only when nothing else is left; empty when there is nothing', () => {
  assert.deepEqual(coreSet(full, block('figure', 'f') + block('explain', 'e'), null).map((t) => t.pid), ['draw:f', 'explain:e']);
  assert.deepEqual(coreSet(full, null, null), []);
});
test('older paper ticks count for the core set', () => {
  store.saveProgress((p) => { p.paper = { [K]: { 'num:n1#2': '2026-11-20', 'draw:fig-a': '2026-11-20' } }; return p; });
  assert.equal(ticked(K, 'num:n1'), true); assert.equal(ticked(K, 'num:n'), false); assert.equal(ticked(K, 'draw:fig-a'), true); assert.equal(ticked(K, 'derive:d1'), false);
});

// The daily pile (app/pile.js): 20 a day at most, due first, then a few new lines from chapters whose cards are finished.
const { pile, count, PILE, FRESH } = await import('../app/pile.js');
const { data } = await import('../app/data.js');
const { cardsFrom } = await import('../app/recall.js');
const lines = Array.from({ length: 12 }, (_, k) => `- **Fact number ${k + 1}:** answer ${k + 1}`).join('\n');
data.mustknow = async (s, id) => `## Must-know lines and definitions\n${id === 'ch-01' ? lines : lines.replace(/Fact/g, `Fact of ${id}`)}`;
data.cards = async () => [{ id: 'cell' }];
data.memory = async () => ({});
const two = [{ id: 'physics', units: [{ id: 'a', chapters: [full, { ...full, id: 'ch-02', number: 2 }] }] }];
const ids = async (ch) => cardsFrom(await data.mustknow(two[0], ch), { subject: 'physics', chapter: ch }).map((c) => c.id);
const noon = new Date(2026, 11, 22, 12), y = '2026-12-21', tomorrow = new Date(2026, 11, 23, 12);
const recall = (list, due, more = {}) => store.saveProgress((p) => ({ ...p, recall: { ...(p.recall || {}), ...Object.fromEntries(list.map((id) => [id, { box: 1, due, key: id.split('/').slice(0, 2).join('/'), ...more }])) } }));
const atest = async (name, fn) => { mem.clear(); try { await fn(); n++; } catch (e) { console.error(`FAIL ${name}\n${e.message}`); process.exitCode = 1; } };
await atest('pile: a chapter joins the day after its cards, a few lines a day', async () => {
  assert.equal((await pile(two, noon)).n, 0);
  track({ L: true }); assert.equal((await pile(two, noon)).n, 0); // read only
  track({ cards: '2026-12-22' }); assert.equal((await pile(two, noon)).n, 0); // finished today
  assert.equal((await pile(two, tomorrow)).n, FRESH);
  store.setTracker('physics/ch-02', { L: true, cards: '2026-12-20' });
  assert.deepEqual((await pile(two, noon)).items.map((c) => c.id), (await ids('ch-02')).slice(0, FRESH));
  for (let k = 0; k < FRESH; k++) count(true, noon);
  assert.equal((await pile(two, noon)).n, 0); assert.equal((await pile(two, noon)).begun, true);
  mem.clear(); track({ R2: true }); assert.equal((await pile(two, new Date(Date.now() + 864e5))).n, FRESH); // done with the older ticks
});
await atest('pile: 20 a day, oldest due first, picture cards among the lines', async () => {
  const all = [...await ids('ch-01'), ...await ids('ch-02')];
  recall(all, y); recall(['physics/ch-01/card:cell'], '2026-12-01', { deck: 1 });
  const p = await pile(two, noon);
  assert.equal(p.n, PILE); assert.equal(p.items[0].id, 'physics/ch-01/card:cell'); assert.equal(p.items[0].deck, true); assert.equal(p.items.filter((c) => c.deck).length, 1);
  for (let k = 0; k < 18; k++) count(false, noon);
  assert.equal((await pile(two, noon)).n, 2);
  count(false, noon); count(false, noon); assert.equal((await pile(two, noon)).n, 0);
  assert.equal((await pile(two, tomorrow)).n, PILE); // the rest waits for the next day
});
await atest('pile: reworded lines, lost cards and other subjects never leave it stuck', async () => {
  recall(['physics/ch-01/zzz', 'physics/ch-01/card:gone', 'maths/ch-01/abc'], y); recall(['physics/ch-01/card:gone'], y, { deck: 1 });
  assert.equal((await pile(two, noon)).n, 0);
  recall(await ids('ch-01'), '2026-12-30'); track({ L: true, cards: y }); assert.equal((await pile(two, noon)).n, 0); // every line met, none due
});

// Every chapter of the real index: the Paper step is offered exactly when there is something to put on paper.
mem.clear();
const index = JSON.parse(readFileSync('data/index.json', 'utf8'));
let chapters = 0; const sizes = {};
for (const c of index.classes) for (const s of c.streams) for (const sb of s.subjects) for (const u of sb.units || []) for (const ch of u.chapters) {
  const at = `${c.id}/${sb.id}/${ch.id}`, dir = `${sb.path}/${ch.id}`;
  const read = (f) => (existsSync(`${dir}/${f}`) ? readFileSync(`${dir}/${f}`, 'utf8') : '');
  const core = coreSet(ch, ch.items?.notes ? read('notes.md') : '', ch.items?.questions ? JSON.parse(read('questions.json')) : null);
  chapters++; sizes[core.length] = (sizes[core.length] || 0) + 1;
  if (core.length > 6) { console.error(`FAIL ${at}: ${core.length} core tasks`); process.exitCode = 1; }
  if (new Set(core.map((t) => t.pid)).size !== core.length) { console.error(`FAIL ${at}: a core task twice`); process.exitCode = 1; }
  if (chapterSteps(sb, ch).includes('paper') !== core.length > 0) { console.error(`FAIL ${at}: Paper step and core set (${core.length}) disagree`); process.exitCode = 1; }
}
if (!process.exitCode) console.log(`OK ${n} tests, ${chapters} chapters checked (core tasks → chapters: ${Object.entries(sizes).map(([k, v]) => `${k} → ${v}`).join(', ')})`);
