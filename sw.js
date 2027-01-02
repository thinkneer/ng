/* ng service worker.
   - App shell: precached, versioned by CACHE_VERSION (stamped at deploy by scripts/stamp-sw.mjs).
   - Content (content/**, data/**): stale-while-revalidate so notes, plan and practice work offline once opened;
     the lists in FRESH (data/index.json …) are network-first with a 3 s limit, so new chapters show at once.
   - Vendored libraries (vendor/**: KaTeX, marked, DOMPurify, fonts): cache-first, version-pinned.
   Updates: the new worker waits; the page shows "New version available" and posts SKIP_WAITING. */
const CACHE_VERSION = 'dev189';
const SHELL = `ng-shell-${CACHE_VERSION}`;
const CONTENT = 'ng-content-v2'; // v2 (Dec 2026): drops the old content cache once
// Lists that say what exists (chapters, Library, Dictionary): always try the network first so a new chapter shows at once.
const FRESH = new Set(['content/class-ai/road/road.json', 'data/index.json', 'data/classes.json', 'data/library.json', 'data/dictionary-index.json', 'data/glossary/hvac-index.json', 'data/hvac-building.json', 'data/chiller-path.json', 'data/economics-map.json', 'data/value-chain.json', 'data/management-lessons.json', 'data/memory.json', 'data/daily-read.json', 'data/likely.json']);
const LIBS = 'ng-libs-v1';
const KEEP = new Set([SHELL, CONTENT, LIBS]);

const SHELL_FILES = [
  './', './index.html', './manifest.webmanifest',
  './styles/tokens.css', './styles/base.css', './styles/layout.css', './styles/components.css', './styles/fonts.css', './styles/reader.css', './styles/print.css', './styles/interactive.css', './styles/exam.css',
  './app/main.js', './app/router.js', './app/store.js', './app/access.js', './app/timetable.js', './app/data.js', './app/ui.js', './app/icons.js', './app/theme.js', './app/pwa.js', './app/markdown.js',
  './app/views/index.js', './app/views/school.js', './app/views/career.js', './app/road.js', './app/views/road.js', './app/views/dive.js', './app/articles.js', './app/article-live.js', './app/views/articles.js', './app/guide.js', './app/views/guide.js', './app/views/guide-play.js', './app/views/guide-sheets.js', './app/views/guide-cards.js', './app/deck.js', './app/toys.js', './styles/play.css', './styles/deck.css', './app/daily.js', './app/goal.js', './app/goal-week.js', './app/views/goal-week.js', './app/views/goal.js', './styles/goal.css', './app/views/works.js', './app/pyramid.js', './styles/works.css', './content/works/great-pyramid.json', './app/views/topics.js', './app/views/likely.js', './app/views/class.js', './app/class-optics.js', './styles/class.css', './app/views/classes.js', './app/views/subject.js', './app/views/chapter.js',
  './app/views/practice.js', './app/views/progress.js', './app/views/home.js', './app/views/more.js', './app/views/reader.js', './app/extract.js', './app/views/recall.js', './app/views/formulas.js', './app/views/exameve.js', './app/views/quiz.js', './app/views/exam.js', './app/exam-builder.js', './app/db.js', './app/recall.js', './app/pile.js', './app/highlights.js', './app/auth.js', './app/quotes.js', './app/views/signin.js', './app/views/admin.js', './app/cards.js', './app/views/cards.js', './app/blocks/parse.js', './app/blocks/expr.js', './app/blocks/engine.js', './app/blocks/kit.js', './app/blocks/figure.js', './app/blocks/graph.js', './app/blocks/steps.js', './app/blocks/numerical.js', './app/blocks/mnemonic.js', './app/blocks/draw.js', './app/blocks/derive.js', './app/blocks/explain.js', './app/blocks/compare.js', './app/blocks/fill.js', './app/blocks/video.js', './app/blocks/lab.js', './app/blocks/say.js', './app/speak.js', './app/dialogue.js', './app/listen.js', './app/blind.js', './app/views/extras.js', './app/views/paper.js', './app/views/timetable.js', './app/views/mind.js', './app/views/students.js', './app/sync.js', './app/dictionary.js', './app/views/dictionary.js', './app/views/library.js', './styles/library.css', './app/books.js', './app/bookflow.js', './app/views/books.js', './app/handbook.js', './app/views/handbook.js', './app/unzip.js', './app/share.js', './app/writing.js', './app/views/write.js', './app/requests.js', './app/views/requests.js', './app/locks.js', './app/steps.js', './app/views/steps.js', './app/views/building.js', './app/views/management.js', './app/maps.js', './styles/building.css', './styles/write.css',
  './assets/icons/icon-192.png', './assets/icons/icon-64.png', './assets/icons/icon-512.png', './assets/icons/favicon.svg',
  './assets/doors/school.svg', './assets/doors/library.svg', './assets/doors/career.svg', './assets/doors/works.svg',
  './data/classes.json', './data/index.json', './data/mind-tools.json',
  './vendor/marked.esm.js', './vendor/purify.es.mjs', './vendor/katex/katex.mjs', './vendor/katex/katex.min.css', './vendor/katex/contrib/auto-render.mjs', './vendor/katex/contrib/mhchem.mjs',
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(SHELL);
    // Add one by one so a single missing file doesn't fail the whole install.
    await Promise.all(SHELL_FILES.map((f) => cache.add(new Request(f, { cache: 'reload' })).catch((e) => console.warn('[sw] precache miss', f, e))));
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) if (!KEEP.has(key)) await caches.delete(key);
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data?.type === 'SKIP_WAITING') self.skipWaiting();
});

