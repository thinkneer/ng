// The private guide (#/guide: the admin, and the member or two the admin lets read its pages). The repo and the site are public, so this file holds no word of what the guide
// says: its pages, the admin's questions and the answers live only in Supabase (supabase/migrations/018_private_notes.sql,
// admin-only rows; 019_private_readers.sql, who else may read the pages; 020_private_helper.sql, who also keeps the days). Only what its door on Home shows (title, picture, line) is kept on the phone. The local test server uses invented rows on the device.
import { store } from './store.js';
import { db, enabled } from './db.js';
import { TOYS } from './toys.js';

export const canSee = () => (store.get('session', null) || {}).role === 'admin';

/** May this member read the pages? Asked once per visit; no, whenever it cannot be asked. */
let asked = null;
export async function mayRead() {
  if (canSee()) return true;
  if (!(await enabled())) return !!store.get('guide.reader', false);
  const id = store.get('session', null)?.uid || '';
  if (asked?.id !== id) asked = { id, ok: (async () => {
    const { data, error } = await (await db()).rpc('reads_private');
    if (error) throw error;
    return data === true;
  })().catch(() => { asked = null; return false; }) };
  return asked.ok;
}

/** May this member keep the days too (the admin's daily helper)? */
let helping = null;
export async function mayHelp() {
  if (canSee()) return true;
  if (!(await enabled())) return !!store.get('guide.helper', false);
  const id = store.get('session', null)?.uid || '';
  if (helping?.id !== id) helping = { id, ok: (async () => {
    const { data, error } = await (await db()).rpc('helps_private');
    if (error) { if (isMissing(error)) return false; throw error; } // before 020 is run nobody helps
    return data === true;
  })().catch(() => { helping = null; return false; }) };
  return helping.ok;
}

/** For the admin: { members: approved members with may: '' | 'read' | 'help' }, or { missing } before 020 is run. */
export async function readers() {
  if (!(await enabled())) { const on = store.get('guide.readers', {}); return { members: ['asha', 'ravi'].map((n) => ({ id: n, nickname: n, may: on[n] || '' })) }; }
  const c = await db();
  const [r, m] = await Promise.all([c.from('private_readers').select('user_id, helps'), c.from('members').select('id, nickname, role').order('nickname')]);
  if (r.error) { if (isMissing(r.error)) return { missing: true, members: [] }; throw r.error; }
  if (m.error) throw m.error;
  const on = new Map(r.data.map((x) => [x.user_id, x.helps ? 'help' : 'read']));
  return { members: m.data.filter((x) => x.role !== 'admin').map((x) => ({ ...x, may: on.get(x.id) || '' })) };
}
export async function setReader(id, may) {
  if (!(await enabled())) { store.set('guide.readers', { ...store.get('guide.readers', {}), [id]: may }); return; }
  const t = (await db()).from('private_readers');
  if (!may) { const { error } = await t.delete().eq('user_id', id); if (error) throw error; return; }
  const { data, error } = await t.update({ helps: may === 'help' }).eq('user_id', id).select('user_id');
  if (error) throw error;
  if (!data.length) { const r = await (await db()).from('private_readers').insert({ user_id: id, helps: may === 'help' }); if (r.error) throw r.error; }
}

const LOCAL = 'guide.local';
/** Ask or save, but never wait for ever: a request that gets no answer is given up, so the next one can go. */
const LOST = 'Failed to fetch'; // errText() says it in plain words
async function within(ms, query) {
  if (!navigator.onLine) throw new Error(LOST);
  const stop = new AbortController(), t = setTimeout(() => stop.abort(), ms);
  try { const r = await query.abortSignal(stop.signal); if (stop.signal.aborted && r.error) throw new Error(LOST); return r; } finally { clearTimeout(t); }
}
const isMissing = (e) => /PGRST20[245]|42P01|42703|could not find the table/i.test(`${e?.code || ''} ${e?.message || ''}`);

