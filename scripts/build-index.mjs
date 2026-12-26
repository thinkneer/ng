#!/usr/bin/env node
/**
 * build-index.mjs
 * Scans /content and /data, validates every JSON file against /schemas,
 * checks cross-references (chapter ids, unit ids, step marks, pattern totals)
 * and writes /data/index.json for the app.
 *
 * Usage:  node scripts/build-index.mjs            (writes index, exits 1 on any error)
 *         node scripts/build-index.mjs --check    (validate only, don't write)
 */
import { readFileSync, writeFileSync, readdirSync, existsSync, statSync, mkdirSync } from 'node:fs';
import { join, relative, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import Ajv from 'ajv';
import { refId, resolveRef, svgProblems, extractBlocks, validate as validateBlock } from '../app/blocks/parse.js';
import addFormats from 'ajv-formats';
import { STEPS as ROAD_STEPS, mileParts } from '../app/road.js';
import { MAPS } from '../app/maps.js';
import { SCENES, LAYERS } from '../app/class-optics.js';
import { extract } from '../app/extract.js';
import { rights as libraryRights, QUOTE_LIMITS, quoteWords } from '../app/library-rights.js';

// hoisted: used during the top-level scan below
const MUSTKNOW_HEADINGS = [
  'Most-repeated board questions',
  'Must-know lines and definitions',
  'Key formulas',
  'Answer skeletons',
  'Quick 1-mark facts (MCQ, A–R)',
  'Mark-losing traps',
];

// Cards: a chapter with notes but no cards.json is a warning until this date, then an error.
const CARDS_REQUIRED_FROM = '2026-12-01';
const TODAY = process.env.NG_TODAY || new Date().toISOString().slice(0, 10);
const missingCards = {}; // subject path → [chapter ids]
const cardMnemonics = [];
const memory = {}; // "<subject>/<chapter>" → memory tricks (ng-mnemonic blocks + mnemonic cards) → data/memory.json
const likely = {}; // class → stream → subject → chapter → its likely.json → data/likely.json

/** Prose only: interactive blocks and inline SVG drawings don't count towards length or reading time. */
function proseOf(text) { return text.replace(/^```ng-[a-z]+[\s\S]*?^```\s*$/gm, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' '); }

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const CHECK_ONLY = process.argv.includes('--check');
const errors = [];
const warnings = [];
const err = (file, msg) => errors.push(`${rel(file)}: ${msg}`);
const warn = (file, msg) => warnings.push(`${rel(file)}: ${msg}`);
const rel = (p) => relative(ROOT, p).replace(/\\/g, '/');

const ajv = new Ajv({ allErrors: true, strict: false });
addFormats(ajv);
const schemas = {};
for (const f of readdirSync(join(ROOT, 'schemas'))) {
  if (!f.endsWith('.schema.json')) continue;
  const name = f.replace('.schema.json', '');
  schemas[name] = ajv.compile(readJSON(join(ROOT, 'schemas', f)));
}

function readJSON(path) {
  try {
    return JSON.parse(readFileSync(path, 'utf8'));
  } catch (e) {
    err(path, `invalid JSON: ${e.message}`);
    return null;
  }
}

function validate(schemaName, path, data) {
  if (data == null) return false;
  const ok = schemas[schemaName](data);
  if (!ok) {
    for (const e of schemas[schemaName].errors) {
      err(path, `${e.instancePath || '/'} ${e.message}${e.params?.allowedValues ? ' (' + e.params.allowedValues.join(', ') + ')' : ''}`);
    }
  }
  return ok;
}

// ---------- data/suggestions.json (read and request: books like a finished book, names only; CLAUDE.md §6a) ----------
const suggestionChecks = [];
{
  const path = join(ROOT, 'data', 'suggestions.json');
  if (existsSync(path)) {
    const d = readJSON(path);
    if (validate('suggestions', path, d)) for (const [key, list] of Object.entries(d)) {
      if (key === 'note' || key === '$schema') continue;
      const ids = new Set();
      for (const s of list) { if (ids.has(s.id)) err(path, `${key}: duplicate suggestion id ${s.id}`); ids.add(s.id); }
      suggestionChecks.push({ path, key });
    }
  }
}

// ---------- data/mind-tools.json (Mind tools: the same for every member) ----------
{
  const path = join(ROOT, 'data', 'mind-tools.json');
  if (existsSync(path)) {
    const d = readJSON(path);
    const ids = new Set();
    if (d && !Array.isArray(d.tools)) err(path, '"tools" must be a list');
    for (const [k, t] of (d?.tools || []).entries()) {
      const where = `tools[${k}]${t?.id ? ' ' + t.id : ''}`;
      for (const key of ['id', 'title', 'colour', 'line', 'svg', 'idea', 'exam', 'paper']) if (typeof t?.[key] !== 'string' || !t[key].trim()) err(path, `${where}: missing "${key}"`);
      if (!t?.id) continue;
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(t.id)) err(path, `${where}: id must be lower-case words joined by hyphens`);
      if (ids.has(t.id)) err(path, `${where}: duplicate id`); ids.add(t.id);
      if (!/^[0-9A-Fa-f]{6}$/.test(t.colour || '')) err(path, `${where}: colour must be 6 hex digits without #`);
      for (const e of svgProblems(t.svg)) err(path, `${where}: ${e}`);
      if ((t.line || '').length > 80) warn(path, `${where}: line is ${t.line.length} characters (keep it under 80)`);
      const back = [t.idea, t.exam, t.paper].join(' ').length;
      if (back > 460) warn(path, `${where}: idea + exam + paper is ${back} characters (keep the back of the card under 460)`);
    }
  }
}

