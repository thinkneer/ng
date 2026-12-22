// The Paper step of a chapter (status/site-trim.md, block 2): the core set first, at most 6 tasks (app/steps.js: drawings,
// a derivation, numericals, written questions), each with a "Done on paper" tick. The last tick makes the chapter Done.
// Everything else (more drawings, derivations, numericals, every question of Practice) sits under "More practice".
// Printing gives an A4 worksheet of the core set, or the full one. Route: …/<subject>/<chapter>/paper
import { html, raw, icon, esc, emptyState, haptic, ensureCss } from '../ui.js';
import { data, routeFor, depthFirst, hindiBook, LEVELS, levelOf } from '../data.js';
import { extractBlocks, refId, normalise, viewBox, resolveRef, numericalEngine } from '../blocks/parse.js';
import { setPaperDone, interpolate, num, head, md, store } from '../blocks/kit.js';
import { compile } from '../blocks/expr.js';
import { coreSet, mark, state, ticked } from '../steps.js';
import { locked, memberEnd } from '../locks.js';
import { hasExtras } from './steps.js';
import { schemeOf, typeLabel, typeMarks } from './quiz.js';

const WORDS = {
  en: {
    name: 'On paper', ch: 'Ch',
    title: (n) => `${n} task${n === 1 ? '' : 's'} for paper`,
    intro: 'Take a pen. Do each task on paper first, then use the screen only to check it.',
    count: (d, n) => (d === n ? 'All done on paper' : `${d} of ${n} done`), tick: 'Done on paper', print: 'Print these tasks (A4)', printAll: 'Print the full worksheet (A4)',
    hint: 'Hint', answer: 'Check with the model answer', solution: 'Check with the worked solution', scheme: 'Where the marks are', checks: 'Check your working',
    more: 'More practice', moreSub: 'When you want more. The chapter does not need it.', draw: 'Draw it', derive: 'Derivations', nums: 'Numericals · fresh numbers', questions: 'Questions', all: (n) => `All ${n} questions`, allDeep: (n) => `All ${n} problems`,
    done: 'This chapter is done.', next: (c) => `Next: Ch ${c.number} · ${c.title}`, end: 'It is the last one written so far.', extras: 'Extras for this chapter',
  },
  hi: {
    name: 'काग़ज़ पर', ch: 'अध्याय',
    title: (n) => `काग़ज़ के लिए ${n} काम`,
    intro: 'क़लम उठाइए। हर काम पहले काग़ज़ पर कीजिए, फिर स्क्रीन से केवल मिलाइए।',
    count: (d, n) => (d === n ? 'सब काग़ज़ पर हो गए' : `${n} में से ${d} हुए`), tick: 'काग़ज़ पर हो गया', print: 'ये काम छापें (A4)', printAll: 'पूरी वर्कशीट छापें (A4)',
    hint: 'संकेत', answer: 'आदर्श उत्तर से मिलाइए', solution: 'हल से मिलाइए', scheme: 'अंक कहाँ हैं', checks: 'अपना हल जाँचिए',
    more: 'और अभ्यास', moreSub: 'जब और मन हो। अध्याय इसके बिना भी पूरा है।', draw: 'चित्र बनाइए', derive: 'व्युत्पत्तियाँ', nums: 'संख्यात्मक प्रश्न', questions: 'प्रश्न', all: (n) => `सभी ${n} प्रश्न`, allDeep: (n) => `सभी ${n} प्रश्न`,
    done: 'यह अध्याय पूरा हुआ।', next: (c) => `आगे: अध्याय ${c.number} · ${c.title}`, end: 'अभी तक का यह आख़िरी अध्याय है।', extras: 'इस अध्याय में और भी',
  },
};

/** The chapter's paper blocks that are not in its core set. */
function rest(src, core) {
  const inCore = new Set(core.map((t) => t.pid));
  const blocks = extractBlocks(src).filter((b) => !b.errors.length && b.spec.id);
  const drawn = new Set(blocks.filter((b) => b.type === 'draw').map((b) => refId(b.spec.svg)).filter(Boolean));
  const pick = (test, type, pre) => blocks.filter(test).map((block) => ({ pid: `${pre}:${block.spec.id}`, type, block })).filter((t) => !inCore.has(t.pid));
  return {
    draw: pick((b) => b.type === 'draw' || (b.type === 'figure' && !drawn.has(b.spec.id)), 'draw', 'draw'),
    derive: pick((b) => b.type === 'derive', 'derive', 'derive'),
    numerical: pick((b) => b.type === 'numerical', 'numerical', 'num'),
    labels: blocks.filter((b) => b.type === 'figure' && drawn.has(b.spec.id)).map((block) => ({ type: 'draw', block })), // drawn above; the full worksheet also prints them to label
  };
}

