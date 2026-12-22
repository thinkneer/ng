#!/usr/bin/env node
// Smoke test of the app shell: every main route opens on a phone-sized screen, as Class 9, Class 12 Science and HVAC,
// with no page error, no console error and no "This page could not load".
// Usage: node scripts/serve.mjs 4173 --test & node tests/smoke.mjs [baseUrl] [who]   (default http://localhost:4173/ng/)
// who = 9, 12 or hvac opens that part only, so the three can run side by side.
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const BASE = process.argv[2] || 'http://localhost:4173/ng/';
const COMMON = ['/home', '/today', '/school', '/plan', '/subjects', '/classes', '/practice', '/progress', '/more', '/more/settings', '/more/about', '/more/account',
  '/mind', '/mind/pareto', '/dictionary', '/library', '/library/shelf/en-beyond', '/timetable', '/recall', '/cards/today', '/cards/mine', '/books', '/students', '/admin', '/write', '/requests',
  '/9', '/10', '/12', '/12/science', '/12/english', '/11/english', '/hvac', '/feynman', '/ielts', '/languages', '/ai', '/economics', '/no-such-page'];
const AS = {
  '9|general': ['/9/social-science', '/9/social-science/ch-01', '/9/social-science/ch-01/mustknow', '/9/social-science/ch-01/practice', '/9/social-science/ch-01/paper', '/9/english'],
  '12|science': ['/12/science/physics', '/12/science/physics/ch-09', '/12/science/physics/ch-09/read', '/12/science/physics/ch-09/mustknow',
    '/12/science/physics/ch-09/practice', '/12/science/physics/ch-09/paper', '/12/science/physics/ch-09/sheets', '/12/science/physics/ch-06/read/story-faraday', '/12/science/physics/timeline/ch-06', '/12/science/physics/stories', '/12/science/physics/ch-09/cards', '/12/science/physics/ch-09/recall', '/12/science/physics/ch-09/recall/quick', '/12/science/biology/ch-19/cards',
    '/12/science/physics/formulas', '/12/science/physics/exam', '/12/science/physics/exam/P-01', '/12/science/chemistry/ch-01', '/12/science/english-core/flamingo-01/paper'],
  'hvac|general': ['/hvac/hvac-mastery', '/hvac/ashrae-companion', '/hvac/ashrae-companion/roadmap', '/hvac/ashrae-companion/handbook', '/hvac/ashrae-companion/handbook/ch-01', '/feynman/feynman-1', '/feynman/feynman-1/ch-01', '/ielts/ielts', '/ielts/ielts/ch-01', '/ielts/ielts/ch-05/practice', '/languages/hindi-foundations', '/languages/hindi-foundations/roadmap', '/languages/hindi-foundations/ch-01', '/languages/hindi-foundations/ch-02/practice', '/languages/hindi-foundations/ch-02/paper', '/languages/hindi-foundations/ch-02/cards', '/languages/english-foundations', '/languages/english-foundations/roadmap', '/languages/english-foundations/ch-01', '/languages/english-foundations/ch-02/practice', '/ai/pursuit-ai', '/ai/pursuit-ai/roadmap', '/ai/pursuit-ai/ch-01', '/ai/pursuit-ai/ch-01/practice', '/ai/pursuit-ai/ch-01/paper', '/ai/pursuit-ai/ch-01/sheets', '/ai/pursuit-ai/ch-01/read', '/ai/ng-llm', '/ai/ng-llm/roadmap', '/ai/ng-llm/ch-01', '/ai/ng-llm/ch-01/read'],
};

const browser = await chromium.launch();
const problems = [];
let count = 0;
for (const [who, routes] of Object.entries(AS).filter(([w]) => !process.argv[3] || w.startsWith(`${process.argv[3]}|`))) {
  const [cls, stream] = who.split('|');
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage();
  let at = '';
  page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource.*(favicon|supabase)/i.test(m.text())) problems.push(`${who} ${at}: console: ${m.text()}`); });
  page.on('pageerror', (e) => problems.push(`${who} ${at}: page error: ${e.message}`));
  await page.goto(BASE + '?autologin#/home');
  await page.waitForFunction(() => !location.hash.includes('signin'), null, { timeout: 15000 }).catch(() => {});
  await page.evaluate(([c, s]) => localStorage.setItem('ng.settings', JSON.stringify({ class: c, stream: s, subjects: [] })), [cls, stream]);
  for (const r of [...COMMON, ...routes]) {
    at = r; count++;
    await page.goto(BASE + '#' + r);
    await page.waitForTimeout(700);
    const text = await page.locator('#view').innerText().catch(() => '');
    if (/This page could not load|Something went wrong/.test(text)) problems.push(`${who} ${r}: shows "could not load"`);
    if (r !== '/no-such-page' && /That page does not exist/.test(text)) problems.push(`${who} ${r}: shows "not found"`);
    if (!text.trim()) problems.push(`${who} ${r}: blank page`);
  }
  await ctx.close();
}
await browser.close();
if (problems.length) { console.error(`FAIL ${problems.length} problem(s) in ${count} pages:\n` + problems.join('\n')); process.exit(1); }
if (!count) { console.error('FAIL no pages opened: who must be 9, 12 or hvac'); process.exit(1); }
console.log(`OK ${count} pages opened with no errors`);
