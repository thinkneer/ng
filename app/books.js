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
  /** The PDF's lines ({ pages }) or, for books added before 10 Dec 2026, ready blocks ({ blocks }). */
  async text(meta) { const d = await db(); return (await req(d.transaction('text').objectStore('text').get(meta.pdf || meta.id))) || {}; },
  async pdf(meta) { const d = await db(); return (await req(d.transaction('pdf').objectStore('pdf').get(meta.pdf || meta.id)))?.blob || null; },
  /** The book linked to one of our chapters, if this device has one. */
  async forChapter(subId, chId) { return (await this.list()).find((b) => b.link?.sub === subId && b.link?.ch === chId) || null; },
  /** Save one file and the chapter(s) it holds. metas all carry pdf = pdfId. */
  async save(metas, pdfId, pages, blob) {
    try { await navigator.storage?.persist?.(); } catch { /* ask once; the browser decides */ }
    await tx(STORES, 'readwrite', (m, t, p) => { for (const x of metas) m.put(x); t.put({ id: pdfId, pages }); p.put({ id: pdfId, blob }); });
    return metas;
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
  const pages = [];
  try {
    for (let n = 1; n <= doc.numPages; n++) {
      const page = await doc.getPage(n);
      const vp = page.getViewport({ scale: 1 });
      const tc = await page.getTextContent();
      pages.push({ n, W: Math.round(vp.width), H: Math.round(vp.height), segs: segments(tc.items, vp, lib.Util).map((x) => ({ t: x.t, x0: +x.x0.toFixed(1), x1: +x.x1.toFixed(1), y: +x.y.toFixed(1), size: +x.size.toFixed(2) })) });
      page.cleanup();
      onProgress?.(n, doc.numPages);
    }
  } finally { doc.destroy(); }
  return pages;
}

