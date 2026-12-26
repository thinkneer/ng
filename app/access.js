// What a member may open (db mode only; the local test server is never limited). Since 10 Dec 2026 every class and subject is open to everyone;
// the admin's class only sets the member's own class (Today, plan, practice, hidden class picker).
//   profiles.class / stream : the member's class. "any" lets the member pick a class themselves (teachers).
//   profiles.subjects       : subject ids the member may open; empty = every subject of the class.
// Admins are never limited. Honest scope: this is access control for the app; the content files are public
// in the repo, so it decides what the app shows, not who could ever read a file.
import { store } from './store.js';

export function access() {
  const s = store.get('session', null) || {};
  if (!s.db || s.role === 'admin') return { limited: false, cls: null, stream: null, subjects: [] };
  const cls = s.class && s.class !== 'any' ? String(s.class) : null;
  return { limited: true, cls, stream: cls ? (s.stream || null) : null, subjects: Array.isArray(s.subjects) ? s.subjects : [] };
}

/** May this member open this class (and stream)? Every member may read every class (admin decision, 10 Dec 2026:
 *  Home shows all learning to everyone). The admin's class setting decides the member's own class (Today, plan,
 *  practice, the hidden class picker), not what they may read. */
export function classAllowed() { return true; }

/** May this member open this subject? Yes: every member may open every subject of every class (admin decision,
 *  10 Dec 2026: "it's for education"). The admin's class still sets the member's own class. */
export function subjectAllowed() { return true; }

/** Classes only the admin account sees (admin decisions: HVAC, 12 Dec 2026, is Niyaz's own area of work; Management, 23 Dec
 *  2026: "visible to only me"). Management is drawn maps only (app/maps.js) and has no entry in data/classes.json. Keep in step
 *  with data/classes.json → "visibility": "admin" (build-index checks it). Everyone else gets "page not found" for their
 *  routes and never sees them on Home, in search, the side panel or the Dictionary; their words live in an admin-only
 *  glossary (data/glossary/<class>/, #/glossary). The local test server is never limited.
 *  Honest scope: this is the app's view (the role comes from Supabase profiles, which members cannot change); the
 *  content files themselves are public in the repo and on GitHub Pages. */
export const ADMIN_ONLY_CLASSES = ['hvac', 'management'];
/** May this member see the class at all? */
export function classVisible(classId) {
  if (!ADMIN_ONLY_CLASSES.includes(String(classId))) return true;
  const s = store.get('session', null) || {};
  return !s.db || s.role === 'admin';
}

/** True when the admin fixed the member's class (the class picker is then hidden). */
export const classLocked = () => !!access().cls;

/** "Explained on X" and "Watch on YouTube" link cards (`<aside class="side-note x-link">` / `admin-link` in notes) are for the admin only (admin decision,
 *  15 Dec 2026: students get our redrawn explanation with a credit line; the links to X stay with the admin so nobody
 *  else is sent to the feed). markdown.js removes the cards for everyone else. The local test server shows them. */
export function seesXLinks() {
  const s = store.get('session', null) || {};
  return !s.db || s.role === 'admin';
}

/** Teaching tools (the Class view button, CLAUDE.md §4j) are offered to teachers and the admin; the page itself opens for any member. */
export function teaches() {
  const s = store.get('session', null) || {};
  return !s.db || s.role === 'admin' || s.role === 'teacher';
}
