// Read and request (admin decision, 19 Dec 2026: "we read and create on the go"). Nothing new is written until the
// admin asks for it. The admin alone sees:
//   - at the end of the last written chapter of a book: "Request next chapter" (with an optional note);
//   - on a subject page: every chapter still to come with a Request button, and "Request this book" on a book not started;
//   - at the end of a finished book: a few books or articles like it (names only, data/suggestions.json), each with
//     Request or Discard, or "Suggest books like this" when none are listed yet;
//   - #/requests: everything asked, open / done / discarded.
// Requests live in Supabase (supabase/migrations/015_requests.sql, admin-only rows). A scheduled run every 4 hours
// reads the open ones with its run key, builds them oldest first, merges and marks them done (scripts/requests.mjs;
// rules in CLAUDE.md §6a and status/requests.md). Without the table the admin is told to run 015; on the local test
// server requests stay on this device so the screens can be checked.
import { store } from './store.js';
import { db, enabled, errText } from './db.js';
import { data, routeFor } from './data.js';
import { esc, icon, toast, haptic } from './ui.js';

/** Only the admin requests (the local test member is an admin too). */
export function canRequest() { return (store.get('session', null) || {}).role === 'admin'; }

const LOCAL = 'requests.local';
let cache = null; // { rows, missing } for this page load
const listeners = new Set();
const changed = () => { cache = null; for (const f of listeners) f(); };
export function onChange(f) { listeners.add(f); return () => listeners.delete(f); }
/** Redraw `host` after any change, until it leaves the page. */
function live(host, draw) { const f = () => { if (!host.isConnected) { listeners.delete(f); return; } draw(); }; listeners.add(f); }

const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : `${Date.now()}-${Math.random().toString(16).slice(2)}`);
const isMissing = (e) => /PGRST205|42P01|relation .*requests|could not find the table/i.test(`${e?.code || ''} ${e?.message || ''}`);

/** Every request, newest first: { rows, missing } (missing = the 015 table is not there yet). */
export async function list({ fresh = false } = {}) {
  if (cache && !fresh) return cache;
  if (!(await enabled())) { cache = { rows: store.get(LOCAL, []), local: true }; return cache; }
  const c = await db();
  const { data: rows, error } = await c.from('requests').select('*').order('created_at', { ascending: false }).limit(500);
  if (error) { if (isMissing(error)) { cache = { rows: [], missing: true }; return cache; } throw error; }
  cache = { rows: rows || [] };
  return cache;
}

async function insert(row) {
  const base = { kind: 'chapter', class: '', stream: '', subject: '', chapter: '', ref: '', note: '', status: 'open', result: '', ...row };
  if (!(await enabled())) { store.set(LOCAL, [{ ...base, id: uuid(), created_at: new Date().toISOString() }, ...store.get(LOCAL, [])]); changed(); return; }
  const c = await db();
  const { error } = await c.from('requests').insert(base);
  if (error) {
    if (isMissing(error)) throw new Error('Requests need the database step: run supabase/migrations/015_requests.sql in the Supabase SQL editor.');
    if (/duplicate key|23505/i.test(`${error.code} ${error.message}`)) { changed(); return; } // already asked
    throw error;
  }
  changed();
}

/** Open → discarded, discarded → open, open → done (the app marks a chapter request done once the chapter is written). */
export async function setStatus(id, status, result) {
  const patch = { status, ...(status === 'done' ? { done_at: new Date().toISOString(), result: result || '' } : {}) };
  if (!(await enabled())) { store.set(LOCAL, store.get(LOCAL, []).map((r) => (r.id === id ? { ...r, ...patch } : r))); changed(); return; }
  const c = await db();
  const { error } = await c.from('requests').update(patch).eq('id', id);
  if (error) throw error;
  changed();
}

/** Ask for something: { kind, cls, stream, sub, ch, ref, title, note }. */
export async function request({ kind = 'chapter', cls, stream, sub, ch, ref = '', title, note = '' }) {
  return insert({
    kind, class: cls ? String(cls.id || cls) : '', stream: stream ? String(stream.id || stream) : '', subject: sub ? String(sub.id || sub) : '',
    chapter: ch ? String(ch.id || ch) : '', ref, title: String(title).slice(0, 200), note: String(note || '').trim().slice(0, 500),
  });
}

