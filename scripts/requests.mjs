#!/usr/bin/env node
// Read and request (CLAUDE.md §6a): the scheduled run's only door to the admin's requests in Supabase.
//   node scripts/requests.mjs open                     → the open requests, oldest first (JSON); "[]" = nothing to build
//   node scripts/requests.mjs progress <id> "<line>"   → a request too big for one run: how far this run got (stays open)
//   node scripts/requests.mjs done <id> "<line>"       → after the PR is merged: what was built (≤ 300 characters, with its app route)
// The run key is read from $NG_RUN_KEY or the file named by $NG_RUN_KEY_FILE (default /mnt/project-files/requests/run-key.txt,
// the project's private folder). It is never committed: only its SHA-256 is in supabase/migrations/015_requests.sql.
// Needs the Supabase host in the cloud environment's allowed hosts. Exit code 2 = cannot reach the requests (say so, build nothing).
import { readFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const cfg = JSON.parse(readFileSync(join(ROOT, 'data', 'supabase.json'), 'utf8'));
const keyFile = process.env.NG_RUN_KEY_FILE || '/mnt/project-files/requests/run-key.txt';
const key = (process.env.NG_RUN_KEY || (existsSync(keyFile) ? readFileSync(keyFile, 'utf8') : '')).trim();
const [cmd, id, line = ''] = process.argv.slice(2);

async function rpc(name, body) {
  const r = await fetch(`${cfg.url}/rest/v1/rpc/${name}`, {
    method: 'POST',
    headers: { apikey: cfg.key, Authorization: `Bearer ${cfg.key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  const text = await r.text();
  if (!r.ok) throw new Error(`${r.status} ${text.slice(0, 300)}`);
  return text ? JSON.parse(text) : null;
}

try {
  if (!key) throw new Error(`no run key (set NG_RUN_KEY or put it in ${keyFile})`);
  if (cmd === 'open') {
    const rows = await rpc('requests_for_run', { p_key: key });
    console.log(JSON.stringify(rows, null, 2));
  } else if (cmd === 'done' || cmd === 'progress') {
    if (!/^[0-9a-f-]{36}$/i.test(id || '') || !line.trim()) throw new Error(`usage: ${cmd} <request id> "<one line>"`);
    const ok = await rpc(cmd === 'done' ? 'request_done_by_run' : 'request_progress_by_run', { p_key: key, p_id: id, p_result: line.slice(0, 300) });
    console.log(ok ? `${cmd}: ${id}` : `not open (already done or cancelled): ${id}`);
  } else {
    console.log('usage: node scripts/requests.mjs open | progress <id> "<line>" | done <id> "<line>"');
    process.exit(1);
  }
} catch (e) {
  console.error(`requests: ${e.cause?.code || ''} ${e.message}`.trim());
  console.error('Cannot reach the requests. Build nothing; say why in the run summary.');
  process.exit(2);
}
