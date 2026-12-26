// The private guide (#/guide: the admin, and the member or two the admin lets read its pages). The repo and the site are public, so this file holds no word of what the guide
// says: its pages, the admin's questions and the answers live only in Supabase (supabase/migrations/018_private_notes.sql,
// admin-only rows; 019_private_readers.sql, who else may read the pages). Nothing is kept on the phone. The local test server uses invented rows on the device.
import { store } from './store.js';
import { db, enabled } from './db.js';

export const canSee = () => (store.get('session', null) || {}).role === 'admin';

/** May this member read the pages? Asked once per visit; no, whenever it cannot be asked. */
let asked = null;
export async function mayRead() {
  if (canSee()) return true;
  if (!(await enabled())) return !!store.get('guide.reader', false);
  const id = store.get('session', null)?.id || '';
  if (asked?.id !== id) asked = { id, ok: (async () => {
    const { data, error } = await (await db()).rpc('reads_private');
    if (error) throw error;
    return data === true;
  })().catch(() => { asked = null; return false; }) };
  return asked.ok;
}

/** For the admin: { members: approved members with reads: true/false }, or { missing } before 019 is run. */
export async function readers() {
  if (!(await enabled())) { const on = store.get('guide.readers', []); return { members: ['asha', 'ravi'].map((n) => ({ id: n, nickname: n, reads: on.includes(n) })) }; }
  const c = await db();
  const [r, m] = await Promise.all([c.from('private_readers').select('user_id'), c.from('members').select('id, nickname, role').order('nickname')]);
  if (r.error) { if (isMissing(r.error)) return { missing: true, members: [] }; throw r.error; }
  if (m.error) throw m.error;
  const on = new Set(r.data.map((x) => x.user_id));
  return { members: m.data.filter((x) => x.role !== 'admin').map((x) => ({ ...x, reads: on.has(x.id) })) };
}
export async function setReader(id, reads) {
  if (!(await enabled())) { store.set('guide.readers', [...store.get('guide.readers', []).filter((x) => x !== id), ...(reads ? [id] : [])]); return; }
  const t = (await db()).from('private_readers');
  const { error } = reads ? await t.insert({ user_id: id }) : await t.delete().eq('user_id', id);
  if (error && error.code !== '23505') throw error;
}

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
  if (!canSee()) rows = rows.filter((r) => r.kind === 'page'); // the database sends a reader nothing else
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