// ---------- data/library.json (Library: English and Hindi shelves, writers, works; CLAUDE.md §4g) ----------
// Chapter links are checked after the content walk (libraryChapterRoutes), when every chapter route is known.
const libraryChecks = [];
{
  const path = join(ROOT, 'data', 'library.json');
  if (existsSync(path)) {
    const d = readJSON(path);
    if (validate('library', path, d)) {
      const shelfIds = new Set(d.shelves.map((s) => s.id));
      const authors = new Map();
      for (const a of d.authors) {
        if (authors.has(a.id)) err(path, `duplicate author id ${a.id}`); authors.set(a.id, a);
        const words = (a.bio.match(/\S+/g) || []).length;
        if (words < 40 || words > 170) warn(path, `author ${a.id}: bio is ${words} words (aim for 60–150)`);
        if (a.portrait && !existsSync(join(ROOT, a.portrait.file))) err(path, `author ${a.id}: portrait ${a.portrait.file} not found`);
      }
      const ids = new Set();
      for (const w of d.works) {
        if (ids.has(w.id)) err(path, `duplicate work id ${w.id}`); ids.add(w.id);
        if (!w.by && !w.by_name) err(path, `work ${w.id}: needs "by" (author id) or "by_name"`);
        if (w.by && !authors.has(w.by)) err(path, `work ${w.id}: no author "${w.by}"`);
        for (const s of w.shelves) if (!shelfIds.has(s)) err(path, `work ${w.id}: no shelf "${s}"`);
        const ft = join(ROOT, 'content', 'library', w.id, 'fulltext.md');
        if (existsSync(ft)) {
          if (!w.full_text) err(path, `work ${w.id}: content/library/${w.id}/fulltext.md needs "full_text" (title, author, source, source_url, licence, reason)`);
          else { validate('chapter', path, { id: 'x', number: 1, title: 'x', unit: 'x', full_text: w.full_text }); checkFullText(ft, join(ROOT, 'content', 'library', w.id), w.full_text); }
          if (!w.text) err(path, `work ${w.id}: has a full text, so set "text": true`);
        } else if (w.text && !w.chapter) err(path, `work ${w.id}: "text": true but content/library/${w.id}/fulltext.md is missing`);
        if (w.chapter) libraryChecks.push({ path, w });
        // Cloth covers from our own ink plate (Niyaz, 19 Dec 2026: "our drawing in lines of matching colour on the cloth
        // inside a frame"): the plate's SVG is copied to art/cover.svg with its ink lines in cover gold.
        {
          const m = existsSync(ft) && readFileSync(ft, 'utf8').match(/<figure class="ink">\s*(<svg[\s\S]*?<\/svg>)/);
          if (m) {
            const svg = m[1].replace(/ role="img"| aria-label="[^"]*"/g, '').replace(/^<svg /, '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" ')
              .replace(/currentColor/g, '#E8C878').replace(/#E0B400/gi, '#FFE08A')
              // bolder lines: a cover is small on a phone (Niyaz, 19 Dec 2026)
              .replace(/stroke-width="([\d.]+)"/g, (_, n) => `stroke-width="${+(n * 1.7).toFixed(2)}"`)
              .replace(/^(<svg[^>]*?) stroke="none"/, '$1 stroke="#E8C878" stroke-width="1.1"')
              .replace(/^(<svg(?![^>]*stroke-width)[^>]*?) stroke="#E8C878"/, '$1 stroke="#E8C878" stroke-width="1.7"');
            const out = join(ROOT, 'content', 'library', w.id, 'art', 'cover.svg');
            mkdirSync(dirname(out), { recursive: true });
            if (!existsSync(out) || readFileSync(out, 'utf8') !== svg) writeFileSync(out, svg);
            if (w.cover === 'art/cover.jpg') { if (!existsSync(join(ROOT, 'content', 'library', w.id, 'art', 'cover.jpg'))) err(path, `work ${w.id}: "cover" names art/cover.jpg, which is missing`); }
            else if (w.cover !== 'art/cover.svg') warn(path, `work ${w.id}: has an ink plate; set "cover": "art/cover.svg" to put it on the cloth cover`);
          } else if (w.cover === 'art/cover.jpg') { // a finished cover on a book we only point to (मधुशाला, in copyright): the picture alone, no text
            if (!existsSync(join(ROOT, 'content', 'library', w.id, 'art', 'cover.jpg'))) err(path, `work ${w.id}: "cover" names art/cover.jpg, which is missing`);
          } else if (w.cover) err(path, `work ${w.id}: "cover" needs a <figure class="ink"> plate in content/library/${w.id}/fulltext.md`);
        }
        // Contents on the book page (22 Dec 2026): exactly the ## headings of the full text, in order
        if (w.contents) {
          const heads = existsSync(ft) ? [...readFileSync(ft, 'utf8').matchAll(/^## (.+)$/gm)].map((m) => m[1].trim()) : [];
          if (heads.join('\n') !== w.contents.map((c) => c.title).join('\n')) err(path, `work ${w.id}: "contents" must list the ## headings of fulltext.md in order: ${heads.join(' · ')}`);
        }
        // Collector's books (17 Dec 2026): companion files beside the full text
        if (w.companion) {
          const dir = join(ROOT, 'content', 'library', w.id);
          const need = (k, f) => { if (w.companion[k] && !existsSync(join(dir, f))) err(path, `work ${w.id}: companion.${k} is set but content/library/${w.id}/${f} is missing`); else if (!w.companion[k] && existsSync(join(dir, f))) warn(path, `work ${w.id}: ${f} exists; set companion.${k}: true to show it`); };
          need('cards', 'cards.json'); need('timeline', 'timeline.json'); need('breaths', 'breaths.json');
          if (w.companion.cards && existsSync(join(dir, 'cards.json'))) { const c = readJSON(join(dir, 'cards.json')); if (validate('cards', join(dir, 'cards.json'), c)) checkCards(join(dir, 'cards.json'), c, '', 'library'); }
          if (w.companion.timeline && existsSync(join(dir, 'timeline.json'))) {
            const tp = join(dir, 'timeline.json'), tl = readJSON(tp);
            if (tl && validate('timeline', tp, tl)) tl.events.forEach((e, i) => {
              if (e.chapter) err(tp, `events[${i}]: a Library timeline links with "further", not "chapter"`);
              if (i && e.year < tl.events[i - 1].year) err(tp, `events[${i}] (${e.who}): years must run in order`);
              if (e.further && !/^(https:\/\/|#\/)/.test(e.further.url)) err(tp, `events[${i}]: further.url must be https://… or an app route #/…`);
              if (e.further && /github/i.test(e.further.url)) err(tp, `events[${i}]: no GitHub links`);
              if (e.image) { const imf = join(dir, e.image.file); if (!existsSync(imf)) err(tp, `events[${i}]: image ${e.image.file} not found`); else if (statSync(imf).size > 120 * 1024) err(tp, `events[${i}]: image ${e.image.file} is over 120 KB`); }
            });
          }
          if (w.companion.breaths && existsSync(join(dir, 'breaths.json')) && existsSync(ft)) {
            const bp = join(dir, 'breaths.json'), b = readJSON(bp);
            const heads = new Set([...readFileSync(ft, 'utf8').matchAll(/^#{2,3} (.+)$/gm)].map((m) => m[1].replace(/\s+/g, ' ').trim().toLowerCase()));
            if (b?.paper !== undefined && (typeof b.paper !== 'string' || b.paper.length > 400)) err(bp, '"paper" is one question to answer on paper (≤ 400 characters)');
            if (Object.keys(b || {}).some((k) => !['notes', 'paper'].includes(k))) err(bp, 'only "notes" and "paper"');
            if (!Array.isArray(b?.notes) || !b.notes.length) err(bp, 'needs { "notes": [{ "after": "<heading>", "text": "…" }] }');
            else b.notes.forEach((n, i) => {
              if (typeof n.after !== 'string' || typeof n.text !== 'string' || Object.keys(n).some((k) => !['after', 'text'].includes(k))) err(bp, `notes[${i}]: only "after" and "text" (strings)`);
              else {
                if (!heads.has(n.after.replace(/\s+/g, ' ').trim().toLowerCase())) err(bp, `notes[${i}]: no heading "${n.after}" in fulltext.md`);
                const words = (n.text.match(/\S+/g) || []).length;
                if (words > 70) warn(bp, `notes[${i}] (${n.after}): ${words} words; In one breath is two lines (aim ≤ 60)`);
                if (/\[\[|\]\(|<|https?:/.test(n.text)) err(bp, `notes[${i}]: plain text only (*italics* allowed)`);
              }
            });
          }
        }
        // Listen (19 Dec 2026): each track sits under a ## heading of the full text
        if (w.audio) {
          if (!existsSync(ft)) err(path, `work ${w.id}: "audio" needs content/library/${w.id}/fulltext.md`);
          else {
            const heads = new Set([...readFileSync(ft, 'utf8').matchAll(/^## (.+)$/gm)].map((m) => m[1].replace(/\s+/g, ' ').trim().toLowerCase()));
            w.audio.tracks.forEach((t, i) => { if (!heads.has(t.after.replace(/\s+/g, ' ').trim().toLowerCase())) err(path, `work ${w.id}: audio.tracks[${i}]: no heading "## ${t.after}" in fulltext.md`); });
          }
        }
        if (w.lines) {
          const free = libraryRights(w, authors).free, lim = QUOTE_LIMITS[free ? 'free' : 'protected'];
          const what = free ? 'a free work' : 'a work in copyright';
          if (w.lines.length > lim.count) err(path, `work ${w.id}: ${w.lines.length} famous lines; ${what} may have at most ${lim.count}`);
          const seen = new Set();
          for (const q of w.lines) {
            const n = q.text.split('\n').length, words = quoteWords(q.text);
            if (n > lim.lines || words > lim.words) err(path, `work ${w.id}: famous line "${q.text.slice(0, 40)}…" is ${n} lines / ${words} words; ${what} allows ${lim.lines} lines / ${lim.words} words`);
            if (seen.has(q.text)) err(path, `work ${w.id}: famous line repeated`); seen.add(q.text);
            if (/\[\[|\]\]/.test(q.text + (q.note || ''))) err(path, `work ${w.id}: no [[…]] links in famous lines`);
          }
        }
        for (const r of w.read_on || []) if (/github\./i.test(r.url)) err(path, `work ${w.id}: read_on must not link to GitHub`);
      }
    }
  }
}

// ---------- data/classes.json ----------
const classesPath = join(ROOT, 'data', 'classes.json');
const classes = readJSON(classesPath);
validate('classes', classesPath, classes);

// ---------- data/exams, plans, patterns, users ----------
const exams = {};
for (const f of listJSON(join(ROOT, 'data', 'exams'))) {
  const d = readJSON(f);
  if (validate('exams', f, d)) exams[`${d.class}-${d.board_year}`] = { file: rel(f), ...d };
}
const plans = {};
for (const f of listJSON(join(ROOT, 'data', 'plans'))) {
  const d = readJSON(f);
  if (validate('plan', f, d)) {
    plans[`${d.class}-${d.board_year}`] = rel(f);
    if (!exams[`${d.class}-${d.board_year}`]) err(f, `no matching data/exams/class-${d.class}-${d.board_year}.json`);
  }
}
const patterns = {};
const patternsDir = join(ROOT, 'data', 'patterns');
if (existsSync(patternsDir)) {
  for (const cls of readdirSync(patternsDir)) {
    for (const f of listJSON(join(patternsDir, cls))) {
      const d = readJSON(f);
      if (validate('pattern', f, d)) {
        const total = d.sections.reduce((s, sec) => s + (sec.marks ?? sec.count * sec.marks_each), 0);
        if (Math.abs(total - d.total_marks) > 0.001) err(f, `sections add up to ${total}, total_marks is ${d.total_marks}`);
        patterns[`${d.class}/${d.subject}`] = rel(f);
      }
    }
  }
}
const usersPath = join(ROOT, 'data', 'users.json');
if (existsSync(usersPath)) {
  const u = readJSON(usersPath);
  if (validate('users', usersPath, u)) {
    const seen = new Set();
    for (const x of u.users) {
      const k = x.nickname.toLowerCase();
      if (seen.has(k)) err(usersPath, `duplicate nickname ${x.nickname}`);
      seen.add(k);
    }
  }
}
for (const f of listJSON(join(ROOT, 'data', 'progress'))) {
  validate('progress', f, readJSON(f));
}

// ---------- word books: data/dictionary/<letter>.json (one dictionary for every class and subject) and
// data/glossary/<class>/<letter>.json (a class's own glossary: HVAC, admin decision 12 Dec 2026, shown to the admin only).
// Notes link a word with [[word]] or [[shown text|entry-id]]; the app shows a pop-up and links to #/dictionary/<id>
// (or #/glossary/<id> on the pages of a class that has its own glossary).
const GLOSSARY_CLASSES = ['hvac'];           // these classes link [[words]] to data/glossary/<class>/, never to the Dictionary
const bookOf = (classId) => (GLOSSARY_CLASSES.includes(classId) ? classId : 'dictionary');
const books = new Map();                     // 'dictionary' | <class> → { dir, entries: Map(id → entry), seen: Map(id → [{ r, t, c, s }]) }
const dictRefs = [];                         // { path, id, line, book } from notes, checked once every file is read
const dictSlug = (s) => s.toLowerCase().replace(/['\u2019]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
for (const book of ['dictionary', ...GLOSSARY_CLASSES]) {
  const dDir = book === 'dictionary' ? join(ROOT, 'data', 'dictionary') : join(ROOT, 'data', 'glossary', book);
  const entries = new Map();
  books.set(book, { dir: dDir, entries, seen: new Map() });
  for (const f of existsSync(dDir) ? listJSON(dDir) : []) {
    const d = readJSON(f);
    if (!validate('dictionary', f, d)) continue;
    const letter = f.replace(/.*\//, '').replace('.json', '');
    if (d.letter !== letter) err(f, `letter "${d.letter}" does not match the file name`);
    for (const e of d.entries) {
      if (e.id[0] !== letter) err(f, `${e.id}: belongs in ${e.id[0]}.json`);
      if (entries.has(e.id)) err(f, `${e.id}: duplicate id`);
      if (e.kind === 'quote' && !e.full_line && e.word.split(/\s+/).length > 8) err(f, `${e.id}: a quote from a work still in copyright is a key phrase of at most 8 words (set "full_line": true only for out-of-copyright works; CLAUDE.md §4e)`);
      entries.set(e.id, e);
    }
  }
  for (const e of entries.values()) for (const r of e.related || []) if (!entries.has(r)) err(join(dDir, `${e.id[0]}.json`), `${e.id}: related "${r}" is not in ${book === 'dictionary' ? 'the dictionary' : `the ${book} glossary`}`);
}
/** [[word]] / [[shown|id]] links in a notes file (outside blocks and drawings). */
function collectWords(path, where) {
  const src = readFileSync(path, 'utf8').replace(/^```ng-[a-z]+[\s\S]*?^```\s*$/gm, (m) => m.replace(/[^\n]/g, ' ')).replace(/<svg[\s\S]*?<\/svg>/g, (m) => m.replace(/[^\n]/g, ' '));
  const lines = src.split('\n');
  lines.forEach((line, i) => {
    for (const m of line.matchAll(/\[\[([^\]\n|]+?)(?:\|([^\]\n]+?))?\]\]/g)) {
      const id = dictSlug(m[2] || m[1]);
      const book = bookOf(where.c);
      dictRefs.push({ path, id, line: i + 1, book });
      const seen = books.get(book).seen;
      const list = seen.get(id) || []; if (!list.some((x) => x.r === where.r)) list.push(where); seen.set(id, list);
    }
  });
}

// ---------- content ----------
const index = {
  generated: new Date().toISOString().slice(0, 10),
  classes: [],
  exams: Object.fromEntries(Object.entries(exams).map(([k, v]) => [k, v.file])),
  plans,
  patterns,
};

if (classes) {
  for (const cls of classes.classes) {
    const classDirName = `class-${cls.id}`;
    const outClass = { id: cls.id, name: cls.name, board_year: cls.board_year, status: cls.status, ...(cls.visibility ? { visibility: cls.visibility } : {}), streams: [] };
    for (const stream of cls.streams) {
      const outStream = { id: stream.id, name: stream.name, status: stream.status, subjects: [] };
      for (const subj of stream.subjects) {
        const dir = join(ROOT, 'content', classDirName, stream.id, subj.id);
        const outSubj = { id: subj.id, name: subj.name, short: subj.short, code: subj.code, status: subj.status, path: null, units: [] };
        const subjectJson = join(dir, 'subject.json');
        if (subj.status === 'live' && !existsSync(subjectJson)) {
          err(classesPath, `subject ${cls.id}/${stream.id}/${subj.id} is "live" but ${rel(subjectJson)} does not exist`);
        }
        if (existsSync(subjectJson)) {
          const s = readJSON(subjectJson);
          if (validate('subject', subjectJson, s)) {
            if (s.id !== subj.id) err(subjectJson, `id "${s.id}" does not match folder/classes.json id "${subj.id}"`);
            if (s.class !== cls.id) err(subjectJson, `class "${s.class}" does not match folder class-${cls.id}`);
            if (s.stream !== stream.id) err(subjectJson, `stream "${s.stream}" does not match folder ${stream.id}`);
            outSubj.path = rel(dir);
            outSubj.colour = s.colour;
            outSubj.theory_marks = s.theory_marks;
            outSubj.internal_marks = s.internal_marks;
            outSubj.duration_minutes = s.duration_minutes;
            outSubj.exam_date = s.exam_date ?? null;
            outSubj.syllabus_year = s.syllabus_year;
            outSubj.not_in_syllabus = s.not_in_syllabus ?? [];
            if (s.verbatim) { outSubj.verbatim = true; outSubj.content_note = s.content_note ?? ''; }
            outSubj.links = s.links ?? {};
            if (s.handbook) outSubj.handbook = s.handbook;
            const chapterIds = new Set();
            const qByRef = new Map(); // "<chapter>/<question id>" → question, for fixed papers
            let counts = { notes: 0, mustknow: 0, formulas: 0, questions: 0, chapters: 0 };
            // Subjects with named chapter ids (English: flamingo-01, writing-notice) number chapters within each unit,
            // the way the books do (The Last Lesson = 1, My Mother at Sixty-six = 1), not across the whole subject.
            const perUnit = s.units.some((u) => u.chapters.some((c) => !/^ch-\d+$/.test(c.id)));
            for (const unit of s.units) {
              const outUnit = { id: unit.id, name: unit.name, colour: unit.colour, marks: unit.marks, marks_group: unit.marks_group ?? null, chapters: [] };
              for (const [chIdx, ch] of unit.chapters.entries()) {
                if (chapterIds.has(ch.id)) err(subjectJson, `duplicate chapter id ${ch.id}`);
                chapterIds.add(ch.id);
                counts.chapters++;
                const chDir = join(dir, ch.id);
                const outCh = { id: ch.id, number: perUnit ? chIdx + (unit.chapters[0].number === 0 ? 0 : 1) : ch.number, title: ch.title, unit: unit.id, items: {}, marks_hint: null, summary: null, questions: 0, question_types: {} };
                if (existsSync(chDir) && statSync(chDir).isDirectory()) {
                  const chJsonPath = join(chDir, 'chapter.json');
                  let fullMeta = null;
                  if (existsSync(chJsonPath)) {
                    const c = readJSON(chJsonPath);
                    if (validate('chapter', chJsonPath, c)) {
                      if (c.id !== ch.id) err(chJsonPath, `id "${c.id}" does not match folder ${ch.id}`);
                      if (c.unit !== unit.id) err(chJsonPath, `unit "${c.unit}" but subject.json puts this chapter in unit "${unit.id}"`);
                      outCh.marks_hint = c.marks_hint ?? null;
                      outCh.summary = c.summary ?? null;
                      outCh.diagrams = c.diagrams ?? [];
                      fullMeta = c.full_text ?? null;
                    }
                  } else {
                    warn(chDir, 'chapter folder without chapter.json');
                  }
                  const blockIds = new Map();
                  for (const item of ['notes', 'mustknow', 'formulas']) {
                    const p = join(chDir, `${item}.md`);
                    if (existsSync(p)) {
                      outCh.items[item] = true;
                      counts[item]++;
                      if (item === 'mustknow') checkMustknow(p);
                      if (item === 'notes') { checkNotes(p, s.verbatim === true); collectStories(p, ch.id, outSubj); collectWords(p, { r: `#/${cls.id}${stream.id === 'general' ? '' : '/' + stream.id}/${subj.id}/${ch.id}`, t: ch.title, c: cls.id, s: subj.id }); }
                      if (item !== 'notes' && /\[\[[^\]\n]+\]\]/.test(proseOf(readFileSync(p, 'utf8')))) err(p, 'dictionary links [[…]] go in notes.md only (flashcards and the formula sheet show them as plain text)');
                      const bl = checkBlocks(p, blockIds);
                      for (const b of bl) if (b.type === 'mnemonic' && b.spec.id && b.spec.trick && !b.errors.length) (memory[`${subj.id}/${ch.id}`] ||= []).push({ id: b.spec.id, title: b.spec.title, trick: b.spec.trick, meaning: [].concat(b.spec.meaning || []), ...(b.spec.prompt ? { prompt: b.spec.prompt } : {}) });
                      if (bl.length) outCh.blocks = { ...(outCh.blocks || {}), ...Object.fromEntries(Object.entries(bl.reduce((a, b) => { if (!(b.type === 'video' && String(b.spec.audience || '').trim() === 'admin')) a[b.type] = (a[b.type] || 0) + 1; return a; }, {})).map(([k, v]) => [k, (outCh.blocks?.[k] || 0) + v])) };
                      const text = proseOf(readFileSync(p, 'utf8'));
                      outCh.words = (outCh.words || 0) + (text.match(/\S+/g) || []).length;
                      if (item === 'notes') outCh.read_minutes = Math.max(1, Math.round((text.match(/\S+/g) || []).length / 200));
                    }
                  }
                  // Sheets (technical extras, 10 Dec 2026): derivation sheets + famous problems, printable, no blocks
                  const shPath = join(chDir, 'sheets.md');
                  if (existsSync(shPath)) { outCh.items.sheets = true; outCh.sheets = checkSheets(shPath); }
                  // Class view (CLAUDE.md §4j): the chapter taught on a TV
                  const cvPath = join(chDir, 'class.json');
                  if (existsSync(cvPath)) { const cv = readJSON(cvPath); if (cv && validate('class', cvPath, cv)) { checkClass(cvPath, cv); outCh.items.class = true; } }
                  // Likely board questions (CLAUDE.md §4i): kept with the chapter, gathered into data/likely.json
                  const lkPath = join(chDir, 'likely.json');
                  if (existsSync(lkPath)) {
                    const lk = readJSON(lkPath);
                    if (lk && validate('likely', lkPath, lk)) {
                      checkLikely(lkPath, lk, chDir);
                      outCh.items.likely = true; outCh.likely = lk.questions.length;
                      ((((likely[cls.id] ||= {})[stream.id] ||= {})[subj.id] ||= {})[ch.id] = lk);
                    }
                  }
                  // Full text (CLAUDE.md §4f): the whole original work, public domain / open licence only
                  const ftPath = join(chDir, 'fulltext.md');
                  if (existsSync(ftPath)) {
                    if (!fullMeta) err(ftPath, 'fulltext.md needs chapter.json → full_text (title, author, source, source_url, licence, reason)');
                    else {
                      const words = checkFullText(ftPath, chDir, fullMeta);
                      outCh.items.fulltext = true;
                      outCh.full_text = { title: fullMeta.title, author: fullMeta.author, ...(fullMeta.translator ? { translator: fullMeta.translator } : {}), ...(fullMeta.published ? { published: fullMeta.published } : {}), ...(fullMeta.relation ? { relation: fullMeta.relation } : {}), source: fullMeta.source, source_url: fullMeta.source_url, reason: fullMeta.reason, ...Object.fromEntries(['form', 'about', 'plate', 'ornaments', 'images', 'textbook'].filter((k) => fullMeta[k] != null).map((k) => [k, fullMeta[k]])), minutes: Math.max(1, Math.round(words / 230)) };
                    }
                  } else if (fullMeta) err(chJsonPath, 'full_text is set but the chapter has no fulltext.md');
                  // Book recipe (CLAUDE.md §9 My books): where this chapter sits in the student's own NCERT PDF
                  const bkPath = join(chDir, 'book.json');
                  if (existsSync(bkPath)) {
                    const r = readJSON(bkPath);
                    if (r && validate('book', bkPath, r)) {
                      const anchors = [r.start_after, r.start_at, r.end_after, r.end_before, ...(r.drop || []), ...(r.skip || []).flatMap((x) => [x.from, x.to]), ...(r.sections || []).map((x) => x.at)].filter(Boolean);
                      for (const a of anchors) if (a.trim().split(/\s+/).length > 6) err(bkPath, `anchor "${a}" is longer than 6 words (anchors point at the book; they never copy it)`);
                      if (r.pages[1] < r.pages[0]) err(bkPath, 'pages: the last page comes before the first');
                      const heads = existsSync(join(chDir, 'notes.md')) ? [...readFileSync(join(chDir, 'notes.md'), 'utf8').matchAll(/^##\s+(.+)$/gm)].map((m) => m[1].replace(/\*\*/g, '').trim().toLowerCase()) : [];
                      for (const sec of r.sections || []) if (!heads.some((h) => h.startsWith(sec.notes.toLowerCase()))) err(bkPath, `section "${sec.notes}" matches no ## heading in notes.md`);
                      const { $schema, book, checked, ...app } = r;
                      outCh.book = app;
                    }
                  }
                  // Layout map (CLAUDE.md §9 My books): positions and kinds per paragraph and picture, made by scripts/bookmap.mjs
                  const mapPath = join(chDir, 'bookmap.json');
                  if (existsSync(mapPath)) {
                    const m = readJSON(mapPath);
                    if (m && validate('bookmap', mapPath, m)) {
                      if (outCh.book && outCh.book.file !== m.file) err(mapPath, `file ${m.file} is not the recipe's file ${outCh.book.file}`);
                      const heads = existsSync(join(chDir, 'notes.md')) ? [...readFileSync(join(chDir, 'notes.md'), 'utf8').matchAll(/^##\s+(.+)$/gm)].map((x) => x[1].replace(/\*\*/g, '').replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').trim().toLowerCase()) : [];
                      for (const n of m.notes) if (!heads.some((h) => h.startsWith(n.toLowerCase()))) err(mapPath, `notes "${n}" matches no ## heading in notes.md`);
                      for (const it of m.items) {
                        const j = it[0] === 'sec' ? it[1] : it[7];
                        if (j != null && j >= m.notes.length) err(mapPath, `item ${JSON.stringify(it)} points at notes ${j}, past the end of notes`);
                        if (it[0] !== 'sec' && (it[0] > m.pages || it[3] <= it[1] || it[4] <= it[2])) err(mapPath, `item ${JSON.stringify(it)} is not a box on a page of the PDF`);
                      }
                      outCh.book = { ...(outCh.book || { file: m.file }), map: true };
                    }
                  }
                  const cPath = join(chDir, 'cards.json');
                  if (existsSync(cPath)) {
                    const cards = readJSON(cPath);
                    if (validate('cards', cPath, cards)) {
                      checkCards(cPath, cards, join(chDir, 'notes.md'), subj.id);
                      cardMnemonics.push({ key: `${subj.id}/${ch.id}`, cards: cards.filter((c) => c.kind === 'mnemonic') });
                      outCh.items.cards = true;
                      outCh.cards = cards.length;
                    }
                  } else if (outCh.items.notes) {
                    (missingCards[rel(dir)] ||= []).push(ch.id);
                  }
                  const qPath = join(chDir, 'questions.json');
                  if (existsSync(qPath)) {
                    const q = readJSON(qPath);
                    if (validate('questions', qPath, q)) {
                      checkQuestions(qPath, q, ch.id, patterns[`${cls.id}/${subj.id}`]);
                      for (const x of q) qByRef.set(`${ch.id}/${x.id}`, x);
                      outCh.items.questions = true;
                      outCh.questions = q.length;
                      for (const x of q) outCh.question_types[x.type] = (outCh.question_types[x.type] ?? 0) + 1;
                      // written types whose marks differ from the usual 2 / 3 / 5 (e.g. History long answers = 8): the Practice list labels them by real marks
                      for (const x of q) if ({ vsa2: 2, sa3: 3, la5: 5 }[x.type] && x.marks !== { vsa2: 2, sa3: 3, la5: 5 }[x.type]) (outCh.type_marks ||= {})[x.type] = x.marks;
                      counts.questions++;
                    }
                  }
                }
                outUnit.chapters.push(outCh);
              }
              outSubj.units.push(outUnit);
            }
            // fixed papers
            const papersDir = join(dir, 'papers');
            outSubj.papers = [];
            if (existsSync(papersDir)) {
              for (const f of listJSON(papersDir)) {
                const p = readJSON(f);
                if (!validate('paper', f, p)) continue;
                if (p.id !== f.replace(/.*\//, '').replace('.json', '')) err(f, `id "${p.id}" does not match the file name`);
                if (/^p-\d+$/.test(p.id)) err(f, `id "${p.id}" clashes with the numbered built papers (P-01 …); pick another id`);
                let total = 0;
                const pat = patterns[`${cls.id}/${subj.id}`] ? readJSON(join(ROOT, patterns[`${cls.id}/${subj.id}`])) : null;
                for (const sec of p.sections) for (const x of sec.questions) {
                  const q = qByRef.get(x.ref);
                  if (!q) { err(f, `question ${x.ref} not found in this subject's questions.json files`); continue; }
                  total += q.marks;
                  if (x.or) {
                    const alt = qByRef.get(x.or);
                    if (!alt) err(f, `internal choice ${x.or} not found`);
                    else if (alt.marks !== q.marks) err(f, `internal choice ${x.or} (${alt.marks}) and ${x.ref} (${q.marks}) differ in marks`);
                  }
                }
                if (pat && Math.abs(total - pat.total_marks) > 0.001) err(f, `questions add up to ${total} marks; the paper pattern says ${pat.total_marks}`);
                outSubj.papers.push({ id: p.id, title: p.title, path: rel(f) });
              }
            }
            // Big ideas timeline (technical extras): content/<class>/<stream>/<subject>/timeline.json
            const tlPath = join(dir, 'timeline.json');
            if (existsSync(tlPath)) {
              const tl = readJSON(tlPath);
              if (tl && validate('timeline', tlPath, tl)) {
                tl.events.forEach((e, i) => {
                  if (e.chapter && !chapterIds.has(e.chapter)) err(tlPath, `events[${i}] (${e.who}): chapter "${e.chapter}" is not in subject.json`);
                  if (i && e.year < tl.events[i - 1].year) err(tlPath, `events[${i}] (${e.who}): years must run in order (${e.year} after ${tl.events[i - 1].year})`);
                  if (e.further && !/^(https:\/\/|#\/)/.test(e.further.url)) err(tlPath, `events[${i}]: further.url must be https://… or an app route #/…`);
                  if (e.further && /github/i.test(e.further.url)) err(tlPath, `events[${i}]: no GitHub links for students`);
                  if (e.image) {
                    const imf = join(dir, e.image.file);
                    if (!existsSync(imf)) err(tlPath, `events[${i}] (${e.who}): image ${e.image.file} not found`);
                    else if (statSync(imf).size > 120 * 1024) err(tlPath, `events[${i}] (${e.who}): image ${e.image.file} is over 120 KB (resize to about 400 px wide)`);
                  }
                });
                const pics = tl.events.filter((e) => e.image).length;
                if (!pics && /class-(9|10|11|12)\//.test(tlPath)) warn(tlPath, 'no pictures yet: add 2–6 public-domain pictures (events[].image)');
                outSubj.timeline = true;
              }
            }
            // Roadmap of a depth-first book (admin decision, 12 Dec 2026): content/<class>/<stream>/<subject>/roadmap.json
            const rmPath = join(dir, 'roadmap.json');
            if (existsSync(rmPath)) {
              const rm = readJSON(rmPath);
              if (rm && validate('roadmap', rmPath, rm)) {
                const seen = new Set();
                rm.stages.forEach((st, i) => {
                  if (seen.has(st.id)) err(rmPath, `stages[${i}]: duplicate id "${st.id}"`); seen.add(st.id);
                  for (const c of st.chapters || []) if (!chapterIds.has(c)) err(rmPath, `stages[${i}] (${st.title}): chapter "${c}" is not in subject.json`);
                  for (const a of st.also || []) { if (!/^(https:\/\/|#\/)/.test(a.url)) err(rmPath, `stages[${i}]: also.url must be https://… or an app route #/…`); if (/github/i.test(a.url)) err(rmPath, `stages[${i}]: no GitHub links for students`); }
                });
                const txt = JSON.stringify(rm);
                if (/\b(minutes?|marks?|exam|board)\b/i.test(txt)) warn(rmPath, 'a roadmap is depth-first: no minutes, marks, exams or boards');
                outSubj.roadmap = true;
              }
            }
            outSubj.counts = counts;
            // exam mode: numbered papers need a count × marks pattern and a question bank; fixed papers always work
            {
              const patRel = patterns[`${cls.id}/${subj.id}`];
              const pat = patRel ? readJSON(join(ROOT, patRel)) : null;
              const grid = !!pat?.sections?.every((x) => x.count && x.marks_each && x.types?.length);
              outSubj.exam_mode = (grid && counts.questions > 0) ? 'built' : outSubj.papers.length ? 'fixed' : null;
            }
            // orphan chapter folders (papers/ holds fixed papers, art/ the timeline pictures)
            for (const entry of readdirSync(dir)) {
              const p = join(dir, entry);
              if (statSync(p).isDirectory() && entry !== 'papers' && entry !== 'art' && !chapterIds.has(entry)) {
                err(p, `chapter folder "${entry}" is not listed in subject.json`);
              }
            }
            if (s.exam_date && exams[`${cls.id}-${new Date(s.exam_date).getFullYear()}`]) {
              const ex = exams[`${cls.id}-${new Date(s.exam_date).getFullYear()}`];
              const paper = ex.papers.find((p) => p.subject === subj.id);
              if (paper && paper.date !== s.exam_date) err(subjectJson, `exam_date ${s.exam_date} differs from ${ex.file} (${paper.date})`);
            }
          }
        }
        outStream.subjects.push(outSubj);
      }
      outClass.streams.push(outStream);
    }
    index.classes.push(outClass);
  }
}

// ---------- helpers ----------
function listJSON(dir) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir).filter((f) => f.endsWith('.json')).map((f) => join(dir, f)).sort();
}

function checkDirectives(path, text) {
  const opens = (text.match(/^:::(tip|formula|skeleton)\b/gm) || []).length;
  const closes = (text.match(/^:::\s*$/gm) || []).length;
  if (opens !== closes) err(path, `unbalanced ::: directives (${opens} open, ${closes} close)`);
}
function checkMustknow(path) {
  const text = readFileSync(path, 'utf8');
  const found = [...text.matchAll(/^## (.+)$/gm)].map((m) => m[1].trim());
  for (const h of MUSTKNOW_HEADINGS) if (!found.includes(h)) warn(path, `mustknow: missing heading "## ${h}"`);
  checkDirectives(path, text);
  const words = (text.match(/\S+/g) || []).length;
  if (words > 1400) warn(path, `mustknow is ${words} words; the cap is about one screen per heading (~1200 words)`);
}
// fulltext.md: plain Markdown (headings, paragraphs, <div class="verse"> blocks, <figure class="art"> pictures).
// No interactive blocks, no dictionary links, no links to other sites, pictures only from the chapter's art/ folder
// and each one listed with its credit in full_text.images.
function checkFullText(path, chDir, meta) {
  const src = readFileSync(path, 'utf8');
  if (/^```ng-/m.test(src)) err(path, 'no ng- blocks in fulltext.md (it is the original text only)');
  if (/\[\[[^\]\n]+\]\]/.test(src)) err(path, 'no dictionary links [[…]] in fulltext.md');
  if (/<script|<iframe|<object|<embed|\son\w+=/i.test(src)) err(path, 'scripts, frames and event attributes are not allowed');
  if (/\]\(https?:|href="https?:/i.test(src)) err(path, 'no links in fulltext.md (the source link comes from full_text.source_url)');
  if (meta.textbook && !extract(src, meta.textbook)) err(path, 'full_text.textbook: "from" and "to" must be the start of a line in fulltext.md, in that order');
  const listed = new Map((meta.images || []).map((i) => [i.file, i]));
  for (const m of src.matchAll(/<img\b[^>]*>/gi)) {
    const tag = m[0], file = (tag.match(/\ssrc="([^"]+)"/) || [])[1];
    if (!file || !/^art\/[a-z0-9-]+\.(jpg|png)$/.test(file)) { err(path, `picture src must be art/<name>.jpg|png: ${tag.slice(0, 80)}`); continue; }
    if (!/\salt="[^"]{3,}"/.test(tag)) err(path, `picture ${file} needs alt text`);
    if (!existsSync(join(chDir, file))) err(path, `picture ${file} not found in the chapter folder`);
    else if (statSync(join(chDir, file)).size > 400 * 1024) err(path, `picture ${file} is over 400 KB; resize it (about 1000 px wide)`);
    if (!listed.has(file)) err(path, `picture ${file} is not listed with its credit in chapter.json → full_text.images`);
    listed.delete(file);
  }
  if (meta.plate) { if (!listed.has(meta.plate)) err(path, `full_text.plate ${meta.plate} must be one of full_text.images`); else if (!existsSync(join(chDir, meta.plate))) err(path, `plate ${meta.plate} not found`); listed.delete(meta.plate); }
  for (const f of listed.keys()) warn(path, `full_text.images lists ${f} but fulltext.md does not show it`);
  if (!(meta.images || []).length && !/<figure class="ink[" ]/.test(src)) warn(path, 'full text without pictures: add an opening plate and 1–3 public-domain paintings (CLAUDE.md §4f)');
  if (!meta.about) warn(path, 'full text without "about" (About this poem, in our own words)');
  return (src.replace(/<[^>]+>/g, ' ').match(/\S+/g) || []).length;
}

/** True-story cards (admin request, 13 Dec 2026): <aside class="discovery discovery--story" id="story-…"> in notes.md.
 *  Listed per subject (index → stories) for the subject's Stories page; each needs an id, a kicker, a title,
 *  our own panel strip, a "Myth check" line and "Why it matters here". */
function collectStories(path, chapterId, outSubj) {
  const src = readFileSync(path, 'utf8');
  for (const m of src.matchAll(/<aside class="discovery discovery--story"([^>]*)>([\s\S]*?)<\/aside>/g)) {
    const id = (m[1].match(/id="([^"]+)"/) || [])[1];
    const body = m[2];
    if (!id || !/^story-[a-z0-9-]+$/.test(id)) { err(path, 'a story card needs id="story-<lower-case-words>"'); continue; }
    const kicker = (body.match(/<span class="discovery__kicker">([^<]+)<\/span>/) || [])[1];
    const title = (body.match(/<b class="discovery__title">([^<]+)<\/b>/) || [])[1];
    if (!kicker || !title) err(path, `${id}: needs a discovery__kicker and a discovery__title`);
    if (!/<svg class="story__strip"[^>]*viewBox=/.test(body)) err(path, `${id}: needs our own panel strip (<svg class="story__strip" viewBox=…>)`);
    if (/<(script|image|foreignObject)\b|href=/i.test(body)) err(path, `${id}: no scripts, images or links inside the panel strip`);
    if (!/class="discovery__why"/.test(body)) err(path, `${id}: needs a "Why it matters here" line`);
    if (!/class="story__myth"/.test(body)) warn(path, `${id}: no "Myth check" line (say what popular versions get wrong)`);
    outSubj.stories ||= [];
    if (outSubj.stories.some((x) => x.id === id)) err(path, `${id}: duplicate story id in this subject`);
    outSubj.stories.push({ id, chapter: chapterId, kicker: kicker || '', title: title || '' });
  }
}

function checkNotes(path, verbatim = false) {
  const text = proseOf(readFileSync(path, 'utf8'));
  checkDirectives(path, text);
  const h2 = (text.match(/^## /gm) || []).length;
  if (h2 < 2) warn(path, 'notes (Read layer): fewer than 2 "## " sections');
  if (/^## (Most-repeated board questions|Must-know lines and definitions|Quick 1-mark facts)/m.test(text)) warn(path, 'notes.md looks like a Must-know file; the Read layer should be explanatory prose (move this to mustknow.md)');
  if (/★/.test(text)) warn(path, 'notes (Read layer) contains ★ ratings; stars belong in mustknow.md / questions.json');
  // discovery cards and side notes (CLAUDE.md §4h) sit beside the explanation, like blocks: not counted as reading words
  const words = (text.replace(/<aside class="(?:discovery|side-note)[^"]*"[^>]*>[\s\S]*?<\/aside>/g, ' ').match(/\S+/g) || []).length;
  if (words > 3600 && !verbatim) warn(path, `notes is ${words} words; consider splitting the h2 groups (guide: 1500–3000)`);
}

/** likely.json: ids once each, plain text, and a full answer that exists in the chapter's question bank. */
function checkLikely(path, lk, chDir) {
  const seen = new Set(), bank = join(chDir, 'questions.json');
  const ids = existsSync(bank) ? new Set((readJSON(bank) || []).map((q) => q.id)) : new Set();
  for (const q of lk.questions) {
    if (seen.has(q.id)) err(path, `${q.id}: duplicate id`);
    seen.add(q.id);
    if (/\$|\*\*|\\ce|<[a-z]/i.test(`${q.ask} ${q.answer || ''} ${lk.note || ''}`)) err(path, `${q.id}: plain text only (no $…$, Markdown or HTML)`);
    if (q.practice && !ids.has(q.practice)) err(path, `${q.id}: practice "${q.practice}" is not in questions.json`);
  }
}

/** class.json: lessons once each, drawings and layers that exist, and positions inside each drawing's own range. */
function checkClass(path, cv) {
  const seen = new Set();
  for (const l of cv.lessons) {
    if (seen.has(l.id)) err(path, `${l.id}: duplicate lesson id`);
    seen.add(l.id);
    const look = (where, scene, at, show, say) => {
      const S = SCENES[scene];
      if (!S) { err(path, `${where}: no drawing called "${scene}" in app/class-optics.js`); return; }
      if (at !== undefined && (at < S.min || at > S.max)) err(path, `${where}: ${at} is outside ${S.min}–${S.max}`);
      for (const x of show || []) if (!LAYERS.includes(x)) err(path, `${where}: no layer called "${x}"`);
      if (((say || '').match(/\$/g) || []).length % 2) err(path, `${where}: unclosed $`);
    };
    l.screens.forEach((s, i) => { const w = `${l.id} screen ${i + 1}`; look(w, s.scene, s.start); s.steps.forEach((t, j) => look(`${w} step ${j + 1}`, s.scene, t.set, t.show, t.say)); });
    look(`${l.id} answer`, l.paper.answer.scene, l.paper.answer.at, l.paper.answer.show, l.paper.answer.say);
  }
}

/** sheets.md: "## Derivation sheet: …" / "## Famous problem: …" sections, plain Markdown + own SVG, prints cleanly. */
function checkSheets(path) {
  const src = readFileSync(path, 'utf8');
  if (/^```ng-/m.test(src)) err(path, 'no ng- blocks in sheets.md (a sheet is a printable page)');
  if (/\[\[[^\]\n]+\]\]/.test(proseOf(src))) err(path, 'dictionary links [[…]] go in notes.md only');
  if (/^:::/m.test(src)) err(path, 'no ::: boxes in sheets.md (write the sheet as plain lines)');
  const heads = [...src.matchAll(/^## (.+)$/gm)].map((m) => m[1].trim());
  if (!heads.length) err(path, 'sheets.md needs at least one "## Derivation sheet: …" or "## Famous problem: …" section');
  for (const h of heads) if (!/^(Derivation sheet|Famous problem): \S/.test(h)) err(path, `heading "## ${h}" must start "Derivation sheet: " or "Famous problem: "`);
  if (/\$/.test(heads.join(' '))) err(path, 'no $…$ in ## headings');
  for (const m of src.matchAll(/<svg[\s\S]*?<\/svg>/g)) for (const pr of svgProblems(m[0])) err(path, pr);
  const opens = (src.match(/<details>/g) || []).length, closes = (src.match(/<\/details>/g) || []).length;
  if (opens !== closes) err(path, `<details> opened ${opens} times but closed ${closes} times`);
  return { derivations: heads.filter((h) => h.startsWith('Derivation')).length, problems: heads.filter((h) => h.startsWith('Famous')).length };
}

/** Validate every ```ng-<type> block in a Markdown file; ids must be unique within the chapter. */
function checkBlocks(path, seen) {
  const src = readFileSync(path, 'utf8');
  const blocks = extractBlocks(src);
  for (const b of blocks) {
    const where = `line ${b.line} ng-${b.type}${b.spec.id ? ` "${b.spec.id}"` : ''}`;
    for (const e of validateBlock(b, { src })) err(path, `${where}: ${e}`);
    if (b.type === 'video' && !/(notes|mile)\.md$/.test(path)) err(path, `${where}: videos go in notes.md (Read), where the idea is taught`);
    if (b.type === 'say') for (const w of [].concat(b.spec.word || [])) { const f = (w.split('|')[3] || '').trim(); if (f && !existsSync(join(ROOT, f))) err(path, `${where}: audio file ${f} not found`); }
    if (b.spec.id) { if (seen.has(b.spec.id)) err(path, `${where}: id also used at ${seen.get(b.spec.id)}`); else seen.set(b.spec.id, `${rel(path)} line ${b.line}`); }
  }
  // a fence that looks like a block but is misspelt
  for (const m of src.matchAll(/^```(ng[-_ ]?\S*)\s*$/gm)) if (!/^ng-[a-z]+$/.test(m[1])) err(path, `"\`\`\`${m[1]}" is not a block fence; write \`\`\`ng-<type>`);
  return blocks;
}

function checkCards(path, cards, notesPath, subjectId) {
  const notes = existsSync(notesPath) ? readFileSync(notesPath, 'utf8') : '';
  const ids = new Set();
  const [lo, hi] = /^english/.test(subjectId) ? [6, 15] : [8, 15];
  if (cards.length < lo || cards.length > hi) warn(path, `${cards.length} cards; aim for ${lo}–${hi} per chapter`);
  cards.forEach((c, i) => {
    const where = `card[${i}] ${c.id}`;
    if (ids.has(c.id)) err(path, `${where}: duplicate id`);
    ids.add(c.id);
    if (c.svg) {
      const rid = refId(c.svg);
      if (rid) { if (!resolveRef(rid, notes)) err(path, `${where}: svg "ref: notes#${rid}" not found in notes.md (add id="${rid}" to the <figure>, or give an ng block that id)`); }
      else for (const p of svgProblems(c.svg)) err(path, `${where}: ${p}`);
    }
    if (c.legend && !c.tex) warn(path, `${where}: legend is only shown with tex`);
    if (c.kind === 'formula' && !c.tex) warn(path, `${where}: formula cards read best with "tex" (the formula big) + "legend"`);
    if (c.back.split('\n').filter((l) => l.trim()).length > 3) err(path, `${where}: back has more than 3 lines`);
  });
}

function checkQuestions(path, questions, chapterId, patRel) {
  const ids = new Set();
  // a subject's paper pattern may set other marks for a type (Class 12 History: 8-mark long answers as la5)
  const pat = patRel ? readJSON(join(ROOT, patRel)) : null;
  const patMarks = (type) => pat?.sections?.find((s) => s.marks_each && (s.mix ? type in s.mix : s.types?.includes(type)))?.marks_each;
  questions.forEach((q, i) => {
    const where = `question[${i}] ${q.id}`;
    if (ids.has(q.id)) err(path, `${where}: duplicate id`);
    ids.add(q.id);
    if (q.chapter !== chapterId) err(path, `${where}: chapter "${q.chapter}" should be "${chapterId}"`);
    if (q.type === 'case') {
      const sum = q.parts.reduce((s, p) => s + p.marks, 0);
      if (Math.abs(sum - q.marks) > 0.001) err(path, `${where}: parts add up to ${sum}, marks is ${q.marks}`);
      for (const p of q.parts) {
        if (p.scheme) checkScheme(path, `${where} part ${p.id ?? ''}`, p.scheme, p.marks);
        if (p.options && !p.answer) err(path, `${where} part ${p.id ?? ''}: options without answer`);
      }
    } else if (q.scheme) {
      checkScheme(path, where, q.scheme, q.marks);
    }
    if (['mcq', 'ar'].includes(q.type)) {
      if (q.marks !== 1) warn(path, `${where}: ${q.type} is usually 1 mark`);
      if (q.options.length !== 4) warn(path, `${where}: ${q.options.length} options (CBSE uses 4)`);
      const key = q.answer.trim().toUpperCase();
      if (!/^[A-F]$/.test(key)) err(path, `${where}: answer must be an option letter (A–D), got "${q.answer}"`);
      else if (key.charCodeAt(0) - 65 >= q.options.length) err(path, `${where}: answer "${key}" has no matching option`);
    }
    const expectedMarks = (['vsa2', 'sa3', 'la5'].includes(q.type) && patMarks(q.type)) || { vsa2: 2, sa3: 3, la5: 5 }[q.type];
    if (expectedMarks && q.marks !== expectedMarks) warn(path, `${where}: type ${q.type} but marks ${q.marks}`);
  });
}
function checkScheme(path, where, scheme, marks) {
  const sum = scheme.reduce((s, x) => s + x.marks, 0);
  if (Math.abs(sum - marks) > 0.001) err(path, `${where}: scheme steps add up to ${sum}, marks is ${marks}`);
}

// ---------- memory tricks: blocks first, then mnemonic cards with a new id ----------
for (const { key, cards } of cardMnemonics) for (const c of cards) {
  const list = (memory[key] ||= []);
  if (!list.some((m) => m.id === c.id)) list.push({ id: c.id, title: c.title, trick: c.title, meaning: [c.back], card: true });
}
for (const cls of index.classes) for (const st of cls.streams) for (const sub of st.subjects) for (const u of sub.units) for (const ch of u.chapters) {
  const n = memory[`${sub.id}/${ch.id}`]?.length; if (n) ch.mnemonics = n;
}

// ---------- cards: chapters with notes but no deck ----------
for (const [dir, ids] of Object.entries(missingCards)) {
  const msg = `cards.json missing for ${ids.length} chapter(s) with notes: ${ids.join(', ')} (required from ${CARDS_REQUIRED_FROM}; see CLAUDE.md §4c)`;
  if (TODAY >= CARDS_REQUIRED_FROM) errors.push(`${dir}: ${msg}`); else warnings.push(`${dir}: ${msg}`);
}

// ---------- dictionary: every [[link]] must have an entry; write the search index ----------
for (const r of dictRefs) {
  const bk = books.get(r.book);
  if (!bk.entries.has(r.id)) err(r.path, `line ${r.line}: [[${r.id}]] is not in ${rel(bk.dir)}/${r.id[0] || '?'}.json`);
}
const wordIndex = (bk) => [...bk.entries.values()].sort((a, b) => a.word.localeCompare(b.word, 'en', { sensitivity: 'base' })).map((e) => ({
  id: e.id, w: e.word, k: e.kind, ...(e.pos ? { p: e.pos } : {}), s: e.short, ...(e.kind === 'quote' ? { by: e.by, from: e.from } : {}),
  sub: [...new Set(e.senses.map((x) => x.subject).filter(Boolean))], cls: [...new Set(e.senses.flatMap((x) => x.classes || []))],
  ...(e.synonyms?.length ? { y: e.synonyms } : {}), ...(e.origin ? { o: 1 } : {}),
  ...(bk.seen.get(e.id) ? { seen: bk.seen.get(e.id) } : {}),
}));
const dictIndex = wordIndex(books.get('dictionary'));

// ---------- the AI road: content/class-ai/road/road.json + <mile>/mile.md (app/road.js; CLAUDE.md §1h) ----------
{
  const dir = join(ROOT, 'content', 'class-ai', 'road'), path = join(dir, 'road.json');
  const r = readJSON(path);
  if (validate('road', path, r)) {
    if (!existsSync(join(dir, 'art', 'door.webp'))) err(path, 'the picture art/door.webp is missing (app/views/dive.js)');
    r.miles.forEach((m, i) => {
      if (m.number !== i + 1 || m.id !== `mile-${i + 1}`) err(path, `milestone ${i + 1} must have number ${i + 1} and id "mile-${i + 1}"`);
      const md = join(dir, m.id, 'mile.md');
      if (!existsSync(md)) { err(path, `${m.id}: ${m.id}/mile.md is missing`); return; }
      const src = readFileSync(md, 'utf8'), heads = [...src.replace(/^```[\s\S]*?^```/gm, '').matchAll(/^## (.+)$/gm)].map((x) => x[1].trim());
      if (heads.join() !== ROAD_STEPS.map((s) => s.head).join()) err(md, `the ## headings must be ${ROAD_STEPS.map((s) => s.head).join(', ')}, in that order (use ### inside a step)`);
      checkBlocks(md, new Map());
      for (const x of src.matchAll(/<svg[\s\S]*?<\/svg>/g)) for (const pr of svgProblems(x[0])) err(md, pr);
      if (/\[\[[^\]\n]+\]\]/.test(proseOf(src))) err(md, 'dictionary links [[…]] go in notes.md only');
      const parts = mileParts(src);
      if (!/^```ng-video/m.test(parts.watch || '')) warn(md, 'Watch has no ng-video');
      if ((parts.gate?.match(/^- \[ \] /gm) || []).length < 3) err(md, 'Gate needs at least 3 lines starting "- [ ] "');
    });
    for (const e of readdirSync(dir)) if (/^mile-/.test(e) && !r.miles.some((m) => m.id === e)) err(join(dir, e), 'milestone folder is not listed in road.json');
  }
}

// ---------- admin-only classes: data/classes.json "visibility": "admin" must match ADMIN_ONLY_CLASSES in app/access.js ----------
{
  const m = readFileSync(join(ROOT, 'app', 'access.js'), 'utf8').match(/ADMIN_ONLY_CLASSES\s*=\s*\[([^\]]*)\]/);
  const noClass = Object.values(MAPS).map((x) => x.cls).filter((c) => !index.classes.some((x) => x.id === c)); // Management: drawn maps, not in classes.json
  const inApp = (m ? m[1].match(/'([^']+)'/g) || [] : []).map((x) => x.slice(1, -1)).filter((c) => !noClass.includes(c)).sort().join();
  const inData = index.classes.filter((c) => c.visibility === 'admin').map((c) => c.id).sort().join();
  if (inApp !== inData) err(join(ROOT, 'data', 'classes.json'), `admin-only classes [${inData}] must match ADMIN_ONLY_CLASSES [${inApp}] in app/access.js`);
}

// ---------- library: chapter links point at real chapters; "text" matches the chapter's full text ----------
{
  const routes = new Map();
  for (const c of index.classes) for (const st of c.streams) for (const sb of st.subjects) for (const u of sb.units || []) for (const ch of u.chapters) routes.set(`#/${c.id}${st.id === 'general' ? '' : '/' + st.id}/${sb.id}/${ch.id}`, ch);
  for (const { path, w } of libraryChecks) {
    const ch = routes.get(w.chapter);
    if (!ch) { err(path, `work ${w.id}: chapter ${w.chapter} does not exist`); continue; }
    if (!!ch.items?.fulltext !== !!w.text && !existsSync(join(ROOT, 'content', 'library', w.id, 'fulltext.md'))) err(path, `work ${w.id}: "text" must be ${!!ch.items?.fulltext} (its chapter ${ch.items?.fulltext ? 'has' : 'has no'} full text)`);
  }
}

// ---------- the drawn maps (app/maps.js): <dir>/<id>.json + <id>.svg → an index in data/ ----------
// HVAC: content/class-hvac/building → data/hvac-building.json · Economics: content/class-economics/map → data/economics-map.json
// Management: content/class-management/map → data/value-chain.json · content/class-management/lessons → data/management-lessons.json (no books)
const drawnMaps = [];
for (const { cls, root: rootId, dir: at0, index: out, gateLast } of Object.values(MAPS)) {
  const dir = join(ROOT, at0);
  if (existsSync(dir)) {
    const nodes = new Map();
    for (const f of readdirSync(dir).filter((x) => x.endsWith('.json')).sort()) {
      const path = join(dir, f), d = readJSON(path);
      if (!validate('building', path, d)) continue;
      if (d.id !== f.slice(0, -5)) err(path, `id must be "${f.slice(0, -5)}"`);
      nodes.set(d.id, { d: { parts: [], ...d }, path });
    }
    const parts = {}, sections = {};
    const shelf = new Map(index.classes.find((c) => c.id === cls)?.streams.flatMap((st) => st.subjects).map((x) => [x.id, x]) || []);
    const slugOf = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().replace(/ /g, '-').slice(0, 48); // as in app/views/reader.js
    const notesOf = (ref) => join(ROOT, 'content', `class-${cls}`, 'general', ref.split('#')[0], 'notes.md');
    const use = (path, ref) => {
      if (sections[ref]) return ref;
      const [at, h] = ref.split(/#(.+)/), [book, chapter] = at.split('/');
      const ch = shelf.get(book)?.units?.flatMap((u) => u.chapters).find((c) => c.id === chapter);
      if (!ch || !existsSync(notesOf(ref))) { err(path, `${ref}: no such written chapter`); return null; }
      const sec = { n: ch.number, t: ch.title };
      if (h) {
        const plain = (x) => x.replace(/\*\*/g, '').replace(/\[\[([^\]|]+)(\|[^\]]*)?\]\]/g, '$1').trim();
        const chunk = readFileSync(notesOf(ref), 'utf8').split(/^## /m).slice(1).find((x) => plain(x.split('\n')[0]) === h);
        if (!chunk) { err(path, `${ref}: no such ## heading in its notes`); return null; }
        sec.h = h; sec.j = slugOf(h);
        const b = chunk.match(/^\*\*In one breath:\*\*\s*(.+)$/m);
        if (b) sec.b = plain(b[1]);
      }
      sections[ref] = sec;
      return ref;
    };
    for (const { d, path } of nodes.values()) {
      if (d.id === rootId ? d.in : !nodes.has(d.in)) err(path, `"in" must name the drawn part this one sits in (${rootId} itself has none)`);
      else if (d.in && !nodes.get(d.in).d.parts?.some((p) => p.id === d.id)) err(path, `${d.in}.json does not list ${d.id} in its parts`);
      let svg;
      if (d.figure) { const np = notesOf(d.figure.at); svg = existsSync(np) ? resolveRef(d.figure.id, readFileSync(np, 'utf8')) : null; }
      else { const sp = join(dir, `${d.id}.svg`); svg = existsSync(sp) ? readFileSync(sp, 'utf8') : null; }
      if (!svg) err(path, d.figure ? `figure ${d.figure.at}#${d.figure.id} not found` : `${d.id}.svg is missing`);
      else for (const x of svgProblems(svg)) err(path, `drawing: ${x}`);
      const drawn = new Set([...(svg || '').matchAll(/data-part="([^"]+)"/g)].map((m) => m[1]));
      for (const id of drawn) if (!d.parts.some((p) => p.id === id)) err(path, `the drawing has a part "${id}" that is not in parts`);
      const seen = new Set();
      for (const p of d.parts) {
        if (seen.has(p.id)) err(path, `part ${p.id} is listed twice`); seen.add(p.id);
        if (d.parts.some((q) => q.group) && !p.group) err(path, `part ${p.id} needs a group, like the others here`);
        if (p.word && !books.get(bookOf(cls)).entries.has(p.word)) err(path, `part ${p.id}: no Dictionary entry "${p.word}"`);
        if (!d.figure && !drawn.has(p.id)) err(path, `part ${p.id} is not in the drawing (<g data-part="${p.id}">)`);
        if (parts[p.id] && !nodes.has(p.id)) err(path, `part ${p.id} is also in ${parts[p.id].in}: a shared part needs its own file, else give it another id`);
        const own = nodes.get(p.id)?.d;
        if (own && own.in !== d.id) continue; // shared: described where it lives
        parts[p.id] = { t: own?.title || p.title, l: own?.line || p.line, in: d.id, ...(own ? { own: 1 } : {}), ...(p.later ? { later: 1 } : {}), ...(p.word ? { w: p.word } : {}), ...(p.read ? { r: p.read.map((r) => use(path, r)).filter(Boolean) } : {}) };
      }
      for (const r of d.ripples || []) for (const st of r.steps) if (!d.parts.some((p) => p.id === st.at)) err(path, `ripple ${r.id}: "${st.at}" is not a part of this drawing`);
      for (const r of [...(d.read || []), ...(d.site || []), ...(d.problems || [])]) use(path, r);
    }
    const root = nodes.get(rootId);
    if (root) parts[rootId] = { t: root.d.title, l: root.d.line, own: 1 };
    for (const { d, path } of nodes.values()) for (const l of d.links || []) {
      if (!parts[l.to]) err(path, `link to "${l.to}": no such part`);
      else if (l.to === d.id) err(path, 'a part cannot link to itself');
      else (parts[l.to].by ||= []).push(d.id);
    }
    const order = []; // the walk: each drawn part, then the drawn parts inside it
    const walk = (id) => { if (order.includes(id)) return; const after = gateLast && id !== rootId; if (!after) order.push(id); for (const p of nodes.get(id).d.parts) if (!p.later && nodes.get(p.id)?.d.in === id) walk(p.id); if (after) order.push(id); }; // gateLast: a level comes after its steps
    if (root) walk(rootId);
    drawnMaps.push([out, { order: order.slice(1), parts, sections }]);
  }
}

// the daily read (#/topics, status/daily-read.md): every article of its notebooks once, under a topic that exists, title and place as in the text
{
  const path = join(ROOT, 'data', 'daily-read.json'), d = readJSON(path);
  if (d) {
    const topics = new Set(d.topics.map((t) => t.id)), seen = new Set();
    for (const p of d.pieces) {
      const at = `${p.work}/${p.n}`, ft = join(ROOT, 'content', 'library', p.work, 'fulltext.md');
      const heads = existsSync(ft) ? [...readFileSync(ft, 'utf8').matchAll(/^## (.+)$/gm)].map((m) => m[1].trim()) : [];
      if (heads[p.n - 1] !== p.title) err(path, `${at}: "${p.title}" is not section ${p.n} of content/library/${p.work}/fulltext.md`);
      if (!topics.has(p.topic)) err(path, `${at}: no topic "${p.topic}"`);
      if (seen.has(at)) err(path, `${at}: listed twice`);
      if (!d.works.includes(p.work)) err(path, `${at}: "works" does not name ${p.work}`);
      if (!p.by || !(p.minutes > 0) || !['en', 'hi'].includes(p.lang) || (p.lang === 'hi' && !p.en)) err(path, `${at}: needs by, minutes, lang (en or hi) and, for Hindi, its name in English ("en")`);
      seen.add(at);
    }
    for (const w of d.works) {
      const n = [...readFileSync(join(ROOT, 'content', 'library', w, 'fulltext.md'), 'utf8').matchAll(/^## /gm)].length;
      for (let i = 1; i <= n; i++) if (!seen.has(`${w}/${i}`)) err(path, `${w}/${i}: a new article without a topic (node scripts/topic-check.mjs)`);
    }
  }
}

// suggestions point to a real book: a subject of a class or a Library work
for (const { path, key } of suggestionChecks) {
  const [a, b] = key.split('/');
  const ok = a === 'library' ? existsSync(join(ROOT, 'content', 'library', b)) || readJSON(join(ROOT, 'data', 'library.json'))?.works?.some((w) => w.id === b)
    : index.classes.some((c) => c.id === a && c.streams.some((st) => st.subjects.some((x) => x.id === b)));
  if (!ok) err(path, `${key}: no such book (use <class>/<subject> or library/<work id>)`);
}

// ---------- report & write ----------
for (const w of warnings) console.warn(`warn  ${w}`);
for (const e of errors) console.error(`ERROR ${e}`);

const live = index.classes.flatMap((c) => c.streams.flatMap((s) => s.subjects.filter((x) => x.status === 'live')));
const totals = live.reduce((t, s) => {
  t.subjects++;
  t.chapters += s.counts?.chapters ?? 0;
  t.notes += s.counts?.notes ?? 0;
  t.mustknow += s.counts?.mustknow ?? 0;
  t.formulas += s.counts?.formulas ?? 0;
  t.questionFiles += s.counts?.questions ?? 0;
  t.questions += s.units.flatMap((u) => u.chapters).reduce((a, c) => a + c.questions, 0);
  return t;
}, { subjects: 0, chapters: 0, notes: 0, mustknow: 0, formulas: 0, questionFiles: 0, questions: 0 });
console.log(`live subjects: ${totals.subjects} · chapters listed: ${totals.chapters} · read notes: ${totals.notes} · must-know: ${totals.mustknow} · formulas: ${totals.formulas} · question files: ${totals.questionFiles} (${totals.questions} questions)`);

if (errors.length) {
  console.error(`\n${errors.length} error(s). data/index.json not written.`);
  process.exit(1);
}
if (!CHECK_ONLY) {
  writeFileSync(join(ROOT, 'data', 'index.json'), JSON.stringify(index, null, 2) + '\n');
  writeFileSync(join(ROOT, 'data', 'likely.json'), JSON.stringify(likely) + '\n');
  writeFileSync(join(ROOT, 'data', 'memory.json'), JSON.stringify(memory, null, 1) + '\n');
  writeFileSync(join(ROOT, 'data', 'dictionary-index.json'), JSON.stringify({ generated: index.generated, count: dictIndex.length, entries: dictIndex }) + '\n');
  for (const c of GLOSSARY_CLASSES) { const gi = wordIndex(books.get(c)); writeFileSync(join(ROOT, 'data', 'glossary', `${c}-index.json`), JSON.stringify({ generated: index.generated, count: gi.length, entries: gi }) + '\n'); }
  for (const [out, d] of drawnMaps) writeFileSync(join(ROOT, out), JSON.stringify(d) + '\n');
  console.log(`wrote data/index.json (${warnings.length} warning(s))`);
} else {
  console.log(`check passed (${warnings.length} warning(s))`);
}