let sugP = null;
/** Books and articles like a finished book (names only): data/suggestions.json → { "<book key>": [{ id, title, by, year, kind }] }. */
export function suggestions() { return (sugP ||= fetch('data/suggestions.json', { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : {})).catch(() => ({}))); }
export const bookKey = (cls, sub) => `${cls.id}/${sub.id}`;

const fmt = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
const openFor = (rows, f) => rows.find((r) => r.status === 'open' && f(r));
const chapterRow = (rows, cls, sub, ch) => openFor(rows, (r) => r.kind === 'chapter' && r.class === cls.id && r.subject === sub.id && r.chapter === ch.id);
const RUN = 'The next run (every 4 hours) writes it.';

function wire(box, handlers) {
  box.addEventListener('click', async (e) => {
    const b = e.target.closest('[data-req]');
    if (!b || b.disabled) return;
    const f = handlers[b.dataset.req];
    if (!f) return;
    b.disabled = true;
    try { await f(b); haptic('success'); } catch (err) { toast(errText(err)); haptic('medium'); b.disabled = false; }
  });
}

function missingNote(st) {
  return st.missing ? '<p class="req__warn t-footnote">Requests need one database step: run <b>015_requests.sql</b> in the Supabase SQL editor.</p>' : '';
}

/* ---------- end of a chapter ---------- */

