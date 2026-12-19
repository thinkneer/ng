# Vendored libraries (pinned)

| Library | Version | Licence | Files |
|---|---|---|---|
| marked | 14.1.3 | MIT | marked.esm.js |
| DOMPurify | 3.1.7 | Apache-2.0 / MPL-2.0 | purify.es.mjs |
| KaTeX | 0.16.11 | MIT | katex/katex.mjs, katex/katex.min.css, katex/contrib/auto-render.mjs, katex/contrib/mhchem.mjs, katex/fonts/*.woff2 |
| pdf.js (pdfjs-dist, legacy build) | 4.10.38 | Apache-2.0 | pdfjs/pdf.min.mjs, pdfjs/pdf.worker.min.mjs, pdfjs/LICENSE (loaded only by My books, to read a student's own PDF on the device) |
| @supabase/supabase-js | 2.119.0 | MIT | supabase.mjs (esbuild bundle, ESM; loaded only in db mode) |

Served from the repo so the site works offline and never depends on a CDN. To upgrade: `npm i <pkg>@<version>` in a scratch folder, copy the same files here, update this table and bump `CACHE_VERSION` in `sw.js`.

## fonts/
Literata (v40, Google Fonts, latin + latin-ext, roman + italic, variable 400–700) and Noto Serif Devanagari (v34, devanagari subset, variable 400–700), woff2 from fonts.gstatic.com, 19 Dec 2026. SIL Open Font License 1.1 (`OFL-*.txt`). Faces in `styles/fonts.css`.
