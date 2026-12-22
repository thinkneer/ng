// The admin's private writing space (admin decision, 13 Dec 2026): a guide that helps him finish his own book.
// Routes (admin only; everyone else gets "page not found"):
//   #/write                      your books (+ start a book)
//   #/write/<book>               the book's desk: next step, today's prompt, quick idea, roadmap, chapters
//   #/write/<book>/roadmap       the writing roadmap with where you have reached and how to do each stage
//   #/write/<book>/ch/<id>       chapter editor (autosave, plan, filed ideas, "Stuck?")
//   #/write/<book>/bible[/<id>]  story bible: characters, places, world rules, history, themes
//   #/write/<book>/ideas         idea inbox (file each idea into a chapter or the bible)
//   #/write/<book>/read          the manuscript in the reader's layout
//   #/write/<book>/about         title, premise, ending, goals, download
// What he writes is kept on the phone and in his own Supabase rows (app/writing.js), never in the repo.
import { html, raw, icon, esc, largeTitle, listItem, emptyState, ring, openSheet, toast, paperBox, plural, ensureCss } from '../ui.js';
import * as W from '../writing.js';

const BIBLE = {
  character: { label: 'Characters', one: 'Character', template: 'Who they are:\nWhat they want:\nWhat they fear:\nTheir secret:\nHow they talk:\nHow they change by the end:' },
  place: { label: 'Places', one: 'Place', template: 'What it looks like:\nWho holds power here:\nWhat happens here:\nWhat it stands for:' },
  rule: { label: 'World rules', one: 'Rule', template: 'The rule:\nWho knows it:\nWhat it costs:\nWho breaks it, and when:' },
  history: { label: 'History and origin', one: 'Event', template: 'What happened:\nWhen, in the book’s time:\nWho remembers it, and how:\nWhy it matters now:' },
  theme: { label: 'Themes', one: 'Theme', template: 'The question the book asks:\nWhere the story shows it:\nWho stands on each side:\nWhat the ending says:' },
  other: { label: 'Other notes', one: 'Note', template: '' },
};

/* ---------- the roadmap: stages a novel goes through, and how far this book has reached ---------- */
const STAGES = [
  { id: 'premise', title: 'Premise', goal: 'Say what the book is in two or three sentences: who, what happens, what it asks.',
    how: ['Name the main conflict in one line.', 'Say what is at stake if it goes wrong.', 'End with the question the reader should still be thinking about after the last page.'],
    task: 'Write the premise three ways: as a news headline, as a dare, as a question. Keep the one you would pick up in a shop.',
    done: (c) => W.words(c.b.premise) >= 25, next: (c) => ({ text: 'Write your premise in two or three sentences.', href: `#/write/${c.b.id}/about` }) },
  { id: 'world', title: 'World and origin', goal: 'Know how this world began and the rules it runs on, so every scene obeys them.',
    how: ['Write the origin as a short legend, the way people inside the book would tell it.', 'List the rules of the world: what is possible, what it costs, who knows.', 'Pick 2–3 places where most of the book happens.'],
    task: 'Draw a timeline from the origin to the first page. Mark the three moments that changed everything.',
    done: (c) => c.bible.filter((x) => ['place', 'rule', 'history'].includes(x.category)).length >= 4,
    next: (c) => ({ text: 'Add the world’s rules, its history and the main places to the story bible (4 or more entries).', href: `#/write/${c.b.id}/bible` }) },
  { id: 'people', title: 'Characters', goal: 'Know who wants what, what stands in their way, and how each one changes.',
    how: ['Every main character gets a want (outside) and a need (inside).', 'Give each a fear and a secret: that is where scenes come from.', 'Write two lines of how they speak, so voices never blur.'],
    task: 'Write a one-page letter from your main character to the reader, in their voice.',
    done: (c) => { const ch = c.bible.filter((x) => x.category === 'character'); return ch.length >= 4 && ch.every((x) => W.words(x.body) >= 25); },
    next: (c) => { const thin = c.bible.find((x) => x.category === 'character' && W.words(x.body) < 25); return thin ? { text: `Fill in ${thin.title || 'a character'}: want, fear, secret, voice.`, href: `#/write/${c.b.id}/bible/${thin.id}` } : { text: 'Add your main characters to the story bible (4 or more, each with want, fear, secret).', href: `#/write/${c.b.id}/bible` }; } },
  { id: 'outline', title: 'Outline', goal: 'Every chapter has a job: what happens, and what changes because of it. The ending is written down.',
    how: ['Group chapters into acts or parts.', 'For each chapter write 2–4 lines: what happens, what changes, what the reader now wonders.', 'Write the ending first, then check every act moves towards it.'],
    task: 'On one sheet of paper, draw the book as a line from first page to last. Mark the turns.',
    done: (c) => c.ch.length >= 6 && c.ch.every((x) => W.words(x.plan) >= 10) && W.words(c.b.ending) >= 15,
    next: (c) => { if (c.ch.length < 6) return { text: 'Plan at least 6 chapters, each with a few lines on what happens.', href: `#/write/${c.b.id}#chapters` }; const p = c.ch.find((x) => W.words(x.plan) < 10); if (p) return { text: `Give ${label(c, p)} a plan: what happens, and what changes.`, href: `#/write/${c.b.id}/ch/${p.id}` }; return { text: 'Write down the ending you are aiming for.', href: `#/write/${c.b.id}/about` }; } },
  { id: 'draft', title: 'First draft', goal: 'Get every chapter down from start to end. Messy is fine; finished is the point.',
    how: ['Write in order, or start with the scene you can see most clearly.', 'Don’t fix while drafting: put [fix] in the text and move on.', 'Stop each day mid-sentence, so tomorrow starts easily.'],
    task: 'Set a timer for 20 minutes and write without stopping. Count the words after.',
    done: (c) => c.ch.length > 0 && c.ch.every((x) => W.statusRank(x.status) >= W.statusRank('draft')),
    next: (c) => { const p = c.ch.find((x) => W.statusRank(x.status) < W.statusRank('draft')); return p ? { text: `Draft ${label(c, p)}.`, href: `#/write/${c.b.id}/ch/${p.id}` } : { text: 'Add your first chapter.', href: `#/write/${c.b.id}#chapters` }; } },
  { id: 'climax', title: 'Climax and twist', goal: 'Make the ending land: plant the clues early, pay them off late, and leave the question open on purpose.',
    how: ['List every clue the twist needs, and the chapter that plants each.', 'Read only the first and last chapters together: do they talk to each other?', 'A twist works when it is surprising and, looking back, the only possible ending.'],
    task: 'Write the final scene again from memory without looking at the draft. Compare the two.',
    done: (c) => c.ch.length >= 2 && c.ch.slice(-2).every((x) => W.statusRank(x.status) >= W.statusRank('revised')),
    next: (c) => { const p = c.ch.slice(-2).find((x) => W.statusRank(x.status) < W.statusRank('revised')); return p ? { text: `Revise ${label(c, p)} so the ending lands.`, href: `#/write/${c.b.id}/ch/${p.id}` } : null; } },
  { id: 'revise', title: 'Revision', goal: 'Read it as a stranger would. Cut, sharpen, and make every chapter earn its place.',
    how: ['First pass: story (does each chapter change something?). Second: people (are voices clear?). Third: lines.', 'Read dialogue out loud.', 'Cut the first paragraph of each chapter and see if it starts better.'],
    task: 'Print one chapter, mark it up with a pen, then type in only the changes.',
    done: (c) => c.ch.length > 0 && c.ch.every((x) => W.statusRank(x.status) >= W.statusRank('revised')),
    next: (c) => { const p = c.ch.find((x) => W.statusRank(x.status) < W.statusRank('revised')); return p ? { text: `Revise ${label(c, p)}.`, href: `#/write/${c.b.id}/ch/${p.id}` } : null; } },
  { id: 'finish', title: 'Finished book', goal: 'Every chapter marked done. Then give it to two readers you trust.',
    how: ['Mark a chapter done only when you would let a stranger read it.', 'Ask readers where they got bored and where they got confused, nothing else.', 'Download the manuscript and keep a copy safe.'],
    task: 'Write the back-cover blurb in 100 words.',
    done: (c) => c.ch.length > 0 && c.ch.every((x) => x.status === 'done'),
    next: (c) => { const p = c.ch.find((x) => x.status !== 'done'); return p ? { text: `Finish ${label(c, p)} and mark it done.`, href: `#/write/${c.b.id}/ch/${p.id}` } : null; } },
];
const label = (c, p) => `chapter ${c.ch.indexOf(p) + 1}${p.title ? ` (${p.title})` : ''}`;
function where(b) {
  const c = { b, ch: W.chapters(b.id), bible: W.bible(b.id) };
  const done = STAGES.map((s) => s.done(c));
  const here = done.indexOf(false);
  const next = here === -1 ? null : STAGES[here].next(c);
  return { c, done, here, next };
}

