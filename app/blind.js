// Rolling blind (Niyaz, 19 Dec 2026: "page doesn't move at all, the next page's lines start coming at the top"):
// hands-free reading in Scroll mode where no text ever slides, so an AMOLED screen leaves no smear. The screen holds
// one still page; a thin gold line moves down it behind the reader, line by line, and above that line the old lines
// are already the next page's. When the page is read, the next page is simply in place.
// How: a copy of the book sits in an overlay clipped to the rows above the line, placed where the next page will be;
// at the end of the page the real book jumps there (invisible: the copy already showed it) and the copy starts again.
import { store } from './store.js';
import { icon } from './ui.js';

const KEY = 'reader.blind';
const MIN = 4, MAX = 60;

/** Horizontal bands (lines of text, pictures) of `root` between y0 and y1 in viewport coordinates. */
function bands(root, y0, y1) {
  const out = [];
  const w = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
    acceptNode(n) {
      if (n.nodeType === 1) {
        if (n.hidden || n.matches('script, style, .rd__blind')) return NodeFilter.FILTER_REJECT;
        const r = n.getBoundingClientRect();
        if (r.bottom < y0 || r.top > y1 || (!r.width && !r.height)) return NodeFilter.FILTER_REJECT;
        if (n.matches('img, svg, video, canvas, hr, .katex-display, .ch-open__art, figure.ink')) { out.push([r.top, r.bottom]); return NodeFilter.FILTER_REJECT; }
        return NodeFilter.FILTER_SKIP;
      }
      return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
    },
  });
  const range = document.createRange();
  while (w.nextNode()) { range.selectNodeContents(w.currentNode); for (const r of range.getClientRects()) if (r.height > 2 && r.bottom > y0 && r.top < y1) out.push([r.top, r.bottom]); }
  out.sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (const [t, b] of out) { const m = merged[merged.length - 1]; if (m && t < m[1] - 3) m[1] = Math.max(m[1], b); else merged.push([t, b]); }
  return merged;
}

