// Admin dashboard (#/admin, db mode): approve members as student or teacher, pause / restore, class & subjects, new member, reset password, delete.
import { html, raw, icon, esc, toast, haptic, emptyState, openSheet } from '../ui.js';
import { data, className } from '../data.js';
import { session, NICK_RE, isDbMode } from '../auth.js';
import { db, errText } from '../db.js';

export async function admin() {
  const s = session();
  if (s?.role !== 'admin') return { title: 'Not found', tab: 'more', html: emptyState({ icon: 'lock', title: 'Admins only' }) };
  if (await isDbMode()) return adminDb();
  // The local test server has no database: members there are fixed in data/users.json.
  return { title: 'Admin', tab: 'more', back: '#/more', html: emptyState({ icon: 'lock', title: 'Admin works on the live site', text: 'Members are approved in the database. This copy of the app runs without it.' }) };
}

/* ======================================================================
   Database mode: members live in Supabase (profiles). Approve, set role, pause — saved instantly.
   ====================================================================== */
async function adminDb() {
  const c = await db();
  const { data: rows, error } = await c.from('profiles').select('id, nickname, role, status, class, stream, subjects, created_at, approved_at').order('created_at', { ascending: false });
  const people = rows || [];
  const order = { pending: 0, approved: 1, suspended: 2 };
  people.sort((a, b) => order[a.status] - order[b.status] || a.nickname.localeCompare(b.nickname));
  const me = session()?.uid;
  const idx = await data.index();
  const byId = new Map(people.map((p) => [p.id, p]));
  const access = (u) => `${classLabel(idx, u.class, u.stream)} · ${subjectsLabel(idx, u)}`;
  const when = (d) => (d ? new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }) : '');
  const row = (u) => `<div class="list__item has-leading list__item--stack" data-id="${esc(u.id)}" data-nick="${esc(u.nickname)}">
      <span class="list__leading" style="--unit:${u.status === 'approved' ? (u.role === 'student' ? 'var(--accent)' : '#6A3FA0') : '#8795AB'}">${esc(u.nickname.slice(0, 2).toUpperCase())}</span>
      <span class="list__body"><span class="list__title">${esc(u.nickname)} ${u.role !== 'student' ? `<span class="badge badge--new">${esc(u.role)}</span>` : ''}${u.status === 'pending' ? ' <span class="badge badge--soon">awaiting</span>' : u.status === 'suspended' ? ' <span class="badge">paused</span>' : ''}</span><span class="list__sub">${esc(u.role === 'admin' ? classLabel(idx, u.class, u.stream) + ' · sees everything' : access(u))} · ${u.status === 'approved' ? `since ${when(u.approved_at || u.created_at)}` : `asked ${when(u.created_at)}`}</span></span>
      ${u.id === me ? '' : `<span class="list__controls">
        ${u.role !== 'admin' ? `<button class="btn btn--sm btn--plain" type="button" data-access>${icon('lock')} Class &amp; subjects</button>` : ''}
        ${u.status !== 'pending' ? `<button class="btn btn--sm btn--plain" type="button" data-pw>Reset password</button>` : ''}
        ${u.status === 'pending' ? `<button class="btn btn--sm" type="button" data-set='{"status":"approved","role":"student"}'>Approve as student</button><button class="btn btn--sm btn--secondary" type="button" data-set='{"status":"approved","role":"teacher"}'>Approve as teacher</button>`
          : u.status === 'suspended' ? `<button class="btn btn--sm" type="button" data-set='{"status":"approved"}'>Restore</button>`
          : `<button class="btn btn--sm btn--plain" type="button" data-set='{"status":"suspended"}'>Pause</button>${u.role === 'teacher' ? `<button class="btn btn--sm btn--plain" type="button" data-set='{"role":"student"}'>Make student</button>` : u.role === 'student' ? `<button class="btn btn--sm btn--plain" type="button" data-set='{"role":"teacher"}'>Make teacher</button>` : ''}`}
        ${u.role !== 'admin' ? `<button class="btn btn--sm btn--plain" type="button" data-del style="color:var(--danger)">Delete</button>` : ''}
      </span>`}
    </div>`;
  const pending = people.filter((p) => p.status === 'pending').length;
  return {
    title: 'Admin', tab: 'more', back: '#/more',
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0">Admin</h1>
      ${error ? raw(`<div class="notice notice--warn mb-4">${icon('alert')}<div>${esc(errText(error))}</div></div>`) : ''}
      <div class="card mb-4"><div class="t-headline">${pending ? `${pending} awaiting approval` : 'No one waiting'}</div><p class="t-2 t-subhead mt-1">Members join themselves with a nickname, email and password, or you create them here with a username and temporary password (no email). You approve each joiner as a student or a teacher, and set the class and subjects they can open (<em>Class &amp; subjects</em>). Teachers can make groups and see their students’ progress. Changes apply the next time they open the app.</p>
        <button class="btn btn--block mt-4" type="button" id="new-member">${raw(icon('plusSquare'))} New member</button>
        <a class="btn btn--block btn--secondary mt-2" href="#/students">${raw(icon('user'))} Teachers &amp; students</a></div>
      <div class="list__header" style="padding-left:0">Members <span class="count">${people.filter((p) => p.status === 'approved').length} approved · ${people.filter((p) => p.role === 'teacher').length} teachers</span></div>
      ${people.length > 8 ? raw('<input type="search" id="m-search" placeholder="Find a nickname" aria-label="Find a nickname" class="mb-2">') : ''}
      <div class="list" id="members">${raw(people.map(row).join('') || '<div class="list__item t-2">No members yet</div>')}</div>
      <p class="t-footnote t-3 mt-4">Nicknames only are shown; emails stay in the sign-in system. Forgot a password? <em>Reset password</em> gives a new temporary one. <em>Delete</em> removes a member and all their data for good. Your own row has no buttons.</p>`,
    mount(el) {
      el.querySelector('#new-member').addEventListener('click', () => newMember(c, idx, people));
      el.querySelector('#m-search')?.addEventListener('input', (e) => { const q = e.target.value.trim().toLowerCase(); for (const r of el.querySelectorAll('#members [data-nick]')) r.hidden = !!q && !r.dataset.nick.toLowerCase().includes(q); });
      el.querySelector('#members').addEventListener('click', async (e) => {
        const ab = e.target.closest('[data-access]');
        if (ab) { editAccess(c, idx, byId.get(ab.closest('[data-id]').dataset.id)); return; }
        const pw = e.target.closest('[data-pw]');
        if (pw) { resetPassword(c, byId.get(pw.closest('[data-id]').dataset.id)); return; }
        const del = e.target.closest('[data-del]');
        if (del) { deleteMember(c, byId.get(del.closest('[data-id]').dataset.id)); return; }
        const b = e.target.closest('[data-set]'); if (!b) return;
        const item = b.closest('[data-id]'); const patch = JSON.parse(b.dataset.set);
        if (patch.status === 'suspended' && !confirm(`Pause ${item.dataset.nick}? They are signed out on their next open and can’t use the app until you restore them.`)) return;
        if (patch.status === 'approved') patch.approved_at = new Date().toISOString();
        b.disabled = true; const label = b.textContent; b.textContent = 'Saving…';
        const { error: err } = await c.from('profiles').update(patch).eq('id', item.dataset.id);
        if (err) { toast(errText(err), { duration: 6000 }); b.disabled = false; b.textContent = label; return; }
        haptic('success'); toast(`${item.dataset.nick}: ${patch.status === 'approved' ? `approved${patch.role ? ' as ' + patch.role : ''}` : patch.status ? 'paused' : 'now a ' + patch.role}`);
        setTimeout(() => location.reload(), 500);
      });
    },
  };
}

/* ---------- new member + reset password (db mode, needs supabase/migrations/005) ---------- */
/** Temporary passwords are read out by voice: lower-case letters and digits only (no capitals to get wrong),
 *  no look-alikes (l/1, o/0, i), shaped like "kmr7-p4tx" so it is easy to say and type. */
const makePassword = () => {
  const abc = 'abcdefghjkmnpqrstuvwxyz', dig = '23456789';
  const r = (set) => set[crypto.getRandomValues(new Uint32Array(1))[0] % set.length];
  const part = () => { const a = [r(abc), r(abc), r(abc), r(dig)]; return a.sort(() => crypto.getRandomValues(new Uint8Array(1))[0] - 128).join(''); };
  return `${part()}-${part()}`;
};

/** Sheet: create a member who is approved at once, like DAME Hub: username + temporary password, no email (needs 005). */
export function newMember(c, idx, people = []) {
  const options = streamsOf(idx);
  // default class: the one most members already have, else the first live one
  const tally = new Map();
  for (const p of people) { const k = options.find((o) => o.c.id === String(p.class) && (o.st.id === p.stream || o.st.id === 'general'))?.key; if (k && p.role === 'student') tally.set(k, (tally.get(k) || 0) + 1); }
  const common = [...tally].sort((a, b) => b[1] - a[1])[0]?.[0];
  const first = options.find((o) => o.key === common) || options.find((o) => o.st.status === 'live') || options[0];
  const panel = document.createElement('div');
  panel.innerHTML = `
    <p class="t-2 t-subhead">The person signs in with this username and the temporary password, and must choose a new password at the first sign-in. No email is needed.</p>
    <label for="nm-nick" class="mt-4">Username</label>
    <input id="nm-nick" maxlength="20" autocomplete="off" autocapitalize="none" spellcheck="false">
    <p class="t-footnote t-3 mt-1">3–20 letters, digits or _. It is also their nickname in the app: no real names.</p>
    <label for="nm-pass" class="mt-4">Temporary password</label>
    <div class="row" style="gap:var(--s-2)"><input id="nm-pass" class="grow" autocomplete="off" autocapitalize="none" spellcheck="false"><button class="btn btn--sm btn--secondary" type="button" id="nm-gen">Generate</button></div>
    <p class="t-footnote t-3 mt-1">At least 8 characters with letters and a number. Tell it to the person by voice, not in writing.</p>
    <fieldset class="mt-4" style="border:0;padding:0;margin-inline:0">
      <legend class="t-subhead" style="font-weight:600">Role</legend>
      <label class="check"><input type="radio" name="nm-role" value="student" checked><span class="grow">Student</span></label>
      <label class="check"><input type="radio" name="nm-role" value="teacher"><span class="grow">Teacher (can make groups and see progress)</span></label>
    </fieldset>
    <label for="nm-class" class="mt-2">Class</label>
    <select id="nm-class">
      ${options.map((o) => `<option value="${esc(o.key)}" ${o.key === first?.key ? 'selected' : ''}>${esc(o.label)}${o.st.status === 'live' ? '' : ' (coming soon)'}</option>`).join('')}
      <option value="${ANY}">Any class: they choose (for teachers)</option>
    </select>
    <p class="t-footnote t-3 mt-2">They get all subjects of the class; narrow it later with <em>Class &amp; subjects</em>.</p>
    <p class="auth__err mt-2" id="nm-err" role="alert" hidden></p>
    <button class="btn btn--block mt-4" type="button" id="nm-save">Create</button>`;
  const $ = (s) => panel.querySelector(s);
  const err = $('#nm-err');
  const fail = (m) => { err.textContent = m; err.hidden = false; haptic('medium'); };
  $('#nm-gen').addEventListener('click', () => { $('#nm-pass').value = makePassword(); });
  panel.addEventListener('change', (e) => { if (e.target.name === 'nm-role' && e.target.value === 'teacher' && $('#nm-class').value !== ANY) $('#nm-class').value = ANY; });
  let created = false;
  const sheet = openSheet({ title: 'New member', content: panel, onClose: () => { if (created) location.reload(); } });
  $('#nm-save').addEventListener('click', async (e) => {
    err.hidden = true;
    const nickname = $('#nm-nick').value.trim(), pass = $('#nm-pass').value;
    const role = panel.querySelector('[name="nm-role"]:checked').value;
    const [cls, stream] = $('#nm-class').value === ANY ? [ANY, ANY] : $('#nm-class').value.split('|');
    if (!NICK_RE.test(nickname)) return fail('Username: 3–20 letters, digits or _ (no spaces).');
    if (pass.length < 8 || !/[A-Za-z]/.test(pass) || !/\d/.test(pass)) return fail('Password: at least 8 characters with letters and a number.');
    e.target.disabled = true; e.target.textContent = 'Creating…';
    const { error } = await c.rpc('admin_create_user', { p_nickname: nickname, p_password: pass, p_role: role, p_class: cls, p_stream: stream, p_subjects: [] });
    if (error) {
      e.target.disabled = false; e.target.textContent = 'Create';
      return fail(setupHint(error));
    }
    created = true; haptic('success');
    panel.innerHTML = tempShown(nickname, pass, `${role === 'teacher' ? 'Teacher' : 'Student'} · ${classLabel(idx, cls, stream)} · approved.`);
    panel.querySelector('#tp-done').addEventListener('click', () => sheet.close());
  });
}

const SETUP_005 = 'One-time setup: run supabase/migrations/005_username_accounts.sql in the Supabase SQL Editor, then try again.';
const setupHint = (e) => (/could not find the function|in the schema cache/i.test(e?.message || '') ? SETUP_005 : errText(e));
/** What the admin reads out to the member once: username + temporary password. */
const tempShown = (nickname, pass, line, login = nickname) => `
  <div class="t-headline">${esc(nickname)} can sign in</div>
  <p class="t-2 t-subhead mt-1">${esc(line)} Tell them these by voice, not in writing. They choose their own password at the first sign-in. The password is not shown again.</p>
  <div class="card mt-4" style="background:var(--surface-2)">
    <div class="t-footnote t-2">${login.includes('@') ? 'Sign in with their email (not the nickname)' : 'Username'}</div><div class="t-title3 t-mono" style="user-select:all">${esc(login)}</div>
    <div class="t-footnote t-2 mt-2">Temporary password</div><div class="t-title3 t-mono" style="user-select:all;letter-spacing:.04em">${esc(pass)}</div>
  </div>
  <button class="btn btn--block mt-4" type="button" id="tp-done">Done</button>`;

/** Sheet: a new temporary password for a member (they choose their own at the next sign-in). */
function resetPassword(c, u) {
  const panel = document.createElement('div');
  panel.innerHTML = `
    <p class="t-2 t-subhead">${esc(u.nickname)} signs in with ${'their username (or email, if they joined with one)'} and this temporary password, then must choose a new one. Their current password stops working now.</p>
    <label for="rp-pass" class="mt-4">Temporary password</label>
    <div class="row" style="gap:var(--s-2)"><input id="rp-pass" class="grow" autocomplete="off" autocapitalize="none" spellcheck="false" value="${esc(makePassword())}"><button class="btn btn--sm btn--secondary" type="button" id="rp-gen">Generate</button></div>
    <p class="auth__err mt-2" id="rp-err" role="alert" hidden></p>
    <button class="btn btn--block mt-4" type="button" id="rp-save">Set temporary password</button>`;
  const $ = (s) => panel.querySelector(s);
  const sheet = openSheet({ title: 'Reset password', content: panel });
  $('#rp-gen').addEventListener('click', () => { $('#rp-pass').value = makePassword(); });
  $('#rp-save').addEventListener('click', async (e) => {
    const pass = $('#rp-pass').value, err = $('#rp-err');
    if (pass.length < 8 || !/[A-Za-z]/.test(pass) || !/\d/.test(pass)) { err.textContent = 'At least 8 characters with letters and a number.'; err.hidden = false; return; }
    e.target.disabled = true;
    const { data: login, error } = await c.rpc('admin_set_password', { p_user: u.id, p_password: pass });
    if (error) { e.target.disabled = false; err.textContent = setupHint(error); err.hidden = false; return; }
    haptic('success');
    // 006 returns what they type in "Username or email" (username, or their masked email); before 006 it returns nothing
    panel.innerHTML = tempShown(u.nickname, pass, 'New temporary password set.', typeof login === 'string' && login ? login : u.nickname);
    panel.querySelector('#tp-done').addEventListener('click', () => sheet.close());
  });
}

/** Sheet: delete a member for good (needs supabase/migrations/007). Typing the nickname confirms it. */
function deleteMember(c, u) {
  const panel = document.createElement('div');
  panel.innerHTML = `
    <p class="t-2 t-subhead">This deletes <strong>${esc(u.nickname)}</strong> and everything of theirs: sign-in, notes, comments, quiz answers, group places and progress. It cannot be undone. To stop them for a while, use <em>Pause</em> instead.</p>
    <label for="dl-nick" class="mt-4">Type ${esc(u.nickname)} to confirm</label>
    <input id="dl-nick" autocomplete="off" autocapitalize="none" spellcheck="false">
    <p class="auth__err mt-2" id="dl-err" role="alert" hidden></p>
    <button class="btn btn--block mt-4" type="button" id="dl-go" style="background:var(--danger)" disabled>Delete ${esc(u.nickname)}</button>`;
  const $ = (s) => panel.querySelector(s);
  openSheet({ title: 'Delete member', content: panel });
  $('#dl-nick').addEventListener('input', (e) => { $('#dl-go').disabled = e.target.value.trim().toLowerCase() !== u.nickname.toLowerCase(); });
  $('#dl-go').addEventListener('click', async (e) => {
    e.target.disabled = true; e.target.textContent = 'Deleting…';
    const { error } = await c.rpc('admin_delete_user', { p_user: u.id });
    if (error) {
      const err = $('#dl-err');
      err.textContent = /could not find the function|in the schema cache/i.test(error.message || '') ? 'One-time setup: run supabase/migrations/007_admin_delete_user.sql in the Supabase SQL Editor, then try again.' : errText(error);
      err.hidden = false; e.target.disabled = false; e.target.textContent = `Delete ${u.nickname}`; return;
    }
    haptic('success'); toast(`${u.nickname} deleted`);
    setTimeout(() => location.reload(), 500);
  });
}

/* ---------- class & subject access (db mode) ---------- */
const ANY = 'any';
const streamsOf = (idx) => idx.classes.flatMap((c) => c.streams.map((st) => ({ c, st, key: `${c.id}|${st.id}`, label: st.id === 'general' ? c.name : `${c.name} ${st.name}` })));
function classLabel(idx, cls, stream) {
  if (cls === ANY) return 'Any class';
  const hit = streamsOf(idx).find((x) => x.c.id === String(cls) && (x.st.id === stream || x.st.id === 'general'));
  return hit ? hit.label : className(cls);
}
function subjectsOfChoice(idx, cls, stream) {
  if (cls === ANY) { const m = new Map(); for (const { st } of streamsOf(idx)) for (const s of st.subjects) if (!m.has(s.id)) m.set(s.id, s); return [...m.values()]; }
  const hit = streamsOf(idx).find((x) => x.c.id === String(cls) && (x.st.id === stream || x.st.id === 'general'));
  return hit ? hit.st.subjects : [];
}
function subjectsLabel(idx, u) {
  const list = u.subjects || [];
  if (!list.length) return 'all subjects';
  const names = new Map(subjectsOfChoice(idx, u.class, u.stream).map((s) => [s.id, s.short || s.name]));
  return list.map((id) => names.get(id) || id).join(', ');
}

/** Sheet: pick the member's class (or "any") and which subjects they may open. Saves to profiles. */
export function editAccess(c, idx, u) {
  if (!u) return;
  const options = streamsOf(idx);
  const cur = u.class === ANY ? ANY : (options.find((x) => x.c.id === String(u.class) && (x.st.id === u.stream || x.st.id === 'general'))?.key || options[0]?.key);
  const panel = document.createElement('div');
  panel.innerHTML = `
    <label for="ac-class">Class</label>
    <select id="ac-class">
      ${options.map((o) => `<option value="${esc(o.key)}" ${o.key === cur ? 'selected' : ''}>${esc(o.label)}${o.st.status === 'live' ? '' : ' (coming soon)'}</option>`).join('')}
      <option value="${ANY}" ${cur === ANY ? 'selected' : ''}>Any class: they choose (for teachers)</option>
    </select>
    <fieldset class="mt-4" style="border:0;padding:0;margin-inline:0">
      <legend class="t-subhead" style="font-weight:600">Subjects they can open</legend>
      <label class="check mt-2"><input type="radio" name="ac-mode" value="all"><span class="grow">All subjects of the class</span></label>
      <label class="check"><input type="radio" name="ac-mode" value="some"><span class="grow">Only these:</span></label>
      <div id="ac-subjects" style="padding-left:2.25rem"></div>
    </fieldset>
    <p class="t-footnote t-3 mt-4">Applies the next time ${esc(u.nickname)} opens the app. Subjects not opened here disappear from their Subjects, Today, Practice, Recall, Cards and search.</p>
    <button class="btn btn--block mt-4" type="button" id="ac-save">Save</button>`;
  const sel = panel.querySelector('#ac-class'), box = panel.querySelector('#ac-subjects');
  const modeAll = panel.querySelector('[value="all"]'), modeSome = panel.querySelector('[value="some"]');
  const chosen = new Set(u.subjects || []);
  (chosen.size ? modeSome : modeAll).checked = true;
  const draw = () => {
    const [cls, stream] = sel.value === ANY ? [ANY, ANY] : sel.value.split('|');
    const subs = subjectsOfChoice(idx, cls, stream);
    box.innerHTML = subs.map((s) => `<label class="check"${modeAll.checked ? ' style="opacity:.5"' : ''}><input type="checkbox" value="${esc(s.id)}" ${chosen.has(s.id) ? 'checked' : ''} ${modeAll.checked ? 'disabled' : ''}><span class="grow">${esc(s.name)}</span>${s.status === 'live' ? '' : '<span class="badge badge--soon">soon</span>'}</label>`).join('') || '<p class="t-footnote t-2">No subjects listed for this class yet.</p>';
  };
  draw();
  sel.addEventListener('change', draw);
  panel.addEventListener('change', (e) => {
    if (e.target.name === 'ac-mode') draw();
    if (e.target.type === 'checkbox') { if (e.target.checked) chosen.add(e.target.value); else chosen.delete(e.target.value); }
  });
  const sheet = openSheet({ title: `${u.nickname}: class & subjects`, content: panel });
  panel.querySelector('#ac-save').addEventListener('click', async (e) => {
    const [cls, stream] = sel.value === ANY ? [ANY, ANY] : sel.value.split('|');
    const valid = new Set(subjectsOfChoice(idx, cls, stream).map((s) => s.id));
    const subjects = modeAll.checked ? [] : [...chosen].filter((id) => valid.has(id));
    if (modeSome.checked && !subjects.length) { toast('Tick at least one subject, or choose All subjects'); haptic('medium'); return; }
    e.target.disabled = true; e.target.textContent = 'Saving…';
    const { error } = await c.from('profiles').update({ class: cls, stream, subjects }).eq('id', u.id);
    if (error) { toast(errText(error), { duration: 6000 }); e.target.disabled = false; e.target.textContent = 'Save'; return; }
    haptic('success'); sheet.close();
    toast(`${u.nickname}: ${classLabel(idx, cls, stream)} · ${subjects.length ? subjects.length + ' subject' + (subjects.length > 1 ? 's' : '') : 'all subjects'}`);
    setTimeout(() => location.reload(), 600);
  });
}
