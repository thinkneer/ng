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

/** True when the admin fixed the member's class (the class picker is then hidden). */
export const classLocked = () => !!access().cls;
