// Technical extras (admin decision, 10 Dec 2026): clean pages, no ornaments; the value is in the content.
//   …/<subject>/<chapter>/sheets   the chapter's sheets.md: derivation sheets laid out like a neat notebook page
//                                  (graph-paper ground, one sheet per page when printed) and famous problems with
//                                  our own worked solutions (folded until the student has tried on paper).
//   …/<subject>/timeline           the subject's timeline.json: big ideas in order, each linked to its chapter.
import { html, raw, icon, esc, emptyState, haptic } from '../ui.js';
import { data, routeFor, depthFirst } from '../data.js';
import { paperDone, setPaperDone } from '../blocks/kit.js';

const slug = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '').slice(0, 48);

export async function chapterSheets({ cls, stream, sub, unit, ch }) {
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  const key = `${sub.id}/${ch.id}`;
  const src = await data.sheets(sub, ch.id).catch(() => null);
  return {
    title: `Sheets · Ch ${ch.number}`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour,
    actions: src ? `<button class="icon-btn" type="button" data-print aria-label="Print sheets" title="Print sheets (A4)">${icon('print')}</button>` : '',
    html: html`<div class="nb-wrap" style="--unit:#${unit.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">Derivation sheets and famous problems</h1>
      <p class="t-2 t-subhead mb-4">${ch.number}. ${ch.title}. Read a sheet once, cover it, and write it out by hand from the top. For a famous problem, try it on paper before you open our solution.</p>
      ${src ? raw(`<div class="row mb-4 no-print" style="gap:var(--s-2);flex-wrap:wrap"><button class="btn btn--unit btn--sm" type="button" data-print>${icon('print')} Print sheets (A4)</button><span class="t-footnote t-2" data-count></span></div><div id="nb"></div>`)
        : emptyState({ icon: 'paper', title: 'No sheets for this chapter yet', action: `<a class="btn btn--secondary" href="${base}">Back to the chapter</a>` })}
    </div>`,
    async mount(el) {
      if (!src) return;
      const { renderMarkdown } = await import('../markdown.js');
      const node = await renderMarkdown(src, { unitColour: unit.colour, eager: true, ctx: { key, base, layer: 'sheets' } });
      // one <section class="nb"> per ## heading
      const host = el.querySelector('#nb'); const ids = [];
      let sec = null;
      for (const child of [...node.childNodes]) {
        if (child.nodeType === 1 && child.tagName === 'H2') {
          const title = child.textContent.trim();
          const m = title.match(/^(Derivation sheet|Famous problem)\s*:\s*(.*)$/i);
          const id = slug(title); ids.push(id);
          sec = document.createElement('section'); sec.className = `nb${m && /famous/i.test(m[1]) ? ' nb--problem' : ''}`; sec.id = `sheet-${id}`;
          const on = paperDone(key, `sheet:${id}`);
          sec.innerHTML = `<header class="nb__head"><span class="nb__kind">${esc(m ? m[1] : 'Sheet')} · Ch ${ch.number}</span><h2 class="nb__title">${esc(m ? m[2] : title)}</h2></header><div class="nb__body prose"></div><button class="chip nb__done no-print ${on ? 'is-on' : 'chip--outline'}" type="button" data-sheet="${id}" aria-pressed="${on}">${icon('check')} Written out on paper</button>`;
          host.appendChild(sec);
          continue;
        }
        if (!sec) { if (child.nodeType === 1 || child.textContent.trim()) { sec = document.createElement('section'); sec.className = 'nb nb--intro'; sec.innerHTML = '<div class="nb__body prose"></div>'; host.appendChild(sec); } else continue; }
        sec.querySelector('.nb__body').appendChild(child);
      }
      const count = () => { const c = el.querySelector('[data-count]'); if (c) c.textContent = `${ids.filter((i) => paperDone(key, `sheet:${i}`)).length} of ${ids.length} written out on paper`; };
      count();
      el.addEventListener('click', (e) => {
        const b = e.target.closest('[data-sheet]'); if (!b) return;
        const on = b.getAttribute('aria-pressed') !== 'true'; setPaperDone(key, `sheet:${b.dataset.sheet}`, on);
        b.setAttribute('aria-pressed', String(on)); b.className = `chip nb__done no-print ${on ? 'is-on' : 'chip--outline'}`; haptic(on ? 'success' : 'light'); count();
      });
      const print = () => { el.querySelectorAll('details').forEach((d) => { d.open = true; }); setTimeout(() => window.print(), 80); };
      el.querySelectorAll('[data-print]').forEach((b) => b.addEventListener('click', print));
      document.querySelector('#topbar-end [data-print]')?.addEventListener('click', print);
    },
  };
}

