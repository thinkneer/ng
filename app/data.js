// Data access: index.json (built), classes.json and chapter content. All relative to the app root.
import { subjectAllowed, classVisible } from './access.js';
const cache = new Map();
const visibleCache = new WeakMap();
/** The built index without the classes this member may not see (admin-only classes, CLAUDE.md §1b). */
function visibleIndex(idx) {
  if (idx.classes.every((c) => classVisible(c.id))) return idx;
  const key = idx.classes.filter((c) => !classVisible(c.id)).map((c) => c.id).join();
  const hit = visibleCache.get(idx);
  if (hit?.key === key) return hit.idx;
  const out = { ...idx, classes: idx.classes.filter((c) => classVisible(c.id)) };
  visibleCache.set(idx, { key, idx: out });
  return out;
}

async function getJSON(path) {
  if (cache.has(path)) return cache.get(path);
  const p = fetch(path, { cache: 'no-cache' }).then(async (r) => {
    if (!r.ok) throw new Error(`${r.status} ${path}`);
    return r.json();
  });
  cache.set(path, p);
  p.catch(() => cache.delete(path));
  return p;
}
async function getText(path) {
  const key = `text:${path}`;
  if (cache.has(key)) return cache.get(key);
  const p = fetch(path, { cache: 'no-cache' }).then(async (r) => (r.ok ? r.text() : null));
  cache.set(key, p);
  return p;
}

export const data = {
  index: () => getJSON('data/index.json').then(visibleIndex),
  classes: () => getJSON('data/classes.json'),
  exams: (cls, year) => getJSON(`data/exams/class-${cls}-${year}.json`),
  plan: (cls, year) => getJSON(`data/plans/class-${cls}-${year}.json`),
  pattern: (cls, subject) => getJSON(`data/patterns/class-${cls}/${subject}.json`),

  /** Resolve class/stream/subject objects from the built index. Classes 9–10 have stream "general". */
  async resolve(classId, streamId, subjectId) {
    const idx = await this.index();
    const cls = idx.classes.find((c) => c.id === classId);
    if (!cls) return { cls: null };
    const stream = streamId ? cls.streams.find((s) => s.id === streamId) : null;
    const subject = stream && subjectId ? stream.subjects.find((s) => s.id === subjectId) : null;
    return { idx, cls, stream, subject };
  },
  chapterOf(subject, chapterId) {
    for (const u of subject.units) {
      const ch = u.chapters.find((c) => c.id === chapterId);
      if (ch) return { unit: u, chapter: ch };
    }
    return { unit: null, chapter: null };
  },
  allChapters(subject) {
    return subject.units.flatMap((u) => u.chapters.map((c) => ({ ...c, unitObj: u })));
  },
  notes: (subject, chapterId) => getText(`${subject.path}/${chapterId}/notes.md`),
  mustknow: (subject, chapterId) => getText(`${subject.path}/${chapterId}/mustknow.md`),
  formulas: (subject, chapterId) => getText(`${subject.path}/${chapterId}/formulas.md`),
  fulltext: (subject, chapterId) => getText(`${subject.path}/${chapterId}/fulltext.md`),
  sheets: (subject, chapterId) => getText(`${subject.path}/${chapterId}/sheets.md`),
  bookmap: (subject, chapterId) => getJSON(`${subject.path}/${chapterId}/bookmap.json`),
  timeline: (subject) => getJSON(`${subject.path}/timeline.json`),
  roadmap: (subject) => getJSON(`${subject.path}/roadmap.json`),
  questions: (subject, chapterId) => getJSON(`${subject.path}/${chapterId}/questions.json`),
  cards: (subject, chapterId) => getJSON(`${subject.path}/${chapterId}/cards.json`),
  mindTools: () => getJSON('data/mind-tools.json'),
  memory: () => getJSON('data/memory.json').catch(() => ({})),
  chapterMeta: (subject, chapterId) => getJSON(`${subject.path}/${chapterId}/chapter.json`).catch(() => null),

  /** Live subjects for the student's chosen class/stream that the admin lets this member open. */
  async liveSubjects(classId, streamId) {
    const { cls, stream } = await this.resolve(classId, streamId);
    if (!cls) return [];
    const st = stream || cls.streams[0];
    return st ? st.subjects.filter((s) => s.status === 'live' && subjectAllowed(cls.id, st.id, s.id)) : [];
  },
  /** Paper dates for a class, by board year inferred from the first subject with an exam_date. */
  async examsFor(classId, streamId) {
    const { stream, cls, idx } = await this.resolve(classId, streamId);
    const st = stream || cls?.streams?.[0];
    const dated = st?.subjects.find((s) => s.exam_date);
    if (!dated) return null;
    const year = dated.exam_date.slice(0, 4);
    const key = `${classId}-${year}`;
    if (!idx.exams[key]) return null;
    return this.exams(classId, year);
  },
};

