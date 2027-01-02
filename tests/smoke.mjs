#!/usr/bin/env node
// Smoke test of the app shell: every main route opens on a phone-sized screen, as Class 9, Class 12 Science and HVAC,
// with no page error, no console error and no "This page could not load".
// Usage: node scripts/serve.mjs 4173 --test & node tests/smoke.mjs [baseUrl] [who]   (default http://localhost:4173/ng/)
// who = 9, 12 or hvac opens that part only, so the three can run side by side.
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

// Physics chapters listed on its subject page: counted from the content, so a new chapter does not break the check.
const PHYSICS_CHAPTERS = require('../content/class-12/science/physics/subject.json').units.flatMap((u) => u.chapters).length;

const BASE = process.argv[2] || 'http://localhost:4173/ng/';
const COMMON = ['/home', '/today', '/school', '/career', '/plan', '/subjects', '/classes', '/practice', '/progress', '/more', '/more/settings', '/more/about', '/more/account',
  '/mind', '/mind/pareto', '/dictionary', '/library', '/library/hi', '/library/shelf/en-beyond', '/library/shelf/en-pieces', '/library/shelf/en-stories', '/library/shelf/hi-articles', '/timetable', '/recall', '/cards/today', '/cards/mine', '/books', '/students', '/admin', '/write', '/requests', '/articles', '/guide', '/topics', '/goal', '/goal/example', '/works',
  '/9', '/10', '/12', '/12/science', '/12/english', '/11/english', '/hvac', '/feynman', '/ielts', '/languages', '/ai', '/ai/mile-1', '/ai/mile-1/watch', '/economics', '/management', '/no-such-page'];
const AS = {
  '9|general': ['/9/social-science', '/9/social-science/ch-01', '/9/social-science/ch-01/mustknow', '/9/social-science/ch-01/practice', '/9/social-science/ch-01/paper', '/9/english'],
  '12|science': ['/12/science/english-core/poem-03/text', '/12/science/english-core/poem-03/text/on', '/12/science/english-elective/poem-04/text/full', '/library/read/endymion', '/12/science/physics', '/12/science/physics/ch-09', '/12/science/physics/ch-09/read', '/12/science/physics/ch-09/mustknow',
    '/12/science/physics/ch-09/practice', '/12/science/physics/ch-09/paper', '/12/science/physics/ch-09/sheets', '/12/science/physics/ch-09/class', '/12/science/physics/ch-09/class/prism', '/12/science/physics/ch-06/read/story-faraday', '/12/science/physics/timeline/ch-06', '/12/science/physics/stories', '/12/science/physics/ch-09/cards', '/12/science/physics/ch-09/recall', '/12/science/physics/ch-09/recall/quick', '/12/science/biology/ch-19/cards',
    '/12/science/likely', '/12/science/physics/likely', '/12/science/physics/ch-02/likely', '/12/science/physics/formulas', '/12/science/physics/exam', '/12/science/physics/exam/P-01', '/12/science/chemistry/ch-01', '/12/science/english-core/flamingo-01/paper'],
  'hvac|general': ['/hvac/building/ahu', '/hvac/chiller', '/hvac/chiller/level-1', '/hvac/chiller/ph-chart', '/hvac/chiller/level-2', '/hvac/chiller/no-such-part', '/hvac/building/fcu', '/hvac/building/plant-room', '/hvac/building/cooling-coil', '/hvac/building/fins', '/hvac/building/compressor', '/hvac/building/slide-valve', '/hvac/building/fin-collar', '/hvac/building/vav-box', '/hvac/books', '/hvac/hvac-mastery', '/hvac/ashrae-companion', '/hvac/ashrae-companion/roadmap', '/hvac/ashrae-companion/handbook', '/hvac/ashrae-companion/handbook/ch-01', '/economics/map/shares', '/economics/map/government', '/economics/map/deposits', '/economics/map/no-such-part', '/economics/books', '/management/chain', '/management/lessons', '/management/lessons/goal', '/management/lessons/adventures', '/management/lessons/no-such-part', '/management/chain/links', '/management/chain/master', '/management/chain/no-such-part', '/economics/econ-first-principles', '/feynman/feynman-1', '/feynman/feynman-1/ch-01', '/ielts/ielts', '/ielts/ielts/ch-01', '/ielts/ielts/ch-05/practice', '/languages/hindi-foundations', '/languages/hindi-foundations/roadmap', '/languages/hindi-foundations/ch-01', '/languages/hindi-foundations/ch-02/practice', '/languages/hindi-foundations/ch-02/paper', '/languages/hindi-foundations/ch-02/cards', '/languages/english-foundations', '/languages/english-foundations/roadmap', '/languages/english-foundations/ch-01', '/languages/english-foundations/ch-02/practice', '/ai/pursuit-ai', '/ai/pursuit-ai/roadmap', '/ai/pursuit-ai/ch-01', '/ai/pursuit-ai/ch-01/practice', '/ai/pursuit-ai/ch-01/paper', '/ai/pursuit-ai/ch-01/sheets', '/ai/pursuit-ai/ch-01/read', '/ai/ng-llm', '/ai/ng-llm/roadmap', '/ai/ng-llm/ch-01', '/ai/ng-llm/ch-01/read'],
};

