// ng-lab: a "living diagram", the signature piece of a technical chapter. The author names a ready-made
// simulation (kind) and the app draws it from physics, live: drag, change, read the numbers.
//   kind: lens-bench   object in front of a convex / concave lens or a concave / convex mirror; drag the object,
//                      slide f; the three principal rays, the image and u, v, m, nature update together.
//   kind: field-lines  two point charges; drag them, change the second charge; field lines are traced from
//                      Coulomb's law, the neutral point is marked, a tap shows the force on a small +q.
// Prints as a static frame of the current state.
import { esc, mdInline, haptic } from './kit.js';

export async function render(body, spec) {
  const note = spec.note ? `<p class="ngb__caption">${await mdInline(spec.note)}</p>` : '';
  if (spec.kind === 'lens-bench') return lensBench(body, spec, note);
  if (spec.kind === 'field-lines') return fieldLines(body, spec, note);
  throw new Error(`unknown lab kind ${spec.kind}`);
}

/** Liang–Barsky: the part of segment (x1,y1)→(x2,y2) inside [0,W]×[0,H], or null. */
function clip(x1, y1, x2, y2, W, H) {
  let t0 = 0, t1 = 1; const dx = x2 - x1, dy = y2 - y1;
  for (const [p, q] of [[-dx, x1], [dx, W - x1], [-dy, y1], [dy, H - y1]]) {
    if (p === 0) { if (q < 0) return null; continue; }
    const r = q / p; if (p < 0) { if (r > t1) return null; if (r > t0) t0 = r; } else { if (r < t0) return null; if (r < t1) t1 = r; }
  }
  return [x1 + t0 * dx, y1 + t0 * dy, x1 + t1 * dx, y1 + t1 * dy];
}
const seg = (c, cls) => (c ? `<path class="${cls}" d="M${c[0].toFixed(1)},${c[1].toFixed(1)} L${c[2].toFixed(1)},${c[3].toFixed(1)}"/>` : '');

const r1 = (x) => (Math.abs(x) >= 100 ? Math.round(x) : Math.round(x * 10) / 10);
const signed = (x) => (x > 0 ? '+' : x < 0 ? '−' : '') + String(r1(Math.abs(x)));

