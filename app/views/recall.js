// Recall session: flashcards from Must-know lines. One chapter's Quick lines (…/<chapter>/recall, or …/recall/quick from its
// cards, which leads back to them and on to Paper) or the daily pile (#/recall).
import { html, raw, icon, esc, emptyState, haptic, ensureCss } from '../ui.js';
import { data, routeFor, hindiBook } from '../data.js';
import { store } from '../store.js';
import { cardsFrom, session, answer, cardState, memoryCards } from '../recall.js';
import { pile, count as countPile } from '../pile.js';
import { chapterSteps } from '../steps.js';

export async function recallChapter({ cls, stream, sub, unit, ch, quick }) {
  const src = ch.items?.mustknow ? await data.mustknow(sub, ch.id) : null;
  const meta = { subject: sub.id, chapter: ch.id, chapterTitle: ch.title, colour: unit.colour };
  const cards = [...(src ? cardsFrom(src, meta) : []), ...(ch.mnemonics ? memoryCards(await data.memory(), meta) : [])];
  const hi = hindiBook(sub), steps = chapterSteps(sub, ch), to = (tab) => routeFor(cls.id, stream.id, sub.id, ch.id, tab);
  const fromCards = quick && steps.includes('cards');
  const next = fromCards && steps.includes('paper') ? { href: to('paper'), label: hi ? 'अब काग़ज़ पर' : 'Go to Paper', back: hi ? 'कार्ड' : 'Cards' } : null;
  return build({ title: `${hi ? 'झटपट पंक्तियाँ · अध्याय' : 'Quick lines · Ch'} ${ch.number}`, cards: session(cards, { max: 25 }), back: to(fromCards ? 'cards' : 'mustknow'), next, colour: unit.colour, cls, stream, sub, total: cards.length });
}

/** All formula cards of one subject (every chapter's :::formula boxes), same Leitner schedule as chapter Recall. */
export async function formulaCards(sub) {
  const out = [];
  const memory = data.allChapters(sub).some((c) => c.mnemonics) ? await data.memory() : {};
  for (const c of data.allChapters(sub).filter((x) => x.items?.mustknow || x.mnemonics)) {
    const meta = { subject: sub.id, chapter: c.id, chapterTitle: c.title, colour: c.unitObj.colour };
    const src = c.items?.mustknow ? await data.mustknow(sub, c.id) : null;
    if (src) out.push(...cardsFrom(src, meta).filter((k) => k.kind === 'formula'));
    out.push(...memoryCards(memory, meta)); // memory tricks are drilled with the formulas
  }
  return out;
}
/** …/<subject>/formulas/drill — a recall session of formula cards only. */
export async function recallFormulas({ cls, stream, sub }) {
  const cards = await formulaCards(sub);
  return build({ title: `Drill formulas · ${sub.name}`, cards: session(cards, { max: 30 }), back: routeFor(cls.id, stream.id, sub.id, 'formulas'), colour: sub.colour, cls, stream, sub, total: cards.length, emptyTitle: 'No formula cards yet', emptyText: 'Titled :::formula boxes in each chapter’s Must know, and the memory tricks, become drill cards.' });
}

/** #/recall (and the older #/cards/today): today's pile, lines and picture cards together, at most 20 a day (app/pile.js). */
export async function recallDue() {
  const s = store.settings;
  if (!s.class) return { title: 'Today’s pile', tab: 'home', html: emptyState({ icon: 'bolt', title: 'Choose your class first', action: '<a class="btn" href="#/classes">Choose class</a>' }) };
  const subjects = (await data.liveSubjects(s.class, s.stream)).filter((x) => store.isMine(x.id));
  const today = await pile(subjects);
  if (!today.n) {
    const met = today.begun || Object.keys(store.progress().recall || {}).length > 0;
    return { title: 'Today’s pile', tab: 'home', back: '#/home', html: html`${emptyState({ icon: 'check', title: met ? 'Done for today' : 'Your pile is empty', text: met ? 'Nothing more to recall today. The next pile is here tomorrow.' : 'Read a chapter and go through its cards. From the next day a few of its lines come here, and each one comes back just before you would forget it.', action: '<a class="btn btn--secondary" href="#/home">Home</a>' })}` };
  }
  return build({ title: 'Today’s pile', cards: today.items, back: '#/home', colour: null, cls: s.class, stream: s.stream, total: today.n, daily: true });
}

/** A picture card of the pile, drawn the way its deck draws it (cards.js): the picture asks, the back answers. */
async function pictureCard({ id, sub, ch, unit }) {
  const [{ chapterCards }, { cardFace }] = await Promise.all([import('../cards.js'), import('./cards.js'), ensureCss()]);
  const c = (await chapterCards(sub, ch, unit)).find((x) => x.uid === id);
  return c ? { ...c, face: await cardFace(c) } : null;
}