/** The daily pile: the same on Home, School and both old routes; lines and a picture card; at most 20; then "Done for today". */
async function dailyPile(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`pile: ${msg}`); };
  await page.goto(BASE + '#/more');
  await page.evaluate(async () => {
    const [{ store }, { data }, { cardsFrom }] = await Promise.all(['store', 'data', 'recall'].map((m) => import(`./app/${m}.js`)));
    const { subject: sub } = await data.resolve('12', 'science', 'physics'), recall = {};
    for (const ch of ['ch-01', 'ch-02']) for (const c of cardsFrom(await data.mustknow(sub, ch), { subject: 'physics', chapter: ch })) recall[c.id] = { box: 1, due: '2026-12-02', key: c.key };
    const card = (await data.cards(sub, 'ch-01'))[0].id;
    recall[`physics/ch-01/card:${card}`] = { box: 1, due: '2026-12-01', key: 'physics/ch-01', deck: 1 };
    store.saveProgress((p) => ({ ...p, tracker: {}, recall, pile: null, timetable: null }));
  });
  const text = async (r, sel) => { await page.goto(BASE + '#' + r); await page.waitForSelector(sel); return page.locator(sel).first().innerText(); };
  const home = await text('/home', '.home-task'), school = await text('/school', 'a.card[href="#/recall"]');
  say(/Today’s pile/.test(home) && /20 to recall/.test(home) && /20 to recall/.test(school), `Home: ${home} | School: ${school}`);
  for (const r of ['/cards/today', '/recall']) { const t = await text(r, '#rc-count:not(:empty)'); say(t === '1 of 20', `${r}: ${t}`); }
  say(await page.locator('.rc__prompt .dk__svg svg, .rc__prompt .dk__tex').count() === 1, 'the picture card is not drawn');
  for (let k = 1; k <= 20; k++) { await page.waitForFunction((n) => document.querySelector('#rc-count').textContent === `${n} of 20`, k); await page.click('[data-reveal]'); await page.click('[data-grade="1"]'); }
  say(/Done for today/.test(await text('/recall', '.rc__stage, .empty')), 'no "Done for today" after 20');
  await page.goto(BASE + '#/home'); await page.goto(BASE + '#/recall'); await page.waitForSelector('.empty');
  say(/Done for today/.test(await page.locator('.empty').innerText()), 'the pile opens again after 20 on the same day');
  say(!/pile/.test(await text('/home', '.home-task')), 'Home still offers the pile after 20');
}

/** Home at 1:08 PM with a morning session: not kept → the chapter being read, kept → "Done for today" and nothing under it.
 *  Then the three doors, and Career as a student: HVAC must not show anywhere. */
async function homeAndDoors(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`doors: ${msg}`); };
  await page.clock.setFixedTime(new Date(2026, 11, 22, 13, 8));
  const seen = async (log) => {
    await page.goto(BASE + '#/more');
    await page.evaluate(async (ttLog) => {
      const { store } = await import('./app/store.js');
      const slot = [{ id: 'morning', start: '09:00', mins: 45, subject: 'physics' }];
      store.saveProgress((p) => ({ ...p, tracker: {}, recall: {}, mycards: [], timetable: { v: 1, session: 45, brk: 10, days: {}, slots: Object.fromEntries([0, 1, 2, 3, 4, 5, 6].map((d) => [d, slot])) }, tt_log: ttLog }));
      store.set('reader.last', { cls: '12', stream: 'science', sub: 'physics', ch: 'ch-02', title: 'Potential', number: 2, subject: 'Physics', colour: '1F5FAD', f: 0, t: 1 });
    }, log);
    await page.goto(BASE + '#/home');
    await page.waitForSelector('.home-task');
    return page.evaluate(() => ({ task: document.querySelector('.home-task').innerText, under: !!document.querySelector('.card.continue'), doors: [...document.querySelectorAll('.door')].map((d) => d.getAttribute('href')).join(' ') }));
  };
  const missed = await seen({}), did = await seen({ '2026-12-22': { morning: 'done' } });
  say(!/Done for today/.test(missed.task) && /Continue reading/i.test(missed.task), `a session that passed without work shows: ${missed.task}`);
  say(/Done for today/.test(did.task) && !did.under, `a kept day shows: ${did.task}${did.under ? ' + Continue reading' : ''}`);
  say(did.doors === '#/school #/library #/career #/works #/goal #/guide', `doors on Home: ${did.doors}`);
  const list = async (route) => { await page.goto(BASE + '#' + route); await page.waitForSelector('.option, .career-row'); await page.waitForTimeout(300); return page.locator('#view').innerText(); };
  say(/HVAC/.test(await list('/career')), 'the admin does not see HVAC on Career');
  say(!/HVAC|AI\b|IELTS|Feynman/.test(await list('/school')), 'School still lists a class after Class 12');
  // the daily read (23 Dec 2026): one English article under the doors, the same all day; #/topics has Hindi too; pasted links for the admin only
  const daily = async () => { await page.goto(BASE + '#/more'); await page.goto(BASE + '#/home'); await page.waitForSelector('.daily__main'); return page.locator('.daily').evaluate((n) => ({ href: n.querySelector('a').getAttribute('href'), text: n.innerText })); };
  const topics = async () => { await page.goto(BASE + '#/more'); await page.goto(BASE + '#/topics'); await page.waitForSelector('.topic'); return page.locator('#view').innerText(); };
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('articles.local', [
    { id: 'a1', url: 'https://example.com/a', title: 'A pasted link', status: 'open', saved: true, topic: 'money', created_at: '2026-12-22T00:00:00Z' }, { id: 'a2', url: 'https://example.com/b', title: 'An unsorted link', status: 'open', saved: true, created_at: '2026-12-22T00:00:00Z' }]); });
  const one = await daily(), two = await daily(), all = await topics();
  say(one.href === two.href && /Daily read/.test(one.text) && !/[\u0900-\u097F]/.test(one.text), `the daily read: ${JSON.stringify([one, two])}`);
  say(await page.locator('.topic [lang="hi"]').count() === 3 && /A pasted link/.test(all) && /Not sorted yet/.test(all), 'the admin’s topics page misses the Hindi articles or a pasted link');
  await page.fill('#art-link', 'A fresh link https://example.com/fresh'); await page.click('#art-add button');
  await page.waitForFunction(() => /A fresh link/.test(document.querySelector('#topic-list section')?.innerText || '') && !document.querySelector('#art-add button').disabled);
  await page.evaluate(() => { const s = JSON.parse(localStorage.getItem('ng.session')); localStorage.setItem('ng.session', JSON.stringify({ ...s, db: true, role: 'student', class: 'any' })); });
  const theirs = await daily(), shared = await topics();
  say(/#\/library\/read\//.test(theirs.href) && !await page.locator('#art-add').count() && await page.locator('.topic').count() === 6 && !/pasted link|unsorted|only you|Paste/i.test(shared + theirs.text), 'a student sees one of the admin’s pasted links');
  const asStudent = await list('/career') + await list('/classes');
  say(/IELTS/.test(asStudent) && !/HVAC|cooling|Management/i.test(asStudent), 'a student sees HVAC or Management on Career or in the class picker');
}