/** At the end of a chapter's notes (Read tab and the reader). Only on the last written chapter of the book. */
export async function chapterEnd(root, { cls, stream, sub, ch }) {
  if (!root || !canRequest()) return;
  root.innerHTML = '<div data-req-up></div><div data-req-next></div>';
  upgradeBox(root.querySelector('[data-req-up]'), { cls, stream, sub, ch, label: `Ch ${ch.number} · ${ch.title}`, title: `Upgrade ${sub.name} · Ch ${ch.number} · ${ch.title}` });
  const host = root.querySelector('[data-req-next]');
  const order = data.bookOrder(sub);
  const ready = order.filter((c) => data.chapterReady(c));
  if (!ready.length || ready[ready.length - 1].id !== ch.id) return; // the next chapter: only after the last written one
  const coming = order.filter((c) => !data.chapterReady(c));
  const draw = async () => {
    let st;
    try { st = await list(); } catch { return; }
    if (coming.length) {
      const next = order.slice(order.findIndex((c) => c.id === ch.id) + 1).find((c) => !data.chapterReady(c)) || coming[0];
      const asked = chapterRow(st.rows, cls, sub, next);
      host.innerHTML = `<section class="req card" aria-label="Request the next chapter">
        <p class="req__k">${icon('lock', { size: 14 })} Only you see this · read and request</p>
        <p class="t-headline" role="heading" aria-level="2">Next: Ch ${esc(String(next.number))} · ${esc(next.title)}</p>
        ${asked
          ? `<p class="t-footnote t-2 mt-1">Requested ${fmt(asked.created_at)}${asked.note ? ` · “${esc(asked.note)}”` : ''}. ${RUN}</p>
             <div class="row mt-3" style="gap:var(--s-2)"><a class="btn btn--plain btn--sm" href="#/requests">All requests</a><button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(asked.id)}">Cancel request</button></div>`
          : `<p class="t-footnote t-2 mt-1">Not written yet. Ask for it and ${RUN.charAt(4).toLowerCase() + RUN.slice(5)}</p>
             <label class="req__label t-footnote" for="req-note">Note for the writer (optional)</label>
             <input id="req-note" class="req__note" type="text" maxlength="300" placeholder="e.g. more pictures, a harder problem" autocomplete="off">
             <div class="row mt-3" style="gap:var(--s-2);flex-wrap:wrap"><button class="btn btn--unit btn--sm" type="button" data-req="ask">Request next chapter</button>${coming.length > 1 ? `<a class="btn btn--plain btn--sm" href="${routeFor(cls.id, stream.id, sub.id)}">${coming.length} still to come</a>` : ''}</div>`}
        ${missingNote(st)}
      </section>`;
      wire(host.firstElementChild, {
        ask: async () => { await request({ cls, stream, sub, ch: next, title: `${sub.name} · Ch ${next.number} · ${next.title}`, note: host.querySelector('#req-note')?.value }); toast('Requested. The next run writes it.'); },
        cancel: async (b) => { await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
      });
      return;
    }
    await finishedBox(host, st, { key: bookKey(cls, sub), name: sub.name, cls, stream, sub });
  };
  live(host, draw);
  await draw();
}

/** A finished book (every chapter written, or a whole Library book): books or articles like it, names only. */
async function finishedBox(host, st, { key, name, cls = null, stream = null, sub = null }) {
  const all = (await suggestions())[key] || [];
  const seen = (s) => st.rows.find((r) => r.kind === 'book' && r.ref === `${key}#${s.id}`);
  const fresh = all.filter((s) => !seen(s));
  const askedFor = st.rows.filter((r) => r.kind === 'book' && r.ref.startsWith(`${key}#`) && r.status !== 'discarded');
  const sugAsked = openFor(st.rows, (r) => r.kind === 'suggest' && r.ref === key);
  host.innerHTML = `<section class="req card" aria-label="What to read next">
    <p class="req__k">${icon('lock', { size: 14 })} Only you see this · read and request</p>
    <p class="t-headline" role="heading" aria-level="2">You have reached the end of ${esc(name)}</p>
    ${fresh.length ? `<p class="t-footnote t-2 mt-1">Books and articles like it. Request one and the next run starts it; discard the rest.</p>
      <ul class="req__list">${fresh.map((s) => `<li class="req__item"><span class="req__t"><b>${esc(s.title)}</b><span class="t-2">${esc([s.by, s.year, s.kind].filter(Boolean).join(' · '))}</span></span>
        <span class="req__acts"><button class="btn btn--unit btn--sm" type="button" data-req="take" data-id="${esc(s.id)}">Request</button><button class="btn btn--plain btn--sm" type="button" data-req="drop" data-id="${esc(s.id)}" aria-label="Discard ${esc(s.title)}">Discard</button></span></li>`).join('')}</ul>`
    : sugAsked ? `<p class="t-footnote t-2 mt-1">Suggestions asked for ${fmt(sugAsked.created_at)}: a few books and articles like this one come with the next run.</p>`
    : `<p class="t-footnote t-2 mt-1">${all.length ? 'You have answered every suggestion for this book.' : 'No suggestions listed for this book yet.'}</p>
       <div class="row mt-3"><button class="btn btn--secondary btn--sm" type="button" data-req="suggest">Suggest books like this</button></div>`}
    ${askedFor.length ? `<p class="t-footnote t-2 mt-3">Requested: ${askedFor.map((r) => esc(r.title)).join(' · ')} · <a href="#/requests">All requests</a></p>` : ''}
    ${missingNote(st)}
  </section>`;
  const byId = (id) => all.find((s) => s.id === id);
  const ctx = { cls, stream, sub };
  wire(host.firstElementChild, {
    take: async (b) => { const s = byId(b.dataset.id); await request({ ...ctx, kind: 'book', ch: null, ref: `${key}#${s.id}`, title: [s.title, s.by].filter(Boolean).join(' · ') }); toast('Requested. The next run starts it.'); },
    drop: async (b) => { const s = byId(b.dataset.id); await insert({ kind: 'book', ref: `${key}#${s.id}`, title: [s.title, s.by].filter(Boolean).join(' · '), status: 'discarded', class: cls?.id || '', subject: sub?.id || '' }); toast('Discarded'); },
    suggest: async () => { await request({ ...ctx, kind: 'suggest', ch: null, ref: key, title: `Books like ${name}` }); toast('Asked. Suggestions come with the next run.'); },
  });
}

