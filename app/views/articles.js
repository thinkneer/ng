// #/articles (admin only): paste a link; the list of articles. #/articles/<id> = our notes in the reader,
// #/articles/<id>/read = the article itself, cleaned and saved in the admin's own row when the link is added (app/articles.js).
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { canSee, readPaste, hostOf, list, get, add, update, remove, savePage, savePaste } from '../articles.js';
import { data } from '../data.js';
import { toNode } from '../article-live.js';

const COLOUR = '3F5E5A';
const gone = (text) => ({ title: 'Not found', tab: 'more', back: '#/articles', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const day = (d) => { const x = new Date(d); return Number.isNaN(+x) ? String(d) : x.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); };
const nameOf = (a) => a.title || hostOf(a.url) || 'Article';

export async function articles(route) {
  if (!canSee()) return gone('');
  if (!route.sub) return shelf();
  const a = await get(route.sub);
  if (!a) return gone('This article is no longer in your list.');
  return route.seg[2] ? original(a) : notes(a);
}

/** The paste box, here and at the top of the Daily read (#/topics): there the link alone, here also what to do with it. */
export const addForm = ({ note = false } = {}) => `<form class="card" id="art-add">
        <label class="req__label t-footnote" for="art-link" style="margin-top:0">Paste a link to an article</label>
        <textarea id="art-link" class="req__note" rows="${note ? 2 : 1}" maxlength="2400" placeholder="https://…" autocomplete="off" autocapitalize="none" spellcheck="false" style="min-height:${note ? '3.5rem' : '2.75rem'}"></textarea>
        ${note ? `<label class="req__label t-footnote" for="art-note">What you want from it (optional)</label>
        <input id="art-note" class="req__note" type="text" maxlength="300" placeholder="e.g. explain the background first" autocomplete="off">` : ''}
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Add article</button></div>
      </form>`;

/** Save the pasted link, then fetch and clean its article. `draw` shows the list again after each of the two. */
export function wireAdd(form, draw) {
  const btn = form.querySelector('button'), link = form.querySelector('#art-link'), note = form.querySelector('#art-note');
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const got = readPaste(link.value);
    if (!got) { toast('Paste a link that starts with https://'); link.focus(); return; }
    btn.disabled = true;
    try {
      const id = await add({ ...got, note: note?.value || '' });
      if (!id) toast('This link is already in your list.');
      else {
        link.value = ''; if (note) note.value = ''; btn.textContent = 'Saving the article…';
        await draw(); btn.disabled = true;
        try { await savePage(await get(id)); toast('Saved. It is in your daily read.'); haptic('success'); } catch (err) { toast(`Link added. ${errText(err)}`); }
      }
    } catch (err) { toast(errText(err)); }
    btn.disabled = false; btn.textContent = 'Add article';
    await draw();
  });
}

function shelf() {
  return {
    title: 'My articles', largeTitle: true, tab: 'more', back: '#/more', backLabel: 'More',
    html: html`${largeTitle('My articles', { eyebrow: 'Only you see this' })}
      ${raw(addForm({ note: true }))}
      <p class="t-footnote t-2 mt-3">Each article is cleaned and saved here for you to read. It joins your daily read, for you only. Our notes come with a later run, usually within 4 hours by day.</p>
      <div id="art-list" class="mt-4">${raw('<div class="skeleton" style="height:4rem"></div>')}</div>`,
    async mount(el) {
      const box = el.querySelector('#art-list'), form = el.querySelector('#art-add'), btn = form.querySelector('button');
      const topicList = (await data.dailyRead().catch(() => ({ topics: [] }))).topics;
      const draw = async () => {
        let st;
        try { st = await list(); } catch (e) { box.innerHTML = String(emptyState({ icon: 'alert', title: 'Could not load your articles', text: errText(e) })); return; }
        btn.disabled = !!st.missing;
        if (st.missing) { box.innerHTML = `<div class="notice notice--warn">${icon('alert')}<div><strong>One database step first.</strong> Run the articles setup file in the Supabase SQL editor; then your links save here.</div></div>`; return; }
        box.innerHTML = st.rows.length ? `<div class="list">${st.rows.map((a) => item(a, st.sorted ? topicList : [])).join('')}</div>` : String(emptyState({ icon: 'note', title: 'No articles yet', text: 'Paste your first link above.' }));
      };
      wireAdd(form, draw);
      box.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-act]'); if (!b) return;
        b.disabled = true;
        try {
          if (b.dataset.act === 'again') { await update(b.dataset.id, { status: 'open', result: '' }); toast('Asked again'); }
          else if (b.dataset.sure) { await remove(b.dataset.id); toast('Removed'); }
          else { b.dataset.sure = '1'; b.textContent = 'Remove for good?'; b.disabled = false; return; }
          await draw();
        } catch (err) { toast(errText(err)); b.disabled = false; }
      });
      // a topic chosen by hand stays: the run's topic check never changes it (topic_fixed); "not sorted yet" gives it back to the run
      box.addEventListener('change', async (e) => {
        const s = e.target.closest('[data-topic]'); if (!s) return;
        try { await update(s.dataset.topic, { topic: s.value, topic_fixed: !!s.value }); toast(s.value ? 'Topic set' : 'The next check will sort it'); } catch (err) { toast(errText(err)); }
      });
      await draw();
    },
  };
}

