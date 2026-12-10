#!/usr/bin/env node
// Layout map maker (CLAUDE.md §9 My books, status/ncert-books.md "Layout maps").
// Reads one NCERT chapter PDF here (never committed), lays it out with the same engine the phone uses
// (app/bookflow.js: reflow with the chapter's recipe, NCERT's pictures, equations) and writes bookmap.json:
// the position and kind of every paragraph, heading, picture, equation and table, and which notes section each
// heading goes with. Positions only, never NCERT text. The phone applies the map to the student's own copy of the
// same file (same SHA-256) and shows Textbook / Mixed at once, without guessing.
//
//   node scripts/bookmap.mjs <file.pdf> <chapter folder> [--write] [--review [dir]]
//     e.g. node scripts/bookmap.mjs /tmp/iesc106.pdf content/class-9/general/science/ch-06 --write --review
//
// --review draws every page with its numbered boxes (blue text, green picture, orange equation, purple table) into
// /tmp/bookmap/<file>/ and writes items.txt there (item number, kind, first words: for checking only, never
// committed). Look at every page; fix kinds by hand in bookmap.json (e.g. a table read as paragraphs → one "tab"
// box), add a missed picture, then set "checked" to today's date.
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, resolve, basename } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import * as lib from '../vendor/pdfjs/pdf.min.mjs';
import { readPages, reflow, pageImages, pictureBoxes, dropLabels, tidyMaths, makeMap, applyMap, notesSections, matchSections } from '../app/bookflow.js';

const ROOT = resolve(fileURLToPath(new URL('..', import.meta.url)));
const args = process.argv.slice(2);
const flag = (f) => args.includes(f);
const [pdfPath, chDirArg] = args.filter((a) => !a.startsWith('--'));
if (!pdfPath || !chDirArg) { console.error('usage: node scripts/bookmap.mjs <file.pdf> <chapter folder> [--write] [--review [dir]]'); process.exit(1); }
const chDir = resolve(ROOT, chDirArg);
const ri = args.indexOf('--review'), reviewDir = ri >= 0 ? (args[ri + 1] && !args[ri + 1].startsWith('--') ? resolve(args[ri + 1]) : null) : undefined;

const bytes = readFileSync(pdfPath);
const sha256 = createHash('sha256').update(bytes).digest('hex');
const file = (basename(pdfPath).toLowerCase().match(/([a-l][eh][a-z]{2}\d{3})/) || [])[1];
const recipe = existsSync(join(chDir, 'book.json')) ? JSON.parse(readFileSync(join(chDir, 'book.json'), 'utf8')) : null;
if (recipe && file && recipe.file !== file) { console.error(`book.json is for ${recipe.file}, this PDF is ${file}`); process.exit(1); }
const code = recipe?.file || file;
if (!code) { console.error('Name the PDF by its NCERT code (iesc106.pdf) or give the chapter a book.json.'); process.exit(1); }

lib.GlobalWorkerOptions.workerSrc = fileURLToPath(new URL('../vendor/pdfjs/pdf.worker.min.mjs', import.meta.url));
const doc = await lib.getDocument({ data: new Uint8Array(bytes), isEvalSupported: false, verbosity: 0 }).promise;
const pages = await readPages(lib, doc);
const { $schema, book, checked, ...rec } = recipe || {};
// no recipe yet: a maths or science book still gets the maths reading (equation pieces become one equation)
const maths = /\/(science|maths|physics|chemistry|biology|hvac-mastery)\//.test(chDir + '/');
const flow = reflow(pages, recipe ? rec : maths ? { maths: true } : null, { trace: true });
const used = [...new Set(flow.blocks.filter((b) => b.y != null).map((b) => b.p))];
const pics = pictureBoxes(flow.blocks, await pageImages(lib, doc, used), pages);
flow.blocks = dropLabels(flow.blocks, pics);
if (maths || recipe?.maths) flow.blocks = tidyMaths(flow.blocks);

// notes sections: the recipe's (k "sec" blocks), else book headings paired with notes headings by shared words
const notesSrc = existsSync(join(chDir, 'notes.md')) ? readFileSync(join(chDir, 'notes.md'), 'utf8') : '';
const sections = notesSections(notesSrc);
const notes = [], heads = new Map();
if (!flow.blocks.some((b) => b.k === 'sec')) for (const [i, j] of matchSections(flow.blocks, sections)) {
  const h = sections[j].heading.slice(0, 120); let k = notes.indexOf(h); if (k < 0) { notes.push(h); k = notes.length - 1; } heads.set(i, k);
}
const today = new Date().toISOString().slice(0, 10);
const { map, wrong } = makeMap({ file: code, sha256, pages, flow, pics, notes, heads, made: today });

