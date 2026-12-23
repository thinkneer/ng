// Likely board questions (Niyaz, 23 Dec 2026: "per chapter notes in repo with option to see all at once"; CLAUDE.md §4i).
//   …/<subject>/<chapter>/likely   one chapter        …/<subject>/likely   one subject
//   #/<class>/<stream>/likely      every subject, on one page
// Each chapter keeps its own likely.json; build-index gathers them in data/likely.json, which all three pages read.
import { html, raw, icon, esc, emptyState, stars, haptic, fmtDate } from '../ui.js';
import { data, routeFor } from '../data.js';
import { subjectAllowed } from '../access.js';

const HOW = 'Chances are estimates from past board papers and the CBSE sample paper, mostly one set a year. The years show when the topic came, not this exact question. Learn the whole chapter; practise these first.';
const seenIn = (list) => { const y = list.filter((x) => x !== 'SQP'), s = list.includes('SQP'); return `Topic seen in ${[y.join(', '), s ? 'the sample paper' : ''].filter(Boolean).join(y.length ? ' and ' : '')}`; };

const item = (q, key) => `<li class="lk" data-stars="${q.stars}">
  <p class="lk__ask">${esc(q.ask)}</p>
  <p class="lk__meta">${stars(q.stars)}<span>${esc(q.marks)}${/^\d+$/.test(q.marks) && q.marks === '1' ? ' mark' : /[a-z]$/.test(q.marks) ? '' : ' marks'}</span><span>${seenIn(q.seen)}</span></p>
  ${q.answer || q.practice ? `<details class="lk__ans"${q.practice ? ` data-practice="${esc(`${key}/${q.practice}`)}"` : ''}><summary>${q.practice ? 'Check your answer' : 'Check the key points'}</summary>${q.answer ? `<p>${esc(q.answer)}</p>` : ''}</details>` : ''}</li>`;
const listOf = (lk, key) => `<ol class="lk-list">${lk.questions.map((q) => item(q, key)).join('')}</ol>${lk.note ? `<p class="lk-note">${esc(lk.note)}</p>` : ''}`;

const printBtn = `<button class="icon-btn" type="button" data-print aria-label="Print" title="Print (A4)">${icon('print')}</button>`;
const topOnly = '<button class="chip chip--outline" type="button" data-top aria-pressed="false">★★★ only</button>';

/** Print, the ★★★ filter, and the full-marks answer of a question, fetched from the chapter's bank when it is opened. */
function mount(subs) {
  return (el) => {
    document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
    const top = el.querySelector('[data-top]');
    top?.addEventListener('click', () => {
      const on = top.getAttribute('aria-pressed') !== 'true';
      top.setAttribute('aria-pressed', String(on)); el.querySelector('.lk-page').classList.toggle('is-top', on); haptic();
    });
    for (const d of el.querySelectorAll('[data-practice]')) d.addEventListener('toggle', async () => {
      if (!d.open || d.dataset.done) return;
      d.dataset.done = '1';
      const [subId, chId, id] = d.dataset.practice.split('/');
      try {
        const sub = subs.find((s) => s.id === subId);
        const [q, { renderMarkdown }] = await Promise.all([data.questions(sub, chId).then((l) => l.find((x) => x.id === id)), import('../markdown.js')]);
        const node = await renderMarkdown(`**Practice question, ${q.marks} ${q.marks === 1 ? 'mark' : 'marks'}:** ${q.stem}\n\n${q.model_answer || ''}`, { unitColour: data.chapterOf(sub, chId).unit.colour, eager: true });
        d.appendChild(node);
      } catch { delete d.dataset.done; d.insertAdjacentHTML('beforeend', '<p class="t-footnote t-2">The full answer could not load. Open Practice in this chapter instead.</p>'); }
    });
  };
}

