// The live drawings of Class view (app/views/class.js): one beam of light in a dark room, traced from the laws of optics.
// A scene is a pure function: draw(p, show) → { svg, read: [numbers, words] }, on a 1600 × 900 board. p is the one thing the
// remote's ▲ ▼ keys move (an angle, a distance, a depth of water); show is a Set of extra layers a step has switched on.
// No DOM here, so scripts/build-index.mjs and tests/class.mjs read the same code.
const Y0 = 450, TOP = 190, LOW = 715, WIDE = 1600;   // the optical axis, and the band a drawing may use (words sit above and below)
const rad = (d) => (d * Math.PI) / 180, deg = (r) => (r * 180) / Math.PI;
const n1 = (x) => Math.round(x * 10) / 10;
const cm = (x) => `${x < 0 ? '−' : '+'}${n1(Math.abs(x))} cm`;
const f0 = (x) => x.toFixed(1);

/* ---------- physics ---------- */
/** Snell's law in degrees; null when the light cannot leave. */
export function refract(i, from, to) { const s = (from * Math.sin(rad(i))) / to; return s > 1 ? null : deg(Math.asin(s)); }
/** Share of (unpolarised) light reflected at a surface: Fresnel. */
export function reflected(i, from, to) {
  const r = refract(i, from, to); if (r === null) return 1;
  const a = Math.cos(rad(i)), b = Math.cos(rad(r));
  return (((from * a - to * b) / (from * a + to * b)) ** 2 + ((from * b - to * a) / (from * b + to * a)) ** 2) / 2;
}
/** Image of an object at distance d in front of a mirror or thin lens; f and v signed (Cartesian). v = Infinity at the focus. */
export function image(d, f, mirror) {
  const u = -d, inv = mirror ? 1 / f - 1 / u : 1 / f + 1 / u;
  if (Math.abs(inv) < 1e-4) return { u, v: Infinity, m: Infinity, real: false };
  const v = 1 / inv; return { u, v, m: mirror ? -v / u : v / u, real: mirror ? v < 0 : v > 0 };
}
/** A 60° prism: null for e and delta when the ray cannot leave the second face. */
export function prismRay(i, n = 1.5, A = 60) {
  const r1 = refract(i, 1, n), r2 = A - r1, e = refract(r2, n, 1);
  return { r1, r2, e, delta: e === null ? null : i + e - A };
}