/* ---------- writing prompts: picked for the chapter you are on, a new one each day ---------- */
const PROMPTS = [
  'Write the first line of {ch} five different ways. Keep the best one.',
  'In {ch}, what does the reader learn that a character does not know yet? Write that moment.',
  'Write ten minutes of {ch} without stopping, fixing or rereading.',
  'Who wants something in {ch}, and who is in the way? Write the moment they collide.',
  'Describe where {ch} happens with one sound, one smell and one thing out of place.',
  'Write one line of dialogue for {ch} that means the opposite of what it says.',
  'End {ch} on a question the reader must turn the page to answer.',
  'Plant one small clue in {ch} that only makes sense at the ending.',
  'Write a page of {ch} through the eyes of someone who is not in charge.',
  'Cut a hundred words from {ch} without losing a single idea.',
  'What would a satirist exaggerate in {ch}? Push one detail one step further.',
  'Give a character in {ch} a small habit that shows who they really are.',
  'Write the scene in {ch} that you have been avoiding. Badly is fine.',
  'What does each character in {ch} want in this exact moment? Write one line for each, then the scene.',
  'Write {ch} as a summary of five sentences, then expand the best sentence into a full scene.',
  'Make {ch} quieter: one room, two people, one secret.',
];
function dayNo() { const d = new Date(); return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000); }
function prompts(b, focus, n = 1) {
  const ch = W.chapters(b.id);
  const p = focus || ch.find((x) => x.status === 'outline') || ch.find((x) => W.statusRank(x.status) < W.statusRank('revised')) || ch[0];
  const name = p ? (p.title ? `“${p.title}”` : `chapter ${ch.indexOf(p) + 1}`) : 'your opening chapter';
  const start = dayNo() + (focus ? 7 : 0);
  return { piece: p, list: Array.from({ length: n }, (_, i) => PROMPTS[(start + i * 5) % PROMPTS.length].replace('{ch}', name)) };
}

/* ---------- small parts ---------- */
const SYNC_TEXT = { saved: 'Saved', waiting: 'Saving…', sending: 'Saving…', offline: 'Saved on this phone', setup: 'On this phone only', local: 'Saved on this device' };
const syncPill = () => `<span class="wr-sync" data-sync aria-live="polite">${esc(SYNC_TEXT[W.syncStatus()] || '')}</span>`;
function watchSync(el) {
  return W.onSync((s, detail) => {
    for (const x of document.querySelectorAll('[data-sync]')) { x.textContent = SYNC_TEXT[s] || ''; x.dataset.state = s; }
    const warn = el.querySelector('[data-setup]'); if (warn) warn.hidden = s !== 'setup';
    if (s === 'setup') console.info('Writing space: the database tables are missing (run 014_writing.sql).', detail || '');
  });
}
const setupNote = () => `<div class="card card--tint mb-4" data-setup ${W.syncStatus() === 'setup' ? '' : 'hidden'}><b>Saved on this phone only.</b> <span class="t-2">To keep your writing in your account (and on any device), run <code>supabase/migrations/014_writing.sql</code> once in the Supabase SQL editor. Nothing is lost: it sends everything the moment the tables exist.</span></div>`;
const statusChip = (s) => `<span class="wr-st wr-st--${esc(s)}">${esc(W.STATUS[s] || s)}</span>`;