export async function subjectTimeline({ cls, stream, sub }) {
  const back = routeFor(cls.id, stream.id, sub.id);
  const tl = await data.timeline(sub).catch(() => null);
  const chapters = new Map(data.allChapters(sub).map((c) => [c.id, c]));
  const era = (y) => (y < 1600 ? 'Before 1600' : y < 1800 ? '1600 – 1799' : y < 1900 ? '1800 – 1899' : '1900 onwards');
  let lastEra = null;
  const items = (tl?.events || []).map((e) => {
    const c = e.chapter ? chapters.get(e.chapter) : null;
    const head = era(e.year) !== lastEra ? `<li class="tl__era">${esc((lastEra = era(e.year)))}</li>` : '';
    const year = e.year < 0 ? `${-e.year} BCE` : `${e.circa ? 'c. ' : ''}${e.year}`;
    return `${head}<li class="tl__item" style="--unit:#${c?.unitObj.colour || sub.colour}">
      <div class="tl__year tnum">${esc(year)}</div>
      <div class="tl__main"><div class="tl__who">${esc(e.who)}${e.where ? ` <span class="t-2">· ${esc(e.where)}</span>` : ''}</div>
        <div class="tl__idea">${esc(e.idea)}</div>
        ${e.then ? `<div class="tl__then t-2">${esc(e.then)}</div>` : ''}
        <div class="tl__links">${c ? `<a class="chip chip--outline" href="${routeFor(cls.id, stream.id, sub.id, c.id)}">Ch ${c.number} · ${esc(c.title)}</a>` : ''}${e.further ? `<a class="chip chip--outline" href="${esc(e.further.url)}"${/^https?:/.test(e.further.url) ? ' target="_blank" rel="noopener"' : ''}>${esc(e.further.label)}</a>` : ''}</div></div>
    </li>`;
  }).join('');
  return {
    title: `${sub.name} · ${depthFirst(cls.id) ? 'Timeline guide' : 'Big ideas'}`, tab: 'subjects', back, backLabel: sub.name, unitColour: sub.colour,
    actions: `<button class="icon-btn hide-phone" type="button" onclick="window.print()" aria-label="Print" title="Print">${icon('print')}</button>`,
    html: html`<div style="--unit:#${sub.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${esc(tl?.title || 'Big ideas timeline')}</h1>
      ${tl?.intro ? raw(`<p class="t-2 t-subhead mb-4">${esc(tl.intro)}</p>`) : ''}
      ${items ? raw(`<ol class="tl">${items}</ol>`) : emptyState({ icon: 'clock', title: 'No timeline yet' })}
      ${tl?.paper ? raw(`<div class="card card--tint mt-6"><div class="t-headline">${icon('paper')} On paper</div><p class="t-footnote mt-2" style="margin-bottom:0">${esc(tl.paper)}</p></div>`) : ''}
    </div>`,
  };
}

/** …/<subject>/roadmap: a depth-first book's way through, stage by stage (admin decision, 12 Dec 2026).
 *  Each stage: what you will understand, the chapters, the first principles it builds, the real problems you can then
 *  solve, and one checkpoint problem worked on paper with no clock. */
export async function subjectRoadmap({ cls, stream, sub }) {
  const back = routeFor(cls.id, stream.id, sub.id);
  const rm = await data.roadmap(sub).catch(() => null);
  const chapters = new Map(data.allChapters(sub).map((c) => [c.id, c]));
  const list = (title, items) => (items?.length ? `<div class="rm__label">${title}</div><ul class="rm__list">${items.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : '');
  const stages = (rm?.stages || []).map((st, i) => {
    const chips = (st.chapters || []).map((id) => {
      const c = chapters.get(id); if (!c) return '';
      const ready = c.items?.notes;
      return ready ? `<a class="chip chip--outline" href="${routeFor(cls.id, stream.id, sub.id, c.id)}">Ch ${c.number} · ${esc(c.title)}</a>` : `<span class="chip rm__soon" title="Being written">Ch ${c.number} · ${esc(c.title)} · soon</span>`;
    }).join('');
    const written = (st.chapters || []).filter((id) => chapters.get(id)?.items?.notes).length;
    const also = (st.also || []).map((a) => `<a class="chip chip--outline" href="${esc(a.url)}"${/^https?:/.test(a.url) ? ' target="_blank" rel="noopener"' : ''}>${esc(a.label)}</a>`).join('');
    return `<li class="rm__stage" id="stage-${esc(st.id)}">
      <div class="rm__num tnum">${i + 1}</div>
      <div class="rm__main card">
        <h2 class="rm__title">${esc(st.title)}</h2>
        <p class="rm__goal">${esc(st.goal)}</p>
        ${st.chapters?.length ? `<div class="rm__label">Chapters${written < st.chapters.length ? ` <span class="t-3">· ${written} of ${st.chapters.length} written</span>` : ''}</div><div class="rm__chips">${chips}</div>` : ''}
        ${list('First principles you build', st.learn)}
        ${list('Problems you will be able to solve', st.solve)}
        ${st.checkpoint ? `<div class="box box--tip rm__check"><div class="box__label">${icon('paper')} Checkpoint on paper · no clock</div><p>${esc(st.checkpoint)}</p></div>` : ''}
        ${also ? `<div class="rm__label">Read alongside</div><div class="rm__chips">${also}</div>` : ''}
      </div>
    </li>`;
  }).join('');
  return {
    title: `${sub.name} · Roadmap`, tab: 'subjects', back, backLabel: sub.name, unitColour: sub.colour,
    actions: `<button class="icon-btn hide-phone" type="button" onclick="window.print()" aria-label="Print" title="Print">${icon('print')}</button>`,
    html: html`<div class="rm" style="--unit:#${sub.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${esc(rm?.title || 'Roadmap')}</h1>
      ${rm?.intro ? raw(`<p class="t-2 t-subhead mb-4">${esc(rm.intro)}</p>`) : ''}
      ${rm?.how?.length ? raw(`<div class="card card--tint mb-4"><div class="t-headline">How to work through a stage</div><ol class="rm__how">${rm.how.map((h) => `<li>${esc(h)}</li>`).join('')}</ol></div>`) : ''}
      ${stages ? raw(`<ol class="rm__stages">${stages}</ol>`) : emptyState({ icon: 'route', title: 'No roadmap yet' })}
      ${rm?.paper ? raw(`<div class="card card--tint mt-6"><div class="t-headline">${icon('paper')} On paper</div><p class="t-footnote mt-2" style="margin-bottom:0">${esc(rm.paper)}</p></div>`) : ''}
    </div>`,
  };
}
