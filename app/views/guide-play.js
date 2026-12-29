// #/guide/play: the day's activities as a small game for two, one at a time. First a picture to touch (app/toys.js) that says the
// word at each touch and falls asleep after a few turns; then the real thing, away from the phone: the steps, a quiet clock
// (the friend goes down behind a hill), why, easier and harder one tap away, and a tap for how it went
// (kept in the same day's note as on Today). It ends: a star for each game played, and the phone goes away.
import { html, raw, icon, esc, emptyState, toast, haptic, ensureCss } from '../ui.js';
import { errText } from '../db.js';
import { load, saveNote, planFor, mayHelp, guideName, howTo } from '../guide.js';
import { store } from '../store.js';
import { speak, canSpeak } from '../speak.js';
import { toy, sunset } from '../toys.js';
import { WENT, HUES, read, write, ymd, howNode } from './guide.js';

const isHindi = (t) => /[\u0900-\u097F]/.test(t);

export async function guidePlay() {
  const none = { title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text: '' }) };
  if (!(await mayHelp())) return none;
  const [st, { renderMarkdown }] = await Promise.all([load(), import('../markdown.js'), ensureCss('styles/play.css')]);
  const date = ymd(), plan = planFor(st, date);
  if (!plan.acts.length) return none;
  store.set('guide.back', undefined);
  const hows = howTo(plan.acts.map((a) => a.name)); // comes when it comes; the steps do not wait for it
  const hue = HUES[new Date(`${date}T12:00`).getDay()];
  return {
    title: guideName(), tab: 'home', back: '#/guide', fullscreen: true,
    html: html`<div class="gp" style="--h:${hue}"><header class="gp__top"><a class="gp__x" href="#/guide" aria-label="Close">${raw(icon('x', { size: 24 }))}</a><span class="gp__dots" aria-hidden="true">${raw(plan.acts.map(() => '<i></i>').join(''))}</span><span class="gp__x"></span></header><main class="gp__main" data-main></main></div>`,
    mount(el) {
      const box = el.querySelector('[data-main]'), dots = [...el.querySelectorAll('.gp__dots i')];
      const taps = [...plan.acts.map((a) => ({ label: a.name, options: WENT, one: true })), ...st.taps];
      const { on, val, words } = read(taps, st.days.find((d) => d.date === date)?.ask);
      const went = (a) => WENT.find((o) => on.has(`${a.name}|${o}`));
      let live = null, lang = store.get('guide.lang', 'hi');
      const next = () => { const i = plan.acts.findIndex((a) => !went(a)); if (i < 0) end(); else if (plan.acts[i].toy) touchIt(i); else real(i); };
      const page = (i, inner) => { live?.stop(); live = null; dots.forEach((d, n) => { d.className = went(plan.acts[n]) ? 'is-done' : n === i ? 'is-on' : ''; }); box.innerHTML = inner; box.scrollTop = 0; };
      const wordsOf = (a) => a.say.map((w) => ({ text: w, code: isHindi(w) ? 'hi' : 'en', parts: w.split(/\s*(?:\.{3}|…|\/)\s*/).filter(Boolean) }));
      const sayRow = (a) => `<div class="gp__say">${wordsOf(a).map((w) => `<button type="button" data-lang="${w.code}" lang="${w.code}" aria-pressed="${w.code === lang}">${esc(w.text)}</button>`).join('')}</div>`;
      const tell = (a, part) => { const w = wordsOf(a).find((x) => x.code === lang) || wordsOf(a)[0]; if (w) speak(w.parts[part % w.parts.length], w.code); };
      const hear = (a) => { for (const b of box.querySelectorAll('[data-lang]')) b.onclick = () => { lang = b.dataset.lang; store.set('guide.lang', lang); for (const x of box.querySelectorAll('[data-lang]')) x.setAttribute('aria-pressed', x === b); speak(b.textContent.replace(/\//g, ','), lang); }; };

      const touchIt = (i) => {
        const a = plan.acts[i];
        page(i, `<h1 class="gp__h">${esc(a.name)}</h1><canvas class="gp__toy" tabindex="0" role="button" aria-label="Touch the picture"></canvas><p class="gp__hint" data-hint>Touch it together${canSpeak() ? '. It says the word' : ', and say the word'}.</p>${sayRow(a)}<button class="gp__go" type="button" data-real>Now play it for real</button>`);
        hear(a);
        live = toy(box.querySelector('canvas'), a.toy, { hue, onTouch: (part) => { haptic('light'); tell(a, part); }, onAsleep: () => { box.querySelector('[data-hint]').textContent = 'It is asleep now. Your turn!'; } });
        box.querySelector('[data-real]').onclick = () => real(i);
      };
      const real = async (i) => {
        const a = plan.acts[i];
        page(i, `<h1 class="gp__h">${esc(a.name)}</h1>${a.aim ? `<p class="gp__hint">${esc(a.aim)}</p>` : ''}<div class="gp__how" data-how></div>${sayRow(a)}${a.open ? `<a class="gp__open" href="#/guide/cards-${esc(a.open)}" data-open>${icon('sparkle', { size: 20 })} Open the cards for it</a>` : ''}
          ${a.mins ? `<div class="gp__sun" data-sun><button type="button">${icon('sun', { size: 20 })} Start ${a.mins} min</button></div>` : ''}
          ${a.more.length ? `<div class="gp__more">${a.more.map((m, n) => `<button type="button" data-more="${n}" aria-expanded="false">${esc(m.name)}</button>`).join('')}</div><div class="gp__how" data-extra hidden></div>` : ''}<div class="gp__see" data-see></div><p class="gp__ask">How did it go?</p><div class="gp__went">${WENT.map((o) => `<button type="button" data-went="${esc(o)}">${esc(o)}</button>`).join('')}</div>`);
        hear(a);
        box.querySelector('[data-open]')?.addEventListener('click', () => store.set('guide.back', '#/guide/play')); // and back to this activity
        const sun = box.querySelector('[data-sun]');
        if (sun) sun.firstElementChild.onclick = () => {
          sun.innerHTML = `<canvas role="img" aria-label="A quiet clock of ${a.mins} minutes"></canvas><p class="gp__hint">When it goes down, you finish. Stop sooner if it is no longer fun.</p>`;
          live = sunset(sun.firstElementChild, { hue, ms: a.mins * 6e4, onEnd: () => { haptic('success'); sun.lastElementChild.textContent = 'It is down. Finish with a hug or a clap.'; } });
        };
        for (const b of box.querySelectorAll('[data-more]')) b.onclick = async () => {
          const out = box.querySelector('[data-extra]'), was = b.getAttribute('aria-expanded') === 'true';
          for (const x of box.querySelectorAll('[data-more]')) x.setAttribute('aria-expanded', x === b && !was);
          out.hidden = was; if (!was) out.replaceChildren(await renderMarkdown(a.more[+b.dataset.more].text, { eager: true }));
        };
        for (const b of box.querySelectorAll('[data-went]')) b.onclick = async () => {
          for (const x of box.querySelectorAll('[data-went]')) x.disabled = true;
          on.add(`${a.name}|${b.dataset.went}`);
          try { await saveNote(`day:${date}`, write(taps, on, words, val)); haptic('success'); next(); }
          catch (err) { on.delete(`${a.name}|${b.dataset.went}`); toast(errText(err)); for (const x of box.querySelectorAll('[data-went]')) x.disabled = false; }
        };
        const how = await renderMarkdown(a.steps, { eager: true });
        const steps = box.querySelector('[data-how]'), see = box.querySelector('[data-see]');
        steps?.replaceChildren(how);
        const drawn = (await hows)[a.name];
        if (drawn && see?.isConnected) see.replaceChildren(await howNode(drawn, renderMarkdown));
      };
      const end = () => {
        const n = plan.acts.filter((a) => went(a) && went(a) !== 'Not today').length;
        page(-1, `<canvas class="gp__toy" role="img" aria-label="The friend is asleep"></canvas><h1 class="gp__h">That is all for today</h1><p class="gp__hint">${n ? 'A star for each game you played together.' : 'A quiet day is fine too.'} See you tomorrow.</p><a class="gp__go" href="#/guide">Done</a>`);
        live = toy(box.querySelector('canvas'), 'night', { hue, stars: n });
      };
      next();
    },
  };
}
