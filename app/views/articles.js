// #/articles (admin only): paste a link; the list of articles. #/articles/<id> = our notes in the reader,
// #/articles/<id>/live = the original, fetched from its own site at that moment and kept nowhere (app/articles.js).
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { canSee, readPaste, hostOf, list, get, add, update, remove, livePage } from '../articles.js';

const COLOUR = '3F5E5A';
const gone = (text) => ({ title: 'Not found', tab: 'more', back: '#/articles', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const day = (d) => { const x = new Date(d); return Number.isNaN(+x) ? String(d) : x.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); };
const nameOf = (a) => a.title || hostOf(a.url) || 'Article';

export async function articles(route) {
  if (!canSee()) return gone('');
  if (!route.sub) return shelf();
  const a = await get(route.sub);
  if (!a) return gone('This article is no longer in your list.');
  return route.seg[2] === 'live' ? live(a) : notes(a);
}

function shelf() {
  return {
    title: 'My articles', largeTitle: true, tab: 'more', back: '#/more', backLabel: 'More',
    html: html`${largeTitle('My articles', { eyebrow: 'Only you see this' })}
      <form class="card" id="art-add">
        <label class="req__label t-footnote" for="art-link" style="margin-top:0">Paste a link to an article</label>
        <textarea id="art-link" class="req__note" rows="2" maxlength="2400" placeholder="https://…" autocomplete="off" autocapitalize="none" spellcheck="false" style="min-height:3.5rem"></textarea>
        <label class="req__label t-footnote" for="art-note">What you want from it (optional)</label>
        <input id="art-note" class="req__note" type="text" maxlength="300" placeholder="e.g. explain the background first" autocomplete="off">
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Add article</button></div>
      </form>
      <p class="t-footnote t-2 mt-3">Tap an article to read the original here, straight from its website. Our notes on it come with the next run (every 4 hours).</p>
      <div id="art-list" class="mt-4">${raw('<div class="skeleton" style="height:4rem"></div>')}</div>`,
    async mount(el) {
      const box = el.querySelector('#art-list'), form = el.querySelector('#art-add'), btn = form.querySelector('button');
      const draw = async () => {
        let st;
        try { st = await list(); } catch (e) { box.innerHTML = String(emptyState({ icon: 'alert', title: 'Could not load your articles', text: errText(e) })); return; }
        btn.disabled = !!st.missing;
        if (st.missing) { box.innerHTML = `<div class="notice notice--warn">${icon('alert')}<div><strong>One database step first.</strong> Run the articles setup file in the Supabase SQL editor; then your links save here.</div></div>`; return; }
        box.innerHTML = st.rows.length ? `<div class="list">${st.rows.map(item).join('')}</div>` : String(emptyState({ icon: 'note', title: 'No articles yet', text: 'Paste your first link above.' }));
      };
      form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const link = form.querySelector('#art-link'), note = form.querySelector('#art-note'), got = readPaste(link.value);
        if (!got) { toast('Paste a link that starts with https://'); link.focus(); return; }
        btn.disabled = true;
        try {
          const fresh = await add({ ...got, note: note.value });
          toast(fresh ? 'Added. Notes come with the next run.' : 'This link is already in your list.');
          if (fresh) { link.value = ''; note.value = ''; haptic('success'); }
        } catch (err) { toast(errText(err)); }
        btn.disabled = false;
        await draw();
      });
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
      await draw();
    },
  };
}

