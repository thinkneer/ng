// #/guide/cards-<page>: the picture cards, big and full screen (what is on them: app/deck.js, from the private pages).
//   talk      a board: a touch says the word; always the same place, so the hand learns the way
//   say       see a card, hear it, a quiet turn, hear it again · find: hear a word, touch its card (nothing is ever wrong)
//   do        listen and do: one thing, two, from memory, a change on the way, and "you are the boss"
//   day       the day in order: what is now, big, and what comes after it; touched when it is done
//   then      first this, then that; and a card for when it changes
//   songs     a music box that stops before the last word and waits · stories  a few pages, read aloud · calm  slow breaths
//   mine      for the grown-up: own photos, own voice, own cards, how many show
// Every page but the board has an end. No points, no praise machine, nothing moves unless touched or timed.
import { html, raw, icon, esc, emptyState, toast, haptic, ensureCss, openSheet, largeTitle } from '../ui.js';
import { store } from '../store.js';
import { guideName } from '../guide.js';
import { loadDeck, loadOwn, ownOf, saveOwn, madeCards, picture, squarePhoto, record, lang, setLang, hush, sayText, sayCard, sayAll, lacksHindi, music } from '../deck.js';
import { sunset } from '../toys.js';

const T = (hi, en) => ({ hi, en });
const FIRST = T('पहले', 'First'), THEN = T('फिर', 'then'), WHERE = T('कहाँ है?', 'Where is it?'), CHANGE = T('बदल गया! अब', 'It changed! Now');
export const PAGES = [['talk', 'Talk', 'want'], ['day', 'My day', 'home'], ['say', 'See and say', 'ball'], ['do', 'Listen and do', 'jump'], ['then', 'First, then', 'shoes'], ['songs', 'Songs', 'song'], ['stories', 'Stories', 'book'], ['calm', 'Calm', 'breathe']];
const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
const mix = (a) => { const x = [...a]; for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; } return x; };
const words = (c) => { const l = lang(); return `<b lang="${l}">${esc(c[l])}</b><small lang="${l === 'hi' ? 'en' : 'hi'}">${esc(c[l === 'hi' ? 'en' : 'hi'])}</small>`; };
const tile = (c, attrs = '', cls = '') => `<button type="button" class="pk__card ${cls}" style="--c:${esc(c.colour)}" data-id="${esc(c.id)}" ${attrs}><img alt="" src="${picture(c)}"><span class="pk__w">${words(c)}</span></button>`;

/** The front page's door to the cards: Talk wide, the others below. '' when there are none yet. */
export function cardDoors(deck) {
  if (!deck) return '';
  const one = ([id, name, pic], i) => { const c = deck.card(pic); return `<a class="pk-door ${i > 1 ? '' : i ? 'pk-door--wide pk-door--day' : 'pk-door--wide'}" href="#/guide/cards-${id}">${c ? `<img alt="" src="${picture(c)}">` : ''}<b>${name}</b>${['<small>Touch a picture, and it says the word</small>', '<small>What comes now, and what comes next</small>'][i] || ''}</a>`; };
  return `<div class="pk-doors">${PAGES.map(one).join('')}</div><a class="pk-mine" href="#/guide/cards-mine">Use your own photos and voices</a>`;
}

