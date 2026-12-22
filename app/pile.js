// The daily pile (admin decision, 22 Dec 2026; status/site-trim.md, block 7): one short pile a day instead of "lines due" and
// "cards for today". At most 20 a day: what the schedule brings back today, oldest first (Must-know lines, memory tricks and
// picture cards together), then a few new lines from chapters whose Cards step is finished. Anything over 20 waits for
// tomorrow and is never counted at the reader. Same Leitner store and ids as before (app/recall.js), so schedules carry over.
import { store } from './store.js';
import { data } from './data.js';
import { cardsFrom, memoryCards } from './recall.js';
import { cardUid } from './cards.js';
import { chapterSteps, state } from './steps.js';

export const PILE = 20; // a day
export const FRESH = 5; // new lines a day, inside the 20
const FULL_DAYS = 30; // look again for new lines in a chapter whose lines were all met this long ago
const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;

/** What was answered from the pile today: { n, fresh }. */
function answered(day) { const p = store.progress().pile; return p?.date === day ? p : { date: day, n: 0, fresh: 0 }; }
/** Count one answer of the pile. `fresh` = the line was met for the first time. */
export function count(fresh, now = new Date()) {
  const p = answered(iso(now));
  store.saveProgress((x) => ({ ...x, pile: { date: p.date, n: p.n + 1, fresh: p.fresh + (fresh ? 1 : 0) } }));
}

/** Every recall line of a chapter: its Must-know lines, then its memory tricks. */
async function linesOf({ sub, ch, unit }) {
  const meta = { subject: sub.id, chapter: ch.id, chapterTitle: ch.title, colour: unit.colour };
  return [...(ch.items?.mustknow ? cardsFrom(await data.mustknow(sub, ch.id), meta) : []), ...(ch.mnemonics ? memoryCards(await data.memory(), meta) : [])];
}

/** The day a chapter's lines may join: the day after its Cards step (or Read, when it has no cards). '' = long ago, null = not yet. */
function joined(sub, ch, p) {
  const st = state(sub, ch, p), t = p.tracker?.[`${sub.id}/${ch.id}`] || {};
  if (!(chapterSteps(sub, ch).includes('cards') ? st.cards : st.read)) return null;
  const on = t.cards || t.done;
  return typeof on === 'string' ? on : t.updated ? iso(new Date(t.updated)) : '';
}

/** Today's pile for these subjects: { items, n, minutes, begun }. An item is a line card (app/recall.js) or, for a picture card,
 *  { id, key, deck: true, sub, ch, unit }, drawn by the page that shows it. `begun` = something was answered today. */
export async function pile(subjects, now = new Date()) {
  const day = iso(now), p = store.progress(), seen = p.recall || {}, did = answered(day);
  const room = Math.max(0, PILE - did.n), items = [];
  const where = new Map(); // "<subject>/<chapter>" → { sub, ch, unit }
  for (const sub of subjects) for (const ch of data.allChapters(sub)) where.set(`${sub.id}/${ch.id}`, { sub, ch, unit: ch.unitObj });
  const cache = new Map();
  const once = (key, load) => { if (!cache.has(key)) cache.set(key, load().catch(() => [])); return cache.get(key); };

  // 1. due today, oldest first. A line that was reworded or a card that is gone is passed over, so nothing can get stuck.
  const due = Object.entries(seen).filter(([, x]) => x.due <= day).sort((a, b) => a[1].due.localeCompare(b[1].due));
  for (const [id, x] of due) {
    if (items.length >= room) break;
    const at = where.get(x.key); if (!at) continue;
    if (x.deck) {
      const ids = at.ch.items?.cards ? await once(`cards:${x.key}`, async () => (await data.cards(at.sub, at.ch.id)).map((c) => cardUid(at.sub.id, at.ch.id, c.id))) : [];
      if (ids.includes(id)) items.push({ id, key: x.key, deck: true, ...at });
    } else {
      const c = (await once(`lines:${x.key}`, () => linesOf(at))).find((l) => l.id === id);
      if (c) items.push(c);
    }
  }

  // 2. a few new lines, from the chapter finished last
  let fresh = Math.min(FRESH - did.fresh, room - items.length);
  if (fresh > 0) {
    const fullKey = `pile.full.${store.nickname}`, full = store.get(fullKey, {}) || {}, old = iso(new Date(now.getTime() - FULL_DAYS * 864e5));
    const ready = [];
    for (const [key, at] of where) { const on = joined(at.sub, at.ch, p); if (on != null && on < day && !(full[key] > old)) ready.push({ key, at, on }); }
    ready.sort((a, b) => b.on.localeCompare(a.on));
    for (const { key, at } of ready) {
      if (fresh <= 0) break;
      const lines = await once(`lines:${key}`, () => linesOf(at));
      const novel = lines.filter((l) => !seen[l.id]);
      if (lines.length && !novel.length) { full[key] = day; store.set(fullKey, full); }
      for (const l of novel.slice(0, fresh)) { items.push(l); fresh--; }
    }
  }
  return { items, n: items.length, minutes: Math.max(1, Math.ceil(items.length * 20 / 60)), begun: did.n > 0 };
}
