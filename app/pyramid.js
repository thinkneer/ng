// The Great Pyramid, drawn from its measurements (Great Works, #/works; admin request, 2 Jan 2027). draw(k, t) paints step k of
// content/works/great-pyramid.json at progress t (0 to 1). Every layer has its surveyed height; every ramp follows its author's
// description. In the drawing X runs west and Y runs south, so the near corner is the south-west one, on the quarry's side.
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), L = (a, b, t) => a + (b - a) * t, sm = (x) => (x = cl(x)) * x * (3 - 2 * x);
const mix = (a, b, t) => a.map((v, i) => L(v, b[i], t)), rgb = (c, a = 1) => `rgba(${c.map(Math.round)},${a})`;
const rnd = (n) => { const s = Math.sin(n * 127.1) * 43758.5; return s - Math.floor(s); };
const FONT = (px) => `600 ${px}px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`;
const RAMPS = new Set(['straight', 'wrapped', 'inside', 'edges', 'verdict']);
// The Nile from Aswan to Giza [longitude, latitude]; the towns are only points on its course.
const NILE = [[32.9, 24.09], [32.93, 24.48], [32.87, 24.98], [32.55, 25.29], [32.64, 25.69], [32.72, 26.16], [32.24, 26.05], [31.7, 26.55], [31.19, 27.18], [30.85, 27.73], [30.76, 28.1], [30.8, 28.65], [31.1, 29.07], [31.25, 29.5], [31.27, 29.85], [31.23, 30.05], [31.1, 30.3]];
const GIZA = [31.134, 29.979], TURA = [31.29, 29.93];

/** Heights in metres: bottom of each layer, the estimated ones to the lost point included. */
export function measure(d) {
  const T = d.layers.map((x) => x / 100), Z = [0]; for (const t of T) Z.push(Z.at(-1) + t);
  const M = T.length, left = d.height - Z[M];
  for (let i = 1; i <= d.missing; i++) { T.push(left / d.missing); Z.push(Z[M] + left * i / d.missing); }
  return { T, Z, M, N: T.length };
}
/** Share of all the stone that lies below height z. */
export const below = (z, H) => 1 - (1 - z / H) ** 3;