/** Pull the latest from the account before the first screen (at most ~2.5 s, then use what is on the phone). */
let firstPull = null;
async function fresh() {
  firstPull ||= Promise.race([W.pull({ force: true }), new Promise((r) => setTimeout(r, 2500))]);
  await firstPull;
  W.pull(); // later screens: refresh in the background (at most every 20 s)
}

/* ---------- route ---------- */
export async function write(route) {
  ensureCss('styles/write.css');
  if (!W.canWrite()) return { title: 'Not found', html: emptyState({ icon: 'alert', title: 'That page does not exist', text: 'Check the link, or start from Home.', action: '<a class="btn btn--secondary" href="#/home">Go to Home</a>' }) };
  await fresh();
  const [, bookId, section, id] = route.seg;
  if (!bookId) return booksPage();
  const b = W.book(bookId);
  if (!b) return { title: 'Writing', back: '#/write', html: emptyState({ icon: 'alert', title: 'This book is not on this phone yet', text: 'Check your connection and open it again.', action: '<a class="btn btn--secondary" href="#/write">Your books</a>' }) };
  if (!section) return desk(b);
  if (section === 'roadmap') return roadmap(b);
  if (section === 'ch' && id) return editor(b, W.piece(id), 'chapter');
  if (section === 'bible') return id ? editor(b, W.piece(id), 'bible') : biblePage(b);
  if (section === 'ideas') return ideasPage(b);
  if (section === 'read') return readPage(b);
  if (section === 'about') return aboutPage(b);
  return desk(b);
}

function base(extra = {}) { return { tab: 'write', actions: syncPill(), ...extra }; }

