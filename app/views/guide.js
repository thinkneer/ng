// #/guide opens on things to do for the admin and the daily helper the admin picks (Niyaz, 29 Dec 2026: "opening starts tasks",
// like the gym app): today's activities with one Start button, then the week. Notes have pages of their own:
//   play (guide-play.js) · day-<date> one day's plan · log[-<group>] the day's notes · notes the first questions
//   cards-<page> the picture cards (guide-cards.js)
//   sheet-<n> a sheet of taps · summary all of it on a page to print (guide-sheets.js)
//   pages = the pages by section and the admin's own questions; for a plain reader this is the front page.
// #/guide/<slug> = one page. Every word comes from Supabase (app/guide.js); this file only lays it out.
import { html, raw, icon, esc, largeTitle, emptyState, toast, haptic, ensureCss } from '../ui.js';
import { store } from '../store.js';
import { errText } from '../db.js';
import { canSee, mayRead, load, ask, remove, readers, setReader, saveNote, planFor, guideName, howTo, logoFor, isMoment } from '../guide.js';

const gone = (text) => ({ title: 'Not found', tab: 'home', back: '#/guide', html: emptyState({ icon: 'alert', title: 'Page not found', text }) });
const dated = (d) => new Date(`${d}T12:00`).toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'short' });
const day = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
export const ymd = (back = 0) => { const d = new Date(Date.now() - 4 * 3600e3); d.setDate(d.getDate() - back); // a day ends at 4 AM: a note after midnight still belongs to it
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

export const NOTHING = 'Nothing noted.'; // a day whose taps were all taken back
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
export const mins = (t) => { const m = /^([01]\d|2[0-3]):([0-5]\d)$/.exec(t || ''); return m ? +m[1] * 60 + +m[2] : null; };
export function span(rows, val) {
  const [a, b] = rows.filter((t) => t.kind === 'time').map((t) => mins(val.get(t.label)));
  if (a == null || b == null) return null;
  const long = (b - a + 1440) % 1440, from = (a - 1080 + 1440) % 1440;
  if (!long || long > 960) return null; // a slip of the clock, not a night
  return { long, text: `${Math.floor(long / 60)} h${long % 60 ? ` ${long % 60} min` : ''}`, left: Math.min(100, from / 10.8), width: Math.max(0, Math.min(1080, from + long) - from) / 10.8 };
}
export const groupsOf = (taps) => [...new Set(taps.map((t) => t.group).filter(Boolean))];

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
export const writeStart = (qs, note, answers) => [note.trim(), ...qs.map((q, i) => (answers[i].trim() ? `## ${q.label}\n${answers[i].trim()}` : ''))].filter(Boolean).join('\n\n');
export function readStart(qs, text = '') {
  const got = new Map(), note = [];
  let into = note;
  for (const line of text.split('\n')) { const q = qs.find((x) => line === `## ${x.label}`); if (q) got.set(q.label, into = []); else into.push(line); }
  return { note: note.join('\n').trim(), answers: qs.map((q) => (got.get(q.label) || []).join('\n').trim()) };
}
/** The questions, then the rows of the sheets: all of them are answered in the one row 'start'. */
export const everyRow = (st) => [...st.questions, ...st.sheets.flatMap((s) => s.rows)];
const startCard = (st) => {
  const { note, answers } = readStart(everyRow(st), st.start?.ask);
  return `<div class="card gd__start"><form id="gd-start">
    <p>${st.start ? 'Change or add anything. The next plan is made from it.' : 'Tell what you know so far, and the plan starts from there. Paste a note you already have, or answer any of these in a few words. Skip what you like.'}</p>
    <label class="req__label" for="gd-note">Paste a note you already have</label><textarea id="gd-note" class="req__note" rows="4" maxlength="14000">${esc(note)}</textarea>
    ${st.questions.map((q, i) => `<label class="req__label" for="gd-q${i}"><b>${esc(q.label)}.</b> ${esc(q.text)}</label><textarea id="gd-q${i}" data-q class="req__note" rows="2" maxlength="800">${esc(answers[i])}</textarea>`).join('')}
    <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button></div><p class="t-footnote t-2 mt-2">Leave names out.</p></form></div>`;
};

// A day's notes: the groups, a line about the day, how each task went. Yesterday can still be filled in, on the plan it had.
function mountDay(box, st, renderMarkdown, again, openGroup) {
  let date = ymd();
  const weekly = weeklyDue(st);
  const show = async () => {
    const plan = planFor(st, date), old = st.days.find((d) => d.date === date), isToday = date === ymd(), when = date;
    const taps = [...plan.acts.map((a) => ({ label: a.name, options: WENT, one: true })), ...st.taps];
    const now = read(taps, old?.ask), on = now.on, val = now.val, checked = new Set();
    const went = (n) => WENT.find((o) => on.has(`${n}|${o}`)) || '';
    const chips = (t) => `<div class="chips" role="group" aria-label="${esc(t.label)}">${t.options.map((o) => `<button class="chip" type="button" data-tap="${esc(`${t.label}|${o}`)}" aria-pressed="${on.has(`${t.label}|${o}`)}">${esc(o)}</button>`).join('')}</div>`;
    const groups = groupsOf(st.taps), rowsIn = (g) => st.taps.filter((t) => t.group === g);
    const row = (t) => (t.kind === 'taps' ? `<div class="gd__taps"><p>${esc(t.label)}</p>${chips(t)}</div>`
      : `<label class="gd__taps ${t.kind === 'time' ? 'gd__time' : ''}"><p>${esc(t.label)}</p><input class="req__note" data-val="${esc(t.label)}" ${t.kind === 'time' ? 'type="time"' : 'type="text" maxlength="200" autocomplete="off"'} value="${esc(val.get(t.label) || '')}"></label>`);
    const noted = (g) => { if (isMoment(rowsIn(g))) return rowsIn(g).some((t) => (t.kind === 'taps' ? t.options.some((o) => on.has(`${t.label}|${o}`)) : val.get(t.label))) ? 'Noted' : 'Only if there was one'; const n = rowsIn(g).filter((t) => (t.kind === 'taps' ? t.options.some((o) => on.has(`${t.label}|${o}`)) : val.get(t.label))).length; return [span(rowsIn(g), val)?.text, n ? `${n} of ${rowsIn(g).length} noted` : ''].filter(Boolean).join(' · '); };
    box.innerHTML = `<div class="gd__dayhead"><h2 class="gd__h">${dated(date)}</h2><div class="chips" role="group" aria-label="Which day">${['Today', 'Yesterday'].map((n, i) => `<button class="chip" type="button" data-date="${ymd(i)}" aria-pressed="${date === ymd(i)}">${n}</button>`).join('')}</div></div>
      ${isToday && weekly ? `<form class="card gd__week" id="gd-week"><h3 class="gd__h">A short check, once a week</h3><p>Next to how it was at the start, how is it now? <b>Same is fine.</b> Change comes slowly and unevenly.</p>
        ${st.check.map((t) => `<div class="gd__taps"><p>${esc(t.label)}</p>${chips(t)}</div>`).join('')}
        <label class="req__label t-footnote" for="gd-week-words">One line, if you like</label><textarea id="gd-week-words" class="req__note" rows="2" maxlength="800"></textarea>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save the check</button></div></form>` : ''}
      ${groups.map((g, i) => `<details class="card gd__act gd__group" data-group="${i}" ${String(i) === openGroup ? 'open' : ''}><summary><span><b>${esc(g)}</b><span class="gd__went">${esc(noted(g))}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</summary><div data-note></div>${rowsIn(g).map(row).join('')}</details>`).join('')}
      <form class="card gd__day" id="gd-day"><h3 class="gd__h">The day</h3>
        ${rowsIn('').map(row).join('')}
        <label class="req__label t-footnote" for="gd-words">One line about the day</label>
        <textarea id="gd-words" class="req__note" rows="2" maxlength="1500"></textarea>
        <div class="row mt-3"><button class="btn btn--unit btn--sm" type="submit">Save</button><span class="t-footnote t-2" data-saved role="status">${old?.unsaved ? 'Not saved yet. Tap Save.' : old ? 'Saved. You can add to it.' : ''}</span></div>
        <p class="t-footnote t-2 mt-2">Taps save by themselves. Each night at 2 the coming days are planned from this. A missed or hard day is fine.</p></form>
      <h3 class="gd__h gd__sub">How the tasks went</h3>
      ${plan.acts.map((a, i) => `<details class="card gd__act" data-act="${i}"><summary><span class="gd__num">${went(a.name) ? icon('check', { size: 18 }) : i + 1}</span><span><b>${esc(a.name)}</b><span class="gd__went">${esc(went(a.name))}</span></span></summary><div data-how></div><p class="gd__ask-went">How did it go?</p>${chips(taps[i])}</details>`).join('')}
      ${st.taps.some((t) => t.week) ? `<details class="card gd__days"><summary class="gd__q">The last seven days</summary><div data-seven>${weekHtml(st)}</div></details>` : ''}
      ${st.days.length ? `<details class="card gd__days"><summary class="gd__q">Days before (${st.days.length})</summary>${[...st.days, ...st.weeks.map((w) => ({ ...w, week: true }))].sort((a, b) => b.date.localeCompare(a.date)).map((d) => `<div class="gd__past"><b>${day(d.date)}${d.week ? ' · weekly check' : ''}</b><p>${esc(d.ask)}</p></div>`).join('')}</details>` : ''}`;
    const words = box.querySelector('#gd-words'), saved = box.querySelector('[data-saved]');
    words.value = now.words;
    const save = async () => {
      const text = write(taps, on, words.value, val) || NOTHING;
      groups.forEach((g, i) => { box.querySelector(`[data-group="${i}"] .gd__went`).textContent = noted(g); });
      saved.textContent = 'Saving…';
      let row = st.days.find((d) => d.date === when); // at once: the other day and back again, while it is still being saved, must show it
      if (!row) { row = { date: when, body: '' }; st.days = [row, ...st.days].sort((a, b) => b.date.localeCompare(a.date)); }
      row.ask = text; row.unsaved = true;
      try {
        await saveNote(`day:${when}`, text);
        if (row.ask === text) row.unsaved = false;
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
        if (!was) act.open = false;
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
    form('#gd-week', async (f) => { const t = write(st.check, checked, f.querySelector('textarea').value); if (!t) { toast('Tap at least one'); return false; } await saveNote(`week:${ymd()}`, t); return true; });
    for (const [i, g] of groups.entries()) if (plan.notes[g]) { const note = await renderMarkdown(plan.notes[g], { eager: true }); if (when === date) box.querySelector(`[data-group="${i}"] [data-note]`)?.replaceChildren(note); }
    for (const [i, a] of plan.acts.entries()) { const how = await renderMarkdown(a.body, { eager: true }); if (when === date) box.querySelector(`[data-act="${i}"] [data-how]`)?.replaceChildren(how); }
    if (when === date) await addHow(box, plan.acts, renderMarkdown, () => when === date);
  };
  return show().then(() => { if (openGroup) box.querySelector(`[data-group="${openGroup}"]`)?.scrollIntoView({ block: 'start' }); });
}

// The weekly check comes a week after the start and a week after the last one, and stays until it is done.
const since = (iso) => (Date.now() - new Date(iso)) / 864e5;
const weeklyDue = (st) => !!(st.check.length && st.start && since(st.start.created_at) >= 7 && !(st.weeks[0] && since(st.weeks[0].date) < 7));

const FACE = '<svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="28" fill="#FFD36B"/><g fill="none" stroke="#3A2A10" stroke-width="3" stroke-linecap="round"><path d="M21 27v.1M39 27v.1" stroke-width="6"/><path d="M22 36q8 8 16 0"/></g></svg>';
/** The day's own picture (kept with the guide), or the friend's face until it has one. */
const picture = (st, name) => { const art = logoFor(st, name); return art ? `<i class="gd__logo"><img alt="" src="data:image/svg+xml,${encodeURIComponent(art)}"></i>` : `<i>${FACE}</i>`; };
export const HUES = [265, 205, 160, 340, 190, 25, 290]; // one colour a day, Sunday first
const hueOf = (d) => HUES[new Date(`${d}T12:00`).getDay()];
const shift = (d, n) => { const x = new Date(`${d}T12:00`); x.setDate(x.getDate() + n); return `${x.getFullYear()}-${String(x.getMonth() + 1).padStart(2, '0')}-${String(x.getDate()).padStart(2, '0')}`; };
/** A day's plan with how it went: { plan, went(name), done, mins, name } */
function dayOf(st, date) {
  const plan = planFor(st, date), { on } = read(plan.acts.map((a) => ({ label: a.name, options: WENT })), st.days.find((d) => d.date === date)?.ask);
  const went = (n) => WENT.find((o) => on.has(`${n}|${o}`)) || '', mins = plan.acts.reduce((t, a) => t + a.mins, 0);
  return { plan, went, done: plan.acts.filter((a) => went(a.name)).length, mins, name: plan.title || plan.acts.map((a) => a.name)[0] || '' };
}
const size = ({ plan, mins }) => `${plan.acts.length} tasks${mins ? ` · ${mins} min` : ''}`;

const sheetLine = (st, s) => { const all = everyRow(st), { answers } = readStart(all, st.start?.ask), n = s.rows.filter((x) => answers[all.indexOf(x)]).length; return n ? `${n} of ${s.rows.length} noted` : 'A few taps, once'; };

/** The front page: today's activities and one button, what else to note, then Monday to Sunday. */
function homeHtml(st, mine, cards) {
  const today = ymd(), t = dayOf(st, today), n = t.plan.acts.length, all = n > 0 && t.done === n;
  const { on, val } = read(st.taps, st.days.find((d) => d.date === today)?.ask), used = (x) => (x.kind === 'taps' ? x.options.some((o) => on.has(`${x.label}|${o}`)) : val.get(x.label));
  const logs = groupsOf(st.taps).map((g, i) => { const rows = st.taps.filter((x) => x.group === g); return `<a class="gd__log" href="#/guide/log-${i}"><b>${esc(g)}</b><span>${isMoment(rows) ? (rows.some(used) ? 'Noted' : 'If any') : `${rows.filter(used).length}/${rows.length}`}</span></a>`; }).join('');
  const monday = shift(today, -((new Date(`${today}T12:00`).getDay() + 6) % 7));
  const week = [0, 1, 2, 3, 4, 5, 6].map((i) => shift(monday, i)).filter((d) => d === today || st.plans.some((p) => p.date === d)).map((d) => {
    const x = dayOf(st, d), when = new Date(`${d}T12:00`);
    return `<a class="gd__wk" href="#/guide/day-${d}" ${d === today ? 'aria-current="date"' : ''} style="--h:${hueOf(d)}"><span class="gd__date"><small>${when.toLocaleDateString('en-IN', { weekday: 'short' })}</small>${when.getDate()}</span>${picture(st, x.name)}<span class="gd__wkt"><b>${esc(x.name)}</b><small>${x.done ? `${x.done} of ${x.plan.acts.length} done` : size(x)}</small></span>${d === today ? '<em>Today</em>' : ''}${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  }).join('');
  const link = (to, title, sub) => `<a class="list__item" href="#/guide/${to}"><span class="list__body"><span class="list__title">${esc(title)}</span><span class="list__sub">${esc(sub)}</span></span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`;
  return `<p class="gd__label">Today · ${dated(today)}</p>
    <section class="gd__hero" style="--h:${hueOf(today)}"><div class="gd__herotop">${picture(st, t.name)}<div><h2>${esc(t.name)}</h2><p>${all ? 'All done for today' : t.done ? `${t.done} of ${n} done` : size(t)}</p></div></div>
      ${n ? `<a class="gd__startbtn" href="#/guide/play">${all ? 'See your stars' : t.done ? 'Carry on' : 'Start'}</a>` : ''}
      ${logs ? `<div class="gd__logs">${logs}</div>` : ''}</section>
    ${cards ? `<p class="gd__label">Cards, songs, stories</p>${cards}` : ''}
    ${weeklyDue(st) ? `<div class="list mt-3">${link('log', 'A short check, once a week', 'How is it now, next to the start?')}</div>` : ''}
    <p class="gd__label">This week</p>${week}
    <p class="gd__label">More</p><div class="list">${link('log', "The day's notes", 'One line about today, and the days before')}${st.questions.length ? link('notes', st.startTitle, st.start ? 'The plan is made from these' : 'Tell us a little, and the plan starts from there') : ''}${st.sheets.map((s, i) => link(`sheet-${i}`, s.name, sheetLine(st, s))).join('')}${st.sum ? link('summary', st.sum.title, st.sum.line) : ''}${link('pages', 'Learn', mine ? 'Short pages, and ask anything' : 'Short pages')}</div>`;
}

/** The bottom of an activity: a line drawing of how it is done, then a video. '' when there is none yet. */
export async function howNode(how, renderMarkdown) {
  const box = document.createElement('div');
  if (!how) return box;
  box.className = 'gd__see';
  if (how.art) { const { cleanSvg } = await import('../markdown.js'); box.innerHTML = `<div class="gd__draw">${await cleanSvg(how.art)}</div>`; }
  if (how.body.trim()) box.append(await renderMarkdown(how.body, { eager: true }));
  return box;
}
async function addHow(box, acts, renderMarkdown, still = () => true) {
  const how = await howTo(acts.map((a) => a.name));
  for (const [i, a] of acts.entries()) if (how[a.name]) { const node = await howNode(how[a.name], renderMarkdown); if (still()) box.querySelector(`[data-act="${i}"] [data-how]`)?.append(node); }
}

/** One day's plan, to read before it comes or look back at. */
async function mountPlan(box, st, date, renderMarkdown) {
  const x = dayOf(st, date), today = date === ymd();
  box.innerHTML = `<div data-intro class="gd__intro"></div>${today && x.plan.acts.length ? '<a class="gd__startbtn" href="#/guide/play">Start</a>' : ''}
    ${x.plan.acts.map((a, i) => `<details class="card gd__act" data-act="${i}"><summary><span class="gd__num">${x.went(a.name) ? icon('check', { size: 18 }) : i + 1}</span><span><b>${esc(a.name)}</b><span class="gd__went">${esc([x.went(a.name) || (a.mins ? `${a.mins} min` : ''), a.aim].filter(Boolean).join(' · '))}</span></span></summary><div data-how></div></details>`).join('')}
    ${Object.keys(x.plan.notes).map((g, i) => `<details class="card gd__act gd__group"><summary><b>${esc(g)}</b>${icon('chevronRight', { class: 'chev', size: 20 })}</summary><div data-note="${i}"></div></details>`).join('')}`;
  box.querySelector('[data-intro]').replaceChildren(await renderMarkdown(x.plan.intro, { eager: true }));
  for (const [i, a] of x.plan.acts.entries()) box.querySelector(`[data-act="${i}"] [data-how]`).replaceChildren(await renderMarkdown(a.body, { eager: true }));
  for (const [i, t] of Object.values(x.plan.notes).entries()) box.querySelector(`[data-note="${i}"]`).replaceChildren(await renderMarkdown(t, { eager: true }));
  await addHow(box, x.plan.acts, renderMarkdown);
}

/** The pages that are about the days, for the admin and the helper. */
function dailyView(route, st, mine, renderMarkdown, cards) {
  const sub = route.sub || '', shown = (title, eyebrow, inner, mount, home) => ({ title, largeTitle: true, tab: 'home', back: home ? '#/home' : '#/guide', backLabel: home ? 'Home' : guideName(), html: html`<div class="gd">${largeTitle(title, { eyebrow })}<section class="gd__today" data-today>${raw(inner)}</section></div>`, mount: (el) => mount?.(el.querySelector('[data-today]')) });
  if (!sub) return shown(guideName(), '', homeHtml(st, mine, cards), null, true);
  const again = () => window.dispatchEvent(new HashChangeEvent('hashchange'));
  const log = sub.match(/^log(?:-(\d+))?$/), date = sub.match(/^day-(\d{4}-\d\d-\d\d)$/)?.[1];
  if (log) return shown("The day's notes", '', '', (box) => mountDay(box, st, renderMarkdown, again, log[1]));
  if (date && !Number.isNaN(+new Date(`${date}T12:00`))) return shown(dayOf(st, date).name || dated(date), dated(date), '', (box) => mountPlan(box, st, date, renderMarkdown));
  if (sub === 'notes') return shown(st.startTitle, '', startCard(st), (box) => {
    box.querySelector('#gd-start').onsubmit = async (e) => {
      e.preventDefault();
      const f = e.target, b = f.querySelector('[type=submit]'), all = everyRow(st), kept = readStart(all, st.start?.ask).answers, t = writeStart(all, f.querySelector('#gd-note').value, [...[...f.querySelectorAll('[data-q]')].map((x) => x.value), ...kept.slice(st.questions.length)]);
      if (!t) { toast('Write or paste something first'); return; }
      b.disabled = true;
      try { await saveNote('start', t); haptic('success'); toast('Saved'); location.hash = '#/guide'; } catch (err) { toast(errText(err)); b.disabled = false; }
    };
  });
  return null;
}

/** The doors to the picture cards, '' when there are none: they are kept on the phone, so they open without the internet too. */
async function doors() {
  store.set('guide.back', undefined);
  try { const [{ loadDeck, loadOwn, staleDeck }, { cardDoors }] = await Promise.all([import('../deck.js'), import('./guide-cards.js'), ensureCss('styles/deck.css')]); staleDeck(); await loadOwn(); return cardDoors(await loadDeck()); } catch { return ''; }
}
/** The front page when the day cannot be fetched. */
const noNet = (cards) => ({ title: guideName(), largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
  html: html`<div class="gd">${largeTitle(guideName(), { eyebrow: '' })}<div class="notice">${raw(icon('wifiOff'))}<div><strong>No connection just now.</strong> Today's tasks and notes need it. The cards work without it.</div></div>${raw(cards)}<p class="mt-3"><button class="btn btn--sm" type="button" data-retry>Try again</button></p></div>`,
  mount: (el) => { el.querySelector('[data-retry]').onclick = () => window.dispatchEvent(new HashChangeEvent('hashchange')); } });

// A phone keeps the app open overnight: when it is looked at again on another day, the page about today is made anew (not over a line still being typed).
let shownOn = '';
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState !== 'visible' || !shownOn || shownOn === ymd() || !/^#\/guide(\/(play|log(-\d+)?|cards-day))?$/.test(location.hash)) return;
  if (/^Not saved/.test(document.querySelector('.gd [data-saved]')?.textContent || '')) return;
  window.dispatchEvent(new HashChangeEvent('hashchange'));
});

export async function guide(route) {
  shownOn = ymd();
  if (route.sub === 'play') return (await import('./guide-play.js')).guidePlay();
  if (/^cards-/.test(route.sub || '')) return (await import('./guide-cards.js')).guideCards(route.sub.slice(6));
  const mine = canSee();
  if (!navigator.onLine && store.get('session', null)?.db) { const c = route.sub ? '' : await doors(); if (c) return noNet(c); throw new Error('offline'); }
  if (!mine && !(await mayRead())) return { ...gone(''), back: '#/home' };
  let st;
  try { st = await load(); } catch (err) { const c = route.sub ? '' : await doors(); if (c) return noNet(c); throw new Error(errText(err)); }
  if (st.missing) return { title: guideName(), largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
    html: html`${largeTitle(guideName(), { eyebrow: 'Only you see this' })}<div class="notice notice--warn">${raw(icon('alert'))}<div><strong>One database step first.</strong> Run the private guide setup file in the Supabase SQL editor; then the guide opens here.</div></div>` };
  const daily = mine || st.helper;
  if (daily && /^(sheet-\d+|summary)$/.test(route.sub || '')) { const v = (await import('./guide-sheets.js')).guideSheets(route.sub, st); return v || gone(''); }
  const { renderMarkdown, cleanSvg } = await import('../markdown.js');
  let cards = '';
  if (daily && !route.sub) cards = await doors(); // the page does not fail for them
  if (daily) { const v = dailyView(route, st, mine, renderMarkdown, cards); if (v) return v; }
  if (route.sub === 'pages' && !daily) return gone('');
  const slug = !route.sub || route.sub === 'pages' ? 'home' : route.sub, p = st.pages.find((x) => x.slug === slug);
  if (!p && slug !== 'home') return gone('This page is not in your guide.');
  const home = slug === 'home', art = p?.art ? `<div class="gd__art">${await cleanSvg(p.art)}</div>` : '';
  const sections = home ? [...new Set(st.pages.filter((x) => x.slug !== 'home').map((x) => x.section))].map((n) => [n, st.pages.filter((x) => x.slug !== 'home' && x.section === n)]) : [];
  const list = ([name, pages]) => `<h2 class="gd__h">${esc(name)}</h2><div class="list">${pages.map((x) => `<a class="list__item" href="#/guide/${esc(x.slug)}"><span class="list__body"><span class="list__title">${esc(x.title)}</span>${x.line ? `<span class="list__sub">${esc(x.line)}</span>` : ''}</span>${icon('chevronRight', { class: 'chev', size: 20 })}</a>`).join('')}</div>`;
  const asked = home ? st.asks : st.asks.filter((a) => a.about === slug);
  return {
    title: home ? guideName() : p.title, largeTitle: true, tab: 'home', back: home ? (daily ? '#/guide' : '#/home') : daily ? '#/guide/pages' : '#/guide', backLabel: home && !daily ? 'Home' : home ? guideName() : 'Learn',
    html: html`<div class="gd">${largeTitle(home ? guideName() : p.title, { eyebrow: home ? (mine ? 'Private' : 'Shared with you · please keep it private') : p.section })}
      ${raw(art)}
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