// Classes after Class 12 (admin decisions: HVAC 7 Dec 2026, Feynman Lectures 8 Dec 2026, IELTS 9 Dec 2026) have no streams and no CBSE syllabus.
// Language Foundations (admin decision, 12 Dec 2026): grammar and craft books for any reader, no streams, depth-first.
export const AFTER_12 = ['hvac', 'feynman', 'ielts', 'languages'];
export function afterTwelve(classId) { return AFTER_12.includes(String(classId)); }
/** What a full paper follows: the board pattern (Class 10, 12), the school's (9, 11) or a self-test (after Class 12). */
export function patternWord(classId) { return afterTwelve(classId) ? 'self-test' : ['10', '12'].includes(String(classId)) ? 'board' : 'school exam'; }
// Depth-first books (admin decision, 12 Dec 2026): HVAC and Feynman are for understanding, not for timed papers.
// Their pages show a roadmap / timeline guide and untimed worked problems; no Formula sheet, Exam eve, Exam mode or marks.
// IELTS stays exam-shaped: it is a timed test.
export const DEPTH_FIRST = ['hvac', 'feynman', 'languages'];
export function depthFirst(classId) { return DEPTH_FIRST.includes(String(classId)); }
/** Problem levels used by depth-first books instead of marks and question types. */
export const LEVELS = [
  { id: 'check', label: 'Check the idea', sub: 'Quick checks · answered for you', types: ['mcq', 'ar'] },
  { id: 'reason', label: 'Reason it out', sub: 'Short explanations and worked steps', types: ['vsa2', 'sa3'] },
  { id: 'deep', label: 'Deep problems', sub: 'From first principles · take your time', types: ['la5', 'case'] },
];
export const levelOf = (type) => LEVELS.find((l) => l.types.includes(type)) || LEVELS[1];
export function streamless(classId) { return classId === '9' || classId === '10' || afterTwelve(classId); }
// "Class 12" for school classes; a class after Class 12 is just its name.
const CLASS_NAMES = { hvac: 'HVAC', feynman: 'Feynman Lectures', ielts: 'IELTS', languages: 'Language Foundations' };
/** "Unit II · " for a real unit number (II, B, C2, 3, u3 → 3); nothing for a short code id (phy, bio, nos), so codes never show. */
export function unitTag(u) {
  const id = String(u?.id ?? '');
  if (/^unit\s/i.test(String(u?.name || ''))) return ''; // the name already says "Unit 1 · …"
  if (/^([IVXLC]+|[A-Z]\d?|\d+)$/.test(id)) return `Unit ${id} · `;
  const n = id.match(/^u(\d+)$/);
  return n ? `Unit ${n[1]} · ` : '';
}
export function className(classId) { return CLASS_NAMES[classId] || `Class ${classId}`; }
export function routeFor(classId, streamId, subjectId, chapterId, tab) {
  const parts = ['#', classId];
  if (!streamless(classId) && streamId) parts.push(streamId);
  if (subjectId) parts.push(subjectId);
  if (chapterId) parts.push(chapterId);
  if (tab) parts.push(tab);
  return parts.join('/');
}