export async function paperChapter({ cls, stream, sub, unit, ch }) {
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  const key = `${sub.id}/${ch.id}`, deep = depthFirst(cls.id);
  const T = WORDS[hindiBook(sub) ? 'hi' : 'en'];
  const [notes, questions] = await Promise.all([ch.items?.notes ? data.notes(sub, ch.id) : '', ch.items?.questions ? data.questions(sub, ch.id).catch(() => []) : []]);
  const src = notes || '', qs = questions || [];
  const core = coreSet(ch, src, qs), more = rest(src, core);
  const tasks = [...core, ...more.draw, ...more.derive, ...more.numerical];
  // a figure is drawn from its own svg; written questions are drawn below, everything else is a block of the engine
  const blocks = tasks.map((t) => (t.block ? { type: t.type, spec: t.type === 'draw' ? { id: t.block.spec.id, title: t.block.spec.title, svg: t.block.spec.svg, time: t.block.spec.time } : t.block.spec } : null));
  const tickBtn = (pid) => { const on = ticked(key, pid); return `<button class="chip ngp__done ${on ? 'is-on' : 'chip--outline'}" type="button" data-pid="${esc(pid)}" aria-pressed="${on}">${icon('check')} ${T.tick}</button>`; };
  const item = (t, k) => `<div class="ngp__item">${t.type === 'question'
    ? `<div class="ngb ngb--question" data-q="${k}">${head('question', deep ? levelOf(t.question.type).label : typeMarks(t.question))}<div class="ngb__body ngb__body--wait"></div></div>`
    : `<div class="ngb ngb--${t.type}" data-ngb="${k}">${head(t.type, t.block.spec.title)}<div class="ngb__body ngb__body--wait"></div></div>`}${tickBtn(t.pid)}</div>`;
  const group = (title, list) => (list.length ? `<h2 class="list__header ngp__h">${title}</h2>${list.map((t) => item(t, tasks.indexOf(t))).join('')}` : '');
  const hasMore = tasks.length > core.length || qs.length > 0;

  return {
    title: `${T.name} · ${T.ch} ${ch.number}`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour,
    actions: core.length ? `<button class="icon-btn" type="button" data-print aria-label="${T.print}" title="${T.print}">${icon('print')}</button>` : '',
    html: html`<div class="ngp" style="--unit:#${unit.colour}">
      <p class="t-footnote t-2" style="margin:var(--s-4) 0 0">${ch.number}. ${ch.title}</p>
      <h1 class="t-title" style="margin:var(--s-1) 0 var(--s-1)">${core.length ? T.title(core.length) : T.name}</h1>
      ${core.length ? raw(`<p class="t-2 t-subhead">${T.intro}</p>
        <p class="t-footnote t-2 tnum mb-4" data-count role="status"></p>
        <div id="ngp-items">
          ${core.map(item).join('')}
          <div data-finish></div>
          <div class="row mb-4"><button class="btn btn--plain btn--sm" type="button" data-print>${icon('print')} ${T.print}</button></div>
          ${hasMore ? `<details class="ngp__more"><summary><span class="grow"><span class="t-headline">${T.more}</span><span class="t-footnote t-2">${T.moreSub}</span></span>${icon('chevronRight', { size: 18, class: 'chev' })}</summary>
            ${questionList({ qs, deep, T, unit, quiz: (t) => `${routeFor(cls.id, stream.id, sub.id, ch.id, 'quiz')}/${t}` })}
            ${group(T.draw, more.draw)}${group(T.derive, more.derive)}${group(T.nums, more.numerical)}
            ${tasks.length > core.length || more.labels.length ? `<div class="row mt-4"><button class="btn btn--plain btn--sm" type="button" data-print="all">${icon('print')} ${T.printAll}</button></div>` : ''}
          </details>` : ''}
        </div>`)
        : emptyState({ icon: 'paper', title: 'Nothing for paper practice yet', text: 'Drawings, derivations, numericals and written questions appear here as the chapter grows.', action: `<a class="btn btn--secondary" href="${base}">Back to the chapter</a>` })}
    </div>`,
    async mount(el) {
      if (!core.length) return;
      await ensureCss();
      const items = el.querySelector('#ngp-items'), finish = el.querySelector('[data-finish]');
      /** Ticks, the count and the finish line follow what is saved (a derivation ticks itself when its marks are saved). */
      const refresh = () => {
        const n = core.filter((t) => ticked(key, t.pid)).length;
        if (n === core.length && !store.tracker(key).paper) mark(sub, ch, 'paper'); // older paper ticks count too
        el.querySelector('[data-count]').textContent = T.count(n, core.length);
        for (const b of items.querySelectorAll('[data-pid]')) { const on = ticked(key, b.dataset.pid); b.setAttribute('aria-pressed', String(on)); b.className = `chip ngp__done ${on ? 'is-on' : 'chip--outline'}`; }
        if (state(sub, ch).done && !finish.firstChild) finishLine(finish, { cls, stream, sub, ch, T, away: true });
      };
      refresh();
      const { mountBlocks } = await import('../blocks/engine.js');
      mountBlocks(items, blocks, { key, src, base });
      items.addEventListener('click', (e) => {
        const b = e.target.closest('[data-pid]');
        if (b) { const on = b.getAttribute('aria-pressed') !== 'true'; setTick(key, b.dataset.pid, on); haptic(on ? 'success' : 'light'); }
        if (b || e.target.closest('[data-save]')) refresh();
      });
      const print = (all) => printWorksheet({ sub, ch, unit, src, tasks: all ? [...tasks, ...more.labels] : core });
      for (const b of [...el.querySelectorAll('[data-print]'), document.querySelector('#topbar-end [data-print]')]) b?.addEventListener('click', () => print(b.dataset.print === 'all'));
      await Promise.all(core.map((t, k) => (t.type === 'question' ? questionTask(items.querySelector(`[data-q="${k}"] .ngb__body`), t.question, { deep, T, colour: unit.colour }) : null)));
    },
  };
}