/** The private guide with invented rows: pages, a question and its answer for the admin; no door and no page for anyone else. */
async function privateGuide(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`guide: ${msg}`); };
  const before = await page.evaluate(() => { const v = localStorage.getItem('ng.session'); localStorage.setItem('ng.session', JSON.stringify({ ...JSON.parse(v), db: false, role: 'admin' })); return v; });
  await page.goto(BASE + '#/home');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.local', [
    { id: 'p0', kind: 'page', slug: 'home', section: 'My title', sort: 0, title: 'Test guide', art: '<svg viewBox="0 0 10 10"><circle r="4"/></svg>', body: 'Front words.' },
    { id: 'p1', kind: 'page', slug: 'one', section: 'Part A', sort: 1, title: 'Page one', line: 'A line', body: ':::tip Try\nThis.\n:::\n\n```ng-video\nid: v\ntitle: A clip\nyoutube: https://www.youtube.com/watch?v=AAAAAAAAAAA\nchannel: C\n```' },
    { id: 'p5', kind: 'page', slug: 'tile', section: '', sort: 2, title: 'Tile', line: 'My line', art: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 6 5"><circle r="4"/></svg>', body: '-' },
    { id: 'p6', kind: 'page', slug: 'how-walk', section: '', sort: 2, title: 'Walk', art: '<svg viewBox="0 0 10 10"><circle r="4"/></svg>', body: '```ng-video\nid: w\ntitle: A walk\nyoutube: https://www.youtube.com/watch?v=AAAAAAAAAAA\nchannel: C\n```' },
    { id: 'p7', kind: 'page', slug: 'logo-rain-day', section: '', sort: 2, title: 'Rain day', art: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle r="4"/></svg>', body: '-' },
    { id: 'p2', kind: 'page', slug: 'day', section: '', sort: 2, title: 'Day', body: 'Weather: Sun | Rain | Wind\nMood: Good | Bad\n## Trip\nLeft: time\nBack: time\no Road: Smooth | Bumpy | Closed\n* Seen: words\n## Storm\nAt: time\n+ Came with: Hail | Thunder | Snow' },
    { id: 'd1', kind: 'ask', ask: 'Weather: Rain\nOld words', about: 'day:2026-01-02', body: '', status: 'done', created_at: '2026-01-02T00:00:00Z' },
    { id: 'p3', kind: 'page', slug: 'week', section: '', sort: 2, title: 'Week', body: 'Rain: Better | Same | Harder' },
    { id: 'p4', kind: 'page', slug: 'start', section: '', sort: 2, title: 'Start', body: 'Coat: do you have one?\nBoots: which colour?\n## The sky | Blue | Some | Grey | Both\nLook up.\nClouds: high or low | Fly a kite | Read inside' },
    { id: 'p8', kind: 'page', slug: 'summary', section: '', sort: 2, title: 'All of it', line: 'On one page', body: '-' },
    { id: 'n1', kind: 'ask', ask: 'Plan', about: 'plan:2026-01-03', body: '# Rain day\nTake an **umbrella**.\n\n### Walk\nplay: go\ntime: 5\nfor: Balance\n1. Ten steps.\n\n**Harder:** dance instead.\n\n**Say:** एक... दो... तीन! · Ready... steady... go!\n\n### Paint\ntime: 4\nOne page.\n\n## Trip\nTake **water**.', status: 'done', created_at: '2026-01-03T00:00:00Z' },
    { id: 'k1', kind: 'page', slug: 'deck-cards', section: '', sort: 3, title: 'Cards', body: '## main | एक | One | #F2B21B\nsun | सूरज | Sun\nsky | आसमान | Sky | >more\nsea | समुद्र | Sea\n## more | और | More | #3E8EDE\nstar | तारा | Star\nmoon | चाँद | Moon\n## do | करो | Do | #3FAE6A\nhop | कूदो | Hop\nspin | घूमो | Spin\nclap | ताली | Clap' },
    { id: 'k2', kind: 'page', slug: 'deck-art-1', section: '', sort: 3, title: 'Art', body: ['sun', 'sky', 'sea', 'star', 'moon', 'hop', 'spin', 'clap'].map((x) => `${x} <circle cx="50" cy="50" r="40"/>`).join('\n') },
    { id: 'k3', kind: 'page', slug: 'deck-songs', section: '', sort: 3, title: 'Songs', body: '## la | गीत | A song | sun | 400 | Sing it.\nC4 C4 *G4 | सूरज *आया | The sun is *up | sun' },
    { id: 'k4', kind: 'page', slug: 'deck-stories', section: '', sort: 3, title: 'Stories', body: '## day | दिन | A day | sun | Read it.\nsun+sky | सुबह हुई। | It is morning.\nmoon | रात हुई। | It is night.' },
    { id: 'a1', kind: 'ask', ask: 'First question', about: '', body: 'An **answer**.', status: 'done', created_at: '2026-12-01T00:00:00Z' }]); });
  // it opens on things to do: today's tasks with one button and the week, and no box to fill in
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__hero');
  await page.goto(BASE + '#/home'); await page.waitForSelector('.door--pic .door__pic'); say(await page.locator('.door--pic .door__s').innerText() === 'My line', 'the door has no line');
  await page.goto(BASE + '#/guide/day-' + await page.evaluate(async () => (await import('./app/views/guide.js')).ymd())); await page.waitForSelector('[data-act="0"] .gd__draw svg', { state: 'attached' }); await page.click('[data-act="0"] summary'); await page.waitForSelector('[data-act="0"] .ngv__play');
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__hero');
  say(await page.locator('.gd h1').innerText() === 'My title' && await page.locator('.gd__hero h2').innerText() === 'Rain day' && /2 tasks · 9 min/.test(await page.locator('.gd__hero').innerText()) && await page.locator('.gd__startbtn').innerText() === 'Start', "the front page does not open on today's tasks");
  say(await page.locator('.gd__hero .gd__logo img').count() === 1, "the day's own picture is missing");
  say(await page.locator('.gd__wk[aria-current]').count() === 1 && !await page.locator('.gd textarea, .gd input').count(), 'the week is missing, or the front page asks for notes');
  const kept = () => page.evaluate(async () => (await import('./app/store.js')).store.get('guide.local').filter((r) => /^day:/.test(r.about)).map((r) => [r.ask, r.status]));
  const saves = (n, text) => page.waitForFunction(async ([i, t]) => (await import('./app/store.js')).store.get('guide.local').filter((r) => /^day:/.test(r.about))[i]?.ask === t, [n, text]);
  // the tasks: a picture to touch, the real thing with its clock and extras, how it went, and an end
  // the picture cards: a board that says the word and opens its page, two taps to leave, a game, a song that waits, a story, an own card
  await page.click('.pk-door--wide'); await page.waitForSelector('.pk__board .pk__card');
  await page.click('[data-id="sun"]'); await page.waitForSelector('.pk__said img'); await page.click('[data-id="sky"]'); await page.waitForSelector('[data-id="star"]');
  say(await page.locator('.pk__said img').count() === 2 && /तारा/.test(await page.locator('.pk__board').innerText()), 'the board does not keep what was said, or does not open the page behind a card');
  await page.click('.pk__x >> nth=0'); say(/cards-talk/.test(page.url()), 'one short tap leaves the cards'); await page.click('[data-stay]'); await page.click('[data-x]'); say(await page.locator('.toast:has-text("leave")').count() === 0, 'a message covers the cards'); await page.click('[data-leave]'); await page.waitForSelector('.gd__hero');
  // a sheet of taps kept with the first answers, something that happens now and then, the page to print, and the day in cards
  await page.goto(BASE + '#/guide/sheet-0'); await page.click('.chip:text-is("Both")'); say(await page.locator('.gd__try').count() === 2, 'a sheet does not say what to try'); await page.waitForSelector('[data-saved]:has-text("Saved")');
  await page.goto(BASE + '#/guide/log-1'); await page.click('.chip:text-is("Hail")'); await page.click('.chip:text-is("Snow")'); await page.waitForSelector('[data-saved]:text-is("Saved")');
  await page.goto(BASE + '#/guide/summary'); await page.waitForSelector('.gd__paper dl');
  { const t = await page.locator('.gd__paper').innerText(); say(/Clouds\s+Both/.test(t) && /Came with: Hail, Snow/.test(t), `the page to print leaves something out: ${t.slice(0, 200)}`); }
  await page.goto(BASE + '#/guide/cards-day'); await page.waitForSelector('.pk__pick'); await page.waitForTimeout(600); await page.click('.pk__pick [data-id="star"]'); await page.click('.pk__pick [data-id="moon"]'); await page.click('[data-ok]'); await page.waitForSelector('.pk__big[data-id="star"]'); await page.waitForTimeout(600); await page.click('[data-done]'); await page.waitForSelector('.pk__big[data-id="moon"]'); await page.click('[data-done]'); say(await page.locator('.pk__big[data-id="moon"]').count() === 1, 'a quick second tap skips a card of the day'); await page.waitForTimeout(600); await page.click('[data-done]'); await page.waitForSelector('.pk__end');
  await page.goto(BASE + '#/guide/cards-do-two'); await page.waitForSelector('.pk__pair .pk__card >> nth=1'); for (let i = 0; i < 6; i++) { await page.waitForTimeout(700); await page.click('[data-done]'); } await page.waitForSelector('.pk__end'); await page.click('[data-again]'); say(await page.locator('.pk__end').count() === 1, 'a quick second tap starts the game again');
  await page.goto(BASE + '#/guide/cards-songs-la'); await page.click('[data-start]'); await page.waitForSelector('.pk__gap.is-turn'); await page.click('.pk__gap'); await page.waitForSelector('.pk__gap.is-full'); await page.waitForSelector('.pk__end');
  await page.goto(BASE + '#/guide/cards-stories-day'); await page.waitForSelector('.pk__pics[data-n="2"]'); await page.click('.pk__lang'); await page.waitForSelector('.pk__page b:text("It is morning.")'); await page.click('[data-next]'); await page.click('[data-next]'); await page.waitForSelector('.pk__end');
  await page.goto(BASE + '#/guide/cards-mine'); await page.fill('.pk-new [name="en"]', 'Boat'); await page.click('.pk-new button'); await page.waitForSelector('.pk-row:has-text("Boat")');
  await page.goto(BASE + '#/guide/cards-talk-own'); await page.waitForSelector('.pk__board:has-text("Boat")');
  await page.goto(BASE + '#/guide/cards-say'); await page.click('[data-way="find"]'); await page.click('.pk__set >> nth=0'); await page.waitForSelector('.pk__find .pk__card >> nth=1');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.lang', 'hi'); store.set('guide.way', undefined); });
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__startbtn');
  await page.click('.gd__startbtn'); await page.waitForSelector('.gp canvas');
  say((await page.locator('.gp__say button').allInnerTexts()).join('|') === 'एक... दो... तीन!|Ready... steady... go!' && !/play:/.test(await page.locator('.gp').innerText()), 'the game does not show its words');
  await page.click('.gp canvas'); await page.click('[data-real]'); await page.waitForSelector('.gp__how .prose');
  say(!/dance|time:|for:/.test(await page.locator('.gp').innerText()) && /Balance/.test(await page.locator('.gp').innerText()), 'a task shows its extras at once, or not what it helps');
  await page.click('[data-more="0"]'); await page.waitForSelector('[data-extra]:has-text("dance")'); await page.click('[data-sun] button'); await page.waitForSelector('[data-sun] canvas');
  await page.click('[data-went="Loved it"]'); await page.waitForSelector('.gp__h:text("Paint")'); await saves(1, 'Walk: Loved it');
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__startbtn:text("Carry on")'); await page.click('.gd__startbtn'); await page.waitForSelector('.gp__h:text("Paint")');
  await page.click('[data-went="Too hard"]'); await page.waitForSelector('.gp__h:text("That is all for today")'); await page.click('.gp a.gp__go');
  await page.waitForSelector('.gd__hero p:text("All done for today")'); await page.click('.gd__wk[aria-current]'); await page.waitForSelector('[data-act="1"] .prose', { state: 'attached' });
  say(/Loved it · Balance/.test(await page.locator('[data-act="0"] .gd__went').innerText()) && await page.locator('[data-intro] strong').count() === 1, "a day's plan does not show how it went");
  // the first questions, on a page of their own
  await page.goto(BASE + '#/guide/notes'); await page.fill('#gd-note', 'My note\n## not a label'); await page.fill('#gd-q1', 'Red'); await page.click('#gd-start [type=submit]'); await page.waitForSelector('.gd__hero');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); const r = store.get('guide.local'), x = r.find((y) => y.about === 'start'); if (x.ask !== 'My note\n## not a label\n\n## Boots\nRed\n\n## Clouds\nBoth') throw new Error(x.ask); x.created_at = '2026-01-01T00:00:00Z'; store.set('guide.local', r); });
  await page.goto(BASE + '#/guide/notes'); await page.waitForSelector('#gd-note');
  say(await page.inputValue('#gd-note') === 'My note\n## not a label' && await page.inputValue('#gd-q1') === 'Red', 'the first answers do not come back as written');
  // the day's notes: the weekly check, taps, a line
  await page.goto(BASE + '#/guide'); await page.click('.gd__today a[href="#/guide/log"] >> nth=0'); await page.waitForSelector('#gd-week');
  await page.click('#gd-week [data-tap="Rain|Better"]'); await page.click('#gd-week [data-tap="Rain|Same"]'); await page.click('#gd-week [type=submit]'); await page.waitForFunction(() => !document.querySelector('#gd-week') && document.querySelector('#gd-day'));
  say(await page.evaluate(async () => (await import('./app/store.js')).store.get('guide.local').find((r) => /^week:/.test(r.about))?.ask) === 'Rain: Same', 'the weekly check is not kept as one answer');
  await page.click('[data-tap="Weather|Sun"]'); await page.click('[data-tap="Weather|Wind"]');
  await page.fill('#gd-words', 'So: windy'); await page.click('#gd-day [type=submit]');
  await saves(1, 'Walk: Loved it\nPaint: Too hard\nWeather: Sun, Wind\nSo: windy');
  await page.click('[data-act="0"] summary'); await page.click('[data-tap="Walk|It was okay"]'); await saves(1, 'Walk: It was okay\nPaint: Too hard\nWeather: Sun, Wind\nSo: windy');
  say((await kept()).length === 2 && (await kept())[1][1] === 'open', "the day's note is not one open row");
  // a group of rows: its own words from the plan, one choice a row, two times and the last seven days
  await page.goto(BASE + '#/guide'); await page.click('.gd__log'); await page.waitForSelector('[data-group="0"][open] .prose strong');
  await page.fill('[data-val="Left"]', '21:30'); await page.fill('[data-val="Back"]', '07:00'); await page.fill('[data-val="Seen"]', 'Two owls'); await page.click('[data-tap="Road|Smooth"]'); await page.click('[data-tap="Road|Bumpy"]');
  await saves(1, 'Walk: It was okay\nPaint: Too hard\nWeather: Sun, Wind\nLeft: 21:30\nBack: 07:00\nRoad: Bumpy\nSeen: Two owls\nSo: windy');
  say(/9 h 30 min · 4 of 4/.test(await page.locator('[data-group="0"] .gd__went').innerText()), 'a group does not say what is noted');
  say(/9 h 30 min[^]*Seen: Two owls/.test(await page.locator('[data-seven] li').last().textContent()) && await page.locator('[data-seven] li:last-child [data-is="half"]').count() === 1, 'the last seven days miss today');
  await page.click('[data-today] [data-date]:nth-child(2)'); await page.waitForFunction(() => document.querySelector('[data-date]:nth-child(2)').getAttribute('aria-pressed') === 'true');
  say(await page.inputValue('#gd-words') === '' && !await page.locator('[data-tap][aria-pressed="true"]').count() && !await page.inputValue('[data-val="Left"]'), "yesterday shows today's note");
  // another phone noted something while this page stood open: a tap here keeps it, and changes only its own row
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__hero'); await page.goto(BASE + '#/guide/log'); await page.waitForSelector('[data-tap="Mood|Good"]');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.local', store.get('guide.local').map((r) => (/^day:/.test(r.about) && r.id !== 'd1' ? { ...r, ask: r.ask.replace('Paint: Too hard', 'Paint: Loved it').replace('So: windy', 'So: windy\nAnd cold') } : r))); });
  await page.click('[data-tap="Mood|Good"]'); await page.waitForFunction(async () => /Mood: Good/.test((await import('./app/store.js')).store.get('guide.local').find((r) => /^day:/.test(r.about) && r.id !== 'd1').ask));
  await page.click('[data-tap="Mood|Good"]'); await saves(1, 'Walk: It was okay\nPaint: Loved it\nWeather: Sun, Wind\nLeft: 21:30\nBack: 07:00\nRoad: Bumpy\nSeen: Two owls\nSo: windy\nAnd cold');
  // left open overnight: the front page is about the new day when it is looked at again
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.gd__startbtn:text("See your stars")');
  await page.evaluate(() => { const real = Date.now; Date.now = () => real() + 864e5; window.realNow = real; document.dispatchEvent(new Event('visibilitychange')); });
  await page.waitForSelector('.gd__startbtn:text-is("Start")', { timeout: 5000 }).catch(() => say(false, 'a page left open overnight still shows yesterday')); await page.evaluate(() => { Date.now = window.realNow; });
  // the pages, and the admin's own questions
  await page.goto(BASE + '#/guide'); await page.click('.gd__today a[href="#/guide/pages"]'); await page.waitForSelector('.gd .prose');
  say(/Front words/.test(await page.locator('.gd').innerText()) && await page.locator('.gd__art circle').count() === 1 && await page.locator('.gd .list__item').count() === 1, 'the pages are not drawn, or the page of taps is listed');
  await page.click('.gd__ask summary'); await page.waitForSelector('.gd__ask .prose strong');
  await page.click('.gd__readers summary'); await page.selectOption('.gd__reader select[data-id="ravi"]', 'help');
  await page.waitForFunction(async () => (await import('./app/store.js')).store.get('guide.readers', {}).ravi === 'help');
  await page.click('.gd a[href="#/guide/one"]'); await page.waitForSelector('.gd .box--tip');
  await page.waitForSelector('.gd .ngv__play');
  await page.fill('#gd-text', 'Second <b>question</b>'); await page.click('#gd-ask button'); await page.waitForSelector('.gd__ask');
  say(await page.locator('.gd__q').innerText() === 'Second <b>question</b>', 'a question is not kept as written on its page');
  await page.evaluate(() => { localStorage.setItem('ng.session', JSON.stringify({ ...JSON.parse(localStorage.getItem('ng.session')), db: true, role: 'student', class: '12', stream: 'science' })); });
  await page.goto(BASE + '#/home'); await page.waitForSelector('.door--goal');
  say(!await page.locator('.door--guide').count(), 'a student sees its door');
  await page.goto(BASE + '#/guide'); await page.waitForSelector('.empty');
  say(!await page.locator('.gd').count(), 'a student opens it');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.reader', true); });
  await page.goto(BASE + '#/home'); await page.waitForSelector('.door--guide');
  await page.click('.door--guide'); await page.waitForSelector('.gd .prose');
  say(!/question/i.test(await page.locator('.gd').innerText()) && !await page.locator('#gd-ask, [data-today], .gd__hero, .gd__days, .gd__readers, .gd__ask').count(), 'a reader sees more than the pages');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.helper', true); });
  await page.goto(BASE + '#/home'); await page.waitForSelector('.doors > .door--guide:first-child'); await page.click('.door--guide'); await page.waitForSelector('.gd__hero');
  say(/All done/.test(await page.locator('.gd__hero').innerText()), 'the helper does not see the day');
  await page.goto(BASE + '#/guide/pages'); await page.waitForSelector('.gd .prose');
  say(!await page.locator('#gd-ask, .gd__readers, .gd__ask').count(), 'the helper sees the questions');
  await page.evaluate(async () => { const { store } = await import('./app/store.js'); store.set('guide.reader', false); store.set('guide.helper', false); });
  await page.evaluate((s) => localStorage.setItem('ng.session', s), before);
}

