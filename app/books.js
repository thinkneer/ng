// My books: a student's own textbook PDFs (NCERT chapters), read inside ng.
// The PDF is opened on the device with pdf.js, its text is reflowed into clean paragraphs and headings, and both
// are kept only on this device (IndexedDB). Nothing is uploaded, synced or shared: the app never sends a byte of it.
// Stores: meta (one per chapter: title, size, link, pdf = the id of its file), text (the PDF's lines with their
// positions, keyed by pdf id) and pdf (the original file, for "see the page"). One NCERT unit PDF can hold several of
// our chapters (a story and a poem): each gets a meta, all share one file.
// Recipes (content/…/<chapter>/book.json, in data/index.json as chapter.book) say where a chapter's text sits in the
// NCERT PDF: no NCERT text, only the file code, pages and short anchors. They are applied when the book opens, so a
// better recipe improves books students already added.
import { data, routeFor } from './data.js';
import { store } from './store.js';
import { classAllowed, subjectAllowed } from './access.js';
import { readPages, reflow, mergeBoxes, pageImages as pageImagesOf, norm, words, slug, notesSections, matchSections, applyMap } from './bookflow.js';

/* ---------- IndexedDB ---------- */
const DB = 'ng-books', STORES = ['meta', 'text', 'pdf'];
let dbP;
function db() {
  return dbP ||= new Promise((ok, fail) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => { for (const s of STORES) if (!r.result.objectStoreNames.contains(s)) r.result.createObjectStore(s, { keyPath: 'id' }); };
    r.onsuccess = () => ok(r.result);
    r.onerror = () => { dbP = null; fail(r.error); };
  });
}
async function tx(stores, mode, fn) {
  const d = await db();
  return new Promise((ok, fail) => {
    const t = d.transaction(stores, mode);
    const out = fn(...stores.map((s) => t.objectStore(s)));
    t.oncomplete = () => ok(out?.result ?? out);
    t.onerror = () => fail(t.error);
    t.onabort = () => fail(t.error || new Error('Storage is full'));
  });
}
const req = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });

export async function sha256(blob) {
  const h = await crypto.subtle.digest('SHA-256', await blob.arrayBuffer());
  return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
export const books = {
  /** All books on this device, newest first (meta only). */
  async list() { try { const d = await db(); return (await req(d.transaction('meta').objectStore('meta').getAll())).sort((a, b) => b.added - a.added); } catch { return []; } },
  async meta(id) { const d = await db(); return req(d.transaction('meta').objectStore('meta').get(id)); },
  /** The PDF's lines ({ pages }) or, for books added before 10 Dec 2026, ready blocks ({ blocks }). */
  async text(meta) { const d = await db(); return (await req(d.transaction('text').objectStore('text').get(meta.pdf || meta.id))) || {}; },
  async pdf(meta) { const d = await db(); return (await req(d.transaction('pdf').objectStore('pdf').get(meta.pdf || meta.id)))?.blob || null; },
  /** The book linked to one of our chapters, if this device has one. */
  async forChapter(subId, chId) { return (await this.list()).find((b) => b.link?.sub === subId && b.link?.ch === chId) || null; },
  /** Save one file and the chapter(s) it holds. metas all carry pdf = pdfId. */
  async save(metas, pdfId, pages, blob) {
    try { await navigator.storage?.persist?.(); } catch { /* ask once; the browser decides */ }
    const sha = await sha256(blob).catch(() => null); if (sha) for (const x of metas) x.sha = sha;
    await tx(STORES, 'readwrite', (m, t, p) => { for (const x of metas) m.put(x); t.put({ id: pdfId, pages }); p.put({ id: pdfId, blob }); });
    return metas;
  },
  /** SHA-256 of the book's file (books added before 11 Dec 2026 get it the first time a layout map needs it). */
  async sha(meta) {
    if (meta.sha) return meta.sha;
    const blob = await this.pdf(meta); if (!blob) return null;
    const sha = await sha256(blob), m = await this.meta(meta.id);
    if (m) { m.sha = sha; await tx(['meta'], 'readwrite', (st) => st.put(m)); }
    meta.sha = sha; return sha;
  },
  async relink(id, link) { const m = await this.meta(id); if (!m) return; m.link = link; await tx(['meta'], 'readwrite', (s) => s.put(m)); return m; },
  /** Remove one chapter's book; the file goes too once no other chapter uses it. */
  async remove(id) {
    const all = await this.list(); const me = all.find((b) => b.id === id); if (!me) return;
    const file = me.pdf || me.id, shared = all.some((b) => b.id !== id && (b.pdf || b.id) === file);
    await tx(STORES, 'readwrite', (m, t, p) => { m.delete(id); if (!shared) { t.delete(file); p.delete(file); } });
  },
};

/** Where a book opens: inside its chapter (…/<chapter>/book) when linked, else #/books/<id>. */
export function bookHref(b, extra) {
  const L = b.link;
  const base = L ? routeFor(L.cls, L.stream, L.sub, L.ch, 'book') : `#/books/${b.id}`;
  return extra != null ? `${base}/${encodeURIComponent(extra)}` : base;
}

/* ---------- pdf.js (vendored, loaded only here) ---------- */
let pdfjsP;
export function pdfjs() {
  return pdfjsP ||= import('../vendor/pdfjs/pdf.min.mjs').then((m) => {
    m.GlobalWorkerOptions.workerSrc = new URL('../vendor/pdfjs/pdf.worker.min.mjs', import.meta.url).href;
    return m;
  }).catch((e) => { pdfjsP = null; throw e; });
}
export async function openPdf(blob) {
  const lib = await pdfjs();
  const bytes = new Uint8Array(await blob.arrayBuffer());
  return lib.getDocument({ data: bytes, isEvalSupported: false, useSystemFonts: true, enableXfa: false }).promise;
}

/* ---------- reading a PDF into blocks ---------- */
// Block kinds: h1 (chapter title) · label ("CHAPTER ONE") · h2 / h3 (sections) · p · small (side notes, footnotes)
//              · eq (a line that is mostly maths) · fig (a figure caption). Each carries p = the page it starts on.
export async function readPdf(file, onProgress) {
  const lib = await pdfjs();
  const doc = await openPdf(file);
  try { return await readPages(lib, doc, onProgress); } finally { doc.destroy(); }
}
export { reflow, mergeBoxes, words, norm, slug, notesSections, matchSections, applyMap };
export const pageImages = async (doc, pageNums) => pageImagesOf(await pdfjs(), doc, pageNums);

/* ---------- which of our chapters is this? ---------- */
// NCERT file names: <class letter><language><subject><part><chapter>.pdf, e.g. leph101 = Class 12 Physics Part 1 Ch 1.
const CLASS_LETTER = { i: '9', j: '10', k: '11', l: '12' };
function classFromName(name) { const c = fileCode(name); return c ? CLASS_LETTER[c[0]] || null : null; }
/** The NCERT file code in a file name ("iebe102 (1).pdf" → "iebe102"), or null. */
export function fileCode(name) { const m = String(name).toLowerCase().match(/(?:^|[^a-z])([a-l][eh][a-z]{2}\d{3})(?![0-9])/); return m ? m[1] : null; }

/** Our chapters this PDF most likely is, best first (at most 6). */
export async function guessChapter(parsed, fileName) {
  const idx = await data.index();
  const head = new Set(words(parsed.blocks.slice(0, 14).map((b) => b.t).join(' ')));
  const title = norm(parsed.title);
  const fileCls = classFromName(fileName);
  const mine = store.settings.class;
  const out = [];
  for (const c of idx.classes) {
    for (const st of c.streams) {
      if (!classAllowed(c.id, st.id)) continue;
      for (const sub of st.subjects) {
        if (sub.status !== 'live' || !subjectAllowed(c.id, st.id, sub.id)) continue;
        for (const u of sub.units) for (const ch of u.chapters) {
          const tw = words(ch.title); if (!tw.length) continue;
          const hit = tw.filter((w) => head.has(w)).length / tw.length;
          let score = hit * 10;
          const nt = norm(ch.title);
          if (title && nt === title) score += 10; else if (title && nt.length > 4 && (title.includes(nt) || nt.includes(title))) score += 5;
          if (parsed.chapterNo && Number(ch.number) === parsed.chapterNo) score += 2;
          if (fileCls && c.id === fileCls) score += 3;
          if (mine && c.id === mine) score += 1.5;
          if (score >= 4) out.push({ score, link: { cls: c.id, stream: st.id, sub: sub.id, ch: ch.id }, cls: c, stream: st, sub, ch, unit: u });
        }
      }
    }
  }
  return out.sort((a, b) => b.score - a.score).slice(0, 6);
}

/** Every chapter the member can open, for the "pick another chapter" list. */
export async function allChapters() {
  const idx = await data.index();
  const out = [];
  for (const c of idx.classes) for (const st of c.streams) {
    if (!classAllowed(c.id, st.id)) continue;
    for (const sub of st.subjects) {
      if (sub.status !== 'live' || !subjectAllowed(c.id, st.id, sub.id)) continue;
      for (const u of sub.units) for (const ch of u.chapters) out.push({ link: { cls: c.id, stream: st.id, sub: sub.id, ch: ch.id }, cls: c, stream: st, sub, ch, unit: u });
    }
  }
  return out;
}

/* ---------- book sections ↔ our notes sections ---------- */
/* ---------- getting a book straight from NCERT ---------- */
// The book comes from NCERT to this phone; ng never stores or serves it. A share between members carries only the
// file code (book_shares, migration 012): each phone fetches its own copy from ncert.nic.in.
export const ncertPdfUrl = (code) => `https://ncert.nic.in/textbook/pdf/${code}.pdf`;
const DIRECT = 'ng.ncert.direct';
/** false once NCERT's site has refused a direct fetch (asked again after a week). */
export function ncertDirect() {
  try { const v = JSON.parse(localStorage.getItem(DIRECT) || 'null'); return !(v && v.ok === false && Date.now() - v.at < 7 * 864e5); } catch { return true; }
}
/** Fetch one NCERT chapter PDF on this phone. Throws { blocked: true } when the site does not allow it. */
export async function fetchNcert(code, onProgress) {
  const ac = new AbortController(); const t = setTimeout(() => ac.abort(), 60000);
  let r;
  try { r = await fetch(ncertPdfUrl(code), { mode: 'cors', credentials: 'omit', cache: 'no-store', signal: ac.signal }); }
  catch (e) {
    clearTimeout(t);
    // a TypeError while online = the browser refused it (no CORS permission from ncert.nic.in)
    if (navigator.onLine && !ac.signal.aborted) { try { localStorage.setItem(DIRECT, JSON.stringify({ ok: false, at: Date.now() })); } catch { /* ignore */ } throw Object.assign(new Error('NCERT does not allow direct downloads'), { blocked: true }); }
    throw new Error(navigator.onLine ? 'NCERT took too long to answer' : 'You are offline');
  }
  try {
    if (!r.ok) throw new Error(r.status === 404 ? 'NCERT has no file with this name' : `NCERT answered ${r.status}`);
    const total = Number(r.headers.get('content-length')) || 0;
    const parts = []; let got = 0;
    const rd = r.body?.getReader?.();
    if (rd) for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; onProgress?.(got, total); }
    const blob = rd ? new Blob(parts, { type: 'application/pdf' }) : await r.blob();
    const head = new Uint8Array(await blob.slice(0, 5).arrayBuffer());
    if (String.fromCharCode(...head) !== '%PDF-') throw new Error('NCERT sent a page, not the PDF');
    try { localStorage.setItem(DIRECT, JSON.stringify({ ok: true, at: Date.now() })); } catch { /* ignore */ }
    return new File([blob], `${code}.pdf`, { type: 'application/pdf' });
  } finally { clearTimeout(t); }
}

/* ---------- NCERT's own pictures, found and cropped on this phone ---------- */
/** A part of a page as an image (object URL), drawn sharp for the screen. */
export async function cropPage(doc, n, box, cssWidth = 360, mask = []) {
  const page = await doc.getPage(n);
  const w = box.x1 - box.x0, h = box.y1 - box.y0;
  const scale = Math.min(4, Math.max(1.5, (cssWidth * (window.devicePixelRatio || 2)) / w));
  const vp = page.getViewport({ scale });
  const c = document.createElement('canvas');
  c.width = Math.ceil(w * scale); c.height = Math.ceil(h * scale);
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, c.width, c.height);
  ctx.translate(-box.x0 * scale, -box.y0 * scale);
  await page.render({ canvasContext: ctx, viewport: vp }).promise;
  ctx.fillStyle = '#fff'; for (const [a, b, c2, d] of mask) ctx.fillRect(a * scale, b * scale, (c2 - a) * scale, (d - b) * scale); // (still translated: page units × scale)
  const blob = await new Promise((r) => c.toBlob(r, 'image/jpeg', 0.86));
  c.width = c.height = 0;
  return blob ? URL.createObjectURL(blob) : null;
}