/** Tick or untick a task; an older numerical tick (num:<id>#k) goes with it. */
function setTick(key, pid, on) {
  if (!on && pid.startsWith('num:')) for (const k of Object.keys(store.progress().paper?.[key] || {})) if (k.startsWith(`${pid}#`)) setPaperDone(key, k, false);
  setPaperDone(key, pid, on);
}

/** The same line for a chapter whose last step is its cards (no paper work). */
export const chapterFinish = (host, ctx) => finishLine(host, { ...ctx, T: WORDS[hindiBook(ctx.sub) ? 'hi' : 'en'] });

/** One calm line when the chapter is done, the next chapter (in books read in order, the box that opens it) and, away from
 *  the chapter page, a way to its Extras. */
function finishLine(host, { cls, stream, sub, ch, T, away = false }) {
  const all = data.bookOrder(sub), next = all.slice(all.findIndex((c) => c.id === ch.id) + 1).find((c) => data.chapterReady(c));
  const shut = next && locked(cls, sub, next);
  host.innerHTML = `<div class="ngp__finish"><p class="t-headline">${icon('check')} ${T.done}</p>${shut ? '' : next ? `<a href="${routeFor(cls.id, stream.id, sub.id, next.id)}">${esc(T.next(next))}</a>` : `<p class="t-2 t-footnote">${T.end}</p>`}${away && hasExtras(sub, ch) ? `<a href="${routeFor(cls.id, stream.id, sub.id, ch.id)}">${T.extras}</a>` : ''}<div data-unlock-next></div></div>`;
  if (shut) memberEnd(host.querySelector('[data-unlock-next]'), { cls, stream, sub, ch });
}