/* ---------- drawing ---------- */
const pts = (list) => list.map(([x, y]) => `${f0(x)},${f0(y)}`).join(' ');
/** A beam: a soft glow, a body and a white-hot core. No blur filters, so a slow TV keeps up. */
function beam(list, { o = 1, head = true } = {}) {
  if (o < 0.02) return '';
  const p = pts(list), line = (c) => `<polyline class="${c}" points="${p}"/>`;
  return `<g opacity="${o.toFixed(2)}">${line('cb-glow')}${line('cb-body')}${line('cb-core')}${head ? arrowOn(list) : ''}</g>`;
}
/** An arrowhead in the middle of the first stretch. */
function arrowOn([[x1, y1], [x2, y2]]) {
  const l = Math.hypot(x2 - x1, y2 - y1); if (l < 70) return '';
  const a = deg(Math.atan2(y2 - y1, x2 - x1));
  return `<path class="cb-head" d="M14,0L-12,-13L-12,13Z" transform="translate(${f0((x1 + x2) / 2)} ${f0((y1 + y2) / 2)}) rotate(${f0(a)})"/>`;
}
const back = (a, b) => `<polyline class="cb-back" points="${pts([a, b])}"/>`;          // where the light only seems to come from
const line = (a, b, c = 'cl-thin') => `<polyline class="${c}" points="${pts([a, b])}"/>`;
const text = (x, y, s, c = '', anchor = 'middle') => `<text class="cl-text ${c}" x="${f0(x)}" y="${f0(y)}" text-anchor="${anchor}">${s}</text>`;
const dot = (x, y) => `<circle class="cl-dot" cx="${f0(x)}" cy="${f0(y)}" r="6"/>`;
const mark = (x, s) => dot(x, Y0) + text(x, Y0 + 44, s);
/** From a point along a direction (degrees, down positive) to the edge of the band. */
function run(x, y, a, max = 4000) {
  const c = Math.cos(rad(a)), s = Math.sin(rad(a));
  const t = Math.min(max, c > 1e-6 ? (WIDE - x) / c : c < -1e-6 ? -x / c : 1e9, s > 1e-6 ? (LOW - y) / s : s < -1e-6 ? (TOP - y) / s : 1e9);
  return [x + c * t, y + s * t];
}
/** Arc from angle a to angle b (degrees, down positive) round a point. */
function arc(x, y, r, a, b) {
  const at = (t) => [x + r * Math.cos(rad(t)), y + r * Math.sin(rad(t))], list = [];
  for (let k = 0; k <= 16; k++) list.push(at(a + ((b - a) * k) / 16));
  return `<polyline class="cl-arc" points="${pts(list)}"/>`;
}
const at = (x, y, r, a) => [x + r * Math.cos(rad(a)), y + r * Math.sin(rad(a))];
/** A standing arrow: the object (white) or its image (the beam's colour; dashed when virtual). */
function arrow(x, h, c) {
  const y = Y0 - h, s = Math.sign(h) || 1, k = Math.min(20, Math.abs(h) * 0.5);
  return `<g class="${c}"><line x1="${f0(x)}" y1="${Y0}" x2="${f0(x)}" y2="${f0(y + s * k * 0.8)}"/><path d="M${f0(x)},${f0(y)}l${f0(k * 0.6)},${f0(s * k)}h${f0(-k * 1.2)}Z"/></g>`;
}
const size = (m) => { const a = Math.abs(m); return Math.abs(a - 1) < 0.02 ? 'same size' : a > 1 ? `${n1(a)}× as tall` : `${Math.round(a * 100)}% as tall`; };
const words = (g) => (g.v === Infinity ? 'no image: the rays leave parallel' : `${g.real ? 'real · upside down' : 'virtual · upright'} · ${size(g.m)}`);

