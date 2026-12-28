// #/guide: the front page opens on Today for the admin and the daily helper the admin picks (the day's few activities, how each
// went, a line about the day); then its drawing, the pages by section (all a plain reader sees), and the admin's own questions.
// #/guide/<slug> = one page. Every word comes from Supabase (app/guide.js); this file only lays it out.
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { canSee, mayRead, load, ask, remove, readers, setReader, saveNote, planFor, guideName } from '../guide.js';

const gone = (text) => ({ title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const dated = (d) => new Date(`${d}T12:00`).toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'short' });
const day = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
export const ymd = (back = 0) => { const d = new Date(Date.now() - 4 * 3600e3); d.setDate(d.getDate() - back); // a day ends at 4 AM: a note after midnight still belongs to it
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

const NOTHING = 'Nothing noted.'; // a day whose taps were all taken back
export const WENT = ['Loved it', 'It was okay', 'Too hard', 'Not today'];

// A day's note is plain text: one "Label: a, b" line for each row used (taps, a time, a few words), then the words.
export const write = (taps, on, words, val = new Map()) => [...taps.map((t) => [t.label, t.kind && t.kind !== 'taps' ? val.get(t.label) || '' : t.options.filter((o) => on.has(`${t.label}|${o}`)).join(', ')]).filter(([, v]) => v).map(([l, v]) => `${l}: ${v}`), words.trim()].filter(Boolean).join('\n');
export function read(taps, text = '') {
  const on = new Set(), val = new Map(), words = [];
  for (const line of text.split('\n')) {
    const t = taps.find((x) => line.startsWith(`${x.label}: `)), said = t && line.slice(t.label.length + 2);
    if (t && !val.has(t.label) && (t.kind === 'words' || (t.kind === 'time' && mins(said) !== null))) { val.set(t.label, said); continue; }
    const picked = t && t.options.length && said.split(', ');
    if (picked && picked.every((o) => t.options.includes(o))) picked.forEach((o) => on.add(`${t.label}|${o}`)); else words.push(line);
  }
  return { on, val, words: words.join('\n').replace(NOTHING, '') };
}

// Two times in one group are a start and an end, across midnight: how long, and the bar of the last seven days (6 PM to noon).
const mins = (t) => { const m = /^([01]\d|2[0-3]):([0-5]\d)$/.exec(t || ''); return m ? +m[1] * 60 + +m[2] : null; };
function span(rows, val) {
  const [a, b] = rows.filter((t) => t.kind === 'time').map((t) => mins(val.get(t.label)));
  if (a == null || b == null) return null;
  const long = (b - a + 1440) % 1440, from = (a - 1080 + 1440) % 1440;
  if (!long || long > 960) return null; // a slip of the clock, not a night
  return { text: `${Math.floor(long / 60)} h${long % 60 ? ` ${long % 60} min` : ''}`, left: Math.min(100, from / 10.8), width: Math.max(0, Math.min(1080, from + long) - from) / 10.8 };
}
const groupsOf = (taps) => [...new Set(taps.map((t) => t.group).filter(Boolean))];

/** The last seven days, one line a day: the bar, a dot for each row marked "o", the words of each row marked "*". No totals, no score. */
function weekHtml(st) {
  const dots = st.taps.filter((t) => t.week === 'o' && t.options.length), said = st.taps.filter((t) => t.week === '*');
  const rows = [6, 5, 4, 3, 2, 1, 0].map((n) => {
    const date = ymd(n), { on, val } = read(st.taps, st.days.find((d) => d.date === date)?.ask), picked = (t) => t.options.filter((o) => on.has(`${t.label}|${o}`));
    const bar = groupsOf(st.taps).map((g) => span(st.taps.filter((t) => t.group === g), val)).find(Boolean);
    const dot = dots.map((t) => { const o = picked(t)[0], i = t.options.indexOf(o); return `<i class="gd__dot" ${o ? `data-is="${i === 0 ? 'full' : i === t.options.length - 1 ? 'low' : 'half'}"` : ''} role="img" aria-label="${esc(t.label)}: ${esc(o || 'not noted')}"></i>`; }).join('');
    const words = said.map((t) => [t, t.kind === 'taps' ? picked(t).join(', ') : val.get(t.label)]).filter(([, v]) => v).map(([t, v]) => (t.group ? `${t.label}: ${v}` : v)).join(' · ');
    return `<li><b>${new Date(`${date}T12:00`).toLocaleDateString('en-IN', { weekday: 'short' })}</b><span class="gd__bar">${bar ? `<i style="left:${bar.left.toFixed(1)}%;width:${bar.width.toFixed(1)}%"></i>` : ''}</span><span class="gd__long">${bar?.text || ''}</span><span class="gd__dots">${dot}</span>${words ? `<span class="gd__said">${esc(words)}</span>` : ''}</li>`;
  }).join('');
  const o = dots[0]?.options;
  return `<ol class="gd__seven">${rows}</ol><p class="t-footnote t-2">The bar runs from 6 in the evening to noon.${o ? ` Dots, in order: ${esc(dots.map((t) => t.label).join(', '))}. <i class="gd__dot" data-is="full"></i> ${esc(o[0])} <i class="gd__dot" data-is="half"></i> ${esc(o.slice(1, -1).join(', '))} <i class="gd__dot" data-is="low"></i> ${esc(o.at(-1))}` : ''}</p>`;
}

// The first answers are plain text too: a pasted note, then "## Label" and the answer for each question answered.
const writeStart = (qs, note, answers) => [note.trim(), ...qs.map((q, i) => (answers[i].trim() ? `## ${q.label}\n${answers[i].trim()}` : ''))].filter(Boolean).join('\n\n');
function readStart(qs, text = '') {
  const got = new Map(), note = [];
  let into = note;
  for (const line of text.split('\n')) { const q = qs.find((x) => line === `## ${x.label}`); if (q) got.set(q.label, into = []); else into.push(line); }
  return { note: note.join('\n').trim(), answers: qs.map((q) => (got.get(q.label) || []).join('\n').trim()) };
}
const startCard = (st) => {
  const { note, answers } = readStart(st.questions, st.start?.ask);
  return `<details class="card gd__start" ${st.start ? '' : 'open'}><summary class="gd__q">${st.start ? esc(st.startTitle) : 'Before you begin'}</summary><form id="gd-start">
    <p>${st.start ? 'Change or add anything. The next plan is made from it.' : 'Tell what you know so far, and the plan starts from there. Paste a note you already have, or answer any of these in a few words. Skip what you like.'}</p>
    <label class="req__label" for="gd-note">Paste a note you already have</label><textarea id="gd-note" class="req__note" rows="4" maxlength="14000">${esc(note)}</textarea>
    ${st.questions.map((q, i) => `<label class="req__label" for="gd-q${i}"><b>${esc(q.label)}.</b> ${esc(q.text)}</label><textarea id="gd-q${i}" data-q class="req__note" rows="2" maxlength="800">${esc(answers[i])}</textarea>`).join('')}
    <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button></div><p class="t-footnote t-2 mt-2">Leave names out.</p></form></details>`;
};

// Today, one small thing at a time: the first activity not yet marked is open; a tap on how it went saves, folds it and opens
// the next. Yesterday can still be filled in, on the plan it had.
function mountDay(box, st, renderMarkdown, again) {
  let date = ymd();
  // the weekly check comes a week after the start and a week after the last one, and stays until it is done
  const since = (iso) => (Date.now() - new Date(iso)) / 864e5;
  const weekly = st.check.length && st.start && since(st.start.created_at) >= 7 && !(st.weeks[0] && since(st.weeks[0].date) < 7);
  const show = async () => {
    const plan = planFor(st, date), old = st.days.find((d) => d.date === date), isToday = date === ymd(), when = date;
    const taps = [...plan.acts.map((a) => ({ label: a.name, options: WENT, one: true })), ...st.taps];
    const now = read(taps, old?.ask), on = now.on, val = now.val, checked = new Set();
    const went = (n) => WENT.find((o) => on.has(`${n}|${o}`)) || '';
    const chips = (t) => `<div class="chips" role="group" aria-label="${esc(t.label)}">${t.options.map((o) => `<button class="chip" type="button" data-tap="${esc(`${t.label}|${o}`)}" aria-pressed="${on.has(`${t.label}|${o}`)}">${esc(o)}</button>`).join('')}</div>`;
    const first = plan.acts.findIndex((a) => !went(a.name));
    const groups = groupsOf(st.taps), rowsIn = (g) => st.taps.filter((t) => t.group === g);
    const row = (t) => (t.kind === 'taps' ? `<div class="gd__taps"><p>${esc(t.label)}</p>${chips(t)}</div>`
      : `<label class="gd__taps ${t.kind === 'time' ? 'gd__time' : ''}"><p>${esc(t.label)}</p><input class="req__note" data-val="${esc(t.label)}" ${t.kind === 'time' ? 'type="time"' : 'type="text" maxlength="200" autocomplete="off"'} value="${esc(val.get(t.label) || '')}"></label>`);
    const noted = (g) => { const n = rowsIn(g).filter((t) => (t.kind === 'taps' ? t.options.some((o) => on.has(`${t.label}|${o}`)) : val.get(t.label))).length; return [span(rowsIn(g), val)?.text, n ? `${n} of ${rowsIn(g).length} noted` : ''].filter(Boolean).join(' · '); };
    box.innerHTML = `<div class="gd__dayhead"><h2 class="gd__h">${dated(date)}</h2><div class="chips" role="group" aria-label="Which day">${['Today', 'Yesterday'].map((n, i) => `<button class="chip" type="button" data-date="${ymd(i)}" aria-pressed="${date === ymd(i)}">${n}</button>`).join('')}</div></div>
      ${isToday && !st.start && st.questions.length ? startCard(st) : ''}
      <div class="gd__intro" data-intro></div>
      ${isToday && plan.acts.some((a) => a.toy) ? `<a class="gd__play" href="#/guide/play"><svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="28" fill="#FFD36B"/><g fill="none" stroke="#3A2A10" stroke-width="3" stroke-linecap="round"><path d="M21 27v.1M39 27v.1" stroke-width="6"/><path d="M22 36q8 8 16 0"/></g></svg><span><b>${first < 0 ? 'Played for today' : first ? 'Play the next one' : "Play today's games"}</b><small>Together, one at a time. The picture says the words.</small></span></a>` : ''}
      ${plan.acts.map((a, i) => `<details class="card gd__act" data-act="${i}" ${i === first ? 'open' : ''}><summary><span class="gd__num">${went(a.name) ? icon('check', { size: 18 }) : i + 1}</span><span><b>${esc(a.name)}</b><span class="gd__went">${esc(went(a.name))}</span></span></summary><div data-how></div><p class="gd__ask-went">How did it go?</p>${chips(taps[i])}</details>`).join('')}
      ${groups.map((g, i) => `<details class="card gd__act gd__group" data-group="${i}"><summary><span><b>${esc(g)}</b><span class="gd__went">${esc(noted(g))}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</summary><div data-note></div>${rowsIn(g).map(row).join('')}</details>`).join('')}
      <form class="card gd__day" id="gd-day"><h3 class="gd__h">The day</h3>
        ${rowsIn('').map(row).join('')}
        <label class="req__label t-footnote" for="gd-words">One line about the day</label>
        <textarea id="gd-words" class="req__note" rows="2" maxlength="1500"></textarea>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button><span class="t-footnote t-2" data-saved role="status">${old ? 'Saved. You can add to it.' : ''}</span></div>
        <p class="t-footnote t-2 mt-2">Taps save by themselves. Each night at 2 the coming days are planned from this. A missed or hard day is fine.</p></form>
      ${isToday && weekly ? `<form class="card gd__week" id="gd-week"><h3 class="gd__h">A short check, once a week</h3><p>Next to how it was at the start, how is it now? <b>Same is fine.</b> Change comes slowly and unevenly.</p>
        ${st.check.map((t) => `<div class="gd__taps"><p>${esc(t.label)}</p>${chips(t)}</div>`).join('')}
        <label class="req__label t-footnote" for="gd-week-words">One line, if you like</label><textarea id="gd-week-words" class="req__note" rows="2" maxlength="800"></textarea>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save the check</button></div></form>` : ''}
      ${st.taps.some((t) => t.week) ? `<details class="card gd__days"><summary class="gd__q">The last seven days</summary><div data-seven>${weekHtml(st)}</div></details>` : ''}
      ${st.days.length ? `<details class="card gd__days"><summary class="gd__q">Days before (${st.days.length})</summary>${[...st.days, ...st.weeks.map((w) => ({ ...w, week: true }))].sort((a, b) => b.date.localeCompare(a.date)).map((d) => `<div class="gd__past"><b>${day(d.date)}${d.week ? ' · weekly check' : ''}</b><p>${esc(d.ask)}</p></div>`).join('')}</details>` : ''}
      ${isToday && st.start && st.questions.length ? startCard(st) : ''}`;
    const words = box.querySelector('#gd-words'), saved = box.querySelector('[data-saved]');
    words.value = now.words;
    const save = async () => {
      const text = write(taps, on, words.value, val) || NOTHING;
      groups.forEach((g, i) => { box.querySelector(`[data-group="${i}"] .gd__went`).textContent = noted(g); });
      saved.textContent = 'Saving…';
      try {
        await saveNote(`day:${when}`, text);
        const row = st.days.find((d) => d.date === when);
        if (row) row.ask = text; else st.days = [{ date: when, ask: text, body: '' }, ...st.days].sort((a, b) => b.date.localeCompare(a.date));
        saved.textContent = 'Saved';
        const seven = box.querySelector('[data-seven]'); if (seven) seven.innerHTML = weekHtml(st);
        return true;
      } catch (err) { saved.textContent = 'Not saved. Try again.'; toast(errText(err)); return false; }
    };
    box.onclick = ({ target }) => {
      const b = target.closest('.chip'); if (!b) return;
      if (b.dataset.date) { if (b.dataset.date !== date) { date = b.dataset.date; show(); } return; }
      const k = b.dataset.tap, week = b.closest('#gd-week'), t = [...(week ? st.check.map((x) => ({ ...x, one: true })) : taps)].find((x) => k.startsWith(`${x.label}|`)), on = week ? checked : now.on, was = on.has(k);
      if (t.one) for (const o of t.options) on.delete(`${t.label}|${o}`);
      if (was) on.delete(k); else on.add(k);
      for (const c of b.parentElement.children) c.setAttribute('aria-pressed', on.has(c.dataset.tap));
      const act = b.closest('[data-act]');
      if (act) {
        const i = +act.dataset.act;
        act.querySelector('.gd__num').innerHTML = was ? i + 1 : icon('check', { size: 18 });
        act.querySelector('.gd__went').textContent = went(t.label);
        if (!was) {
          act.open = false;
          const after = plan.acts.findIndex((a) => !went(a.name));
          if (after >= 0) box.querySelector(`[data-act="${after}"]`).open = true;
        }
      }
      haptic('success'); if (!week) save();
    };
    for (const x of box.querySelectorAll('[data-val]')) x.onchange = () => { val.set(x.dataset.val, x.value.trim()); save(); };
    words.oninput = () => { saved.textContent = 'Not saved yet'; };
    words.onchange = save;
    box.querySelector('#gd-day').onsubmit = async (e) => { e.preventDefault(); if (await save()) toast('Saved'); };
    const form = (sel, run) => box.querySelector(sel)?.addEventListener('submit', async (e) => {
      e.preventDefault();
      const f = e.target, b = f.querySelector('[type=submit]');
      b.disabled = true;
      try { if (await run(f)) { haptic('success'); toast('Saved'); again(); } } catch (err) { toast(errText(err)); }
      b.disabled = false;
    });
    form('#gd-start', async (f) => { const t = writeStart(st.questions, f.querySelector('#gd-note').value, [...f.querySelectorAll('[data-q]')].map((x) => x.value)); if (!t) { toast('Write or paste something first'); return false; } await saveNote('start', t); return true; });
    form('#gd-week', async (f) => { const t = write(st.check, checked, f.querySelector('textarea').value); if (!t) { toast('Tap at least one'); return false; } await saveNote(`week:${ymd()}`, t); return true; });
    if (plan.intro) box.querySelector('[data-intro]').replaceChildren(await renderMarkdown(plan.intro, { eager: true }));
    for (const [i, g] of groups.entries()) if (plan.notes[g]) { const note = await renderMarkdown(plan.notes[g], { eager: true }); if (when === date) box.querySelector(`[data-group="${i}"] [data-note]`)?.replaceChildren(note); }
    for (const [i, a] of plan.acts.entries()) { const how = await renderMarkdown(a.body, { eager: true }); if (when === date) box.querySelector(`[data-act="${i}"] [data-how]`)?.replaceChildren(how); }
  };
  return show();
}

export async function guide(route) {
  if (route.sub === 'play') return (await import('./guide-play.js')).guidePlay();
  const mine = canSee();
  if (!mine && !(await mayRead())) return { ...gone(''), back: '#/home' };
  const st = await load();
  if (st.missing) return { title: guideName(), largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
    html: html`${largeTitle(guideName(), { eyebrow: 'Only you see this' })}<div class="notice notice--warn">${raw(icon('alert'))}<div><strong>One database step first.</strong> Run the private guide setup file in the Supabase SQL editor; then the guide opens here.</div></div>` };
  const daily = mine || st.helper;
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
      ${home && daily ? raw('<section class="gd__today" data-today aria-label="Today"></section>') : ''}${raw(art)}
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
      ${home ? html`<details class="card gd__readers"><summary class="gd__q">Who else can open this</summary><div data-readers class="mt-3"><p class="t-footnote t-2">Loading…</p></div></details>` : ''}` : ''}</div>`,
    async mount(el) {
      const again = () => window.dispatchEvent(new HashChangeEvent('hashchange'));
      const today = el.querySelector('[data-today]');
      if (today) await mountDay(today, st, renderMarkdown, again);
      if (p?.body) el.querySelector('[data-body]').replaceChildren(await renderMarkdown(p.body, { eager: true }));
      if (!mine) return;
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
          box.innerHTML = `<p class="t-footnote t-2"><b>Reads the pages</b>: the pages only. <b>Daily helper</b>: also Today and the days' notes, and saves them. Nobody but you sees what you ask here, or the answers.</p>${r.members.map((m) => `<label class="gd__reader"><span>${esc(m.nickname)}</span><select data-id="${esc(m.id)}">${[['', 'No'], ['read', 'Reads the pages'], ['help', 'Daily helper']].map(([v, n]) => `<option value="${v}" ${m.may === v ? 'selected' : ''}>${n}</option>`).join('')}</select></label>`).join('') || '<p>No approved members yet.</p>'}`;
          for (const x of box.querySelectorAll('select')) x.dataset.was = x.value;
        } catch (err) { box.textContent = errText(err); }
        box.addEventListener('change', async ({ target: t }) => {
          t.disabled = true;
          try { await setReader(t.dataset.id, t.value); t.dataset.was = t.value; toast({ '': 'Can no longer open it', read: 'Can read the pages now', help: 'Is the daily helper now' }[t.value]); } catch (err) { t.value = t.dataset.was; toast(errText(err)); }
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