const sameOrigin = (url) => url.origin === self.location.origin;
const scopePath = new URL(self.registration.scope).pathname;

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);

  if (!sameOrigin(url)) return;

  const path = url.pathname.startsWith(scopePath) ? url.pathname.slice(scopePath.length) : url.pathname;

  // Navigations: serve the cached shell (hash routing means one HTML document)
  if (request.mode === 'navigate') { event.respondWith(shellFirst(request)); return; }
  if (path === 'data/users.json') { event.respondWith(networkFirst(request, CONTENT)); return; } // approvals must show up at once
  // Dictionary and glossary letter files: network-first too, so a richer entry shows on the first open, not the second.
  if (FRESH.has(path) || path.startsWith('data/dictionary/') || path.startsWith('data/glossary/') || path.startsWith('content/class-hvac/building/') || path.startsWith('content/class-hvac/chiller/') || path.startsWith('content/class-economics/map/') || path.startsWith('content/class-management/')) { event.respondWith(freshFirst(request, CONTENT)); return; }
  if (path.startsWith('vendor/')) { event.respondWith(cacheFirst(request, LIBS)); return; }
  if (path.startsWith('content/') || path.startsWith('data/')) { event.respondWith(staleWhileRevalidate(request, CONTENT)); return; }
  // Everything else in the shell: cache, falling back to network (and cache it for next time)
  event.respondWith(cacheFirst(request, SHELL));
});

async function shellFirst(request) {
  const cache = await caches.open(SHELL);
  const cached = await cache.match('./index.html');
  if (cached) {
    // refresh in the background so the next launch has the latest shell
    fetch(request).then((res) => { if (res.ok) cache.put('./index.html', res.clone()); }).catch(() => {});
    return cached;
  }
  try { return await fetch(request); } catch { return offlinePage(); }
}

async function networkFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  try { const res = await fetch(request, { cache: 'no-store' }); if (res.ok) cache.put(request, res.clone()); return res; }
  catch { return (await cache.match(request, { ignoreSearch: true })) || new Response('{"users":[]}', { headers: { 'Content-Type': 'application/json' } }); }
}

/** Network first with a 3-second limit; then the saved copy (offline or slow network). */
async function freshFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  const network = fetch(request, { cache: 'no-cache' }).then((res) => { if (res.ok) cache.put(request, res.clone()); return res; }).catch(() => null);
  const timeout = new Promise((r) => setTimeout(() => r(null), 3000));
  const res = await Promise.race([network, timeout]);
  if (res && res.ok) return res;
  const cached = await cache.match(request, { ignoreSearch: true });
  if (cached) return cached;
  return (await network) || new Response(JSON.stringify({ error: 'offline' }), { status: 504, headers: { 'Content-Type': 'application/json' } });
}

async function cacheFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  const cached = await cache.match(request, { ignoreSearch: true });
  if (cached) return cached;
  try {
    const res = await fetch(request);
    if (res.ok || res.type === 'opaque') cache.put(request, res.clone());
    return res;
  } catch (e) {
    return new Response('', { status: 504, statusText: 'offline' });
  }
}

async function staleWhileRevalidate(request, cacheName) {
  const cache = await caches.open(cacheName);
  const cached = await cache.match(request, { ignoreSearch: true });
  const network = fetch(request).then((res) => { if (res.ok) cache.put(request, res.clone()); return res; }).catch(() => null);
  if (cached) { network.catch(() => {}); return cached; }
  const res = await network;
  return res || new Response(JSON.stringify({ error: 'offline' }), { status: 504, headers: { 'Content-Type': 'application/json' } });
}

function offlinePage() {
  return new Response(`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Offline · ng</title>
  <style>body{font-family:-apple-system,system-ui,sans-serif;background:#F2F2F7;color:#111;display:grid;place-items:center;height:100vh;margin:0;text-align:center;padding:1rem}@media(prefers-color-scheme:dark){body{background:#0E0F13;color:#F2F2F7}}</style>
  <div><h1>You're offline</h1><p>Open ng once while online and it will work offline after that.</p></div>`, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}
