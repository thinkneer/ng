// Pronunciation (admin decision, 18 Dec 2026): a speaker button reads an English word aloud.
// A real recording (an audio file in the repo, credited in the chapter's status file) plays when the block gives one;
// otherwise the phone's own speech voice says it (Web Speech API: free, works offline on most phones).
let voice = null;
const pick = () => {
  const vs = window.speechSynthesis?.getVoices?.() || [];
  voice = vs.find((v) => /^en[-_]GB/i.test(v.lang)) || vs.find((v) => /^en[-_]IN/i.test(v.lang)) || vs.find((v) => /^en/i.test(v.lang)) || null;
};
if (typeof window !== 'undefined' && window.speechSynthesis) { pick(); window.speechSynthesis.addEventListener?.('voiceschanged', pick); }

export const canSpeak = () => typeof window !== 'undefined' && !!window.speechSynthesis;

/** Say a word or phrase with the phone's voice: English, or another language by its code ('hi'). */
export function speak(text, lang = 'en') {
  if (!canSpeak()) return false;
  const u = new SpeechSynthesisUtterance(String(text));
  if (!voice) pick();
  const own = lang === 'en' ? voice : window.speechSynthesis.getVoices().find((v) => v.lang.toLowerCase().startsWith(lang));
  if (own) u.voice = own;
  u.lang = own?.lang || (lang === 'en' ? 'en-GB' : `${lang}-IN`);
  u.rate = 0.85;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
  return true;
}

let current = null;
/** Play a recording; fall back to the voice if it cannot play (offline, unsupported format). */
export function play(src, text) {
  try { current?.pause(); } catch { /* nothing */ }
  const a = new Audio(src);
  current = a;
  a.play().catch(() => speak(text));
}

/** One delegated listener: any [data-say] button anywhere says its word. */
let wired = false;
export function wireSay() {
  if (wired || typeof document === 'undefined') return;
  wired = true;
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-say]'); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    if (b.dataset.audio) play(b.dataset.audio, b.dataset.say); else speak(b.dataset.say);
    b.classList.add('is-saying'); setTimeout(() => b.classList.remove('is-saying'), 900);
  }, true);
}
