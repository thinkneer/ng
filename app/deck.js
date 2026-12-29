// The guide's picture cards (#/guide/cards-…; Niyaz, 29 Dec 2026): what they are made of. Pictures, words, songs and stories are
// the private pages 'deck-…' of app/guide.js, never in the repo. They are kept on the phone too, so the cards open at once and
// without the internet. A member's own photo and voice for a card stay on that phone (IndexedDB 'ng-cards') and go nowhere.
import { store } from './store.js';
import { deckRows, mayHelp } from './guide.js';
import { speak } from './speak.js';

const me = () => store.get('session', null)?.uid || 'local';
const cells = (l) => l.split('|').map((x) => x.trim());
/** "## a | b" heads and the lines under each: [{ head: [...], rows: [[...]] }] */
const parts = (t = '') => t.split(/^## /m).slice(1).map((p) => { const [h, ...r] = p.trim().split('\n'); return { head: cells(h), rows: r.filter((l) => l.includes('|')).map(cells) }; });

/** { sets: [{ id, hi, en, colour, cards }], card(id), songs, stories, tip(name) }; the words are { hi, en }. */
export function parseDeck(rows) {
  const text = (slug) => rows.find((r) => r.slug === slug)?.body || '';
  const art = Object.fromEntries(rows.filter((r) => /^deck-art/.test(r.slug)).flatMap((r) => r.body.split('\n')).map((l) => [l.slice(0, l.indexOf(' ')), l.slice(l.indexOf(' ') + 1)]));
  const sets = parts(text('deck-cards')).map(({ head: [id, hi, en, colour], rows: list }) => ({ id, hi, en, colour, cards: list.map(([cid, h, e, go]) => ({ id: cid, hi: h, en: e, go: (go || '').replace('>', ''), set: id, colour, art: art[cid] || '' })) }));
  const all = new Map(sets.flatMap((s) => s.cards).map((c) => [c.id, c]));
  return {
    sets, card: (id) => all.get(id),
    songs: parts(text('deck-songs')).map(({ head: [id, hi, en, pic, tempo, tip], rows: r }) => ({ id, hi, en, pic, tempo: +tempo || 110, tip, lines: r.map(([notes, h, e, p]) => ({ notes: notes.split('*').map((n) => n.trim().split(/\s+/).filter(Boolean)), hi: h.split('*'), en: e.split('*'), pic: p })) })),
    stories: parts(text('deck-stories')).map(({ head: [id, hi, en, pic, tip], rows: r }) => ({ id, hi, en, pic, tip, pages: r.map(([pics, h, e]) => ({ pics: pics.split('+'), hi: h, en: e })) })),
    tip: (name) => (text('deck-tips').split(/^## /m).slice(1).find((p) => p.split('\n')[0].trim() === name) || '').replace(/^.*\n/, '').trim(),
  };
}

let fresh = null;
/** The cards kept on this phone for this member at once (and asked for again behind), or from the database; null when there are none. */
export async function loadDeck() {
  const kept = store.get('guide.deck', null), mine = kept?.for === me() && kept.rows.length ? kept.rows : null;
  if (fresh?.for !== me()) fresh = { for: me(), rows: deckRows().then((rows) => { store.set('guide.deck', rows.length ? { for: me(), rows } : null); return rows; }).catch(() => { fresh = null; return mine || []; }) };
  const rows = mine || await fresh.rows;
  return rows.length ? parseDeck(rows) : null;
}
/** Asked again at the next visit (the front page does this, so a card changed in the night is there in the morning). */
export const staleDeck = () => { fresh = null; };

// ---- a photo and a voice of one's own, on this phone only
const DB = 'ng-cards';
const open = () => new Promise((ok, no) => { const r = indexedDB.open(DB, 1); r.onupgradeneeded = () => r.result.createObjectStore('mine'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
const run = async (mode, fn) => { const d = await open(); try { return await new Promise((ok, no) => { const t = d.transaction('mine', mode), q = fn(t.objectStore('mine')); t.oncomplete = () => ok(q?.result); t.onerror = t.onabort = () => no(t.error); }); } finally { d.close(); } };
const keyOf = (id) => `${me()}:${id}`;
let own = new Map(), urls = new Map();
const urlOf = (blob) => { if (!urls.has(blob)) urls.set(blob, URL.createObjectURL(blob)); return urls.get(blob); };
export async function loadOwn() {
  try { // until 30 Dec 2026 they were kept under 'local:' whoever was signed in: they go to the first who may keep the days
    const old = me() === 'local' ? [] : (await run('readonly', (s) => s.getAllKeys())).filter((k) => k.startsWith('local:'));
    if (old.length && await mayHelp()) for (const k of old) { const v = await run('readonly', (s) => s.get(k)); await run('readwrite', (s) => { s.put(v, k.replace('local:', `${me()}:`)); return s.delete(k); }); }
  } catch { /* next time */ }
  try { const [k, v] = [await run('readonly', (s) => s.getAllKeys()), await run('readonly', (s) => s.getAll())]; own = new Map(k.map((x, i) => [x, v[i]]).filter(([x]) => x.startsWith(`${me()}:`)).map(([x, y]) => [x.slice(me().length + 1), y])); } catch { own = new Map(); }
  return own;
}
export const ownOf = (id) => own.get(id) || {};
export async function saveOwn(id, patch) {
  const next = { ...ownOf(id), ...patch };
  for (const k of Object.keys(next)) if (next[k] == null || next[k] === false) delete next[k];
  const empty = !Object.keys(next).length;
  await run('readwrite', (s) => (empty ? s.delete(keyOf(id)) : s.put(next, keyOf(id))));
  if (empty) own.delete(id); else own.set(id, next);
}
/** The cards the member made: { hi, en, photo } under 'own-…'. */
export const madeCards = () => [...own].filter(([id, x]) => /^own-/.test(id) && (x.hi || x.en)).sort(([a], [b]) => a.localeCompare(b)).map(([id, x]) => ({ id, hi: x.hi || x.en, en: x.en || x.hi, set: 'own', colour: '#F08FA8', art: '', go: '' }));
/** The picture of a card: the own photo, else ours. */
export const picture = (c) => { const p = ownOf(c.id).photo; return p ? urlOf(p) : `data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">${c.art || '<circle cx="50" cy="50" r="30" fill="#DDE2EA"/>'}</svg>`)}`; };
/** A photo cut to a small square. */
export async function squarePhoto(file) {
  const img = await createImageBitmap(file), n = Math.min(img.width, img.height), c = document.createElement('canvas');
  c.width = c.height = 480; c.getContext('2d').drawImage(img, (img.width - n) / 2, (img.height - n) / 2, n, n, 0, 0, 480, 480);
  return new Promise((ok) => c.toBlob(ok, 'image/jpeg', 0.85));
}
/** Record a short word: → { stop, done: Promise<Blob> }; it stops by itself after four seconds. */
export async function record() {
  const mic = await navigator.mediaDevices.getUserMedia({ audio: true }), rec = new MediaRecorder(mic), bits = [];
  rec.ondataavailable = (e) => bits.push(e.data);
  const done = new Promise((ok) => { rec.onstop = () => { mic.getTracks().forEach((t) => t.stop()); ok(new Blob(bits, { type: rec.mimeType })); }; });
  rec.start();
  const stop = () => { if (rec.state !== 'inactive') rec.stop(); };
  setTimeout(stop, 4000);
  return { stop, done };
}

// ---- saying it: the own voice when there is one, else the phone's
export const lang = () => store.get('guide.lang', 'hi');
export const setLang = (l) => store.set('guide.lang', l);
let turn = 0, playing = null;
export function hush() { turn++; try { playing?.pause(); } catch { /* nothing */ } playing = null; window.speechSynthesis?.cancel(); }
/** Say words with the phone's voice; resolves when they are over (or should be, when the phone does not tell). */
export function sayText(text, l = lang()) {
  hush();
  const u = speak(text, l);
  return new Promise((ok) => { const t = setTimeout(ok, 900 + text.length * 130); if (u?.addEventListener) for (const e of ['end', 'error']) u.addEventListener(e, () => { clearTimeout(t); ok(); }); });
}
export function sayCard(c, l = lang()) {
  const v = ownOf(c.id)[l === 'hi' ? 'voiceHi' : 'voiceEn'];
  if (!v) return sayText(c[l], l);
  hush();
  return new Promise((ok) => { playing = new Audio(urlOf(v)); playing.onended = playing.onerror = playing.onpause = ok; playing.play().catch(() => sayText(c[l], l).then(ok)); });
}
/** Words and cards one after another; stops when something else is said. */
export async function sayAll(list, l = lang()) {
  const whole = list.every((x) => typeof x === 'string' || !ownOf(x.id)[l === 'hi' ? 'voiceHi' : 'voiceEn']);
  if (whole) return sayText(list.map((x) => (typeof x === 'string' ? x : x[l])).join(' '), l);
  hush();
  for (const x of list) { const now = turn + 1; await (typeof x === 'string' ? sayText(x, l) : sayCard(x, l)); if (turn !== now) return; }
}
/** No voice for Hindi on this phone? (null = it does not say) */
export const lacksHindi = () => { const v = window.speechSynthesis?.getVoices?.() || []; return v.length ? !v.some((x) => /^hi/i.test(x.lang)) : null; };

// ---- a small music box: notes "C4", "G4:.5" (beats)
let ctx = null;
const HZ = (n) => { const m = /^([A-G])(#?)(\d)$/.exec(n); return m ? 440 * 2 ** (({ C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[m[1]] + (m[2] ? 1 : 0) + (+m[3] + 1) * 12 - 69) / 12) : 0; };
export function music() {
  ctx ||= new (window.AudioContext || window.webkitAudioContext)(); ctx.resume?.();
  const out = ctx.createGain(); out.gain.value = 0.5; out.connect(ctx.destination);
  return {
    /** Play notes; → milliseconds they take. */
    play(notes, tempo) {
      let t = ctx.currentTime + 0.05; const t0 = t;
      for (const x of notes) {
        const [n, b = '1'] = x.split(':'), len = (+b || 1) * 60 / tempo, hz = HZ(n);
        if (hz) for (const [k, g, type] of [[1, 0.5, 'triangle'], [2, 0.12, 'sine'], [4, 0.04, 'sine']]) {
          const o = ctx.createOscillator(), a = ctx.createGain();
          o.type = type; o.frequency.value = hz * k; a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(g, t + 0.012); a.gain.exponentialRampToValueAtTime(0.0008, t + Math.max(0.5, len * 1.5));
          o.connect(a); a.connect(out); o.start(t); o.stop(t + Math.max(0.55, len * 1.6));
        }
        t += len;
      }
      return (t - t0) * 1000;
    },
    stop() { out.gain.setTargetAtTime(0, ctx.currentTime, 0.03); setTimeout(() => out.disconnect(), 300); },
  };
}