/* ---------- mirrors and lenses ---------- */
const S = 22, F = 10, OBJ = 100;             // 22 board units = 1 cm; every mirror and lens here has f = 10 cm
function bench(kind) {
  const mirror = kind.endsWith('mirror'), sign = kind === 'concave-mirror' || kind === 'concave-lens' ? -1 : 1, f = sign * F;
  const X = { 'concave-mirror': 1180, 'convex-mirror': 780, 'convex-lens': 880, 'concave-lens': 860 }[kind], R = 2 * F * S, tall = 230;
  const face = (y) => (mirror ? X + sign * (R - Math.sqrt(R * R - (y - Y0) ** 2)) : X); // the mirror's surface at height y
  const glass = () => {
    if (!mirror) {
      return sign > 0 ? `<path class="cl-glass" d="M${X},${Y0 - tall}Q${X + 62},${Y0} ${X},${Y0 + tall}Q${X - 62},${Y0} ${X},${Y0 - tall}Z"/>`
        : `<path class="cl-glass" d="M${X - 34},${Y0 - tall}H${X + 34}Q${X - 18},${Y0} ${X + 34},${Y0 + tall}H${X - 34}Q${X + 18},${Y0} ${X - 34},${Y0 - tall}Z"/>`;
    }
    const list = []; for (let y = Y0 - tall; y <= Y0 + tall; y += 23) list.push([face(y), y]);
    return `<polyline class="cl-mirror" points="${pts(list)}"/>${list.slice(1).map(([x, y]) => line([x + 5, y], [x + 21, y - 14], 'cl-hatch')).join('')}`;
  };
  const marks = mirror ? [[X + f * S, 'F'], [X + 2 * f * S, 'C'], [X + (sign < 0 ? 34 : -34), 'P']] : [[X - R, '2F'], [X - R / 2, 'F'], [X + R / 2, 'F'], [X + R, '2F']];
  return {
    min: 4, max: mirror ? 40 : 35, step: 1, up: -1, moves: 'Move the object',
    draw(p, show) {
      const g = image(p, f, mirror), tip = [X - p * S, Y0 - OBJ], far = g.v === Infinity;
      const img = far ? null : [X + g.v * S, Y0 - g.m * OBJ];
      let s = line([40, Y0], [WIDE - 40, Y0]) + glass();
      // two rays from the tip: one parallel to the axis, one to the pole (or straight through the centre of the lens)
      for (const hit of [[face(tip[1]), tip[1]], [X, Y0]]) {
        s += beam([tip, hit]);
        let d; const mid = [X - tip[0], Y0 - tip[1]];
        if (far) d = mirror ? [-mid[0], mid[1]] : mid;
        else d = g.real ? [img[0] - hit[0], img[1] - hit[1]] : [hit[0] - img[0], hit[1] - img[1]];
        s += beam([hit, run(hit[0], hit[1], deg(Math.atan2(d[1], d[0])))]);
        if (img && !g.real) s += back(hit, img);
      }
      s += arrow(tip[0], OBJ, 'cl-object');
      if (img) s += arrow(img[0], g.m * OBJ, g.real ? 'cl-image' : 'cl-image is-virtual');
      s += marks.map(([x, l]) => (l === 'P' ? text(x, Y0 + 44, l) : mark(x, l))).join('');
      if (show.has('names')) {
        s += text(tip[0], tip[1] - 20, 'object');
        if (img && img[0] > 60 && img[0] < WIDE - 60) s += text(img[0], g.m > 0 ? img[1] - 20 : img[1] + 46, 'image', 'is-beam');
      }
      return { svg: s, read: [`u = ${cm(g.u)}${far ? '' : `   v = ${cm(g.v)}`}`, words(g)] };
    },
  };
}

/* ---------- one flat surface ---------- */
const AIR = 1, GLASS = 1.5, WATER = 4 / 3;
function surface(from, to) {
  const up = from > to;                       // the light starts in the glass, below, and tries to get out
  return {
    min: 0, max: 85, step: up ? 2 : 5, up: 1, moves: 'Tilt the ray',
    draw(p) {
      const x = 760, dir = up ? -1 : 1, r = refract(p, from, to), R = reflected(p, from, to);
      let s = `<rect class="cl-block" x="40" y="${Y0}" width="${WIDE - 80}" height="${LOW - Y0}"/>` + line([40, Y0], [WIDE - 40, Y0], 'cl-edge') + line([x, TOP], [x, LOW], 'cl-normal');
      s += text(80, Y0 - 26, 'air', 'is-soft', 'start') + text(80, Y0 + 52, 'glass', 'is-soft', 'start');
      const inA = dir * 90 - dir * p + 180, outA = dir * (90 - (r ?? 0)), backA = -dir * (90 - p); // angles on the board
      s += beam([run(x, Y0, inA), [x, Y0]]);
      if (p > 0 || !up) s += beam([[x, Y0], run(x, Y0, p ? backA : inA)], { o: p ? Math.max(R, 0.3) : 0 });
      if (r !== null) s += beam([[x, Y0], run(x, Y0, outA)], { o: Math.max(0.4, Math.sqrt(1 - R)) });
      const N = dir * 90;                     // the normal on the far side; the near side is N + 180
      if (p >= 8) { s += arc(x, Y0, 92, N + 180, inA); const [a, b] = at(x, Y0, 140, N + 180 - (dir * p) / 2); s += text(a, b + 12, 'i'); }
      if (r !== null && r >= 5) { s += arc(x, Y0, 110, N, outA); const [a, b] = at(x, Y0, 160, N - (dir * r) / 2); s += text(a, b + 12, 'r'); }
      return { svg: s, read: [`i = ${n1(p)}°${r === null ? '' : `   r = ${n1(r)}°`}`, r === null ? 'total internal reflection' : up ? `${Math.round((1 - R) * 100)}% of the light gets out` : 'from air into glass'] };
    },
  };
}
/** The answer to "draw three rays": below, at and above the critical angle, side by side. */
const three = {
  min: 0, max: 0, step: 1, up: 1, moves: '',
  draw() {
    const c = deg(Math.asin(1 / GLASS)), len = 225;
    let s = `<rect class="cl-block" x="40" y="${Y0}" width="${WIDE - 80}" height="${LOW - Y0}"/>` + line([40, Y0], [WIDE - 40, Y0], 'cl-edge') + text(80, Y0 - 26, 'air', 'is-soft', 'start') + text(80, Y0 + 52, 'glass', 'is-soft', 'start');
    for (const [x, i, name] of [[340, 25, 'i less than c'], [800, c, 'i = c'], [1260, 60, 'i more than c']]) {
      const r = i === c ? 90 : refract(i, GLASS, AIR);
      s += line([x, Y0 - 200], [x, Y0 + 200], 'cl-normal') + beam([at(x, Y0, len, 90 + i), [x, Y0]]);
      s += r === null ? beam([[x, Y0], at(x, Y0, len, 90 - i)]) : beam([[x, Y0], at(x, Y0, len, r - 90)]) + (i < c ? beam([[x, Y0], at(x, Y0, len, 90 - i)], { o: 0.2 }) : '');
      s += arc(x, Y0, 80, 90, 90 + i) + text(x, TOP + 12, name);
    }
    return { svg: s, read: ['', ''] };
  },
};

