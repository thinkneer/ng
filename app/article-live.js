// Picks the article out of a news page's HTML for the reader (#/articles/<id>/read): headline, writer, date and the text
// itself, without menus, ads, comments or scripts. Everything is rebuilt from plain text, so nothing of the page's own
// code, styling or tracking reaches the app. A paid article is not opened: `paid` sends the reader to the site.
const JUNK = 'script, style, noscript, template, iframe, form, button, nav, aside, footer, svg, video, audio, figure, select, [hidden], [aria-hidden="true"], #comments, .comments, .comment-list, .comment-content, .related-posts, .newsletter, .advertisement';
const clean = (s) => String(s || '').replace(/[\s\u00a0]+/g, ' ').trim();
const words = (s) => (s.match(/\S+/g) || []).length;

function linkedData(doc) {
  const out = [];
  const walk = (x) => { if (Array.isArray(x)) x.forEach(walk); else if (x && typeof x === 'object') { out.push(x); if (x['@graph']) walk(x['@graph']); } };
  for (const s of doc.querySelectorAll('script[type="application/ld+json"]')) { try { walk(JSON.parse(s.textContent)); } catch { /* broken data: ignore */ } }
  return out.find((x) => /Article|BlogPosting|Report/.test([x['@type']].flat().join(' '))) || out.find((x) => x.author) || {};
}
/** "Headline | Site name" → "Headline": some sites add their own name to the shared title. */
function headline(title, site) {
  const m = site && title.match(/^(.+\S)\s+[|–—-]\s+([^|]+)$/);
  return m && m[2].toLowerCase() === site.toLowerCase() ? m[1] : title;
}

/** HTML → { title, author, published, site, url, paid, blocks: [{ k: 'h2'|'h3'|'p'|'li'|'quote', t }], words } */
export function extract(html) {
  const doc = new DOMParser().parseFromString(html, 'text/html'); // parsed, never run
  const meta = (...names) => { for (const n of names) { const v = clean(doc.querySelector(`meta[property="${n}"], meta[name="${n}"]`)?.content); if (v) return v; } return ''; };
  const ld = linkedData(doc);
  const url = doc.querySelector('link[rel="canonical"]')?.getAttribute('href') || meta('og:url');
  const info = {
    title: meta('og:title', 'twitter:title') || clean(doc.querySelector('h1')?.textContent) || clean(doc.title),
    author: clean([ld.author].flat().map((a) => (typeof a === 'string' ? a : a?.name)).filter(Boolean).join(', ')) || meta('author'),
    published: String(ld.datePublished || meta('article:published_time') || '').slice(0, 10),
    site: meta('og:site_name') || clean(ld.publisher?.name),
    url: /^https?:\/\//i.test(url) ? url : '',
    paid: /^false$/i.test(String(ld.isAccessibleForFree ?? '')) || /^(locked|metered)$/i.test(meta('article:content_tier')),
  };
  info.title = headline(info.title, info.site);
  doc.querySelectorAll(JUNK).forEach((x) => x.remove());
  // sites that write paragraphs as bare <div>s: a div holding only words and inline tags counts as a paragraph
  for (const d of doc.querySelectorAll('div')) {
    if (words(d.textContent) < 8 || d.querySelector('div, p, ul, ol, table, section, article, h1, h2, h3, h4, h5, blockquote')) continue;
    const p = doc.createElement('p'); p.append(...d.childNodes); d.replaceWith(p);
  }
  // the text's home: the element whose own paragraphs hold the most words (its parent gets half, for split layouts)
  const score = new Map();
  const give = (el, n) => { if (el && el !== doc.documentElement) score.set(el, (score.get(el) || 0) + n); };
  for (const p of doc.querySelectorAll('p')) {
    const n = words(p.textContent); if (n < 8) continue;
    const linked = [...p.querySelectorAll('a')].reduce((k, a) => k + words(a.textContent), 0);
    if (linked > n / 2) continue;
    give(p.parentElement, n); give(p.parentElement?.parentElement, n / 2);
  }
  let home = null, best = 0;
  for (const [el, n] of score) { const s = n * (el.closest('article, [itemprop="articleBody"], main') ? 1.3 : 1); if (s > best) { best = s; home = el; } }
  const blocks = [];
  const push = (k, el) => {
    const t = clean(el.textContent); if (!t) return;
    const links = [...el.querySelectorAll('a')], linked = links.reduce((n, a) => n + words(a.textContent), 0);
    if (links.length && linked > words(t) * 0.6 && k !== 'quote') return; // "Also read: …"
    if (blocks[blocks.length - 1]?.t !== t) blocks.push({ k, t });
  };
  // the opening paragraphs sometimes sit in a box of their own just before the text (a "Show full article" button between)
  for (let box = home?.parentElement?.firstElementChild; box && box !== home; box = box.nextElementSibling) {
    for (const p of box.matches('p') ? [box] : box.querySelectorAll('p')) {
      const t = clean(p.textContent);
      if (words(t) >= 25 && /[.!?…][”’"')]*$/.test(t)) push('p', p); // whole sentences, not a "By … · Updated … · 3 min read" line
    }
  }
  for (const el of home ? home.querySelectorAll('h2, h3, h4, p, li, blockquote') : []) {
    if (el.parentElement.closest('blockquote, li') && home.contains(el.parentElement.closest('blockquote, li'))) continue;
    push({ H2: 'h2', H3: 'h3', H4: 'h3', LI: 'li', BLOCKQUOTE: 'quote' }[el.tagName] || 'p', el);
  }
  while (blocks.length && /^h[23]$/.test(blocks[blocks.length - 1].k)) blocks.pop();
  return { ...info, blocks, words: blocks.reduce((n, b) => n + words(b.t), 0) };
}

/** The blocks as a .prose element for the reader. */
export function toNode(blocks) {
  const root = document.createElement('div'); root.className = 'prose';
  let list = null, h = 0;
  for (const b of blocks) {
    if (b.k !== 'li') list = null;
    else if (!list) { list = document.createElement('ul'); root.append(list); }
    const el = document.createElement(b.k === 'quote' ? 'blockquote' : b.k);
    el.textContent = b.t;
    if (/^h[23]$/.test(b.k)) el.id = `live-${++h}`;
    (list || root).append(el);
  }
  for (const el of root.children) el.dataset.chunk = '0';
  return root;
}