/** The goal grid: write the goal and its eight parts, go into a block, zoom out; it is still there on Home and after a reload. */
async function goalGrid(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`goal: ${msg}`); };
  const scale = async (want) => page.waitForFunction((s) => Math.abs(new DOMMatrix(getComputedStyle(document.querySelector('.gg__board')).transform).a - s) < 0.01, want, { timeout: 3000 }).catch(() => say(false, `the grid does not reach scale ${want}`));
  await page.goto(BASE + '#/goal'); await page.waitForSelector('.gg__cell'); await scale(1);
  await page.click('[data-b="4"][data-p="4"]');
  for (const t of ['Top marks', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']) { await page.keyboard.type(t); await page.keyboard.press('Enter'); }
  await scale(1 / 3); // the last one written: the whole grid
  say(await page.locator('[data-b="0"][data-p="4"]').innerText() === 'A' && await page.locator('[data-b="8"][data-p="4"]').innerText() === 'H', 'the parts did not move into the centres of their blocks');
  await page.click('[data-b="8"][data-p="0"]'); await scale(1);
  await page.click('[data-b="8"][data-p="8"]'); await page.keyboard.type('One page a day'); await page.click('[data-zoom="-1"]'); await scale(1 / 3);
  await page.reload(); await page.waitForSelector('.gg__cell');
  say(await page.locator('[data-b="8"][data-p="8"]').innerText() === 'One page a day', 'a step is lost after a reload');
  await page.click('[data-foot] [data-choose]'); await page.check('.gw__pick input[value="7-7"]'); await page.click('.gw__pick [data-d="-1"]'); await page.click('.sheet__title [data-close]'); // two days this week
  await page.click('[data-tick="7-7"]');
  say(/^1 of 2 points$/.test(await page.locator('.gw__score').innerText()) && await page.locator('[data-b="8"][data-p="8"]').getAttribute('data-d') === '1', 'a tick does not score a point or colour its square');
  await page.goto(BASE + '#/home'); await page.waitForSelector('.door--goal');
  say(/Top marks/.test(await page.locator('.door--goal').innerText()) && /1 of 2 this week/.test(await page.locator('.door__score').innerText()) && await page.locator('.door__grid rect[class]').count() === 18, 'Home does not show the grid as written');
}

/** The AI road as a student: only milestone 1 shows; walking its five steps passes it; nothing names a milestone 2. */
async function aiRoad(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`road: ${msg}`); };
  const text = async (hash, sel) => { await page.goto(BASE + '#' + hash); await page.waitForSelector(sel); await page.waitForTimeout(400); return page.locator('#view').innerText(); };
  const start = await text('/ai', '.road__stone');
  say(await page.locator('.road__stone').count() === 1 && /You are here/i.test(start), 'a new reader does not see exactly one stone');
  say(!/Pursuit|3\/53|Milestone 2|next milestone/i.test(start), `the road shows more than milestone 1: ${start}`);
  say(!/Milestone 2/.test(await text('/ai/mile-2', '.empty')), '#/ai/mile-2 names a milestone not on the road');
  say(await text('/ai/mile-1/gate', '.steps') && await page.locator('.step').count() === 1, 'the gate opens before the other steps');
  await text('/ai/mile-1/watch', '[data-done]:not([disabled])');
  for (const next of ['Read', 'On paper', 'Build', 'Gate']) { await page.click('[data-done]:not([disabled])'); await page.waitForFunction((t) => document.querySelector('#view h1')?.textContent === t && document.querySelector('[data-step] .prose'), next); }
  say(await page.locator('[data-done]').isDisabled(), 'the gate can be passed without ticking its lines');
  for (const b of await page.locator('.road-gate__line input').all()) await b.check();
  await page.click('[data-done]:not([disabled])'); await page.waitForSelector('.road__tag--done');
  const end = await page.locator('#view').innerText();
  say(/What you can do now/.test(end) && /all the road there is for now/.test(end) && !/Milestone 2/.test(end), `after passing: ${end}`);
}

