#!/usr/bin/env node
// Following the goal grid (app/goal-week.js), in node: node tests/goal.mjs
import assert from 'node:assert/strict';
const mem = new Map();
globalThis.localStorage = { getItem: (k) => mem.get(k) ?? null, setItem: (k, v) => mem.set(k, String(v)), removeItem: (k) => mem.delete(k) };
const { store } = await import('../app/store.js');
const W = await import('../app/goal-week.js');
const { EXAMPLE } = await import('../app/goal.js');
const at = (y, m, d) => new Date(y, m - 1, d, 13), fri = at(2026, 12, 25);

assert.equal(W.monday(fri), '2026-12-21'); assert.equal(W.monday(at(2026, 12, 27)), '2026-12-21'); assert.equal(W.monday(at(2027, 1, 1)), '2026-12-28');
// a grid written before the score existed opens unchanged and scores nothing
store.saveProgress({ goal_grid: EXAMPLE }); W.catchUp(fri);
assert.deepEqual(store.progress().goal_grid, EXAMPLE); assert.deepEqual(W.score('2026-12-21'), { got: 0, of: 0, by: {} }); assert.equal(W.lookBack(fri), null);
// five steps at most; a point a day, never more than planned
for (const s of [0, 1, 2, 3, 4]) assert.ok(W.setStep(W.idOf(0, s), { days: 1 }, fri));
assert.equal(W.setStep('1-0', {}, fri), false);
for (const s of [1, 2, 3, 4]) W.setStep(W.idOf(0, s), null, fri);
W.setStep('0-0', { days: 2 }, fri); W.setStep('1-0', { days: 3, auto: 'study' }, fri);
for (const d of ['2026-12-21', '2026-12-22', '2026-12-23']) W.toggle('0-0', d);
assert.deepEqual(W.score('2026-12-21'), { got: 2, of: 5, by: { '0-0': 3, '1-0': 0 } });
// ng counts 20 different minutes, over all subjects, and never a day to come
const mins = (n) => Array.from({ length: n }, (_, i) => 600 + i);
store.saveProgress({ activity: { '2026-12-24': { physics: mins(12), maths: mins(12) }, '2026-12-25': { physics: mins(20) }, '2026-12-26': { physics: mins(30) } } });
W.catchUp(fri); assert.equal(W.score('2026-12-21').by['1-0'], 1); W.catchUp(fri); assert.equal(W.score('2026-12-21').got, 3);
assert.deepEqual(W.lately(undefined, fri), { '0-0': 3, '1-0': 1 }); assert.equal(W.byArea(undefined, fri)[0], 3);
assert.deepEqual([0, 1, 3, 4, 9, 10].map((n) => W.depth(n)), [0, 1, 1, 2, 2, 3]);
// two weeks later: the steps carry over, the score starts again, the look-back names the last planned week, once
const jan = at(2027, 1, 5); W.catchUp(jan);
assert.deepEqual(W.score(W.monday(jan)), { got: 0, of: 5, by: { '0-0': 0, '1-0': 0 } });
const back = W.lookBack(jan); assert.deepEqual([back.start, back.got, back.of, back.best, back.quiet.length], ['2026-12-21', 3, 5, 0, 6]);
W.looked(jan); assert.equal(W.lookBack(jan), null); assert.equal(W.weeks().length, 2);
// an emptied square takes its days with it; everything else stays
W.forget('0-0'); assert.equal(W.score('2026-12-21').of, 3); assert.deepEqual(W.lately(undefined, jan), { '1-0': 1 });
console.log('OK goal week');