function item(a, topics) {
  const sub = [a.author, a.site || hostOf(a.url), a.published ? day(a.published) : `added ${day(a.created_at)}`].filter(Boolean).map(esc).join(' · ');
  return `<div class="list__item art-row"><span class="list__body">
      <a class="list__title" href="#/articles/${esc(a.id)}/read">${esc(nameOf(a))}</a>
      <span class="list__sub">${sub}</span>
      ${a.note ? `<span class="req-row__note">“${esc(a.note)}”</span>` : ''}
      ${a.status === 'failed' ? `<span class="req-row__note t-2">No notes: ${esc(a.result || 'the article could not be read')}</span>` : ''}
      <span class="art-row__acts"><a class="btn btn--secondary btn--sm" href="#/articles/${esc(a.id)}/read">${a.saved ? 'Read article' : 'Get article'}</a>
        ${a.status === 'done' ? `<a class="btn btn--unit btn--sm" href="#/articles/${esc(a.id)}">Our notes</a>` : a.status === 'open' ? '<span class="t-footnote t-2">Notes: on the way</span>' : `<button class="btn btn--plain btn--sm" type="button" data-act="again" data-id="${esc(a.id)}">Try again</button>`}
        ${topics.length ? `<select class="art-topic" data-topic="${esc(a.id)}" aria-label="Topic of ${esc(nameOf(a))}"><option value="">Topic: not sorted yet</option>${topics.map((t) => `<option value="${t.id}"${t.id === a.topic ? ' selected' : ''}>${esc(t.name)}</option>`).join('')}</select>` : ''}
        <button class="btn btn--plain btn--sm" type="button" data-act="remove" data-id="${esc(a.id)}">Remove</button></span>
    </span></div>`;
}

const outside = (url, label) => (/^https?:\/\//i.test(url) ? `<a class="btn btn--secondary btn--sm" href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(label)}</a>` : '');
const byline = (x) => [x.author, x.site, x.published ? day(x.published) : ''].filter(Boolean).map(esc).join(' · ');

async function read(a, kind, { title, by, foot, node }) {
  const { reader } = await import('./reader.js');
  return reader({ unit: { colour: COLOUR, id: '', name: '' }, ch: { id: a.id, title, number: '' }, book: {
    key: `articles/${a.id}/${kind}`, back: '#/articles', colour: COLOUR, title, topLabel: kind === 'notes' ? 'Our notes · ' : '',
    head: `<div class="rd__unit">${kind === 'notes' ? 'Our notes on an article' : 'Article · saved for you'}</div><h1 class="rd__h1">${esc(title)}</h1>${by ? `<p class="rd__by">${by}</p>` : ''}`,
    foot: `<footer class="bk-end hl-skip"><div class="bk-end__row">${foot}</div></footer>`,
    render: async () => node,
  } });
}

async function notes(a) {
  if (a.status !== 'done') return { title: nameOf(a), tab: 'more', back: '#/articles', html: emptyState({ icon: 'note', title: a.status === 'open' ? 'No notes yet' : 'No notes on this one', text: a.status === 'open' ? 'They come with a later run, usually within 4 hours by day. You can read the article meanwhile.' : a.result, action: `<a class="btn btn--secondary" href="#/articles/${a.id}/read">Read article</a>` }) };
  const { renderMarkdown } = await import('../markdown.js');
  return read(a, 'notes', { title: nameOf(a), by: byline(a), node: await renderMarkdown(a.body, { unitColour: COLOUR, eager: true }),
    foot: `<a class="btn btn--unit btn--sm" href="#/articles/${a.id}/read">Read article</a>${outside(a.url, 'Open the website')}` });
}

async function original(a) {
  let p = a.page, why = '';
  if (!p) { try { p = await savePage(a); } catch (e) { why = errText(e); } }
  if (!p) return pasteBox(a, why);
  return read(a, 'read', { title: p.title || nameOf(a), by: byline(p), node: toNode(p.blocks),
    foot: `${a.status === 'done' ? `<a class="btn btn--unit btn--sm" href="#/articles/${a.id}">Our notes</a>` : ''}${outside(a.url, 'Open the website')}` });
}

/** The website refused, or the article is for subscribers: read it there, or copy its text in by hand. */
function pasteBox(a, why) {
  return {
    title: nameOf(a), tab: 'more', back: '#/articles',
    html: html`<h1 class="t-title2">${nameOf(a)}</h1>
      <p class="t-2 mt-2 mb-4">ng could not save this one. ${why}</p>
      <div class="row" style="gap:var(--s-2);flex-wrap:wrap">${raw(outside(a.url, 'Open the website'))}${a.status === 'done' ? raw(`<a class="btn btn--unit btn--sm" href="#/articles/${a.id}">Our notes</a>`) : ''}</div>
      <form class="card mt-6" id="art-paste">
        <label class="req__label t-footnote" for="art-text" style="margin-top:0">Or copy the article there and paste its text here</label>
        <textarea id="art-text" class="req__note" rows="8" maxlength="300000"></textarea>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save article</button></div>
      </form>`,
    mount(el) {
      const form = el.querySelector('#art-paste'), btn = form.querySelector('button');
      form.addEventListener('submit', async (e) => {
        e.preventDefault(); btn.disabled = true;
        try { await savePaste(a, form.querySelector('textarea').value); haptic('success'); window.dispatchEvent(new HashChangeEvent('hashchange')); } catch (err) { toast(errText(err)); btn.disabled = false; }
      });
    },
  };
}
