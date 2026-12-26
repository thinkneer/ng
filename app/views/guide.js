// #/guide (the admin, and readers the admin picks, who see the pages only): the front page, its drawing, the next steps and the day's note, the pages by section, and the admin's questions with their answers.
// #/guide/<slug> = one page. Every word comes from Supabase (app/guide.js); this file only lays it out.
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { canSee, mayRead, load, ask, remove, readers, setReader, saveDay, guideName } from '../guide.js';

const gone = (text) => ({ title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const day = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
const ymd = (back = 0) => { const d = new Date(); d.setDate(d.getDate() - back); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

// A day's note is plain text: one "Label: a, b" line for each row of taps used, then the words.
const write = (taps, on, words) => [...taps.map((t) => [t.label, t.options.filter((o) => on.has(`${t.label}|${o}`))]).filter(([, o]) => o.length).map(([l, o]) => `${l}: ${o.join(', ')}`), words.trim()].filter(Boolean).join('\n');
function read(taps, text = '') {
  const on = new Set(), words = [];
  for (const line of text.split('\n')) {
    const t = taps.find((x) => line.startsWith(`${x.label}: `)), picked = t && line.slice(t.label.length + 2).split(', ');
    if (t && picked.every((o) => t.options.includes(o))) picked.forEach((o) => on.add(`${t.label}|${o}`)); else words.push(line);
  }
  return { on, words: words.join('\n') };
}

const dayCard = (st) => {
  const next = st.days.find((d) => d.body), waiting = st.days[0]?.status === 'open';
  return `${next ? `<section class="card gd__next"><h2 class="gd__h">Next steps</h2><div data-next></div>
    <p class="t-footnote t-2">From your notes up to ${day(next.date)}.${waiting ? ' Your newest note is read on the next run.' : ''}</p></section>` : ''}
  <form class="card gd__day" id="gd-day">
    <div class="gd__dayhead"><h2 class="gd__h">How was the day?</h2><div class="chips" role="group" aria-label="Which day">${['Today', 'Yesterday'].map((n, i) => `<button class="chip" type="button" data-date="${ymd(i)}" aria-pressed="${!i}">${n}</button>`).join('')}</div></div>
    ${st.taps.map((t) => `<fieldset class="gd__taps"><legend>${esc(t.label)}</legend><div class="chips">${t.options.map((o) => `<button class="chip" type="button" data-tap="${esc(`${t.label}|${o}`)}" aria-pressed="false">${esc(o)}</button>`).join('')}</div></fieldset>`).join('')}
    <label class="req__label t-footnote" for="gd-words">What happened? One line is enough</label>
    <textarea id="gd-words" class="req__note" rows="2" maxlength="1500"></textarea>
    <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save the day</button><span class="t-footnote t-2" data-saved></span></div>
    <p class="t-footnote t-2 mt-2">Only you see this. The next run reads it with the days before and rewrites your next steps.</p>
  </form>
  ${st.days.length ? `<details class="card gd__days"><summary class="gd__q">Days you saved (${st.days.length})</summary>${st.days.map((d) => `<div class="gd__past" data-id="${esc(d.id)}"><b>${day(d.date)}</b><p>${esc(d.ask)}</p></div>`).join('')}</details>` : ''}`;
};

function mountDay(el, st, again) {
  const form = el.querySelector('#gd-day'), words = form.querySelector('textarea'), saved = form.querySelector('[data-saved]'), btn = form.querySelector('[type=submit]');
  let date = ymd(), on = new Set();
  const show = () => {
    const row = st.days.find((d) => d.date === date), r = read(st.taps, row?.ask);
    on = r.on; words.value = r.words; saved.textContent = row ? 'Saved. You can add to it.' : '';
    for (const b of form.querySelectorAll('[data-tap]')) b.setAttribute('aria-pressed', on.has(b.dataset.tap));
    for (const b of form.querySelectorAll('[data-date]')) b.setAttribute('aria-pressed', b.dataset.date === date);
  };
  show();
  form.addEventListener('click', ({ target }) => {
    const b = target.closest('.chip'); if (!b) return;
    if (b.dataset.date) { if (b.dataset.date !== date) { date = b.dataset.date; show(); } return; }
    const k = b.dataset.tap; if (on.has(k)) on.delete(k); else on.add(k);
    b.setAttribute('aria-pressed', on.has(k)); saved.textContent = 'Not saved yet';
  });
  words.addEventListener('input', () => { saved.textContent = 'Not saved yet'; });
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = write(st.taps, on, words.value);
    if (!text) { words.focus(); return; }
    btn.disabled = true;
    try { await saveDay(date, text); haptic('success'); toast('Saved'); again(); } catch (err) { toast(errText(err)); btn.disabled = false; }
  });
}

export async function guide(route) {
  const mine = canSee();
  if (!mine && !(await mayRead())) return { ...gone(''), back: '#/home' };
  const st = await load();
  if (st.missing) return { title: guideName(), largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
    html: html`${largeTitle(guideName(), { eyebrow: 'Only you see this' })}<div class="notice notice--warn">${raw(icon('alert'))}<div><strong>One database step first.</strong> Run the private guide setup file in the Supabase SQL editor; then the guide opens here.</div></div>` };
  const { renderMarkdown, cleanSvg } = await import('../markdown.js');
  const slug = route.sub || 'home', p = st.pages.find((x) => x.slug === slug);
  if (!p && route.sub) return gone('This page is not in your guide.');
  const home = slug === 'home', art = p?.art ? `<div class="gd__art">${await cleanSvg(p.art)}</div>` : '';
  const sections = home ? [...new Set(st.pages.filter((x) => x.slug !== 'home').map((x) => x.section))].map((n) => [n, st.pages.filter((x) => x.slug !== 'home' && x.section === n)]) : [];
  const list = ([name, pages]) => `<h2 class="gd__h">${esc(name)}</h2><div class="list">${pages.map((x) => `<a class="list__item" href="#/guide/${esc(x.slug)}"><span class="list__body"><span class="list__title">${esc(x.title)}</span>${x.line ? `<span class="list__sub">${esc(x.line)}</span>` : ''}</span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`).join('')}</div>`;
  const asked = home ? st.asks : st.asks.filter((a) => a.about === slug);
  return {
    title: home ? guideName() : p.title, largeTitle: true, tab: 'home', back: home ? '#/home' : '#/guide', backLabel: home ? 'Home' : guideName(),
    html: html`<div class="gd">${largeTitle(home ? guideName() : p.title, { eyebrow: home ? (mine ? 'Private' : 'Shared with you · please keep it private') : p.section })}
      ${raw(art)}${home && mine ? raw(dayCard(st)) : ''}
      ${home && p?.title && p.title !== guideName() ? raw(`<h2 class="gd__h">${esc(p.title)}</h2>`) : ''}<div data-body></div>
      ${raw(sections.map(list).join(''))}
      ${mine ? html`<h2 class="gd__h">Ask, or tell</h2>
      <form class="card" id="gd-ask">
        <label class="req__label t-footnote" for="gd-text" style="margin-top:0">A question, or something you noticed</label>
        <textarea id="gd-text" class="req__note" rows="3" maxlength="2000"></textarea>
        <p class="t-footnote t-2 mt-2">Kept in your own database, never on the public site. A Claude run reads it there and writes the answer below, usually within 4 hours by day. Leave names out.</p>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button></div>
      </form>
      <div class="gd__asks">${raw(asked.map((a) => `<details class="card gd__ask" data-id="${esc(a.id)}"><summary><span class="gd__q">${esc(a.ask)}</span><span class="t-footnote t-2">${day(a.created_at)} · ${a.status === 'done' ? 'answered' : 'answer on the way'}</span></summary><div data-answer></div><button class="btn btn--plain btn--sm" type="button" data-remove>Remove</button></details>`).join(''))}</div>
      ${home ? html`<details class="card gd__readers"><summary class="gd__q">Who else can read this</summary><div data-readers class="mt-3"><p class="t-footnote t-2">Loading…</p></div></details>` : ''}` : ''}</div>`,
    async mount(el) {
      if (p?.body) el.querySelector('[data-body]').replaceChildren(await renderMarkdown(p.body, { eager: true }));
      if (!mine) return;
      const again = () => window.dispatchEvent(new HashChangeEvent('hashchange'));
      if (home) {
        mountDay(el, st, again);
        const next = st.days.find((d) => d.body);
        if (next) el.querySelector('[data-next]').replaceChildren(await renderMarkdown(next.body, { eager: true }));
      }
      const form = el.querySelector('#gd-ask'), text = form.querySelector('textarea'), btn = form.querySelector('button');
      form.addEventListener('submit', async (e) => {
        e.preventDefault();
        if (!text.value.trim()) { text.focus(); return; }
        btn.disabled = true;
        try { await ask(text.value, home ? '' : slug); haptic('success'); toast('Saved'); again(); } catch (err) { toast(errText(err)); btn.disabled = false; }
      });
      el.querySelector('.gd__readers')?.addEventListener('toggle', async (e) => {
        const box = e.target.querySelector('[data-readers]');
        try {
          const r = await readers();
          if (r.missing) { box.textContent = 'Run the newest private guide setup file in the Supabase SQL editor first.'; return; }
          box.innerHTML = `<p class="t-footnote t-2">They read the pages only, never your questions, notes or answers. Untick to stop it.</p>${r.members.map((m) => `<label class="gd__reader"><input type="checkbox" value="${esc(m.id)}" ${m.reads ? 'checked' : ''}><span>${esc(m.nickname)}</span></label>`).join('') || '<p>No approved members yet.</p>'}`;
        } catch (err) { box.textContent = errText(err); }
        box.addEventListener('change', async ({ target: t }) => {
          t.disabled = true;
          try { await setReader(t.value, t.checked); toast(t.checked ? 'Can read the guide now' : 'Can no longer read it'); } catch (err) { t.checked = !t.checked; toast(errText(err)); }
          t.disabled = false;
        });
      }, { once: true });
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