// Text items → line segments (a line split where a wide gap shows a second column), in reading order.
function segments(items, vp, Util) {
  const its = [];
  for (const it of items) {
    if (typeof it.str !== 'string' || !it.str) continue;
    const t = Util.transform(vp.transform, it.transform);
    const size = Math.hypot(t[2], t[3]) || it.height || 10;
    if (Math.abs(t[1]) > 0.05 * size || Math.abs(t[2]) > 0.05 * size) continue; // rotated: a watermark or a spine label
    if (t[4] < -2 || t[4] > vp.width + 2 || t[5] < 0 || t[5] > vp.height + 2) continue; // printer's marks outside the page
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
      // a wide gap, or a change of type size across a gap (a margin note beside the text), starts a new segment
      if (cur && (gap > 2 * L.size || (gap > 0.6 * it.size && Math.abs(it.size - cur.lastSize) > 0.12 * cur.lastSize))) { segs.push(cur); cur = null; }
      if (!cur) { cur = { t: '', x0: it.x, x1: it.x, y: L.y, size: 0, chars: 0, space: false }; }
      if (cur.t && (cur.space || gap > wordGap * it.size) && !/\s$/.test(cur.t) && !/^\s/.test(it.s)) cur.t += ' ';
      cur.t += it.s; cur.space = false; cur.lastSize = it.size;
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
const BOILER = /^(reprint|rationalised|rationalized)\s*\d{4}(\s*[-–]\s*\d{2,4})?$|^\d{4}\s*[-–]\s*\d{2,4}$|^not to be republished$|^©\s*ncert|\.indd\b|^\d{1,2}-[a-z]{3}-\d{2}/i;
// plays: "ACT II", "Scene 3" and speaker labels ("Peter:", small caps that come out as "P eter:" or "avInash:")
const ACT = /^(act|scene)\s+([ivx]+|\d+|one|two|three|four|five)\b.{0,30}$/i;
const WHO = /^[A-Za-z][A-Za-z. ]{0,28}(?:\s*\([^()]{1,40}\))?:$/;
const WHO_INLINE = /^((?:[A-Z][a-z]{0,3}\. )?[A-Za-z](?: ?[A-Za-z]){1,18}(?:\s*\([^()]{1,40}\))?):\s+(\S.*)$/; // Iqbal: Why not? · Dr. MalIk: Sit down.
/** "P eter:" → "Peter", "Dr. MalIk:" → "Dr. Malik" */
/** a stage direction printed with the name ("Iqbal (a little loudly):") goes before the speech */
const direction = (t) => (String(t).match(/\(([^()]{1,40})\)\s*:?$/) || [])[1] || '';
const speaker = (t) => t.replace(/:$/, '').replace(/\s*\([^()]*\)\s*$/, '').replace(/\b([A-Za-z]) (?=[a-z])/g, '$1').replace(/\s+/g, ' ').trim()
  .toLowerCase().replace(/(^|[\s.])([a-z])/g, (m, a, b) => a + b.toUpperCase());
const LABEL = /^(chapter|unit|lesson)\s+([a-z]+|\d+)$/i;
const SIDE_HEAD = /^(summary|exercises?|points to ponder|additional exercises|activity\s*[\d.]*|example\s*[\d.]+|solution|what you have learnt|questions|in-?text questions|think and act|let us recall|keywords?|key terms|glossary)\s*:?$/i;

/** Lines of the PDF → blocks. recipe (optional, from book.json) keeps only the chapter's own text. */
export function reflow(pages, recipe = null) {
  pages = pages.map((pg) => ({ ...pg, segs: pg.segs.slice() }));
  const N = pages.length;
  const sizeOf = new Map();
  for (const pg of pages) for (const s of pg.segs) { const k = Math.round(s.size * 2) / 2; sizeOf.set(k, (sizeOf.get(k) || 0) + s.t.length); }
  const body = [...sizeOf.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] || 10;
  // each page's own body size (a unit PDF mixes a story set large with exercises set small)
  let lastBody = body;
  for (const pg of pages) {
    const h = new Map();
    for (const s of pg.segs) if (s.t.length > 25) { const k = Math.round(s.size * 2) / 2; h.set(k, (h.get(k) || 0) + s.t.length); }
    const top = [...h.entries()].sort((a, b) => b[1] - a[1])[0];
    pg.body = lastBody = top && top[1] > 300 ? top[0] : lastBody; // a page with little text keeps the page before's size
  }

  // 1 · running heads, page numbers and print notes: short lines that repeat on many pages, page numbers anywhere
  const key = (t) => t.toLowerCase().replace(/\d+/g, '#').replace(/\s+/g, ' ').trim();
  const seen = new Map();
  for (const pg of pages) for (const k of new Set(pg.segs.filter((s) => s.t.length < 60).map((s) => key(s.t)))) seen.set(k, (seen.get(k) || 0) + 1);
  const repeat = Math.max(3, Math.ceil(N * 0.3));
  const edge = (s, pg) => s.y < pg.H * 0.1 || s.y > pg.H * 0.82;
  for (const pg of pages) pg.segs = pg.segs.filter((s) => !BOILER.test(s.t)
    && !(/^[\divxlc]{1,4}$/i.test(s.t) && /\d/.test(s.t) && (edge(s, pg) || s.size < body * 0.95))
    && !(N > 3 && !(recipe?.play && WHO.test(s.t)) && seen.get(key(s.t)) >= repeat && s.t.length < 60 && (edge(s, pg) || s.size < body * 0.95)));

  // 2 · side notes (margin glossaries, "Did you know" strips): lines wholly outside the page's main text column
  for (const pg of pages) {
    const main = pg.segs.filter((s) => s.t.length > 25 && Math.abs(s.size - pg.body) < pg.body * 0.08);
    if (main.length < 3) continue;
    const xs0 = main.map((s) => s.x0).sort((a, b) => a - b), xs1 = main.map((s) => s.x1).sort((a, b) => a - b);
    const L = xs0[Math.floor(xs0.length * 0.15)], R = xs1[Math.floor(xs1.length * 0.85)];
    if (R - L < pg.W * 0.3) continue;
    for (const s of pg.segs) if (s.x1 < L - 4 || s.x0 > R + 4) s.side = true;
  }

  // a play's speakers: names given by the recipe, or labels that come back (a margin glossary word ending ':' shows up once)
  let isWho = () => false;
  if (recipe?.play) {
    const [p0, p1] = recipe.pages || [1, N], n = new Map();
    const nameOf = (t) => { const m = WHO.test(t) ? [0, t] : t.match(WHO_INLINE); return m ? speaker(m[1]).toLowerCase() : null; };
    for (const pg of pages) if (pg.n >= p0 && pg.n <= p1) for (const s of pg.segs) { const k = nameOf(s.t); if (k) n.set(k, (n.get(k) || 0) + 1); }
    const given = recipe.speakers?.map((x) => speaker(x).toLowerCase());
    isWho = (name) => { const k = speaker(name).toLowerCase(); return given ? given.includes(k) : (n.get(k) || 0) >= 2; };
  }

  // 3 · reading order on two-column pages: things above the columns, the left column, the right column, the rest
  //     (a recipe page that mixes the story with an exercise table is not two columns: only "columns": true asks for it,
  //     otherwise the lines stay in top-to-bottom order, margin lines in their place)
  for (const pg of pages) {
    if (recipe && !recipe.columns) break;
    const mid = pg.W / 2, segs = pg.segs.filter((s) => !s.side);
    const left = segs.filter((s) => s.x1 < mid + 4), right = segs.filter((s) => s.x0 > mid - 4);
    if (left.length >= 6 && right.length >= 6) {
      const top = Math.min(...[...left, ...right].map((s) => s.y));
      const span = segs.filter((s) => !left.includes(s) && !right.includes(s));
      pg.segs = [...span.filter((s) => s.y < top), ...left, ...right, ...span.filter((s) => s.y >= top), ...pg.segs.filter((s) => s.side)];
      pg.cols = true;
    }
  }

  // 4 · the recipe: only the chapter's pages, from its start to its end, without the boxes it names
  if (recipe) {
    const [p0, p1] = recipe.pages || [1, N];
    // a line matches an anchor when it starts with it and the anchor ends a word ("II" is not "II Would…" … unless it is the whole line)
    const at = (s, a) => { if (!a) return false; const t = normLine(s.t), n = normLine(a); return t === n || (n.length > 3 && t.startsWith(n)); };
    let on = !recipe.start_after && !recipe.start_at, done = false, skipping = null, nextSkip = 0;
    const play = !!recipe.play; // a play: speaker names and "ACT II" sit outside the text column, so anchors are tested on them too
    for (const pg of pages) {
      const inRange = pg.n >= p0 && pg.n <= p1;
      pg.segs = pg.segs.filter((s) => {
        if (!inRange || done || (s.side && !play)) return false;
        if (!on) { if (at(s, recipe.start_at)) on = true; else if (at(s, recipe.start_after)) { on = true; return false; } else return false; }
        if (at(s, recipe.end_before)) { done = true; return false; }
        if (at(s, recipe.end_after)) { done = true; return true; }
        if (skipping) { if (at(s, skipping.to)) skipping = null; else return false; }
        // skip boxes are used once each, in order (two "Check Your Understanding" boxes can end at "II" and "III")
        const list = recipe.skip || [];
        const k = list.findIndex((x, i) => i >= nextSkip && at(s, x.from));
        if (k >= 0) { skipping = list[k]; nextSkip = k + 1; return false; }
        if ((recipe.drop || []).some((d) => at(s, d))) return false;
        if (s.side) { if (play && ((WHO.test(s.t) && isWho(s.t)) || ACT.test(s.t))) s.side = false; else return false; } // a play keeps its speakers and acts
        return true;
      });
    }
  } else for (const pg of pages) pg.segs = pg.segs.filter((s) => !s.side);

  // the recipe may have dropped exercises set small: each page's body size from the text it kept
  //     (a page that keeps only a few lines takes the size of all the text the recipe kept)
  if (recipe) {
    const all = new Map();
    for (const pg of pages) for (const s of pg.segs) if (s.t.length > 25) { const k = Math.round(s.size * 2) / 2; all.set(k, (all.get(k) || 0) + s.t.length); }
    const kept = [...all.entries()].sort((a, b) => b[1] - a[1])[0]?.[0];
    for (const pg of pages) {
      const h = new Map();
      for (const s of pg.segs) if (s.t.length > 25) { const k = Math.round(s.size * 2) / 2; h.set(k, (h.get(k) || 0) + s.t.length); }
      const top = [...h.entries()].sort((a, b) => b[1] - a[1])[0];
      if (top && top[1] > 300) pg.body = top[0]; else if (kept) pg.body = kept;
      if (recipe.maths && kept && (h.get(kept) || 0) > 300) pg.body = kept; // maths books: worked examples set smaller do not shrink the page's body
    }
  }

  // 5 · classify each line
  const verse = !!recipe?.verse, play = !!recipe?.play;
  const kindOf = (s, body) => {
    const t = s.t, r = s.size / body;
    if (/^[IVX]{1,5}$/.test(t)) return 'h2'; // part numbers of a story: I, II, III
    if (play && ACT.test(t)) return 'h2';
    if (play && WHO.test(t) && isWho(t)) return 'who';
    if (FIG.test(t)) return 'fig';
    if (LABEL.test(t)) return 'label';
    if (recipe?.maths && !/[a-z]{2,}/i.test(t)) return r < 0.86 ? 'small' : 'eq'; // maths books: a line without a word is part of an equation
    if (r >= 1.45 && t.length < 140) return 'h1';
    if (verse) return r < 0.86 ? 'small' : 'v';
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

  // 6 · join lines into paragraphs (verse: one line each, a stanza break where the gap is wide)
  const blocks = [];
  let cur = null, prev = null, who = null, dir = '';
  const ends = (t) => /[.?!:;”"’')\]]$/.test(t);
  const push = () => { if (cur) { cur.t = cur.t.replace(/\s+/g, ' ').trim(); if (cur.t) blocks.push({ k: cur.k, t: cur.t, p: cur.p, y: cur.y, y1: cur.y1, z: cur.z, ...(cur.gap ? { gap: true } : {}), ...(cur.who ? { who: cur.who } : {}) }); } cur = null; };
  for (const pg of pages) {
    const rights = pg.segs.filter((s) => s.t.length > 30).map((s) => s.x1).sort((a, b) => a - b);
    const right = rights.length ? rights[Math.floor(rights.length * 0.9)] : pg.W;
    let pageStart = true;
    for (let s of pg.segs) {
      const k = kindOf(s, pg.body);
      const body = pg.body;
      let join = false;
      const inline = play && k === 'p' && s.t.match(WHO_INLINE), inl = inline && isWho(inline[1]) ? inline : null; // a label printed on the same line as its speech
      if (inl) { push(); who = speaker(inl[1]); dir = direction(inl[1]); s = { ...s, t: inl[2] }; }
      else if (k === 'who') { push(); who = speaker(s.t); dir = direction(s.t); prev = s; pageStart = false; continue; } // the speech after it starts a new paragraph
      if (k === 'v') {
        // a verse line that is the wrapped end of the line before (indented far, starts lower-case) joins it
        const gap = prev && !pageStart ? s.y - prev.y : 0;
        if (cur?.k === 'v' && gap > 0 && gap < 1.5 * s.size && /^[a-z]/.test(s.t) && s.x0 > prev.x0 + 3 * body) join = true;
        else { push(); cur = { k, t: s.t, p: pg.n, y: s.y, y1: s.y, z: s.size, gap: prev && (pageStart || gap > 1.7 * s.size || gap < 0) && blocks.length > 0 }; prev = s; pageStart = false; continue; }
      } else if (cur && cur.k === k && (k === 'p' || k === 'small')) {
        const gap = s.y - prev.y;
        if (pageStart || gap < 0) join = !ends(cur.t) || (play && !!cur.who); // a new page or column: carry on a sentence that did not finish (a play: the speech, until the next speaker)
        else {
          // a short line ends a paragraph, unless this line is as narrow (text set beside a picture)
          const short = prev.x1 < (pg.cols ? prev.x0 + (right - prev.x0) * 0.75 : Math.min(right, s.x1) - 3 * body) && ends(prev.t);
          const indent = s.x0 > prev.x0 + 1.2 * body && !short && ends(prev.t); // text wrapped round a picture shifts its edge without starting a paragraph
          join = gap < (recipe?.stanzas ? 1.45 : 2.0) * Math.max(s.size, prev.size) && !short && !indent; // stanzas: a slightly wider gap is a new stanza
        }
      } else if (cur && cur.k === k && (k === 'h1' || k === 'h2' || k === 'h3') && !pageStart && !/^[IVX]{1,5}$/.test(s.t) && !(play && ACT.test(s.t))) {
        join = s.y - prev.y < 1.8 * s.size && !/^\d+(\.\d+)+\s/.test(s.t);
      }
      if (join) {
        cur.t = /[a-z]-$/.test(cur.t) && /^[a-z]/.test(s.t) ? cur.t.slice(0, -1) + s.t : `${cur.t} ${s.t}`;
        if (pg.n === cur.p && s.y > cur.y1) cur.y1 = s.y; // (a paragraph that runs onto the next page keeps its first page’s lines)
      } else { push(); cur = { k, t: s.t, p: pg.n, y: s.y, y1: s.y, z: s.size }; if (who && k === 'p') { cur.who = who; if (dir) cur.t = `(${dir}) ${cur.t}`; } who = null; dir = ''; }
      prev = s; pageStart = false;
      if (k !== 'p' && k !== 'small' && k !== 'h1' && k !== 'h2' && k !== 'h3' && k !== 'v') { push(); }
    }
  }
  push();
  if (recipe?.maths) mathsPass(blocks);
  // 7 · the recipe's sections: a marker before the line (or the words inside a paragraph) where each starts,
  //     naming the notes section it goes with
  if (recipe?.sections?.length) {
    let from = 0;
    for (const sec of recipe.sections) {
      const a = normLine(sec.at);
      for (let i = from; i < blocks.length; i++) {
        const b = blocks[i]; const t = normLine(b.t); const at = t.indexOf(a);
        if (at < 0) continue;
        if (at > 0) {
          // split the paragraph where the section starts (positions agree: normLine only drops quotes and squeezes spaces)
          const cut = splitAt(b.t, a);
          if (cut > 0) { blocks.splice(i, 1, { ...b, t: b.t.slice(0, cut).trim() }, { ...b, t: b.t.slice(cut).trim() }); i++; }
        }
        blocks.splice(i, 0, { k: 'sec', t: sec.notes, p: blocks[i].p });
        from = i + 2; // past the marker and the block it marks, so a repeated anchor finds the next one
        break;
      }
    }
  }
  const first = blocks.findIndex((b) => b.k === 'h1');
  const label = blocks.find((b) => b.k === 'label');
  return { blocks, stanzas: !!recipe?.stanzas, pages: N, title: first >= 0 ? blocks[first].t : (blocks.find((b) => b.k === 'h2')?.t || ''), label: label?.t || '', chapterNo: chapterNumber(label?.t || blocks.slice(0, 6).map((b) => b.t).join(' ')) };
}
/** Maths books (recipe "maths": true): a printed equation comes out of the PDF as scattered pieces ("4π", "q1 q2",
 *  "F12 =", "(1.3)"). A run of such pieces becomes one line, "Equation (1.3)", that opens the printed page; a lone
 *  clean equation line ("r21 = r2 – r1") stays as it is. The symbol-font bullet "∑" becomes "•". */
function mathsPass(blocks) {
  const NUM = /\(([1-9]\d?\.\d{1,2}(?:\s*\([a-z]\))?)\)/;
  const piece = (b) => (b.k === 'eq' || b.k === 'small' || b.k === 'p') && b.t.length < 48
    && ((b.t.match(/[a-zA-Z]{3,}/g) || []).length <= (b.k === 'eq' ? 3 : 1)) && !/^\*/.test(b.t);
  const out = [];
  for (let i = 0; i < blocks.length;) {
    if (!piece(blocks[i])) {
      const b = blocks[i++];
      if (b.k === 'p') {
        b.t = b.t.replace(/^∑\s+/, '• ');
        // a paragraph that starts with the tail of an equation: "(1.1) r How did…" → "Equation (1.1)" + "How did…"
        const m = b.t.match(/^\((\d{1,2}\.\d{1,3})\)((?:\s+\S{1,4})*?)\s+(?=[A-Z][a-z])/);
        if (m) { out.push({ k: 'eq', t: `Equation (${m[1]})`, p: b.p }); b.t = b.t.slice(m[0].length); }
      }
      out.push(b); continue;
    }
    let j = i; while (j < blocks.length && piece(blocks[j])) j++;
    const run = blocks.slice(i, j), all = run.map((b) => b.t).join(' ');
    if (run.length === 1 && run[0].k !== 'small' && (run[0].k === 'p' || /=/.test(run[0].t) || run[0].t.length > 5)) out.push(run[0]);
    else if (run.some((b) => b.k === 'eq' || b.k === 'small')) { const n = all.match(NUM); out.push({ k: 'eq', t: n ? `Equation (${n[1]})` : 'Equation', p: run[0].p }); }
    else out.push(...run);
    i = j;
  }
  blocks.splice(0, blocks.length, ...out);
}
/** Index in t where the (normalised) anchor a starts, or -1. */
function splitAt(t, a) {
  for (let i = 0; i < t.length; i++) if (/\S/.test(t[i]) && (i === 0 || /\s/.test(t[i - 1])) && normLine(t.slice(i, i + a.length + 12)).startsWith(a)) return i;
  return -1;
}
const normLine = (t) => String(t || '').toLowerCase().replace(/[‘’“”"'`]/g, '').replace(/\s+/g, ' ').trim();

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
/** Where each image is painted on the given pages: Map(page → [{x0, y0, x1, y1}]) in page units (y down). Join pieces with mergeBoxes. */
export async function pageImages(doc, pageNums) {
  const lib = await pdfjs(), O = lib.OPS, U = lib.Util;
  const out = new Map();
  for (const n of pageNums) {
    if (n < 1 || n > doc.numPages) continue;
    const page = await doc.getPage(n);
    const vp = page.getViewport({ scale: 1 });
    let ops;
    try { ops = await page.getOperatorList(); } catch { continue; }
    const boxes = [], stack = [];
    let m = vp.transform.slice();
    const paint = () => {
      const pts = [[0, 0], [1, 0], [0, 1], [1, 1]].map((q) => U.applyTransform(q, m));
      const xs = pts.map((q) => q[0]), ys = pts.map((q) => q[1]);
      const b = { x0: Math.max(0, Math.min(...xs)), x1: Math.min(vp.width, Math.max(...xs)), y0: Math.max(0, Math.min(...ys)), y1: Math.min(vp.height, Math.max(...ys)) };
      const w = b.x1 - b.x0, h = b.y1 - b.y0;
      if (w >= 45 && h >= 45 && w * h < vp.width * vp.height * 0.85) boxes.push(b); // not specks, not a page background
    };
    for (let i = 0; i < ops.fnArray.length; i++) {
      const f = ops.fnArray[i], a = ops.argsArray[i];
      if (f === O.save) stack.push(m);
      else if (f === O.restore) m = stack.pop() || m;
      else if (f === O.transform) m = U.transform(m, a);
      else if (f === O.paintFormXObjectBegin) { stack.push(m); if (a?.[0]) m = U.transform(m, a[0]); }
      else if (f === O.paintFormXObjectEnd) m = stack.pop() || m;
      else if (f === O.paintImageXObject || f === O.paintInlineImageXObject || f === O.paintImageMaskXObject || f === O.paintJpegXObject || f === O.paintImageXObjectRepeat) paint();
    }
    if (boxes.length) out.set(n, boxes.map((b) => ({ ...b, W: vp.width, H: vp.height })));
    page.cleanup();
  }
  return out;
}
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
/** Pieces of one picture (tiles, a photo and its frame) become one box. */
export function mergeBoxes(boxes) {
  const merged = [];
  for (const b of [...boxes].sort((p, q) => p.y0 - q.y0)) {
    const o = merged.find((c) => b.x0 < c.x1 + 6 && b.x1 > c.x0 - 6 && b.y0 < c.y1 + 6 && b.y1 > c.y0 - 6);
    if (o) { o.x0 = Math.min(o.x0, b.x0); o.y0 = Math.min(o.y0, b.y0); o.x1 = Math.max(o.x1, b.x1); o.y1 = Math.max(o.y1, b.y1); } else merged.push({ ...b });
  }
  return merged;
}
