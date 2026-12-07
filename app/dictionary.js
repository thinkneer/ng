// Dictionary: one book of words and terms for every class and subject.
// Data: data/dictionary/<letter>.json (full entries, validated by build-index) and
//       data/dictionary-index.json (id, word, kind, short line, subjects, classes, chapters it appears in).
// Notes link a word with [[word]] or [[shown|entry-id]]; markdown.js turns that into <a class="dw" data-w="id">,
// and a tap opens showWord(): the meaning in a sheet, with "Open in Dictionary" (#/dictionary/<id>).
import { esc, openSheet, icon } from './ui.js';
import { parseHash } from './router.js';

const BASE = new URL('../data/', import.meta.url).href;
const letters = new Map();
let indexP = null;

export const KINDS = { quote: 'Great line', word: 'Word', phrase: 'Phrase', idiom: 'Idiom', literary: 'Literary term', grammar: 'Grammar', term: 'Subject term' };

/** All entries of one letter (cached). */
async function letter(l) {
  if (!letters.has(l)) {
    const p = fetch(`${BASE}dictionary/${l}.json`).then((r) => (r.ok ? r.json() : { entries: [] })).then((d) => d.entries || []);
    p.catch(() => letters.delete(l));
    letters.set(l, p);
  }
  return letters.get(l);
}
export async function getEntry(id) {
  if (!/^[a-z]/.test(id || '')) return null;
  return (await letter(id[0]).catch(() => [])).find((e) => e.id === id) || null;
}
/** The search index: every entry, small fields only. */
export function getIndex() {
  indexP ||= fetch(`${BASE}dictionary-index.json`).then((r) => r.json()).then((d) => d.entries || []);
  indexP.catch(() => { indexP = null; });
  return indexP;
}
/** The sense that fits the page the student is on (same subject), else the first. */
export function senseFor(e, subject) {
  return e.senses.find((s) => s.subject && s.subject === subject) || e.senses.find((s) => !s.subject) || e.senses[0];
}

const SUBJECT_NAMES = { english: 'English', 'english-core': 'English', maths: 'Maths', physics: 'Physics', chemistry: 'Chemistry', biology: 'Biology', science: 'Science', 'social-science': 'Social Science', hindi: 'Hindi' };
export const subjectName = (id) => SUBJECT_NAMES[id] || id;

/** One entry as HTML: used by the sheet (compact) and the entry page (full). */
export function entryHtml(e, { subject = null, full = false } = {}) {
  if (e.kind === 'quote') return quoteHtml(e);
  const main = senseFor(e, subject);
  const senses = full ? e.senses : [main];
  const meta = [e.pos, e.say ? `say ${e.say}` : ''].filter(Boolean).map(esc).join(' · ');
  const list = (label, arr) => (arr?.length ? `<p class="dict__line"><span class="dict__label">${label}</span> ${arr.map(esc).join(', ')}</p>` : '');
  return `<div class="dict-entry">
    <div class="dict__head"><span class="dict__word">${esc(e.word)}</span><span class="chip chip--outline dict__kind">${esc(KINDS[e.kind] || e.kind)}</span></div>
    ${meta ? `<p class="dict__meta">${meta}</p>` : ''}
    <p class="dict__short">${esc(e.short)}</p>
    ${senses.map((s, i) => `<div class="dict__sense">
      ${full && senses.length > 1 ? `<span class="dict__num">${i + 1}</span>` : ''}
      <div>${s.subject && full ? `<span class="dict__subject">${esc(subjectName(s.subject))}</span> ` : ''}${esc(s.meaning)}
      ${s.example ? `<p class="dict__example">${esc(s.example)}</p>` : ''}</div></div>`).join('')}
    ${!full && e.senses.length > 1 ? `<p class="dict__more">${e.senses.length - 1} more meaning${e.senses.length > 2 ? 's' : ''} in the Dictionary</p>` : ''}
    ${list('Similar:', e.synonyms)}${list('Opposite:', e.opposites)}${full ? list('Forms:', e.forms) : ''}
    ${e.tip ? `<p class="dict__tip">${esc(e.tip)}</p>` : ''}
  </div>`;
}

/** A great line: the line, who wrote it and where, what it means, how to use it in an answer. */
function quoteHtml(e) {
  const s = e.senses[0];
  return `<div class="dict-entry dict-quote">
    <span class="chip chip--outline dict__kind">${esc(KINDS.quote)}</span>
    <blockquote class="dict-quote__line">${esc(e.word)}</blockquote>
    <p class="dict-quote__by">${esc(e.by)} · <i>${esc(e.from)}</i></p>
    <p class="dict__short">${esc(e.short)}</p>
    <p>${esc(s.meaning)}</p>
    ${e.use ? `<p class="dict__line"><span class="dict__label">In your exam:</span> ${esc(e.use)}</p>` : ''}
    ${e.tip ? `<p class="dict__tip">${esc(e.tip)}</p>` : ''}
  </div>`;
}

/** Tap on a linked word in the notes. */
export async function showWord(id) {
  const subject = parseHash().subjectId;
  const e = await getEntry(id).catch(() => null);
  const content = e
    ? `${entryHtml(e, { subject })}<a class="btn btn--secondary btn--block mt-4" href="#/dictionary/${esc(e.id)}">${icon('book')}<span>Open in Dictionary</span></a>`
    : `<p class="t-2">${navigator.onLine ? 'This word is not in the Dictionary yet.' : 'You are offline and this word is not saved yet.'}</p><a class="btn btn--secondary btn--block mt-4" href="#/dictionary">${icon('book')}<span>Open the Dictionary</span></a>`;
  const sheet = openSheet({ title: 'Dictionary', content });
  sheet.el.addEventListener('click', (ev) => { if (ev.target.closest('a[href^="#/dictionary"]')) sheet.close(); });
}
