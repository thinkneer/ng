// Two pages of the private guide, for the admin and the helper:
//   #/guide/sheet-<n>  a sheet of taps that is filled in once and changed when something changes, with one thing to try for each answer
//   #/guide/summary    what was noted, on a page to print, to save as a PDF or to share as text. Made on this phone from the notes; sent nowhere by itself.
// Every word but the plainest comes from the database (app/guide.js). Counts only: no score, no percentage, no judgement.
import { raw, icon, esc, html, largeTitle, toast, haptic } from '../ui.js';
import { errText } from '../db.js';
import { saveNote, planFor, guideName, isMoment } from '../guide.js';
import { ymd, read, span, mins, groupsOf, readStart, writeStart, everyRow, WENT, NOTHING } from './guide.js';

const page = (title, inner, mount) => ({ title, largeTitle: true, tab: 'home', back: '#/guide', backLabel: guideName(), html: html`<div class="gd">${largeTitle(title, { eyebrow: '' })}<section class="gd__today" data-box>${raw(inner)}</section></div>`, mount: (el) => mount(el.querySelector('[data-box]')) });
const short = (d) => new Date(`${d}T12:00`).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });

function sheet(st, s) {
  const all = everyRow(st), { note, answers } = readStart(all, st.start?.ask), at = (r) => all.indexOf(r);
  // the third option is the other way round from the first; the last one is both
  const tries = (r) => { const i = s.options.indexOf(answers[at(r)]); return (i === 0 ? [r.tries[0]] : i === 2 ? [r.tries[1]] : i === 3 ? r.tries : []).filter(Boolean); };
  const hint = (r) => tries(r).map((t) => `<p class="gd__try"><b>Try:</b> ${esc(t)}</p>`).join('');
  return page(s.name, `<p>${esc(s.intro)}</p>${s.rows.map((r, i) => `<div class="card" data-row="${i}"><h2 class="gd__h">${esc(r.label)}</h2><p class="t-2">${esc(r.text)}</p><div class="chips" role="group" aria-label="${esc(r.label)}">${s.options.map((o) => `<button class="chip" type="button" data-o="${esc(o)}" aria-pressed="${answers[at(r)] === o}">${esc(o)}</button>`).join('')}</div><div data-try role="status">${hint(r)}</div></div>`).join('')}<p class="t-footnote t-2" data-saved role="status">Taps save by themselves.</p>`, (box) => {
    const saved = box.querySelector('[data-saved]');
    box.onclick = async ({ target }) => {
      const b = target.closest('[data-o]'); if (!b) return;
      const card = b.closest('[data-row]'), r = s.rows[+card.dataset.row], i = at(r);
      answers[i] = answers[i] === b.dataset.o ? '' : b.dataset.o;
      for (const c of b.parentElement.children) c.setAttribute('aria-pressed', c.dataset.o === answers[i]);
      card.querySelector('[data-try]').innerHTML = hint(r);
      haptic('light'); saved.textContent = 'Saving…';
      try { await saveNote('start', writeStart(all, note, answers) || 'Nothing noted.'); saved.textContent = 'Saved. The next plan is made with it.'; } catch (err) { saved.textContent = 'Not saved. Tap it again.'; toast(errText(err)); }
    };
  });
}

