#!/usr/bin/env node
// Class view (app/class-optics.js): the numbers on the TV against the laws of optics, then every step of every class.json drawn.
// Usage: node tests/class.mjs
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { SCENES, image, prismRay, reflected, refract, CORE, CLAD } from '../app/class-optics.js';

const near = (a, b, t = 0.05) => assert.ok(Math.abs(a - b) <= t, `${a} is not ${b}`);
const is = (g, v, m) => { near(g.v, v); near(g.m, m); };
// mirrors: 1/v + 1/u = 1/f, m = −v/u
is(image(20, -10, true), -20, -1); is(image(15, -10, true), -30, -2); is(image(14, -10, true), -35, -2.5); is(image(5, -10, true), 10, 2); is(image(30, 10, true), 7.5, 0.25);
assert.equal(image(10, -10, true).v, Infinity);
// lenses: 1/v − 1/u = 1/f, m = v/u
is(image(20, 10, false), 20, -1); is(image(35, 10, false), 14, -0.4); is(image(5, 10, false), -10, 2); is(image(30, -10, false), -7.5, 0.25);
// one surface, the critical angle, the fibre's widest ray
near(refract(60, 1, 1.5), 35.26); assert.equal(refract(42, 1.5, 1), null); near(refract(41.8103, 1.5, 1), 90, 0.1);
near(reflected(0, 1, 1.5), 0.04, 1e-6); assert.equal(reflected(50, 1.5, 1), 1);
const widest = (Math.asin(Math.sqrt(CORE ** 2 - CLAD ** 2)) * 180) / Math.PI;
near(widest, 36.0); assert.equal(refract(90 - refract(36, 1, CORE), CORE, CLAD), null); assert.notEqual(refract(90 - refract(37, 1, CORE), CORE, CLAD), null);
// the prism: least deviation where i = e, and a ray that cannot leave
const least = prismRay(48.59); near(least.delta, 37.18); near(least.e, 48.59);
for (const i of [32, 40, 60, 80]) assert.ok(prismRay(i).delta > least.delta);
assert.equal(prismRay(27).e, null); near(prismRay(60).r1 + prismRay(60).r2, 60, 1e-9);

/** A drawing must hold real numbers only. */
function draw(where, name, p, show) {
  const S = SCENES[name]; assert.ok(S, `${where}: ${name}`);
  const d = S.draw(p, new Set(show || []));
  assert.ok(!/NaN|Infinity|undefined|null/.test(d.svg + d.read.join(' ')), `${where}: ${name} at ${p} draws a broken number`);
}
for (const [name, S] of Object.entries(SCENES)) for (let i = 0; i <= 200; i++) draw('sweep', name, S.min + ((S.max - S.min) * i) / 200, ['names', 'curve', 'white', 'view']);
let steps = 0;
const files = readdirSync('content', { recursive: true }).filter((f) => /[\\/]class\.json$/.test(f)).map((f) => `content/${f}`);
assert.ok(files.length, 'no class.json found');
for (const f of files) for (const l of JSON.parse(readFileSync(f, 'utf8')).lessons) {
  for (const s of l.screens) { draw(f, s.scene, s.start); for (const t of s.steps) { draw(f, s.scene, t.set ?? s.start, t.show); steps++; } }
  draw(f, l.paper.answer.scene, l.paper.answer.at, l.paper.answer.show);
}
console.log(`Class view: optics right, ${Object.keys(SCENES).length} drawings swept, ${steps} steps drawn`);
