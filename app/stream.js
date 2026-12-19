// Streamed books (Niyaz, 19 Dec 2026; pilot अंधेर नगरी): the site stores no text. When a reader opens the book,
// this phone fetches the pages live from Wikisource's open API (CORS: origin=*) and turns them into our reader's
// Markdown (headings, paragraphs, verse, speakers). Nothing is saved by the app: only the browser's normal HTTP cache.
// data/library.json → works[].stream = { source: "wikisource", site: "hi.wikisource.org", pages: ["Title", …], play? }
// Only public-domain works (build-index checks the copyright rule) and only *.wikisource.org (open licence, open API).

const SITE = /^[a-z]{2,3}\.wikisource\.org$/;
const TIMEOUT = 20000;

export class StreamError extends Error {
  constructor(kind, detail = '') { super(`${kind}${detail ? ': ' + detail : ''}`); this.kind = kind; } // kind: offline | source | blocked | empty
}

/** The page's own address on the source, for "Read it there" links. */
export const pageUrl = (s, title) => `https://${s.site}/wiki/${encodeURIComponent(title.replace(/ /g, '_')).replace(/%2F/g, '/')}`;

async function fetchPage(site, title) {
  const q = new URLSearchParams({ action: 'parse', format: 'json', formatversion: '2', origin: '*', prop: 'text', page: title, redirects: '1', disableeditsection: '1', disablelimitreport: '1', maxage: '86400', smaxage: '86400' });
  const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), TIMEOUT);
  let r;
  try { r = await fetch(`https://${site}/w/api.php?${q}`, { signal: ctl.signal, credentials: 'omit', referrerPolicy: 'no-referrer' }); }
  catch (e) { throw new StreamError(navigator.onLine === false ? 'offline' : 'source', e.name === 'AbortError' ? 'timed out' : e.message); }
  finally { clearTimeout(t); }
  if (r.status === 429) throw new StreamError('blocked', 'too many requests');
  if (!r.ok) throw new StreamError('source', `HTTP ${r.status}`);
  const j = await r.json().catch(() => null);
  if (!j || j.error || !j.parse?.text) throw new StreamError('source', j?.error?.info || 'no text');
  return j.parse.text;
}

/** Fetch every page of the book (in order) and return one Markdown text for the reader. */
export async function streamBook(s) {
  if (s?.source !== 'wikisource' || !SITE.test(s.site || '')) throw new StreamError('source', 'not an allowed source');
  if (navigator.onLine === false) throw new StreamError('offline');
  const pages = await Promise.all(s.pages.map((p) => fetchPage(s.site, p)));
  const md = pages.map((h) => toMarkdown(h, { play: !!s.play })).join('\n\n').trim();
  if (md.length < 200) throw new StreamError('empty');
  return md;
}

// ---------- Wikisource HTML → our Markdown ----------
const esc = (t) => t.replace(/[\\`*_[\]<>#|]/g, (c) => '\\' + c);
const hesc = (t) => t.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const tidy = (t) => t.replace(/([।॥])\*+/g, '$1').replace(/[\u200b\ufeff\u00ad]/g, '').replace(/[ \t\r\n\u00a0]+/g, ' ').trim();
const HEAD = /(अंक|दृश्य|अध्याय|सर्ग|खंड|भाग|^Act\b|^Scene\b|^Chapter\b|^Book\b|^Part\b|^Canto\b)/i;
const SPEAKER = /^([^\s–—()]{1,18}(?: [^\s–—()]{1,12})?॰?)\s*(?:–{1,2}|—{1,2}|-{2})\s*/;

// Text of a node with <br> kept as line breaks.
function lines(el) {
  const c = el.cloneNode(true);
  c.querySelectorAll('br').forEach((b) => b.replaceWith('\u2063'));
  return c.textContent.split('\u2063').map(tidy).filter(Boolean);
}
const big = (el) => !!el.querySelector('.x-larger, .xx-larger, .xxx-larger, .larger, [style*="font-size"]');
const allBold = (el) => { const t = tidy(el.textContent); const b = [...el.querySelectorAll('b, strong')].map((x) => tidy(x.textContent)).join(' '); return t && b.length >= t.length - 1; };
const centred = (el) => !!el.closest('[style*="text-align:center"], [style*="text-align: center"], .center, center');

function para(t, play) {
  if (/^\(.*\)$/.test(t)) return `*${esc(t)}*`; // stage direction
  const m = play && t.match(SPEAKER);
  if (m && t.length > m[0].length) return `**${esc(m[1])}**—${esc(t.slice(m[0].length))}`;
  return esc(t);
}
const verse = (ls) => `<div class="verse">\n\n${ls.map(esc).join('\\\n')}\n\n</div>`;

export function toMarkdown(htmlText, { play = false } = {}) {
  const doc = new DOMParser().parseFromString(`<div id="ws-root">${htmlText}</div>`, 'text/html');
  const root = doc.getElementById('ws-root');
  // The source's furniture: header box, page numbers, editors' footnotes, edit links, pictures, styles
  root.querySelectorAll('#headerContainer, .ws-noexport, .noprint, .pagenum, .pagebreak, sup.reference, .references, .mw-references-wrap, .reflist, .mw-editsection, style, link, script, figure, img, table, hr, [style*="visibility:hidden"], [style*="display:none"]').forEach((n) => n.remove());
  // Text left between blocks where a printed page broke ("…सुंदर</span><p>दिखलाई…"): join it to the next paragraph
  const BLOCK = 'h1, h2, h3, h4, h5, h6, p, dd, div.poem, li';
  const walker = doc.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const loose = [];
  for (let n = walker.nextNode(); n; n = walker.nextNode()) if (tidy(n.textContent) && !n.parentElement.closest(BLOCK)) loose.push(n);
  for (const n of loose) {
    let top = n; while (top.parentElement && top.parentElement !== root && !top.parentElement.querySelector(BLOCK)) top = top.parentElement;
    const next = top.nextElementSibling;
    if (next?.matches('p')) next.prepend(tidy(n.textContent) + ' ');
    else { const p = doc.createElement('p'); p.textContent = tidy(n.textContent); top.before(p); }
    n.remove();
  }
  const out = [];
  const blocks =root.querySelectorAll('h1, h2, h3, h4, h5, h6, p, dd, div.poem, li');
  for (const el of blocks) {
    if (el.closest('div.poem') && !el.matches('div.poem')) continue;
    if (el.matches('dd') && el.querySelector('dd, p')) continue;
    if (el.matches('div.poem')) { const ls = lines(el); if (ls.length) out.push(verse(ls)); continue; }
    const ls = lines(el);
    if (!ls.length) continue;
    const t = tidy(ls.join(' '));
    if (/^\[?[०-९\d]+\]?$/.test(t)) continue; // stray footnote numbers
    if (/^h\d$/i.test(el.tagName) || ((big(el) || allBold(el)) && t.length < 40 && HEAD.test(t))) { out.push(`## ${esc(t)}`); continue; }
    if (big(el) || (allBold(el) && t.length < 60)) { out.push(`<p class="st-c"><b>${hesc(t)}</b></p>`); continue; }
    if (centred(el) && t.length < 80) { out.push(ls.map((l) => `<p class="st-c">${/^\(.*\)$/.test(l) ? `<i>${hesc(l)}</i>` : hesc(l)}</p>`).join('\n')); continue; }
    if (ls.length >= 3 && ls.every((l) => l.length < 70)) { out.push(verse(ls)); continue; }
    out.push(para(t, play));
  }
  return out.join('\n\n');
}
