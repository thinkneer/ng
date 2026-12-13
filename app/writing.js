// The admin's private writing space (#/write): books, chapters, a story bible and quick ideas.
// Local-first: every keystroke is saved on this phone at once (localStorage), then pushed to Supabase
// (supabase/migrations/014_writing.sql: owner-only, admin-only rows) a moment later, so writing works offline and on
// the go. Opening the space pulls the latest from the account and merges by updated_at (the newer copy of a piece wins;
// a piece edited here and not yet sent always wins). Nothing written here ever goes into the repo or a site file.
// Without a database (local test server) it simply stays on the device.
import { store } from './store.js';
import { db, enabled } from './db.js';

const STATUSES = ['idea', 'outline', 'draft', 'revised', 'done'];
export const STATUS = { idea: 'Idea', outline: 'Planned', draft: 'Drafted', revised: 'Revised', done: 'Done' };
export const statusRank = (s) => Math.max(0, STATUSES.indexOf(s));
export { STATUSES };

/** Only the admin (or the local test member) sees the writing space. */
export function canWrite() {
  const s = store.get('session', null) || {};
  return s.role === 'admin';
}

const key = () => { const s = store.get('session', null) || {}; return `write.${s.uid || s.nickname || 'me'}`; };
const blank = () => ({ books: {}, pieces: {}, dirty: {}, pulled: 0 });
let state = null;
const load = () => (state ||= { ...blank(), ...store.get(key(), {}) });
const save = () => store.set(key(), state);
export const now = () => new Date().toISOString();
export const newId = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, () => ((Math.random() * 16) | 0).toString(16)));

/* ---------- reading ---------- */
export function books() { return Object.values(load().books).filter((b) => !b.deleted).sort((a, b) => a.created_at.localeCompare(b.created_at)); }
export function book(id) { const b = load().books[id]; return b && !b.deleted ? b : null; }
export function piece(id) { const p = load().pieces[id]; return p && !p.deleted ? p : null; }
export function pieces(bookId, kind) {
  return Object.values(load().pieces).filter((p) => p.book_id === bookId && !p.deleted && (!kind || p.kind === kind))
    .sort((a, b) => a.position - b.position || a.created_at.localeCompare(b.created_at));
}
export const chapters = (bookId) => pieces(bookId, 'chapter');
export const ideas = (bookId) => pieces(bookId, 'idea');
export const bible = (bookId) => pieces(bookId, 'bible');
export const words = (s) => (String(s || '').match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu) || []).length;
export const bookWords = (bookId) => chapters(bookId).reduce((n, c) => n + words(c.body), 0);

/* ---------- writing ---------- */
const listeners = new Set();
export function onSync(fn) { listeners.add(fn); return () => listeners.delete(fn); }
let status = 'saved'; // saved | waiting | sending | offline | setup | local
const setStatus = (s, detail) => { status = s; for (const fn of listeners) fn(s, detail); };
export const syncStatus = () => status;

export function putBook(b) {
  const st = load();
  const row = { goal_words: 60000, daily_words: 400, subtitle: '', premise: '', ending: '', log: {}, deleted: false, created_at: now(), ...st.books[b.id], ...b, updated_at: now() };
  st.books[row.id] = row; st.dirty[row.id] = 'b'; save(); schedule();
  return row;
}
export function putPiece(p) {
  const st = load();
  const prev = st.pieces[p.id];
  const before = (prev?.kind || p.kind) === 'chapter' && p.body !== undefined && prev?.body !== p.body ? bookWords(prev?.book_id || p.book_id) : null;
  const row = { category: '', part: '', parent: null, title: '', plan: '', body: '', status: 'idea', position: Date.now(), deleted: false, created_at: now(), ...prev, ...p, updated_at: now() };
  st.pieces[row.id] = row; st.dirty[row.id] = 'p'; save(); schedule();
  if (before != null) logWords(row.book_id, before);
  return row;
}
export const removePiece = (id) => { const p = load().pieces[id]; if (p) putPiece({ ...p, deleted: true }); };