/** The pages in reading order and the admin's questions, newest first: { pages, asks, missing } (missing = 018 has not been run yet). */
export async function load() {
  let rows;
  await Promise.race([last.catch(() => {}), new Promise((ok) => setTimeout(ok, 8000))]); // taps still being saved belong in what is read, or the next tap would undo them
  if (!(await enabled())) rows = store.get(LOCAL, []).filter((r) => !isHow(r.slug) && !isDeck(r.slug));
  else {
    const { data, error } = await within(15000, (await db()).from('private_notes').select('id, kind, slug, section, sort, title, line, art, ask, about, body, status, created_at').or('slug.is.null,and(slug.not.like.how-*,slug.not.like.deck-*)'));
    if (error) { if (isMissing(error)) return { pages: [], asks: [], missing: true }; throw error; }
    rows = data || [];
  }
  seen.clear(); for (const r of rows) if (r.kind === 'ask' && isDaily(r)) seen.set(r.about, r.ask);
  const helper = !canSee() && await mayHelp();
  if (!canSee()) rows = rows.filter((r) => r.kind === 'page' || (helper && isDaily(r))); // the database sends them nothing else
  const all = rows.filter((r) => r.kind === 'page').sort((a, b) => a.sort - b.sort), said = rows.filter((r) => r.kind === 'ask');
  keepDoor(all);
  const words = (slug) => all.find((r) => r.slug === slug)?.body || '';
  const dated = (k) => said.filter((r) => isDaily(r) && r.about.startsWith(`${k}:`)).map((r) => ({ ...r, date: r.about.slice(k.length + 1) })).sort((a, b) => b.date.localeCompare(a.date));
  return {
    helper,
    pages: all.filter((r) => !FORMS.includes(r.slug) && !/^logo-/.test(r.slug)),
    logos: Object.fromEntries(all.filter((r) => /^logo-/.test(r.slug) && r.art).map((r) => [r.slug, r.art])), // a picture for a day, by its name
    starter: words('today'), // the plan before the first nightly run
    taps: dayRows(words('day')), check: rowsOf(words('week')),
    startTitle: all.find((r) => r.slug === 'start')?.title || 'Your notes',
    ...startRows(words('start')),
    sum: all.find((r) => r.slug === 'summary') || null,
    asks: said.filter((r) => !isDaily(r)).sort((a, b) => String(b.created_at).localeCompare(String(a.created_at))),
    start: said.find((r) => r.about === 'start') || null, days: dated('day'), weeks: dated('week'), plans: dated('plan'),
  };
}

// Pages that are not read but give the front page its words, so they stay out of the repo: 'today' (a plan), 'day' and 'week'
// (rows of taps, "Label: one | two"), 'start' (the first questions, "Label: question"), 'rules' (for the nightly run),
// 'tile' (the picture of the door on Home, and its line), 'summary' (the title and line of the page to print).
const FORMS = ['today', 'day', 'week', 'start', 'rules', 'tile', 'summary'];
/** The first questions, "Label: question". After "## Name | option | option …" the rows are a sheet of taps, each with a page of its own
 *  (sheet-<n>): "Label: examples | what to try after the first option | … after the third"; a line without a colon is its introduction. */
