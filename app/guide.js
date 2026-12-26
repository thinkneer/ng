// The private guide (admin only, #/guide). The repo and the site are public, so this file holds no word of what the guide
// says: its pages, the admin's questions and the answers live only in Supabase (supabase/migrations/018_private_notes.sql,
// admin-only rows). Nothing is kept on the phone. The local test server uses invented rows on the device.
import { store } from './store.js';
import { db, enabled } from './db.js';

export const canSee = () => (store.get('session', null) || {}).role === 'admin';

const LOCAL = 'guide.local';
const isMissing = (e) => /PGRST20[245]|42P01|could not find the table/i.test(`${e?.code || ''} ${e?.message || ''}`);

/** The pages in reading order and the admin's questions, newest first: { pages, asks, missing } (missing = 018 has not been run yet). */
export async function load() {
  let rows;
  if (!(await enabled())) rows = store.get(LOCAL, []);
  else {
    const { data, error } = await (await db()).from('private_notes').select('id, kind, slug, section, sort, title, line, art, ask, about, body, status, created_at');
    if (error) { if (isMissing(error)) return { pages: [], asks: [], missing: true }; throw error; }
    rows = data || [];
  }
  return {
    pages: rows.filter((r) => r.kind === 'page').sort((a, b) => a.sort - b.sort),
    asks: rows.filter((r) => r.kind === 'ask').sort((a, b) => String(b.created_at).localeCompare(String(a.created_at))),
  };
}

export async function ask(text, about = '') {
  const row = { kind: 'ask', ask: text.trim().slice(0, 2000), about };
  if (!(await enabled())) { store.set(LOCAL, [...store.get(LOCAL, []), { id: crypto.randomUUID(), status: 'open', body: '', ...row, created_at: new Date().toISOString() }]); return; }
  const { error } = await (await db()).from('private_notes').insert(row);
  if (error) throw error;
}

export async function remove(id) {
  if (!(await enabled())) { store.set(LOCAL, store.get(LOCAL, []).filter((r) => r.id !== id)); return; }
  const { error } = await (await db()).from('private_notes').delete().eq('id', id).eq('kind', 'ask');
  if (error) throw error;
}
