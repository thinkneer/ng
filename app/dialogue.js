// Coloured dialogue for English, Hindi and Library reading (Niyaz, 18 Dec 2026: "for short stories can dialogues
// be in golden … reading gets amazing"). The words inside quotation marks, marks included, get <span class="dlg">;
// styles/reader.css and tokens.css colour them soft gold on dark paper and deep amber-brown on light paper.
// The narration keeps the normal colour, and nobody gets a colour of their own (guessing the speaker is often wrong).
// Aa → "Colour dialogue" (on by default) sets <html data-dialogue="off">, which turns the colour off everywhere.
// Only the text changes colour: textContent stays the same, so highlights and search are unaffected.
import { store } from './store.js';

/** English and Hindi chapters (english-core, english-elective, hindi, english-foundations, hindi-foundations…). */
export const isLanguage = (sub) => /^(english|hindi)/.test(String(sub?.id || ''));

/** The reader's saved switch (stored with the other Aa settings). */
export const dialogueOn = () => (store.get('reader', {}) || {}).dialogue !== 'off';
export function applyDialoguePref(on = dialogueOn()) { document.documentElement.dataset.dialogue = on ? 'on' : 'off'; }

const SKIP = '.katex, code, pre, svg, script, style, h1, h2, h3, h4, h5, h6, .ngb, .box__label, .ft-breath__k, .dlg, math, button';
const BLOCK = 'p, li, dd, dt, td, th, figcaption, blockquote, summary, div, aside, section, article';
const RAW_MATH = /\$|\\\(|\\\[|\\ce\{/;
const done = new WeakSet();
const isLetter = (c) => !!c && /[\p{L}\p{N}]/u.test(c);
const isSpace = (c) => !c || /[\s([{—–\-"“]/.test(c);

/**
 * Colour the dialogue under `root` (a rendered .prose, or anything that holds some).
 * Blocks with maths not yet typeset wait for their section (the ng:chunk event), so KaTeX never sees a split formula.
 */
export function colourDialogue(root) {
  if (!root) return;
  applyDialoguePref();
  run(root);
  const listen = (p) => { if (p._dlg) return; p._dlg = true; p.addEventListener('ng:chunk', () => run(p)); };
  if (root.classList?.contains('prose')) listen(root);
  root.querySelectorAll?.('.prose').forEach(listen);
}

function run(root) {
  // text nodes grouped by their nearest block, in document order
  const groups = new Map();
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement.closest(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  while (w.nextNode()) {
    const n = w.currentNode, b = n.parentElement.closest(BLOCK) || root;
    if (done.has(b)) continue;
    if (!groups.has(b)) groups.set(b, []);
    groups.get(b).push(n);
  }
  for (const [b, nodes] of groups) {
    const t = b.textContent;
    if (!/["“”‘’]/.test(t)) continue;
    if (RAW_MATH.test(t) && !b.querySelector('.katex')) continue; // maths still raw: wait for its section
    done.add(b);
    paint(nodes);
  }
}

// One block: walk its characters across text nodes, keep the open/closed state, wrap the inside runs.
function paint(nodes) {
  let dbl = false, sgl = false, straight = false;
  const all = nodes.map((n) => n.nodeValue).join('');
  let at = 0;
  for (const n of nodes) {
    const v = n.nodeValue, runs = []; let cur = '', curIn = dbl || sgl;
    const push = (ch, inside) => { if (inside !== curIn && cur) { runs.push([cur, curIn]); cur = ''; } curIn = inside; cur += ch; };
    for (let i = 0; i < v.length; i++) {
      const c = v[i], prev = all[at + i - 1], next = all[at + i + 1];
      if (c === '“' && !dbl) { dbl = true; push(c, true); continue; }
      if (c === '”' && dbl && !straight) { push(c, true); dbl = false; sgl = false; continue; }
      if (c === '"') {
        if (dbl && straight) { push(c, true); dbl = false; sgl = false; straight = false; continue; }
        if (!dbl) { dbl = true; straight = true; push(c, true); continue; }
      }
      if (c === '‘' && !dbl && !sgl && isSpace(prev) && next && !/\s/.test(next)) { sgl = true; push(c, true); continue; }
      if (c === '’' && sgl && !dbl && !isLetter(next)) { push(c, true); sgl = false; continue; }
      push(c, dbl || sgl);
    }
    if (cur) runs.push([cur, curIn]);
    at += v.length;
    if (!runs.some(([, inside]) => inside)) continue;
    const frag = document.createDocumentFragment();
    for (const [text, inside] of runs) {
      if (!inside) { frag.appendChild(document.createTextNode(text)); continue; }
      const s = document.createElement('span'); s.className = 'dlg'; s.textContent = text; frag.appendChild(s);
    }
    n.replaceWith(frag);
  }
}