function startRows(text) {
  const questions = [], sheets = [];
  for (const line of text.split('\n')) {
    const h = line.match(/^## (.+)$/), m = line.match(/^([^:|]{1,40}):\s*(.+)$/), now = sheets.at(-1);
    if (h) { const [name, ...options] = h[1].split('|').map((x) => x.trim()); sheets.push({ name, options, intro: '', rows: [] }); continue; }
    if (!m) { if (now && line.trim()) now.intro += `${line.trim()} `; continue; }
    if (!now) { questions.push({ label: m[1].trim(), text: m[2].trim() }); continue; }
    const [examples, ...tries] = m[2].split('|').map((x) => x.trim());
    now.rows.push({ label: m[1].trim(), text: examples, tries });
  }
  return { questions, sheets };
}
const rowsOf = (t) => t.split('\n').map((l) => l.match(/^([^:]+):\s*(.+\|.+)$/)).filter(Boolean).map((m) => ({ label: m[1].trim(), options: m[2].split('|').map((o) => o.trim()).filter(Boolean) }));

/** The rows of a day. After a "## Name" line they belong to that group (a card of its own, one choice a row; "+ " in front allows several). A row is taps
 *  ("Label: one | two"), a clock time ("Label: time") or a few words ("Label: words"). In front of the label, "* " also shows it in
 *  the last seven days as words, "o " as a dot (first option full, last one empty). */
export function dayRows(text) {
  const rows = [];
  let group = '';
  for (const line of text.split('\n')) {
    const h = line.match(/^## (.+)$/), m = line.match(/^([*o+]{1,2} )?([^:]+):\s*(.+)$/), mark = m?.[1] || '';
    if (h) { group = h[1].trim(); continue; }
    if (!m) continue;
    const row = { label: m[2].trim(), group, one: !!group && !mark.includes('+'), week: mark.replace('+', '').trim(), kind: 'taps', options: [] };
    if (/^(time|words)$/.test(m[3].trim())) row.kind = m[3].trim();
    else if (m[3].includes('|')) row.options = m[3].split('|').map((o) => o.trim()).filter(Boolean);
    else continue;
    rows.push(row);
  }
  return rows;
}

// The guide's own title is the 'section' of its front page, and the picture of its door is the 'art' of the page 'tile', so they too stay out of the repo.
const NAME = 'guide.name', TILE = 'guide.tile';
function keepDoor(rows) {
  const n = rows.find((r) => r.slug === 'home')?.section, t = rows.find((r) => r.slug === 'tile');
  if (n) store.set(NAME, n);
  if (n) store.set(TILE, t?.art ? { art: t.art, line: t.line || '' } : null);
}
export const guideName = () => store.get(NAME, '') || 'Private guide';
export const guideTile = () => store.get(TILE, null);
/** The door as it is now (Home shows the kept one first). */
export async function freshDoor() {
  if (!(await enabled())) return keepDoor(store.get(LOCAL, []));
  const { data } = await (await db()).from('private_notes').select('slug, section, line, art').in('slug', ['home', 'tile']);
  return keepDoor(data || []);
}

// How to do an activity: a page 'how-<its name>' with a drawing (art) and a video (body, Markdown). Asked for only when a plan is opened.
const isHow = (slug) => /^how-/.test(slug || '');
// The picture cards (app/deck.js): the pages 'deck-…', for those who keep the days.
const isDeck = (slug) => /^deck-/.test(slug || '');
export async function deckRows() {
  if (!(await mayHelp())) return [];
  if (!(await enabled())) return store.get(LOCAL, []).filter((r) => isDeck(r.slug));
  const { data, error } = await within(15000, (await db()).from('private_notes').select('slug, body').like('slug', 'deck-%'));
  if (error) throw error;
  return data || [];
}

const slugOf = (kind, name) => `${kind}-${name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}`.slice(0, 60);
const howSlug = (name) => slugOf('how', name);
/** A group with one clock time is something that happens now and then (two times are a start and an end): noted when it does, and listed one by one. */
export const isMoment = (rows) => rows.filter((t) => t.kind === 'time').length === 1;
export const logoFor = (st, name) => st.logos[slugOf('logo', name)] || '';
/** { activity name: { art, body } } for those that have one; none when it cannot be asked (the words are enough to play). */
export async function howTo(names) {
  const slugs = names.map(howSlug);
  let rows;
  if (!(await enabled())) rows = store.get(LOCAL, []).filter((r) => slugs.includes(r.slug));
  else { try { rows = (await (await db()).from('private_notes').select('slug, art, body').in('slug', slugs)).data || []; } catch { rows = []; } }
  return Object.fromEntries(names.map((n, i) => [n, rows.find((r) => r.slug === slugs[i])]).filter(([, r]) => r));
}

// What the days are made of (020): one row (kind 'ask') for each 'about', so plain readers never get it: 'start' (the first
// answers), 'day:<date>', 'week:<date>', and 'plan:<date>', which only the nightly run writes. Saving again changes the row.
const isDaily = (r) => /^(start|(day|week|plan):\d{4}-\d\d-\d\d)$/.test(r.about || '');
// Two phones may keep the same day, or a page may have stayed open for hours: only what was changed here goes into what is kept now, so nobody's notes are undone.
const seen = new Map(); // about → the words the open page started from, or saved last
const pieces = (about, text) => {
  const out = new Map(), start = about === 'start';
  for (const p of (text || '').split(start ? /\n*^(?=## )/m : '\n')) {
    if (!p.trim() || p === 'Nothing noted.') continue;
    const k = start ? p.match(/^## .+/)?.[0] || '' : p.match(/^([^:]{1,60}): /)?.[1] || p;
    out.set(out.has(k) ? p : k, p);
  }
  return out;
};
export function merge(about, base, mine, now) {
  if (!now || now === base) return mine;
  const [b, m, n] = [base, mine, now].map((t) => pieces(about, t));
  for (const k of new Set([...b.keys(), ...m.keys()])) if (m.get(k) !== b.get(k)) { if (m.has(k)) n.set(k, m.get(k)); else n.delete(k); }
  return [...n].sort(([x], [y]) => (x !== '') - (y !== '')).map(([, p]) => p).join(about === 'start' ? '\n\n' : '\n') || 'Nothing noted.';
}
let last = Promise.resolve(); // one save after another, so two quick taps never cross
export const saveNote = (about, text) => (last = last.catch(() => {}).then(async () => {
  text = text.trim().slice(0, 20000);
  if (!(await enabled())) {
    const rows = store.get(LOCAL, []), old = rows.find((r) => r.about === about), mine = text;
    text = merge(about, seen.get(about), mine, old?.ask); seen.set(about, mine);
    if (old) store.set(LOCAL, rows.map((r) => (r === old ? { ...r, ask: text, status: 'open' } : r)));
    else store.set(LOCAL, [...rows, { id: crypto.randomUUID(), kind: 'ask', about, ask: text, body: '', status: 'open', created_at: new Date().toISOString() }]);
    return;
  }
  const c = await db(), now = await within(15000, c.from('private_notes').select('ask').eq('kind', 'ask').eq('about', about).limit(1));
  if (now.error) throw now.error;
  const { error } = await within(15000, c.rpc('private_note_save', { p_about: about, p_text: merge(about, seen.get(about), text, now.data[0]?.ask).slice(0, 20000) }));
  if (error) throw isMissing(error) ? new Error('One database step first: run the newest private guide file in the Supabase SQL editor.') : error;
  seen.set(about, text);
}));

// Lines of its own in an activity: "play: <toy>" (a picture to touch), "open: <cards page>" (cards-<that>, one tap away), "time: 4" (minutes), "for: …" (what it helps).
// Its words are "**Say:** one · two"; every other line that starts "**Name:**" is an extra, one tap away while playing.
const toyOf = (body) => ({
  toy: TOYS.find((t) => t === body.match(/^play:\s*(\w+)\s*$/m)?.[1]) || '',
  mins: +(body.match(/^time:\s*(\d+)\s*$/m)?.[1] || 0),
  open: body.match(/^open:\s*([a-z][a-z0-9-]*)\s*$/m)?.[1] || '',
  aim: (body.match(/^for:\s*(.+)$/m)?.[1] || '').trim(),
  body: body.replace(/^(play|open|time|for):.*$\n?/gm, '').trim(),
  steps: body.replace(/^((play|open|time|for):|\*\*[^*]+:\*\*).*$\n?/gm, '').trim(),
  more: [...body.matchAll(/^\*\*([^*]+):\*\*\s*(.+)$/gm)].filter((m) => m[1] !== 'Say').map((m) => ({ name: m[1], text: m[2] })),
  say: (body.match(/^\*\*Say:\*\*\s*(.+)$/m)?.[1] || '').split('·').map((w) => w.trim()).filter(Boolean),
});

/** The plan for a date: the newest one written for that day or before, or the starter. { date, title, intro, acts: [{ name, body, toy, say, mins, aim, steps, more }], notes: { group: words } }.
 *  A first line "# Name" is the day's name.
 *  After the activities, "## Name" and its words belong to the group of that name; a plan that leaves one out keeps the starter's. */
export function planFor(st, date) {
  const row = st.plans.find((d) => d.date <= date), [main, ...own] = (row?.body || st.starter).split(/^## /m), [top, ...acts] = main.split(/^### /m);
  const title = top.match(/^# (.+)$/m)?.[1].trim() || '', intro = top.replace(/^# .+$/m, '');
  const cut = (a) => { const i = `${a}\n`.indexOf('\n'); return [a.slice(0, i).trim(), a.slice(i).trim()]; };
  const notes = Object.fromEntries([...st.starter.split(/^## /m).slice(1), ...own].map(cut));
  return { notes, title, date: row?.date || '', intro: intro.trim(), acts: acts.map(cut).map(([name, body]) => ({ name: name.replace(/[:|]/g, '').trim(), ...toyOf(body) })).filter((a) => a.name) };
}

export async function ask(text, about = '') {
  const row = { kind: 'ask', ask: text.trim().slice(0, 2000), about };
  if (!(await enabled())) { store.set(LOCAL, [...store.get(LOCAL, []), { id: crypto.randomUUID(), status: 'open', body: '', ...row, created_at: new Date().toISOString() }]); return; }
  const { error } = await (await db()).from('private_notes').insert(row);
  if (error) throw error;
}

export async function remove(id) {
  if (!(await enabled())) { store.set(LOCAL, store.get(LOCAL, []).filter((r) => r.id !== id)); return; }
  const { error } = await (await db()).from('private_notes').delete().eq('id', id).eq('kind', 'ask');
  if (error) throw error;
}