export function pyramid(canvas, d) {
  const g = canvas.getContext('2d'), H = d.height, B = d.side / 2, { T, Z, M, N } = measure(d), steps = d.steps, hw = (z) => B * (1 - z / H);
  let W = 0, Hh = 0, S = 1, OX = 0, OY = 0, ca = 1, sa = 0;
  const P = (x, y, z) => [OX + (x * ca - y * sa) * S, OY + (x * sa + y * ca) * S * 0.36 - z * S * 0.93];
  const poly = (p, fill, stroke) => { g.beginPath(); p.forEach((q, i) => (i ? g.lineTo(...q) : g.moveTo(...q))); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.stroke(); } };
  const line = (p, c, w) => { g.beginPath(); p.forEach((q, i) => (i ? g.lineTo(...P(...q)) : g.moveTo(...P(...q)))); g.strokeStyle = c; g.lineWidth = w; g.lineJoin = 'round'; g.stroke(); };
  const text = (s, x, y, { px = 13, c = '#fff', a = 'left' } = {}) => { g.font = FONT(px); g.textAlign = a; g.fillStyle = c; g.shadowColor = '#000a'; g.shadowBlur = 5; g.fillText(s, x, y); g.shadowBlur = 0; };

  /* ---------- the stone ---------- */
  function slab(i, f, white, gold) {
    const z0 = Z[i], z1 = Z[i + 1], w = hw(z0), yb = L(w, -w, f), t = T[i], k = (t - 0.5) * 0.5, e = i >= M ? 0.12 : 0;
    const tone = (a, b, to) => mix(mix(mix(a, b, cl(k + 0.25)), to, cl(white + e * 2)), [250, 200, 84], gold * 0.75);
    const S1 = tone([176, 120, 70], [232, 178, 112], [252, 244, 226]), W1 = tone([116, 70, 46], [160, 104, 66], [204, 190, 176]);
    const a = P(w, yb, z0), b = P(w, w, z0), c = P(-w, w, z0), a1 = P(w, yb, z1), b1 = P(w, w, z1), c1 = P(-w, w, z1);
    g.lineWidth = 0.8; poly([a, b, b1, a1], rgb(W1), rgb(W1)); poly([c, b, b1, c1], rgb(S1), rgb(S1));
    if (S > 1.5 && white < 0.5) { // near enough to see blocks: lengths are drawn to suggest stones, not surveyed
      g.strokeStyle = `rgba(60,30,16,${cl((S - 1.5) / 2) * 0.45})`; g.lineWidth = 1; g.beginPath(); g.moveTo(...c); g.lineTo(...b); g.lineTo(...a);
      let n = 0; const seen = (p) => p[0] > -20 && p[0] < W + 20;
      for (let x = w; x > -w; x -= t * (1.1 + rnd(i * 50 + n++) * 1.1)) { const p = P(x, w, z0); if (seen(p)) { g.moveTo(...p); g.lineTo(...P(x, w, z1)); } }
      for (let y = w; y > yb; y -= t * (1.1 + rnd(i * 70 + n++) * 1.1)) { const p = P(w, y, z0); if (seen(p)) { g.moveTo(...p); g.lineTo(...P(w, y, z1)); } }
      g.stroke();
    }
  }
  function top(i, f, white) { if (i < 0) return; const z = Z[i + 1], w = hw(Z[i]), y = L(w, -w, f); poly([P(w, w, z), P(w, y, z), P(-w, y, z), P(-w, w, z)], rgb(mix([240, 200, 146], [255, 250, 238], white))); }

  /* ---------- the rooms, seen through the stone (levels and distances from Petrie) ---------- */
  function rooms(h, alpha) {
    if (alpha <= 0) return;
    const c = '#fff3c4', w = Math.max(1.4, S * 0.9), A = -7.3;
    const cut = (y0, z0, y1, z1) => { if (h <= z0) return; const t = Math.min(1, (h - z0) / (z1 - z0)); line([[A, y0, z0], [A, L(y0, y1, t), L(z0, z1, t)]], c, w); };
    const box = (x0, x1, y0, y1, z0, z1, lw) => { const r = (z) => [[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], [x0, y0, z]]; line(r(z0), c, lw); line(r(z1), c, lw); for (const [x, y] of [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]) line([[x, y, z0], [x, y, z1]], c, lw); };
    g.save(); g.globalAlpha = alpha; g.shadowColor = '#ffb52e'; g.shadowBlur = 8;
    if (h > 17) line([[A, -101.9, 17], [A, -7.7, -30], [A, 9, -30]], '#fff3c488', w);
    cut(-76.6, 4.6, -41.3, 21.7);
    if (h > 42.9) poly([P(A, -41.3, 21.7), P(A, 0, 42.9), P(A, 0, Math.min(h, 51.5)), P(A, -41.3, 30.3)], '#fff3c455', c); else cut(-41.3, 21.7, 0, 42.9);
    if (h > 21.2) { line([[A, -41.3, 21.7], [A, -2.6, 21.2]], c, w); box(-8, -2.3, -2.6, 2.6, 21.2, Math.min(h, 27.4), 1.3); }
    if (h > 43) { box(-8, 2.5, 8.4, 13.6, 43, Math.min(h, 48.8), 1.6); for (let z = 51; z < 62 && z < h; z += 2.6) line([[2.5, 8.4, z], [-8, 8.4, z]], c, 1.3); }
    g.restore();
  }

  /* ---------- the ramps ---------- */
  const rampTop = '#f6e3bd', wallS = 'rgba(214,176,124,.94)', wallW = 'rgba(160,116,80,.94)';
  /** Sledges on the move along a path of [x, y, z]: small white marks, moved by the scroll. */
  function sledges(path, go, n = 9) {
    const q = path.map((p) => P(...p)), len = [0]; for (let i = 1; i < q.length; i++) len.push(len.at(-1) + Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]));
    for (let j = 0; j < n; j++) { const at = ((j / n + go * 0.9) % 1); if (at > cl(go * 2.5)) continue; const s = at * len.at(-1), i = Math.max(1, len.findIndex((v) => v >= s)), u = (s - len[i - 1]) / (len[i] - len[i - 1] || 1); g.fillStyle = '#fff'; g.strokeStyle = '#4a2413'; g.lineWidth = 1; g.beginPath(); g.rect(L(q[i - 1][0], q[i][0], u) - 3, L(q[i - 1][1], q[i][1], u) - 5, 6, 5); g.fill(); g.stroke(); }
  }
  function straight(z, go, x = 0, w = 15, grade = 0.08) {
    const y0 = hw(z) - 2, run = z / grade, y1 = y0 + run * cl(go * 1.6), z1 = z * (1 - cl(go * 1.6)); // grows outwards from the face
    poly([P(x + w, y0, z), P(x + w, y1, z1), P(x + w, y1, 0), P(x + w, Math.max(y0, B), 0)], wallW);
    poly([P(x - w, y0, z), P(x + w, y0, z), P(x + w, y1, z1), P(x - w, y1, z1)], rampTop);
    sledges([[x, y0 + run, 0], [x, y0, z]], go, 14);
  }
  function wrapped(z, go) { // Hawass after Lehner: from the quarry to 30 m at the south-west corner, then about once round, leaning on the faces
    const o = 11, c = [30, 44, 58, 68, z], r = (v) => hw(v) + o, a = cl(go * 4), b = cl(go * 4 - 1), e = cl(go * 4 - 2.6);
    const foot = [hw(30) - 40, B + 250, 0], near = [r(30), r(30) + 2, 30];
    if (b > 0) { const y = L(r(30), -r(44), b), v = L(30, 44, b); poly([P(r(30), r(30), 0), P(r(30), r(30), 30), P(r(v), y, v), P(r(30), y, 0)], wallW); poly([P(r(30), r(30), 30), P(r(v), y, v), P(hw(v) - 2, y, v), P(hw(30) - 2, r(30), 30)], rampTop); }
    if (e > 0) { const x0 = -r(c[3]), x = L(x0, r(z) - o, e), v = L(c[3], z, e); poly([P(x0, r(30), 0), P(x0, r(c[3]), c[3]), P(x, r(v), v), P(x, r(30), 0)], 'rgba(226,192,142,.62)'); poly([P(x0, r(c[3]), c[3]), P(x, r(v), v), P(x, hw(v) - 2, v), P(x0, hw(c[3]) - 2, c[3])], rampTop); }
    const at = (t) => foot.map((v, i) => L(v, near[i], t)), end = at(a), w = 13;
    poly([P(foot[0] + w, foot[1], 0), P(end[0] + w, end[1], end[2]), P(end[0] + w, end[1], 0)], wallW);
    poly([P(foot[0] - w, foot[1], 0), P(foot[0] + w, foot[1], 0), P(end[0] + w, end[1], end[2]), P(end[0] - w, end[1], end[2])], rampTop);
    sledges([foot, near, [r(44) - o / 2, -r(44), 44]], go, 9);
  }
  /** A helix on or inside the faces: it turns at each corner. from = the face it starts on (0 south, 1 west, 2 north, 3 east). */
  function helix(z, grade, from, inset, start = 0) {
    const out = []; let v = start, f = from;
    while (v < z) { const r = (u) => hw(u) - inset, a = r(v), rise = Math.min(z - v, 2 * a * grade), e = r(v + rise), part = rise / (2 * a * grade);
      const q = (s, u, m) => [[L(-m, m, s), m, u], [m, L(m, -m, s), u], [L(m, -m, s), -m, u], [-m, L(-m, m, s), u]][f % 4];
      out.push({ face: f % 4, a: q(0, v, a), b: q(part, v + rise, e) }); v += rise; f++; if (out.length > 40) break; }
    return out;
  }
  function inside(z, go) {
    straight(43, go * 1.6, 0, 11, 0.12);
    const run = helix(z, 0.07, 1, 9), n = cl(go * 1.5 - 0.25) * run.length;
    g.save(); g.shadowColor = '#ffb52e'; g.shadowBlur = 9;
    run.forEach((s, i) => { const t = cl(n - i); if (!t) return; const to = s.a.map((v, j) => L(v, s.b[j], t)); g.globalAlpha = s.face < 2 ? 1 : 0.38; line([s.a, to], '#ffe08a', 3); if (t === 1) { const p = P(...s.b); g.fillStyle = '#fff'; g.beginPath(); g.arc(...p, 3, 0, 7); g.fill(); } });
    g.restore();
  }
  function edges(z, go) {
    for (let f = 0; f < 4; f++) { const run = helix(z, Math.tan(7 * Math.PI / 180), f, 0), n = cl(go * 1.4) * run.length;
      run.forEach((s, i) => { const t = cl(n - i); if (!t || s.face > 1) return; const to = s.a.map((v, j) => L(v, s.b[j], t)), up = (p) => { const u = p[2] + 4.3, k = hw(u) / (hw(p[2]) || 1); return [p[0] * k, p[1] * k, u]; };
        poly([P(...s.a), P(...to), P(...up(to)), P(...up(s.a))], s.face ? '#3d1f12' : '#5c321c'); line([s.a, to], f ? '#f6e3bd' : '#ffd04d', f ? 1.6 : 3); if (!f) sledges([s.a, to], go, 4); }); }
  }

  /* ---------- two scenes of their own ---------- */
  function person(x, y, h, lean, c, arms) {
    g.strokeStyle = c; g.fillStyle = c; g.lineCap = 'round'; g.lineWidth = h * 0.13;
    const hip = [x, y - h * 0.48], neck = [x + lean * h * 0.3, y - h * 0.82];
    g.beginPath(); g.moveTo(x - h * 0.16 - lean * h * 0.18, y); g.lineTo(...hip); g.lineTo(x + h * 0.14 - lean * h * 0.05, y); g.moveTo(...hip); g.lineTo(...neck); if (arms) { g.moveTo(...neck); g.lineTo(...arms); } g.stroke();
    g.beginPath(); g.arc(neck[0] + lean * h * 0.06, neck[1] - h * 0.1, h * 0.085, 0, 7); g.fill();
  }
  function sledgeScene(go, fl) {
    const u = Math.min(W / 17, Hh * fl / 13), y = Hh * fl * 0.72, x0 = W / 2 - u * 6.6 + go * u * 1.6, dark = '#2a130b'; // u = one metre
    const sky = g.createLinearGradient(0, 0, 0, y); sky.addColorStop(0, '#5b3550'); sky.addColorStop(1, '#f0a468'); g.fillStyle = sky; g.fillRect(0, 0, W, y);
    g.fillStyle = '#d9a066'; g.fillRect(0, y, W, Hh);
    const wet = x0 + u * 3.7; g.fillStyle = '#9a6238'; g.fillRect(0, y, wet + u * 0.5, u * 0.34); // the wetted track, up to where the water falls
    g.fillStyle = '#7a4524'; g.beginPath(); g.moveTo(x0 - u * 0.4, y); g.lineTo(x0 + u * 2.6, y); g.quadraticCurveTo(x0 + u * 3.1, y - u * 0.1, x0 + u * 3.2, y - u * 0.5); g.lineTo(x0 + u * 2.7, y - u * 0.3); g.lineTo(x0 - u * 0.4, y - u * 0.3); g.fill();
    g.fillStyle = '#edc088'; g.fillRect(x0, y - u * 1.02, u * 1.27, u * 0.72); g.fillStyle = '#c98f58'; g.fillRect(x0 + u * 1.27, y - u * 1.02, u * 0.06, u * 0.72); // a mean block, 1.27 × 1.27 × 0.71 m (Petrie)
    person(x0 + u * 2.35, y - u * 0.3, u * 1.6, 0.35, dark, [x0 + u * 3.05, y - u * 1.15]);
    g.fillStyle = '#b5522b'; g.beginPath(); g.arc(x0 + u * 3.15, y - u * 1.1, u * 0.2, 0, 7); g.fill();
    g.strokeStyle = '#bfe3f2'; g.lineWidth = Math.max(2, u * 0.09); g.beginPath(); g.moveTo(x0 + u * 3.3, y - u * 1.02); g.quadraticCurveTo(x0 + u * 3.7, y - u * 0.9, wet, y); g.stroke();
    g.strokeStyle = '#f4e3c8'; g.lineWidth = Math.max(1.5, u * 0.06); g.beginPath(); g.moveTo(x0 + u * 2.9, y - u * 0.3); g.lineTo(x0 + u * 15, y - u * 0.95); g.stroke();
    for (let i = 0; i < 10; i++) { const x = x0 + u * (5.2 + i * 0.95); person(x, y + (i % 2 ? u * 0.1 : 0), u * 1.65, 0.75, dark, [x - u * 0.05, y - u * (0.48 + i * 0.05)]); }
    text('A mean block: about 1.3 m wide, 2.5 tonnes', W / 2, y + u * 0.34 + 26, { a: 'center', c: '#3a1c0f' });
  }
  function riverScene(far, go, fl) {
    const h = Hh * fl; g.fillStyle = '#c98d55'; g.fillRect(0, 0, W, Hh);
    const c = far ? [31.75, 27.15] : [31.21, 29.965], span = far ? 6.7 : 0.42, k = (h - 185) / span, X = (q) => [W / 2 + (q[0] - c[0]) * k * 0.88, 88 + (h - 130) / 2 - (q[1] - c[1]) * k]; // longitudes shrink by cos 28°
    const path = (pts) => { g.beginPath(); pts.forEach((q, i) => (i ? g.lineTo(...X(q)) : g.moveTo(...X(q)))); };
    g.lineCap = g.lineJoin = 'round';
    const near = [[31.3, 29.72], [31.27, 29.82], [31.255, 29.9], [31.23, 29.97], [31.225, 30.05], [31.2, 30.2]], river = far ? NILE : near;
    path(river); g.strokeStyle = '#7f9a4a'; g.lineWidth = far ? 18 : 90; g.stroke(); path(river); g.strokeStyle = '#2f7fa6'; g.lineWidth = far ? 6 : 26; g.stroke();
    const dot = (q, name, sub, side) => { const p = X(q); g.fillStyle = '#fff'; g.beginPath(); g.arc(...p, 5, 0, 7); g.fill(); text(name, p[0] + side * 12, p[1] + 1, { px: 15, a: side > 0 ? 'left' : 'right' }); if (sub) text(sub, p[0] + side * 12, p[1] + 18, { a: side > 0 ? 'left' : 'right' }); };
    const mark = (q) => { const p = X(q), s = far ? 11 : 20; g.lineWidth = 1.5; poly([[p[0] - s, p[1] + s * 0.5], [p[0], p[1] - s * 0.8], [p[0] + s, p[1] + s * 0.5]], '#fff6e0', '#5a2d18'); };
    let trip;
    if (far) trip = NILE.slice(0, 15).concat([GIZA]); else { const pool = [31.165, 29.985]; path([[31.23, 29.985], pool]); g.strokeStyle = '#2f7fa6'; g.lineWidth = 12; g.stroke(); const p = X(pool); g.fillStyle = '#2f7fa6'; g.beginPath(); g.ellipse(p[0], p[1], 20, 14, 0, 0, 7); g.fill(); trip = [[31.262, 29.925], [31.245, 29.94], [31.23, 29.985], pool]; }
    mark(GIZA); { const p = X(GIZA); text('The pyramid', p[0], p[1] - (far ? 14 : 24), { px: 15, a: far ? 'right' : 'center' }); }
    if (far) dot(NILE[0], 'Aswan', 'granite', -1); else { dot(TURA, 'Tura', 'limestone', 1); text('Pool of Khufu', X([31.165, 29.985])[0], X([31.165, 29.985])[1] + 34, { a: 'center' }); }
    const q = trip.map(X), len = [0]; for (let i = 1; i < q.length; i++) len.push(len.at(-1) + Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]));
    const u = far ? go : 1 - Math.abs(1 - go * 4 % 2), s = u * len.at(-1), i = Math.max(1, len.findIndex((v) => v >= s - 0.01)), f = (s - len[i - 1]) / (len[i] - len[i - 1] || 1), x = L(q[i - 1][0], q[i][0], f), y = L(q[i - 1][1], q[i][1], f);
    g.fillStyle = '#3a1c0f'; g.beginPath(); g.moveTo(x - 17, y - 5); g.quadraticCurveTo(x, y + 12, x + 17, y - 5); g.fill(); if (far || go * 4 % 2 < 1) { g.fillStyle = far ? '#e08e78' : '#fffaf0'; g.fillRect(x - 8, y - 9, 16, 7); }
    if (far) text('About 900 km', ...X([32.3, 27.6])); else text('The course of the river is approximate', W / 2, h - Hh * 0.055 - 8, { a: 'center' });
  }

  /* ---------- one frame ---------- */
  const camOf = (c) => ({ straight: [0.5, 0.72, 0.5], wrapped: [0.66, 0.62, 0.5], inside: [0.8, 0.56, 0.54], edges: [0.92, 0.5, 0.545], verdict: [0.92, 0.5, 0.545] }[c?.scene] || null);
  const low = () => (W > Hh && Hh <= 500 ? 0.08 : 0); // a phone on its side: the words start higher (styles/works.css)
  const floorOf = (c) => (c?.scene && !['white', 'today'].includes(c.scene) ? 0.6 : 0.69) - low();
  function draw(k, t) {
    const c = steps[k], go = cl((t - 0.12) / 0.8), full = Math.min(N, L(c.from, c.to, go)), i = Math.min(N - 1, Math.floor(full)), f = full - i, z = full >= N ? H : Z[i] + T[i] * f;
    const all = cl((full / N + k / steps.length) / 2), last = c.scene === 'today', into = sm(t / 0.2), own = (x) => x?.scene === c.scene, fl = L(floorOf(steps[k - 1]), floorOf(c), into);
    const fade = c.scene ? Math.min(own(steps[k - 1]) ? 1 : cl(t / 0.1), own(steps[k + 1]) ? 1 : cl((1 - t) / 0.08)) : 0;
    const yaw = L(0.62, 0.9, all); ca = Math.cos(yaw); sa = Math.sin(yaw);
    const fit = Math.min(W * 0.97 / (2 * B * (ca + sa)), Hh * 0.53 / (H * 0.93 + B * (ca + sa) * 0.36)), zo = c.to === 0 ? 0 : sm((full - 0.2) / 34);
    const from = camOf(steps[k - 1]), to = camOf(c), base = [1, 0.5, 0.645], cam = (to || from) ? mix(from || base, to || base, into) : base;
    S = zo < 1 ? Math.exp(L(Math.log(Math.max(fit * 9, W / 38)), Math.log(fit), zo)) : fit * cam[0];
    OX = OY = 0; const corner = P(B, B, 0); OX = W * cam[1] - L(corner[0], 0, zo); OY = Hh * (cam[2] - low()) - corner[1];
    // the sky goes from dawn to noon as the work goes on
    const day = (q) => (all < 0.5 ? mix(q[0], q[1], all * 2) : mix(q[1], q[2], all * 2 - 1)), sky = g.createLinearGradient(0, 0, 0, Hh * 0.6);
    sky.addColorStop(0, rgb(day([[26, 24, 62], [72, 72, 128], [46, 112, 170]]))); sky.addColorStop(1, rgb(day([[196, 92, 70], [240, 164, 116], [178, 214, 226]]))); g.fillStyle = sky; g.fillRect(0, 0, W, Hh);
    const hz = Math.max(Hh * 0.3, Math.min(Hh * 0.5, P(-B, -B, 0)[1] - Hh * 0.02)), gr = g.createLinearGradient(0, hz, 0, Hh * fl);
    gr.addColorStop(0, rgb(mix([120, 64, 44], [214, 164, 106], all))); gr.addColorStop(0.72, rgb(mix([92, 50, 34], [168, 112, 70], all))); gr.addColorStop(1, rgb(mix([80, 42, 28], [150, 98, 60], all))); g.fillStyle = gr; g.fillRect(0, hz, W, Hh);
    poly([P(B, -B, 0), P(B, B, 0), P(-B, B, 0), P(-B, -B, 0)], '#c08a5a33', '#ffe2b488');
    const white = c.scene === 'white', lineZ = H * (1 - sm(white ? go : 0) * 1.001), gold = c.scene === 'verdict' ? sm(go * 2) : 0;
    for (let j = 0; j <= i; j++) { const q = j < i ? 1 : f; if (q <= 0) continue; const w = white ? cl((Z[j] - lineZ) / 6 + 0.0001) : last ? cl(1 - go * 2.4) : 0; if (j === i) top(j - 1, 1, w); slab(j, q, w, Z[j] < 43 ? gold : 0); }
    top(f > 0 ? i : i - 1, f > 0 ? f : 1, white ? cl(go * 20) : last ? cl(1 - go * 2.4) : 0);
    const open = { queen: 1, giants: 1, gallery: 1, king: 1 }[c.id]; rooms(z, last ? sm(go * 2 - 0.8) : open ? 1 : c.id === 'door' ? cl((z - 17) / 4) : c.id === 'how' ? cl(1 - t * 3) : 0);
    if (RAMPS.has(c.scene)) { g.save(); g.globalAlpha = fade; if (c.scene !== 'verdict') ({ straight, wrapped, inside, edges })[c.scene](z, go); g.restore(); }
    if (c.scene === 'verdict') { const p = P(B * 0.2, hw(43), 21), q = P(B * 0.2, hw(66), 58); text(`${Math.round(below(43, H) * 100)}% of the stone`, ...p, { px: 15, a: 'center' }); text('35%', ...q, { px: 15, a: 'center' }); }
    if (c.scene === 'sledge' || c.scene === 'aswan' || c.scene === 'tura') { g.save(); g.globalAlpha = fade; if (c.scene === 'sledge') sledgeScene(go, fl); else riverScene(c.scene === 'aswan', go, fl); g.restore(); }
    // the words stand on dark ground; a shade at the top keeps the numbers readable over pale stone
    const fg = g.createLinearGradient(0, Hh * (fl - 0.055), 0, Hh * fl); fg.addColorStop(0, '#2b1a1200'); fg.addColorStop(1, '#2b1a12'); g.fillStyle = fg; g.fillRect(0, Hh * (fl - 0.055), W, Hh);
    const dim = Math.max(L(0.85, 0.25, sm(zo * 1.1)), ['sledge', 'aswan', 'tura'].includes(c.scene) ? 0.55 * fade : 0), deep = c.scene && !RAMPS.has(c.scene) && !last && c.scene !== 'white' ? 84 / Hh : 0.4, sh = g.createLinearGradient(0, 0, 0, Hh * deep);
    sh.addColorStop(0, `rgba(30,16,24,${dim})`); sh.addColorStop(0.6, `rgba(30,16,24,${dim * 0.75})`); sh.addColorStop(1, 'rgba(30,16,24,0)'); g.fillStyle = sh; g.fillRect(0, 0, W, Hh * deep);
    if (S > 4 && !c.scene) { const p = P(B + 2.2, B - 3, 0), m = S * 1.7 * 0.93; g.fillStyle = '#fff6e4'; g.beginPath(); g.arc(p[0], p[1] - m * 0.9, m * 0.1, 0, 7); g.fill(); g.beginPath(); g.roundRect(p[0] - m * 0.12, p[1] - m * 0.78, m * 0.24, m * 0.78, m * 0.1); g.fill(); text('1.7 m', p[0], p[1] - m - 6, { a: 'center' }); }
    if (full > 1.5 && full < N && !c.scene && c.from !== c.to) { // the layer going down now, beside a person, both to scale
      const e = Math.min(54, W * 0.14), h = T[i] * e / 1.7, x = W - 16 - e * 1.9, y = Hh * 0.245; g.fillStyle = '#fff'; g.beginPath(); g.roundRect(x - e * 0.48, y - e * 0.77, e * 0.26, e * 0.77, e * 0.1); g.fill(); g.beginPath(); g.arc(x - e * 0.35, y - e * 0.88, e * 0.1, 0, 7); g.fill();
      g.fillStyle = i >= M ? '#fbeedd' : '#eab372'; g.fillRect(x, y - h, e * 1.7, h); text(`${i >= M ? 'about ' : ''}${(T[i] * 100).toFixed(0)} cm`, x + e * 1.7, y + 17, { a: 'right' });
    }
    const v = below(z, H);
    return { layer: !last && full > M ? `${M}+` : String(Math.min(M, Math.ceil(full))), high: `${z.toFixed(z < 10 && z > 0 ? 1 : 0)} m`, stone: `${v > 0.99 && v < 1 ? 99 : Math.floor(v * 100)}%`, year: String(white || last ? 27 : Math.max(1, Math.ceil(v * 27))) };
  }
  return { draw, size() { const r = Math.min(3, devicePixelRatio || 1); W = canvas.clientWidth; Hh = canvas.clientHeight; canvas.width = W * r; canvas.height = Hh * r; g.setTransform(r, 0, 0, r, 0, 0); } };
}
