// Your Handbook PDF (admin request, 16 Dec 2026): a companion book (subject.json → handbook) follows a reference
// handbook chapter by chapter. The admin adds his own copy of that handbook as a PDF; it is kept on this device only
// (IndexedDB "ng-handbook"), never uploaded, synced or read by anything but pdf.js on this phone.
// Chapters are found by title: first in the PDF's bookmarks (outline), else by scanning the top of each page for
// "CHAPTER <n>". No text of the handbook is stored: only the page where each of our chapters starts.
// Reading a chapter as text (…/<chapter>/book, Niyaz 18 Dec 2026): the chapter's pages are read with pdf.js on this
// phone each time it opens and reflowed like an NCERT book; the text stays in memory only, never in storage.
import { pdfjs } from './books.js';
import { readPages } from './bookflow.js';

const DB = 'ng-handbook';
let dbP;
function db() {
  return dbP ||= new Promise((ok, fail) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => { if (!r.result.objectStoreNames.contains('files')) r.result.createObjectStore('files', { keyPath: 'id' }); };
    r.onsuccess = () => ok(r.result);
    r.onerror = () => { dbP = null; fail(r.error); };
  });
}
const req = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
async function put(rec) {
  const d = await db();
  return new Promise((ok, fail) => { const t = d.transaction('files', 'readwrite'); t.objectStore('files').put(rec); t.oncomplete = () => ok(rec); t.onerror = () => fail(t.error); t.onabort = () => fail(t.error || new Error('Storage is full')); });
}

export const handbook = {
  /** The saved handbook of a companion subject (with its blob), or null. */
  async get(subId) { try { const d = await db(); return (await req(d.transaction('files').objectStore('files').get(subId))) || null; } catch { return null; } },
  async save(rec) { try { await navigator.storage?.persist?.(); } catch { /* the browser decides */ } return put(rec); },
  async remove(subId) { const d = await db(); return new Promise((ok, fail) => { const t = d.transaction('files', 'readwrite'); t.objectStore('files').delete(subId); t.oncomplete = () => ok(); t.onerror = () => fail(t.error); }); },
  /** Set one chapter's start page by hand (when the match was wrong or missing). */
  async setStart(subId, chId, page) {
    const rec = await this.get(subId); if (!rec) return null;
    rec.starts[chId] = { page, how: 'hand' };
    return put(rec);
  },
};

/** Open the PDF with pdf.js from a blob URL (a 100+ MB handbook is not copied into memory twice). */
export async function openHandbook(blob) {
  const lib = await pdfjs();
  const url = URL.createObjectURL(blob);
  const doc = await lib.getDocument({ url, isEvalSupported: false, useSystemFonts: true, enableXfa: false }).promise;
  doc.__url = url;
  return doc;
}
export function closeHandbook(doc) { try { URL.revokeObjectURL(doc.__url); doc.destroy(); } catch { /* already closed */ } }

