import { html, raw, icon, largeTitle, esc, listItem, toast, haptic, openSheet } from '../ui.js';
import { data, className, depthFirst } from '../data.js';
import { store } from '../store.js';
import { setShowAll, showAll } from '../steps.js';
import { classLocked } from '../access.js';
import { applyTheme } from '../theme.js';
import { pwa } from '../pwa.js';
import { signOut, session, isDbMode, maskedEmail, setNewPassword, signOutEverywhere } from '../auth.js';
import { errText } from '../db.js';


export async function more(route) {
  const sub = route.sub || null;
  if (sub === 'settings') return settings();
  if (sub === 'about') return about();
  if (sub === 'access' || sub === 'account') return access();
  if (sub === 'install') { pwa.promptInstall(); return hub(); }
  return hub();
}

async function hub() {
  const s = store.settings;
  const dbMode = await isDbMode();
  const cls = s.class ? `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + cap(s.stream) : ''}` : 'Not chosen';
  return {
    title: 'More', largeTitle: true, tab: 'more',
    html: html`${largeTitle('More')}
      <div class="list">
        ${listItem({ href: '#/more/settings', title: 'Settings', sub: `${cls} · subjects, light or dark, how chapters open`, leading: icon('settings'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: '#/progress', title: 'Progress & backup', sub: 'Chapters done and lines learnt; export or import', leading: icon('progress'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: '#/timetable', title: 'Timetable', sub: 'Your study week and the sessions you kept', leading: icon('calendar'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: '#/dictionary', title: 'Dictionary', sub: 'Every word you can tap in the notes', leading: icon('note'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: '#/mind', title: 'How to study', sub: 'How a chapter works, then ideas about how people learn', leading: icon('mind'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ href: '#/books', title: 'My books', sub: 'Your NCERT chapter PDFs, read inside ng; kept only on this phone', leading: icon('book'), leadingStyle: 'background:#2F6FDE;color:#fff' })}
        ${listItem({ title: 'Share ng with friends', sub: 'Send the link on WhatsApp or any app', leading: icon('share'), leadingStyle: 'background:#25A35A;color:#fff', attrs: 'data-share="app"', chevron: false })}
        ${pwa.installable ? listItem({ href: '#/more/install', title: 'Install app', sub: 'Full-screen, works offline', leading: icon('install'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' }) : ''}
      </div>
      ${session()?.role === 'admin' ? html`<div class="list__header">Admin</div><div class="list">${listItem({ href: '#/admin', title: 'Admin dashboard', sub: 'Approve requests · pause members', leading: icon('lock'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}${listItem({ href: '#/students', title: 'Teachers & students', sub: 'Groups · each student’s papers, marks and mistakes', leading: icon('user'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}${listItem({ href: '#/requests', title: 'Requests', sub: 'Chapters, upgrades and books you asked for · built every 4 hours', leading: icon('note'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}${listItem({ href: '#/articles', title: 'My articles', sub: 'Paste a link: read it here, with our notes beside it', leading: icon('note'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}${listItem({ href: '#/write', title: 'Writing', sub: 'Your own book. Only you can see this', leading: icon('highlight'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}</div>`
        : session()?.role === 'teacher' && session()?.db ? html`<div class="list__header">Teaching</div><div class="list">${listItem({ href: '#/students', title: 'My students', sub: 'Your groups · papers, marks, mistakes', leading: icon('user'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}</div>` : ''}
      <div class="list__header">Account</div>
      <div class="list">
        ${listItem({ href: '#/more/account', title: `Signed in as ${session()?.nickname || 'member'}`, sub: session()?.role === 'admin' ? 'Admin · account and sign out' : 'Account and sign out', leading: icon('user'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
      </div>
      <div class="list__header">About</div>
      <div class="list">
        ${listItem({ href: '#/more/about', title: 'About ng & privacy', sub: 'What is stored, and where', leading: icon('info'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
      </div>
      <p class="t-footnote t-3 mt-6 center">ng · free study app · members only</p>`,
  };
}

async function settings() {
  const s = store.settings;
  const subjects = s.class ? await data.liveSubjects(s.class, s.stream) : [];
  const theme = store.theme;
  return {
    title: 'Settings', tab: 'more', back: '#/more',
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0">Settings</h1>
      <div class="list__header">Class</div>
      <div class="list">${listItem({ href: '#/classes', title: s.class ? `${className(s.class)}${s.stream && s.stream !== 'general' ? ' · ' + cap(s.stream) : ''}` : 'Choose your class', sub: classLocked() ? 'Set by your admin' : 'Sets your subjects and plan', leading: icon('layers'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}</div>
      ${subjects.length ? html`<div class="list__header">My subjects</div><div class="card" data-subjects>
        ${subjects.map((x) => raw(`<label class="check"><input type="checkbox" value="${x.id}" ${!s.subjects?.length || s.subjects.includes(x.id) ? 'checked' : ''}><span class="grow">${esc(x.name)}</span>${depthFirst(s.class) ? '' : `<span class="badge" style="--unit:#${x.colour};color:var(--unit);background:color-mix(in srgb,var(--unit) 12%,transparent)">${x.theory_marks}</span>`}</label>`))}
        <p class="t-footnote t-3 mt-2">Untick a subject to drop it from School, Practice and the plan. Keep at least one.</p></div>` : ''}
      <div class="list__header">Appearance</div>
      <div class="card">
        <div class="segmented" style="position:static" role="radiogroup" aria-label="Theme" data-theme-picker>
          ${[['auto', 'System', 'auto'], ['light', 'Light', 'sun'], ['dark', 'Dark', 'moon']].map(([v, l, ic]) => raw(`<button class="segmented__btn" type="button" role="radio" data-theme="${v}" aria-checked="${theme === v}" aria-selected="${theme === v}">${icon(ic)} ${l}</button>`))}
        </div>
        <p class="t-footnote t-3 mt-3">Text size follows your phone or browser setting.</p>
      </div>
      <div class="list__header">Chapters</div>
      <div class="card row"><div class="grow"><div id="showall-l">Always show everything</div><p class="t-footnote t-2">A chapter opens step by step: Read, then Cards, then Paper. Turn this on to see all of it at once.</p></div><button class="switch" type="button" role="switch" data-always aria-labelledby="showall-l" aria-checked="${showAll(null)}"></button></div>
      <div class="list__header">Data</div>
      <div class="list">
        ${listItem({ href: '#/progress', title: 'Progress & backup', sub: 'Export or import your progress as a file', leading: icon('download'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)' })}
        ${listItem({ title: 'Clear everything on this device', sub: 'Settings, progress and your notes', leading: icon('trash'), leadingStyle: 'background:var(--danger-soft);color:var(--danger)', attrs: 'data-reset', chevron: false })}
      </div>`,
    mount(el) {
      el.querySelector('[data-subjects]')?.addEventListener('change', () => {
        const picked = [...el.querySelectorAll('[data-subjects] input:checked')].map((i) => i.value);
        if (!picked.length) { toast('Keep at least one subject'); el.querySelector('[data-subjects] input').checked = true; return; }
        store.setSettings({ subjects: picked }); haptic();
      });
      el.querySelector('[data-theme-picker]')?.addEventListener('click', (e) => {
        const b = e.target.closest('[data-theme]'); if (!b) return;
        store.theme = b.dataset.theme; applyTheme(); haptic();
        for (const x of el.querySelectorAll('[data-theme]')) { const on = x === b; x.setAttribute('aria-checked', on); x.setAttribute('aria-selected', on); }
      });
      el.querySelector('[data-always]')?.addEventListener('click', (e) => { const on = e.currentTarget.getAttribute('aria-checked') !== 'true'; setShowAll(null, on); e.currentTarget.setAttribute('aria-checked', String(on)); haptic(); });
      el.querySelector('[data-reset]')?.addEventListener('click', () => {
        const backup = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith('ng.')) backup[k] = localStorage.getItem(k); }
        for (const k of Object.keys(backup)) localStorage.removeItem(k);
        toast('Cleared this device', { action: 'Undo', duration: 6000, onAction: () => { for (const [k, v] of Object.entries(backup)) localStorage.setItem(k, v); location.reload(); } });
        setTimeout(() => { if (!localStorage.getItem('ng.settings')) location.hash = '#/home'; }, 6100);
      });
    },
  };
}

async function access() {
  const s = session();
  const dbMode = await isDbMode();
  const email = dbMode ? await maskedEmail().catch(() => '') : '';
  const roleName = s?.role === 'admin' ? 'Admin' : s?.role === 'teacher' ? 'Teacher' : 'Student';
  return {
    title: 'Account', tab: 'more', back: '#/more',
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0">Account</h1>
      <div class="card row"><span class="list__leading" style="--unit:var(--accent)">${raw(esc((s?.nickname || '?').slice(0, 2).toUpperCase()))}</span><div class="grow"><div class="t-headline">${s?.nickname || ''}</div><div class="t-2 t-footnote">${roleName} · ${!s?.class ? 'No class yet' : s.class === 'any' ? 'Any class' : className(s.class)}${s?.stream && s.stream !== 'general' ? ' ' + cap(s.stream) : ''}${email ? ` · ${email}` : ''}</div></div></div>
      <div class="list mt-4">
        ${dbMode ? listItem({ title: 'Change password', sub: 'Pick a new one; you stay signed in here', leading: icon('lock'), leadingStyle: 'background:var(--accent-soft);color:var(--accent-text)', attrs: 'data-changepw', chevron: false }) : ''}
        ${listItem({ title: 'Sign out', sub: dbMode ? 'This device only' : 'Your highlights and progress stay on this device', leading: icon('logout'), leadingStyle: 'background:var(--danger-soft);color:var(--danger)', attrs: 'data-signout', chevron: false })}
        ${dbMode ? listItem({ title: 'Sign out everywhere', sub: 'Every phone and computer signed in as you', leading: icon('logout'), leadingStyle: 'background:var(--danger-soft);color:var(--danger)', attrs: 'data-signout-all', chevron: false }) : ''}
      </div>
      <div class="card mt-6 stack-s">
        <div class="t-headline">How membership works</div>
        <p class="t-2 t-subhead">${dbMode ? 'You joined with a nickname, email and password; the admin approved you. Only your nickname is ever shown to others. One device is signed in at a time: signing in elsewhere signs this one out.' : 'Every member is a nickname the admin approved.'} Your highlights, notes, recall schedule and progress are saved on this device under your nickname; use Progress → export to move them.</p>
        <p class="t-2 t-subhead">${dbMode ? 'Forgot your password? Sign out, then use “Forgot password” on the sign-in page. To change your nickname or close your account, ask the admin.' : 'This is a static site: sign-in decides who uses the app, it is not a vault.'} Never put personal details in notes.</p>
      </div>`,
    mount(el) {
      el.querySelector('[data-signout]')?.addEventListener('click', async () => { await signOut(); toast('Signed out'); location.hash = '#/signin'; });
      el.querySelector('[data-signout-all]')?.addEventListener('click', async () => { await signOutEverywhere(); toast('Signed out everywhere'); location.hash = '#/signin'; });
      el.querySelector('[data-changepw]')?.addEventListener('click', () => {
        const sh = openSheet({ title: 'Change password', content: `<form id="cpw" novalidate>
            <label for="cp1">New password</label><input id="cp1" type="password" autocomplete="new-password" placeholder="At least 8 characters, letters and a number">
            <label for="cp2" class="mt-4">Again</label><input id="cp2" type="password" autocomplete="new-password">
            <p class="auth__err" id="cp-err" role="alert" hidden></p>
            <button class="btn btn--block mt-4" type="submit">Save</button></form>` });
        const f = sh.body.querySelector('#cpw'), err = sh.body.querySelector('#cp-err');
        f.addEventListener('submit', async (e) => {
          e.preventDefault(); err.hidden = true;
          const a = f.querySelector('#cp1').value, b = f.querySelector('#cp2').value;
          const bad = a.length < 8 ? 'At least 8 characters.' : !/[A-Za-z]/.test(a) || !/\d/.test(a) ? 'Use letters and at least one number.' : a !== b ? 'The two passwords don’t match.' : '';
          if (bad) { err.textContent = bad; err.hidden = false; return; }
          f.querySelector('button').disabled = true;
          try { await setNewPassword(a); sh.close(); toast('Password changed'); haptic('success'); }
          catch (ex) { err.textContent = errText(ex); err.hidden = false; f.querySelector('button').disabled = false; }
        });
      });
    },
  };
}

async function about() {
  return {
    title: 'About', tab: 'more', back: '#/more',
    html: html`<h1 class="t-title" style="margin:var(--s-4) 0">About ng</h1>
      <div class="prose">
        <p>A free study app for CBSE Classes 9–12, for school and board exams, with a Library in English and Hindi and books for what comes after school. Each chapter has three steps: read it, go through its cards, then put it on paper: draw, derive, solve and write answers by hand, the way the exam is marked. Then it is done. Formula sheets, more practice, worksheets to print and timed papers are there when you want them.</p>
        <p>No feeds, no points, no streaks. When the day’s work is done, ng says so and you can close the phone.</p>
        <h3>Honest labels</h3>
        <ul><li>Stars (★★★ / ★★ / ★) are <em>estimates</em> of how often a question type appears, not counts.</li><li>"PYQ (year)" only when verified; otherwise "PYQ-style".</li><li>Syllabus: the current rationalised CBSE syllabus for each class. Deleted topics are left out or marked "not in syllabus".</li><li>Board dates come from the CBSE date sheet; always recheck on cbse.gov.in.</li></ul>
        <h3>Privacy</h3>
        <ul><li><strong>Sign-in email and password:</strong> kept only by our sign-in service (Supabase Auth), to sign you in and reset your password. The app never shows it to anyone; the admin can see it in Supabase only to help with sign-in.</li><li><strong>Nickname, role and class:</strong> stored in our database. Your teachers see your nickname, role and class.</li><li><strong>Your study data</strong> (highlights, notes, your goal grid, recall, practice, mistakes, chapters done, papers and marks): saved on this device. Clearing the browser deletes it; export it from Progress to move it.</li><li><strong>Progress summary for your teachers:</strong> while you use the app, your phone saves a summary (papers and marks, timetable sessions and days kept, chapters read and done, lines learnt, mistakes and minutes of study) to our database. Only the teachers whose groups you are in and the admin can see it. Highlights, notes and your goal grid are never included.</li><li><strong>My books:</strong> textbook PDFs you add or get from NCERT are read and kept only on this phone. They are never uploaded, synced or shown to anyone. When a teacher shares a book with you, only the book’s NCERT file name and title are stored, seen by you, that teacher and the admin.</li><li>Photos of answer sheets sent for marking are used only to mark them and are never saved.</li><li>No ads, no tracking, no analytics. We never ask for your real name, phone, school or photo.</li></ul>
        <h3>Sources and copyright</h3>
        <p>Nothing here copies NCERT or CBSE text. We write our own notes, summaries and questions and link to <a href="https://ncert.nic.in/textbook.php" target="_blank" rel="noopener">ncert.nic.in</a> and <a href="https://cbseacademic.nic.in/" target="_blank" rel="noopener">cbseacademic.nic.in</a> for the originals.</p>
        <h3>Keyboard</h3>
        <p><span class="kbd">/</span> search chapters · <span class="kbd">Esc</span> close · reader: <span class="kbd">f</span> full screen, <span class="kbd">←</span> <span class="kbd">→</span> pages · recall: <span class="kbd">space</span> show, <span class="kbd">1</span> again, <span class="kbd">2</span> got it</p>
        <p class="t-footnote t-3">Made for students, free, with no ads and no tracking.</p>
      </div>`,
  };
}

function cap(s) { return s ? s[0].toUpperCase() + s.slice(1) : ''; }