// check: the map applied to the same PDF gives back the reflow's text, block for block
const back = applyMap(pages, map).blocks.filter((b) => b.k !== 'pic' && b.k !== 'sec');
const orig = flow.blocks.filter((b) => b.k !== 'sec' && b.src?.length);
const norm = (t) => t.replace(/^\(.*?\)\s*/, '').replace(/\s+/g, ' ').trim();
let diff = 0; for (let i = 0; i < Math.max(back.length, orig.length); i++) if (orig[i]?.k !== 'eq' && norm(back[i]?.t || '') !== norm(orig[i]?.t || '')) diff++;
const count = (k) => map.items.filter((it) => it[5] === k).length;
console.log(`${code}: ${pages.length} pages, ${map.items.length} items (${count('p')} paragraphs, ${count('pic')} pictures, ${count('eq')} equations, ${count('fig')} captions), ${map.notes.length} notes sections linked, sha ${sha256.slice(0, 12)}…`);
console.log(wrong || diff ? `CHECK: ${wrong} boxes catch the wrong lines, ${diff} blocks read back differently` : 'check: the map reads back exactly what the reflow made');

const old = existsSync(join(chDir, 'bookmap.json')) ? JSON.parse(readFileSync(join(chDir, 'bookmap.json'), 'utf8')) : null;
if (old?.checked && !flag('--force')) console.log(`bookmap.json was checked by hand on ${old.checked}: not overwritten (add --force to replace it)`);
else if (flag('--write')) { writeFileSync(join(chDir, 'bookmap.json'), JSON.stringify({ $schema: '../../../../../schemas/bookmap.schema.json', ...map }, null, 0).replace(/,\["/g, ',\n["').replace(/,\[(\d)/g, ',\n[$1') + '\n'); console.log(`wrote ${join(chDirArg, 'bookmap.json')}`); }

if (reviewDir !== undefined) {
  const dir = reviewDir || `/tmp/bookmap/${code}`; mkdirSync(dir, { recursive: true });
  const { got } = await import('../app/bookflow.js').then((m) => m.mapClaims(pages, map));
  writeFileSync(join(dir, 'items.txt'), map.items.map((it, i) => it[0] === 'sec' ? `${i}\tsec → ${map.notes[it[1]]}` : `${i}\tp${it[0]}\t${it[5]}${it[6] ? ' ' + it[6] : ''}${it[7] != null ? ' → ' + map.notes[it[7]] : ''}\t${got[i].map((s) => s.t).join(' ').split(' ').slice(0, 8).join(' ')}`).join('\n') + '\n');
  const { chromium } = createRequire(join(ROOT, 'package.json'))('playwright');
  const browser = await chromium.launch(); const page = await browser.newPage();
  await page.route('http://bookmap.local/**', (r) => { const u = new URL(r.request().url()).pathname; return u === '/book.pdf' ? r.fulfill({ body: bytes, contentType: 'application/pdf' }) : r.fulfill({ path: join(ROOT, u), contentType: 'text/javascript' }); });
  await page.goto('http://bookmap.local/vendor/pdfjs/LICENSE');
  const shots = await page.evaluate(async ({ items }) => {
    const lib = await import('/vendor/pdfjs/pdf.min.mjs'); lib.GlobalWorkerOptions.workerSrc = '/vendor/pdfjs/pdf.worker.min.mjs';
    const doc = await lib.getDocument('/book.pdf').promise; const out = [];
    const nums = [...new Set(items.filter((it) => it[0] !== 'sec').map((it) => it[0]))];
    for (const n of nums) {
      const pg = await doc.getPage(n), s = 1.6, vp = pg.getViewport({ scale: s });
      const c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height; const x = c.getContext('2d');
      await pg.render({ canvasContext: x, viewport: vp }).promise;
      const col = { pic: '#1a9e3f', tab: '#8a3fd1', eq: '#e07a00' };
      items.forEach((it, i) => { if (it[0] !== n) return; const k = it[5]; x.strokeStyle = col[k] || '#1f5fd6'; x.lineWidth = col[k] ? 3 : 1.5; x.strokeRect(it[1] * s, it[2] * s, (it[3] - it[1]) * s, (it[4] - it[2]) * s); x.fillStyle = x.strokeStyle; x.font = 'bold 13px sans-serif'; x.fillText(`${i} ${k}${it[6] || ''}`, Math.max(0, it[1] * s - 2), Math.max(12, it[2] * s - 3)); });
      out.push([n, c.toDataURL('image/png')]);
    }
    return out;
  }, { items: map.items });
  for (const [n, url] of shots) writeFileSync(join(dir, `page-${String(n).padStart(2, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
  await browser.close();
  console.log(`review: ${shots.length} pages + items.txt in ${dir}`);
}
await doc.destroy();