/** The chapter list of a book: a name and one mark, done chapters in one folded line, the book's tools below; then Home at each step. */
async function listAndSteps(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`lists: ${msg}`); };
  const set = async (tracker, last = null) => {
    await page.goto(BASE + '#/more');
    await page.evaluate(async ([t, l]) => { const { store } = await import('./app/store.js'); store.saveProgress((p) => ({ ...p, tracker: t, paper: {}, recall: {}, mycards: [], timetable: null })); store.set('reader.last', l); store.set('reader.pos.physics/ch-02', 0); }, [tracker, last]);
  };
  await set({ 'physics/ch-01': { L: true, cards: '2026-12-01', paper: '2026-12-02', updated: '2026-12-02T08:00:00Z' }, 'physics/ch-02': { L: true, updated: '2026-12-03T08:00:00Z' } });
  await page.goto(BASE + '#/12/science/physics'); await page.waitForSelector('.done-fold');
  const got = await page.evaluate(() => {
    const y = (s) => document.querySelector(s)?.getBoundingClientRect().top ?? NaN, row = (id) => document.querySelector(`[data-ch="${id}"]`);
    return { fold: document.querySelector('.done-fold summary').innerText.trim(), hidden: !row('ch-01').checkVisibility(), doing: !!row('ch-02').querySelector('.ch-mark--doing'), fresh: !!row('ch-03').querySelector('.ch-mark--new'),
      sub: document.querySelectorAll('[data-ch] .list__sub').length, rows: document.querySelectorAll('[data-ch]').length, below: y('.tools') > y('[data-ch="ch-14"]') };
  });
  say(got.fold === '1 chapter done' && got.hidden && got.doing && got.fresh && !got.sub && got.rows === PHYSICS_CHAPTERS && got.below, JSON.stringify(got));
  await page.click('.done-fold summary'); say(await page.locator('[data-ch="ch-01"]').isVisible(), 'the done line does not open');
  const task = async () => { await page.goto(BASE + '#/home'); await page.waitForSelector('.home-task'); return page.evaluate(() => { const t = document.querySelector('.home-task'); return `${t.getAttribute('href')} ${document.querySelectorAll('.card.continue').length}`; }); };
  const old = { cls: '12', stream: 'science', sub: 'physics', ch: 'ch-01', title: 'x', number: 1, subject: 'Physics', colour: '1F5FAD', f: 0.4, t: 1 };
  const d = new Date(), cards = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; // finished today: its lines join the daily pile tomorrow
  const steps = [[{ L: true }, 'ch-02/cards'], [{ L: true, cards }, 'ch-02/paper'], [{ L: true, cards, paper: cards }, 'ch-03/read']];
  for (const [t, want] of steps) { await set({ 'physics/ch-02': { ...t, updated: '2026-12-05T08:00:00Z' } }, old); const is = await task(); say(is === `#/12/science/physics/${want} 0`, `Home after ${JSON.stringify(t)}: ${is}`); }
}

