// My books: a student's own textbook PDFs (NCERT chapters), read inside ng.
// The PDF is opened on the device with pdf.js, its text is reflowed into clean paragraphs and headings, and both
// are kept only on this device (IndexedDB). Nothing is uploaded, synced or shared: the app never sends a byte of it.
// Stores: meta (title, size, link to our chapter), text (the reflowed blocks), pdf (the original file, for "see the page").
import { data, routeFor } from './data.js';
import { store } from './store.js';
import { classAllowed, subjectAllowed } from './access.js';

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

export const books = {
  /** All books on this device, newest first (meta only). */
  async list() { try { const d = await db(); return (await req(d.transaction('meta').objectStore('meta').getAll())).sort((a, b) => b.added - a.added); } catch { return []; } },
  async meta(id) { const d = await db(); return req(d.transaction('meta').objectStore('meta').get(id)); },
  async text(id) { const d = await db(); return (await req(d.transaction('text').objectStore('text').get(id)))?.blocks || []; },
  async pdf(id) { const d = await db(); return (await req(d.transaction('pdf').objectStore('pdf').get(id)))?.blob || null; },
  /** The book linked to one of our chapters, if this device has one. */
  async forChapter(subId, chId) { return (await this.list()).find((b) => b.link?.sub === subId && b.link?.ch === chId) || null; },
  async save(meta, blocks, blob) {
    try { await navigator.storage?.persist?.(); } catch { /* ask once; the browser decides */ }
    await tx(STORES, 'readwrite', (m, t, p) => { m.put(meta); t.put({ id: meta.id, blocks }); p.put({ id: meta.id, blob }); });
    return meta;
  },
  async relink(id, link) { const m = await this.meta(id); if (!m) return; m.link = link; await tx(['meta'], 'readwrite', (s) => s.put(m)); return m; },
  async remove(id) { await tx(STORES, 'readwrite', (...ss) => ss.forEach((s) => s.delete(id))); },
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
  const pages = [];
  try {
    for (let n = 1; n <= doc.numPages; n++) {
      const page = await doc.getPage(n);
      const vp = page.getViewport({ scale: 1 });
      const tc = await page.getTextContent();
      pages.push({ n, W: vp.width, H: vp.height, segs: segments(tc.items, vp, lib.Util) });
      page.cleanup();
      onProgress?.(n, doc.numPages);
    }
  } finally { doc.destroy(); }
  return reflow(pages);
}

// Text items → line segments (a line split where a wide gap shows a second column), in reading order.
function segments(items, vp, Util) {
  const its = [];
  for (const it of items) {
    if (typeof it.str !== 'string' || !it.str) continue;
    const t = Util.transform(vp.transform, it.transform);
    const size = Math.hypot(t[2], t[3]) || it.height || 10;
    its.push({ s: it.str, x: t[4], y: t[5], w: (it.width || 0) * vp.scale, size });
  }
  its.sort((a, b) => a.y - b.y || a.x - b.x);
  const lines = [];
  for (const it of its) {
    if (!it.s.trim() && !lines.length) continue;
    const L = lines[lines.length - 1];
    if (L && Math.abs(it.y - L.y) <= 0.5 * Math.max(it.size, L.size)) { L.items.push(it); if (it.s.trim() && it.size > L.size) L.size = it.size; }
    else if (it.s.trim()) lines.push({ y: it.y, size: it.size, items: [it] });
  }
  const segs = [];
  for (const L of lines) {
    const xs = L.items.sort((a, b) => a.x - b.x);
    // a PDF that writes its word spaces is trusted for them (so letter-spaced titles stay whole);
    // one that only positions words gets a space wherever the gap is wider than a thin space
    const wordGap = xs.some((it) => it.s.trim() && / /.test(it.s.trim())) || xs.some((it) => !it.s.trim()) ? 0.6 : 0.18;
    let cur = null;
    for (const it of xs) {
      if (!it.s.trim()) { if (cur) cur.space = true; continue; }
      const gap = cur ? it.x - cur.x1 : 0;
      if (cur && gap > 3.2 * L.size) { segs.push(cur); cur = null; }
      if (!cur) { cur = { t: '', x0: it.x, x1: it.x, y: L.y, size: 0, chars: 0, space: false }; }
      if (cur.t && (cur.space || gap > wordGap * it.size) && !/\s$/.test(cur.t) && !/^\s/.test(it.s)) cur.t += ' ';
      cur.t += it.s; cur.space = false;
      cur.x1 = Math.max(cur.x1, it.x + it.w);
      // the size of a line is the size most of its letters have (a superscript does not make it a heading)
      const n = it.s.trim().length; cur.size = (cur.size * cur.chars + it.size * n) / (cur.chars + n); cur.chars += n;
    }
    if (cur) segs.push(cur);
  }
  for (const s of segs) {
    s.t = s.t.replace(/\s+/g, ' ').trim();
    // letter-spaced titles come out as "C H A P T E R O N E": close them up
    if (/^(\S ){3,}\S$/.test(s.t)) s.t = s.t.replace(/ /g, '').replace(/^(chapter|unit|lesson)(?=\S)/i, '$1 ');
  }
  return segs.filter((s) => s.t);
}