// ---- the summary
const clock = (m) => { const d = new Date(2000, 0, 1, 0, ((m % 1440) + 1440) % 1440); return d.toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' }); };
const middle = (a) => [...a].sort((x, y) => x - y)[Math.floor((a.length - 1) / 2)];
const hours = (m) => `${Math.floor(m / 60)} h${m % 60 ? ` ${m % 60} min` : ''}`;
const many = (n) => (n === 1 ? '1 day' : `${n} days`);
const range = (list, show) => { const a = Math.min(...list), b = Math.max(...list); return a === b ? show(a) : `mostly about ${show(middle(list))} (${show(a)} to ${show(b)})`; };

/** What was noted from a date on: [{ title, rows: [[label, text]] , each: [text] }], empty parts left out. */
export function summaryOf(st, from, ownWords) {
  const labels = new Set(st.taps.map((t) => t.label));
  const days = st.days.filter((d) => d.date >= from && d.ask !== NOTHING).map((d) => ({ date: d.date, ...read(st.taps, d.ask) })).sort((a, b) => a.date.localeCompare(b.date));
  const picked = (d, t) => (t.kind === 'taps' ? t.options.filter((o) => d.on.has(`${t.label}|${o}`)) : [d.val.get(t.label)].filter(Boolean));
  const count = (t) => { const n = t.options.map((o) => [o, days.filter((d) => d.on.has(`${t.label}|${o}`)).length]).filter(([, k]) => k), noted = days.filter((d) => picked(d, t).length).length; return n.length ? `${n.map(([o, k]) => `${o} ${k}`).join(' · ')} (${many(noted)} noted)` : ''; };
  const parts = [];
  for (const g of [...groupsOf(st.taps), '']) {
    const rows = st.taps.filter((t) => t.group === g), out = [];
    if (g && isMoment(rows)) { // one by one: what came before, what happened, what followed
      const each = days.filter((d) => rows.some((t) => !t.week && picked(d, t).length)).map((d) => `${short(d.date)}. ${rows.map((t) => [t, picked(d, t)]).filter(([, v]) => v.length).map(([t, v]) => `${t.label}: ${t.kind === 'time' ? clock(mins(v[0])) : v.join(', ')}`).join('. ')}`);
      const sums = rows.filter((t) => t.week).map((t) => [t.label, count(t)]).filter(([, v]) => v).concat(rows.filter((t) => !t.one && t.kind === 'taps').map((t) => [t.label, t.options.map((o) => [o, days.filter((d) => d.on.has(`${t.label}|${o}`)).length]).filter(([, k]) => k > 1).sort((a, b) => b[1] - a[1]).map(([o, k]) => `${o} ${k} times`).join(' · ')]).filter(([, v]) => v));
      if (each.length || sums.length) parts.push({ title: g, rows: sums, each });
      continue;
    }
    const long = days.map((d) => span(rows, d.val)?.long).filter(Boolean);
    if (long.length) out.push(['How long', `${range(long, hours)}, ${many(long.length)} noted`]);
    for (const t of rows) {
      if (t.kind === 'taps') { const c = count(t); if (c) out.push([t.label, c]); continue; }
      const v = days.filter((d) => d.val.get(t.label)).map((d) => [d.date, d.val.get(t.label)]);
      if (!v.length) continue;
      if (t.kind === 'time') out.push([t.label, range(v.map(([, x]) => (mins(x) - 1080 + 1440) % 1440), (m) => clock(m + 1080))]); // evening first, so midnight does not split a night
      else if (ownWords) out.push([t.label, v.slice(-5).map(([d, x]) => `${short(d)}: ${x}`).join(' · ')]);
    }
    if (out.length) parts.push({ title: g || 'The days', rows: out });
  }
  const weeks = st.weeks.filter((w) => w.date >= from).slice(0, 4).reverse().map((w) => ({ date: w.date, ...read(st.check, w.ask) }));
  if (weeks.length) parts.unshift({ title: 'Next to the start', rows: st.check.map((t) => [t.label, weeks.map((w) => [w, picked(w, t)[0]]).filter(([, v]) => v).map(([w, v]) => `${short(w.date)}: ${v}`).join(' · ')]).filter(([, v]) => v) });
  const went = new Map();
  for (const d of st.days.filter((x) => x.date >= from)) for (const line of d.ask.split('\n')) { const i = line.lastIndexOf(': '), n = line.slice(0, i), o = line.slice(i + 2); if (i > 0 && WENT.includes(o) && !labels.has(n)) went.set(o, (went.get(o) || new Map()).set(n, (went.get(o)?.get(n) || 0) + 1)); }
  const tasks = WENT.slice(0, 3).filter((o) => went.has(o)).map((o) => [o, [...went.get(o)].sort((a, b) => b[1] - a[1]).slice(0, 8).map(([n, k]) => (k > 1 ? `${n} (${k})` : n)).join(' · ')]);
  if (tasks.length) parts.push({ title: 'What we played at home', rows: tasks });
  const all = everyRow(st), { answers } = readStart(all, st.start?.ask);
  for (const s of st.sheets) { const rows = s.rows.map((r) => [r.label, answers[all.indexOf(r)]]).filter(([, v]) => v); if (rows.length) parts.push({ title: s.name, rows }); }
  if (ownWords) {
    const said = days.map((d) => [d.date, d.words.split('\n').filter((l) => !WENT.some((o) => l.endsWith(`: ${o}`))).join(' ').trim()]).filter(([, w]) => w).slice(-8);
    if (said.length) parts.push({ title: 'In our words', rows: [], each: said.map(([d, w]) => `${short(d)}. ${w}`) });
  }
  return { parts, noted: days.length };
}

function summary(st) {
  let back = 14, words = true;
  return page(st.sum.title, '', async (box) => {
    const { renderMarkdown } = await import('../markdown.js');
    const ask = planFor(st, ymd()).notes[st.sum.title];
    const show = async () => {
      const from = ymd(back - 1), { parts, noted } = summaryOf(st, from, words);
      box.innerHTML = `<div class="gd__tools no-print"><div class="chips" role="group" aria-label="How far back">${[[14, '2 weeks'], [28, '4 weeks'], [91, '3 months']].map(([n, t]) => `<button class="chip" type="button" data-back="${n}" aria-pressed="${n === back}">${t}</button>`).join('')}<button class="chip" type="button" data-words aria-pressed="${words}">With our own words</button></div>
          <div class="row mt-3"><button class="btn btn--unit" type="button" data-print>${icon('print')} Print or save as PDF</button>${navigator.share ? '<button class="btn" type="button" data-share>Share as text</button>' : ''}</div>
          <p class="t-footnote t-2 mt-2">Made on this phone from your notes. Read it through before you give it to anyone.</p></div>
        <article class="gd__paper" data-paper><p class="gd__fill"><span>Name</span><i></i><span>Date</span><i></i></p>
          <p>${short(from)} to ${short(ymd())}. ${noted ? `Notes from ${many(noted)}, kept at home.` : 'Nothing is noted for these days yet.'}</p>
          <h2>To ask</h2><div data-ask></div><p class="gd__blank"></p><p class="gd__blank"></p>
          ${parts.map((p) => `<h2>${esc(p.title)}</h2>${p.rows.length ? `<dl>${p.rows.map(([a, b]) => `<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join('')}</dl>` : ''}${p.each ? `<ul>${p.each.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}`).join('')}
          <h2>What we are to do at home until the next visit</h2><p class="gd__blank"></p><p class="gd__blank"></p><p class="gd__blank"></p></article>`;
      if (ask) box.querySelector('[data-ask]').replaceChildren(await renderMarkdown(ask, { eager: true }));
    };
    box.onclick = async ({ target }) => {
      const b = target.closest('button'); if (!b) return;
      if (b.dataset.back) { back = +b.dataset.back; await show(); } else if ('words' in b.dataset) { words = !words; await show(); }
      else if ('print' in b.dataset) window.print();
      else if ('share' in b.dataset) { try { await navigator.share({ title: st.sum.title, text: box.querySelector('[data-paper]').innerText.replace(/^Name\s+Date\s*/, '').replace(/\n{3,}/g, '\n\n') }); } catch { /* closed again */ } }
    };
    await show();
  });
}

export function guideSheets(sub, st) {
  if (sub === 'summary') return st.sum ? summary(st) : null;
  const s = st.sheets[+sub.slice(6)];
  return s ? sheet(st, s) : null;
}