/** One chapter from new to Done with real taps, as a student: Read → Cards → Paper → Done → the next one on Home. */
async function walkChapter(page) {
  const say = (ok, msg) => { if (!ok) problems.push(`walk: ${msg}`); };
  const ch = '/12/science/physics/ch-06';
  await page.goto(BASE + '#/more');
  await page.evaluate(async () => {
    const { store } = await import('./app/store.js');
    store.saveProgress((p) => ({ ...p, tracker: {}, paper: {}, recall: {}, mycards: [], pile: null, timetable: null })); store.set('reader.last', null); store.set('reader.pos.physics/ch-06', 0);
    localStorage.setItem('ng.session', JSON.stringify({ ...JSON.parse(localStorage.getItem('ng.session')), db: true, role: 'student', class: '12', stream: 'science' }));
  });
  await page.goto(BASE + '#' + ch); await page.waitForSelector('[data-read-done]');
  say(!await page.locator('.admin-fold, .x-link, .extras, .step').count(), 'a new chapter shows more than Read');
  await page.click('[data-read-done]'); await page.waitForSelector('#dk-flip');
  for (let k = 0; k < 40 && !await page.locator('.dk__end').count(); k++) { await page.click('[data-next]'); await page.waitForTimeout(40); }
  await page.click('.rc__foot .btn--block'); await page.waitForSelector('#ngp-items [data-pid]');
  const ticks = page.locator('#ngp-items > .ngp__item [data-pid]'), n = await ticks.count();
  say(n > 0 && n <= 6, `${n} tasks for paper`);
  for (let k = 0; k < n; k++) { say(!await page.locator('.ngp__finish').count(), 'done before the last task'); await ticks.nth(k).click(); }
  say(/This chapter is done/.test(await page.locator('.ngp__finish').innerText()), 'no finish line after the last task');
  await page.goto(BASE + '#' + ch); await page.waitForSelector('.extras');
  say(await page.locator('.step .is-done').count() === 3 && /True story/.test(await page.locator('.extras').innerText()), 'a done chapter lacks its steps or its story');
  await page.goto(BASE + '#/home'); await page.waitForSelector('.home-task');
  say(/ch-07\/read$/.test(await page.locator('.home-task').getAttribute('href')), 'Home does not offer the next chapter');
}