export async function guideCards(sub) {
  const none = { title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text: '' }) };
  const [deck] = await Promise.all([loadDeck(), loadOwn(), ensureCss('styles/deck.css')]);
  if (!deck) return none;
  const [page, ...rest] = sub.split('-'), arg = rest.join('-');
  if (page === 'mine') return minePage(deck);
  const def = PAGES.find(([id]) => id === page);
  if (!def) return none;
  const shown = (s) => s.cards.filter((c) => !ownOf(c.id).hide);
  const made = madeCards(), sets = [...deck.sets.filter((s) => s.id !== 'extra'), ...(made.length ? [{ id: 'own', hi: 'मेरे', en: 'My own', colour: '#F08FA8', cards: made }] : [])];
  return {
    title: guideName(), tab: 'home', back: '#/guide', fullscreen: true,
    html: html`<div class="pk pk--${raw(page)}"><header class="pk__top"><button class="pk__x" type="button" data-x aria-label="Close">${raw(icon('x', { size: 24 }))}</button><h1>${def[1]}</h1><button class="pk__lang" type="button" aria-label="Hindi or English"></button><button class="pk__x" type="button" data-tip aria-label="For the grown-up">${raw(icon('info', { size: 24 }))}</button><div class="pk__out" role="group" aria-label="Close the cards?" hidden><b>Close?</b><button class="pk__soft" type="button" data-stay>Stay</button><button class="pk__go" type="button" data-leave>Yes, close</button></div></header><main class="pk__main" data-main></main></div>`,
    mount(el) {
      const box = el.querySelector('[data-main]'), L = el.querySelector('.pk__lang');
      let again = () => {}, live = null, alive = true, step = 0, since = 0; // step: whatever was under way before the last page() is over
      const page_ = (inner, cls = '') => { step++; since = performance.now(); live?.stop?.(); live = null; hush(); box.className = `pk__main ${cls}`; box.innerHTML = inner; box.scrollTop = 0; return step; };
      const on = (n) => alive && n === step && el.isConnected;
      const early = (ms) => performance.now() - since < ms; // a second quick tap was meant for the page before
      // in the day and in first-then a second quick tap would skip a card, take it back or choose one nobody meant
      if (page === 'day' || page === 'then') box.addEventListener('click', (e) => { if (early(500)) e.stopPropagation(); }, true);
      const showLang = () => { L.innerHTML = `<b aria-hidden="true">${lang() === 'hi' ? 'हि' : 'En'}</b>`; };
      showLang();
      L.onclick = () => { setLang(lang() === 'hi' ? 'en' : 'hi'); showLang(); haptic('light'); again(); };
      // two taps, at the two ends of the top bar: plain to a grown-up the first time, and a busy finger on the cross alone does not leave
      const out = el.querySelector('.pk__out'); let stay = 0;
      const ask = (open) => { clearTimeout(stay); out.hidden = !open; if (open) stay = setTimeout(() => ask(false), 8000); };
      el.querySelector('[data-x]').onclick = () => ask(true);
      el.querySelector('[data-stay]').onclick = () => ask(false);
      el.querySelector('[data-leave]').onclick = () => { clearTimeout(stay); const to = store.get('guide.back', '') || '#/guide'; store.set('guide.back', undefined); location.hash = to; };
      let tipOpen = false;
      el.querySelector('[data-tip]').onclick = async () => {
        if (tipOpen) return;
        tipOpen = true; setTimeout(() => { tipOpen = false; }, 1000); // by then the sheet covers the button
        const { renderMarkdown } = await import('../markdown.js'), d = document.createElement('div');
        d.append(await renderMarkdown(deck.tip(page) || 'Sit beside each other and touch it together.', { eager: true }));
        if (lang() === 'hi' && lacksHindi()) d.insertAdjacentHTML('beforeend', '<p><b>This phone has no Hindi voice.</b> Add one in the phone’s text-to-speech settings, or record your own voice for the cards.</p>');
        openSheet({ title: def[1], content: d });
      };
      const pick = (c, b) => { haptic('light'); b?.classList.remove('is-said'); void b?.offsetWidth; b?.classList.add('is-said'); return sayCard(c); };
      const chooser = (list, go) => { page_(`<div class="pk__sets">${list.map((s, i) => `<button type="button" class="pk__set" style="--c:${esc(s.colour || '#8A6BD1')}" data-n="${i}">${s.card ? `<img alt="" src="${picture(s.card)}">` : ''}<span class="pk__w">${words(s)}</span></button>`).join('')}</div>`); for (const b of box.querySelectorAll('[data-n]')) b.onclick = () => go(list[+b.dataset.n]); };
      const face = (s) => ({ ...s, card: s.cards[0] });
      const theEnd = (hi, en, more) => {
        page_(`<div class="pk__end"><img alt="" src="${picture(deck.card('finished') || { art: '' })}"><h2>${esc(en)}</h2><p lang="hi">${esc(hi)}</p><button class="pk__go" type="button" data-again>${lang() === 'hi' ? 'एक बार और' : 'Once more'}</button></div>`, 'is-mid');
        box.querySelector('[data-again]').onclick = () => { if (!early(1500)) more(); }; sayText(lang() === 'hi' ? 'बस। हो गया।' : 'All finished.');
      };

      const talk = () => {
        const n = store.get('guide.show', 12), said = []; let taps = 0;
        let set = sets.find((s) => s.id === arg) || sets[0];
        const line = () => { const s = box.querySelector('[data-line]'); if (s) s.innerHTML = said.length ? `<button type="button" class="pk__said" data-all aria-label="Say it all">${said.map((c) => `<img alt="${esc(c[lang()])}" src="${picture(c)}">`).join('')}${icon('speaker', { size: 24 })}</button><button type="button" class="pk__x" data-wipe aria-label="Clear">${icon('x', { size: 22 })}</button>` : '<span></span>'; };
        const draw = () => {
          const board = set.id === 'own' ? set.cards : set.cards.map((c, i) => (i < n && !ownOf(c.id).hide ? c : null)), tabs = sets.filter((s) => s.id !== 'do');
          page_(`<div class="pk__line" data-line></div><div class="pk__board" style="--rows:${Math.ceil(board.length / 3)}">${board.map((c) => (c ? tile(c) : '<span class="pk__none"></span>')).join('')}</div>
            <nav class="pk__tabs">${tabs.map((s) => `<button type="button" data-set="${s.id}" aria-pressed="${s === set}" style="--c:${esc(s.colour)}"><img alt="" src="${picture(s.cards[0])}"><span lang="${lang()}">${esc(s[lang()])}</span></button>`).join('')}</nav>`, 'is-board');
          line();
          box.querySelector('.pk__tabs [aria-pressed="true"]')?.scrollIntoView({ block: 'nearest', inline: 'center' });
        };
        box.onclick = async ({ target }) => {
          const b = target.closest('[data-id]'), t = target.closest('[data-set]');
          if (t) { set = sets.find((s) => s.id === t.dataset.set); draw(); return; }
          if (target.closest('[data-wipe]')) { said.length = 0; hush(); line(); return; }
          if (target.closest('[data-all]')) { sayAll(said.flatMap((c, i) => (i ? [', ', c] : [c]))); return; }
          if (!b) return;
          const c = set.cards.find((k) => k.id === b.dataset.id); said.push(c); if (said.length > 4) said.shift(); line();
          const s = step, t_ = ++taps; await pick(c, b);
          if (c.go && on(s) && t_ === taps) { set = sets.find((k) => k.id === c.go) || set; draw(); } // "food" says it, then opens the food
        };
        draw(); again = draw;
      };

      const say = () => {
        const ways = [['say', T('देखो और बोलो', 'See and say')], ['find', T('ढूँढो', 'Find it')]];
        let way = store.get('guide.way', 'say');
        const choose = () => {
          chooser(sets.map(face), (s) => (way === 'find' ? find(s) : see(s)));
          box.insertAdjacentHTML('afterbegin', `<div class="pk__ways">${ways.map(([id, w]) => `<button type="button" data-way="${id}" aria-pressed="${id === way}">${w.en}</button>`).join('')}</div>`);
          for (const b of box.querySelectorAll('[data-way]')) b.onclick = () => { way = b.dataset.way; store.set('guide.way', way); choose(); };
          again = choose;
        };
        const see = (s) => {
          const list = mix(shown(s)).slice(0, 8); let i = 0;
          const show = async () => {
            if (i >= list.length) return theEnd('अब एक चीज़ कमरे में ढूँढो।', 'Now find one of them for real', () => see(s));
            const c = list[i], n = page_(`${tile(c, '', 'pk__big')}<p class="pk__hint" data-hint></p><div class="pk__nav"><button type="button" class="pk__x" data-prev aria-label="Before" ${i ? '' : 'disabled'}>${icon('chevronLeft', { size: 30 })}</button><span class="pk__dots">${list.map((_, k) => `<i class="${k === i ? 'is-on' : ''}"></i>`).join('')}</span><button type="button" class="pk__x" data-next aria-label="Next">${icon('chevronRight', { size: 30 })}</button></div>`, 'is-one');
            const b = box.querySelector('.pk__big'), hint = box.querySelector('[data-hint]');
            box.querySelector('[data-prev]').onclick = () => { i--; show(); }; box.querySelector('[data-next]').onclick = () => { i++; show(); };
            b.onclick = () => pick(c, b);
            await pick(c, b); if (!on(n)) return;
            hint.textContent = lang() === 'hi' ? 'अब तुम…' : 'Your turn…'; b.classList.add('is-turn');
            await wait(5000); if (!on(n)) return;
            b.classList.remove('is-turn'); hint.textContent = ''; pick(c, b);
          };
          again = show; show();
        };
        const find = (s) => {
          const all = shown(s); let round = 0, size = 2, row = 0;
          const show = async () => {
            if (round >= 8 || all.length < 2) return theEnd('अब एक चीज़ कमरे में ढूँढो।', 'Now find one of them for real', () => find(s));
            const list = mix(all).slice(0, Math.min(size, all.length)), c = list[Math.floor(Math.random() * list.length)], n = page_(`<p class="pk__hint pk__ask" lang="${lang()}">${esc(c[lang()])} ${esc(WHERE[lang()])}</p><div class="pk__find" data-n="${list.length}">${list.map((k) => tile(k)).join('')}</div>`, 'is-mid');
            let tries = 0;
            const asking = () => sayAll([c, WHERE[lang()]]); asking();
            box.querySelector('.pk__ask').onclick = asking;
            for (const b of box.querySelectorAll('.pk__card')) b.onclick = async () => {
              if (box.querySelector('.is-found')) return; // found: the next one is on its way
              const k = list.find((q) => q.id === b.dataset.id), right = box.querySelector(`[data-id="${c.id}"]`);
              if (k !== c) { tries++; right.classList.add('is-turn'); await sayCard(c); return; } // shown, never "wrong"
              b.classList.add('is-found'); right.classList.remove('is-turn'); haptic('success'); await pick(c, b); await wait(900); if (!on(n)) return;
              row = tries ? 0 : row + 1; if (row >= 3 && size < 4) { size++; row = 0; } if (tries > 1 && size > 2) size--;
              round++; show();
            };
          };
          again = show; show();
        };
        const s = sets.find((k) => k.id === arg); if (s) see(s); else choose();
      };

      const doIt = () => {
        const all = sets.find((s) => s.id === 'do') || sets[0], some = shown(all), acts = some.length > 2 ? some : all.cards, low = (s) => s.charAt(0).toLowerCase() + s.slice(1);
        const LEVELS = [['one', T('एक काम', 'One thing'), 'clap'], ['two', T('दो काम', 'Two things'), 'jump'], ['memory', T('याद रखो', 'From memory'), 'peek'], ['change', T('बदल गया!', 'It changed!'), 'changed'], ['boss', T('तुम बॉस हो', 'You are the boss'), 'me']];
        const choose = () => { chooser(LEVELS.map(([id, w, pic]) => ({ id, ...w, colour: '#3FAE6A', card: deck.card(pic) })), (x) => play(x.id)); again = choose; };
        const play = (level) => {
          if (level === 'boss') {
            page_(`<p class="pk__hint">${lang() === 'hi' ? 'तुम छुओ, हम करेंगे!' : 'You touch, we do it!'}</p><div class="pk__board" style="--rows:4">${acts.slice(0, 12).map((c) => tile(c)).join('')}</div>`, 'is-board');
            for (const b of box.querySelectorAll('[data-id]')) b.onclick = () => pick(acts.find((c) => c.id === b.dataset.id), b);
            again = () => play('boss'); return;
          }
          let round = 0, bag = [];
          const next = () => { if (!bag.length) bag = mix(acts); return bag.pop(); };
          const show = async () => {
            if (round >= 6) return theEnd('बहुत बढ़िया खेल!', 'That was a good game', choose);
            const a = next(), two = level !== 'one', phrase = (p, q) => (two ? [FIRST[lang()], p, lang() === 'hi' ? `, ${THEN.hi}` : ', then', q] : [p]);
            const say_ = (p, q) => sayAll(phrase(p, q).map((k) => (typeof k === 'string' ? k : ownOf(k.id)[lang() === 'hi' ? 'voiceHi' : 'voiceEn'] ? k : { ...k, en: two ? low(k.en) : k.en })));
            let b = two ? next() : null; while (two && b === a) b = next();
            const n = page_(`<div class="pk__pair" data-pair>${two ? `<span class="pk__no">1</span>${tile(a)}<span class="pk__no">2</span>${tile(b)}` : tile(a)}</div><button type="button" class="pk__go" data-done>${icon('check', { size: 26 })} ${lang() === 'hi' ? 'कर लिया' : 'Done it'}</button>`, 'is-mid');
            box.onclick = ({ target }) => { const t = target.closest('.pk__card'); if (!t) return; t.classList.remove('is-down'); pick([a, b].find((c) => c?.id === t.dataset.id), t); };
            box.querySelector('[data-done]').onclick = (e) => { e.stopPropagation(); if (early(600)) return; box.onclick = null; haptic('success'); round++; show(); };
            await say_(a, b); if (!on(n)) return;
            if (level === 'memory') { await wait(1200); if (on(n)) for (const t of box.querySelectorAll('.pk__card')) t.classList.add('is-down'); }
            if (level === 'change') {
              await wait(1500); if (!on(n)) return;
              let c = next(); while (c === a || c === b) c = next();
              b = c; box.querySelectorAll('.pk__card')[1].outerHTML = tile(c, '', 'is-new'); haptic('light');
              if (on(n)) sayAll([CHANGE[lang()], lang() === 'en' ? { ...c, en: low(c.en) } : c]);
            }
          };
          again = show; show();
        };
        if (LEVELS.some(([id]) => id === arg)) play(arg); else choose();
      };

      const then = () => {
        const kept = store.get('guide.then', {}), find = (id) => deck.card(id) || made.find((c) => c.id === id);
        const st = { a: find(kept.a) || null, b: find(kept.b) || null, was: null, done: false };
        const save = () => store.set('guide.then', { a: st.a?.id, b: st.b?.id });
        const tell = () => { if (st.a && st.b) sayAll([FIRST[lang()], st.a, `, ${THEN[lang()]}`, st.b]); };
        const show = () => {
          const slot = (k, name) => `<div class="pk__slot"><span lang="${lang()}">${name[lang()]}</span>${st[k] ? tile(st[k], `data-slot="${k}"`, k === 'a' && st.done ? 'is-gone' : k === 'b' && st.done ? 'is-turn' : '') : `<button type="button" class="pk__card pk__empty" data-slot="${k}" aria-label="Choose"><span aria-hidden="true">+</span></button>`}</div>`;
          page_(`<div class="pk__then">${slot('a', FIRST)}${slot('b', { hi: THEN.hi, en: 'Then' })}</div>${st.was ? `<p class="pk__was"><img alt="" src="${picture(st.was)}"><img alt="" src="${picture(deck.card('changed'))}"><span lang="${lang()}">${esc(CHANGE[lang()].replace(/!.*/, '!'))}</span></p>` : ''}<div class="pk__clock" data-clock></div>
            <div class="pk__row">${st.a && st.b ? `<button type="button" class="pk__go" data-done>${st.done ? (lang() === 'hi' ? 'फिर से' : 'Start again') : `${icon('check', { size: 24 })} ${lang() === 'hi' ? 'पहला हो गया' : 'First is done'}`}</button><button type="button" class="pk__soft" data-change>It changed</button>${[2, 5, 10].map((m) => `<button type="button" class="pk__soft" data-min="${m}">${m} min</button>`).join('')}` : '<p class="pk__hint">Touch a box and choose. The second one is something to look forward to.</p>'}</div>`, 'is-mid');
          for (const b of box.querySelectorAll('[data-slot]')) b.onclick = () => choose(b.dataset.slot);
          const on_ = (q, fn) => { const b = box.querySelector(q); if (b) b.onclick = fn; };
          on_('[data-done]', () => { st.done = !st.done; if (!st.done) st.was = null; haptic('success'); show(); if (st.done) sayAll([lang() === 'hi' ? 'हो गया! अब' : 'Finished! Now', st.b]); else tell(); });
          on_('[data-change]', () => choose('b', st.b));
          for (const b of box.querySelectorAll('[data-min]')) b.onclick = () => { const c = box.querySelector('[data-clock]'); live?.stop?.(); c.innerHTML = '<canvas role="img" aria-label="A quiet clock"></canvas>'; live = sunset(c.firstChild, { hue: 220, ms: b.dataset.min * 6e4, onEnd: () => haptic('success') }); };
          again = show;
        };
        const choose = (k, was = null) => {
          const all = sets.filter((s) => !['main', 'feel', 'body'].includes(s.id));
          page_(`<div class="pk__all">${all.map((s) => `<h2 lang="${lang()}">${esc(s[lang()])}</h2><div class="pk__pick">${shown(s).map((c) => tile(c)).join('')}</div>`).join('')}</div>`);
          for (const b of box.querySelectorAll('[data-id]')) b.onclick = () => { const c = find(b.dataset.id); st[k] = c; st.done = false; st.was = was && was.id !== c.id ? was : null; save(); show(); if (st.was) sayAll([CHANGE[lang()], c]); else if (st.a && st.b) tell(); else sayCard(c); };
          again = () => choose(k, was);
        };
        show(); if (st.a && st.b) tell();
      };

      // The day in up to eight cards. The order and what is done stay on this phone; a new day starts at the top.
      const myDay = () => {
        const NOW = T('अभी', 'Now'), NEXT = T('फिर', 'Then'), find = (id) => deck.card(id) || made.find((c) => c.id === id), kept = store.get('guide.myday', null), today = new Date(Date.now() - 4 * 3600e3).toDateString();
        let list = (kept?.list || ['brush', 'food', 'play', 'bath', 'bed']).filter(find), n = kept?.on === today ? Math.min(kept.n, list.length) : 0, was = null;
        const save = () => store.set('guide.myday', { list, n, on: today });
        const tell = () => { const a = find(list[n]), b = find(list[n + 1]); if (a) sayAll([NOW[lang()], a, ...(b ? [`, ${NEXT[lang()]}`, b] : [])]); };
        const show = () => {
          box.onclick = null;
          if (!list.length) return edit();
          if (n >= list.length) return theEnd('आज का दिन पूरा।', 'The day is done', () => { n = 0; save(); show(); });
          const now = find(list[n]), rest = list.map(find);
          page_(`<p class="pk__now" lang="${lang()}">${NOW[lang()]}</p>${tile(now, 'data-now', 'pk__big')}
            ${was ? `<p class="pk__was"><img alt="" src="${picture(was)}"><img alt="" src="${picture(deck.card('changed'))}"><span lang="${lang()}">${esc(CHANGE[lang()].replace(/!.*/, '!'))}</span></p>` : ''}
            <button type="button" class="pk__go" data-done>${icon('check', { size: 24 })} ${lang() === 'hi' ? 'हो गया' : 'Done'}</button>
            <ol class="pk__line2" style="--n:${rest.length > 5 ? 4 : rest.length}">${rest.map((c, i) => `<li class="${i < n ? 'is-past' : i === n ? 'is-now' : ''}"><img alt="${esc(c[lang()])}${i < n ? ', done' : ''}" src="${picture(c)}">${i < n ? icon('check', { size: 18 }) : ''}</li>`).join('')}</ol>
            <div class="pk__row"><button type="button" class="pk__soft" data-change>It changed</button><button type="button" class="pk__soft" data-edit>Set the day</button></div>`, 'is-mid');
          box.querySelector('[data-now]').onclick = tell;
          box.querySelector('[data-done]').onclick = () => { n++; was = null; save(); haptic('success'); show(); if (n < list.length) sayAll([lang() === 'hi' ? 'हो गया!' : 'Finished!', ' ', NOW[lang()], find(list[n])]); };
          box.querySelector('[data-edit]').onclick = edit;
          box.querySelector('[data-change]').onclick = () => pickOne((c) => { was = now.id === c.id ? null : now; list[n] = c.id; save(); show(); sayAll([CHANGE[lang()], c]); });
          again = show;
        };
        const cardsToPick = () => sets.filter((s) => !['main', 'feel', 'body', 'do'].includes(s.id)).map((s) => `<h2 lang="${lang()}">${esc(s[lang()])}</h2><div class="pk__pick">${shown(s).map((c) => tile(c)).join('')}</div>`).join('') + `<h2 lang="${lang()}">${esc(sets[0][lang()])}</h2><div class="pk__pick">${shown(sets[0]).filter((c) => ['food', 'toilet', 'play', 'water'].includes(c.id)).map((c) => tile(c)).join('')}</div>`;
        const pickOne = (go) => { box.onclick = null; page_(`<div class="pk__all">${cardsToPick()}</div>`); for (const b of box.querySelectorAll('[data-id]')) b.onclick = () => go(find(b.dataset.id)); again = () => pickOne(go); };
        const edit = () => {
          page_(`<div class="pk__set2"><p class="pk__tell">For the grown-up: touch the cards in the order of the day, up to eight. Touch one in the row to take it out.</p><ol class="pk__line2" data-line></ol><button type="button" class="pk__go" data-ok>${icon('check', { size: 24 })} Show the day</button></div><div class="pk__all">${cardsToPick()}</div>`);
          const line = () => { const ol = box.querySelector('[data-line]'); ol.style.setProperty('--n', list.length > 5 ? 4 : list.length || 1); ol.innerHTML = list.map((id, i) => `<li><button type="button" data-out="${i}" aria-label="Take out ${esc(find(id).en)}"><img alt="" src="${picture(find(id))}"></button></li>`).join(''); box.querySelector('[data-ok]').disabled = !list.length; };
          box.onclick = ({ target }) => {
            const add = target.closest('[data-id]'), out = target.closest('[data-out]');
            if (add) { if (list.length >= 8) { toast('Eight is enough for one day'); return; } list.push(add.dataset.id); } else if (out) list.splice(+out.dataset.out, 1); else return;
            n = 0; was = null; save(); haptic('light'); line();
          };
          box.querySelector('[data-ok]').onclick = () => { box.onclick = null; show(); };
          line(); again = edit;
        };
        show();
      };

      const songs = () => {
        const list = deck.songs.map((s) => ({ ...s, colour: '#8A6BD1', card: deck.card(s.pic) }));
        const choose = () => { chooser(list, play); again = choose; };
        const play = (s) => {
          let box_ = music(), i = 0; live = null;
          const line = async () => {
            if (i >= s.lines.length) { return theEnd('गाना हो गया।', 'The song is over', () => play(s)); }
            const l = s.lines[i], g = lang(), c = deck.card(l.pic), [a, b = ''] = l[g];
            const n = page_(`<img class="pk__sing" alt="" src="${picture(c)}"><p class="pk__lyric" lang="${g}">${esc(a)}<button type="button" class="pk__gap" data-gap aria-label="The last word"><span>${esc(b)}</span></button></p><p class="pk__hint" data-hint>${i ? '' : esc(s.tip)}</p>`, 'is-mid');
            live = { stop: () => {} };
            const pic = box.querySelector('.pk__sing'), gap = box.querySelector('[data-gap]');
            pic.style.transitionDuration = '0ms'; pic.style.transform = 'translateX(-22%)';
            await wait(i ? 350 : 1400); if (!on(n)) return;
            const ms = box_.play(l.notes[0], s.tempo); pic.style.transitionDuration = `${ms}ms`; pic.style.transform = 'translateX(0)';
            await wait(ms); if (!on(n)) return;
            gap.classList.add('is-turn'); // the wait: a sound, a word, a touch, or five seconds
            await Promise.race([wait(5000), new Promise((ok) => { gap.onclick = pic.onclick = ok; })]); if (!on(n)) return;
            gap.classList.remove('is-turn'); gap.classList.add('is-full'); haptic('light');
            const rest = box_.play(l.notes[1] || [], s.tempo); sayText(b, g);
            await wait(Math.max(rest, 1300)); if (!on(n)) return;
            i++; line();
          };
          again = () => { box_.stop(); box_ = music(); line(); }; line(); // the other language: never two tunes at once
          stops.push(() => box_.stop());
        };
        const s = list.find((k) => k.id === arg); if (s) { page_(`<button type="button" class="pk__go" data-start>${esc(s[lang()])}</button>`, 'is-mid'); box.querySelector('[data-start]').onclick = () => play(s); again = songs; } else choose();
      };

      const stories = () => {
        const list = deck.stories.map((s) => ({ ...s, colour: '#3E8EDE', card: deck.card(s.pic) }));
        const choose = () => { chooser(list, (s) => read(s)); again = choose; };
        const read = (s, from = 0) => {
          let i = from;
          const show = () => {
            if (i >= s.pages.length) return theEnd('कहानी हो गई।', 'The end', () => read(s));
            const p = s.pages[i], g = lang(), o = g === 'hi' ? 'en' : 'hi';
            page_(`<button type="button" class="pk__page" data-read><span class="pk__pics" data-n="${p.pics.length}">${p.pics.map((k) => `<img alt="" src="${picture(deck.card(k))}">`).join('')}</span><b lang="${g}">${esc(p[g])}</b><small lang="${o}">${esc(p[o])}</small></button><div class="pk__nav"><button type="button" class="pk__x" data-prev aria-label="Page before" ${i ? '' : 'disabled'}>${icon('chevronLeft', { size: 30 })}</button><span class="pk__dots">${s.pages.map((_, k) => `<i class="${k === i ? 'is-on' : ''}"></i>`).join('')}</span><button type="button" class="pk__x" data-next aria-label="Next page">${icon('chevronRight', { size: 30 })}</button></div>`, 'is-one');
            box.querySelector('[data-read]').onclick = () => sayText(p[g], g); box.querySelector('[data-prev]').onclick = () => { i--; show(); }; box.querySelector('[data-next]').onclick = () => { i++; show(); };
            sayText(p[g], g);
          };
          again = show; show();
        };
        const s = list.find((k) => k.id === arg); if (s) read(s); else choose();
      };

      const calm = () => {
        const cards = ['hug', 'water', 'quiet', 'too-loud', 'hurts', 'finished'].map((id) => deck.card(id)).filter(Boolean);
        const show = async () => {
          const n = page_(`<div class="pk__breath" data-breath><i></i><img alt="" src="${picture(deck.card('happy') || { art: '' })}"></div><p class="pk__hint pk__ask" data-hint lang="${lang()}"></p><div class="pk__six">${cards.map((c) => tile(c)).join('')}</div>`, 'is-mid is-calm');
          for (const b of box.querySelectorAll('.pk__card')) b.onclick = () => pick(cards.find((c) => c.id === b.dataset.id), b);
          const f = box.querySelector('[data-breath]'), h = box.querySelector('[data-hint]');
          for (let i = 0; i < 6; i++) { // silent: big for four seconds, small for six
            await wait(300); if (!on(n)) return; f.className = 'pk__breath is-in'; h.textContent = lang() === 'hi' ? 'फूल सूँघो…' : 'Smell the flower…';
            await wait(4000); if (!on(n)) return; f.className = 'pk__breath is-out'; h.textContent = lang() === 'hi' ? 'फूँक मारो…' : 'Blow the candle…';
            await wait(6000);
          }
          if (on(n)) { f.className = 'pk__breath'; h.innerHTML = `<button type="button" class="pk__soft" data-more>${lang() === 'hi' ? 'और' : 'More'}</button>`; h.firstChild.onclick = show; }
        };
        show(); again = show;
      };

      const stops = [];
      ({ talk, day: myDay, say, do: doIt, then, songs, stories, calm })[page]();
      const off = () => { if (el.isConnected && location.hash === here) return; alive = false; step++; live?.stop?.(); stops.forEach((f) => f()); hush(); window.removeEventListener('hashchange', off); }, here = location.hash;
      window.addEventListener('hashchange', off);
    },
  };
}

