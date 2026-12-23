#!/usr/bin/env node
// Tests of the article clean-up (app/article-live.js) in a real browser: node tests/article-live.mjs
// Every page here is invented: never paste a real article into this file (the repo is public; status/articles.md).
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

/** Clean pages with the app's own code. Each result also lists the longer texts that were dropped. */
export async function clean(pages) {
  const { chromium } = createRequire(import.meta.url)('playwright');
  const src = readFileSync(new URL('../app/article-live.js', import.meta.url), 'utf8');
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.route('**/*', (r) => r.abort()); // nothing of the page is loaded
    return await page.evaluate(async ([code, list]) => {
      const { extract } = await import(URL.createObjectURL(new Blob([code], { type: 'text/javascript' })));
      const flat = (s) => String(s || '').replace(/[\s\u00a0]+/g, ' ').trim();
      return list.map((html) => {
        const x = extract(html), kept = x.blocks.map((b) => b.t).join(' ');
        const doc = new DOMParser().parseFromString(html, 'text/html');
        doc.querySelectorAll('script, style, noscript, template').forEach((e) => e.remove());
        const dropped = [...doc.querySelectorAll('p, li, h2, h3, blockquote, figcaption, div, td')].filter((e) => !e.querySelector('p, li, div, table')).map((e) => flat(e.textContent)).filter((t) => t.split(' ').length >= 12 && !kept.includes(t));
        return { ...x, dropped: [...new Set(dropped)] };
      });
    }, [src, pages]);
  } finally { await browser.close(); }
}

const LINE = 'The river rose again this year, and the town <a href="/x">moved its market</a> to higher ground before the water came.';
const shape = (wrap, { ld = '', head = '' } = {}) => `<html><head><title>x</title><meta property="og:title" content="A river town learns to live with floods"><meta property="og:site_name" content="Example Daily">${head}
<script type="application/ld+json">{"@graph":[{"@type":"NewsArticle","author":[{"name":"A Writer"}],"datePublished":"2026-12-01T10:00:00Z"${ld}}]}</script></head><body>
<nav><p>Home menu politics sport world business opinion and many more things here</p></nav>
<div class="post"><div class="content">${Array.from({ length: 14 }, (_, i) => wrap(`Paragraph ${i}. ${LINE}`) + (i === 3 ? '<h2>What changed</h2><p><a href="/y">Also read: another story about rivers and floods here</a></p><blockquote><p>We stopped fighting the water.</p></blockquote>' : '')).join('')}</div></div>
<div class="comments"><p>COMMENT from a reader, with many many words in it, longer than most of the lines above it.</p></div><footer><p>Footer line about copyright and terms and other things nobody reads</p></footer></body></html>`;
const good = (x) => x.title === 'A river town learns to live with floods' && x.author === 'A Writer' && x.published === '2026-12-01' && x.site === 'Example Daily' && !x.paid
  && x.blocks.filter((b) => b.t.startsWith('Paragraph')).length === 14 && x.blocks.some((b) => b.k === 'h2') && x.blocks.filter((b) => /stopped fighting/.test(b.t)).length === 1
  && !/COMMENT|Footer|menu|Also read/.test(x.blocks.map((b) => b.t).join(' '));
const CASES = [
  ['paragraphs in <p>', shape((t) => `<p>${t}</p>`), good],
  ['paragraphs as bare <div>s', shape((t) => `<div>${t}</div>`), good],
  ['the opening in a box before the text, writer only in the page data, site name in the title',
    shape((t) => `<p>${t}</p>`).replace('"NewsArticle"', '"WebPage"').replace('live with floods">', 'live with floods | Example Daily">')
      .replace('<div class="content">', `<div class="intro"><p><p>Opening. ${LINE} Nobody had asked for it, and nobody wanted to go back.</p><div>Published on 1 December 2026 at 10:00 am by A Writer, updated on 2 December 2026 at 11:30 am, checked by An Editor of the desk, reading time 3 minutes</div><p>Share this story</p><button>Show full article</button></div><div class="content">`),
    (x) => good(x) && x.blocks[0].t.startsWith('Opening.') && !/Share this|Show full|reading time/.test(x.blocks.map((b) => b.t).join(' '))],
  ['a paid article is marked paid', shape((t) => `<p>${t}</p>`, { ld: ',"isAccessibleForFree":"False"' }), (x) => x.paid],
  ['a "checking your browser" page has no article', '<title>Just a moment...</title><p>Checking your browser before you go on</p>', (x) => x.words < 120],
];
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const out = await clean(CASES.map((c) => c[1]));
  let bad = 0;
  CASES.forEach(([name, , ok], i) => { const pass = ok(out[i]); if (!pass) { bad++; console.log(out[i]); } console.log(`${pass ? 'ok  ' : 'FAIL'} ${name}`); });
  process.exit(bad ? 1 : 0);
}