/** Vectors keep their arrow: KaTeX draws it as an SVG that a site-wide svg rule once shrank to nothing (23 Dec 2026). */
async function vectorArrows(page) {
  await page.goto(BASE + '#/12/science/physics/formulas');
  const ok = await page.waitForFunction(() => {
    const all = [...document.querySelectorAll('.katex .overlay > svg')];
    all[0]?.scrollIntoView({ block: 'center' });
    // only the ones being drawn: off-screen parts (content-visibility) can report 0 for a moment
    const drawn = all.filter((n) => n.parentElement.checkVisibility({ contentVisibilityAuto: true }));
    return drawn.length && drawn.every((n) => n.getBoundingClientRect().width >= 1);
  }, null, { timeout: 8000 }).catch(() => null);
  if (!ok) problems.push('vectors: the arrows on the formula sheet do not show');
}

const browser = await chromium.launch();
const problems = [];
let count = 0;
for (const [who, routes] of Object.entries(AS).filter(([w]) => !process.argv[3] || w.startsWith(`${process.argv[3]}|`))) {
  const [cls, stream] = who.split('|');
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage();
  let at = '';
  page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource.*(favicon|supabase)/i.test(m.text()) && !/^https:\/\/i\.ytimg\.com\//.test(m.location().url)) problems.push(`${who} ${at}: console: ${m.text()}`); });
  page.on('pageerror', (e) => problems.push(`${who} ${at}: page error: ${e.message}`));
  await page.goto(BASE + '?autologin#/home');
  await page.waitForFunction(() => !location.hash.includes('signin'), null, { timeout: 15000 }).catch(() => {});
  await page.evaluate(([c, s]) => localStorage.setItem('ng.settings', JSON.stringify({ class: c, stream: s, subjects: [] })), [cls, stream]);
  for (const r of [...COMMON, ...routes]) {
    at = r; count++;
    await page.goto(BASE + '#' + r);
    await page.waitForTimeout(700);
    const text = await page.locator('#view').innerText().catch(() => '');
    if (/This page could not load|Something went wrong/.test(text)) problems.push(`${who} ${r}: shows "could not load"`);
    if (r !== '/no-such-page' && /That page does not exist/.test(text)) problems.push(`${who} ${r}: shows "not found"`);
    if (!text.trim()) problems.push(`${who} ${r}: blank page`);
  }
  if (who === '12|science') { at = 'vectors'; await vectorArrows(page); at = 'lists'; await listAndSteps(page); at = 'pile'; await dailyPile(page); at = 'doors'; await homeAndDoors(page); at = 'guide'; await privateGuide(page); at = 'road'; await aiRoad(page); at = 'walk'; await walkChapter(page); at = 'goal'; await goalGrid(page); }
  await ctx.close();
}
await browser.close();
if (problems.length) { console.error(`FAIL ${problems.length} problem(s) in ${count} pages:\n` + problems.join('\n')); process.exit(1); }
if (!count) { console.error('FAIL no pages opened: who must be 9, 12 or hvac'); process.exit(1); }
console.log(`OK ${count} pages opened with no errors`);
