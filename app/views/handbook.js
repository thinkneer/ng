// Your Handbook PDF: #/<class>/<subject>/handbook[/<chapter>] for a companion book (subject.json → handbook).
// The admin adds his own copy of the handbook; it stays on this phone (app/handbook.js). Each of our chapters shows
// the handbook's pages for it ("Pages") beside our notes ("Notes"), and the page viewer has a Notes button.
// Tapping a chapter opens it as reflowed text with our notes (…/<chapter>/book, app/views/books.js handbookBook).
import { html, raw, icon, esc, largeTitle, openSheet, toast, listItem } from '../ui.js';
import { data, routeFor } from '../data.js';
import { handbook, openHandbook, closeHandbook, findChapters, rangeOf, handbookDoc, dropHandbookDoc } from '../handbook.js';
import { openPage } from './books.js';

const MB = (n) => `${Math.round(n / 1048576)} MB`;
const docFor = handbookDoc; // one handbook open at a time (app/handbook.js)

export async function handbookRoute({ cls, stream, sub, chId }) {
  const hb = sub.handbook;
  const chapters = data.allChapters(sub);
  const rec = await handbook.get(sub.id);
  const base = routeFor(cls.id, stream.id, sub.id, 'handbook');
  const notesOf = (c) => routeFor(cls.id, stream.id, sub.id, c.id, 'read');
  const found = rec ? chapters.filter((c) => rec.starts[c.id]).length : 0;
  const rows = chapters.map((c) => {
    const r = rec && rangeOf(rec, chapters, c.id);
    const written = data.chapterReady(c);
    return listItem({
      title: `${c.number}. ${c.title}`,
      sub: esc([r ? `Handbook pages ${r.start}–${r.end}` : rec ? 'Not found in your PDF: tap to set its page' : 'Add your PDF to see its pages', written ? 'notes written' : 'notes coming'].join(' · ')),
      leading: String(c.number), leadingStyle: `background:#${sub.colour};color:#fff`,
      attrs: `data-ch="${esc(c.id)}"`,
      trailing: `${r ? '<button class="btn btn--plain btn--sm" type="button" data-pages>Pages</button>' : ''}<a class="btn btn--plain btn--sm" href="${esc(notesOf(c))}" data-notes>Notes</a>`, chevron: false,
    });
  }).join('');
  return {
    title: 'Your Handbook PDF', tab: 'subjects', back: routeFor(cls.id, stream.id, sub.id), backLabel: sub.name,
    html: html`${largeTitle('Your Handbook PDF', { eyebrow: `${hb.title}${hb.edition ? `, ${hb.edition}` : ''}` })}
      <div class="card">
        ${rec
          ? raw(`<p><strong>${esc(rec.name)}</strong> · ${rec.pages} pages · ${MB(rec.size)}. ${found} of ${chapters.length} chapters found${rec.how ? ` (from its ${rec.how})` : ''}.</p>`)
          : raw('<p>Add your own copy of the Handbook (a PDF, for example downloaded from your Drive). ng finds where each chapter starts by its title, then reads it as text with our notes in between.</p>')}
        <p class="t-footnote t-2">${raw(icon('lock', { size: 14 }))} The PDF stays on this phone and works offline. Nothing is uploaded, and no one else can see it.</p>
        <div class="row mt-3" style="gap:var(--s-2);flex-wrap:wrap">
          <button class="btn btn--unit" type="button" data-add style="--unit:#${sub.colour}">${raw(icon('plusSquare'))} ${rec ? 'Replace the PDF' : 'Add the Handbook PDF'}</button>
          ${rec ? raw('<button class="btn btn--plain" type="button" data-remove>Remove from this phone</button>') : ''}
        </div>
        <p class="t-footnote t-3 mt-2" data-status hidden></p>
      </div>
      <div class="list__header">Chapters</div><div class="list" data-list>${raw(rows)}</div>
      <input type="file" accept="application/pdf,.pdf" hidden data-file>`,
    async mount(el) {
      const status = el.querySelector('[data-status]');
      const say = (t) => { status.hidden = !t; status.textContent = t || ''; };
      const input = el.querySelector('[data-file]');
      el.querySelector('[data-add]').addEventListener('click', () => input.click());
      input.addEventListener('change', async () => {
        const file = input.files[0]; input.value = ''; if (!file) return;
        try {
          say('Opening the PDF…');
          const doc = await openHandbook(file);
          say('Finding the chapters…');
          const { starts, found: n } = await findChapters(doc, chapters, (f) => say(`Looking through the pages… ${Math.round(f * 100)} %`));
          const how = Object.values(starts).some((s) => s.how === 'pages') ? 'pages' : 'bookmarks';
          const pages = doc.numPages; closeHandbook(doc);
          say('Saving on this phone…');
          await handbook.save({ id: sub.id, name: file.name, size: file.size, pages, starts, how, added: Date.now(), blob: file });
          toast(`${n} of ${chapters.length} chapters found`);
          dispatchEvent(new HashChangeEvent('hashchange'));
        } catch (e) { say(/quota|full/i.test(String(e?.message || e)) ? 'Not enough space on this phone for the PDF.' : 'This file could not be read as a PDF.'); }
      });
      el.querySelector('[data-remove]')?.addEventListener('click', () => {
        const s = openSheet({ title: 'Remove the Handbook PDF?', content: '<p class="t-subhead">It comes off this phone. Our notes stay. You can add it again any time.</p><div class="row mt-4" style="gap:var(--s-2)"><button class="btn btn--plain" type="button" data-close>Keep it</button><button class="btn" type="button" data-yes style="background:var(--danger);color:#fff">Remove</button></div>' });
        s.body.querySelector('[data-yes]').addEventListener('click', async () => { s.close(); dropHandbookDoc(); await handbook.remove(sub.id); toast('Removed from this phone'); dispatchEvent(new HashChangeEvent('hashchange')); });
      });
      el.querySelector('[data-list]').addEventListener('click', (e) => {
        if (e.target.closest('[data-notes]')) return; // the Notes link navigates
        const row = e.target.closest('[data-ch]'); if (!row) return;
        e.preventDefault();
        const c = chapters.find((x) => x.id === row.dataset.ch);
        if (!rec) { toast('Add your Handbook PDF first'); return; }
        if (!rec.starts[c.id]) { setPage(rec, c); return; }
        if (e.target.closest('[data-pages]')) { showChapter(rec, c); return; }
        location.hash = routeFor(cls.id, stream.id, sub.id, c.id, 'book'); // the chapter as text, with our notes
      });
      if (chId) { const c = chapters.find((x) => x.id === chId); if (c && rec?.starts[c.id]) showChapter(rec, c); else if (c && rec) setPage(rec, c); }

      async function showChapter(r, c) {
        const range = rangeOf(r, chapters, c.id);
        let doc;
        try { doc = await docFor(r); } catch { toast('The PDF could not be opened'); return; }
        openPage(null, range.start, {
          doc,
          label: (n) => (n >= range.start && n <= range.end ? `Ch ${c.number} · ${n - range.start + 1}/${range.end - range.start + 1}` : `Page ${n}`),
          head: `<a class="icon-btn" href="${esc(notesOf(c))}" data-go aria-label="Our notes for Ch ${c.number}" title="Our notes">${icon('note')}</a><button class="icon-btn" type="button" data-go data-fix aria-label="Wrong page? Set where Ch ${c.number} starts" title="Wrong page?">${icon('flag')}</button>`,
        });
        setTimeout(() => document.querySelector('dialog.pv [data-fix]')?.addEventListener('click', () => setPage(r, c)), 0);
      }
      function setPage(r, c) {
        const cur = r.starts[c.id]?.page || '';
        const s = openSheet({ title: `Ch ${c.number}: where does it start?`, content: `<p class="t-subhead">Type the PDF page (as the page viewer counts them, 1 to ${r.pages}) where <strong>${esc(c.title)}</strong> starts.</p><input class="mt-3" style="width:100%" type="number" inputmode="numeric" min="1" max="${r.pages}" value="${cur}" data-page aria-label="Start page"><div class="row mt-4" style="gap:var(--s-2)"><button class="btn btn--plain" type="button" data-close>Cancel</button><button class="btn btn--unit" type="button" data-save style="--unit:#${sub.colour}">Save</button></div>` });
        s.body.querySelector('[data-save]').addEventListener('click', async () => {
          const p = Number(s.body.querySelector('[data-page]').value);
          if (!(p >= 1 && p <= r.pages)) { toast(`A page from 1 to ${r.pages}`); return; }
          await handbook.setStart(sub.id, c.id, p); s.close(); toast('Saved');
          dispatchEvent(new HashChangeEvent('hashchange'));
        });
      }
    },
  };
}