/** Daily word log on the book: { 'YYYY-MM-DD': total words at the end of that day }. */
const dayKey = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
function logWords(bookId, before) {
  const b = load().books[bookId]; if (!b) return;
  const log = { ...(b.log || {}) };
  // First edit since the last logged day: remember where the book stood, so today's words count from there.
  if (!Object.keys(log).some((k) => k < dayKey()) && log[dayKey()] == null) { const y = new Date(); y.setDate(y.getDate() - 1); log[dayKey(y)] = before; }
  const total = bookWords(bookId);
  if (log[dayKey()] === total) return;
  log[dayKey()] = total;
  const keys = Object.keys(log).sort(); while (keys.length > 120) delete log[keys.shift()]; // ~4 months is plenty
  putBook({ id: bookId, log });
}
/** Words written today (vs the last day before today), the day streak and the last 14 days. */
export function wordStats(bookId) {
  const b = book(bookId); const log = b?.log || {};
  const total = bookWords(bookId);
  const keys = Object.keys(log).sort();
  const today = dayKey();
  const before = (k) => { let v = null; for (const x of keys) { if (x < k) v = log[x]; else break; } return v; };
  const delta = (k) => { const prev = before(k); return log[k] == null ? 0 : Math.max(0, log[k] - (prev ?? log[k])); };
  // The first day ever logged counts from 0 only if the book started empty that day: unknown, so count 0.
  const days = [];
  for (let i = 13; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); const k = dayKey(d); days.push({ k, n: delta(k) }); }
  let streak = 0;
  for (let i = days.length - 1; i >= 0; i--) { if (days[i].n > 0) streak++; else if (i === days.length - 1) continue; else break; }
  return { total, today: delta(today), streak, days };
}

/* ---------- sync with the account ---------- */
let timer = null;
function schedule() { clearTimeout(timer); setStatus('waiting'); timer = setTimeout(push, 1500); }
const missing = (e) => /PGRST205|42P01|relation .* does not exist|Could not find the table/i.test(`${e?.code} ${e?.message}`);

export async function push() {
  clearTimeout(timer);
  const st = load();
  const ids = Object.keys(st.dirty);
  if (!(await enabled())) { setStatus('local'); return; }
  if (!ids.length) { setStatus('saved'); return; }
  if (!navigator.onLine) { setStatus('offline'); return; }
  const c = await db(); if (!c) { setStatus('local'); return; }
  setStatus('sending');
  const sent = Object.fromEntries(ids.map((id) => [id, (st.books[id] || st.pieces[id])?.updated_at]));
  const strip = ({ owner_id, ...r }) => r; // owner_id is set by the database (auth.uid())
  const bRows = ids.filter((id) => st.dirty[id] === 'b' && st.books[id]).map((id) => strip(st.books[id]));
  const pRows = ids.filter((id) => st.dirty[id] === 'p' && st.pieces[id]).map((id) => strip(st.pieces[id]));
  try {
    if (bRows.length) { const { error } = await c.from('writing_books').upsert(bRows); if (error) throw error; }
    if (pRows.length) { const { error } = await c.from('writing_pieces').upsert(pRows); if (error) throw error; }
    for (const id of ids) { const r = st.books[id] || st.pieces[id]; if (!r || r.updated_at === sent[id]) delete st.dirty[id]; }
    save();
    setStatus(Object.keys(st.dirty).length ? 'waiting' : 'saved');
    if (Object.keys(st.dirty).length) schedule();
  } catch (e) {
    setStatus(missing(e) ? 'setup' : 'offline', e?.message);
  }
}

/** Fetch the account's copy and merge it in. Returns true when anything changed here. */
export async function pull({ force = false } = {}) {
  const st = load();
  if (!(await enabled())) { setStatus('local'); return false; }
  if (!force && Date.now() - (st.pulled || 0) < 20000) return false;
  const c = await db(); if (!c || !navigator.onLine) { setStatus('offline'); return false; }
  try {
    const [b, p] = await Promise.all([c.from('writing_books').select('*'), c.from('writing_pieces').select('*')]);
    if (b.error) throw b.error; if (p.error) throw p.error;
    let changed = false;
    const take = (table, rows) => { for (const r of rows) { const mine = table[r.id]; if (st.dirty[r.id]) continue; if (!mine || r.updated_at > mine.updated_at) { table[r.id] = r; changed = true; } } };
    take(st.books, b.data || []); take(st.pieces, p.data || []);
    st.pulled = Date.now(); save();
    if (Object.keys(st.dirty).length) push(); else setStatus('saved');
    return changed;
  } catch (e) { setStatus(missing(e) ? 'setup' : 'offline', e?.message); return false; }
}

if (typeof window !== 'undefined') {
  addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && state && Object.keys(state.dirty).length) push(); });
  addEventListener('online', () => { if (state && Object.keys(state.dirty).length) push(); });
  addEventListener('ng:auth', () => { state = null; }); // another account on this phone: its own space
}

/* ---------- the whole manuscript as Markdown (download / copy) ---------- */
export function manuscript(bookId) {
  const b = book(bookId); if (!b) return '';
  const out = [`# ${b.title}`, b.subtitle ? `*${b.subtitle}*` : ''].filter(Boolean);
  let part = null, n = 0;
  for (const c of chapters(bookId)) {
    if (c.part && c.part !== part) { part = c.part; out.push(`\n# ${part}`); }
    n++; out.push(`\n## ${n}. ${c.title || 'Untitled chapter'}\n`, c.body.trim());
  }
  return out.join('\n') + '\n';
}
