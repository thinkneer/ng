// The textbook's part of a full text (Niyaz, 23 Dec 2026: "only show what's in NCERT and allow to go further deeper").
// chapter.json → full_text.textbook names the first and last line NCERT prints; …/<chapter>/text shows just that part
// and …/<chapter>/text/full the whole work. Shared by the reader and scripts/build-index.mjs.

/** The part of fulltext.md from the line starting with `from` to the end of the line starting with `to`, or null. */
export function extract(src, { from, to }) {
  const lineAt = (s, start) => { if (src.startsWith(s, start)) return start; const i = src.indexOf('\n' + s, start); return i < 0 ? -1 : i + 1; };
  const a = lineAt(from, 0), b = a < 0 ? -1 : lineAt(to, a);
  if (b < 0) return null;
  const eol = src.indexOf('\n', b);
  let out = src.slice(a, eol < 0 ? src.length : eol).replace(/\\$/, '');
  // cut inside a verse block: give the part its own opening and closing tags
  const opens = (s) => (s.match(/<div class="verse">/g) || []).length - (s.match(/<\/div>/g) || []).length;
  if (opens(src.slice(0, a)) > 0) out = `<div class="verse">\n\n${out}`;
  if (opens(out) > 0) out += '\n\n</div>';
  return out + '\n';
}