/* ---------------- lens and mirror bench ---------------- */
function lensBench(body, spec, note) {
  const W = 340, H = 210, X0 = 200, Y0 = 105, S = 2.4, OH = 34; // element at X0; 1 cm = S units; object 34 units tall
  const ELEMENTS = [['convex', 'Convex lens'], ['concave-lens', 'Concave lens'], ['concave-mirror', 'Concave mirror'], ['convex-mirror', 'Convex mirror']];
  const st = { el: 'convex', F: 20, u: -35 };
  body.innerHTML = `<div class="ngl">
    <div class="chips" role="group" aria-label="Lens or mirror">${ELEMENTS.map(([k, l]) => `<button class="chip chip--outline" type="button" data-el="${k}" aria-pressed="${k === st.el}">${l}</button>`).join('')}</div>
    <div class="ngl__stage"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(spec.title)}" data-svg></svg></div>
    <p class="ngl__hint t-footnote t-2 no-print">Drag the object arrow along the axis.</p>
    <div class="ngg__sliders"><label class="ngg__slider"><span class="ngg__sname">Focal length |f| (cm)</span><input type="range" min="8" max="30" step="1" value="${st.F}" data-f aria-label="Focal length in centimetres"><output class="tnum" data-fo>${st.F}</output></label></div>
    <div class="ngl__read" data-read aria-live="polite"></div>
    ${note}
  </div>`;
  const root = body.querySelector('.ngl'), svg = root.querySelector('[data-svg]'), read = root.querySelector('[data-read]');
  const isMirror = () => st.el.endsWith('mirror');
  const fSigned = () => ({ convex: st.F, 'concave-lens': -st.F, 'concave-mirror': -st.F, 'convex-mirror': st.F })[st.el];

  const draw = () => {
    const f = fSigned(), u = st.u, mirror = isMirror();
    // New Cartesian signs, light from the left. Lens: 1/v − 1/u = 1/f, m = v/u. Mirror: 1/v + 1/u = 1/f, m = −v/u.
    const inv = mirror ? 1 / f - 1 / u : 1 / f + 1 / u;
    const atInf = Math.abs(inv) < 1 / 900;
    const v = atInf ? Infinity : 1 / inv;
    const m = atInf ? Infinity : mirror ? -v / u : v / u;
    const real = !atInf && (mirror ? v < 0 : v > 0);
    const xo = X0 + u * S, yo = Y0 - OH;
    const xi = X0 + v * S, yi = Y0 - m * OH;
    const xEnd = mirror ? -2 * W : 3 * W; // far beyond the frame; clip() trims every segment to the frame
    const P = [];
    // where each principal ray meets the lens / mirror plane
    P.push(yo); // parallel to the axis
    P.push(Y0); // through the optical centre / to the pole
    const xF1 = mirror ? X0 + f * S : X0 - f * S; // the focus the incoming ray aims through (lens: first focus)
    if (Math.abs(xF1 - xo) > 3) { const yp = yo + (Y0 - yo) * (X0 - xo) / (xF1 - xo); if (Math.abs(yp - Y0) < 98) P.push(yp); }
    const centreDir = mirror ? [-(X0 - xo), Y0 - yo] : [X0 - xo, Y0 - yo];
    const ext = (x, y, dx, dy) => { const t = (xEnd - x) / (dx || 1e-9); return t > 0 ? [x + dx * t, y + dy * t] : [x, y]; };
    let rays = '', backs = '';
    for (const yp of P) {
      let dx, dy;
      if (atInf) { [dx, dy] = centreDir; }
      else if (real) { dx = xi - X0; dy = yi - yp; }
      else { dx = X0 - xi; dy = yp - yi; }
      if (mirror && dx > 0) { dx = -dx; dy = -dy; }
      if (!mirror && dx < 0) { dx = -dx; dy = -dy; }
      const [ex, ey] = ext(X0, yp, dx, dy);
      rays += seg(clip(xo, yo, X0, yp, W, H), 'ngl__ray') + seg(clip(X0, yp, ex, ey, W, H), 'ngl__ray');
      if (!atInf && !real) backs += seg(clip(X0, yp, xi, yi, W, H), 'ngl__back');
    }
    // axis marks: F and 2F (C for mirrors)
    const marks = [];
    const Fa = Math.abs(f);
    if (mirror) { const side = f < 0 ? -1 : 1; marks.push([X0 + side * Fa * S, 'F'], [X0 + side * 2 * Fa * S, 'C']); }
    else marks.push([X0 - Fa * S, 'F'], [X0 + Fa * S, 'F'], [X0 - 2 * Fa * S, '2F'], [X0 + 2 * Fa * S, '2F']);
    const markSvg = marks.filter(([x]) => x > 4 && x < W - 4).map(([x, l]) => `<line x1="${x}" x2="${x}" y1="${Y0 - 3}" y2="${Y0 + 3}" stroke="currentColor"/><text x="${x}" y="${Y0 + 15}" text-anchor="middle" class="ngl__lab">${l}</text>`).join('');
    const element = {
      convex: `<path class="ngl__glass" d="M${X0},${Y0 - 72} Q${X0 + 13},${Y0} ${X0},${Y0 + 72} Q${X0 - 13},${Y0} ${X0},${Y0 - 72} Z"/>`,
      'concave-lens': `<path class="ngl__glass" d="M${X0 - 9},${Y0 - 72} L${X0 + 9},${Y0 - 72} Q${X0 + 2},${Y0} ${X0 + 9},${Y0 + 72} L${X0 - 9},${Y0 + 72} Q${X0 - 2},${Y0} ${X0 - 9},${Y0 - 72} Z"/>`,
      'concave-mirror': `<path class="ngl__mirror" d="M${X0 - 7},${Y0 - 74} Q${X0 + 7},${Y0} ${X0 - 7},${Y0 + 74}"/>${hatch(X0 + 1, Y0)}`,
      'convex-mirror': `<path class="ngl__mirror" d="M${X0 + 5},${Y0 - 74} Q${X0 - 9},${Y0} ${X0 + 5},${Y0 + 74}"/>${hatch(X0 + 4, Y0)}`,
    }[st.el];
    const imgH = Y0 - yi;
    const showImg = !atInf && Math.abs(imgH) < 95 && xi > 6 && xi < W - 6;
    svg.innerHTML = `<g fill="none" stroke="currentColor" stroke-width="1.2">
        <line x1="0" x2="${W}" y1="${Y0}" y2="${Y0}" class="ngl__axis"/>${markSvg}${element}
        <g class="ngl__rays">${rays}</g><g class="ngl__backs">${backs}</g>
        ${showImg ? `<path class="ngl__img${real ? '' : ' is-virtual'}" d="M${xi.toFixed(1)},${Y0} L${xi.toFixed(1)},${(yi + (imgH > 0 ? 7 : -7)).toFixed(1)}"/><path class="ngl__imghead${real ? '' : ' is-virtual'}" d="M${(xi - 5).toFixed(1)},${(yi + (imgH > 0 ? 8 : -8)).toFixed(1)} L${xi.toFixed(1)},${yi.toFixed(1)} L${(xi + 5).toFixed(1)},${(yi + (imgH > 0 ? 8 : -8)).toFixed(1)}"/><text x="${xi.toFixed(1)}" y="${(imgH > 0 ? yi - 6 : yi + 14).toFixed(1)}" text-anchor="middle" class="ngl__lab" stroke="none">I</text>` : ''}
        <g class="ngl__obj" data-obj><line x1="${xo}" x2="${xo}" y1="${Y0}" y2="${yo + 7}" stroke-width="3"/><path d="M${xo - 6},${yo + 9} L${xo},${yo} L${xo + 6},${yo + 9} Z" stroke="none"/><text x="${xo}" y="${yo - 6}" text-anchor="middle" class="ngl__lab" stroke="none">O</text><rect x="${xo - 16}" y="${yo - 10}" width="32" height="${OH + 22}" fill="transparent" stroke="none"/></g>
      </g>`;
    const nature = atInf ? 'The object is at the focus: the rays leave parallel and the image is at infinity.'
      : `${real ? 'Real' : 'Virtual'}, ${m < 0 ? 'inverted' : 'erect'}, ${Math.abs(Math.abs(m) - 1) < 0.03 ? 'same size' : Math.abs(m) > 1 ? 'magnified' : 'diminished'}${real ? (mirror ? ', in front of the mirror' : ', on the far side of the lens') : (mirror ? ', behind the mirror' : ', on the same side as the object')}.`;
    const law = mirror ? '1/v + 1/u = 1/f' : '1/v − 1/u = 1/f';
    read.innerHTML = `<div class="ngl__nums tnum"><span>u = <b>${signed(u)}</b> cm</span><span>f = <b>${signed(f)}</b> cm</span><span>v = <b>${atInf ? '∞' : signed(v)}</b>${atInf ? '' : ' cm'}</span><span>m = <b>${atInf ? '∞' : signed(m)}</b></span></div><p class="t-footnote">${nature} <span class="t-2">(${law}, New Cartesian signs.)</span></p>`;
    root.dataset.state = `u=${r1(u)}, f=${r1(f)}`;
  };
  function hatch(x, y) { let s = ''; for (let k = -66; k <= 66; k += 12) s += `<line x1="${x + 2}" y1="${y + k}" x2="${x + 9}" y2="${y + k - 6}" stroke-width="0.8"/>`; return s; }

  root.addEventListener('click', (e) => {
    const b = e.target.closest('[data-el]'); if (!b) return;
    st.el = b.dataset.el; root.querySelectorAll('[data-el]').forEach((x) => x.setAttribute('aria-pressed', String(x === b))); haptic(); draw();
  });
  root.querySelector('[data-f]').addEventListener('input', (e) => { st.F = Number(e.target.value); root.querySelector('[data-fo]').textContent = st.F; draw(); });
  let drag = false;
  const toU = (e) => { const r = svg.getBoundingClientRect(); const x = ((e.clientX - r.left) / r.width) * W; st.u = Math.max(-80, Math.min(-3, Math.round(((x - X0) / S) * 2) / 2)); draw(); };
  svg.addEventListener('pointerdown', (e) => { if (!e.target.closest('[data-obj]')) { const r = svg.getBoundingClientRect(); const x = ((e.clientX - r.left) / r.width) * W; if (Math.abs(x - (X0 + st.u * S)) > 22) return; } drag = true; svg.setPointerCapture?.(e.pointerId); e.preventDefault(); toU(e); });
  svg.addEventListener('pointermove', (e) => { if (drag) toU(e); });
  svg.addEventListener('pointerup', () => { drag = false; });
  svg.addEventListener('pointercancel', () => { drag = false; });
  draw();
}

