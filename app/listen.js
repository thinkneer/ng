// Listen (admin request, 19 Dec 2026; pilot Alice's Adventures in Wonderland): a free public-domain recording
// (LibriVox) streamed straight from its source (archive.org). ng hosts no audio.
// data/library.json → work.audio = { source, reader, url, licence, tracks: [{ after: "<## heading>", src, minutes, title? }] }.
// title (optional) names a track that is more than its heading, e.g. one recording of a whole poem under Part I.
// A "Listen" chip goes under each chapter heading; one small player bar (play/pause, back 15 s, speed, close) floats
// above the reader's footer and remembers the chapter, the place and the speed on this phone.
import { icon, esc } from './ui.js';
import { store } from './store.js';

const RATES = [1, 1.25, 1.5, 0.75];
const fmt = (s) => { s = Math.max(0, Math.floor(s || 0)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
const norm = (x) => x.replace(/\s+/g, ' ').trim().toLowerCase();

export function addListen(root, audio, { key, title, rd }) {
  const tracks = (audio?.tracks || []).filter((t) => /^https:\/\//.test(t.src));
  if (!tracks.length) return;
  const heads = [...root.querySelectorAll(':scope > h2')];
  const K = `listen.${key}`;
  const saved = () => store.get(K, { track: -1, at: {}, rate: 1 });
  const save = (patch) => store.set(K, { ...saved(), ...patch });
  const el = new Audio(); el.preload = 'none';
  let cur = -1;

  // the player bar
  const bar = document.createElement('div');
  bar.className = 'ls-bar'; bar.hidden = true;
  bar.innerHTML = `<button class="ls-bar__btn ls-bar__play" type="button" data-play aria-label="Play">${icon('play')}</button>
    <div class="ls-bar__body"><span class="ls-bar__name truncate" data-name></span><span class="ls-bar__meta tnum" data-meta></span>
    <div class="ls-bar__track" data-seek><span data-fill></span></div></div>
    <button class="ls-bar__btn ls-bar__txt" type="button" data-back aria-label="Back 15 seconds">−15</button>
    <button class="ls-bar__btn ls-bar__txt" type="button" data-rate aria-label="Speed">1×</button>
    <button class="ls-bar__btn" type="button" data-close aria-label="Close the player">${icon('x')}</button>`;
  rd.appendChild(bar);
  const $ = (s) => bar.querySelector(s);
  const credit = `Read by ${audio.reader} · ${audio.source}`;

  const chips = [];
  tracks.forEach((t, i) => {
    const h = heads.find((x) => norm(x.textContent) === norm(t.after));
    if (!h) return;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'ft-listen'; b.dataset.i = i;
    b.innerHTML = `${icon('play')}<span>Listen${t.title ? ` · ${esc(t.title)}` : ''}</span><small>${t.minutes ? `${t.minutes} min · ` : ''}${esc(credit)}</small>`;
    b.addEventListener('click', () => (cur === i && !el.paused ? el.pause() : play(i)));
    h.insertAdjacentElement('afterend', b);
    chips[i] = b;
  });

  const paint = () => {
    const on = !el.paused;
    $('[data-play]').innerHTML = icon(on ? 'pause' : 'play'); $('[data-play]').setAttribute('aria-label', on ? 'Pause' : 'Play');
    chips.forEach((c, i) => { if (!c) return; const p = i === cur && on; c.classList.toggle('is-on', p); c.querySelector('span').textContent = (p ? 'Pause' : i === cur ? 'Resume' : 'Listen') + (tracks[i].title ? ` · ${tracks[i].title}` : ''); c.firstElementChild.outerHTML = icon(p ? 'pause' : 'play'); });
  };
  const tick = () => {
    $('[data-meta]').textContent = `${fmt(el.currentTime)} / ${fmt(el.duration || (tracks[cur]?.minutes || 0) * 60)}`;
    $('[data-fill]').style.width = el.duration ? `${(100 * el.currentTime) / el.duration}%` : '0';
  };
  let last = 0;
  el.addEventListener('timeupdate', () => { tick(); if (Math.abs(el.currentTime - last) > 15) { last = el.currentTime; save({ at: { ...saved().at, [cur]: el.currentTime } }); } });
  el.addEventListener('play', paint); el.addEventListener('pause', () => { paint(); save({ at: { ...saved().at, [cur]: el.currentTime } }); });
  el.addEventListener('ended', () => { save({ at: { ...saved().at, [cur]: 0 } }); if (cur + 1 < tracks.length) play(cur + 1); else paint(); });
  el.addEventListener('error', () => { if (!el.getAttribute('src')) return; el.pause(); $('[data-meta]').textContent = navigator.onLine ? 'Could not reach the recording. Try again later.' : 'Listening needs the internet.'; paint(); });

  function play(i) {
    if (i !== cur) {
      cur = i; el.src = tracks[i].src; last = 0;
      const at = saved().at[i] || 0;
      if (at > 3) el.addEventListener('loadedmetadata', () => { el.currentTime = at; }, { once: true });
      $('[data-name]').textContent = tracks[i].title || tracks[i].after;
      save({ track: i });
      if ('mediaSession' in navigator && window.MediaMetadata) {
        navigator.mediaSession.metadata = new MediaMetadata({ title: tracks[i].title || tracks[i].after, artist: audio.reader, album: title });
      }
    }
    el.playbackRate = saved().rate || 1; $('[data-rate]').textContent = `${el.playbackRate}×`;
    bar.hidden = false; rd.classList.add('has-player'); tick();
    el.play().catch(() => paint());
  }

  $('[data-play]').addEventListener('click', () => (el.paused ? play(cur < 0 ? 0 : cur) : el.pause()));
  $('[data-back]').addEventListener('click', () => { el.currentTime = Math.max(0, el.currentTime - 15); });
  $('[data-rate]').addEventListener('click', () => { const r = RATES[(RATES.indexOf(el.playbackRate) + 1) % RATES.length]; el.playbackRate = r; save({ rate: r }); $('[data-rate]').textContent = `${r}×`; });
  $('[data-close]').addEventListener('click', () => { el.pause(); bar.hidden = true; rd.classList.remove('has-player'); });
  $('[data-seek]').addEventListener('click', (e) => { if (!el.duration) return; const r = e.currentTarget.getBoundingClientRect(); el.currentTime = el.duration * Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)); });
  if ('mediaSession' in navigator) {
    try {
      navigator.mediaSession.setActionHandler('play', () => play(cur < 0 ? 0 : cur));
      navigator.mediaSession.setActionHandler('pause', () => el.pause());
      navigator.mediaSession.setActionHandler('seekbackward', () => { el.currentTime = Math.max(0, el.currentTime - 15); });
    } catch { /* not supported */ }
  }
  // Leaving the reader stops the sound
  const onHash = () => setTimeout(() => { if (!rd.isConnected) { el.pause(); el.removeAttribute('src'); window.removeEventListener('hashchange', onHash); } }, 0);
  window.addEventListener('hashchange', onHash);
}