/** For the grown-up: own photo and voice for any card, new cards, which show. Everything here stays on this phone. */
function minePage(deck) {
  const row = (c) => { const o = ownOf(c.id), mine = /^own-/.test(c.id); return `<div class="pk-row" data-card="${esc(c.id)}"><img alt="" src="${picture(c)}"><div class="pk-row__b"><b>${esc(c.hi)} · ${esc(c.en)}</b><div class="chips">
    <label class="chip">${o.photo ? 'New photo' : 'Photo'}<input type="file" accept="image/*" hidden data-photo></label>
    <button type="button" class="chip" data-rec="voiceHi" aria-pressed="${!!o.voiceHi}">${o.voiceHi ? '✓ ' : ''}Say it in Hindi</button><button type="button" class="chip" data-rec="voiceEn" aria-pressed="${!!o.voiceEn}">${o.voiceEn ? '✓ ' : ''}Say it in English</button>
    ${mine ? '<button type="button" class="chip" data-del>Delete</button>' : `<button type="button" class="chip" data-hide>${o.hide ? 'Show it' : 'Hide it'}</button>${o.photo || o.voiceHi || o.voiceEn ? '<button type="button" class="chip" data-undo>Back to ours</button>' : ''}`}</div></div></div>`; };
  const own = () => `${madeCards().map(row).join('')}<form class="pk-new" data-new><input class="req__note" name="hi" maxlength="24" placeholder="हिंदी" aria-label="The word in Hindi" autocomplete="off"><input class="req__note" name="en" maxlength="24" placeholder="English" aria-label="The word in English" autocomplete="off"><button class="btn btn--unit btn--sm" type="submit">Add</button></form>`;
  return {
    title: 'Your photos and voices', largeTitle: true, tab: 'home', back: '#/guide', backLabel: guideName(),
    html: html`<div class="gd pk-mine-page">${largeTitle('Your photos and voices', { eyebrow: guideName() })}
      <p>A photo of the real cup or the real car, and a voice from home, work better than any drawing. Start with the five things asked for most.</p>
      <p class="t-footnote t-2">Photos and voices stay on this phone and are never sent anywhere, so do this on the phone that is used for the cards.</p>
      <h2 class="gd__h">How many pictures on the Talk board</h2><div class="chips" data-show>${raw([4, 6, 12].map((n) => `<button type="button" class="chip" data-n="${n}" aria-pressed="${store.get('guide.show', 12) === n}">${n}</button>`).join(''))}</div><p class="t-footnote t-2">Every picture keeps its place when more are shown.</p>
      <h2 class="gd__h">Cards of your own</h2><div class="card" data-set="own">${raw(own())}</div>
      <h2 class="gd__h">All cards</h2>${raw(deck.sets.filter((s) => s.id !== 'extra').map((s) => `<details class="card gd__act gd__group" data-set="${s.id}"><summary><b>${esc(s.en)} · ${esc(s.hi)}</b>${icon('chevronRight', { class: 'chev', size: 20 })}</summary><div data-rows></div></details>`).join(''))}</div>`,
    mount(view) {
      const el = view.querySelector('.pk-mine-page'); // listeners go with the page
      const list = (id) => (id === 'own' ? madeCards() : deck.sets.find((s) => s.id === id).cards), draw = (s) => { if (s.dataset.set === 'own') s.innerHTML = own(); else s.querySelector('[data-rows]').innerHTML = list(s.dataset.set).map(row).join(''); };
      for (const d of el.querySelectorAll('details[data-set]')) d.addEventListener('toggle', () => { if (d.open) draw(d); });
      let rec = null;
      const fail = (e) => toast(/NotAllowed|Security/.test(e?.name) ? 'The phone did not allow the microphone' : 'That did not work on this phone');
      el.addEventListener('click', async ({ target }) => {
        const n = target.closest('[data-n]'), b = target.closest('.pk-row .chip'), r = target.closest('.pk-row'), s = target.closest('[data-set]');
        if (n) { store.set('guide.show', +n.dataset.n); for (const x of n.parentElement.children) x.setAttribute('aria-pressed', x === n); return; }
        if (!b || !r) return;
        const id = r.dataset.card;
        try {
          if (b.dataset.rec) {
            if (rec) { rec.stop(); return; }
            rec = await record(); b.textContent = 'Say it now. Tap to stop'; b.classList.add('is-rec');
            const blob = await rec.done; rec = null; await saveOwn(id, { [b.dataset.rec]: blob }); draw(s); haptic('success');
            sayCard(list(s.dataset.set).find((c) => c.id === id), b.dataset.rec === 'voiceHi' ? 'hi' : 'en');
          } else if ('hide' in b.dataset) { await saveOwn(id, { hide: !ownOf(id).hide }); draw(s); }
          else if ('undo' in b.dataset) { await saveOwn(id, { photo: null, voiceHi: null, voiceEn: null }); draw(s); }
          else if ('del' in b.dataset) { const was = { ...ownOf(id) }; await saveOwn(id, Object.fromEntries(Object.keys(was).map((k) => [k, null]))); draw(s); toast('Deleted', { action: 'Undo', onAction: async () => { await saveOwn(id, was); draw(s); } }); }
        } catch (e) { rec = null; draw(s); fail(e); }
      });
      el.addEventListener('change', async ({ target: t }) => { if (!t.matches('[data-photo]') || !t.files[0]) return; const s = t.closest('[data-set]'); try { await saveOwn(t.closest('.pk-row').dataset.card, { photo: await squarePhoto(t.files[0]) }); draw(s); } catch (e) { fail(e); } });
      el.addEventListener('submit', async (e) => { e.preventDefault(); const f = e.target, hi = f.hi.value.trim(), en = f.en.value.trim(); if (!hi && !en) { toast('Write the word in one of the two'); return; } try { await saveOwn(`own-${Date.now()}`, { hi, en }); draw(f.closest('[data-set]')); toast('Added. Now a photo'); } catch (x) { fail(x); } });
    },
  };
}