/** Upgrade a written chapter or a book: the admin says in his own words what is needed (more pictures, a harder
 *  problem, a missing section…). Any number may be open at once; the run does them in order. */
export async function upgradeBox(host, { cls = null, stream = null, sub = null, ch = null, ref = '', label, title, head = 'Ask for an upgrade', hint = 'e.g. a picture for the cooling tower, two deeper problems, explain the second law more slowly' }) {
  if (!host || !canRequest()) return;
  const mine = (r) => r.kind === 'upgrade' && r.class === (cls?.id || '') && r.subject === (sub?.id || '') && r.chapter === (ch?.id || '') && r.ref === ref;
  let opened = false;
  const draw = async () => {
    let st; try { st = await list(); } catch { return; }
    const open = st.rows.filter((r) => r.status === 'open' && mine(r));
    const box = host.querySelector('details');
    if (box) opened = box.open;
    host.innerHTML = `<details class="req req--up card"${opened ? ' open' : ''}>
      <summary><span class="req__k">${icon('lock', { size: 14 })} Only you see this</span><span class="t-headline">${esc(head)}</span><span class="t-footnote t-2">${open.length ? `${open.length} asked, waiting for the next run` : `Say what ${esc(label)} needs`}</span></summary>
      ${open.length ? `<ul class="req__asked">${open.map((r) => `<li><span>${esc(r.note)}</span> <span class="t-3">${fmt(r.created_at)}</span> <button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(r.id)}">Cancel</button></li>`).join('')}</ul>` : ''}
      <label class="req__label t-footnote" for="req-up-${esc(ch?.id || 'book')}">What is needed</label>
      <textarea id="req-up-${esc(ch?.id || 'book')}" class="req__note" rows="3" maxlength="500" placeholder="${esc(hint)}"></textarea>
      <div class="row mt-3" style="gap:var(--s-2)"><button class="btn btn--unit btn--sm" type="button" data-req="ask">Request upgrade</button><a class="btn btn--plain btn--sm" href="#/requests">All requests</a></div>
      ${missingNote(st)}</details>`;
    wire(host.firstElementChild, {
      ask: async (b) => {
        const t = host.querySelector('textarea'); const note = t.value.trim();
        if (note.length < 4) { toast('Write what is needed first'); b.disabled = false; t.focus(); return; }
        opened = true;
        await request({ kind: 'upgrade', cls, stream, sub, ch, ref, title, note }); toast('Upgrade requested. The next run does it.');
      },
      cancel: async (b) => { opened = true; await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
    });
  };
  live(host, draw);
  await draw();
}

/** A part of the HVAC building (app/views/building.js) that has no drawing of its own yet: one tap asks for it, with an
 *  optional note. Kept as an upgrade with ref building/<part>, so no database step is needed. */
export async function partRequest(host, { id, title, path }) {
  if (!host || !canRequest()) return;
  const draw = async () => {
    let st; try { st = await list(); } catch { return; }
    const a = openFor(st.rows, (r) => r.kind === 'upgrade' && r.ref === `building/${id}`);
    host.innerHTML = `<section class="req card" aria-label="Request this part">
      <p class="t-headline" role="heading" aria-level="2">${a ? 'Asked for' : 'Open this part up'}</p>
      ${a ? `<p class="t-footnote t-2 mt-1">Requested ${fmt(a.created_at)}${a.note && a.note !== PART_NOTE ? ` · “${esc(a.note)}”` : ''}. The next run draws it, with its own parts inside.</p>
          <div class="row mt-3" style="gap:var(--s-2)"><a class="btn btn--plain btn--sm" href="#/requests">All requests</a><button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(a.id)}">Cancel request</button></div>`
        : `<p class="t-footnote t-2 mt-1">Ask, and the next run adds a new layer: its own drawing, the parts inside it, how it works, what fails on site and what it connects to.</p>
          <label class="req__label t-footnote" for="req-part">What matters most to you (optional)</label>
          <input id="req-part" class="req__note" type="text" maxlength="300" placeholder="e.g. materials on the Gulf market, how to size it" autocomplete="off">
          <div class="row mt-3"><button class="btn btn--unit btn--sm" type="button" data-req="ask">Request ${esc(title)}</button></div>`}
      ${missingNote(st)}</section>`;
    wire(host.firstElementChild, {
      ask: async () => { await request({ kind: 'upgrade', cls: 'hvac', ref: `building/${id}`, title: `HVAC building · ${path}`, note: host.querySelector('#req-part').value.trim() || PART_NOTE }); toast('Requested. The next run draws it.'); },
      cancel: async (b) => { await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
    });
  };
  live(host, draw);
  await draw();
}
const PART_NOTE = 'Draw this part and open the parts inside it.';
/** Parts of the building with an open request (ids). */
export async function askedParts() {
  if (!canRequest()) return new Set();
  try { return new Set((await list()).rows.filter((r) => r.status === 'open' && r.ref.startsWith('building/')).map((r) => r.ref.slice(9))); } catch { return new Set(); }
}

/** End of a Library book read in full (Alice…): an upgrade, and what to read next. */
export async function libraryEnd(root, { key, title }) {
  if (!root || !canRequest()) return;
  root.innerHTML = '<div data-req-up></div><div data-req-next></div>';
  upgradeBox(root.querySelector('[data-req-up]'), { ref: `library/${key}`, label: title, title: `Upgrade ${title} (Library)` });
  const host = root.querySelector('[data-req-next]');
  const draw = async () => { let st; try { st = await list(); } catch { return; } await finishedBox(host, st, { key: `library/${key}`, name: title }); };
  live(host, draw);
  await draw();
}

/* ---------- the AI road: the milestone after the last one (app/views/road.js) ---------- */

/** Shown only once the last milestone is passed. A request is a chapter request with subject "road" and chapter "mile-<n>". */
export async function nextMile(host, next, asked) {
  if (!canRequest()) return;
  const draw = async () => {
    let st; try { st = await list(); } catch { return; }
    const a = openFor(st.rows, (r) => r.kind === 'chapter' && r.class === 'ai' && r.subject === 'road' && r.chapter === next.id);
    host.innerHTML = `<section class="req card" aria-label="Ask for the next milestone"><p class="req__k">${icon('lock', { size: 14 })} Only you see this · read and request</p>
      ${a ? `<p class="t-headline" role="heading" aria-level="2">The next milestone is asked for</p><p class="t-footnote t-2 mt-1">Requested ${fmt(a.created_at)}${a.note ? ` · “${esc(a.note)}”` : ''}. ${RUN} It appears on the road when it is ready.</p><div class="row mt-3"><button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(a.id)}">Cancel request</button></div>`
        : `<p class="t-headline" role="heading" aria-level="2">Ready for the next milestone?</p><p class="t-footnote t-2 mt-1">It is built when you ask for it.</p>
          <label class="req__label t-footnote" for="req-mile">Note for the writer (optional)</label><input id="req-mile" class="req__note" type="text" maxlength="300" placeholder="e.g. slower, more pictures" autocomplete="off">
          <div class="row mt-3"><button class="btn btn--unit btn--sm" type="button" data-req="ask">Ask for the next milestone</button></div>`}
      ${missingNote(st)}</section>`;
    wire(host.firstElementChild, {
      ask: async () => { await request({ cls: 'ai', stream: 'general', sub: 'road', ch: next.id, title: `The AI road · Milestone ${next.number}`, note: host.querySelector('#req-mile')?.value }); asked(); toast('Requested. The next run builds it.'); },
      cancel: async (b) => { await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
    });
  };
  live(host, draw);
  await draw();
}

/* ---------- subject page: chapters still to come ---------- */

/** Replace the quiet "Coming" lines with rows the admin can request from. Every `.coming-line[data-ids]` names its chapters. */
export async function subjectComing(el, { cls, stream, sub }) {
  if (!canRequest()) return;
  const lines = [...el.querySelectorAll('.coming-line[data-ids]')];
  if (!lines.length) return;
  const all = data.allChapters(sub);
  const draw = async () => {
    let st; try { st = await list(); } catch { return; }
    for (const line of lines) {
      const chs = line.dataset.ids.split(',').map((id) => all.find((c) => c.id === id)).filter(Boolean);
      line.classList.add('coming-line--req');
      line.innerHTML = `<span class="badge badge--soon">Coming</span> <span class="t-3">Request one and the next run writes it · only you see this</span>
        <ul class="req__list">${chs.map((c) => { const a = chapterRow(st.rows, cls, sub, c); return `<li class="req__item"><span class="req__t"><b>Ch ${esc(String(c.number))} · ${esc(c.title)}</b>${a ? `<span class="t-2">Requested ${fmt(a.created_at)}</span>` : ''}</span>
          <span class="req__acts">${a ? `<button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(a.id)}">Cancel</button>` : `<button class="btn btn--secondary btn--sm" type="button" data-req="ask" data-ch="${esc(c.id)}" aria-label="Request chapter ${esc(String(c.number))}">Request</button>`}</span></li>`; }).join('')}</ul>${missingNote(st)}`;
    }
  };
  for (const line of lines) wire(line, {
    ask: async (b) => { const c = all.find((x) => x.id === b.dataset.ch); await request({ cls, stream, sub, ch: c, title: `${sub.name} · Ch ${c.number} · ${c.title}` }); toast(`Requested Ch ${c.number}. ${RUN}`); },
    cancel: async (b) => { await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
  });
  live(el, draw);
  await draw();
}

/** A subject that is not started yet ("coming soon"): one button to ask for the book to begin. */
export async function subjectStart(host, { cls, stream, sub }) {
  if (!host || !canRequest() || !sub) return;
  const draw = async () => {
    let st; try { st = await list(); } catch { return; }
    const a = openFor(st.rows, (r) => r.kind === 'book' && r.class === cls.id && r.subject === sub.id && !r.ref);
    host.innerHTML = `<section class="req card mt-6" aria-label="Request this book">
      <p class="req__k">${icon('lock', { size: 14 })} Only you see this · read and request</p>
      ${a ? `<p class="t-footnote t-2">Requested ${fmt(a.created_at)}. The next run sets the book up and writes its first chapter.</p><div class="row mt-3"><button class="btn btn--plain btn--sm" type="button" data-req="cancel" data-id="${esc(a.id)}">Cancel request</button></div>`
        : `<p class="t-footnote t-2">Ask for this book and the next run (every 4 hours) sets it up and writes its first chapter.</p><div class="row mt-3"><button class="btn btn--unit btn--sm" type="button" data-req="ask">Request this book</button></div>`}
      ${missingNote(st)}</section>`;
    wire(host.firstElementChild, {
      ask: async () => { await request({ kind: 'book', cls, stream, sub, title: `Start ${sub.name}` }); toast('Requested. The next run starts it.'); },
      cancel: async (b) => { await setStatus(b.dataset.id, 'discarded'); toast('Request cancelled'); },
    });
  };
  live(host, draw);
  await draw();
}

/** A written book's own page: an upgrade for the whole book (a roadmap, a timeline, a missing chapter list…). */
export function bookUpgrade(host, { cls, stream, sub }) {
  return upgradeBox(host, { cls, stream, sub, label: 'this book', title: `Upgrade ${sub.name} (whole book)` });
}

/** Chapter requests whose chapter is now written are done, even if the run could not say so (the admin's phone marks them). */
export async function settle(rows, idx) {
  const out = [];
  for (const r of rows) {
    if (r.status !== 'open' || r.kind !== 'chapter') continue;
    const cls = idx.classes.find((c) => c.id === r.class);
    const sub = cls?.streams.flatMap((s) => s.subjects.map((x) => ({ x, s }))).find((o) => o.x.id === r.subject && (!r.stream || o.s.id === r.stream));
    const ch = sub && data.allChapters(sub.x).find((c) => c.id === r.chapter);
    if (ch && data.chapterReady(ch)) out.push(r);
  }
  for (const r of out) { try { await setStatus(r.id, 'done', r.result || 'Written'); } catch { /* the run marks it */ } }
  return out.length;
}