/* ---------- matching our chapters to the PDF ---------- */
export const normTitle = (s) => String(s || '').toLowerCase()
  .replace(/^\s*(chapter|ch\.?)\s*\d+\s*[.:—–-]?\s*/, '').replace(/^\s*\d+\s*[.:—–-]?\s+/, '')
  .replace(/&/g, ' and ').replace(/[—–:,()'’.-]/g, ' ').replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim();
const wordsOf = (s) => new Set(normTitle(s).split(' ').filter((w) => w.length > 2 && !['and', 'the', 'for'].includes(w)));
/** 0…1: how well a found title matches one of ours (shared words over all words). */
export function titleScore(a, b) {
  const A = normTitle(a), B = normTitle(b);
  if (!A || !B) return 0;
  if (A === B) return 1;
  const x = wordsOf(a), y = wordsOf(b); if (!x.size || !y.size) return 0;
  let n = 0; for (const w of x) if (y.has(w)) n++;
  return n / new Set([...x, ...y]).size;
}
const numberIn = (s) => { const m = String(s).match(/^\s*(?:chapter|ch\.?)?\s*(\d{1,2})\b/i); return m ? Number(m[1]) : null; };

/** Bookmarks flattened to [{ title, page }] (two levels deep). */
async function outlineEntries(doc) {
  const out = [];
  let ol = null; try { ol = await doc.getOutline(); } catch { /* none */ }
  const walk = async (items, depth) => {
    for (const it of items || []) {
      let page = null;
      try {
        const dest = typeof it.dest === 'string' ? await doc.getDestination(it.dest) : it.dest;
        if (Array.isArray(dest) && dest[0]) page = typeof dest[0] === 'number' ? dest[0] + 1 : (await doc.getPageIndex(dest[0])) + 1;
      } catch { /* a broken bookmark */ }
      if (page) out.push({ title: it.title, page, depth });
      if (depth < 2) await walk(it.items, depth + 1);
    }
  };
  await walk(ol, 0);
  return out;
}

/** Find where each chapter starts. chapters = [{ id, number, title }]. Returns { starts: { id: { page, how } }, found }. */
export async function findChapters(doc, chapters, onProgress = () => {}) {
  const starts = {};
  const entries = await outlineEntries(doc);
  for (const ch of chapters) {
    let best = null;
    for (const e of entries) {
      const ts = titleScore(e.title, ch.title), num = numberIn(e.title) === ch.number;
      if (ts < 0.6 && !(num && ts >= 0.3)) continue;
      const s = ts + (num ? 0.5 : 0) + (e.depth === 0 ? 0.2 : 0); // a top-level bookmark beats a section of the same name
      if (!best || s > best.s || (s === best.s && e.page < best.page)) best = { s, page: e.page };
    }
    if (best) starts[ch.id] = { page: best.page, how: 'bookmarks' };
  }
  // Few bookmarks matched: look at the top of every page for "CHAPTER <n>" and the title's words.
  if (Object.keys(starts).length < chapters.length / 2) {
    const byNum = new Map(chapters.map((c) => [c.number, c]));
    for (let p = 1; p <= doc.numPages; p++) {
      if (p % 10 === 0) onProgress(p / doc.numPages);
      let top = '';
      try { const page = await doc.getPage(p); const tc = await page.getTextContent(); top = tc.items.slice(0, 40).map((i) => i.str).join(' ').slice(0, 400); page.cleanup(); } catch { continue; }
      const m = top.match(/CHAPTER\s+(\d{1,2})\b/);
      if (!m) continue;
      const ch = byNum.get(Number(m[1]));
      if (!ch || starts[ch.id]) continue;
      if (titleScore(top.slice(m.index, m.index + 160), ch.title) > 0 || wordsOf(ch.title).size === 0) starts[ch.id] = { page: p, how: 'pages' };
    }
  }
  return { starts, found: Object.keys(starts).length };
}

/** A chapter's page range: from its start to the page before the next chapter that starts later. */
export function rangeOf(rec, chapters, chId) {
  const s = rec?.starts?.[chId]?.page; if (!s) return null;
  const later = chapters.map((c) => rec.starts[c.id]?.page).filter((p) => p && p > s);
  return { start: s, end: later.length ? Math.min(...later) - 1 : rec.pages };
}

/* ---------- one open handbook, shared by the page list and the reader ---------- */
let open = null; // { key, doc }
const texts = new Map(); // "<added>:<chapter>" → pages, this visit only
export async function handbookDoc(rec) {
  const key = `${rec.id}:${rec.added}`;
  if (open?.key === key) return open.doc;
  if (open) closeHandbook(open.doc);
  texts.clear();
  open = { key, doc: await openHandbook(rec.blob) };
  return open.doc;
}
export function dropHandbookDoc() { if (open) { closeHandbook(open.doc); open = null; } texts.clear(); }

/** One chapter's pages as line segments (for reflow), read on this phone. Returns { doc, range, pages }. */
export async function readChapter(rec, chapters, chId, onProgress) {
  const range = rangeOf(rec, chapters, chId); if (!range) return null;
  const doc = await handbookDoc(rec);
  const key = `${rec.added}:${chId}:${range.start}-${range.end}`;
  if (!texts.has(key)) texts.set(key, await readPages(await pdfjs(), doc, onProgress, { from: range.start, to: Math.min(range.end, doc.numPages) }));
  return { doc, range, pages: texts.get(key) };
}
