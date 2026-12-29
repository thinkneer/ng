#!/usr/bin/env node
// The private guide, checked with its real pages in the real app (status/private-guide.md, "The check"). Read-only: it copies the
// rows into a local test browser and never writes to the database. Its output names pages and cards, so it is not pasted anywhere public.
//   node scripts/serve.mjs 4173 --test &   then   NODE_USE_ENV_PROXY=1 node --no-warnings scripts/guide-check.mjs [rows.json] [--shots=/tmp/dir]
// Exit code 1 = something to fix. WARN lines are for a person to judge.
import { createRequire } from 'node:module';
import { readFileSync, mkdirSync } from 'node:fs';
import { rpc, key } from './requests.mjs';

const { chromium } = createRequire(import.meta.url)('playwright');

const file = process.argv.slice(2).find((a) => !a.startsWith('--')), shots = process.argv.find((a) => a.startsWith('--shots='))?.slice(8);
const rows = file ? JSON.parse(readFileSync(file, 'utf8')) : await rpc('private_notes_for_run', { p_key: key });
const fails = [], warns = [], fail = (m) => fails.push(m), warn = (m) => warns.push(m);
if (shots) mkdirSync(shots, { recursive: true });

// ---- the words, without a browser
const page = (slug) => rows.find((r) => r.kind === 'page' && r.slug === slug), body = (s) => page(s)?.body || '';
const slug = (k, n) => `${k}-${n.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}`.slice(0, 60);
const lines = (s) => body(s).split('\n').filter((l) => l.includes('|'));
const cards = new Map(lines('deck-cards').filter((l) => !l.startsWith('##')).map((l) => l.split('|').map((x) => x.trim())).map((c) => [c[0], c]));
const art = new Map(rows.filter((r) => /^deck-art/.test(r.slug || '')).flatMap((r) => r.body.split('\n')).map((l) => [l.split(' ')[0], l]));
const hindi = (t) => /[\u0900-\u097F]/.test(t || ''), latin = (t) => /[A-Za-z]/.test(t || '');
for (const [id, c] of cards) { if (!hindi(c[1])) fail(`card ${id}: no Hindi`); if (!latin(c[2])) fail(`card ${id}: no English`); if (!art.has(id)) fail(`card ${id}: no picture`); }
const seen = new Set(); for (const l of lines('deck-cards')) { const id = l.split('|')[0].trim(); if (seen.has(id)) fail(`card ${id} is there twice`); seen.add(id); }
const pic = (where, id) => { if (!cards.has(id)) fail(`${where}: no card "${id}"`); };
for (const [s, at] of [['deck-songs', 3], ['deck-stories', 3]]) for (const l of lines(s)) {
  const c = l.replace(/^## /, '').split('|').map((x) => x.trim()), head = l.startsWith('## ');
  if (!hindi(c[1])) fail(`${s}: no Hindi in "${l.slice(0, 50)}"`); if (!latin(c[2])) fail(`${s}: no English in "${l.slice(0, 50)}"`);
  (head || s === 'deck-songs' ? c[at] : c[0]).split('+').forEach((id) => pic(s, id));
  if (!head && s === 'deck-songs') { if (c[0].split('*').length !== 2 || c[1].split('*').length !== 2 || c[2].split('*').length !== 2) fail(`deck-songs: one * in the notes and in both lines: "${l.slice(0, 50)}"`); for (const n of c[0].replace('*', '').split(/\s+/)) if (!/^[A-G]#?\d(:\d*\.?\d+)?$/.test(n)) fail(`deck-songs: note "${n}"`); }
}
const openTo = new Set(['talk', 'day', 'then', 'calm', 'say', 'do', 'songs', 'stories', ...['one', 'two', 'memory', 'change', 'boss'].map((x) => `do-${x}`), ...lines('deck-cards').filter((l) => l.startsWith('## ')).map((l) => l.slice(3).split('|')[0].trim()).flatMap((x) => [`say-${x}`, `talk-${x}`]), ...lines('deck-songs').filter((l) => l.startsWith('## ')).map((l) => `songs-${l.slice(3).split('|')[0].trim()}`), ...lines('deck-stories').filter((l) => l.startsWith('## ')).map((l) => `stories-${l.slice(3).split('|')[0].trim()}`)]);
const today = new Date(Date.now() + 4 * 36e5).toISOString().slice(0, 10), plans = rows.filter((r) => /^plan:/.test(r.about || '')).map((r) => ({ date: r.about.slice(5), text: r.body })).sort((a, b) => a.date.localeCompare(b.date));
for (let i = 0; i < 7; i++) { const d = new Date(`${today}T12:00Z`); d.setUTCDate(d.getUTCDate() + i); const k = d.toISOString().slice(0, 10); if (!plans.some((p) => p.date === k)) (i < 3 ? fail : warn)(`no plan for ${k}`); }
for (const p of plans.filter((x) => x.date >= today)) {
  const name = p.text.match(/^# (.+)$/m)?.[1], acts = p.text.split(/^## /m)[0].split(/^### /m).slice(1), at = `plan ${p.date}`;
  if (!name) fail(`${at}: no name`); else if (!page(slug('logo', name))) warn(`${at}: no picture for "${name}"`);
  if (acts.length !== 5) warn(`${at}: ${acts.length} activities`);
  for (const a of acts) {
    const n = a.split('\n')[0].trim(), say = a.match(/^\*\*Say:\*\*\s*(.+)$/m)?.[1] || '';
    if (!/^time: \d+$/m.test(a) || !/^for: .+$/m.test(a) || !/^1\. /m.test(a)) fail(`${at}, ${n}: time, for or steps are missing`);
    if (!hindi(say) || !latin(say)) fail(`${at}, ${n}: Say needs both languages`);
    for (const x of ['Why', 'Easier', 'Harder']) if (!a.includes(`**${x}:**`)) warn(`${at}, ${n}: no ${x}`);
    if (!page(slug('how', n))) warn(`${at}, ${n}: no drawing or video`);
    const o = a.match(/^open:\s*(.+)$/m)?.[1].trim(); if (o && !openTo.has(o)) fail(`${at}, ${n}: open: ${o} does not exist`);
  }
  for (const g of body('day').match(/^## .+$/gm) || []) if (!p.text.includes(`\n${g}`) && !body('today').includes(g) && g !== '## Progress') warn(`${at}: nothing under ${g}`);
}

// ---- every page in the app, on a phone
const b = await chromium.launch(), B = 'http://localhost:4173/ng/?autologin';
for (const [w, h, scheme] of [[360, 640, 'light'], [390, 844, 'dark'], [844, 390, 'light']]) {
  const c = await b.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, hasTouch: true }), p = await c.newPage(), size = `${w}×${h}`;
  let at = ''; p.on('pageerror', (e) => fail(`${at} (${size}): ${e.message}`)); p.on('console', (m) => { if (m.type() === 'error' && !/ERR_|Failed to load|net::/.test(m.text())) fail(`${at} (${size}): ${m.text().slice(0, 160)}`); });
  await p.goto(`${B}#/home`); await p.waitForSelector('.doors');
  await p.evaluate(async (r) => { const { store } = await import('./app/store.js'); store.set('guide.local', r); const s = JSON.parse(localStorage.getItem('ng.session')); localStorage.setItem('ng.session', JSON.stringify({ ...s, db: false, role: 'admin' })); }, rows);
  await p.goto(`${B}#/school`); await p.reload();
  const go = async (to, wait) => { at = to || 'front page'; await p.goto(`${B}#/school`); await p.goto(`${B}#/guide${to ? `/${to}` : ''}`); try { await p.waitForSelector(wait, { timeout: 8000, state: 'attached' }); await p.waitForTimeout(150); } catch { fail(`${at} (${size}): did not open`); } };
  const look = async () => {
    for (const m of await p.evaluate(() => {
      const out = [], W = innerWidth, vis = (e) => { const r = e.getBoundingClientRect(); return r.width && r.height; };
      if (document.documentElement.scrollWidth > W + 1) out.push('wider than the screen');
      for (const e of document.querySelectorAll('.pk__card, .pk__set, .pk__page, .pk-door, .gd__wk, .gp__h')) if (vis(e) && (e.scrollWidth > e.clientWidth + 2 || e.scrollHeight > e.clientHeight + 3)) out.push(`words do not fit: ${e.innerText.replace(/\s+/g, ' ').slice(0, 40)}`);
      for (const e of document.querySelectorAll('.pk__card img, .pk__set img, .pk__pics img')) if (vis(e) && e.getBoundingClientRect().height < 24) out.push(`picture too small: ${e.parentElement.innerText.slice(0, 30)}`);
      for (const e of document.querySelectorAll('.pk button, .gp button, .gp a')) if (vis(e) && !e.disabled) { const r = e.getBoundingClientRect(); if (r.height < 40 || r.width < 40) out.push(`too small to touch: ${(e.innerText || e.getAttribute('aria-label') || '').slice(0, 30)}`); }
      for (const e of document.querySelectorAll('img')) if (vis(e) && e.complete && !e.naturalWidth && e.src.startsWith('data:')) out.push('a picture does not draw');
      return [...new Set(out)];
    })) fail(`${at} (${size}): ${m}`);
    if (shots) await p.screenshot({ path: `${shots}/${w}-${at.replace(/\W+/g, '-')}.png` });
  };
  await go('', '.gd__hero'); await look();
  for (const r of w === 390 ? rows.filter((x) => x.kind === 'page' && !/^(how|logo|deck)-|^(today|day|week|start|rules|tile|home|summary)$/.test(x.slug)) : []) { await go(r.slug, '[data-body] .prose'); await look(); }
  for (const x of w === 844 ? [] : plans.filter((q) => q.date >= today).slice(0, 7)) { await go(`day-${x.date}`, '[data-act] .prose'); await look(); }
  if (w !== 844) { // the sheets of taps, the day's notes and the page to print
    for (let i = 0; i < (body('start').match(/^## /gm) || []).length; i++) { await go(`sheet-${i}`, '[data-row]'); await look(); }
    await go('log-0', '[data-group="0"][open]'); await look(); if (page('summary')) { await go('summary', '.gd__paper'); await look(); }
  }
  if (cards.size) {
    for (const s of [...openTo].filter((x) => /^talk-/.test(x) && x !== 'talk-extra' && x !== 'talk-do')) { await go(`cards-${s}`, '.pk__board'); await look(); }
    for (const s of ['say', 'songs', 'stories', 'do']) { await go(`cards-${s}`, '.pk__set'); await look(); }
    for (const s of [...openTo].filter((x) => /^stories-/.test(x))) { await go(`cards-${s}`, '.pk__page'); for (let i = 1; await p.locator('.pk__page').count(); i++) { at = `cards-${s} page ${i}`; await look(); await p.click('[data-next]'); } if (!await p.locator('.pk__end').count()) fail(`${at}: no end`); }
    for (const s of ['do-two', 'do-boss', 'do-change', 'say-play', 'then', 'day', 'calm']) { await go(`cards-${s}`, '.pk__main > *'); if (s === 'do-change') await p.waitForTimeout(3500); await look(); }
    await p.click('.pk__lang'); await look();
    if (w === 390) { await go('cards-mine', '.pk-mine-page'); await look(); }
  }
  await c.close();
}
await b.close();
for (const m of [...new Set(warns)]) console.log(`WARN  ${m}`);
for (const m of [...new Set(fails)]) console.log(`FAIL  ${m}`);
console.log(fails.length ? `${fails.length} to fix` : `OK: ${cards.size} cards, ${plans.length} plans, every page opened on three screens`);
process.exit(fails.length ? 1 : 0);