/* ---------- the coin under water ---------- */
const pool = {
  min: 0, max: 36, step: 4, up: 1, moves: 'Pour in water',
  draw(p) {
    const k = 11, x = 700, floor = 690, top = floor - p * k, rise = p * (1 - 1 / WATER), coin = (y, c) => `<ellipse class="${c}" cx="${x}" cy="${f0(y - 8)}" rx="62" ry="13"/>`;
    let s = `<path class="cl-tank" d="M400,${floor - 40 * k}V${floor}H1000V${floor - 40 * k}"/>`;
    if (p > 0) s += `<rect class="cl-water" x="403" y="${f0(top)}" width="594" height="${f0(floor - top)}"/>` + line([403, top], [997, top], 'cl-edge');
    const a = 7, b = refract(a, WATER, AIR), eye = 214, seen = floor - 8 - rise * k;
    for (const q of [-1, 1]) {
      const out = p ? b : a, sx = x + q * Math.tan(rad(a)) * (p * k), ex = sx + q * Math.tan(rad(out)) * (top - eye);
      s += beam(p ? [[x, floor - 8], [sx, top], [ex, eye]] : [[x, floor - 8], [ex, eye]], { head: false });
      if (p) s += back([sx, top], [x, seen]);
    }
    s += coin(floor, 'cl-coin') + (p ? coin(seen + 8, 'cl-ghost') : '');
    s += `<path class="cl-eye" d="M${x - 130},212Q${x},150 ${x + 130},212Q${x},262 ${x - 130},212Z"/><circle class="cl-iris" cx="${x}" cy="209" r="24"/>`;
    if (p >= 8) s += line([1050, floor], [1050, seen + 8], 'cl-measure') + text(1072, (floor + seen) / 2 + 14, `looks ${n1(rise)} cm higher`, 'is-beam', 'start');
    if (p >= 8) s += line([350, floor], [350, top], 'cl-measure') + text(328, (floor + top) / 2 + 12, `${n1(p)} cm`, '', 'end');
    return { svg: s, read: [`real depth ${n1(p)} cm`, p ? `looks ${n1(p / WATER)} cm deep` : 'an empty tank'] };
  },
};