/* ---------- #/write ---------- */
function booksPage() {
  const list = W.books();
  return base({
    title: 'Writing', largeTitle: true, back: '#/more', backLabel: 'More',
    html: html`${largeTitle('Writing', { eyebrow: 'Only you can see this' })}
      ${raw(setupNote())}
      ${list.length ? raw(`<div class="list">${list.map((b) => { const w = W.wordStats(b.id); return String(listItem({ href: `#/write/${b.id}`, title: b.title, sub: esc(`${w.total.toLocaleString('en-IN')} words · ${plural(W.chapters(b.id).length, 'chapter')}${b.subtitle ? ' · ' + b.subtitle : ''}`), leading: icon('note'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })); }).join('')}</div>`)
        : raw('<p class="t-2">Your books, chapters and ideas live here, on this phone and in your own account. Nobody else can see them, and none of it goes into the public repo.</p>')}
      <form class="card mt-4 wr-form" data-new-book>
        <label class="wr-label" for="wr-new-title">Start a book</label>
        <input id="wr-new-title" name="title" maxlength="160" placeholder="Working title" required autocomplete="off">
        <button class="btn btn--block mt-3" type="submit">${raw(icon('plusSquare'))}<span>Start</span></button>
      </form>`,
    mount(el) {
      const off = watchSync(el);
      el.querySelector('[data-new-book]').addEventListener('submit', (e) => {
        e.preventDefault();
        const title = e.target.title.value.trim(); if (!title) return;
        const b = W.putBook({ id: W.newId(), title });
        location.hash = `#/write/${b.id}`;
      });
      return off;
    },
  });
}

/* ---------- #/write/<book>: the desk ---------- */
function desk(b) {
  const { done, here, next } = where(b);
  const ch = W.chapters(b.id);
  const st = W.wordStats(b.id);
  const inbox = W.ideas(b.id).filter((x) => !x.parent);
  const pr = prompts(b);
  const drafted = ch.filter((x) => W.statusRank(x.status) >= W.statusRank('draft')).length;
  const parts = [];
  for (const c of ch) { const p = c.part || ''; const last = parts[parts.length - 1]; if (!last || last.name !== p) parts.push({ name: p, items: [c] }); else last.items.push(c); }
  const max = Math.max(1, ...st.days.map((d) => d.n), b.daily_words);
  return base({
    title: b.title, largeTitle: true, back: '#/write', backLabel: 'Writing',
    html: html`${largeTitle(b.title, { eyebrow: here === -1 ? 'Finished' : `Stage ${here + 1} of ${STAGES.length} · ${STAGES[here].title}` })}
      ${raw(setupNote())}
      <div class="wr-stats card">
        ${ring(100 * st.total / b.goal_words, st.total >= 10000 ? `${Math.round(st.total / 1000)}k` : st.total.toLocaleString('en-IN'), `of ${Math.round(b.goal_words / 1000)}k`)}
        <div class="wr-stats__main">
          <div class="t-headline">${st.today.toLocaleString('en-IN')} <span class="t-2" style="font-weight:500">of ${b.daily_words} words today</span></div>
          <div class="t-footnote t-2">${st.streak ? `${plural(st.streak, 'day')} in a row · ` : ''}${drafted} of ${plural(ch.length, 'chapter')} drafted</div>
          <div class="wr-spark" aria-label="Words written, last 14 days">${raw(st.days.map((d) => `<span title="${d.k}: ${d.n}" style="height:${Math.max(4, Math.round(100 * d.n / max))}%"${d.n >= b.daily_words ? ' class="is-goal"' : ''}></span>`).join(''))}</div>
        </div>
      </div>

      ${next ? raw(`<a class="card wr-next pressable mt-4" href="${esc(next.href)}"><span class="wr-kicker">Next step</span><span class="wr-next__t">${esc(next.text)}</span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`) : ''}

      <div class="card mt-4 wr-prompt">
        <span class="wr-kicker">Today’s prompt</span>
        <p class="wr-prompt__t">${pr.list[0]}</p>
        ${pr.piece ? raw(`<a class="btn btn--secondary btn--sm" href="#/write/${b.id}/ch/${pr.piece.id}">Open the chapter</a>`) : ''}
      </div>

      <form class="card mt-4 wr-form" data-idea>
        <label class="wr-label" for="wr-idea">Quick idea</label>
        <textarea id="wr-idea" name="idea" rows="2" maxlength="4000" placeholder="A line, a scene, a name, a twist… file it later"></textarea>
        <div class="wr-row mt-2"><button class="btn btn--sm" type="submit">Save idea</button><a class="btn btn--ghost btn--sm" href="#/write/${b.id}/ideas">Inbox${inbox.length ? ` (${inbox.length})` : ''}</a></div>
      </form>

      <div class="section-head"><h2>Roadmap</h2><a href="#/write/${b.id}/roadmap">How to do each stage</a></div>
      <a class="wr-road pressable" href="#/write/${b.id}/roadmap" aria-label="Writing roadmap">
        ${raw(STAGES.map((s, i) => `<span class="wr-road__step${done[i] ? ' is-done' : ''}${i === here ? ' is-here' : ''}"><span class="wr-road__dot">${done[i] ? icon('check', { size: 12 }) : i + 1}</span><span class="wr-road__t">${esc(s.title)}</span></span>`).join(''))}
      </a>

      <div class="section-head" id="chapters"><h2>Chapters</h2><a href="#/write/${b.id}/read">Read the book</a></div>
      ${ch.length ? raw(parts.map((p) => `${p.name ? `<div class="wr-part">${esc(p.name)}</div>` : ''}<div class="list">${p.items.map((c) => String(listItem({ href: `#/write/${b.id}/ch/${c.id}`, title: `${ch.indexOf(c) + 1}. ${c.title || 'Untitled chapter'}`, sub: `${statusChip(c.status)} ${W.words(c.body).toLocaleString('en-IN')} words${W.ideas(b.id).some((i) => i.parent === c.id) ? ` · ${icon('sparkle', { size: 12 })} ideas` : ''}` }))).join('')}</div>`).join(''))
        : raw('<p class="t-2">No chapters yet. Add the first one: a title and two lines on what happens is enough.</p>')}
      <button class="btn btn--secondary btn--block mt-3" type="button" data-add-chapter>${raw(icon('plusSquare'))}<span>Add a chapter</span></button>

      <div class="section-head"><h2>Behind the book</h2></div>
      <div class="list">
        ${listItem({ href: `#/write/${b.id}/bible`, title: 'Story bible', sub: esc(`${plural(W.bible(b.id).length, 'entry', 'entries')}: characters, places, world rules, history, themes`), leading: icon('book'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: `#/write/${b.id}/ideas`, title: 'Ideas', sub: esc(inbox.length ? `${inbox.length} waiting to be filed` : 'Everything you jotted down, filed'), leading: icon('sparkle'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: `#/write/${b.id}/read`, title: 'Read the book', sub: 'Every chapter in order, like a reader would', leading: icon('layers'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: `#/write/${b.id}/about`, title: 'Premise, ending and goals', sub: 'Also: download the manuscript', leading: icon('settings'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
      </div>`,
    mount(el) {
      const off = watchSync(el);
      el.querySelector('[data-idea]').addEventListener('submit', (e) => {
        e.preventDefault();
        const t = e.target.idea.value.trim(); if (!t) return;
        W.putPiece({ id: W.newId(), book_id: b.id, kind: 'idea', body: t });
        e.target.idea.value = '';
        toast('Idea saved to your inbox');
      });
      el.querySelector('[data-add-chapter]').addEventListener('click', () => addChapter(b));
      const road = el.querySelector('.wr-road'); const at = road?.querySelector('.is-here');
      if (at) road.scrollLeft = at.offsetLeft - road.offsetLeft - road.clientWidth / 2 + at.offsetWidth / 2;
      return off;
    },
  });
}

function addChapter(b, after) {
  const ch = W.chapters(b.id);
  const last = after || ch[ch.length - 1];
  const nextPos = after ? (ch[ch.indexOf(after) + 1]?.position ?? after.position + 1000) : null;
  const position = after ? (after.position + nextPos) / 2 : (last ? last.position + 1000 : 1000);
  const p = W.putPiece({ id: W.newId(), book_id: b.id, kind: 'chapter', status: 'idea', part: last?.part || '', position });
  location.hash = `#/write/${b.id}/ch/${p.id}`;
}

/* ---------- #/write/<book>/roadmap ---------- */
function roadmap(b) {
  const { c, done, here, next } = where(b);
  const n = done.filter(Boolean).length;
  return base({
    title: 'Roadmap', back: `#/write/${b.id}`, backLabel: b.title,
    html: html`<div class="rm">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">How to finish ${b.title}</h1>
      <p class="t-2 t-subhead mb-4">Eight stages every finished novel goes through. A stage ticks itself when the book shows it is done; you can work on any stage at any time.</p>
      <div class="rm__progress mb-4"><div class="rm__bar" role="progressbar" aria-valuemin="0" aria-valuemax="${STAGES.length}" aria-valuenow="${n}"><span style="width:${Math.round(100 * n / STAGES.length)}%"></span></div>
        <p class="t-footnote t-2 mt-2" style="margin-bottom:0">${here === -1 ? 'Every stage done. Well written.' : `You have reached stage ${here + 1} of ${STAGES.length}.`}${next ? ` Next: ${next.text}` : ''}</p></div>
      <ol class="rm__stages">${raw(STAGES.map((s, i) => {
        const nx = !done[i] ? s.next(c) : null;
        return `<li class="rm__stage${done[i] ? ' is-done' : ''}${i === here ? ' is-here' : ''}" id="stage-${s.id}">
          <div class="rm__num tnum">${done[i] ? icon('check', { size: 16 }) : i + 1}</div>
          <div class="rm__main card">
            ${i === here ? '<div class="rm__here">You are here</div>' : ''}
            <h2 class="rm__title">${esc(s.title)}</h2>
            <p class="rm__goal">${esc(s.goal)}</p>
            ${done[i] ? '' : `<div class="rm__label">How</div><ul class="rm__list">${s.how.map((h) => `<li>${esc(h)}</li>`).join('')}</ul>
            ${nx ? `<div class="rm__chips mt-2"><a class="chip chip--outline" href="${esc(nx.href)}">${esc(nx.text)}</a></div>` : ''}
            ${paperBox(s.task, { label: 'On paper', cls: 'rm__check' })}`}
          </div></li>`;
      }).join(''))}</ol>
    </div>`,
    mount: (el) => watchSync(el),
  });
}

/* ---------- chapter and bible editor ---------- */
function editor(b, p, kind) {
  if (!p) return base({ title: 'Not found', back: `#/write/${b.id}`, html: emptyState({ icon: 'alert', title: 'Not on this phone yet', text: 'It may still be on its way from your account. Check your connection and open it again.' }) });
  const isCh = p.kind === 'chapter';
  const ch = W.chapters(b.id);
  const n = ch.indexOf(p) + 1;
  const parts = [...new Set(ch.map((x) => x.part).filter(Boolean))];
  const filed = W.ideas(b.id).filter((i) => i.parent === p.id);
  const cat = BIBLE[p.category] || BIBLE.other;
  const back = isCh ? `#/write/${b.id}` : `#/write/${b.id}/bible`;
  return base({
    title: isCh ? `Chapter ${n}` : cat.one, back, backLabel: isCh ? b.title : 'Story bible',
    html: html`<div class="wr-ed" data-ed>
      ${raw(setupNote())}
      <input class="wr-ed__title" name="title" value="${p.title}" maxlength="300" placeholder="${isCh ? 'Chapter title' : `${cat.one} name`}" aria-label="Title" autocomplete="off">
      ${isCh ? raw(`<div class="wr-ed__meta">
          <div class="chips" role="radiogroup" aria-label="Where this chapter is">${W.STATUSES.map((s) => `<button type="button" class="chip ${p.status === s ? 'is-on' : 'chip--outline'}" role="radio" aria-checked="${p.status === s}" data-status="${s}">${esc(W.STATUS[s])}</button>`).join('')}</div>
          <input name="part" value="${esc(p.part)}" list="wr-parts" maxlength="120" placeholder="Act or part (optional)" aria-label="Act or part" autocomplete="off">
          <datalist id="wr-parts">${parts.map((x) => `<option value="${esc(x)}">`).join('')}</datalist>
        </div>`) : raw(`<div class="wr-ed__meta"><select name="category" aria-label="Kind of entry">${Object.entries(BIBLE).map(([k, v]) => `<option value="${k}" ${p.category === k ? 'selected' : ''}>${esc(v.one)}</option>`).join('')}</select></div>`)}
      <details class="wr-ed__plan" ${isCh && (W.words(p.plan) < 10 || !W.words(p.body)) ? 'open' : ''}>
        <summary>${isCh ? 'Plan: what happens, what changes' : 'One line'}${filed.length ? ` · ${plural(filed.length, 'idea')} filed here` : ''}</summary>
        <textarea name="plan" rows="3" maxlength="20000" placeholder="${isCh ? 'What happens in this chapter? What is different at the end of it? What should the reader wonder next?' : 'Who or what this is, in one line'}">${p.plan}</textarea>
        ${filed.length ? raw(`<ul class="wr-filed">${filed.map((i) => `<li data-idea="${i.id}"><span>${esc(i.body)}</span><span class="wr-row"><button class="btn btn--ghost btn--sm" type="button" data-use>Add to plan</button><button class="btn btn--ghost btn--sm" type="button" data-drop>Done</button></span></li>`).join('')}</ul>`) : ''}
      </details>
      <textarea class="wr-ed__body" name="body" maxlength="400000" placeholder="${isCh ? 'Start writing. Leave a blank line between paragraphs. *Italics*, and *** for a scene break.' : 'Details'}" spellcheck="true">${p.body || (isCh ? '' : cat.template)}</textarea>
      <div class="wr-ed__bar">
        <span class="t-footnote t-2" data-count>${W.words(p.body).toLocaleString('en-IN')} words</span>
        <span class="wr-row">
          ${isCh ? raw('<button class="btn btn--plain btn--sm" type="button" data-stuck>Stuck?</button>') : ''}
          <button class="btn btn--plain btn--sm" type="button" data-more aria-label="More">${raw(icon('more'))}</button>
        </span>
      </div>
    </div>`,
    mount(el) {
      const off = watchSync(el);
      const ed = el.querySelector('[data-ed]');
      const body = ed.querySelector('[name=body]');
      const count = ed.querySelector('[data-count]');
      const grow = (t) => { if (!t.offsetParent) return; t.style.height = 'auto'; t.style.height = `${t.scrollHeight + t.offsetHeight - t.clientHeight}px`; };
      const growAll = () => { for (const t of ed.querySelectorAll('textarea')) grow(t); };
      growAll(); requestAnimationFrame(growAll); document.fonts?.ready.then(growAll);
      ed.querySelector('details')?.addEventListener('toggle', growAll);
      let pending = null, tm = null;
      const collect = () => {
        const v = (name) => ed.querySelector(`[name=${name}]`)?.value;
        const patch = { id: p.id, title: v('title') ?? p.title, plan: v('plan') ?? p.plan, body: v('body') ?? p.body };
        if (isCh) patch.part = v('part') ?? p.part; else patch.category = v('category') || p.category;
        // a bible entry still holding only its untouched template stays empty
        if (!isCh && patch.body.trim() === cat.template.trim()) patch.body = '';
        return patch;
      };
      const flush = () => { clearTimeout(tm); if (pending) { Object.assign(p, W.putPiece(collect())); pending = null; } };
      const later = () => { pending = true; clearTimeout(tm); tm = setTimeout(flush, 700); };
      ed.addEventListener('input', (e) => {
        if (e.target.tagName === 'TEXTAREA') grow(e.target);
        if (e.target === body) count.textContent = `${W.words(body.value).toLocaleString('en-IN')} words`;
        later();
      });
      ed.addEventListener('change', later);
      ed.addEventListener('click', (e) => {
        const s = e.target.closest('[data-status]');
        if (s) {
          for (const x of ed.querySelectorAll('[data-status]')) { const on = x === s; x.classList.toggle('is-on', on); x.classList.toggle('chip--outline', !on); x.setAttribute('aria-checked', on); }
          flush(); Object.assign(p, W.putPiece({ id: p.id, status: s.dataset.status }));
          if (s.dataset.status === 'done') toast('Chapter marked done');
          return;
        }
        const li = e.target.closest('[data-idea]');
        if (li && e.target.closest('[data-use]')) {
          const plan = ed.querySelector('[name=plan]');
          plan.value = `${plan.value.trim()}${plan.value.trim() ? '\n' : ''}${W.piece(li.dataset.idea)?.body || ''}`; grow(plan); later();
          W.removePiece(li.dataset.idea); li.remove(); return;
        }
        if (li && e.target.closest('[data-drop]')) { W.removePiece(li.dataset.idea); li.remove(); return; }
        if (e.target.closest('[data-stuck]')) {
          const pr = prompts(b, p, 3);
          const c = W.bible(b.id).filter((x) => x.category === 'character').map((x) => x.title).filter(Boolean);
          openSheet({ title: 'Stuck? Try one', content: `<ol class="wr-stuck">${pr.list.map((t) => `<li>${esc(t)}</li>`).join('')}${c.length ? `<li>${esc(`Think of ${c[dayNo() % c.length]}: what do they want in this chapter, and what stops them?`)}</li>` : ''}</ol>${p.plan ? `<div class="wr-label mt-3">Your plan for this chapter</div><p class="t-2" style="white-space:pre-wrap">${esc(p.plan)}</p>` : ''}${paperBox('Away from the phone: write the next scene by hand for 10 minutes, then type in only the best lines.', { label: 'On paper' })}` });
          return;
        }
        if (e.target.closest('[data-more]')) { flush(); moreSheet(b, p); }
      });
      addEventListener('pagehide', flush);
      return () => { flush(); removeEventListener('pagehide', flush); off(); };
    },
  });
}

function moreSheet(b, p) {
  const isCh = p.kind === 'chapter';
  const ch = W.chapters(b.id); const i = ch.indexOf(p);
  const s = openSheet({ title: isCh ? 'Chapter' : 'Entry', content: `<div class="list">
      ${isCh ? `<button type="button" class="list__item pressable" data-m="up" ${i <= 0 ? 'disabled' : ''}><span class="list__body"><span class="list__title">Move up</span></span></button>
      <button type="button" class="list__item pressable" data-m="down" ${i >= ch.length - 1 ? 'disabled' : ''}><span class="list__body"><span class="list__title">Move down</span></span></button>
      <button type="button" class="list__item pressable" data-m="after"><span class="list__body"><span class="list__title">New chapter after this one</span></span></button>
      <button type="button" class="list__item pressable" data-m="idea"><span class="list__body"><span class="list__title">Jot an idea for this chapter</span></span></button>` : ''}
      <button type="button" class="list__item pressable" data-m="delete"><span class="list__body"><span class="list__title" style="color:var(--danger)">Delete</span></span></button>
    </div>` });
  s.body.addEventListener('click', (e) => {
    const m = e.target.closest('[data-m]')?.dataset.m; if (!m) return;
    if (m === 'up' || m === 'down') {
      const j = m === 'up' ? i - 1 : i + 1; const o = ch[j]; if (!o) return;
      const a = p.position, bb = o.position;
      W.putPiece({ id: p.id, position: bb === a ? bb + (m === 'up' ? -1 : 1) : bb }); W.putPiece({ id: o.id, position: a });
      s.close(); toast(m === 'up' ? 'Moved up' : 'Moved down'); dispatchEvent(new HashChangeEvent('hashchange'));
    } else if (m === 'after') { s.close(); addChapter(b, p); }
    else if (m === 'idea') {
      s.close();
      const t = openSheet({ title: 'Idea for this chapter', content: '<form class="wr-form" data-f><textarea name="t" rows="3" maxlength="4000" placeholder="A line, a beat, a question…"></textarea><button class="btn btn--block mt-3" type="submit">Save</button></form>' });
      t.body.querySelector('[data-f]').addEventListener('submit', (ev) => { ev.preventDefault(); const v = ev.target.t.value.trim(); if (v) { W.putPiece({ id: W.newId(), book_id: b.id, kind: 'idea', body: v, parent: p.id }); toast('Idea saved under Plan'); } t.close(); dispatchEvent(new HashChangeEvent('hashchange')); });
    } else if (m === 'delete') {
      s.close();
      W.removePiece(p.id);
      location.hash = isCh ? `#/write/${b.id}` : `#/write/${b.id}/bible`;
      toast(isCh ? 'Chapter deleted' : 'Entry deleted', { action: 'Undo', onAction: () => { W.putPiece({ id: p.id, deleted: false }); location.hash = `#/write/${b.id}/${isCh ? 'ch' : 'bible'}/${p.id}`; } });
    }
  });
}

/* ---------- #/write/<book>/bible ---------- */
function biblePage(b) {
  const all = W.bible(b.id);
  return base({
    title: 'Story bible', back: `#/write/${b.id}`, backLabel: b.title,
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">Story bible</h1>
      <p class="t-2 t-subhead">Everything true about the book’s world, in one place. Check it before writing a scene so details never drift.</p>
      ${raw(Object.entries(BIBLE).map(([k, v]) => {
        const items = all.filter((x) => (x.category || 'other') === k);
        return `<div class="section-head"><h2>${esc(v.label)}</h2><button class="btn btn--ghost btn--sm" type="button" data-new="${k}">${icon('plusSquare')}<span>Add</span></button></div>
          ${items.length ? `<div class="list">${items.map((x) => String(listItem({ href: `#/write/${b.id}/bible/${x.id}`, title: x.title || `Untitled ${v.one.toLowerCase()}`, sub: esc(x.plan || x.body.split('\n').find((l) => l.trim() && !/:\s*$/.test(l)) || '') }))).join('')}</div>` : `<p class="t-footnote t-3">None yet.</p>`}`;
      }).join(''))}`,
    mount(el) {
      const off = watchSync(el);
      el.addEventListener('click', (e) => {
        const k = e.target.closest('[data-new]')?.dataset.new; if (!k) return;
        const p = W.putPiece({ id: W.newId(), book_id: b.id, kind: 'bible', category: k, status: 'draft' });
        location.hash = `#/write/${b.id}/bible/${p.id}`;
      });
      return off;
    },
  });
}

