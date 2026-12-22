#!/usr/bin/env node
// Unit tests of app/road.js: the next milestone shows only when the one before is passed and the reader has asked for it.
// Usage: node tests/road.mjs
import assert from 'node:assert/strict';

const mem = new Map();
globalThis.localStorage = { getItem: (k) => (mem.has(k) ? mem.get(k) : null), setItem: (k, v) => mem.set(k, String(v)), removeItem: (k) => mem.delete(k) };
const { STEPS, mileState, onRoad, ahead, finish, ask, roadTask, mileParts } = await import('../app/road.js');
const mile = (n) => ({ id: `mile-${n}`, number: n, title: `M${n}`, can: 'I can', scene: 'village' });
const one = { miles: [mile(1)] }, three = { miles: [mile(1), mile(2), mile(3)] };
const ids = (r) => onRoad(r).map((m) => m.id).join();
const pass = (id) => { for (const s of STEPS) finish(id, s.id); };

let n = 0;
const test = (name, fn) => { mem.clear(); try { fn(); n++; } catch (e) { console.error(`FAIL ${name}\n${e.message}`); process.exitCode = 1; } };
test('a new reader sees one milestone, whatever is built', () => {
  assert.equal(ids(three), 'mile-1'); assert.equal(ahead(three), null); assert.equal(mileState('mile-1').next, 'watch');
});
test('asking before passing does not open the next one', () => { ask('mile-2'); finish('mile-1', 'watch'); assert.equal(ids(three), 'mile-1'); assert.equal(ahead(three), null); });
test('passing alone does not open it either; asking then does, one at a time', () => {
  pass('mile-1');
  assert.equal(ids(three), 'mile-1'); assert.equal(ahead(three).mile.id, 'mile-2');
  ask('mile-2'); ask('mile-3');
  assert.equal(ids(three), 'mile-1,mile-2'); assert.equal(ahead(three), null);
});
test('passed, and the next is not built: it can be asked for, and joins the road once built', () => {
  pass('mile-1');
  assert.deepEqual(ahead(one), { number: 2, id: 'mile-2', mile: null });
  ask('mile-2'); assert.equal(ids(one), 'mile-1'); assert.equal(ids(three), 'mile-1,mile-2');
});
test('Home offers the next step', () => { finish('mile-1', 'watch'); assert.equal(roadTask(one).href, '#/ai/mile-1/read'); pass('mile-1'); assert.equal(roadTask(one).href, '#/ai'); });
test('mile.md is cut at the five headings, not inside code', () => {
  const p = mileParts('## Watch\na\n## Read\n### x\n```python\n## Build\n```\n## On paper\nb\n## Build\nc\n## Gate\nd\n');
  assert.equal(Object.keys(p).join(), 'watch,read,paper,build,gate'); assert.match(p.read, /## Build/); assert.equal(p.build.trim(), 'c');
});
if (!process.exitCode) console.log(`OK ${n} tests`);