function build({ title, cards, back, colour, cls, stream, sub, total, emptyTitle, emptyText, next, daily = false }) {
  const unitStyle = colour ? `--unit:#${colour}` : '';
  return {
    title, tab: 'home', fullscreen: true, unitColour: colour,
    html: html`<div class="rc" id="rc" style="${unitStyle}">
      <header class="rc__top">
        <a class="icon-btn" href="${back}" aria-label="Close">${raw(icon('x'))}</a>
        <div class="rc__title"><span id="rc-count" class="tnum"></span></div>
        <span style="width:var(--tap)"></span>
      </header>
      <div class="rc__track"><span id="rc-bar"></span></div>
      <main class="rc__stage" id="rc-stage"></main>
      <footer class="rc__foot" id="rc-foot"></footer>
    </div>`,
    async mount(el) {
      const stage = el.querySelector('#rc-stage'), foot = el.querySelector('#rc-foot'), count = el.querySelector('#rc-count'), bar = el.querySelector('#rc-bar');
      const { renderMarkdown } = await import('../markdown.js');
      let i = 0, revealed = false; const results = { got: 0, again: 0, againCards: [] };
      if (!cards.length) { stage.innerHTML = String(emptyState({ icon: 'bolt', title: emptyTitle || 'No cards in this chapter yet', text: emptyText || 'Must-know lines appear here as flashcards once the chapter has them.', action: `<a class="btn btn--secondary" href="${back}">Back</a>` })); return; }
      const md = async (s) => { const n = await renderMarkdown(s, { unitColour: colour || undefined, eager: true }); n.classList.add('rc__md'); return n; };
      const show = async () => {
        let c = cards[i]; revealed = false; foot.innerHTML = '';
        if (c.deck && !c.face) { const k = i; c = await pictureCard(c).catch(() => null); if (k !== i) return; if (!c) { cards.splice(i, 1); if (i < cards.length) show(); else finish(); return; } cards[i] = c; }
        count.textContent = `${i + 1} of ${cards.length}`;
        bar.style.width = ((i) / cards.length * 100).toFixed(1) + '%';
        const st = cardState(c.id);
        stage.innerHTML = `<div class="rc__card" style="--unit:#${c.colour}">
            <div class="rc__meta"><span class="chip chip--unit">${esc(c.chapterTitle)}</span><span class="t-footnote t-3">${c.deck ? 'Card' : esc(c.section)}${st ? ` · box ${st.box + 1}` : ' · new'}</span></div>
            <div class="rc__prompt" id="rc-prompt"></div>
            <div class="rc__answer" id="rc-answer" hidden></div>
          </div>`;
        const ask = stage.querySelector('#rc-prompt'), tell = stage.querySelector('#rc-answer');
        if (c.deck) { ask.innerHTML = `${c.face.visual}<h2 class="dk__title">${esc(c.title)}</h2>`; tell.innerHTML = c.face.back; }
        else { ask.appendChild(await md(c.prompt)); tell.appendChild(await md(c.answer)); }
        foot.innerHTML = `<button class="btn btn--block" type="button" data-reveal>Show answer <span class="kbd only-desktop" style="margin-left:.5rem">space</span></button>`;
      };
      const reveal = () => {
        if (revealed) return; revealed = true;
        stage.querySelector('#rc-answer').hidden = false;
        foot.innerHTML = `<div class="rc__btns"><button class="btn btn--plain" type="button" data-grade="0">${icon('x')} Again <span class="kbd only-desktop">1</span></button><button class="btn" type="button" data-grade="1">${icon('check')} Got it <span class="kbd only-desktop">2</span></button></div>`;
      };
      const grade = (got) => {
        const c = cards[i]; if (daily) countPile(!cardState(c.id)); answer(c, got); haptic(got ? 'success' : 'medium');
        if (got) results.got++; else { results.again++; results.againCards.push(c); }
        i++;
        if (i < cards.length) show(); else finish();
      };
      const finish = () => {
        bar.style.width = '100%'; count.textContent = 'Done';
        const byCh = {}; for (const c of results.againCards) byCh[c.chapterTitle] = (byCh[c.chapterTitle] || 0) + 1;
        const worst = Object.entries(byCh).sort((a, b) => b[1] - a[1])[0];
        stage.innerHTML = `<div class="rc__card center">
            ${daily ? '<p class="t-title mb-4">Done for today</p>' : ''}<div class="rc__big tnum">${results.got}<span class="t-2" style="font-size:.5em"> / ${cards.length}</span></div>
            <div class="t-headline mt-2">${results.again === 0 ? 'Clean sweep.' : results.again <= 3 ? 'Nearly there.' : 'Those will come back tomorrow.'}</div>
            <p class="t-2 t-subhead mt-2">${results.again} to see again tomorrow · the rest return in 3 days or later.</p>
            ${worst ? `<p class="t-subhead mt-4"><strong>Revise next:</strong> ${esc(worst[0])} (${worst[1]} missed)</p>` : ''}
            ${daily ? `<p class="t-subhead mt-4">${results.again ? 'Write the ones you missed on paper, then close the phone.' : 'Write two of them on paper from memory, then close the phone.'}</p>` : ''}
          </div>`;
        foot.innerHTML = next ? `<div class="rc__btns"><a class="btn btn--plain" href="${back}">${next.back}</a><a class="btn" href="${next.href}">${next.label}</a></div>`
          : `<a class="btn btn--block" href="${back}">Done</a>`;
      };
      foot.addEventListener('click', (e) => { if (e.target.closest('[data-reveal]')) reveal(); const g = e.target.closest('[data-grade]'); if (g) grade(g.dataset.grade === '1'); });
      stage.addEventListener('click', (e) => { if (!e.target.closest('a')) reveal(); });
      const onKey = (e) => {
        if (/^(input|textarea|select)$/i.test(e.target.tagName) || i >= cards.length) return;
        if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); reveal(); }
        else if (revealed && e.key === '1') grade(false);
        else if (revealed && e.key === '2') grade(true);
        else if (e.key === 'Escape') location.hash = back;
      };
      document.addEventListener('keydown', onKey);
      show();
      return () => document.removeEventListener('keydown', onKey);
    },
  };
}