/* ---------- #/write/<book>/ideas ---------- */
function ideasPage(b) {
  const all = W.ideas(b.id);
  const inbox = all.filter((x) => !x.parent);
  const filed = all.filter((x) => x.parent && W.piece(x.parent));
  const name = (id) => { const p = W.piece(id); if (!p) return ''; if (p.kind === 'chapter') return `Ch ${W.chapters(b.id).indexOf(p) + 1}${p.title ? ' · ' + p.title : ''}`; return p.title || 'Bible entry'; };
  const row = (x) => `<li class="wr-idea" data-id="${x.id}"><p>${esc(x.body)}</p><div class="wr-row">${x.parent ? `<a class="chip chip--outline" href="#/write/${b.id}/${W.piece(x.parent)?.kind === 'chapter' ? 'ch' : 'bible'}/${x.parent}">${esc(name(x.parent))}</a>` : ''}<button class="btn btn--ghost btn--sm" type="button" data-file>${x.parent ? 'Move' : 'File it'}</button><button class="btn btn--ghost btn--sm" type="button" data-del>Delete</button></div></li>`;
  return base({
    title: 'Ideas', back: `#/write/${b.id}`, backLabel: b.title,
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0 var(--s-3)">Ideas</h1>
      <form class="card wr-form" data-idea><textarea name="idea" rows="2" maxlength="4000" placeholder="Jot it down before it goes"></textarea><button class="btn btn--sm mt-2" type="submit">Save idea</button></form>
      <div class="section-head"><h2>Inbox</h2><span class="t-footnote t-2">${inbox.length}</span></div>
      ${inbox.length ? raw(`<ul class="wr-ideas">${inbox.map(row).join('')}</ul>`) : raw('<p class="t-footnote t-3">Empty. Every idea is filed.</p>')}
      ${filed.length ? raw(`<div class="section-head"><h2>Filed</h2></div><ul class="wr-ideas">${filed.map(row).join('')}</ul>`) : ''}`,
    mount(el) {
      const off = watchSync(el);
      el.querySelector('[data-idea]').addEventListener('submit', (e) => { e.preventDefault(); const t = e.target.idea.value.trim(); if (!t) return; W.putPiece({ id: W.newId(), book_id: b.id, kind: 'idea', body: t }); dispatchEvent(new HashChangeEvent('hashchange')); });
      el.addEventListener('click', (e) => {
        const li = e.target.closest('[data-id]'); if (!li) return;
        const id = li.dataset.id;
        if (e.target.closest('[data-del]')) { const p = W.piece(id); W.removePiece(id); li.remove(); toast('Idea deleted', { action: 'Undo', onAction: () => { W.putPiece({ ...p, deleted: false }); dispatchEvent(new HashChangeEvent('hashchange')); } }); return; }
        if (e.target.closest('[data-file]')) {
          const ch = W.chapters(b.id); const bi = W.bible(b.id);
          const opt = (p, t) => `<button type="button" class="list__item pressable" data-to="${p.id}"><span class="list__body"><span class="list__title">${esc(t)}</span></span></button>`;
          const s = openSheet({ title: 'File this idea into…', content: `${ch.length ? `<div class="wr-label">Chapters</div><div class="list">${ch.map((p, i) => opt(p, `${i + 1}. ${p.title || 'Untitled chapter'}`)).join('')}</div>` : ''}${bi.length ? `<div class="wr-label mt-3">Story bible</div><div class="list">${bi.map((p) => opt(p, p.title || 'Untitled')).join('')}</div>` : ''}${!ch.length && !bi.length ? '<p class="t-2">Add a chapter or a story-bible entry first.</p>' : ''}` });
          s.body.addEventListener('click', (ev) => { const to = ev.target.closest('[data-to]')?.dataset.to; if (!to) return; W.putPiece({ id, parent: to }); s.close(); toast('Filed. It shows under that page’s plan.'); dispatchEvent(new HashChangeEvent('hashchange')); });
        }
      });
      return off;
    },
  });
}

/* ---------- #/write/<book>/read: the manuscript, read like a book ---------- */
function prose(src) {
  const inline = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>');
  return String(src || '').trim().split(/\n\s*\n/).map((para) => {
    const t = para.trim();
    if (/^(\*\s*){3,}$|^-{3,}$/.test(t)) return '<p class="wr-break" aria-hidden="true">⁂</p>';
    if (/^#{1,3}\s/.test(t)) return `<h3>${inline(t.replace(/^#+\s*/, ''))}</h3>`;
    return `<p>${inline(t).replace(/\n/g, '<br>')}</p>`;
  }).join('');
}
function readPage(b) {
  const ch = W.chapters(b.id);
  let part = null;
  const body = ch.map((c, i) => {
    const head = c.part && c.part !== part ? (part = c.part, `<div class="wr-ms__part">${esc(c.part)}</div>`) : '';
    return `${head}<section class="wr-ms__ch" id="c-${c.id}"><h2><span class="wr-ms__n">${i + 1}</span>${esc(c.title || 'Untitled chapter')}</h2>${c.body.trim() ? prose(c.body) : `<p class="t-3"><i>Not written yet.</i>${c.plan ? ` Plan: ${esc(c.plan)}` : ''}</p>`}<p class="wr-ms__edit"><a href="#/write/${b.id}/ch/${c.id}">Edit this chapter</a></p></section>`;
  }).join('');
  return base({
    title: b.title, back: `#/write/${b.id}`, backLabel: b.title,
    html: html`<article class="wr-ms">
      <header class="wr-ms__head"><h1>${b.title}</h1>${b.subtitle ? raw(`<p class="wr-ms__sub">${esc(b.subtitle)}</p>`) : ''}<p class="t-footnote t-2">${W.bookWords(b.id).toLocaleString('en-IN')} words · ${plural(ch.length, 'chapter')}</p></header>
      ${ch.length ? raw(body) : raw('<p class="t-2">Nothing to read yet.</p>')}
    </article>`,
    mount: (el) => watchSync(el),
  });
}

/* ---------- #/write/<book>/about ---------- */
function aboutPage(b) {
  return base({
    title: 'Premise and goals', back: `#/write/${b.id}`, backLabel: b.title,
    html: html`<form class="wr-form wr-about" data-about>
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-3)">Premise, ending and goals</h1>
      <label class="wr-label" for="a-title">Title</label><input id="a-title" name="title" maxlength="160" value="${b.title}">
      <label class="wr-label" for="a-sub">Subtitle or tagline</label><input id="a-sub" name="subtitle" maxlength="240" value="${b.subtitle}">
      <label class="wr-label" for="a-prem">Premise</label><p class="t-footnote t-2 wr-help">Two or three sentences: who, what happens, and the question the book asks.</p><textarea id="a-prem" name="premise" rows="4" maxlength="4000">${b.premise}</textarea>
      <label class="wr-label" for="a-end">The ending you are aiming for</label><p class="t-footnote t-2 wr-help">Write it now, even if it changes. Every chapter should move towards it.</p><textarea id="a-end" name="ending" rows="5" maxlength="8000">${b.ending}</textarea>
      <div class="wr-two"><div><label class="wr-label" for="a-goal">Book length goal (words)</label><input id="a-goal" name="goal_words" type="number" inputmode="numeric" min="1000" max="1000000" step="1000" value="${b.goal_words}"></div>
        <div><label class="wr-label" for="a-day">Words a day</label><input id="a-day" name="daily_words" type="number" inputmode="numeric" min="50" max="20000" step="50" value="${b.daily_words}"></div></div>
      <p class="t-footnote t-3">A short novel is about 50 000–70 000 words. 400 words a day finishes a first draft in about five months.</p>
    </form>
    <div class="section-head"><h2>Keep a copy</h2></div>
    <div class="wr-row"><button class="btn btn--secondary" type="button" data-dl>${raw(icon('download'))}<span>Download manuscript</span></button><button class="btn btn--plain" type="button" data-copy>${raw(icon('copy'))}<span>Copy all</span></button></div>
    <p class="t-footnote t-3 mt-2">A Markdown file with every chapter in order. It stays on your phone.</p>
    <div class="section-head"><h2>Delete the book</h2></div>
    <button class="btn btn--danger" type="button" data-delbook>Delete ${b.title}</button>`,
    mount(el) {
      const off = watchSync(el);
      const f = el.querySelector('[data-about]');
      let tm = null;
      const save = () => {
        clearTimeout(tm);
        const num = (v, d, lo, hi) => { const n = Math.round(Number(v)); return Number.isFinite(n) && n >= lo && n <= hi ? n : d; };
        W.putBook({ id: b.id, title: f.title.value.trim() || 'Untitled', subtitle: f.subtitle.value.trim(), premise: f.premise.value, ending: f.ending.value,
          goal_words: num(f.goal_words.value, b.goal_words, 1000, 1000000), daily_words: num(f.daily_words.value, b.daily_words, 50, 20000) });
      };
      f.addEventListener('input', (e) => { if (e.target.tagName === 'TEXTAREA') { e.target.style.height = 'auto'; e.target.style.height = `${e.target.scrollHeight + 2}px`; } clearTimeout(tm); tm = setTimeout(save, 700); });
      f.addEventListener('submit', (e) => { e.preventDefault(); save(); });
      for (const t of f.querySelectorAll('textarea')) { t.style.height = `${t.scrollHeight + 2}px`; }
      el.querySelector('[data-dl]').addEventListener('click', () => {
        save();
        const a = document.createElement('a');
        a.href = URL.createObjectURL(new Blob([W.manuscript(b.id)], { type: 'text/markdown;charset=utf-8' }));
        a.download = `${(W.book(b.id).title || 'book').replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '').toLowerCase() || 'book'}.md`;
        document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
      });
      el.querySelector('[data-copy]').addEventListener('click', async () => { save(); try { await navigator.clipboard.writeText(W.manuscript(b.id)); toast('Copied the whole manuscript'); } catch { toast('Could not copy on this browser'); } });
      el.querySelector('[data-delbook]').addEventListener('click', () => {
        const s = openSheet({ title: 'Delete this book?', content: `<p>Type the title to confirm. Chapters, story bible and ideas go with it.</p><input data-confirm autocomplete="off" placeholder="${esc(b.title)}"><button class="btn btn--danger btn--block mt-3" type="button" data-yes disabled>Delete for good</button>` });
        const inp = s.body.querySelector('[data-confirm]'); const yes = s.body.querySelector('[data-yes]');
        inp.addEventListener('input', () => { yes.disabled = inp.value.trim() !== b.title.trim(); });
        yes.addEventListener('click', () => { W.putBook({ id: b.id, deleted: true }); s.close(); location.hash = '#/write'; toast('Book deleted'); });
      });
      return () => { if (tm) save(); off(); };
    },
  });
}
