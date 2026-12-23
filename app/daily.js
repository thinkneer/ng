// The daily read (one card on Home, #/topics; Niyaz, 23 Dec 2026). One article a day, going round the topics; no feed, no count,
// no streak. The free articles and their topics are data/daily-read.json, for every member; the texts stay in their Library
// books. The links the admin pasted (app/articles.js) join the same topics on the admin's screen only: they come from
// Supabase, never from a file here. Rules: status/daily-read.md.
import { data } from './data.js';
import { store } from './store.js';
import { toISO } from './ui.js';
import { canSee, list as pasted, hostOf } from './articles.js';

/** A free article → { id, href, title, en?, by, minutes, lang, topic }. */
const free = (p) => ({ ...p, id: `${p.work}/${p.n}`, href: `#/library/read/${p.work}/${p.n}` });
/** The admin's pasted link in the same shape. `ready` = there is something to read here. */
const link = (a) => ({ id: `link/${a.id}`, href: `#/articles/${a.id}${a.status === 'done' ? '' : '/read'}`, title: a.title || hostOf(a.url) || 'Article',
  by: a.author || a.site || hostOf(a.url), topic: a.topic || '', mine: true, ready: !!a.saved || a.status === 'done' });

const KEPT = 'daily.links'; // the admin's own list from last time, so Home never waits for the network
async function freshLinks() {
  const rows = (await pasted()).rows.map(link);
  store.set(KEPT, rows);
  return rows;
}

/** Everything this member may see, by topic: { topics, pieces }. Links without a topic have topic ''. */
export async function allReads() {
  const { topics, pieces } = await data.dailyRead();
  const mine = canSee() ? await freshLinks().catch(() => store.get(KEPT, [])) : [];
  return { topics, pieces: [...pieces.map(free), ...mine] };
}

/** Every article once, topics spread evenly: the k-th of a topic's m articles sits at (k + ½) / m of the round. */
export function round(topics, pieces) {
  return [...topics.map((t) => t.id), ''].flatMap((t, i) => pieces.filter((p) => p.topic === t).map((p, k, all) => ({ p, at: (k + 0.5) / all.length, i })))
    .sort((a, b) => a.at - b.at || a.i - b.i).map((x) => x.p);
}

/** Today's article: { piece, topic }. It is kept for the day, so a new article added at noon does not change it.
 *  Not every student reads Hindi (Niyaz, 23 Dec 2026), so the card offers English articles; the Hindi ones are on #/topics. */
export async function todaysRead(now = new Date()) {
  const { topics, pieces } = await data.dailyRead(), admin = canSee();
  if (admin) freshLinks().catch(() => {});
  const all = round(topics, [...pieces.filter((p) => p.lang === 'en').map(free), ...(admin ? store.get(KEPT, []).filter((p) => p.ready) : [])]);
  if (!all.length) return null;
  const day = toISO(now), kept = store.get('daily.read', null);
  let piece = kept?.day === day && all.find((p) => p.id === kept.id);
  if (!piece) {
    piece = all[Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5) % all.length];
    store.set('daily.read', { day, id: piece.id });
  }
  return { piece, topic: topics.find((t) => t.id === piece.topic) };
}