/* ---------- the optical fibre ---------- */
export const CORE = 1.5, CLAD = 1.38;
const fibre = {
  min: 0, max: 60, step: 4, up: 1, moves: 'Tilt the light',
  draw(p) {
    const x0 = 380, hi = 370, lo = 530, r = refract(p, AIR, CORE), i = 90 - r, kept = reflected(i, CORE, CLAD), out = refract(i, CORE, CLAD);
    let s = `<rect class="cl-clad" x="${x0}" y="${hi - 60}" width="${WIDE - x0 - 40}" height="${lo - hi + 120}"/><rect class="cl-core" x="${x0}" y="${hi}" width="${WIDE - x0 - 40}" height="${lo - hi}"/>`;
    s += text(x0 + 24, hi - 18, 'cladding', 'is-soft', 'start') + text(x0 + 24, lo + 44, 'cladding', 'is-soft', 'start') + line([90, Y0], [x0, Y0], 'cl-normal');
    s += beam([at(x0, Y0, 330, 180 - p), [x0, Y0]]);
    let x = x0, y = Y0, d = -1, o = 1; const slope = Math.tan(rad(r)), end = WIDE - 40;
    for (let k = 0; k < 14 && x < end && o > 0.03; k++) {
      const to = d < 0 ? hi : lo, nx = slope < 1e-3 ? 1e9 : x + Math.abs(to - y) / slope;
      if (nx >= end) { s += beam([[x, y], [end, y + d * (end - x) * slope]], { o, head: k === 0 }); break; }
      s += beam([[x, y], [nx, to]], { o, head: k < 2 });
      if (out !== null) s += beam([[nx, to], at(nx, to, 60 / Math.max(0.2, Math.cos(rad(out))), d * (90 - out))], { o: o * Math.sqrt(1 - kept), head: false });
      o *= out === null ? 1 : Math.sqrt(kept); x = nx; y = to; d = -d;
    }
    if (p >= 8) { s += arc(x0, Y0, 120, 180, 180 - p); const [a, b] = at(x0, Y0, 172, 180 - p / 2); s += text(a, b + 12, 'i'); }
    return { svg: s, read: [`i = ${n1(p)}°`, out === null ? 'all the light stays in' : 'it leaks at every bounce'] };
  },
};