const NUM_WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
const FIG = /^(fig(ure)?\.?|FIGURE)\s*\d+(\.\d+)*[a-z]?\b/i;
const BOILER = /^(reprint|rationalised|rationalized)\s*\d{4}(\s*[-–]\s*\d{2,4})?$|^\d{4}\s*[-–]\s*\d{2,4}$|^not to be republished$|^©\s*ncert/i;
const LABEL = /^(chapter|unit|lesson)\s+([a-z]+|\d+)$/i;
const SIDE_HEAD = /^(summary|exercises?|points to ponder|additional exercises|activity\s*[\d.]*|example\s*[\d.]+|solution|what you have learnt|questions|in-?text questions|think and act|let us recall|keywords?|key terms|glossary)\s*:?$/i;

function reflow(pages) {
  const N = pages.length;
  // 1 · running heads, page numbers and print notes: short lines near the top or bottom that repeat across pages
  const key = (t) => t.toLowerCase().replace(/\d+/g, '#').replace(/\s+/g, ' ').trim();
  const edge = (s, pg) => s.y < pg.H * 0.08 || s.y > pg.H * 0.93;
  const seen = new Map();
  for (const pg of pages) for (const k of new Set(pg.segs.filter((s) => edge(s, pg) && s.t.length < 90).map((s) => key(s.t)))) seen.set(k, (seen.get(k) || 0) + 1);
  const repeat = Math.max(2, Math.ceil(N * 0.3));
  for (const pg of pages) pg.segs = pg.segs.filter((s) => !BOILER.test(s.t) && !(edge(s, pg) && (/^[\divxlc\s.]+$/i.test(s.t) || (N > 2 && seen.get(key(s.t)) >= repeat))));

  // 2 · the body text size (most letters), the body left edge
  const hist = new Map();
  for (const pg of pages) for (const s of pg.segs) { const k = Math.round(s.size * 2) / 2; hist.set(k, (hist.get(k) || 0) + s.t.length); }
  const body = [...hist.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] || 10;

  // 3 · reading order on two-column pages: things above the columns, the left column, the right column, the rest
  for (const pg of pages) {
    const mid = pg.W / 2;
    const left = pg.segs.filter((s) => s.x1 < mid + 4), right = pg.segs.filter((s) => s.x0 > mid - 4);
    if (left.length >= 6 && right.length >= 6) {
      const top = Math.min(...[...left, ...right].map((s) => s.y));
      const span = pg.segs.filter((s) => !left.includes(s) && !right.includes(s));
      pg.segs = [...span.filter((s) => s.y < top), ...left, ...right, ...span.filter((s) => s.y >= top)];
      pg.cols = true;
    }
  }

  // 4 · classify each line
  const kindOf = (s) => {
    const t = s.t, r = s.size / body;
    if (FIG.test(t)) return 'fig';
    if (LABEL.test(t)) return 'label';
    if (r >= 1.45 && t.length < 140) return 'h1';
    const num = t.match(/^(\d{1,2}(?:\.\d{1,2}){1,3})\s+\S/);
    const caps = (t.match(/[A-Z]/g) || []).length / Math.max(1, (t.match(/[a-zA-Z]/g) || []).length);
    if (r >= 1.1 && t.length < 120 && /[a-z]/i.test(t)) return num && num[1].split('.').length > 2 ? 'h3' : 'h2';
    if (num && t.length < 90 && !/[.,;]$/.test(t) && (caps > 0.6 || r >= 1.04)) return num[1].split('.').length > 2 ? 'h3' : 'h2';
    if (SIDE_HEAD.test(t) && t.length < 40) return 'h3';
    const words = (t.match(/[a-zA-Z]{3,}/g) || []).length;
    if (words < 2 && t.length < 90 && /[=+−×÷^√∫∑Σ∆Δ<>≤≥∝→]/.test(t)) return 'eq';
    if (r < 0.86) return 'small';
    return 'p';
  };

  // 5 · join lines into paragraphs and headings
  const blocks = [];
  let cur = null, prev = null;
  const ends = (t) => /[.?!:;”"')\]]$/.test(t);
  const push = () => { if (cur) { cur.t = cur.t.replace(/\s+/g, ' ').trim(); if (cur.t) blocks.push({ k: cur.k, t: cur.t, p: cur.p }); } cur = null; };
  for (const pg of pages) {
    const rights = pg.segs.filter((s) => s.t.length > 30).map((s) => s.x1).sort((a, b) => a - b);
    const right = rights.length ? rights[Math.floor(rights.length * 0.9)] : pg.W;
    let pageStart = true;
    for (const s of pg.segs) {
      const k = kindOf(s);
      let join = false;
      if (cur && cur.k === k && (k === 'p' || k === 'small')) {
        const gap = s.y - prev.y;
        if (pageStart || gap < 0) join = !ends(cur.t); // a new page or column: carry on a sentence that did not finish
        else {
          const short = prev.x1 < (pg.cols ? prev.x0 + (right - prev.x0) * 0.75 : right - 3 * body) && ends(prev.t);
          const indent = s.x0 > prev.x0 + 1.2 * body && !short;
          join = gap < 2.0 * Math.max(s.size, prev.size) && !short && !indent;
        }
      } else if (cur && cur.k === k && (k === 'h1' || k === 'h2' || k === 'h3') && !pageStart) {
        join = s.y - prev.y < 1.8 * s.size && !/^\d+(\.\d+)+\s/.test(s.t);
      }
      if (join) {
        cur.t = /[a-z]-$/.test(cur.t) && /^[a-z]/.test(s.t) ? cur.t.slice(0, -1) + s.t : `${cur.t} ${s.t}`;
      } else { push(); cur = { k, t: s.t, p: pg.n }; }
      prev = s; pageStart = false;
      if (k !== 'p' && k !== 'small' && k !== 'h1' && k !== 'h2' && k !== 'h3') { push(); }
    }
  }
  push();
  // tidy: a lone "CHAPTER ONE" label and the title that follows it
  const first = blocks.findIndex((b) => b.k === 'h1');
  const label = blocks.find((b) => b.k === 'label');
  return { blocks, pages: N, title: first >= 0 ? blocks[first].t : (blocks.find((b) => b.k === 'h2')?.t || ''), label: label?.t || '', chapterNo: chapterNumber(label?.t || blocks.slice(0, 6).map((b) => b.t).join(' ')) };
}

function chapterNumber(t) {
  const m = String(t).match(/\b(?:chapter|unit|lesson)\s+([a-z]+|\d+)\b/i);
  if (!m) return null;
  const v = m[1].toLowerCase();
  return /^\d+$/.test(v) ? Number(v) : NUM_WORDS.indexOf(v) > 0 ? NUM_WORDS.indexOf(v) : null;
}

/* ---------- which of our chapters is this? ---------- */
const STOP = new Set('the and for with from into its our are was were has have that this these those what when where which how why of in on at to by an a as is be or not but all any can'.split(' '));
const norm = (s) => String(s || '').toLowerCase().replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').replace(/[^a-z0-9ऀ-ॿ]+/g, ' ').replace(/\s+/g, ' ').trim();
const stem = (w) => w.length > 4 ? w.replace(/(ies)$/, 'y').replace(/(es|s)$/, '') : w;
export const words = (s) => norm(s).split(' ').filter((w) => w.length > 2 && !STOP.has(w)).map(stem);
// NCERT file names: <class letter><language><subject><part><chapter>.pdf, e.g. leph101 = Class 12 Physics Part 1 Ch 1.
const CLASS_LETTER = { i: '9', j: '10', k: '11', l: '12' };
function classFromName(name) { const m = String(name).toLowerCase().match(/^([ijkl])[eh][a-z]{2}\d{3}/); return m ? CLASS_LETTER[m[1]] : null; }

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
/** Our notes' sections: heading, its "In one breath" line, and the slug the reader jumps to. */
export function notesSections(src) {
  const out = []; let cur = null;
  for (const line of String(src || '').replace(/\r\n/g, '\n').split('\n')) {
    const h = line.match(/^##\s+(.+)$/);
    if (h) { cur = { heading: h[1].replace(/\*\*/g, '').replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').trim(), breath: '' }; cur.slug = slug(cur.heading); out.push(cur); continue; }
    const m = line.match(/^\*\*In one breath:\*\*\s*(.+)$/);
    if (m && cur) cur.breath = m[1].trim();
  }
  return out;
}
export const slug = (t) => norm(t).replace(/ /g, '-').slice(0, 48);

/** Pairs each book heading with at most one notes section (and the other way round), by shared words. */
export function matchSections(blocks, sections) {
  const heads = blocks.map((b, i) => ({ b, i })).filter(({ b }) => b.k === 'h2' || b.k === 'h3');
  const pairs = [];
  for (const h of heads) {
    const A = new Set(words(h.b.t.replace(/^\d+(\.\d+)*\s*/, '')));
    if (!A.size) continue;
    sections.forEach((s, j) => {
      const B = new Set(words(s.heading));
      const shared = [...A].filter((w) => B.has(w));
      if (!shared.length || !shared.some((w) => w.length >= 4)) return;
      const score = shared.length / Math.min(A.size, B.size) + (h.b.k === 'h2' ? 0.05 : 0);
      if (score >= 0.5) pairs.push({ i: h.i, j, score });
    });
  }
  pairs.sort((a, b) => b.score - a.score);
  const byBook = new Map(), usedNotes = new Set();
  for (const p of pairs) if (!byBook.has(p.i) && !usedNotes.has(p.j)) { byBook.set(p.i, p.j); usedNotes.add(p.j); }
  return byBook; // book block index → notes section index
}
