// Views load on demand: a chapter page fetches chapter.js and what it uses, not all twenty screens.
import { emptyState } from '../ui.js';

const ROUTE_MODULE = { streams: 'classes', 'subjects-of': 'classes', language: 'classes', locked: 'classes', subjects: 'classes', about: 'more', glossary: 'dictionary', mile: 'road', request: 'signin', access: 'signin', login: 'signin', awaiting: 'signin', reset: 'signin' };
/** Start fetching a route's code now (while the session is checked), without running it. */
export function prefetchView(name) { const load = L[ROUTE_MODULE[name] || name]; if (load) load().catch(() => {}); }

const lazy = (load, name) => async (r, ctx) => (await load())[name](r, ctx);
const L = {
  home: () => import('./home.js'),
  school: () => import('./school.js'),
  career: () => import('./career.js'),
  road: () => { import('../markdown.js').then((m) => m.preloadMarkdown()).catch(() => {}); return import('./road.js'); },
  classes: () => import('./classes.js'),
  subject: () => import('./subject.js'),
  // a chapter route also warms up the notes renderer (marked, DOMPurify, KaTeX) and the chapter list
  chapter: () => { import('../markdown.js').then((m) => m.preloadMarkdown()).catch(() => {}); return import('./chapter.js'); },
  practice: () => import('./practice.js'),
  progress: () => import('./progress.js'),
  more: () => import('./more.js'),
  recall: () => import('./recall.js'),
  signin: () => import('./signin.js'),
  admin: () => import('./admin.js'),
  cards: () => import('./cards.js'),
  timetable: () => import('./timetable.js'),
  mind: () => import('./mind.js'),
  dictionary: () => import('./dictionary.js'),
  library: () => import('./library.js'),
  books: () => import('./books.js'),
  students: () => import('./students.js'),
  write: () => import('./write.js'),
  requests: () => import('./requests.js'),
  building: () => import('./building.js'),
  articles: () => import('./articles.js'),
};

export const views = {
  home: lazy(L.home, 'home'),
  school: lazy(L.school, 'school'),
  career: lazy(L.career, 'career'),
  road: lazy(L.road, 'road'),
  mile: lazy(L.road, 'mile'),
  classes: lazy(L.classes, 'classes'),
  streams: lazy(L.classes, 'streams'),
  'subjects-of': lazy(L.classes, 'subjectsOf'),
  language: lazy(L.classes, 'language'),
  locked: lazy(L.classes, 'locked'),
  subjects: lazy(L.classes, 'subjectsTab'),
  subject: lazy(L.subject, 'subject'),
  chapter: lazy(L.chapter, 'chapter'),
  practice: lazy(L.practice, 'practice'),
  progress: lazy(L.progress, 'progress'),
  more: lazy(L.more, 'more'),
  recall: lazy(L.recall, 'recallDue'),
  about: async (r) => (await L.more()).more({ ...r, sub: 'about' }),
  signin: lazy(L.signin, 'signin'),
  request: lazy(L.signin, 'request'),
  access: lazy(L.signin, 'request'),
  login: lazy(L.signin, 'signin'),
  awaiting: lazy(L.signin, 'awaiting'),
  reset: lazy(L.signin, 'reset'),
  admin: lazy(L.admin, 'admin'),
  cards: lazy(L.cards, 'cardsRoute'),
  mind: lazy(L.mind, 'mind'),
  dictionary: lazy(L.dictionary, 'dictionary'),
  glossary: lazy(L.dictionary, 'glossary'),
  library: lazy(L.library, 'library'),
  books: lazy(L.books, 'booksRoute'),
  students: lazy(L.students, 'students'),
  write: lazy(L.write, 'write'),
  timetable: async (r, ctx) => { const m = await L.timetable(); return r.sub === 'setup' ? m.timetableSetup(r, ctx) : m.timetable(r, ctx); },
  'not-found': async () => ({
    title: 'Not found', tab: 'home',
    html: emptyState({ icon: 'alert', title: 'That page does not exist', text: 'Check the link, or start from Home.', action: '<a class="btn btn--secondary" href="#/home">Go to Home</a>' }),
  }),
  requests: lazy(L.requests, 'requests'),
  building: lazy(L.building, 'building'),
  articles: lazy(L.articles, 'articles'),
};
