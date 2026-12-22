#!/usr/bin/env node
// The clean-up check for My articles (status/articles.md): fetch the raw page of a link in the admin's list, clean it with
// the app's own app/article-live.js in a real browser, and print what was kept and which longer texts were dropped.
//   node scripts/article-check.mjs <id> [--save]      --save puts this cleaned copy in the admin's list
// Prints private text: read it, never commit it. Nothing is written to disk.
import { rpc, key } from './requests.mjs';
import { clean } from '../tests/article-live.mjs';

const [id, flag] = process.argv.slice(2);
if (!/^[0-9a-f-]{36}$/i.test(id || '')) { console.log('usage: node scripts/article-check.mjs <id> [--save]'); process.exit(1); }
const raw = await rpc('article_html_for_run', { p_key: key, p_id: id });
if (raw.status >= 400 || !raw.html) { console.log(`The website answered ${raw.status}${raw.html ? '' : ' without a web page'}: read it there. Not a clean-up bug.`); process.exit(0); }
const [x] = await clean([raw.html]);
console.log(JSON.stringify({ title: x.title, author: x.author, site: x.site, published: x.published, paid: x.paid, words: x.words }, null, 1));
console.log('\n=== KEPT ===');
for (const b of x.blocks) console.log(`[${b.k}] ${b.t}`);
console.log('\n=== DROPPED (12 words or more) ===');
for (const t of x.dropped) console.log(`- ${t.slice(0, 200)}`);
if (flag === '--save') {
  if (x.paid || x.words < 120) { console.log('\nNot saved: paid, or no article found.'); process.exit(1); }
  const { title, author, site, published, blocks } = x;
  console.log('\nsaved:', await rpc('article_resave_by_run', { p_key: key, p_id: id, p_page: { title, author, site, published, blocks, from: 'site', saved_at: new Date().toISOString() } }));
}
