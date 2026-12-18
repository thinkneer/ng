// The book engine, shared by the app (app/books.js) and the map maker (scripts/bookmap.mjs): no DOM, no storage.
// PDF text → line segments → blocks (reflow), NCERT's pictures, and the per-chapter layout map (bookmap.json).
// A layout map holds positions and kinds only, never NCERT text: the text always comes from the student's own PDF.

/** Every page of an open pdf.js document as line segments (the stored form of a book's text). */
export async function readPages(lib, doc, onProgress) {
  const pages = [];
  for (let n = 1; n <= doc.numPages; n++) {
    const page = await doc.getPage(n);
    const vp = page.getViewport({ scale: 1 });
    const tc = await page.getTextContent();
    pages.push({ n, W: Math.round(vp.width), H: Math.round(vp.height), segs: segments(tc.items, vp, lib.Util).map((x) => ({ t: x.t, x0: +x.x0.toFixed(1), x1: +x.x1.toFixed(1), y: +x.y.toFixed(1), size: +x.size.toFixed(2) })) });
    page.cleanup();
    onProgress?.(n, doc.numPages);
  }
  return pages;
}

// Fake-bold and outlined titles are printed several times, each copy nudged a fraction of a point
// (Kaleidoscope: "I S" ×4 + "I Sell my Dreams" + "ell my Dreams" ×4; "Stop and Think" ×5).
// Keep one copy: drop a piece whose text lies inside a longer (or earlier equal) piece of the same size
// printed over the same spot. Words that merely repeat on a line sit elsewhere and stay.
function dropOverprint(its) {
  for (let i = 0; i < its.length; i++) {
    const a = its[i], sa = a.s.trim();
    if (!sa) continue;
    const tol = Math.max(1, 0.1 * a.size);
    a.gone = its.some((b, j) => {
      if (j === i || b.gone || Math.abs(b.size - a.size) > 0.05 * a.size || Math.abs(b.y - a.y) > tol) return false;
      const sb = b.s.trim();
      if (sb === sa) return j < i && Math.abs(b.x - a.x) <= tol; // the same words printed twice: keep the first
      if (sb.length <= sa.length || sa.length < 2) return false;
      // a piece of a longer copy, lying on its start or its end (never a letter inside a word: Hindi and kerned titles split into pieces)
      return (sb.startsWith(sa) && Math.abs(b.x - a.x) <= tol) || (sb.endsWith(sa) && Math.abs(b.x + b.w - (a.x + a.w)) <= tol);
    });
  }
  for (let i = its.length - 1; i >= 0; i--) if (its[i].gone) its.splice(i, 1);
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
  dropOverprint(its);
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
      if (cur && (gap > 2 * L.size || (gap > 0.6 * it.size && Math.abs(it.size - cur.lastSize) > 0.12 * cur.lastSize) || (gap > 1.2 * it.size && Math.abs(it.size - cur.lastSize) > 0.07 * cur.lastSize))) { segs.push(cur); cur = null; }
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
const ACT_RE = /^(act|scene)\s+([ivx]+|\d+|one|two|three|four|five)\b.{0,30}$/i;
const ACT = { test: (t) => ACT_RE.test(t) || ACT_RE.test(String(t).replace(/\b([A-Za-z]) (?=[A-Za-z])/g, '$1')) }; // (small caps: "S cene T wO")
const tidyAct = (t) => (ACT_RE.test(t) || !ACT.test(t) ? t : t.replace(/\b([A-Za-z]) (?=[A-Za-z])/g, '$1').toLowerCase().replace(/(^|\s)([a-z])/g, (m, a, b) => a + b.toUpperCase())); // "S cene T wO" → "Scene Two"
const WHO = /^[A-Za-z][A-Za-z. ]{0,28}(?:\s*\([^()]{1,40}\))? ?:$/;
const WHO_INLINE = /^((?:[A-Z][a-z]{0,3}\. )?[A-Za-z](?: ?[A-Za-z]){1,18}(?:\s*\([^()]{1,40}\))?) ?:\s+(\S.*)$/; // Iqbal: Why not? · Dr. MalIk: Sit down.
/** "P eter:" → "Peter", "Dr. MalIk:" → "Dr. Malik" */
/** a stage direction printed with the name ("Iqbal (a little loudly):") goes before the speech */
const direction = (t) => (String(t).match(/\(([^()]{1,40})\)\s*:?$/) || [])[1] || '';
const speaker = (t) => t.replace(/\s?:$/, '').replace(/\s*\([^()]*\)\s*$/, '').replace(/\b([A-Za-z]) (?=[a-z])/g, '$1').replace(/\s+/g, ' ').trim()
  .toLowerCase().replace(/(^|[\s.])([a-z])/g, (m, a, b) => a + b.toUpperCase());
const LABEL = /^(chapter|unit|lesson)\s+([a-z]+|\d+)$/i;
const SIDE_HEAD = /^(summary|exercises?|points to ponder|additional exercises|activity\s*[\d.]*|example\s*[\d.]+|solution|what you have learnt|questions|in-?text questions|think and act|let us recall|keywords?|key terms|glossary)\s*:?$/i;

/** Lines of the PDF → blocks. recipe (optional, from book.json) keeps only the chapter's own text. */
export function reflow(pages, recipe = null, { trace = false } = {}) {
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
  // a chapter's contents box set beside its opening text ("6.1 Origin of Life" / "6.2 Evolution of Life Forms - A" / "Theory" …)
  // is a side note too, even when its lines are long enough to pass for the main column (Biology, Class 12)
  for (const pg of pages) {
    const items = pg.segs.filter((s) => !s.side && /^\d{1,2}\.\d{1,2} [A-Z][a-z]/.test(s.t) && s.size < pg.body * 0.97);
    if (items.length < 3) continue;
    const x0 = Math.min(...items.map((s) => s.x0)), z = items[0].size;
    if (items.some((s) => Math.abs(s.x0 - x0) > 2 || Math.abs(s.size - z) > 0.3)) continue;
    const x1 = Math.max(...items.map((s) => s.x1)), y0 = Math.min(...items.map((s) => s.y)), y1 = Math.max(...items.map((s) => s.y)) + 2 * z;
    if (pg.segs.filter((s) => s.x0 > x1 && s.y >= y0 - z && s.y <= y1 && s.size >= pg.body * 0.97).length < 3) continue;
    for (const s of pg.segs) if (s.x0 >= x0 - 2 && s.x1 <= x1 + 2 && s.y >= y0 - 1 && s.y <= y1 && Math.abs(s.size - z) < 0.3) s.side = true;
  }
  // …except a numbered section heading set in the margin beside its first lines ("1.2 Expressing" / "Concentration of" / "Solutions"):
  // it stays, its lines joined into one, placed where it starts
  for (const pg of pages) {
    // (new objects, never edits: the phone keeps the pages it read and may reflow them again)
    const side = pg.segs.filter((s) => s.side).sort((a, b) => a.y - b.y), gone = new Set(), heads = new Map();
    for (const h of side) {
      if (gone.has(h) || heads.has(h) || !/^\d{1,2} ?\. ?\d{1,2}( ?\. ?\d{1,2}){0,2}\.?(\s*[A-Za-z].*)?$/.test(h.t) || h.size < pg.body * 0.97) continue;
      let t = h.t, last = h;
      for (const c of side) if (c !== h && !gone.has(c) && !heads.has(c) && c.y > last.y && c.y - last.y < 1.8 * h.size && Math.abs(c.size - h.size) < 0.5 && Math.abs(c.x0 - h.x0) < 30 && !/^\d{1,2} ?\. ?\d/.test(c.t)) { t += ' ' + c.t; gone.add(c); last = c; }
      heads.set(h, { ...h, t, side: false });
    }
    if (heads.size) pg.segs = pg.segs.filter((c) => !gone.has(c)).map((c) => heads.get(c) || c);
  }
  // a recipe's "beside": smaller type set beside the text on the same lines (Flamingo's margin questions) is a side note too
  if (recipe?.beside) for (const pg of pages) {
    for (const s of pg.segs) if (pg.segs.some((b) => s.size < b.size * 0.96 && b.t.length > 10 && (b.x1 < s.x0 - 6 || b.x0 > s.x1 + 6) && Math.abs(b.y - s.y) < 1.2 * b.size)) s.side = true;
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
    const at = (s, a) => { if (!a) return false; const t = normLine(s.t); if (a[0] === '=') return t === normLine(a.slice(1)); const n = normLine(a); return t === n || (n.length > 3 && t.startsWith(n)); }; // "=Nuclei": the whole line, not a line that starts with it
    let on = !recipe.start_after && !recipe.start_at, done = false, skipping = null, nextSkip = 0;
    const play = !!recipe.play; // a play: speaker names and "ACT II" sit outside the text column, so anchors are tested on them too
    for (const pg of pages) {
      const inRange = pg.n >= p0 && pg.n <= p1;
      pg.segs = pg.segs.filter((s) => {
        if (inRange && !done && s.side && on && recipe.end_before?.[0] === '=' && at(s, recipe.end_before)) { done = true; return false; } // (a whole-line end, "=Summary", may sit in the margin)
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
      if (recipe.sideheads && kept && top && top[0] < kept && (h.get(kept) || 0) >= 200) pg.body = kept; // a page crowded with smaller source boxes still has the book's text size (History)
      if (recipe.play && kept) pg.body = kept; // plays: a page of small stage directions does not make the speeches headings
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
  const push = () => { if (cur) { cur.t = cur.t.replace(/\s+/g, ' ').trim(); if (cur.t) blocks.push({ k: cur.k, t: cur.t, p: cur.p, y: cur.y, y1: cur.y1, z: cur.z, ...(cur.gap ? { gap: true } : {}), ...(cur.who ? { who: cur.who } : {}), ...(trace ? { src: cur.src, ...(cur.w ? { w: true } : {}) } : {}) }); } cur = null; };
  let whoLine = null; // the speaker label line that goes with the next speech
  for (const pg of pages) {
    const rights = pg.segs.filter((s) => s.t.length > 30).map((s) => s.x1).sort((a, b) => a - b);
    const right = rights.length ? rights[Math.floor(rights.length * 0.9)] : pg.W;
    const vRight = Math.max(0, ...pg.segs.map((x) => x.x1)); // the widest line kept on this page (a poem: its right edge)
    let pageStart = true;
    for (let s of pg.segs) {
      const s0 = s;
      let k = kindOf(s, pg.body);
      // a page with little text can make body type look like a heading: a line that starts lower-case, runs on and follows text is text
      // a numbered side heading set in the book's own text size on a short line of its own ("1.2 Lines of communication", History)
      if (recipe?.sideheads && k === 'p' && /^\d{1,2}\.\d{1,2}\s+[A-Z“"‘]/.test(s.t) && s.t.length < 60 && !/[.,;:]$/.test(s.t) && s.x1 < right - 40) k = 'h2';
      if (k === 'h2' && cur?.k === 'p' && /^[a-z]/.test(s.t) && (s.t.split(/\s+/).length > 5 || (/[.!?]$/.test(s.t) && !/[.!?:;]$/.test(cur.t.trim())))) k = 'p';
      const body = pg.body;
      let join = false;
      if (play && k === 'h2') s = { ...s, t: tidyAct(s.t) };
      const inline = play && k === 'p' && s.t.match(WHO_INLINE), inl = inline && isWho(inline[1]) ? inline : null; // a label printed on the same line as its speech
      if (inl) { push(); who = speaker(inl[1]); dir = direction(inl[1]); s = { ...s, t: inl[2] }; }
      else if (k === 'who') { push(); who = speaker(s.t); dir = direction(s.t); whoLine = [pg.n, s0]; prev = s; pageStart = false; continue; } // the speech after it starts a new paragraph
      if (k === 'v') {
        // a verse line that is the wrapped end of the line before (indented far, starts lower-case) joins it
        const gap = prev && !pageStart ? s.y - prev.y : 0;
        if (cur?.k === 'v' && gap > 0 && gap < 1.5 * s.size && /^[a-z]/.test(s.t) && s.x0 > prev.x0 + 3 * body) join = true;
        // …or the line before ran to the poem's right edge without a stop and this short one carries on in lower case
        else if (cur?.k === 'v' && gap > 0 && gap < 1.35 * s.size && /^[a-z]/.test(s.t) && !/[.,;:!?’”"')—–-]$/.test(prev.t) && prev.x1 >= vRight - 2 && s.x0 <= prev.x0 + 3 * body && s.x1 - s.x0 < 0.5 * (vRight - s.x0)) join = true; // (a short tail, not a long line of its own)
        else { push(); cur = { k, t: s.t, p: pg.n, y: s.y, y1: s.y, z: s.size, gap: prev && (pageStart || gap > 1.55 * s.size || gap < 0) && blocks.length > 0, src: [[pg.n, s0]] }; prev = s; pageStart = false; continue; }
      } else if (cur && cur.k === k && (k === 'p' || k === 'small')) {
        const gap = s.y - prev.y;
        if (pageStart || gap < 0) join = !ends(cur.t) || (play && !!cur.who); // a new page or column: carry on a sentence that did not finish (a play: the speech, until the next speaker)
        else {
          // a short line ends a paragraph, unless this line is as narrow (text set beside a picture)
          const short = prev.x1 < (pg.cols ? prev.x0 + (right - prev.x0) * 0.75 : Math.min(right, s.x1) - 3 * body) && ends(prev.t);
          const indent = s.x0 > prev.x0 + 1.2 * body && !short && ends(prev.t); // text wrapped round a picture shifts its edge without starting a paragraph
          // (a play set with hanging indents: the speech's next lines sit to the right of its speaker's name)
          if (play && cur.who && cur.hang && cur.src.length === 1 && s.x0 > prev.x0 + 1.2 * body && gap < 2.0 * Math.max(s.size, prev.size)) { join = true; }
          else
          join = gap < (recipe?.stanzas ? 1.45 : 2.0) * Math.max(s.size, prev.size) && !short && !indent; // stanzas: a slightly wider gap is a new stanza
        }
      } else if (cur && cur.k === k && (k === 'h1' || k === 'h2' || k === 'h3') && !pageStart && !/^[IVX]{1,5}$/.test(s.t) && !(play && ACT.test(s.t))) {
        join = s.y - prev.y < 1.8 * s.size && !/^\d+(\.\d+)+\s/.test(s.t);
      }
      if (join) {
        cur.t = /[a-z]-$/.test(cur.t) && /^[a-z]/.test(s.t) ? cur.t.slice(0, -1) + s.t : `${cur.t} ${s.t}`;
        if (pg.n === cur.p && s.y > cur.y1) cur.y1 = s.y; // (a paragraph that runs onto the next page keeps its first page’s lines)
        cur.src.push([pg.n, s0]);
      } else { push(); cur = { k, t: s.t, p: pg.n, y: s.y, y1: s.y, z: s.size, src: [[pg.n, s0]] }; if (who && k === 'p') { cur.who = who; if (dir) cur.t = `(${dir}) ${cur.t}`; cur.w = true; if (inl) cur.hang = true; if (whoLine && !inl) cur.src.unshift(whoLine); } who = null; dir = ''; whoLine = null; }
      prev = s; pageStart = false;
      if (k !== 'p' && k !== 'small' && k !== 'h1' && k !== 'h2' && k !== 'h3' && k !== 'v') { push(); }
    }
  }
  push();
  if (recipe?.maths) mathsPass(blocks);
  // 7 · the recipe's sections: a marker before the line (or the words inside a paragraph) where each starts,
  //     naming the notes section it goes with
  if (recipe?.sections?.length) {
    let from = 0, secCarry = 0, marked = null;
    for (const sec of recipe.sections) {
      const a = normLine(sec.at);
      for (let i = from; i < blocks.length; i++) {
        const b = blocks[i]; const t = normLine(b.t); const at = t.indexOf(a);
        if (at < 0 || (b === marked && at === 0)) continue; // (a repeated anchor means the next place it appears)
        if (at > 0) {
          // split the paragraph where the section starts (positions agree: normLine only drops quotes and squeezes spaces)
          const cut = splitAt(b.t, a);
          if (cut > 0) {
            const one = { ...b, t: b.t.slice(0, cut).trim() }, two = { ...b, t: b.t.slice(cut).trim() };
            let carry = 0;
            if (b.src) {
              let n = 0, k = 0; for (; k < b.src.length; k++) { n += b.src[k][1].t.length + 1; if (n > cut) break; }
              one.src = b.src.slice(0, k + 1); two.src = b.src.slice(k + 1);
              if (!two.src.length) two.src = one.src.splice(-1);
              // (trace) the words of the shared line that belong to the new section
              else {
                // count the words before the next line starts (a word joined across a line-end hyphen makes counting from the end come out short)
                const head = two.src[0][1].t.split(/\s+/).filter(Boolean).slice(0, 4).join(' '), at = head ? two.t.indexOf(head) : -1;
                const rest = two.src.map(([, s]) => s.t).join(' ').split(/\s+/).filter(Boolean).length;
                carry = at >= 0 ? two.t.slice(0, at).split(/\s+/).filter(Boolean).length : Math.max(0, two.t.split(/\s+/).length - rest);
              }
            }
            blocks.splice(i, 1, one, two); i++;
            if (carry) secCarry = carry;
          }
        }
        blocks.splice(i, 0, { k: 'sec', t: sec.notes, p: blocks[i].p, ...(trace && secCarry ? { carry: secCarry } : {}) }); secCarry = 0;
        marked = blocks[i + 1]; from = i + 1; // past the marker: the next anchor may sit later in the same paragraph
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
    else if (run.some((b) => b.k === 'eq' || b.k === 'small')) { const n = all.match(NUM); out.push({ k: 'eq', t: n ? `Equation (${n[1]})` : 'Equation', p: run[0].p, y: run[0].y, y1: Math.max(...run.filter((b) => b.p === run[0].p).map((b) => b.y1 ?? b.y)), z: run[0].z, ...(run[0].src ? { src: run.flatMap((b) => b.src || []) } : {}) }); }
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


/* ---------- NCERT's own pictures ---------- */
/** Where each image is painted on the given pages: Map(page → [{x0, y0, x1, y1}]) in page units (y down). Join pieces with mergeBoxes. */
export async function pageImages(lib, doc, pageNums) {
  const O = lib.OPS, U = lib.Util;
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
      if (w >= 45 && h >= 45 && w * h >= 3600 && w * h < vp.width * vp.height * 0.85) boxes.push(b); // not specks or badges, not a page background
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
/** Pieces of one picture (tiles, a photo and its frame) become one box. */
export function mergeBoxes(boxes) {
  const merged = [];
  for (const b of [...boxes].sort((p, q) => p.y0 - q.y0)) {
    const o = merged.find((c) => b.x0 < c.x1 + 6 && b.x1 > c.x0 - 6 && b.y0 < c.y1 + 6 && b.y1 > c.y0 - 6);
    if (o) { o.x0 = Math.min(o.x0, b.x0); o.y0 = Math.min(o.y0, b.y0); o.x1 = Math.max(o.x1, b.x1); o.y1 = Math.max(o.y1, b.y1); } else merged.push({ ...b });
  }
  return merged;
}

/* ---------- book sections ↔ our notes sections ---------- */
const STOP = new Set('the and for with from into its our are was were has have that this these those what when where which how why of in on at to by an a as is be or not but all any can'.split(' '));
export const norm = (s) => String(s || '').toLowerCase().replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').replace(/[^a-z0-9ऀ-ॿ]+/g, ' ').replace(/\s+/g, ' ').trim();
const stem = (w) => w.length > 4 ? w.replace(/(ies)$/, 'y').replace(/(es|s)$/, '') : w;
export const words = (s) => norm(s).split(' ').filter((w) => w.length > 2 && !STOP.has(w)).map(stem);
/** Our notes' sections: heading, its "In one breath" line, and the slug the reader jumps to. */
export function notesSections(src) {
  const out = []; let cur = null;
  for (const line of String(src || '').replace(/\r\n/g, '\n').split('\n')) {
    const h = line.match(/^##\s+(.+)$/);
    if (h) { cur = { heading: h[1].replace(/\*\*/g, '').replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').trim(), breath: '' }; cur.slug = slug(cur.heading); out.push(cur); continue; }
    const m = line.match(/^\*\*(?:In one breath|एक साँस में):\*\*\s*(.+)$/);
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


/* ---------- NCERT's pictures on the chapter's pages ---------- */
/** Which image boxes are real pictures: not panels with text inside, not decorations repeated on many pages, only
 *  between the chapter's first and last line on the page; plus the empty band above a caption with no picture (a
 *  figure drawn with lines). imgs = pageImages(); pages = the PDF's segments. Returns Map(page → boxes, top to bottom). */
export function pictureBoxes(blocks, imgs, pages) {
  const byPage = new Map();
  for (const b of blocks) if (b.y != null) { const r = byPage.get(b.p) || { top: Infinity, bottom: -Infinity, list: [] }; r.top = Math.min(r.top, b.y - (b.z || 10)); r.bottom = Math.max(r.bottom, b.y1 ?? b.y); r.list.push(b); byPage.set(b.p, r); }
  const segsOf = (p) => pages.find((pg) => pg.n === p)?.segs || [];
  const key = (q) => [q.x0, q.y0, q.x1, q.y1].map((v) => Math.round(v / 8)).join(',');
  const seen = new Map(); for (const list of imgs.values()) for (const q of list) seen.set(key(q), (seen.get(key(q)) || 0) + 1);
  const texty = (q, p) => segsOf(p).filter((g) => g.t.length > 15 && g.x0 >= q.x0 - 2 && g.x1 <= q.x1 + 2 && g.y >= q.y0 && g.y <= q.y1).length > 2;
  const out = new Map();
  const first = Math.min(...byPage.keys());
  for (const [p, r] of byPage) {
    const W = pages.find((pg) => pg.n === p)?.W || 595, H = pages.find((pg) => pg.n === p)?.H || 842;
    // on the page the text starts, a picture above it (the writer's portrait beside the intro) stays;
    // the chapter header band at the top of the page (QR code, chapter-number art) does not
    let list = mergeBoxes((imgs.get(p) || []).filter((q) => seen.get(key(q)) < 3 && !texty(q, p)))
      .filter((q) => (q.y1 > r.top - 40 || (p === first && q.y0 > 0.22 * H)) && q.y0 < r.bottom + 40)
      // (the chapter's QR code: a small square on its first page)
      .filter((q) => !(p === first && q.x1 - q.x0 < 95 && Math.abs((q.x1 - q.x0) / Math.max(1, q.y1 - q.y0) - 1) < 0.03)).map((q) => ({ x0: q.x0, y0: q.y0, x1: q.x1, y1: q.y1, p }));
    // pictures side by side ((a), (b), (c) of one figure) are one figure, with the labels set round them
    list = rowMerge(list);
    const segs = segsOf(p), body = bodySize(segs), mine = new Set(r.list.flatMap((b) => (b.src || []).filter(([n]) => n === p).map(([, g]) => g)));
    const label = (g) => mine.has(g) && g.t.length <= 24 && (g.size < body * 0.95 || !/[a-z]{4,}/.test(g.t)) && !FIG.test(g.t);
    for (const q of list) for (const g of segs) {
      const cx = (g.x0 + g.x1) / 2, cy = g.y - 0.3 * g.size;
      if (label(g) && cx > q.x0 - 4 && cx < q.x1 + 4 && cy > q.y0 - 22 && cy < q.y1 + 22) { q.x0 = Math.min(q.x0, g.x0 - 2); q.x1 = Math.max(q.x1, g.x1 + 2); q.y0 = Math.min(q.y0, g.y - g.size - 2); q.y1 = Math.max(q.y1, g.y + 0.35 * g.size + 2); }
    }
    for (const f of r.list.filter((b) => b.k === 'fig')) {
      if (list.some((q) => q.y1 <= f.y && q.y1 > f.y - 60)) continue;
      // (a drawing's own labels, "10 N" or "(a)", sit in the band: only real text above it counts)
      const above = r.list.filter((b) => b !== f && (b.y1 ?? b.y) < f.y && (b.t.length > 40 || /^h/.test(b.k)) && !(b.y1 > f.y - (f.z || 10) * 1.6 && b.k === 'small')).map((b) => b.y1 ?? b.y);
      const y0 = (above.length ? Math.max(...above) : r.top) + 6, y1 = f.y - (f.z || 10) - 2;
      if (y1 - y0 > 24) list.push({ x0: W * 0.06, x1: W * 0.94, y0, y1, p, drawn: true });
    }
    if (list.length) out.set(p, list.sort((a, b) => a.y1 - b.y1));
  }
  return out;
}
function rowMerge(list) {
  let again = true;
  while (again) {
    again = false;
    for (let i = 0; i < list.length && !again; i++) for (let j = i + 1; j < list.length && !again; j++) {
      const a = list[i], b = list[j], ov = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0);
      if (ov > 0.5 * Math.min(a.y1 - a.y0, b.y1 - b.y0)) { a.x0 = Math.min(a.x0, b.x0); a.x1 = Math.max(a.x1, b.x1); a.y0 = Math.min(a.y0, b.y0); a.y1 = Math.max(a.y1, b.y1); list.splice(j, 1); again = true; }
    }
  }
  return list;
}
const bodySize = (segs) => { const h = new Map(); for (const g of segs) { const k = Math.round(g.size * 2) / 2; h.set(k, (h.get(k) || 0) + g.t.length); } return [...h.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] || 10; };
/** Blocks that are only a picture's labels ("A", "(b)", "6 N") belong to the picture, not the text. */
export function dropLabels(blocks, pics) {
  const inPic = (p, g) => (pics.get(p) || []).some((q) => { const cx = (g.x0 + g.x1) / 2, cy = g.y - 0.3 * g.size; return cx >= q.x0 && cx <= q.x1 && cy >= q.y0 && cy <= q.y1; });
  const out = [];
  for (const b of blocks) {
    // (a verse line or a whole sentence over a background picture is the text, not a label)
    if (b.src?.length && !['fig', 'h1', 'h2', 'label', 'sec', 'v'].includes(b.k) && b.t.split(/\s+/).length < 6 && b.src.every(([p, g]) => g.t.length <= 40 && inPic(p, g))) continue;
    // an "equation" made only of loose words is a badge or a stray label ("Next Level Up", "Displacement")
    if (b.k === 'eq' && b.src?.length && b.src.every(([, g]) => /^[A-Za-z][A-Za-z .,'’-]*$/.test(g.t))) continue;
    // a caption's second line (set small, straight under it) is the caption
    const f = out[out.length - 1];
    if (f?.k === 'fig' && b.k === 'small' && b.p === f.p && b.y - (f.y1 ?? f.y) > 0 && b.y - (f.y1 ?? f.y) < 1.7 * (f.z || 10) && b.src?.length) { f.t = `${f.t} ${b.t}`; f.y1 = b.y1; if (f.src) f.src = [...f.src, ...b.src]; continue; }
    out.push(b);
  }
  return out;
}
/** Lines of the page that overlap a box (painted white in its crop: they are in the reflowed text already). */
export const maskFor = (segs, q) => segs.filter((g) => g.x1 > q.x0 && g.x0 < q.x1 && g.y + 0.35 * g.size > q.y0 && g.y - g.size < q.y1).map((g) => [g.x0 - 1, g.y - 1.05 * g.size, g.x1 + 1, g.y + 0.4 * g.size]);

/* ---------- layout maps: bookmap.json ----------
   Made once per chapter by scripts/bookmap.mjs from the NCERT PDF (checked by eye, corrected by hand), applied on the
   phone to the student's own copy of the same file (same SHA-256). Positions and kinds only, never NCERT text.
   items, in reading order:
     [page, x0, y0, x1, y1, kind, flags?, notes?]   a box on the page (PDF units at scale 1, y down)
         kind: h1 · label · h2 · h3 · p · small · v (verse line) · fig (caption) · eq · pic · tab
         flags: "+" carries on the block before (a paragraph split by a page or a picture) · "|" a new stanza
                · "w" a speech that opens with its speaker's name
         notes: index into map.notes: this heading is explained by that notes section
     ["sec", j]   our notes section map.notes[j] starts here (an anchor inside the text, as recipe sections do)
   A line belongs to the first text box (in order) that holds its middle; pictures, tables and equations take what is
   left inside them (the labels of a diagram stay in the picture). */
export const MAP_TEXT = new Set(['h1', 'label', 'h2', 'h3', 'p', 'small', 'v', 'fig']);
const MAP_CROP = new Set(['eq', 'pic', 'tab']);
const midIn = (s, x0, y0, x1, y1) => { const cx = (s.x0 + s.x1) / 2, cy = s.y - 0.3 * s.size; return cx >= x0 && cx <= x1 && cy >= y0 && cy <= y1; };
const joinText = (a, b) => (/[a-z]-$/.test(a) && /^[a-z]/.test(b) ? a.slice(0, -1) + b : `${a} ${b}`);

/** Which segments each map item takes. Returns an array (one list per item). */
export function mapClaims(pages, map) {
  const byP = new Map(pages.map((pg) => [pg.n, pg]));
  const taken = new Set(), got = map.items.map(() => []);
  // a line goes to the smallest text box that holds its middle (a one-line box beats the paragraph round it);
  // pictures, tables and equations then take the lines left inside them
  const area = (e) => (e[3] - e[1]) * (e[4] - e[2]);
  const byPage = new Map(); map.items.forEach((e, i) => { if (e[0] !== 'sec') { const l = byPage.get(e[0]) || []; l.push(i); byPage.set(e[0], l); } });
  for (const [n, list] of byPage) {
    const pg = byP.get(n); if (!pg) continue;
    for (const text of [true, false]) for (const s of pg.segs) {
      if (taken.has(s)) continue;
      let best = -1; for (const i of list) { const e = map.items[i]; if (MAP_TEXT.has(e[5]) === text && midIn(s, e[1], e[2], e[3], e[4]) && (best < 0 || area(e) < area(map.items[best]))) best = i; }
      if (best >= 0) { taken.add(s); got[best].push(s); }
    }
  }
  return { got, taken };
}

/** The student's PDF (its segments) + the chapter's map → blocks for the reader, pictures included (k "pic"). */
export function applyMap(pages, map) {
  const { got } = mapClaims(pages, map);
  const byP = new Map(pages.map((pg) => [pg.n, pg]));
  const textSegs = new Set(); map.items.forEach((e, i) => { if (MAP_TEXT.has(e[5])) for (const s of got[i]) textSegs.add(s); });
  const blocks = [], match = new Map();
  let last = null, pendingSec = [], carry = '';
  map.items.forEach((e, i) => {
    // a section that starts inside a line: its first words come off the end of the block before
    if (e[0] === 'sec') { pendingSec.push(e[1]); if (e[2] && last) { const w = last.t.split(' '); carry = w.splice(-e[2]).join(' '); last.t = w.join(' '); } last = null; return; }
    const [p, x0, y0, x1, y1, k, f = '', nj] = e, segs = got[i];
    const add = (b) => { for (const j of pendingSec) blocks.push({ k: 'sec', t: map.notes?.[j] || '', p: b.p }); pendingSec = []; blocks.push(b); return b; };
    // painted out of a crop: the text's own lines, and any line the crop's edge cuts through
    const cut = (s) => textSegs.has(s) || s.x0 < x0 || s.x1 > x1 || s.y - s.size < y0 || s.y + 0.3 * s.size > y1;
    if (k === 'pic' || k === 'tab') { add({ k: 'pic', p, tab: k === 'tab', crop: { x0, y0, x1, y1 }, mask: maskFor((byP.get(p)?.segs || []).filter(cut), { x0, y0, x1, y1 }) }); last = null; return; }
    if (!segs.length && k !== 'eq') return;
    const t = segs.map((s) => s.t).reduce((a, b) => (a ? joinText(a, b) : b), '').replace(/\s+/g, ' ').trim();
    const y = segs.length ? segs[0].y : y1, ylast = segs.length ? Math.max(...segs.map((s) => s.y)) : y1, z = segs.length ? segs[0].size : 10;
    if (f.includes('+') && last && last.k === k) { last.t = joinText(last.t, t); if (last.p === p) last.y1 = Math.max(last.y1, ylast); return; }
    const b = { k, t: (carry ? `${carry} ` : '') + (t || (k === 'eq' ? 'Equation' : '')), p, y, y1: ylast, z }; carry = '';
    if (f.includes('|')) b.gap = true;
    if (k === 'h2') b.t = tidyAct(b.t);
    if (k === 'eq') { b.crop = { x0, y0, x1, y1 }; b.mask = maskFor((byP.get(p)?.segs || []).filter(cut), b.crop); }
    if (f.includes('w')) { const m = b.t.match(WHO_INLINE) || b.t.match(/^(.{1,60}?):\s+(\S.*)$/); if (m) { b.who = speaker(m[1]); const d = direction(m[1]); b.t = d ? `(${d}) ${m[2]}` : m[2]; } }
    add(b); last = MAP_CROP.has(k) ? null : b;
    if (nj != null) match.set(blocks.length - 1, nj);
  });
  return { blocks, match, notes: map.notes || [], stanzas: map.items.some((e) => e[6]?.includes('|')), title: blocks.find((b) => b.k === 'h1')?.t || '' };
}

/** Make a map from a traced reflow (reflow(pages, recipe, { trace: true })) and the pictures (pictureBoxes).
 *  heads: Map(block index → notes index) for books without recipe sections. Lines that a box would catch by mistake
 *  get one box each, so applyMap gives back exactly the blocks the reflow made. */
export function makeMap({ file, sha256, pages, flow, pics, notes = [], heads = new Map(), made }) {
  const items = [], want = [];
  const W = (p) => pages.find((pg) => pg.n === p)?.W || 595;
  const r = (v, up) => (up ? Math.ceil(v) : Math.floor(v));
  const boxOf = (segs, pad = 1) => [r(Math.min(...segs.map((s) => s.x0)) - pad), r(Math.min(...segs.map((s) => s.y - s.size)) - pad), r(Math.max(...segs.map((s) => s.x1)) + pad, 1), r(Math.max(...segs.map((s) => s.y + 0.3 * s.size)) + pad, 1)];
  const pend = new Map([...pics].map(([p, l]) => [p, l.slice()]));
  const flush = (p, y = Infinity) => { const l = pend.get(p) || []; while (l.length && l[0].y1 <= y + 2) { const q = l.shift(); items.push([p, r(q.x0), r(q.y0), r(q.x1, 1), r(q.y1, 1), 'pic']); want.push(null); } };
  const noteIdx = (t) => { let j = notes.indexOf(t); if (j < 0) { notes.push(t); j = notes.length - 1; } return j; };
  let page = 0;
  flow.blocks.forEach((b, bi) => {
    if (b.k === 'sec') { items.push(b.carry ? ['sec', noteIdx(b.t), b.carry] : ['sec', noteIdx(b.t)]); want.push(null); return; }
    if (!b.src?.length) return;
    if (b.p !== page && page) flush(page);
    if (!(b.k === 'v' && !b.gap) || b.p !== page) flush(b.p, b.y); // (a picture above a page's first verse line goes before it)
    page = b.p;
    // the block's lines, page by page
    const runs = []; for (const [p, s] of b.src) { const L = runs[runs.length - 1]; if (L && L.p === p) L.segs.push(s); else runs.push({ p, segs: [s] }); }
    if (b.k === 'eq') {
      for (const run of runs) { const [x0, y0, x1, y1] = boxOf(run.segs, 0); const z = run.segs[0].size; items.push([run.p, Math.max(0, x0 - 8), r(y0 - 0.3 * z), Math.min(W(run.p), x1 + 8), r(y1 + 0.3 * z, 1), 'eq']); want.push(run.segs); }
      return;
    }
    runs.forEach((run, ri) => {
      const f = (ri ? '+' : '') + (!ri && b.gap ? '|' : '') + (!ri && b.w ? 'w' : '');
      const it = [run.p, ...boxOf(run.segs), b.k, f];
      if (!ri && heads.has(bi)) it.push(heads.get(bi));
      while (it.length > 6 && (it[it.length - 1] === '' || it[it.length - 1] == null)) it.pop();
      items.push(it); want.push(run.segs);
    });
  });
  if (page) flush(page);
  for (const p of pend.keys()) flush(p);
  // check: does each box catch exactly its own lines? A box that does not becomes one box per line.
  const map = { file, sha256, pages: pages.length, made, checked: null, notes, items };
  for (let round = 0; round < 2; round++) {
    const { got } = mapClaims(pages, map);
    const out = [], outWant = [];
    map.items.forEach((it, i) => {
      const w = want[i];
      const same = !w || (got[i].length === w.length && w.every((s) => got[i].includes(s)));
      if (same || w.length < 2 || !MAP_TEXT.has(it[5])) { out.push(it); outWant.push(w); return; }
      w.forEach((s, k) => { const one = [it[0], ...boxOf([s], 0.5), it[5], k ? '+' : (it[6] || '')]; if (!k && it[7] != null) { one[6] ||= ''; one.push(it[7]); } while (one.length > 6 && (one[one.length - 1] === '' || one[one.length - 1] == null)) one.pop(); if (k && one.length === 6) one.push('+'); out.push(one); outWant.push([s]); });
    });
    map.items = out; want.splice(0, want.length, ...outWant);
  }
  const { got } = mapClaims(pages, map);
  const wrong = map.items.filter((it, i) => want[i] && !(got[i].length === want[i].length && want[i].every((s) => got[i].includes(s)))).length;
  return { map, wrong };
}
/** (map maker) A short line with "=" and the loose digits of printed fractions ("1 2 2 … = mgh") is an equation, and
 *  equation pieces that sit right under each other are one equation: shown as one crop of the page. */
export function tidyMaths(blocks) {
  const out = [];
  for (const b of blocks) {
    if ((b.k === 'p' || b.k === 'small') && b.src?.length && b.src.length <= 8 && b.t.length < 140 && b.src.every(([p]) => p === b.p) && /=/.test(b.t) && /(^|\s)(\d\s+){2,}/.test(b.t)) b.k = 'eq';
    const a = out[out.length - 1];
    if (b.k === 'eq' && a?.k === 'eq' && a.p === b.p && b.src?.length && a.src?.length && b.y - (a.y1 ?? a.y) < 2.4 * (b.z || 10)) { a.src = [...a.src, ...b.src]; a.y1 = Math.max(a.y1 ?? a.y, b.y1 ?? b.y); a.t = `${a.t} ${b.t}`; continue; }
    out.push(b);
  }
  return out;
}
