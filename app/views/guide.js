// #/guide (admin only): the front page, its drawing, the pages by section, and the admin's questions with their answers.
// #/guide/<slug> = one page. Every word comes from Supabase (app/guide.js); this file only lays it out.
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { canSee, load, ask, remove } from '../guide.js';

const gone = (text) => ({ title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const day = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });

export async function guide(route) {
  if (!canSee()) return gone('');
  const st = await load();
  if (st.missing) return { title: 'Private guide', largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
    html: html`${largeTitle('Private guide', { eyebrow: 'Only you see this' })}<div class="notice notice--warn">${raw(icon('alert'))}<div><strong>One database step first.</strong> Run the private guide setup file in the Supabase SQL editor; then the guide opens here.</div></div>` };
  const { renderMarkdown, cleanSvg } = await import('../markdown.js');
  const slug = route.sub || 'home', p = st.pages.find((x) => x.slug === slug);
  if (!p && route.sub) return gone('This page is not in your guide.');
  const home = slug === 'home', art = p?.art ? `<div class="gd__art">${await cleanSvg(p.art)}</div>` : '';
  const sections = home ? [...new Set(st.pages.filter((x) => x.slug !== 'home').map((x) => x.section))].map((n) => [n, st.pages.filter((x) => x.slug !== 'home' && x.section === n)]) : [];
  const list = ([name, pages]) => `<h2 class="gd__h">${esc(name)}</h2><div class="list">${pages.map((x) => `<a class="list__item" href="#/guide/${esc(x.slug)}"><span class="list__body"><span class="list__title">${esc(x.title)}</span>${x.line ? `<span class="list__sub">${esc(x.line)}</span>` : ''}</span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`).join('')}</div>`;
  const asked = home ? st.asks : st.asks.filter((a) => a.about === slug);
  return {
    title: p?.title || 'Private guide', largeTitle: true, tab: 'home', back: home ? '#/home' : '#/guide', backLabel: home ? 'Home' : 'Guide',
    html: html`<div class="gd">${largeTitle(p?.title || 'Private guide', { eyebrow: home ? 'Only you see this' : p.section })}
      ${raw(art)}<div data-body></div>
      ${raw(sections.map(list).join(''))}
      <h2 class="gd__h">Ask, or tell</h2>
      <form class="card" id="gd-ask">
        <label class="req__label t-footnote" for="gd-text" style="margin-top:0">A question, or something you noticed</label>
        <textarea id="gd-text" class="req__note" rows="3" maxlength="2000"></textarea>
        <p class="t-footnote t-2 mt-2">Kept in your own database, never on the public site. A Claude run reads it there and writes the answer below, usually within 4 hours by day. Leave names out.</p>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button></div>
      </form>
      <div class="gd__asks">${raw(asked.map((a) => `<details class="card gd__ask" data-id="${esc(a.id)}"><summary><span class="gd__q">${esc(a.ask)}</span><span class="t-footnote t-2">${day(a.created_at)} · ${a.status === 'done' ? 'answered' : 'answer on the way'}</span></summary><div data-answer></div><button class="btn btn--plain btn--sm" type="button" data-remove>Remove</button></details>`).join(''))}</div></div>`,
    async mount(el) {
      if (p?.body) el.querySelector('[data-body]').replaceChildren(await renderMarkdown(p.body, { eager: true }));
      const again = () => window.dispatchEvent(new HashChangeEvent('hashchange'));
      const form = el.querySelector('#gd-ask'), text = form.querySelector('textarea'), btn = form.querySelector('button');
      form.addEventListener('submit', async (e) => {
        e.preventDefault();
        if (!text.value.trim()) { text.focus(); return; }
        btn.disabled = true;
        try { await ask(text.value, home ? '' : slug); haptic('success'); toast('Saved'); again(); } catch (err) { toast(errText(err)); btn.disabled = false; }
      });
      for (const d of el.querySelectorAll('.gd__ask')) {
        const a = asked.find((x) => x.id === d.dataset.id);
        d.addEventListener('toggle', async () => { if (d.open && a.body) d.querySelector('[data-answer]').replaceChildren(await renderMarkdown(a.body, { eager: true })); }, { once: true });
        const b = d.querySelector('[data-remove]');
        b.addEventListener('click', async () => {
          if (!b.dataset.sure) { b.dataset.sure = '1'; b.textContent = 'Remove for good?'; return; }
          try { await remove(a.id); d.remove(); toast('Removed'); } catch (err) { toast(errText(err)); }
        });
      }
    },
  };
}
