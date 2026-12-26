// The drawn maps: a subject opened as one picture whose places open into their own parts, with no fixed bottom.
//   HVAC (#/hvac, admin only) = a building cut open · Economics (#/economics, every member) = one economy on a page ·
//   HVAC also has the chiller path (#/hvac/chiller, Niyaz, 26 Dec 2026: "zero to hero"), one machine in six levels ·
//   Management (#/management, admin only since 23 Dec 2026) = two maps: Porter's value chain, one topic to mastery, and one
//   working day in seventeen business books. No books of its own and not a class in data/classes.json: Career lists it.
// One page draws them all (app/views/building.js); what differs is here. Data per map: <dir><part>.json + .svg, and an
// index written by build-index. Rules: status/class-hvac/building.md, status/class-economics/map.md,
// status/class-management/value-chain.md, status/class-management/lessons.md.
export const MAPS = {
  hvac: {
    cls: 'hvac', root: 'building', dir: 'content/class-hvac/building/', index: 'data/hvac-building.json', content: 'content/class-hvac/general/',
    base: '#/hvac/building', home: '#/hvac', progress: 'building', ref: 'building/', colour: '0E7C86', wordBook: 'hvac',
    title: 'HVAC', name: 'HVAC building', eyebrow: 'The building, cut open', it: 'the building', rest: 'The rest of the building', later: 'Later: water-cooled',
    books: { 'hvac-mastery': ['Mastery', '1F6FB2'], 'rac-iitkgp': ['IIT KGP', '8E2B1E'], 'hvac-history': ['History', '8A5A2B'], 'ahu-book': ['AHU', '1F6FB2'], 'chiller-book': ['Chillers', '0E7C66'], 'ashrae-companion': ['ASHRAE notes', '1F5F99'] },
    also: [['#/hvac/books', 'See as books', 'The six books on their shelf, as before', 'book'], ['#/glossary', 'HVAC glossary', 'Every term, in one place', 'note']],
    door: { to: 'chiller', on: ['building', 'roof'], title: 'Become a chiller expert', line: 'Six levels up one thermometer, from a 25 °C morning to the review room.' },
    pencil: true, // a part nobody has asked for yet is drawn in pencil
    foot: 'A part fills with colour once you have drawn and explained it on paper. The gold frame shows where to go next. Our own drawings, not to scale.',
    partNote: 'its own drawing, the parts inside it, how it works, what fails on site and what it connects to', partHint: 'e.g. materials on the Gulf market, how to size it',
    moreHint: 'e.g. a part that is missing here, another layer on how it is made, how to choose one for a coastal job',
  },
  chiller: {
    cls: 'hvac', root: 'path', dir: 'content/class-hvac/chiller/', index: 'data/chiller-path.json', content: 'content/class-hvac/general/',
    base: '#/hvac/chiller', home: '#/hvac/chiller', up: ['#/hvac', 'HVAC'], progress: 'chiller', ref: 'chiller/', colour: '0E7C86', wordBook: 'hvac',
    title: 'Air-cooled chiller', name: 'Chiller path', eyebrow: 'From zero to the review room', it: 'the path', rest: 'The way up', later: 'Later',
    books: { 'hvac-mastery': ['Mastery', '1F6FB2'], 'rac-iitkgp': ['IIT KGP', '8E2B1E'], 'chiller-book': ['Chillers', '0E7C66'] },
    also: [['#/hvac/chiller-book', 'The chiller book', 'The same machine, component by component', 'book'], ['#/hvac/building/roof', 'The chiller in the building', 'Its parts, and what it connects to', 'home']],
    pencil: true, gateLast: true, // a level is walked step by step; its own gate comes after its steps
    rootHead: 'The plan', solveHead: 'Asked on the job', solveNote: 'Answer on paper first. Then open the check.',
    foot: 'The thermometer fills as you pass levels. The hospital is imagined; its numbers come from our own cycle model for R-134a. Real projects and rules name their source. On a job, only the maker’s selection counts.',
    partNote: 'its steps, the drawings, a real Gulf project, the questions asked on the job and the gate', partHint: 'e.g. I already know this, go straight to the hard cases',
    moreHint: 'e.g. a question a client asked me, a harder reading to diagnose, one more real project',
  },
  economics: {
    cls: 'economics', root: 'economy', dir: 'content/class-economics/map/', index: 'data/economics-map.json', content: 'content/class-economics/general/',
    base: '#/economics/map', home: '#/economics', progress: 'economy', ref: 'economy/', colour: '2E6B4F', wordBook: 'dictionary', wordSubject: 'econ-first-principles',
    title: 'Economics', name: 'Economy map', eyebrow: 'The whole economy, on one page', it: 'the map', rest: 'The rest of the map', later: 'Later',
    books: { 'econ-first-principles': ['First Principles', '8C5A1E'] },
    also: [['#/economics/books', 'See as a book', 'Economics from First Principles, chapter by chapter', 'book']],
    paper: 'Explain this to a friend on paper, in three lines: what it is, one example with numbers, and who it touches next on the map.',
    foot: 'A place fills with colour once you have drawn and explained it on paper. The gold frame shows where to go next. Our own drawings, not to scale; this map explains how an economy works and never says what to buy.',
    partNote: 'its own drawing, the parts inside it, how it works with real numbers, and what it connects to', partHint: 'e.g. an Indian example, the numbers behind it',
    moreHint: 'e.g. a place that is missing, one more layer, another “what happens if”',
  },
  management: {
    cls: 'management', root: 'value-chain', dir: 'content/class-management/map/', index: 'data/value-chain.json', content: 'content/class-management/general/',
    base: '#/management/chain', home: '#/management/chain', up: ['#/management', 'Management'], progress: 'valuechain', ref: 'value-chain/', colour: '7A3E57', wordBook: 'dictionary',
    title: 'The value chain', name: 'Value chain', eyebrow: 'Management · one idea, to mastery', it: 'the value chain', rest: 'The rest of the chain', later: 'Later',
    books: {}, also: [],
    foot: 'A place fills with colour once you have worked it out on paper. The gold frame shows where to go next. Barchan, Lowline and Subah are imagined firms and their numbers are examples; the four true cases name their sources.',
    ripplePick: 'Pick one change and follow it along the chain.', rippleGuess: 'Guess first. On paper, write which activities will feel it, and by how much.', rippleNote: 'Barchan is imagined. In a real firm, measure before you believe the sum.',
    tick: 'I worked it out on paper',
    partNote: 'its own drawing, what sits inside it and problems for paper', partHint: 'e.g. an example from another trade',
    moreHint: 'e.g. another true case, a harder problem, explain this step more slowly',
  },
  lessons: {
    cls: 'management', root: 'day', dir: 'content/class-management/lessons/', index: 'data/management-lessons.json', content: 'content/class-management/general/',
    base: '#/management/lessons', home: '#/management/lessons', up: ['#/management', 'Management'], progress: 'lessons', ref: 'lessons/', colour: '2F6FB5', wordBook: 'dictionary',
    title: 'One working day', name: 'Working day', eyebrow: 'Management · seventeen books at work', it: 'the day', rest: 'The rest of the day', later: 'Later',
    books: {}, also: [], layersHead: 'The lessons', rootHead: 'Before you start',
    foot: 'A moment fills with colour once you have used one of its lessons at work. The gold frame shows where to go next. Barchan and its people are imagined and the numbers are examples. Our own words and drawings.',
    rippleHead: 'When this happens at work', ripplePick: 'Pick the trouble you are in, and see which lessons to use, in which order.', rippleGuess: 'First on paper: what would you do now? Two lines.', rippleNote: 'An order to try, not a law. Change it when your case is different.',
    tick: 'I used one of these at work', ticked: 'Used at work · inked in',
    partNote: 'its own drawing and lessons', partHint: 'e.g. an example from tenders, from a site handover',
    moreHint: 'e.g. another example from my kind of work, a harder case, one more book',
  },
};
/** The map a request belongs to, from its ref (building/<part>, economy/<part>). */
export const mapOf = (ref) => Object.values(MAPS).find((m) => String(ref).startsWith(m.ref)) || null;
export const partHref = (m, id) => `${m.base}${id === m.root ? '' : `/${id}`}`;
