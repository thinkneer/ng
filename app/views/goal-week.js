// The week beside the goal grid (app/goal-week.js): the score, this week's steps to tick, the look-back, and how it is going.
import { esc, icon, openSheet, toast, haptic, fmtDate, plural } from '../ui.js';
import { COLOURS } from '../goal.js';
import * as W from '../goal-week.js';

/** `top` = the score card's place, `foot` = "How it is going", `g` = the grid (live), `changed()` = repaint the squares,
 *  `open(area)` = show a block. Returns { render, choose }. */
export function follow({ top, foot, g, changed, open }) {
  const colour = (id) => `--c:#${COLOURS[W.areaOf(id)]}`, area = (i) => g.areas[i].trim() || `Part ${i + 1}`;
  const hasSteps = () => g.steps.flat().some((x) => x.trim());
  const refresh = () => { W.catchUp(); render(); changed(); };

  function render() {
    const now = new Date(), start = W.monday(now), today = W.iso(now), plan = Object.entries(W.planOf(start)), s = W.score(start), back = W.lookBack(now);
    if (!plan.length) {
      top.innerHTML = '';
    } else {
      const rows = plan.map(([id, x]) => {
        const on = W.done(id, today), n = s.by[id], w = esc(W.wordOf(g, id));
        return `<li class="gw__row" style="${colour(id)}">
          <button class="gw__tick" type="button" data-tick="${id}" aria-pressed="${on}" aria-label="${w}, done today">${icon('check')}</button>
          <button class="gw__step" type="button" data-step="${id}" aria-label="${w}: ${n} of ${plural(x.days, 'day')}. Open"><span class="gw__name">${w}</span><span class="gw__sub">${esc(area(W.areaOf(id)))}${x.auto ? ' · counted by ng' : ''}</span></button>
          <span class="gw__n" aria-hidden="true"><b>${n}</b> of ${x.days}</span></li>`;
      }).join('');
      const full = s.got === s.of, rest = plan.every(([id, x]) => W.done(id, today) || s.by[id] >= x.days);
      top.innerHTML = `<section class="card gw" aria-labelledby="gw-t">
        <div class="gw__head"><div><h2 class="gw__t" id="gw-t">This week</h2><p class="gw__score" aria-live="polite"><b>${s.got}</b> of ${plural(s.of, 'point')}</p></div><button class="btn btn--plain btn--sm" type="button" data-choose>Change steps</button></div>
        <div class="gw__bar" aria-hidden="true"><span style="width:${(100 * s.got) / s.of}%"></span></div>
        ${back ? `<div class="gw__back"><p><b>Last week: ${back.got} of ${back.of}.</b> ${back.best != null ? `Most kept: ${esc(area(back.best))}. ` : ''}${back.quiet.length ? `Quiet: ${back.quiet.slice(0, 3).map((i) => esc(area(i))).join(', ')}.` : ''}</p><p>Carry on with the same steps, or pick others?</p><div class="gw__btns"><button class="btn btn--sm" type="button" data-keep>Same steps</button><button class="btn btn--plain btn--sm" type="button" data-choose>Pick again</button></div></div>` : ''}
        <ul class="gw__list">${rows}</ul>
        <p class="gw__line">${full ? 'Every point of this week is in. Enjoy the rest of it.' : rest ? 'Done for today. Close the phone.' : 'Tick a step on the day you do it. One day is one point.'}</p></section>`;
    }
    const sum = W.byArea(), most = Math.max(...sum, 1), all = W.weeks().slice(0, 6);
    foot.innerHTML = plan.length || sum.some(Boolean) ? `<section class="card gw gw--foot" aria-labelledby="gw-h"><h2 class="gw__t" id="gw-h">How it is going</h2>
        <p class="gw__line">Days of work on each part in the last four weeks. The squares of the grid deepen with them.</p>
        <ul class="gw__areas">${sum.map((n, i) => (g.areas[i].trim() || n ? `<li><button type="button" data-area="${i}" style="--c:#${COLOURS[i]}"><span class="gw__name">${esc(area(i))}</span><span class="gw__meter"><span style="width:${(100 * n) / most}%"></span></span><b>${n}</b></button></li>` : '')).join('')}</ul>
        ${all.length > 1 ? `<details class="gw__weeks"><summary>Week by week</summary><ul>${all.map((w) => `<li><span>${fmtDate(w.start, { day: 'numeric', month: 'short' })}</span><b>${w.got} of ${w.of}</b></li>`).join('')}</ul></details>` : ''}</section>`
      : hasSteps() ? `<section class="card gw"><h2 class="gw__t">Follow it this week</h2><p class="gw__line">Pick up to five squares. Tick them on the days you do them, and your score shows at the top and on Home.</p><button class="btn" type="button" data-choose>Pick this week’s steps</button></section>` : '';
  }

  /* ---------- picking the week's steps ---------- */
  const stepper = (id, days) => `<span class="gw__days" data-days="${id}"><button type="button" data-d="-1" aria-label="Fewer days">−</button><span aria-live="polite">${plural(days, 'day')}</span><button type="button" data-d="1" aria-label="More days">+</button></span>`;
  function nudge(b) {
    const id = b.closest('[data-days]').dataset.days, was = W.planOf(W.monday())[id]?.days || 3;
    W.setStep(id, { days: Math.min(7, Math.max(1, was + Number(b.dataset.d))) });
    b.parentNode.querySelector('span').textContent = plural(W.planOf(W.monday())[id].days, 'day');
  }
  function choose() {
    W.looked();
    const box = document.createElement('div'), sum = W.byArea();
    const draw = () => {
      const plan = W.planOf(W.monday()), n = Object.keys(plan).length;
      box.innerHTML = `<p class="gw__line">${n >= W.MOST ? 'Five is plenty. Untick one to swap it.' : `${n} of ${W.MOST} picked. Say how many days this week you mean to do each.`}</p>
        ${g.steps.map((list, a) => { const rows = list.map((t, s) => ({ t: t.trim(), id: W.idOf(a, s) })).filter((x) => x.t); return rows.length ? `<h3 class="gw__group" style="--c:#${COLOURS[a]}">${esc(area(a))}${sum[a] ? '' : '<span>nothing here lately</span>'}</h3>${rows.map(({ t, id }) => `<div class="gw__pick"><label class="check"><input type="checkbox" value="${id}" ${plan[id] ? 'checked' : n >= W.MOST ? 'disabled' : ''}><span>${esc(t)}</span></label>${plan[id] ? stepper(id, plan[id].days) : ''}</div>`).join('')}` : ''; }).join('')}`;
    };
    draw();
    box.addEventListener('change', (e) => { const id = e.target.value; W.setStep(id, e.target.checked ? {} : null); draw(); box.querySelector(`input[value="${id}"]`)?.focus({ preventScroll: true }); });
    box.addEventListener('click', (e) => { const b = e.target.closest('[data-d]'); if (b) nudge(b); });
    openSheet({ title: 'This week’s steps', content: box, closeLabel: 'Done', onClose: () => { refresh(); if (top.firstChild) top.scrollIntoView({ block: 'nearest' }); } });
  }

  /* ---------- one step: its days, its plan, who counts it ---------- */
  function detail(id) {
    const box = document.createElement('div'), start = W.monday(), today = W.iso(new Date());
    const draw = () => {
      const x = W.planOf(start)[id];
      box.innerHTML = `<p class="gw__label">Days done this week</p>
        <div class="gw__week" style="${colour(id)}">${W.daysOf(start).map((d) => `<button type="button" data-day="${d}" aria-pressed="${W.done(id, d)}" ${d > today ? 'disabled' : ''} aria-label="${fmtDate(d, { weekday: 'long' })}">${fmtDate(d, { weekday: 'narrow' })}</button>`).join('')}</div>
        <p class="gw__label">Planned this week</p>${stepper(id, x.days)}
        <label class="gw__label" for="gw-auto">Who counts it</label>
        <select id="gw-auto"><option value="">I tick it myself</option>${Object.entries(W.AUTO).map(([k, t]) => `<option value="${k}" ${x.auto === k ? 'selected' : ''}>ng: ${t}</option>`).join('')}</select>
        <button class="btn btn--danger btn--block mt-6" type="button" data-out>Take it out of this week</button>`;
    };
    draw();
    const sheet = openSheet({ title: W.wordOf(g, id), content: box, closeLabel: 'Done', onClose: refresh });
    box.addEventListener('click', (e) => {
      const day = e.target.closest('[data-day]'), d = e.target.closest('[data-d]');
      if (d) nudge(d);
      if (day) { W.toggle(id, day.dataset.day); day.setAttribute('aria-pressed', String(W.done(id, day.dataset.day))); haptic(); }
      if (e.target.closest('[data-out]')) { W.setStep(id, null); sheet.close(); }
    });
    box.addEventListener('change', (e) => { if (e.target.id === 'gw-auto') { W.setStep(id, { auto: e.target.value || null }); W.catchUp(); draw(); box.querySelector('#gw-auto').focus({ preventScroll: true }); } });
  }

  for (const root of [top, foot]) root.addEventListener('click', (e) => {
    const on = (s) => e.target.closest(`[data-${s}]`);
    if (on('choose')) return choose();
    if (on('keep')) { W.looked(); return render(); }
    if (on('area')) return open(Number(on('area').dataset.area));
    if (on('step')) return detail(on('step').dataset.step);
    const t = on('tick'); if (!t) return;
    const id = t.dataset.tick, today = W.iso(new Date()), auto = W.planOf(W.monday())[id]?.auto;
    if (auto && W.done(id, today)) return toast('ng counted this one today');
    W.toggle(id, today); haptic(W.done(id, today) ? 'success' : 'light');
    render(); changed();
    top.querySelector(`[data-tick="${id}"]`)?.focus({ preventScroll: true });
  });
  W.catchUp(); render();
  return { render, choose };
}