export function setupBlind({ rd, stage, onStart }) {
  let on = false, running = false, timer = 0, page = null, ui = null, ours = false;
  const lpm = () => Math.max(MIN, Math.min(MAX, Number(store.get(KEY, 16)) || 16));
  const layer = document.createElement('div'); layer.className = 'rd__blind'; layer.setAttribute('aria-hidden', 'true');
  const win = document.createElement('div'); win.className = 'rd__blind-win'; layer.appendChild(win);
  const mask = document.createElement('div'); mask.className = 'rd__blind-mask';

  const bar = document.createElement('div'); bar.className = 'rd__blindbar'; bar.hidden = true;
  bar.innerHTML = `<button type="button" class="icon-btn" data-b="slower" aria-label="Slower">−</button><span class="tnum" data-b="speed"></span><button type="button" class="icon-btn" data-b="faster" aria-label="Faster">+</button><button type="button" class="icon-btn" data-b="play" aria-label="Play"></button><button type="button" class="icon-btn" data-b="stop" aria-label="Stop rolling page">${icon('x')}</button>`;
  rd.append(layer, bar);
  const paint = () => {
    bar.querySelector('[data-b="speed"]').textContent = `${lpm()} lines/min`;
    const p = bar.querySelector('[data-b="play"]'); p.innerHTML = icon(running ? 'pause' : 'play'); p.setAttribute('aria-label', running ? 'Pause' : 'Play');
    bar.classList.toggle('is-running', running);
  };
  bar.addEventListener('click', (e) => {
    const b = e.target.closest('[data-b]')?.dataset.b; if (!b) return;
    e.stopPropagation();
    if (b === 'slower' || b === 'faster') { store.set(KEY, lpm() + (b === 'faster' ? 2 : -2)); paint(); }
    else if (b === 'play') toggle();
    else if (b === 'stop') stop();
  });

  const visibleBottom = () => {
    const foot = rd.querySelector('#rd-foot'), fr = foot?.getBoundingClientRect();
    return Math.min(rd.clientHeight, fr && fr.height ? fr.top : rd.clientHeight) - 4;
  };
  const lineH = () => parseFloat(getComputedStyle(rd).fontSize) * 1.65;
  const scrollTo = (y) => { ours = true; rd.scrollTo({ top: y, behavior: 'instant' }); requestAnimationFrame(() => { ours = false; }); };

  // Measure the page on screen, find where the next one starts and lay the copy there.
  const build = () => {
    const S = rd.scrollTop, bottom = visibleBottom();
    const cur = bands(stage, 0, bottom).filter(([t]) => t >= 0);
    const full = cur.filter(([, b]) => b <= bottom);
    const cut = cur.find(([, b]) => b > bottom);
    const edge = cut ? cut[0] : (full.length ? full[full.length - 1][1] : bottom);
    const next = Math.min(rd.scrollHeight - rd.clientHeight, S + Math.max(lineH(), edge - 1));
    if (next <= S + 1) { page = { end: true, S, lines: full, i: 0 }; return; }
    const sr = stage.getBoundingClientRect();
    const copy = stage.cloneNode(true); copy.removeAttribute('id'); copy.classList.add('rd__blind-copy');
    Object.assign(copy.style, { position: 'absolute', left: sr.left + 'px', width: sr.width + 'px', top: (sr.top - (next - S)) + 'px', margin: 0 });
    win.replaceChildren(copy, mask); mask.style.top = '0px'; win.style.height = '0px';
    page = { S, next, lines: full.length ? full : [[0, bottom]], i: 0, copyBands: null, copy };
  };
  // the next page's line edges, so the blind never shows half a new line
  const copyEdges = () => { if (!page.copyBands) page.copyBands = bands(page.copy, 0, visibleBottom()).map(([, b]) => b); return page.copyBands; };
  const step = () => {
    if (!on || !running) return;
    if (!page) build();
    if (!page) return schedule();
    if (page.end) { stop(); return; }
    if (page.i >= page.lines.length) { // page read: the real book moves to where the copy already is
      scrollTo(page.next); win.style.height = '0px'; win.replaceChildren(); page = null;
      requestAnimationFrame(() => { if (!on) return; build(); schedule(); });
      return;
    }
    const [t, b] = page.lines[page.i++];
    // the line just read is hidden; the next page shows only whole lines above it, blank paper in between
    const edges = copyEdges().filter((e) => e <= b + 1);
    const last = edges.length ? edges[edges.length - 1] : 0;
    win.style.height = Math.max(0, Math.ceil(b) + 2) + 'px';
    mask.style.top = last + 'px';
    schedule(Math.max(1, Math.round((b - t) / lineH())));
  };
  const schedule = (n = 1) => { clearTimeout(timer); timer = setTimeout(step, n * 60000 / lpm()); };

  function start() {
    if (on) return; on = true; running = true;
    rd.classList.add('is-blind', 'is-immersed'); onStart?.();
    bar.hidden = false; paint();
    requestAnimationFrame(() => requestAnimationFrame(() => { build(); schedule(1); }));
  }
  function stop() {
    on = false; running = false; clearTimeout(timer); page = null;
    win.replaceChildren(); win.style.height = '0px'; bar.hidden = true;
    rd.classList.remove('is-blind');
  }
  function toggle() {
    if (!on) return;
    running = !running; paint();
    if (running) { if (!page) build(); schedule(1); } else clearTimeout(timer);
  }
  // the page moved under us (Contents, a picture settling): lay the page out again from where the reader is;
  // dragging the page by hand also pauses
  const reset = () => { page = null; win.replaceChildren(); win.style.height = '0px'; };
  const onScroll = () => { if (!on || ours) return; reset(); if (running) requestAnimationFrame(() => { if (on && running && !page) build(); }); };
  const onDrag = () => { if (!on || !running) return; running = false; clearTimeout(timer); paint(); };
  rd.addEventListener('scroll', onScroll, { passive: true });
  rd.addEventListener('touchmove', onDrag, { passive: true });
  rd.addEventListener('wheel', onDrag, { passive: true });
  return { start, stop, toggle, active: () => on, cleanup: () => { stop(); rd.removeEventListener('scroll', onScroll); rd.removeEventListener('touchmove', onDrag); rd.removeEventListener('wheel', onDrag); layer.remove(); bar.remove(); } };
}
