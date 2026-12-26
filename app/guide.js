// The private guide (#/guide: the admin, and the member or two the admin lets read its pages). The repo and the site are public, so this file holds no word of what the guide
// says: its pages, the admin's questions and the answers live only in Supabase (supabase/migrations/018_private_notes.sql,
// admin-only rows; 019_private_readers.sql, who else may read the pages). Only the guide's title is kept on the phone, for its door on Home. The local test server uses invented rows on the device.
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
  const all = rows.filter((r) => r.kind === 'page').sort((a, b) => a.sort - b.sort), said = rows.filter((r) => r.kind === 'ask');
  keepName(all.find((r) => r.slug === 'home')?.section);
  return {
    pages: all.filter((r) => r.slug !== 'day'),
    // the taps offered in the day's note, written in the guide's own page 'day': one line a row, "Label: one | two | three"
    taps: (all.find((r) => r.slug === 'day')?.body || '').split('\n').map((l) => l.match(/^([^:]+):\s*(.+\|.+)$/)).filter(Boolean).map((m) => ({ label: m[1].trim(), options: m[2].split('|').map((o) => o.trim()).filter(Boolean) })),
    asks: said.filter((r) => !isDay(r)).sort((a, b) => String(b.created_at).localeCompare(String(a.created_at))),
    days: said.filter(isDay).map((r) => ({ ...r, date: r.about.slice(4) })).sort((a, b) => b.date.localeCompare(a.date)),
  };
}

// The guide's own title is the 'section' of its front page, so it too stays out of the repo.
const NAME = 'guide.name';
const keepName = (n) => { if (n) store.set(NAME, n); return n || guideName(); };
export const guideName = () => store.get(NAME, '') || 'Private guide';
/** The title as it is now (Home shows the kept one first). */
export async function freshName() {
  if (!(await enabled())) return keepName(store.get(LOCAL, []).find((r) => r.slug === 'home')?.section);
  const { data } = await (await db()).from('private_notes').select('section').eq('slug', 'home').maybeSingle();
  return keepName(data?.section);
}

// The day's note: one row a date (kind 'ask', about 'day:YYYY-MM-DD'), so readers never get it. Saving again changes that
// day's row and opens it for the next run, whose answer is the guide's "Next steps".
const isDay = (r) => /^day:\d{4}-\d\d-\d\d$/.test(r.about || '');
export async function saveDay(date, text) {
  const about = `day:${date}`, row = { ask: text.trim().slice(0, 2000), status: 'open' };
  if (!(await enabled())) {
    const rows = store.get(LOCAL, []), old = rows.find((r) => r.about === about);
    if (old) store.set(LOCAL, rows.map((r) => (r === old ? { ...r, ...row } : r))); else await ask(text, about);
    return;
  }
  const { data, error } = await (await db()).from('private_notes').update(row).eq('kind', 'ask').eq('about', about).select('id');
  if (error) throw error;
  if (!data.length) await ask(text, about);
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
