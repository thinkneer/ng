#!/usr/bin/env node
// Read and request (CLAUDE.md §6a): the scheduled run's only door to the admin's requests in Supabase.
//   node scripts/requests.mjs open                     → the open requests, oldest first (JSON); "[]" = nothing to build
//   node scripts/requests.mjs progress <id> "<line>"   → a request too big for one run: how far this run got (stays open)
//   node scripts/requests.mjs article-text <id>        → the saved text of a pasted link (rows with "saved": true)
//   node scripts/requests.mjs article <id> <notes.md>  → save our notes on a pasted link (status/articles.md); marks it done
//   node scripts/requests.mjs article-fail <id> "<why>" → the article could not be read: nothing written, the reason shown
//   node scripts/requests.mjs done <id> "<line>"       → after the PR is merged: what was built (≤ 300 characters, with its app route)
// The run key is read from $NG_RUN_KEY or the file named by $NG_RUN_KEY_FILE (default /mnt/project-files/requests/run-key.txt,
// the project's private folder). It is never committed: only its SHA-256 is in supabase/migrations/015_requests.sql.
// Needs the Supabase host in the cloud environment's allowed hosts. Exit code 2 = cannot reach the requests (say so, build nothing).
import { readFileSync, existsSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const cfg = JSON.parse(readFileSync(join(ROOT, 'data', 'supabase.json'), 'utf8'));
const keyFile = process.env.NG_RUN_KEY_FILE || '/mnt/project-files/requests/run-key.txt';
export const key = (process.env.NG_RUN_KEY || (existsSync(keyFile) ? readFileSync(keyFile, 'utf8') : '')).trim();
const [cmd, id, line = ''] = process.argv.slice(2);

export async function rpc(name, body) {
  const r = await fetch(`${cfg.url}/rest/v1/rpc/${name}`, {
    method: 'POST',
    headers: { apikey: cfg.key, Authorization: `Bearer ${cfg.key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  const text = await r.text();
  if (!r.ok) throw new Error(`${r.status} ${text.slice(0, 300)}`);
  return text ? JSON.parse(text) : null;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) try {
  if (!key) throw new Error(`no run key (set NG_RUN_KEY or put it in ${keyFile})`);
  if (cmd === 'open') {
    const rows = await rpc('requests_for_run', { p_key: key });
    // pasted links (migration 016, status/articles.md); before 016 is run there are simply none
    const links = await rpc('articles_for_run', { p_key: key }).catch((e) => { if (/PGRST202/.test(e.message)) return []; throw e; });
    console.log(JSON.stringify([...rows, ...links.map(({ page, ...a }) => ({ ...a, saved: !!page }))].sort((a, b) => a.created_at.localeCompare(b.created_at)), null, 2));
  } else if (cmd === 'article-text') {
    const p = (await rpc('articles_for_run', { p_key: key })).find((a) => a.id === id)?.page;
    if (!p) throw new Error(`no saved text for ${id}`);
    console.log([p.title, [p.author, p.site, p.published].filter(Boolean).join(' · '), ...p.blocks.map((b) => (/^h/.test(b.k) ? `## ${b.t}` : b.t))].join('\n\n'));
  } else if (cmd === 'article' || cmd === 'article-fail') {
    if (!/^[0-9a-f-]{36}$/i.test(id || '') || !line.trim()) throw new Error(`usage: article <id> <notes.md> | article-fail <id> "<why>"`);
    let art = { result: line.slice(0, 300) };
    if (cmd === 'article') {
      if (!relative(ROOT, resolve(line)).startsWith('..')) throw new Error('keep the notes file outside the repo (it is public), e.g. in /tmp');
      const m = readFileSync(line, 'utf8').match(/^---\n([\s\S]*?)\n---\n([\s\S]+)$/);
      if (!m) throw new Error('the notes file starts with --- title / site / author / published --- (status/articles.md)');
      art = { ...Object.fromEntries(m[1].split('\n').map((l) => [l.slice(0, l.indexOf(':')).trim(), l.slice(l.indexOf(':') + 1).trim()])), body: m[2].trim() };
      for (const k of ['title', 'site', 'published']) if (!art[k]) throw new Error(`the notes file has no "${k}:"`);
    }
    const ok = await rpc('article_save_by_run', { p_key: key, p_id: id, p_article: art });
    console.log(ok ? `${cmd}: ${id}` : `not open (already done or removed): ${id}`);
  } else if (cmd === 'done' || cmd === 'progress') {
    if (!/^[0-9a-f-]{36}$/i.test(id || '') || !line.trim()) throw new Error(`usage: ${cmd} <request id> "<one line>"`);
    const ok = await rpc(cmd === 'done' ? 'request_done_by_run' : 'request_progress_by_run', { p_key: key, p_id: id, p_result: line.slice(0, 300) });
    console.log(ok ? `${cmd}: ${id}` : `not open (already done or cancelled): ${id}`);
  } else {
    console.log('usage: node scripts/requests.mjs open | progress <id> "<line>" | done <id> "<line>" | article-text <id> | article <id> <notes.md> | article-fail <id> "<why>"');
    process.exit(1);
  }
} catch (e) {
  console.error(`requests: ${e.cause?.code || ''} ${e.message}`.trim());
  console.error('Cannot reach the requests. Build nothing; say why in the run summary.');
  process.exit(2);
}
