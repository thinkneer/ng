// Technical extras (admin decision, 10 Dec 2026): clean pages, no ornaments; the value is in the content.
//   …/<subject>/<chapter>/sheets   the chapter's sheets.md: derivation sheets laid out like a neat notebook page
//                                  (graph-paper ground, one sheet per page when printed) and famous problems with
//                                  our own worked solutions (folded until the student has tried on paper).
//   …/<subject>/timeline           the subject's timeline.json: big ideas in order, each linked to its chapter.
//   …/<subject>/stories            true stories behind the science (admin request, 13 Dec 2026): every story card
//                                  (<aside class="discovery discovery--story">) of the subject's notes, in chapter order.
import { html, raw, icon, esc, emptyState, haptic, paperBox } from '../ui.js';
import { data, routeFor, depthFirst } from '../data.js';
import { paperDone, setPaperDone } from '../blocks/kit.js';
import { store } from '../store.js';
import { state } from '../steps.js';

const slug = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '').slice(0, 48);

export async function chapterSheets({ cls, stream, sub, unit, ch }) {
  const base = routeFor(cls.id, stream.id, sub.id, ch.id);
  const key = `${sub.id}/${ch.id}`;
  const src = await data.sheets(sub, ch.id).catch(() => null);
  return {
    title: `Sheets · Ch ${ch.number}`, tab: 'subjects', back: base, backLabel: `Ch ${ch.number}`, unitColour: unit.colour,
    actions: src ? `<button class="icon-btn" type="button" data-print aria-label="Print sheets" title="Print sheets (A4)">${icon('print')}</button>` : '',
    html: html`<div class="nb-wrap" style="--unit:#${unit.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${/^## Derivation sheet/m.test(src || '') ? 'Derivation sheets and famous problems' : 'Famous problems'}</h1>
      <p class="t-2 t-subhead mb-4">${ch.number}. ${ch.title}. ${/^## Derivation sheet/m.test(src || '') ? 'Read a sheet once, cover it, and write it out by hand from the top. ' : ''}For a famous problem, try it on paper before you open our solution.</p>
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

/** The events of a timeline as <li> items in eras (subject timelines and Library books share it).
 *  chapterOf(e) → a chapter object or null; chapterChip(c) → its link; wrap: true returns the whole <ol>. */
export function timelineList(events, { colour, picBase, chapterOf = () => null, chapterChip = () => '', wrap = true }) {
  const era = (y) => (y < 0 ? 'Before the Common Era' : y < 1000 ? '1 – 999 CE' : y < 1600 ? '1000 – 1599' : y < 1800 ? '1600 – 1799' : y < 1900 ? '1800 – 1899' : y < 1950 ? '1900 – 1949' : '1950 onwards');
  const wide = (im) => !!im && im.width > im.height * 1.25; // maps, diagrams, manuscripts: full width under the text
  const pic = (im) => (im ? `<figure class="tl__pic${wide(im) ? ' tl__pic--wide' : ''}"><img src="${esc(`${picBase}/${im.file}`)}" alt="${esc(im.alt)}" loading="lazy" width="${im.width}" height="${im.height}"><figcaption>${esc(im.credit)}</figcaption></figure>` : '');
  let lastEra = null;
  const items = events.map((e) => {
    const c = chapterOf(e);
    const head = era(e.year) !== lastEra ? `<li class="tl__era">${esc((lastEra = era(e.year)))}</li>` : '';
    const year = e.year < 0 ? `${-e.year} BCE` : `${e.circa ? 'c. ' : ''}${e.year}`;
    return `${head}<li class="tl__item"${e.chapter ? ` data-ch="${esc(e.chapter)}"` : ''} style="--unit:#${c?.unitObj?.colour || colour}">
      <div class="tl__year tnum">${esc(year)}</div>
      <div class="tl__main">${wide(e.image) ? '' : pic(e.image)}<div class="tl__who">${esc(e.who)}${e.where ? ` <span class="t-2">· ${esc(e.where)}</span>` : ''}</div>
        <div class="tl__idea">${esc(e.idea)}</div>
        ${e.then ? `<div class="tl__then t-2">${esc(e.then)}</div>` : ''}
        ${wide(e.image) ? pic(e.image) : ''}
        <div class="tl__links">${c ? chapterChip(c) : ''}${e.further ? `<a class="chip chip--outline" href="${esc(e.further.url)}"${/^https?:/.test(e.further.url) ? ' target="_blank" rel="noopener"' : ''}>${esc(e.further.label)}</a>` : ''}</div></div>
    </li>`;
  }).join('');
  return wrap ? (items ? `<ol class="tl">${items}</ol>` : '') : items;
}

/** chId: opened from a chapter's Extras: starts at that chapter's first event, and Back goes to the chapter. */
export async function subjectTimeline({ cls, stream, sub, chId = null }) {
  const from = chId ? data.chapterOf(sub, chId).chapter : null;
  const back = routeFor(cls.id, stream.id, sub.id, from?.id);
  const tl = await data.timeline(sub).catch(() => null);
  const chapters = new Map(data.allChapters(sub).map((c) => [c.id, c]));
  const chLabel = (c) => (/^ch-/.test(c.id) ? `Ch ${c.number} · ${c.title}` : c.title); // English chapters have named ids
  const items = timelineList(tl?.events || [], { colour: sub.colour, picBase: sub.path, chapterOf: (e) => (e.chapter ? chapters.get(e.chapter) : null), chapterChip: (c) => (c.items?.notes ? `<a class="chip chip--outline" href="${routeFor(cls.id, stream.id, sub.id, c.id)}">${esc(chLabel(c))}</a>` : `<span class="chip tl__soon" title="Being written">${esc(chLabel(c))} · soon</span>`), wrap: false });
  return {
    title: `${sub.name} · ${depthFirst(cls.id) && !sub.roadmap ? 'Timeline guide' : 'Big ideas'}`, tab: 'subjects', back, backLabel: from ? `Ch ${from.number}` : sub.name, unitColour: sub.colour,
    actions: `<button class="icon-btn hide-phone" type="button" onclick="window.print()" aria-label="Print" title="Print">${icon('print')}</button>`,
    html: html`<div style="--unit:#${sub.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${esc(tl?.title || 'Big ideas timeline')}</h1>
      ${tl?.intro ? raw(`<p class="t-2 t-subhead mb-4">${esc(tl.intro)}</p>`) : ''}
      ${items ? raw(`<ol class="tl">${items}</ol>`) : emptyState({ icon: 'clock', title: 'No timeline yet' })}
      ${tl?.paper ? raw(paperBox(tl.paper, { cls: 'mt-6' })) : ''}
    </div>`,
    mount(el) {
      const at = from && el.querySelector(`.tl__item[data-ch="${CSS.escape(from.id)}"]`);
      if (at) requestAnimationFrame(() => requestAnimationFrame(() => at.scrollIntoView({ block: 'center' })));
    },
  };
}

export async function subjectStories({ cls, stream, sub }) {
  const back = routeFor(cls.id, stream.id, sub.id);
  const chapters = data.allChapters(sub);
  const order = new Map(chapters.map((c, i) => [c.id, i]));
  const list = [...(sub.stories || [])].sort((a, b) => order.get(a.chapter) - order.get(b.chapter));
  const byCh = new Map(chapters.map((c) => [c.id, c]));
  return {
    title: `${sub.name} · Stories`, tab: 'subjects', back, backLabel: sub.name, unitColour: sub.colour,
    html: html`<div style="--unit:#${sub.colour}">
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">True stories behind the science</h1>
      <p class="t-2 t-subhead mb-4">Real people, real mistakes, real luck: each story sits in the chapter where its idea is taught. Dates and facts are checked; where the popular version is wrong, the Myth check says so.</p>
      ${list.length ? raw(list.map((s) => { const c = byCh.get(s.chapter); return `<section class="prose stories__item" style="--unit:#${c?.unitObj.colour || sub.colour}" data-story="${esc(s.id)}" data-ch="${esc(s.chapter)}"><div class="stories__ph"><span class="discovery__kicker">${esc(s.kicker)}</span><b class="discovery__title">${esc(s.title)}</b></div></section><p class="mb-4"><a class="chip chip--outline" href="${routeFor(cls.id, stream.id, sub.id, s.chapter, 'read')}/${esc(s.id)}">Read it in Ch ${esc(c?.number ?? '')} · ${esc(c?.title || '')}</a></p>`; }).join('')) : emptyState({ icon: 'book', title: 'No stories yet' })}
    </div>`,
    async mount(el) {
      const { renderMarkdown } = await import('../markdown.js');
      const notes = new Map();
      for (const box of el.querySelectorAll('[data-story]')) {
        const ch = box.dataset.ch;
        if (!notes.has(ch)) notes.set(ch, data.notes(sub, ch).catch(() => ''));
        const src = await notes.get(ch);
        const m = src.match(new RegExp(`<aside class="discovery discovery--story" id="${box.dataset.story}">[\\s\\S]*?<\\/aside>`));
        if (!m) continue;
        const node = await renderMarkdown(m[0], { unitColour: byCh.get(ch)?.unitObj.colour || sub.colour, eager: true });
        box.replaceChildren(...node.childNodes);
      }
    },
  };
}

// Words on the roadmap page; roadmap.json → lang picks the set (Hindi books are read in Hindi).
const RM_WORDS = {
  en: { title: 'Roadmap', ch: 'Ch', soon: 'soon', being: 'Being written', chapters: 'Chapters', written: (a, b) => `${a} of ${b} written`, learn: 'First principles you build', solve: 'Problems you will be able to solve', check: 'Checkpoint on paper · no clock', also: 'Read alongside', howTitle: 'How to work through a stage', paper: 'Try this on paper', here: 'You are here', reached: (n, t) => `You are on stage ${n} of ${t}.`, all: 'Every stage is done.', how: 'A stage is done when you have read each of its chapters.' },
  hi: { title: 'रोडमैप', ch: 'पाठ', soon: 'जल्द', being: 'लिखा जा रहा है', chapters: 'पाठ', written: (a, b) => `${b} में से ${a} लिखे गए`, learn: 'इस क़दम पर आप सीखेंगे', solve: 'इसके बाद आप कर सकेंगे', check: 'काग़ज़ पर जाँच · कोई घड़ी नहीं', also: 'साथ में पढ़ें (पुस्तकालय)', howTitle: 'हर क़दम पर कैसे चलें', paper: 'काग़ज़ पर करके देखिए', here: 'आप यहाँ हैं', reached: (n, t) => `आप ${t} में से क़दम ${n} पर हैं।`, all: 'सारे क़दम पूरे हो गए।', how: 'किसी क़दम के सारे पाठ पढ़ लेने पर वह क़दम पूरा माना जाता है।' },
};

/** …/<subject>/roadmap: a depth-first book's way through, stage by stage (admin decision, 12 Dec 2026).
 *  Each stage: what you will understand, the chapters, the first principles it builds, the real problems you can then
 *  solve, and one checkpoint problem worked on paper with no clock. */
export async function subjectRoadmap({ cls, stream, sub }) {
  const back = routeFor(cls.id, stream.id, sub.id);
  const rm = await data.roadmap(sub).catch(() => null);
  const L = { ...(RM_WORDS[rm?.lang] || RM_WORDS.en), ...(rm?.rule ? { how: rm.rule } : {}) }; // a book may say what "done" means
  const chapters = new Map(data.allChapters(sub).map((c) => [c.id, c]));
  const p = store.progress();
  const learnt = (id) => { const c = chapters.get(id); return !!c && state(sub, c, p).read; };
  const list = (title, items) => (items?.length ? `<div class="rm__label">${title}</div><ul class="rm__list">${items.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : '');
  // Where the learner has reached: a stage is done when every written chapter in it has been read.
  const done = (rm?.stages || []).map((st) => { const w = (st.chapters || []).filter((id) => chapters.get(id)?.items?.notes); return w.length > 0 && w.every(learnt); });
  const here = done.indexOf(false);
  const stages = (rm?.stages || []).map((st, i) => {
    const chips = (st.chapters || []).map((id) => {
      const c = chapters.get(id); if (!c) return '';
      const ready = c.items?.notes;
      return ready ? `<a class="chip ${learnt(id) ? 'is-on' : 'chip--outline'}" href="${routeFor(cls.id, stream.id, sub.id, c.id)}">${learnt(id) ? icon('check', { size: 12 }) + ' ' : ''}${L.ch} ${c.number} · ${esc(c.title)}</a>` : `<span class="chip rm__soon" title="${L.being}">${L.ch} ${c.number} · ${esc(c.title)} · ${L.soon}</span>`;
    }).join('');
    const written = (st.chapters || []).filter((id) => chapters.get(id)?.items?.notes).length;
    const also = (st.also || []).map((a) => `<a class="chip chip--outline" href="${esc(a.url)}"${/^https?:/.test(a.url) ? ' target="_blank" rel="noopener"' : ''}>${esc(a.label)}</a>`).join('');
    return `<li class="rm__stage${done[i] ? ' is-done' : ''}${i === here ? ' is-here' : ''}" id="stage-${esc(st.id)}">
      <div class="rm__num tnum">${done[i] ? icon('check', { size: 16 }) : i + 1}</div>
      <div class="rm__main card">
        ${i === here ? `<div class="rm__here">${L.here}</div>` : ''}
        <h2 class="rm__title">${esc(st.title)}</h2>
        <p class="rm__goal">${esc(st.goal)}</p>
        ${st.chapters?.length ? `<div class="rm__label">${L.chapters}${written < st.chapters.length ? ` <span class="t-3">· ${L.written(written, st.chapters.length)}</span>` : ''}</div><div class="rm__chips">${chips}</div>` : ''}
        ${list(L.learn, st.learn)}
        ${list(L.solve, st.solve)}
        ${st.checkpoint ? paperBox(st.checkpoint, { label: L.check, cls: 'rm__check' }) : ''}
        ${also ? `<div class="rm__label">${L.also}</div><div class="rm__chips">${also}</div>` : ''}
      </div>
    </li>`;
  }).join('');
  const reached = rm?.stages?.length ? (here === -1 ? L.all : L.reached(here + 1, rm.stages.length)) : '';
  return {
    title: `${sub.name} · ${L.title}`, tab: 'subjects', back, backLabel: sub.name, unitColour: sub.colour,
    actions: `<button class="icon-btn hide-phone" type="button" onclick="window.print()" aria-label="Print" title="Print">${icon('print')}</button>`,
    html: html`<div class="rm" style="--unit:#${sub.colour}"${rm?.lang ? ` lang="${esc(rm.lang)}"` : ''}>
      <h1 class="t-title" style="margin:var(--s-4) 0 var(--s-1)">${esc(rm?.title || L.title)}</h1>
      ${rm?.intro ? raw(`<p class="t-2 t-subhead mb-4">${esc(rm.intro)}</p>`) : ''}
      ${reached ? raw(`<div class="rm__progress mb-4"><div class="rm__bar" role="progressbar" aria-valuemin="0" aria-valuemax="${rm.stages.length}" aria-valuenow="${done.filter(Boolean).length}" aria-label="${esc(reached)}"><span style="width:${Math.round(100 * done.filter(Boolean).length / rm.stages.length)}%"></span></div><p class="t-footnote t-2 mt-2" style="margin-bottom:0">${esc(reached)} ${esc(L.how)}</p></div>`) : ''}
      ${rm?.how?.length ? raw(`<div class="card card--tint mb-4"><div class="t-headline">${L.howTitle}</div><ol class="rm__how">${rm.how.map((h) => `<li>${esc(h)}</li>`).join('')}</ol></div>`) : ''}
      ${stages ? raw(`<ol class="rm__stages">${stages}</ol>`) : emptyState({ icon: 'route', title: 'No roadmap yet' })}
      ${rm?.paper ? raw(paperBox(rm.paper, { label: L.paper, cls: 'mt-6' })) : ''}
    </div>`,
  };
}
