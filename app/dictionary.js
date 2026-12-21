// Dictionary: one book of words and terms for every class and subject.
// Data: data/dictionary/<letter>.json (full entries, validated by build-index) and
//       data/dictionary-index.json (id, word, kind, short line, subjects, classes, chapters it appears in).
// Notes link a word with [[word]] or [[shown|entry-id]]; markdown.js turns that into <a class="dw" data-w="id">,
// and a tap opens showWord(): the meaning in a sheet, with "Open in Dictionary" (#/dictionary/<id>).
import { esc, openSheet, icon } from './ui.js';
import { parseHash } from './router.js';
import { canSpeak, wireSay } from './speak.js';

/** A speaker button for an English word (the phone's own voice; app/speak.js). Hindi words get none for now. */
const sayBtn = (e) => (canSpeak() && /^[A-Za-z]/.test(e.word) ? (wireSay(), `<button class="say-btn" type="button" data-say="${esc(e.word)}" aria-label="Hear ${esc(e.word)}">${icon('speaker')}</button>`) : '');

const BASE = new URL('../data/', import.meta.url).href;
const letters = new Map();
const indexes = new Map();
/** Word books: the one Dictionary, and the HVAC glossary (admin only, admin decision 12 Dec 2026; built from
 *  data/glossary/hvac/<letter>.json). Pages of the HVAC class link their [[words]] to the glossary. */
export const BOOKS = {
  dictionary: { dir: 'dictionary', index: 'dictionary-index.json', route: '#/dictionary', title: 'Dictionary' },
  hvac: { dir: 'glossary/hvac', index: 'glossary/hvac-index.json', route: '#/glossary', title: 'HVAC glossary' },
};
/** Which word book a class's notes link to. */
export const bookFor = (classId) => (String(classId) === 'hvac' ? 'hvac' : 'dictionary');

export const KINDS = { quote: 'Great line', word: 'Word', phrase: 'Phrase', idiom: 'Idiom', literary: 'Literary term', grammar: 'Grammar', term: 'Subject term' };

/** All entries of one letter (cached). */
async function letter(l, book = 'dictionary') {
  const key = `${book}/${l}`;
  if (!letters.has(key)) {
    const p = fetch(`${BASE}${BOOKS[book].dir}/${l}.json`).then((r) => (r.ok ? r.json() : { entries: [] })).then((d) => d.entries || []);
    p.catch(() => letters.delete(key));
    letters.set(key, p);
  }
  return letters.get(key);
}
export async function getEntry(id, book = 'dictionary') {
  if (!/^[a-z]/.test(id || '')) return null;
  return (await letter(id[0], book).catch(() => [])).find((e) => e.id === id) || null;
}
/** The search index of a word book: every entry, small fields only. */
export function getIndex(book = 'dictionary') {
  if (!indexes.has(book)) {
    const p = fetch(`${BASE}${BOOKS[book].index}`).then((r) => r.json()).then((d) => d.entries || []);
    p.catch(() => indexes.delete(book));
    indexes.set(book, p);
  }
  return indexes.get(book);
}
/** The sense that fits the page the student is on (same subject), else the first. */
export function senseFor(e, subject) {
  return e.senses.find((s) => s.subject && s.subject === subject) || e.senses.find((s) => !s.subject) || e.senses[0];
}

const SUBJECT_NAMES = { 'hvac-mastery': 'HVAC Mastery', 'rac-iitkgp': 'RAC (IIT Kharagpur)', 'hvac-history': 'HVAC History', english: 'English', 'english-core': 'English', 'english-elective': 'English Elective', history: 'History', 'feynman-1': 'Feynman Lectures', maths: 'Maths', physics: 'Physics', chemistry: 'Chemistry', biology: 'Biology', science: 'Science', 'social-science': 'Social Science', hindi: 'Hindi', 'hindi-foundations': 'हिन्दी भाषा की नींव', 'english-foundations': 'Foundations of English', ielts: 'IELTS', 'pursuit-ai': 'AI', 'econ-first-principles': 'Economics' };
export const subjectName = (id) => SUBJECT_NAMES[id] || id;

