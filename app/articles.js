// My articles (admin only, #/articles): the admin pastes a link, the 4-hourly run writes our own notes on the article,
// and a tap opens the original live in the reader (app/article-live.js). The repo and the site are public, so links and
// notes live only in Supabase (supabase/migrations/016_articles.sql, admin-only rows), never in a file here; the article
// itself is stored nowhere. On the local test server the list stays on this device so the screens can be checked.
import { store } from './store.js';
import { db, enabled } from './db.js';

export const canSee = () => (store.get('session', null) || {}).role === 'admin';

const LOCAL = 'articles.local';
const isMissing = (e) => /PGRST20[25]|42P01|42883|could not find the (table|function)/i.test(`${e?.code || ''} ${e?.message || ''}`);
const COLS = 'id, url, title, note, status, site, author, published, result, created_at, done_at';

/** What was pasted: the first link in it, and any words around it as the title (a phone's Share gives "Headline https://…"). */
export function readPaste(text) {
  const m = String(text || '').match(/https?:\/\/[^\s<>"]+/i);
  if (!m) return null;
  const url = m[0].replace(/[).,;'\]]+$/, '').replace(/^http:/i, 'https:');
  try { new URL(url); } catch { return null; }
  const title = text.replace(m[0], ' ').replace(/\s+/g, ' ').trim().replace(/^["“]|["”]$/g, '').slice(0, 300);
  return { url, title };
}
export const hostOf = (url) => { try { return new URL(url).hostname.replace(/^www\./, ''); } catch { return ''; } };

/** Every article, newest first, without the notes: { rows, missing } (missing = 016 has not been run yet). */
export async function list() {
  if (!(await enabled())) return { rows: store.get(LOCAL, []), local: true };
  const c = await db();
  const { data, error } = await c.from('articles').select(COLS).order('created_at', { ascending: false }).limit(500);
  if (error) { if (isMissing(error)) return { rows: [], missing: true }; throw error; }
  return { rows: data || [] };
}

/** One article with its notes, or null. */
export async function get(id) {
  if (!(await enabled())) return store.get(LOCAL, []).find((a) => a.id === id) || null;
  if (!/^[0-9a-f-]{36}$/i.test(id)) return null;
  const c = await db();
  const { data, error } = await c.from('articles').select('*').eq('id', id).maybeSingle();
  if (error) throw error;
  return data;
}

/** Add a link. Returns false when it is already in the list. */
export async function add({ url, title, note = '' }) {
  const row = { url, title: title || '', note: String(note).trim().slice(0, 500) };
  if (!(await enabled())) {
    const all = store.get(LOCAL, []);
    if (all.some((a) => a.url === url)) return false;
    store.set(LOCAL, [{ id: crypto.randomUUID(), status: 'open', site: '', author: '', published: '', body: '', result: '', ...row, created_at: new Date().toISOString() }, ...all]);
    return true;
  }
  const c = await db();
  const { error } = await c.from('articles').insert(row);
  if (error?.code === '23505') return false;
  if (error) throw error;
  return true;
}

export async function update(id, patch) {
  if (!(await enabled())) { store.set(LOCAL, store.get(LOCAL, []).map((a) => (a.id === id ? { ...a, ...patch } : a))); return; }
  const c = await db();
  const { error } = await c.from('articles').update(patch).eq('id', id);
  if (error) throw error;
}

export async function remove(id) {
  if (!(await enabled())) { store.set(LOCAL, store.get(LOCAL, []).filter((a) => a.id !== id)); return; }
  const c = await db();
  const { error } = await c.from('articles').delete().eq('id', id);
  if (error) throw error;
}

/** The article's page as it is on its own site right now (HTML text). Throws a line fit for the reader. */
export async function livePage(url) {
  if (!(await enabled())) { // local test server: only pages it serves itself
    const r = await fetch(store.get('articles.testpage', '')); return r.text();
  }
  if (!navigator.onLine) throw new Error('You are offline. The original needs the internet.');
  const c = await db();
  const { data, error } = await c.rpc('article_page', { p_url: url });
  if (error) {
    console.warn('article_page', error);
    if (isMissing(error) || /http_(get|set_curlopt)/i.test(error.message || '')) throw new Error('Live reading needs the database step 016_articles.sql.');
    throw new Error(/timeout|timed out/i.test(error.message || '') ? 'The website took too long to answer.' : 'The website could not be reached from here.');
  }
  if (!data || data.status >= 400) throw new Error(`The website does not let ng open this page (it answered ${data?.status || 'nothing'}).`);
  if (!data.html) throw new Error('This link is not a web page with text (perhaps a PDF or a video).');
  return data.html;
}