/** A written question: the question, a hint, then the model answer with its step marks. The answer is written on paper. */
async function questionTask(body, q, { deep, T, colour }) {
  const { renderMarkdown } = await import('../markdown.js');
  const put = async (text, host) => { const n = await renderMarkdown(String(text || ''), { unitColour: colour, eager: true }); n.classList.add('rc__md'); host.appendChild(n); };
  body.innerHTML = `<div data-stem></div><div data-parts></div><div class="box box--tip pq__hint" data-hint-box hidden><div class="box__label">${T.hint}</div><div></div></div>
    <div class="ngb__bar">${q.hint ? `<button class="btn btn--plain btn--sm" type="button" data-hint>${icon('sparkle')} ${T.hint}</button>` : ''}<button class="btn btn--plain btn--sm" type="button" data-answer>${icon('eye')} ${deep ? T.solution : T.answer}</button></div>
    <div class="pq__answer" data-answer-box hidden></div>`;
  await put(q.stem, body.querySelector('[data-stem]'));
  for (const [k, p] of (q.parts || []).entries()) {
    const row = document.createElement('div'); row.className = 'pq__part';
    row.innerHTML = `<span class="pq__part-key">(${esc(p.id || k + 1)})</span><div class="grow"></div>${deep ? '' : `<span class="marks-tag">${p.marks}</span>`}`;
    body.querySelector('[data-parts]').appendChild(row); await put(partText(p), row.querySelector('.grow'));
  }
  body.classList.remove('ngb__body--wait');
  body.addEventListener('click', async (e) => {
    const h = e.target.closest('[data-hint]'), a = e.target.closest('[data-answer]');
    if (h) { h.remove(); const box = body.querySelector('[data-hint-box]'); box.hidden = false; haptic(); await put(q.hint, box.lastElementChild); }
    if (a) {
      a.remove(); haptic();
      const box = body.querySelector('[data-answer-box]'), scheme = schemeOf(q);
      box.innerHTML = `<div data-model></div><div class="pq__scheme"><div class="t-headline">${deep ? T.checks : T.scheme}</div>${scheme.map((s) => `<div class="pq__step ngp__mark"><span class="pq__step-text"></span>${deep ? '' : `<span class="marks-tag">${s.marks}</span>`}</div>`).join('')}</div>`;
      box.hidden = false;
      await put(answerText(q), box.querySelector('[data-model]'));
      for (const [k, s] of scheme.entries()) await put(s.step, box.querySelectorAll('.pq__step-text')[k]);
    }
  });
}
// some stems already carry their options
const partText = (p) => p.stem + (p.options?.length && !/\(B\)/.test(p.stem) ? '\n\n' + p.options.map((o, j) => `(${'ABCDEF'[j]}) ${o}`).join('  \n') : '');
const answerText = (q) => q.model_answer || (q.parts || []).map((p, k) => `**(${p.id || k + 1})** ${p.answer ? `(${p.answer}) ` : ''}${p.model_answer || ''}`).join('\n\n');

/** Every question of the chapter by type (by depth in the books after Class 12), as in Practice. */
function questionList({ qs, deep, T, unit, quiz }) {
  if (!qs.length) return '';
  const row = (n, title, to) => `<a class="list__item has-leading pressable" href="${quiz(to)}" style="--unit:#${unit.colour}"><span class="list__leading">${n}</span><span class="list__body"><span class="list__title">${title}</span></span><span class="list__trailing">${icon('chevronRight', { class: 'chev' })}</span></a>`;
  const kinds = deep ? LEVELS.map((l) => ({ id: l.id, label: l.label, n: qs.filter((q) => l.types.includes(q.type)).length }))
    : ['mcq', 'ar', 'vsa2', 'sa3', 'la5', 'case'].map((t) => { const of = qs.filter((q) => q.type === t), marks = new Set(of.map((q) => q.marks)); return { id: t, label: typeLabel(t, marks.size === 1 ? [...marks][0] : 0), n: of.length }; });
  return `<h2 class="list__header ngp__h">${T.questions}</h2><div class="list mb-4">${row(qs.length, deep ? T.allDeep(qs.length) : T.all(qs.length), 'all')}${kinds.filter((k) => k.n).map((k) => row(k.n, k.label, k.id)).join('')}</div>`;
}