/* ---------- the prism ---------- */
const COLOURS = [['#FF5A4F', 1.465], ['#FF9A3D', 1.48], ['#FFD84A', 1.495], ['#4FE38A', 1.51], ['#55B8FF', 1.53], ['#7C8BFF', 1.545], ['#C08BFF', 1.56]];
const prism = {
  min: 22, max: 84, step: 2, up: 1, moves: 'Turn the ray',
  draw(p, show) {
    const A = [500, 200], B = [240, 650], C = [760, 650], E = [370, 425], g = prismRay(p);
    let s = `<path class="cl-glass" d="M${A}L${B}L${C}Z"/>`;
    const across = (a) => { const t = Math.tan(rad(a)), m = 450 / 260, x = (E[1] - A[1] + m * A[0] - t * E[0]) / (m - t); return [x, A[1] + m * (x - A[0])]; }; // where the ray inside meets the right face
    const inDir = 30 - p, Q = across(30 - g.r1), white = show.has('white') && g.e !== null;
    s += line(at(...E, 130, 210), at(...E, 110, 30), 'cl-normal') + line(at(...Q, 130, -30), at(...Q, 110, 150), 'cl-normal');
    const incoming = beam([run(...E, inDir + 180, 700), E]);
    if (white) {
      s += `<g class="is-white">${incoming}</g>`;
      for (const [c, n] of COLOURS) { const w = prismRay(p, n), q = across(30 - w.r1); if (w.e !== null) s += `<g style="--beam:${c}">${beam([E, q], { head: false, o: 0.7 })}${beam([q, run(...q, w.e - 30)], { head: false })}</g>`; }
    } else {
      s += incoming + beam([E, Q]);
      if (g.e === null) {                      // turned back inside: it reflects off the second face towards the base
        const d = 300 - (30 - g.r1) - 180, t = (650 - Q[1]) / Math.sin(rad(d)); s += beam([Q, [Q[0] + t * Math.cos(rad(d)), 650]]);
      } else s += beam([Q, run(...Q, g.e - 30)]);
    }
    if (g.e !== null && !white) {              // the turn: the old direction, dashed, against the new one
      const a = inDir, b = g.e - 30, ta = Math.tan(rad(a)), tb = Math.tan(rad(b)), x = (Q[1] - E[1] + ta * E[0] - tb * Q[0]) / (ta - tb), M = [x, E[1] + ta * (x - E[0])];
      s += back(M, run(...M, a, 420)) + back(M, Q) + arc(...M, 330, a, b); const [tx, ty] = at(...M, 372, (a + b) / 2); s += text(tx, ty + 12, 'δ', 'is-beam');
    }
    if (show.has('names')) for (const [q, a, r, l] of [[E, 210 - p / 2, 112, 'i'], [E, 30 - g.r1 / 2, 92, 'r₁'], [Q, 150 + g.r2 / 2, 92, 'r₂'], ...(g.e === null ? [] : [[Q, -30 + g.e / 2, 112, 'e']])]) { const [x, y] = at(...q, r, a); s += text(x, y + 12, l); }
    if (show.has('curve')) {
      const X = (i) => 1150 + ((i - 26) / 60) * 380, Y = (d) => 408 - ((d - 34) / 26) * 190, list = [];
      for (let i = 28; i <= 86; i++) list.push([X(i), Y(prismRay(i).delta)]);
      s += `<rect class="cl-panel" x="1110" y="196" width="450" height="256" rx="14"/><polyline class="cl-axis" points="1150,206 1150,408 1540,408"/><polyline class="cl-curve" points="${pts(list)}"/>` + text(1540, 444, 'i', 'is-soft') + text(1132, 232, 'δ', 'is-soft');
      if (g.delta !== null) s += `<circle class="cl-here" cx="${f0(X(p))}" cy="${f0(Y(g.delta))}" r="13"/>`;
    }
    return { svg: s, read: white ? ['white light in', 'the spread is drawn wider than life'] : [`i = ${n1(p)}°${g.e === null ? '' : `   e = ${n1(g.e)}°`}`, g.e === null ? 'it cannot leave the second face' : `turned by δ = ${n1(g.delta)}°`] };
  },
};