/* ---------------- field lines of two point charges ---------------- */
function fieldLines(body, spec, note) {
  const W = 340, H = 230;
  const PRESETS = [['Dipole', [[115, 115, 1], [225, 115, -1]]], ['Two equal + charges', [[115, 115, 1], [225, 115, 1]]], ['+2q and −q', [[115, 115, 2], [225, 115, -1]]], ['One charge', [[170, 115, 1], [300, 200, 0]]]];
  let Q = PRESETS[0][1].map((c) => [...c]);
  let probe = null;
  body.innerHTML = `<div class="ngl">
    <div class="chips" role="group" aria-label="Arrangement">${PRESETS.map(([l], k) => `<button class="chip chip--outline" type="button" data-p="${k}" aria-pressed="${k === 0}">${l}</button>`).join('')}</div>
    <div class="ngl__stage"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(spec.title)}" data-svg></svg></div>
    <p class="ngl__hint t-footnote t-2 no-print">Drag a charge. Tap empty space to see the force on a small +q there.</p>
    <div class="ngg__sliders"><label class="ngg__slider"><span class="ngg__sname">Second charge (× q)</span><input type="range" min="-3" max="3" step="1" value="${Q[1][2]}" data-q aria-label="Second charge in units of q"><output class="tnum" data-qo>${Q[1][2]}</output></label></div>
    <div class="ngl__read t-footnote" data-read aria-live="polite"></div>
    ${note}
  </div>`;
  const root = body.querySelector('.ngl'), svg = root.querySelector('[data-svg]'), read = root.querySelector('[data-read]');
  const E = (x, y) => { let ex = 0, ey = 0; for (const [cx, cy, q] of Q) { if (!q) continue; const dx = x - cx, dy = y - cy; const r2 = dx * dx + dy * dy + 1e-6; const r3 = r2 * Math.sqrt(r2); ex += (q * dx) / r3; ey += (q * dy) / r3; } return [ex, ey]; };
  const trace = (x, y, sgn) => {
    const pts = [[x, y]];
    for (let k = 0; k < 900; k++) {
      const [ex, ey] = E(x, y); const n = Math.hypot(ex, ey); if (!n) break;
      x += (sgn * 2 * ex) / n; y += (sgn * 2 * ey) / n; pts.push([x, y]);
      if (x < -160 || x > W + 160 || y < -160 || y > H + 160) break; // lines may loop out and come back
      if (Q.some(([cx, cy, q]) => q && Math.sign(q) === -sgn && Math.hypot(x - cx, y - cy) < 7)) break;
    }
    return pts;
  };
  const draw = () => {
    const pos = Q.filter((c) => c[2] > 0), neg = Q.filter((c) => c[2] < 0);
    const from = pos.length ? pos : neg, sgn = pos.length ? 1 : -1;
    let lines = '';
    for (const [cx, cy, q] of from) {
      const n = 12 * Math.abs(q);
      for (let k = 0; k < n; k++) {
        const a = (2 * Math.PI * (k + 0.5)) / n;
        const pts = trace(cx + 7 * Math.cos(a), cy + 7 * Math.sin(a), sgn);
        if (pts.length < 3) continue;
        let d = '', pen = false; // only the parts inside the frame (lines may leave and come back)
        for (const [x, y] of pts) { const inside = x >= 0 && x <= W && y >= 0 && y <= H; if (inside) { d += `${pen ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`; } pen = inside; }
        if (!d) continue;
        // arrow about 50 units out from the charge, pointing along E
        const mid = pts[Math.min(pts.length - 2, 24)];
        const [ex, ey] = E(mid[0], mid[1]); const an = Math.atan2(ey, ex) * 180 / Math.PI;
        const midIn = mid[0] > 5 && mid[0] < W - 5 && mid[1] > 5 && mid[1] < H - 5;
        lines += `<path d="${d}" class="ngl__line"/>${midIn ? `<path d="M-4,-3 L3,0 L-4,3" class="ngl__arrow" transform="translate(${mid[0].toFixed(1)} ${mid[1].toFixed(1)}) rotate(${an.toFixed(0)})"/>` : ''}`;
      }
    }
    // neutral point: where the fields cancel, i.e. |E| is tiny compared with the fields of the charges one by one
    let best = null;
    if (Q.filter((c) => c[2]).length > 1) for (let x = 4; x < W; x += 2) for (let y = 4; y < H; y += 2) {
      let near = false, each = 0;
      for (const [cx, cy, q] of Q) { if (!q) continue; const r2 = (x - cx) ** 2 + (y - cy) ** 2; if (r2 < 196) near = true; each += Math.abs(q) / r2; }
      if (near) continue;
      const ratio = Math.hypot(...E(x, y)) / each; if (!best || ratio < best[2]) best = [x, y, ratio];
    }
    const neutral = best && best[2] < 0.08 ? best : null;
    const charges = Q.map(([cx, cy, q], i) => (q ? `<g class="ngl__q${q > 0 ? ' is-pos' : ' is-neg'}" data-q="${i}"><circle cx="${cx}" cy="${cy}" r="${9 + 2 * Math.abs(q)}"/><text x="${cx}" y="${cy + 4}" text-anchor="middle">${q > 0 ? '+' : '−'}${Math.abs(q) > 1 ? Math.abs(q) : ''}</text><circle cx="${cx}" cy="${cy}" r="22" fill="transparent" stroke="none"/></g>` : '')).join('');
    let probeSvg = '';
    if (probe) { const [ex, ey] = E(...probe); const n = Math.hypot(ex, ey); if (n) { const ux = ex / n, uy = ey / n; probeSvg = `<g class="ngl__probe"><circle cx="${probe[0]}" cy="${probe[1]}" r="3"/><line x1="${probe[0]}" y1="${probe[1]}" x2="${(probe[0] + 26 * ux).toFixed(1)}" y2="${(probe[1] + 26 * uy).toFixed(1)}"/><path d="M-5,-4 L4,0 L-5,4" transform="translate(${(probe[0] + 26 * ux).toFixed(1)} ${(probe[1] + 26 * uy).toFixed(1)}) rotate(${(Math.atan2(uy, ux) * 180 / Math.PI).toFixed(0)})"/></g>`; } }
    svg.innerHTML = `<g fill="none" stroke="currentColor">${lines}</g>${neutral ? `<g class="ngl__neutral"><path d="M${neutral[0] - 5},${neutral[1] - 5} L${neutral[0] + 5},${neutral[1] + 5} M${neutral[0] + 5},${neutral[1] - 5} L${neutral[0] - 5},${neutral[1] + 5}"/><text x="${neutral[0]}" y="${neutral[1] - 9}" text-anchor="middle">E = 0</text></g>` : ''}${probeSvg}${charges}`;
    const total = Q.reduce((a, c) => a + c[2], 0);
    read.innerHTML = `${neutral ? '<b>E = 0</b> marks the neutral point, where the two fields cancel. ' : ''}Lines start on + and end on −${total !== 0 && Q.filter((c) => c[2]).length > 1 ? `; the net charge is ${total > 0 ? "+" : "−"}${Math.abs(total) > 1 ? Math.abs(total) : ""}q, so the lines of that extra charge run off to infinity` : ''}. ${probe ? 'The arrow shows the force on a small +q.' : ''}`;
  };
  root.addEventListener('click', (e) => {
    const b = e.target.closest('[data-p]'); if (!b) return;
    Q = PRESETS[Number(b.dataset.p)][1].map((c) => [...c]); probe = null;
    root.querySelectorAll('[data-p]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    root.querySelector('[data-q]').value = Q[1][2]; root.querySelector('[data-qo]').textContent = Q[1][2]; haptic(); draw();
  });
  root.querySelector('[data-q]').addEventListener('input', (e) => { Q[1][2] = Number(e.target.value); root.querySelector('[data-qo]').textContent = Q[1][2]; root.querySelectorAll('[data-p]').forEach((x) => x.setAttribute('aria-pressed', 'false')); draw(); });
  let drag = null, moved = false, raf = 0;
  const pt = (e) => { const r = svg.getBoundingClientRect(); return [((e.clientX - r.left) / r.width) * W, ((e.clientY - r.top) / r.height) * H]; };
  svg.addEventListener('pointerdown', (e) => { const g = e.target.closest('[data-q]'); moved = false; if (g) { drag = Number(g.dataset.q); svg.setPointerCapture?.(e.pointerId); e.preventDefault(); } });
  svg.addEventListener('pointermove', (e) => {
    if (drag == null) return; moved = true;
    const [x, y] = pt(e); Q[drag][0] = Math.max(14, Math.min(W - 14, x)); Q[drag][1] = Math.max(14, Math.min(H - 14, y));
    if (!raf) raf = requestAnimationFrame(() => { raf = 0; draw(); });
  });
  svg.addEventListener('pointerup', (e) => { if (drag == null && !moved) { probe = pt(e); draw(); } drag = null; });
  svg.addEventListener('pointercancel', () => { drag = null; });
  draw();
}