/* ---------- A4 worksheet ---------- */
async function printWorksheet({ sub, ch, unit, src, tasks }) {
  const blocksOf = (type) => tasks.filter((t) => t.type === type).map((t) => t.block);
  const derives = blocksOf('derive'), numericals = blocksOf('numerical'), explains = blocksOf('explain'), questions = tasks.filter((t) => t.question).map((t) => t.question);
  // draw-from-memory frames first, then the blank figures to label (so a label sheet never gives a drawing away early)
  const figures = [...blocksOf('draw')].sort((a, b) => (a.type === 'figure') - (b.type === 'figure'));
  await ensureCss();
  const { cleanSvg, renderMarkdown } = await import('../markdown.js');
  const full = async (t) => (await renderMarkdown(String(t || ''), { eager: true })).outerHTML;
  const lines = (n) => `<div class="ws__lines">${'<span></span>'.repeat(n)}</div>`;
  const answers = [];
  const parts = [];
  let part = 0; const heading = (t) => parts.push(`<h2 class="ws__h">${++part} · ${t}</h2>`);
  // 1. diagrams: blank figure (labels removed) with numbered points, or an empty frame to draw in
  if (figures.length) {
    heading('Diagrams');
    for (const b of figures) {
      const spec = normalise(b.type, b.spec);
      const raw = refId(spec.svg) ? resolveRef(refId(spec.svg), src) : spec.svg;
      if (b.type === 'figure' && spec.parts?.length) {
        const holder = document.createElement('div'); holder.innerHTML = await cleanSvg(raw);
        const svg = holder.querySelector('svg');
        if (svg) {
          svg.querySelectorAll('text').forEach((t) => t.remove());
          const vb = viewBox(raw) || [0, 0, 100, 100]; const r = Math.max(vb[2], vb[3]) / 36;
          spec.parts.forEach((p, k) => svg.insertAdjacentHTML('beforeend', `<g><circle cx="${p.x}" cy="${p.y}" r="${r}" fill="#fff" stroke="#000" stroke-width="${r / 6}"/><text x="${p.x}" y="${p.y + r * 0.38}" text-anchor="middle" font-size="${r * 1.1}" font-weight="700" fill="#000">${k + 1}</text></g>`));
        }
        parts.push(`<section class="ws__item"><div class="ws__q">Label the parts of the <strong>${esc(spec.title)}</strong>.</div><div class="ws__fig">${holder.innerHTML}</div><ol class="ws__blanks">${spec.parts.map(() => '<li><span></span></li>').join('')}</ol></section>`);
        answers.push(`<li><strong>${esc(spec.title)}:</strong> ${spec.parts.map((p, k) => `${k + 1} ${esc(p.name)}`).join(' · ')}</li>`);
      } else {
        parts.push(`<section class="ws__item"><div class="ws__q">Draw and label: <strong>${esc(spec.title)}</strong>${spec.minutes ? ` (${spec.minutes} min)` : ''}.</div><div class="ws__box"></div></section>`);
      }
    }
  }
  // 2. derivations
  if (derives.length) {
    heading('Derivations');
    for (const b of derives) { const spec = normalise('derive', b.spec); const marks = spec.checks.reduce((n, c) => n + c.marks, 0); parts.push(`<section class="ws__item"><div class="ws__q">${await md(spec.prompt)} <em>[${marks} marks · ${spec.minutes} min]</em></div>${lines(14)}</section>`); }
  }
  // 3. numericals with fresh numbers
  let k = 0;
  if (numericals.length) {
    heading('Numericals');
    const { draw } = numericalEngine();
    for (const b of numericals) {
      const spec = normalise('numerical', b.spec); const scope = draw(spec); k++;
      parts.push(`<section class="ws__item"><div class="ws__q"><strong>Q${k}.</strong> ${await md(interpolate(spec.question, scope, compile))}</div>${lines(9)}</section>`);
      answers.push(`<li><strong>Q${k}:</strong> ${num(scope.__answer, spec.dp)}${spec.unit ? ' ' + esc(spec.unit) : ''}</li>`);
    }
  }
  // 4. written questions and "explain it", with room to write; model answers at the end
  if (questions.length || explains.length) {
    heading('Written answers');
    for (const q of questions) {
      k++;
      const sub = (await Promise.all((q.parts || []).map(async (p, i) => `<div class="ws__part"><strong>(${esc(p.id || i + 1)})</strong> ${await full(partText(p))}</div>`))).join('');
      parts.push(`<section class="ws__item ${/la5|case/.test(q.type) ? 'ws__item--long' : ''}"><div class="ws__q"><strong>Q${k}.</strong> ${await full(q.stem)}${sub}</div>${lines({ vsa2: 6, sa3: 9, la5: 16, case: 12 }[q.type] || 9)}</section>`);
      answers.push(`<li><strong>Q${k}:</strong> ${await full(answerText(q))}</li>`);
    }
    for (const b of explains) { k++; parts.push(`<section class="ws__item"><div class="ws__q"><strong>Q${k}.</strong> ${await md(b.spec.prompt)}</div>${lines(normalise('explain', b.spec).lines + 2)}</section>`); }
  }
  const host = document.createElement('div'); host.id = 'print-host'; host.className = 'ws'; host.style.setProperty('--unit', `#${unit.colour}`);
  host.innerHTML = `<header class="ws__top"><div><strong>${esc(sub.name)} · Ch ${ch.number} · ${esc(ch.title)}</strong><br><span>Practice on paper</span></div><div>Date ________ &nbsp; Time taken ______</div></header>${parts.join('')}${answers.length ? `<section class="ws__answers"><h2 class="ws__h">Answers</h2><ul>${answers.join('')}</ul></section>` : ''}`;
  document.body.appendChild(host); document.documentElement.classList.add('is-printing-extra');
  const done = () => { host.remove(); document.documentElement.classList.remove('is-printing-extra'); window.removeEventListener('afterprint', done); };
  window.addEventListener('afterprint', done);
  setTimeout(() => window.print(), 60);
}
