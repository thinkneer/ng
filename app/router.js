// Hash router. Routes:
//   #/ = #/home (one next task, three doors)  #/school (the member's class, then Classes 9–12)  #/career (the books after Class 12)  #/today, #/plan (→ Home)  #/subjects  #/classes  #/practice  #/progress  #/more[/x]  #/mind[/<tool>]  #/dictionary[/<word>]  #/glossary[/<term>] (HVAC, admin only)  #/library[/book|writer|read/<id>]  #/books[/<id>]  #/write[/…] (admin's private writing space)  #/requests[/open|done|discarded] (admin: read and request)  #/topics (the daily read: every article by topic)  #/goal[/example] (the member's own goal grid)  #/works (Great Works: the Great Pyramid, one scroll)  #/articles[/<id>[/read]] (admin: pasted links, our notes, the saved article)
//   #/management                     two drawn maps without books (admin only): #/management/chain[/<part>] = Porter's value chain · #/management/lessons[/<book>] = one working day, seventeen business books
//   #/<class>                        class 9–10, hvac, feynman, ielts, languages and economics → subject list; 11–12 → stream picker
//   #/ai                             the AI road; #/ai/mile-<n>[/watch|read|paper|build|gate] = one milestone
//   #/economics = #/economics/map[/<part>]  one economy on a page, place inside place   #/economics/books  its book
//   #/hvac = #/hvac/building[/<part>]  the building cut open, part inside part (admin only)   #/hvac/chiller[/<step>]  the air-cooled chiller path, six levels   #/hvac/books  its books on a shelf
//   #/<class>/<stream>               subject list (11–12)
//   #/<class>/<stream>/likely        likely board questions, every subject on one page (…/<subject>/likely = one subject, …/<chapter>/likely = one chapter)
//   #/<class>/<language>             11–12: English / Hindi … page, every course's books by name (Flamingo, Vistas, Kaleidoscope)
//   #/<class>[/<stream>]/<subject>   chapter list
//   #/<class>[/<stream>]/<subject>/<chapter>[/<tab>[/<extra>]]   (quiz/<type>, read/<notes heading>, book/<where>)
import { streamless } from './data.js';

export const LANG_FAMILY = /^(english|hindi|sanskrit|urdu)$/;

export function parseHash(hash = location.hash) {
  const raw = hash.replace(/^#\/?/, '').replace(/\/+$/, '');
  const seg = raw.split('/').filter(Boolean).map(decodeURIComponent);
  if (seg.length === 0 || ['home', 'today', 'plan'].includes(seg[0])) return { name: 'home', seg };
  const top = seg[0];
  if (top === 'management') {
    if (!seg[1]) return { name: 'management', classId: top, seg };
    const map = { chain: 'management', lessons: 'lessons' }[seg[1]];
    return map ? { name: 'building', classId: top, map, part: seg[2] || null, seg } : { name: 'not-found', classId: top, seg };
  }
  if (/^(9|10|11|12|hvac|feynman|ielts|languages|ai|economics)$/.test(top)) {
    const classId = top;
    // HVAC and Economics open as a drawn map (app/maps.js); their books stand on …/books and keep their own routes.
    const place = { hvac: 'building', economics: 'map' }[classId];
    if (place && (!seg[1] || seg[1] === place)) return { name: 'building', classId, part: seg[2] || null, seg };
    if (classId === 'hvac' && seg[1] === 'chiller') return { name: 'building', classId, map: 'chiller', part: seg[2] || null, seg };
    if (place && seg[1] === 'books') return { name: 'subjects-of', classId, streamId: 'general', seg };
    let i = 1;
    let streamId = 'general';
    // AI is one road of milestones (app/road.js); its two earlier books keep their own routes below.
    if (classId === 'ai' && !seg[1]) return { name: 'road', classId, seg };
    if (classId === 'ai' && /^mile-\d+$/.test(seg[1])) return { name: 'mile', classId, mile: seg[1], step: seg[2] || null, seg };
    // #/12/english — one page per language (English, Hindi…) with every book of every course on it, by book name.
    if (!streamless(classId) && seg.length === 2 && LANG_FAMILY.test(seg[1])) return { name: 'language', classId, lang: seg[1], seg };
    if (!streamless(classId)) { streamId = seg[1] || null; i = 2; }
    const subjectId = seg[i] || null;
    const chapterId = seg[i + 1] || null;
    const tab = seg[i + 2] || null;
    const extra = seg[i + 3] || null; // e.g. …/<chapter>/quiz/<type>
    if (!streamId) return { name: 'streams', classId, seg };
    if (!subjectId) return { name: 'subjects-of', classId, streamId, seg };
    if (subjectId === 'likely') return { name: 'likely', classId, streamId, seg }; // every subject's likely board questions
    if (!chapterId) return { name: 'subject', classId, streamId, subjectId, seg };
    return { name: 'chapter', classId, streamId, subjectId, chapterId, tab: tab || null, extra, seg };
  }
  if (top === 'more') return { name: 'more', sub: seg[1] || null, seg };
  if (['school', 'career', 'subjects', 'classes', 'practice', 'progress', 'about', 'request', 'access', 'login', 'awaiting', 'reset', 'admin', 'search', 'recall', 'signin', 'cards', 'timetable', 'mind', 'students', 'dictionary', 'glossary', 'library', 'books', 'write', 'requests', 'articles', 'topics', 'goal', 'works', 'guide'].includes(top)) return { name: top, sub: seg[1] || null, seg };
  return { name: 'not-found', seg };
}

const scrollMemory = new Map();
let current = null;

export function createRouter({ render, scroller }) {
  let navigatingBack = false;
  async function handle() {
    const prevHash = current;
    if (prevHash != null) scrollMemory.set(prevHash, scroller.scrollTop);
    current = location.hash || '#/';
    const route = parseHash(current);
    await render(route);
    const remembered = navigatingBack ? scrollMemory.get(current) : undefined;
    scroller.scrollTo({ top: remembered ?? 0, behavior: 'instant' });
    navigatingBack = false;
  }
  window.addEventListener('hashchange', handle);
  window.addEventListener('popstate', () => { navigatingBack = true; });
  return { start: handle, go: (hash) => { if (location.hash === hash) handle(); else location.hash = hash; }, back: () => history.back() };
}
