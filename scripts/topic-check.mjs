#!/usr/bin/env node
// Daily read: is every article under the right topic? (Niyaz, 23 Dec 2026; rules in status/daily-read.md)
//   node scripts/topic-check.mjs       → every article under its topic, then the new or changed ones to read again
//   node scripts/topic-check.mjs link <id> <topic>  → move one of the admin's pasted links (private: Supabase only, never a file)
//   node scripts/topic-check.mjs ok    → after reading them and fixing data/daily-read.json: mark them all as checked
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { rpc, key } from './requests.mjs';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), FILE = join(ROOT, 'data', 'daily-read.json');
const d = JSON.parse(readFileSync(FILE, 'utf8'));
const parts = Object.fromEntries(d.works.map((w) => [w, readFileSync(join(ROOT, 'content', 'library', w, 'fulltext.md'), 'utf8').split(/^## /m).slice(1)]));
const sum = (p) => createHash('sha256').update(parts[p.work]?.[p.n - 1] || '').digest('hex').slice(0, 10);

if (process.argv[2] === 'link') {
  const [id, topic] = process.argv.slice(3);
  if (!d.topics.some((t) => t.id === topic)) { console.error(`no topic "${topic}": ${d.topics.map((t) => t.id).join(', ')}`); process.exit(1); }
  console.log(await rpc('article_topic_by_run', { p_key: key, p_id: id, p_topic: topic }) ? 'moved' : 'not moved: its topic was chosen by hand, or the link is gone');
} else if (process.argv[2] === 'ok') {
  for (const p of d.pieces) p.checked = sum(p);
  const rows = (a) => a.map((x) => `  ${JSON.stringify(x).replace(/":/g, '": ').replace(/,"/g, ', "')}`).join(',\n');
  writeFileSync(FILE, `{\n "topics": [\n${rows(d.topics)}\n ],\n "works": [${d.works.map((w) => JSON.stringify(w)).join(', ')}],\n "pieces": [\n${rows(d.pieces)}\n ]\n}\n`);
  console.log(`checked: ${d.pieces.length} articles`);
} else {
  for (const t of d.topics) console.log(`${t.name} (${t.id}): ${d.pieces.filter((p) => p.topic === t.id).map((p) => `${p.title}${p.fixed ? ' [set by Niyaz]' : ''}`).join(' · ') || 'EMPTY'}`);
  const missing = d.works.flatMap((w) => parts[w].map((s, i) => ({ w, n: i + 1, title: s.split('\n')[0].trim() })).filter((s) => !d.pieces.some((p) => p.work === s.w && p.n === s.n)));
  const changed = d.pieces.filter((p) => p.checked !== sum(p));
  for (const m of missing) console.log(`NO TOPIC YET: ${m.w} ${m.n} "${m.title}"`);
  for (const p of changed) console.log(`READ AGAIN: ${p.work} ${p.n} "${p.title}" (now: ${p.topic}${p.fixed ? ', set by Niyaz: never move' : ''})`);
  if (!missing.length && !changed.length) console.log('Nothing new or changed.');
  // the admin's pasted links: titles and text are private, so never copy them into a file, a commit or a message
  const links = await rpc('article_topics_for_run', { p_key: key }).catch((e) => { console.log(/PGRST202/.test(e.message) ? 'Pasted links: 017_article_topics.sql has not been run yet.' : `Pasted links: not reachable (${e.message.slice(0, 80)}).`); return []; });
  for (const a of links) console.log(`LINK ${a.id} [${a.topic || 'no topic'}${a.fixed ? ', set by hand' : ''}] ${a.title}${a.topic ? '' : `\n     ${a.start}`}`);
}