export async function likelyChapter({ cls, stream, sub, unit, ch }) {
  const lk = (await data.likely())[cls.id]?.[stream.id]?.[sub.id]?.[ch.id];
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  return {
    title: `Ch ${ch.number} · Likely questions`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour, actions: printBtn,
    html: html`<div class="lk-page" style="--unit:#${unit.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">Likely board questions</h1>
      <p class="t-headline mb-2">${ch.number}. ${ch.title}</p>
      <p class="t-2 t-footnote mb-4">${HOW}</p>
      ${lk ? raw(listOf(lk, `${sub.id}/${ch.id}`)) : emptyState({ icon: 'practice', title: 'No list for this chapter yet' })}
      <p class="mt-6 no-print"><a class="btn btn--secondary btn--sm" href="${routeFor(cls.id, stream.id, sub.id, 'likely')}">All ${sub.name} chapters</a> <a class="btn btn--secondary btn--sm" href="#/${cls.id}/${stream.id}/likely">All subjects</a></p>
    </div>`,
    mount: mount([sub]),
  };
}

export const likelySubject = ({ cls, stream, sub }) => page(cls, stream, sub);
export async function likely(route) {
  const { cls, stream } = await data.resolve(route.classId, route.streamId);
  if (!cls || !stream) return { title: 'Not found', tab: 'subjects', html: emptyState({ icon: 'alert', title: 'No such class or stream' }) };
  return page(cls, stream, null);
}

/** One subject, or every subject one below the other in the order of the papers. */
async function page(cls, stream, only) {
  const [all, exams] = await Promise.all([data.likely().then((d) => d[cls.id]?.[stream.id] || {}), data.examsFor(cls.id, stream.id).catch(() => null)]);
  const date = (s) => exams?.papers?.find((p) => p.subject === s.id)?.date || '9999';
  const subs = stream.subjects.filter((s) => all[s.id] && subjectAllowed(cls.id, stream.id, s.id)).sort((a, b) => date(a).localeCompare(date(b)));
  const shown = only ? subs.filter((s) => s.id === only.id) : subs;
  const count = (s) => Object.values(all[s.id]).reduce((n, c) => n + c.questions.length, 0);
  const here = `#/${cls.id}/${stream.id}/likely`;
  const chip = (href, label, on) => `<a class="chip ${on ? 'is-on' : 'chip--outline'}" href="${href}"${on ? ' aria-current="page"' : ''}>${esc(label)}</a>`;
  const section = (s) => `<section style="--unit:#${s.colour}">${only ? '' : `<div class="section-head"><h2>${esc(s.name)}</h2>${date(s) === '9999' ? '' : `<span class="t-2 t-footnote">${fmtDate(date(s), { day: 'numeric', month: 'short' })}</span>`}</div>`}${data.allChapters(s).filter((c) => all[s.id][c.id]).map((c) => {
    const lk = all[s.id][c.id];
    return `<div class="lk-ch${lk.questions.some((q) => q.stars === 3) ? '' : ' lk-ch--notop'}" style="--unit:#${c.unitObj.colour}"><h3 class="lk-ch__t"><a href="${routeFor(cls.id, stream.id, s.id, c.id)}">${esc(c.number)}. ${esc(c.title)}</a></h3>${listOf(lk, `${s.id}/${c.id}`)}</div>`;
  }).join('')}</section>`;
  return {
    title: 'Likely board questions', tab: 'subjects', back: only ? routeFor(cls.id, stream.id, only.id) : `#/${cls.id}/${stream.id}`, backLabel: only ? only.name : stream.name, unitColour: only?.colour, actions: printBtn,
    html: html`<div class="lk-page">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${only ? `${only.name}: likely board questions` : 'Likely board questions'}</h1>
      <p class="t-2 t-subhead mb-2">${shown.reduce((n, s) => n + count(s), 0)} questions, chapter by chapter.</p>
      <p class="t-2 t-footnote mb-4">${HOW}</p>
      ${subs.length ? raw(`<nav class="lk-nav no-print" aria-label="Subjects">${chip(here, 'All', !only)}${subs.map((s) => chip(routeFor(cls.id, stream.id, s.id, 'likely'), s.short || s.name, only?.id === s.id)).join('')}${topOnly}</nav>`) : ''}
      ${shown.length ? raw(shown.map(section).join('')) : emptyState({ icon: 'practice', title: 'No lists here yet' })}
    </div>`,
    mount: mount(shown),
  };
}
