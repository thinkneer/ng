// The Great Pyramid's numbers (content/works/great-pyramid.json, app/pyramid.js), in node: node tests/works.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { measure, below } from '../app/pyramid.js';
const d = JSON.parse(readFileSync(new URL('../content/works/great-pyramid.json', import.meta.url))), { Z, M, N } = measure(d), near = (a, b, tol, what) => assert.ok(Math.abs(a - b) <= tol, `${what}: ${a}, expected ${b}`);
// Petrie (1883): levels above the pavement, in inches
assert.equal(M, 203); near(Z[19] / 0.0254, 705.97, 1, 'top of layer 19'); near(Z[25] / 0.0254, 885, 0.5, 'top of layer 25'); near(Z[50] / 0.0254, 1697.6, 0.5, 'top of layer 50'); near(Z[M], 138.476, 0.2, 'top of the last layer standing'); near(Z[N], 5776 * 0.0254, 0.2, 'the whole height');
// what the words say
near(below(43, d.height), 0.65, 0.005, 'stone below the King’s Chamber'); near(1 - below(Z[159], d.height), 0.01, 0.003, 'stone left at layer 159'); near(below(Z[100], d.height), 0.9, 0.011, 'stone below layer 100'); near(d.height / 0.08 / 1000, 1.83, 0.02, 'length of a straight ramp at 8%');
// the steps join up, and every step but the first says how sure we are
d.steps.forEach((s, i) => { assert.ok(!i || s.from === d.steps[i - 1].to, `${s.id} does not start where the step before ends`); assert.ok(!i || s.sure, `${s.id} does not say how sure we are`); assert.ok(s.text || (s.good && s.bad), `${s.id} has no words`); });
assert.ok(d.sources.every(([u, n]) => /^https:/.test(u) && n));
console.log('OK great pyramid');