const isHindi = (e) => /[\u0900-\u097F]/.test(e.word);
/** Labels in the entry's own language (Hindi words get Hindi labels). */
const LABELS = {
  en: { story: 'Word story', similar: 'Similar', opposite: 'Opposite', shades: 'How they differ:', goes: 'Goes with', forms: 'Forms:' },
  hi: { story: 'शब्द की कहानी', similar: 'पर्यायवाची', opposite: 'विलोम', shades: 'अंतर:', goes: 'ऐसे प्रयोग होता है', forms: 'रूप:' },
};

/** One entry as HTML: used by the sheet (compact) and the entry page (full).
 *  `link(word)` (entry page only) returns the route of another entry with that word, so similar and opposite words open it. */
export function entryHtml(e, { subject = null, full = false, link = null } = {}) {
  if (e.kind === 'quote') return quoteHtml(e);
  const L = LABELS[isHindi(e) ? 'hi' : 'en'];
  const main = senseFor(e, subject);
  const senses = full ? e.senses : [main];
  const meta = [e.pos, e.say ? `say ${e.say}` : ''].filter(Boolean).map(esc).join(' · ');
  const list = (label, arr) => (arr?.length ? `<p class="dict__line"><span class="dict__label">${label}</span> ${arr.map(esc).join(', ')}</p>` : '');
  const chips = (label, arr, cls) => (arr?.length ? `<div class="dict__words ${cls}"><span class="dict__label">${label}</span><span class="dict__chips">${arr.map((w) => {
    const href = link?.(w);
    return href ? `<a class="dict__w is-link" href="${esc(href)}">${esc(w)}</a>` : `<span class="dict__w">${esc(w)}</span>`;
  }).join('')}</span></div>` : '');
  const syn = full ? e.synonyms : e.synonyms?.slice(0, 4);
  return `<div class="dict-entry">
    <div class="dict__head"><span class="dict__word">${esc(e.word)}</span>${sayBtn(e)}<span class="chip chip--outline dict__kind">${esc(KINDS[e.kind] || e.kind)}</span></div>
    ${meta ? `<p class="dict__meta">${meta}</p>` : ''}
    <p class="dict__short">${esc(e.short)}</p>
    ${senses.map((s, i) => `<div class="dict__sense">
      ${full && senses.length > 1 ? `<span class="dict__num">${i + 1}</span>` : ''}
      <div>${s.subject && full ? `<span class="dict__subject">${esc(subjectName(s.subject))}</span> ` : ''}${esc(s.meaning)}
      ${s.example ? `<p class="dict__example">${esc(s.example)}</p>` : ''}</div></div>`).join('')}
    ${!full && e.senses.length > 1 ? `<p class="dict__more">${e.senses.length - 1} more meaning${e.senses.length > 2 ? 's' : ''} in the Dictionary</p>` : ''}
    ${chips(L.similar, syn, 'dict__words--syn')}
    ${full && e.shades ? `<p class="dict__shades"><span class="dict__label">${L.shades}</span> ${esc(e.shades)}</p>` : ''}
    ${chips(L.opposite, e.opposites, 'dict__words--opp')}
    ${full && e.goes_with?.length ? `<div class="dict__goes"><span class="dict__label">${L.goes}</span><ul>${e.goes_with.map((g) => `<li>${esc(g)}</li>`).join('')}</ul></div>` : ''}
    ${e.origin ? `<div class="dict__story"><span class="dict__story-k">${L.story}</span><p>${esc(e.origin)}</p></div>` : ''}
    ${full ? list(L.forms, e.forms) : ''}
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
  const { subjectId: subject, classId } = parseHash();
  const book = bookFor(classId);
  const B = BOOKS[book];
  const e = await getEntry(id, book).catch(() => null);
  const content = e
    ? `${entryHtml(e, { subject })}<a class="btn btn--secondary btn--block mt-4" href="${B.route}/${esc(e.id)}">${icon('book')}<span>Open in ${esc(B.title)}</span></a>`
    : `<p class="t-2">${navigator.onLine ? `This word is not in the ${esc(B.title)} yet.` : 'You are offline and this word is not saved yet.'}</p><a class="btn btn--secondary btn--block mt-4" href="${B.route}">${icon('book')}<span>Open the ${esc(B.title)}</span></a>`;
  const sheet = openSheet({ title: B.title, content });
  sheet.el.addEventListener('click', (ev) => { if (ev.target.closest(`a[href^="${B.route}"]`)) sheet.close(); });
}
