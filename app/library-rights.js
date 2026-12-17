// Copyright rule of the Library (CLAUDE.md §4f–4g), shared by the app (app/views/library.js) and scripts/build-index.mjs.
// India: 60 years after the author's (and translator's) death; US: 95 years after publication. A work frees itself on 1 January.

/** Is this work free to show in full? `authorById` maps author ids to { died }. */
export function rights(w, authorById, year = new Date().getFullYear()) {
  const a = w.by ? authorById.get(w.by) : null;
  if (w.rights === 'own') return { free: true }; // our own retelling (collector's pieces, 18 Dec 2026)
  if (w.rights === 'unknown') return { free: false, why: 'Its source and date are not clear, so we treat it as in copyright.' };
  if (w.rights === 'translation') return { free: false, why: 'The original may be old, but the English version used in class is a modern translation, which is in copyright.' };
  const died = a ? a.died : w.died;
  if (died === null || (died === undefined && w.by_name && !w.year)) return { free: false, why: 'The writer is living or recent, so the work is in copyright.' };
  const india = Math.max(died != null ? died + 61 : 0, w.t_died ? w.t_died + 61 : 0);
  const pub = w.t_year || w.year;
  const us = pub ? pub + 96 : (died != null && died < 1930 ? 0 : Infinity);
  const from = Math.max(india, us);
  if (from <= year) return { free: true };
  if (from === Infinity) return { free: false, why: 'In copyright.' };
  const parts = [];
  if (india > year) parts.push(`in India until the end of ${india - 1}`);
  if (us > year) parts.push(us === Infinity ? 'in the US' : `in the US (where this site is served) until the end of ${us - 1}`);
  return { free: false, from, why: `In copyright ${parts.join(' and ')}.${from !== Infinity ? ` It can be read in full here from 1 January ${from}.` : ''}` };
}

/** Famous lines (admin decision, 9 Dec 2026): how much of a work may be quoted.
 *  Protected works: at most 3 lines a work, each at most 2 verse lines and 16 words. Free works: at most 8, each at most 4 verse lines and 60 words. */
export const QUOTE_LIMITS = { protected: { count: 3, lines: 2, words: 16 }, free: { count: 8, lines: 4, words: 60 } };
export const quoteWords = (t) => (t.replace(/[।,;:!?.—–"'“”‘’()-]/g, ' ').match(/\S+/g) || []).length;
