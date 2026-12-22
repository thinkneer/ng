// #/requests (admin only): everything asked under "read and request" (app/requests.js): open, done and discarded,
// newest first, with Cancel / Ask again. Chapters that are now written are marked done here.
import { html, raw, icon, esc, largeTitle, emptyState, toast } from '../ui.js';
import { data, routeFor, className } from '../data.js';
import { mapOf, partHref } from '../maps.js';
import { canRequest, list, setStatus, settle, onChange } from '../requests.js';

const KIND = { chapter: 'New chapter', upgrade: 'Upgrade', book: 'Book', suggest: 'Suggestions' };
const TABS = [['open', 'Open'], ['done', 'Done'], ['discarded', 'Discarded']];
const when = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });

export async function requests(route) {
  if (!canRequest()) return { title: 'Not found', html: emptyState({ icon: 'alert', title: 'Page not found' }) };
  const tab = TABS.some(([id]) => id === route.sub) ? route.sub : 'open';
  return {
    title: 'Requests', largeTitle: true, back: '#/more', backLabel: 'More',
    html: html`${largeTitle('Requests', { eyebrow: 'Read and request · only you see this' })}
      <p class="t-2 mb-4">Nothing new is written until you ask. A run every 4 hours builds what is open, oldest first, a small block at a time.</p>
      <div class="segmented mb-4" role="tablist" aria-label="Requests">${raw(TABS.map(([id, label]) => `<a class="segmented__btn" role="tab" href="#/requests/${id}" aria-selected="${id === tab}">${label}<span class="tnum" data-n="${id}"></span></a>`).join(''))}</div>
      <div id="req-list">${raw('<div class="skeleton" style="height:4rem"></div>')}</div>`,
    async mount(el) {
      const box = el.querySelector('#req-list');
      const idx = await data.index();
      const draw = async () => {
        let st;
        try { st = await list(); } catch (e) { box.innerHTML = String(emptyState({ icon: 'alert', title: 'Could not load requests', text: esc(e.message || '') })); return; }
        if (st.missing) { box.innerHTML = `<div class="notice notice--warn">${icon('alert')}<div><strong>One database step first.</strong> Run <b>supabase/migrations/015_requests.sql</b> in the Supabase SQL editor; then requests save here.</div></div>`; return; }
        if (await settle(st.rows, idx)) return; // marked chapters done: the change redraws
        for (const [id] of TABS) { const n = st.rows.filter((r) => r.status === id).length; const s = el.querySelector(`[data-n="${id}"]`); if (s) s.textContent = n ? ` · ${n}` : ''; }
        const rows = st.rows.filter((r) => r.status === tab);
        if (tab === 'open') rows.reverse(); // oldest first: the order the run builds them
        if (!rows.length) { box.innerHTML = String(emptyState({ icon: 'check', title: tab === 'open' ? 'Nothing open' : `Nothing ${tab}`, text: tab === 'open' ? 'The 4-hourly run has nothing to build. Read on and request what you need next.' : '' })); return; }
        box.innerHTML = `<div class="list">${rows.map((r) => item(r, idx)).join('')}</div>${st.local ? '<p class="t-footnote t-3 mt-3">Local test server: requests stay on this device.</p>' : ''}`;
      };
      box.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-set]'); if (!b) return;
        b.disabled = true;
        try { await setStatus(b.dataset.id, b.dataset.set); toast(b.dataset.set === 'open' ? 'Asked again' : 'Cancelled'); } catch (err) { toast(err.message); b.disabled = false; }
      });
      const off = onChange(() => { if (!el.isConnected) { off(); return; } draw(); });
      await draw();
    },
  };
}

function where(r, idx) {
  const map = mapOf(r.ref);
  if (map) return { label: map.name, href: partHref(map, r.ref.slice(map.ref.length)) };
  if (r.ref.startsWith('library/')) return { label: 'Library', href: `#/library/book/${r.ref.slice(8).split('#')[0]}` };
  const cls = idx.classes.find((c) => c.id === r.class);
  if (!cls) return { label: '', href: '' };
  if (r.subject === 'road') return { label: 'The AI road', href: '#/ai' };
  const st = cls.streams.find((s) => s.id === r.stream) || cls.streams.find((s) => s.subjects.some((x) => x.id === r.subject));
  const sub = st?.subjects.find((x) => x.id === r.subject);
  if (!sub) return { label: className(cls.id), href: '' };
  return { label: className(cls.id), href: routeFor(cls.id, st.id, sub.id, r.chapter || null) };
}

function item(r, idx) {
  const w = where(r, idx);
  const act = r.status === 'open' ? `<button class="btn btn--plain btn--sm" type="button" data-set="discarded" data-id="${esc(r.id)}">Cancel</button>`
    : r.status === 'discarded' ? `<button class="btn btn--plain btn--sm" type="button" data-set="open" data-id="${esc(r.id)}">Ask again</button>` : '';
  const sub = [KIND[r.kind] || r.kind, w.label, r.status === 'done' && r.done_at ? `done ${when(r.done_at)}` : `asked ${when(r.created_at)}`].filter(Boolean).map(esc).join(' · ');
  return `<div class="list__item req-row"><span class="list__body">
      ${w.href ? `<a class="list__title" href="${esc(w.href)}">${esc(r.title)}</a>` : `<span class="list__title">${esc(r.title)}</span>`}
      <span class="list__sub">${sub}</span>
      ${r.note ? `<span class="req-row__note">“${esc(r.note)}”</span>` : ''}
      ${r.result ? `<span class="req-row__note t-2">${esc(r.result)}</span>` : ''}
    </span><span class="list__trailing">${act}</span></div>`;
}