/* ---------- instruments ---------- */
const lensAt = (x, tall, fat) => `<path class="cl-glass" d="M${f0(x)},${Y0 - tall}Q${f0(x + fat)},${Y0} ${f0(x)},${Y0 + tall}Q${f0(x - fat)},${Y0} ${f0(x)},${Y0 - tall}Z"/>`;
function moon(x, y, r, turned) {
  const pit = [[-0.35, -0.3, 0.2], [0.3, -0.45, 0.12], [0.1, 0.2, 0.26], [-0.45, 0.35, 0.1], [0.55, 0.15, 0.09]], s = turned ? -1 : 1;
  return `<circle class="cl-moon" cx="${x}" cy="${y}" r="${f0(r)}"/>${r > 12 ? pit.map(([a, b, c]) => `<circle class="cl-pit" cx="${f0(x + s * a * r)}" cy="${f0(y + s * b * r)}" r="${f0(c * r)}"/>`).join('') : ''}`;
}
const telescope = {                           // fo = 40 cm at 20 units a centimetre; the eyepiece is the one that changes
  min: 4, max: 8, step: 0.5, up: -1, moves: 'Change the eyepiece',
  draw(p, show) {
    const k = 20, X = 220, fo = 40 * k, fe = p * k, I = [X + fo, Y0 + 45], Z = X + fo + fe, m = 40 / p;
    let s = line([40, Y0], [WIDE - 40, Y0]) + lensAt(X, 150, 44) + lensAt(Z, 110, 52);
    for (const h of [-100, 0, 100]) {
      const slope = 45 / fo, zy = I[1] + (45 - h) * (fe / fo), a = deg(Math.atan2(-45, fe));
      s += beam([[0, Y0 + h - slope * X], [X, Y0 + h]], { head: h === 0 }) + beam([[X, Y0 + h], I, [Z, zy]], { head: false }) + beam([[Z, zy], run(Z, zy, a)], { head: h === 0 });
    }
    s += arrow(I[0], -45, 'cl-image') + dot(I[0], Y0);
    if (show.has('names')) s += text(X, Y0 + 200, 'objective') + text(Z + 16, Y0 - 126, 'eyepiece') + text(I[0], Y0 - 20, 'F') + text(I[0], I[1] + 78, 'image', 'is-beam') + line([X, 214], [I[0], 214], 'cl-measure') + text((X + I[0]) / 2, 256, 'fₒ') + line([I[0], 214], [Z, 214], 'cl-measure') + text((I[0] + Z) / 2, 256, 'fₑ');
    if (show.has('view')) s += moon(470, 640, 8.5, false) + text(500, 652, 'your eye', 'is-soft', 'start') + moon(780, 625, 8.5 * m, true) + text(780 + 8.5 * m + 18, 652, 'through it', 'is-soft', 'start');
    return { svg: s, read: [`fₒ = 40 cm   fₑ = ${n1(p)} cm`, `makes things look ${n1(m)}× as big`] };
  },
};
const microscope = {                          // fo = 2 cm, object 2.5 cm away, tube length L = 8 cm, 66 units a centimetre
  min: 2.5, max: 5, step: 0.5, up: -1, moves: 'Change the eyepiece',
  draw(p, show) {
    const k = 66, X = 300, o = X - 2.5 * k, h = 26, I = [X + 10 * k, Y0 + 4 * h], Z = I[0] + p * k, m = 4 * (25 / p), a = deg(Math.atan2(-4 * h, p * k));
    let s = line([40, Y0], [WIDE - 40, Y0]) + lensAt(X, 90, 46) + lensAt(Z, 200, 62) + dot(X + 2 * k, Y0) + dot(I[0], Y0);
    for (const y of [Y0 - h, Y0]) {
      const zy = I[1] + ((I[1] - y) / (I[0] - X)) * (Z - I[0]);
      s += beam([[o, Y0 - h], [X, y]], { head: false }) + beam([[X, y], I]) + beam([I, [Z, zy]], { head: false }) + beam([[Z, zy], run(Z, zy, a)]);
    }
    s += arrow(o, h, 'cl-object') + arrow(I[0], -4 * h, 'cl-image');
    if (show.has('names')) s += text(o - 6, Y0 - 44, 'object') + text(X, Y0 - 112, 'objective') + text(Z, Y0 - 216, 'eyepiece') + text(I[0] - 20, I[1] + 30, '4× image', 'is-beam', 'end') + line([X + 2 * k, 640], [I[0], 640], 'cl-measure') + text(X + 6 * k, 690, 'L = 8 cm') + line([I[0], 640], [Z, 640], 'cl-measure') + text((I[0] + Z) / 2, 690, 'fₑ');
    return { svg: s, read: [`fₒ = 2 cm   fₑ = ${n1(p)} cm`, `makes things look ${n1(m)}× as big`] };
  },
};

export const SCENES = {
  'concave-mirror': bench('concave-mirror'), 'convex-mirror': bench('convex-mirror'), 'convex-lens': bench('convex-lens'), 'concave-lens': bench('concave-lens'),
  'into-glass': surface(AIR, GLASS), 'out-of-glass': surface(GLASS, AIR), 'three-rays': three, pool, fibre, prism, telescope, microscope,
};
export const LAYERS = ['names', 'curve', 'white', 'view'];
