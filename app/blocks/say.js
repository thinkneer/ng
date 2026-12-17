// ng-say: words to hear. Each row: a speaker button, the word, its IPA and a note. A row with an audio file plays a
// real recording (credited in the status file); the others use the phone's own English voice (app/speak.js).
import { md, esc, icon } from './kit.js';
import { canSpeak, wireSay } from '../speak.js';

export async function render(body, spec) {
  wireSay();
  const voice = canSpeak();
  const rows = await Promise.all(spec.words.map(async (w) => {
    const can = w.audio || voice;
    const note = w.note ? await md(w.note) : '';
    return `<li class="ngs__row">
      ${can ? `<button class="ngs__btn" type="button" data-say="${esc(w.text)}"${w.audio ? ` data-audio="${esc(w.audio)}"` : ''} aria-label="Hear ${esc(w.text)}">${icon('speaker')}</button>` : ''}
      <div class="ngs__main"><span class="ngs__word">${esc(w.text)}</span>${w.ipa ? ` <span class="ngs__ipa">${esc(w.ipa)}</span>` : ''}${w.audio ? ' <span class="ngs__real" title="A real recording">rec</span>' : ''}
      ${note ? `<div class="ngs__note">${note.replace(/^<p>|<\/p>\s*$/g, '')}</div>` : ''}</div>
    </li>`;
  }));
  const tail = spec.note ? await md(spec.note) : '';
  body.innerHTML = `<ul class="ngs">${rows.join('')}</ul>
    <p class="t-footnote t-3 ngs__foot">${spec.words.some((w) => w.audio) ? '<b>rec</b> = a real recording; the rest use your phone\'s English voice.' : 'Read aloud by your phone\'s English voice.'}${voice ? '' : ' This phone has no speech voice, so only recordings play.'}</p>${tail}`;
}
