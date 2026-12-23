// #/topics: every article by topic, Hindi and English together. The admin also sees the links they pasted (app/daily.js).
import { html, raw, icon, esc, largeTitle, ensureCss } from '../ui.js';
import { canSee } from '../articles.js';
import { allReads } from '../daily.js';

const row = (p) => `<li><a class="pressable" href="${esc(p.href)}"><span class="lb-toc__t"${p.lang === 'hi' ? ' lang="hi"' : ''}>${esc(p.title)}</span>
  <span class="lb-toc__by t-footnote t-2">${p.en ? `${esc(p.en)}, in Hindi · ` : ''}${esc(p.by)}${p.minutes ? ` · ${p.minutes} min` : ''}${p.mine ? ' · only you' : ''}</span>${icon('chevronRight', { class: 'chev' })}</a></li>`;

export async function topics() {
  await ensureCss('styles/library.css');
  const d = await allReads();
  const parts = [...d.topics, { id: '', name: 'Not sorted yet', line: 'Links you pasted. They get a topic at the next check, or choose one in My articles.' }];
  return {
    title: 'Daily read', largeTitle: true, tab: 'home', back: '#/home', backLabel: 'Home',
    html: html`${largeTitle('Daily read', { eyebrow: 'All articles by topic' })}
      ${raw(parts.map((t) => ({ t, of: d.pieces.filter((p) => p.topic === t.id) })).filter((x) => x.of.length)
        .map(({ t, of }) => `<section class="lb-toc topic" aria-labelledby="topic-${t.id || 'new'}"><h2 class="topic__t" id="topic-${t.id || 'new'}">${esc(t.name)}</h2><p class="t-footnote t-2">${esc(t.line)}</p><ul>${of.map(row).join('')}</ul></section>`).join(''))}
      ${canSee() ? raw('<p class="mt-6"><a class="btn btn--secondary btn--sm" href="#/articles">Paste a link</a></p>') : ''}`,
  };
}