function item(a) {
  const sub = [a.author, a.site || hostOf(a.url), a.published ? day(a.published) : `added ${day(a.created_at)}`].filter(Boolean).map(esc).join(' · ');
  return `<div class="list__item art-row"><span class="list__body">
      <a class="list__title" href="#/articles/${esc(a.id)}/live">${esc(nameOf(a))}</a>
      <span class="list__sub">${sub}</span>
      ${a.note ? `<span class="req-row__note">“${esc(a.note)}”</span>` : ''}
      ${a.status === 'failed' ? `<span class="req-row__note t-2">No notes: ${esc(a.result || 'the article could not be read')}</span>` : ''}
      <span class="art-row__acts"><a class="btn btn--secondary btn--sm" href="#/articles/${esc(a.id)}/live">Read original</a>
        ${a.status === 'done' ? `<a class="btn btn--unit btn--sm" href="#/articles/${esc(a.id)}">Our notes</a>` : a.status === 'open' ? '<span class="t-footnote t-2">Notes: next run</span>' : `<button class="btn btn--plain btn--sm" type="button" data-act="again" data-id="${esc(a.id)}">Try again</button>`}
        <button class="btn btn--plain btn--sm" type="button" data-act="remove" data-id="${esc(a.id)}">Remove</button></span>
    </span></div>`;
}

const outside = (url, label) => (/^https?:\/\//i.test(url) ? `<a class="btn btn--secondary btn--sm" href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(label)}</a>` : '');
const byline = (x) => [x.author, x.site, x.published ? day(x.published) : ''].filter(Boolean).map(esc).join(' · ');

async function read(a, kind, { title, by, foot, node }) {
  const { reader } = await import('./reader.js');
  return reader({ unit: { colour: COLOUR, id: '', name: '' }, ch: { id: a.id, title, number: '' }, book: {
    key: `articles/${a.id}/${kind}`, back: '#/articles', colour: COLOUR, title, topLabel: kind === 'notes' ? 'Our notes · ' : '',
    head: `<div class="rd__unit">${kind === 'notes' ? 'Our notes on an article' : 'The original, live from its website'}</div><h1 class="rd__h1">${esc(title)}</h1>${by ? `<p class="rd__by">${by}</p>` : ''}`,
    foot: `<footer class="bk-end hl-skip"><div class="bk-end__row">${foot}</div></footer>`,
    render: async () => node,
  } });
}

async function notes(a) {
  if (a.status !== 'done') return { title: nameOf(a), tab: 'more', back: '#/articles', html: emptyState({ icon: 'note', title: a.status === 'open' ? 'Notes come with the next run' : 'No notes on this one', text: a.status === 'open' ? 'Runs come every 4 hours. You can read the original meanwhile.' : a.result, action: `<a class="btn btn--secondary" href="#/articles/${a.id}/live">Read original</a>` }) };
  const { renderMarkdown } = await import('../markdown.js');
  return read(a, 'notes', { title: nameOf(a), by: byline(a), node: await renderMarkdown(a.body, { unitColour: COLOUR, eager: true }),
    foot: `<a class="btn btn--unit btn--sm" href="#/articles/${a.id}/live">Read original</a>${outside(a.url, 'Open the website')}` });
}

async function live(a) {
  let x = null, why = '';
  try {
    const { extract, toNode } = await import('../article-live.js');
    x = extract(await livePage(a.url));
    if (x.paid) why = 'This one is for the site’s subscribers, so it opens only there.';
    else if (x.words < 120) why = 'ng could not find the article’s text on this page.';
    else x.node = toNode(x.blocks);
  } catch (e) { why = e.message; }
  if (!x?.node) return { title: nameOf(a), tab: 'more', back: '#/articles', html: emptyState({ icon: 'info', title: 'Read this one on its website', text: why, action: `${outside(a.url, 'Open the website')}${a.status === 'done' ? ` <a class="btn btn--unit btn--sm" href="#/articles/${a.id}">Our notes</a>` : ''}` }) };
  // a bare link gets its headline the first time it is read
  if (!a.title && x.title) update(a.id, { title: x.title.slice(0, 300), site: (a.site || x.site).slice(0, 120) }).catch(() => {});
  return read(a, 'live', { title: x.title || nameOf(a), by: byline({ ...x, site: x.site || a.site }), node: x.node,
    foot: `${a.status === 'done' ? `<a class="btn btn--unit btn--sm" href="#/articles/${a.id}">Our notes</a>` : ''}${outside(x.url || a.url, 'Open the website')}` });
}
