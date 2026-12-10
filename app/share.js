// Share ng (or one page of it) with friends: the phone's share sheet where there is one (Web Share API),
// otherwise a small sheet with WhatsApp and Copy link. The link is the public site; a friend who is not a member
// lands on Sign in / Join and, once signed in, goes straight to the page that was shared.
// Nothing personal goes into the message: no nickname, no class, no progress.
import { openSheet, toast, haptic, icon, esc } from './ui.js';

/** The site's own address (https://thinkneer.github.io/ng/ on the live site), without any route. */
export function siteUrl() { return location.origin + location.pathname.replace(/[^/]*$/, ''); }

const INVITE = 'ng is a free study app for CBSE Classes 9–12: clear notes, recall cards and practice on paper. No ads. Join free with a nickname:';

/**
 * Open the share sheet.
 * what = 'app' (invite to ng) or 'page' (this page: `title` names it).
 */
export async function share({ what = 'app', title = '' } = {}) {
  const page = what === 'page' && location.hash && !/^#\/?(home)?$/.test(location.hash);
  const url = page ? siteUrl() + location.hash : siteUrl();
  const text = page
    ? `${title ? `“${title}” on ng` : 'This page on ng'}, a free study app for CBSE Classes 9–12. New to ng? Join free with a nickname, then the link opens it:`
    : INVITE;
  const heading = page ? 'Share this page' : 'Share ng';
  if (navigator.share) {
    try { await navigator.share({ title: page && title ? `${title} · ng` : 'ng · free study app', text, url }); haptic('success'); return; }
    catch (e) { if (e?.name === 'AbortError') return; } // the student closed the share sheet; anything else falls through to ours
  }
  const wa = `https://wa.me/?text=${encodeURIComponent(`${text} ${url}`)}`;
  const sh = openSheet({ title: heading, content: `
    <p class="t-subhead t-2">${esc(page ? 'Send a friend straight to this page.' : 'Pass ng on to friends from your class.')} If they are new, the link opens Join first; the admin approves each new member.</p>
    <div class="mt-4"><input type="text" readonly value="${esc(url)}" aria-label="Link" data-share-url></div>
    <div class="row mt-4" style="gap:var(--s-2);flex-wrap:wrap">
      <a class="btn" href="${esc(wa)}" target="_blank" rel="noopener" data-share-wa>${icon('message')} WhatsApp</a>
      <button class="btn btn--secondary" type="button" data-share-copy>${icon('note')} Copy link and message</button>
    </div>` });
  sh.body.querySelector('[data-share-wa]').addEventListener('click', () => setTimeout(() => sh.close(), 300));
  sh.body.querySelector('[data-share-copy]').addEventListener('click', async () => {
    const all = `${text} ${url}`;
    try { await navigator.clipboard.writeText(all); }
    catch { const i = sh.body.querySelector('[data-share-url]'); i.value = all; i.select(); document.execCommand?.('copy'); i.value = url; }
    haptic('success'); sh.close(); toast('Copied. Paste it in any chat.');
  });
}
