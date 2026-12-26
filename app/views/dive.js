// The dive on the AI road (#/ai; admin request, 26 Dec 2026): one picture, the traveller on a path to a door of light, with
// live code falling behind them. Pinch or tap the door and you fly through it into the same scene in the next colour: one
// level per step of a milestone. It ends at the last level the reader has, so it is never an endless loop and shows nothing
// of what is still to come. The picture is the admin's own (AI-generated); the colours and the code are drawn here.
import { ROAD } from '../road.js';

const W = 864, H = 1152;                 // the picture's own pixels: every number below is in them
const DOOR = { x: 504, y: 342, w: 49 };  // where the next level sits, in the brightest part of the door
const R = W / DOOR.w, LN = Math.log(R);  // one level = this much zoom
const PX = DOOR.x * R / (R - 1), PY = DOOR.y * R / (R - 1); // the one point that stays still while zooming
const PATH = [[504, 418], [560, 432], [326, 592], [534, 730], [538, 768], [130, 1152], [0, 1152], [0, 995], [388, 752], [388, 738], [212, 612], [212, 572]];
const BEAM = [470, 0, 90, 720];          // no code in front of the light
const GLYPHS = [...'0123456789{}<>=+∑∂∇λθπ√∞≈अकगनमरसह'];
const COL = 24, ROW = 27, TICK = 85;     // code columns and rows, and ms between two steps of the fall
/** One colour per step: the tint laid over the picture (null = as it is), its night, and the code's own colour. */
export const LEVELS = [{ tint: null, dark: '#0A1716', code: '#5CF29A' }, { tint: '#12B5C9', dark: '#06171A', code: '#54E6F5' }, { tint: '#2F6BFF', dark: '#030E2C', code: '#7FB0FF' }, { tint: '#9A4DFF', dark: '#170630', code: '#C79BFF' }, { tint: '#E0A800', dark: '#161104', code: '#FFD75A' }];
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const sheet = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };

/** Columns of code wherever the picture is dark and nothing stands in front. */
function columns(img) {
  const c = document.createElement('canvas'), k = 8; c.width = W / k; c.height = H / k;
  const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0, c.width, c.height);
  const px = g.getImageData(0, 0, c.width, c.height).data, path = new Path2D();
  PATH.forEach(([x, y], i) => path[i ? 'lineTo' : 'moveTo'](x, y)); path.closePath();
  const free = (x, y) => {
    if (x > BEAM[0] && x < BEAM[0] + BEAM[2] && y < BEAM[3]) return false;
    const i = 4 * (Math.min(c.width - 1, Math.floor(x / k)) + c.width * Math.min(c.height - 1, Math.floor(y / k)));
    return px[i] + px[i + 1] + px[i + 2] < 190 && ![[0, 0], [-13, 0], [13, 0], [0, -14], [0, 6]].some(([a, b]) => g.isPointInPath(path, x + a, y + b));
  };
  const out = [], rows = Math.ceil(H / ROW);
  for (let i = 0; i * COL < W; i++) {
    const x = i * COL + COL / 2, cells = Array.from({ length: rows }, (_, j) => (free(x, j * ROW + ROW / 2) ? GLYPHS[Math.floor(Math.random() * GLYPHS.length)] : ''));
    out.push({ x, cells, head: Math.random() * (rows + 20), speed: 0.35 + Math.random() * 0.65, tail: 9 + Math.random() * 16, soft: Math.random() < 0.4 ? 0.45 : 0.85 });
  }
  return { list: out, rows };
}

/**
 * host: the element to fill. count: how many levels this reader has. start / from: level to rest on / to fly in from.
 * onLevel(i): a new level is at rest. onMove(bool): flying or at rest. onDoor(): the door of the last level was tapped.
 */
export async function dive(host, { count, start = 0, from = start, onLevel, onMove, onDoor }) {
  const img = new Image(); img.src = `${ROAD}/art/door.webp`; await img.decode();
  if (!host.isConnected) return null;
  const canvas = document.createElement('canvas'), ctx = canvas.getContext('2d');
  canvas.className = 'dive__canvas'; canvas.setAttribute('aria-hidden', 'true'); host.prepend(canvas);
  const { list, rows } = columns(img), code = sheet(), soft = sheet(), still = calm();
  const tinted = new Map();
  const picture = (i) => {
    const L = LEVELS[i % LEVELS.length]; if (!L.tint) return img;
    if (!tinted.has(L.tint)) {
      const c = sheet(), g = c.getContext('2d');
      g.drawImage(img, 0, 0); g.globalCompositeOperation = 'color'; g.globalAlpha = 0.86; g.fillStyle = L.tint; g.fillRect(0, 0, W, H); tinted.set(L.tint, c);
    }
    return tinted.get(L.tint);
  };
  let z = clamp(from, 0, count - 1), rest = Math.round(z), moving = false, fly = null, ticked = 0, quiet = performance.now(), softOf = -1, seen = true, raf = 0;

  /** The falling code, white where a drop leads, in the colour of level i. */
  function drawCode(i) {
    const g = code.getContext('2d'); g.clearRect(0, 0, W, H);
    g.font = '600 21px ui-monospace, "Roboto Mono", Menlo, Consolas, monospace'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = LEVELS[i % LEVELS.length].code;
    for (const c of list) for (let j = 0; j < rows; j++) {
      if (!c.cells[j]) continue;
      const d = c.head - j, lit = d >= 0 && d < c.tail ? 1 - d / c.tail : 0, y = j * ROW + ROW / 2;
      const corner = c.x > 520 && y > 800 ? 0.4 : 1;            // the marker stands here: keep it readable
      g.globalAlpha = Math.max(0.05, lit * lit * c.soft) * corner; if (g.globalAlpha < 0.03) continue;
      const lead = d >= 0 && d < 1; if (lead) { g.fillStyle = '#F2FFF7'; g.globalAlpha = c.soft * corner; }
      g.fillText(c.cells[j], c.x, y); if (lead) g.fillStyle = LEVELS[i % LEVELS.length].code;
    }
  }
  function fall() {
    for (const c of list) {
      c.head += c.speed; if (c.head - c.tail > rows) { c.head = -Math.random() * 14; }
      const j = Math.floor(Math.random() * rows); if (c.cells[j] && Math.random() < 0.3) c.cells[j] = GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
    }
  }
  /** Level i with edges that melt into the light, for the moment it is still small. */
  function softPicture(i) {
    if (softOf === i) return soft;
    const g = soft.getContext('2d'); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H); g.drawImage(picture(i), 0, 0);
    g.globalCompositeOperation = 'destination-in'; g.save(); g.scale(1, H / W);
    const m = g.createRadialGradient(W / 2, W / 2, W * 0.12, W / 2, W / 2, W * 0.5); m.addColorStop(0, '#000'); m.addColorStop(1, 'transparent');
    g.fillStyle = m; g.fillRect(0, 0, W, W); g.restore(); softOf = i; return soft;
  }
  function draw() {
    const k = canvas.width / W, i = Math.min(count - 1, Math.floor(z + 1e-4)), t = Math.max(0, z - i), near = t > 0.5 ? i + 1 : i;
    const at = (s) => ctx.setTransform(k * s, 0, 0, k * s, k * PX * (1 - s), k * PY * (1 - s));
    ctx.globalAlpha = 1; at(R ** t); ctx.drawImage(picture(i), 0, 0, W, H);
    if (near === i) { ctx.globalAlpha = 1 - clamp(t * 2.4, 0, 1); ctx.drawImage(code, 0, 0); }
    if (t > 0 && i + 1 < count) {
      at(1); ctx.globalAlpha = clamp((t - 0.45) / 0.35, 0, 1); ctx.fillStyle = LEVELS[(i + 1) % LEVELS.length].dark; ctx.fillRect(0, 0, W, H); // the light gives way to the next night
      at(R ** (t - 1));
      ctx.globalAlpha = clamp((t - 0.2) / 0.35, 0, 1); ctx.drawImage(softPicture(i + 1), 0, 0);
      ctx.globalAlpha = clamp((t - 0.84) / 0.15, 0, 1); ctx.drawImage(picture(i + 1), 0, 0, W, H);
      if (near === i + 1) { ctx.globalAlpha = clamp((t - 0.6) / 0.4, 0, 1); ctx.drawImage(code, 0, 0); }
    }
    ctx.globalAlpha = 1;
  }
  const size = () => { const w = Math.round(host.clientWidth * Math.min(2, devicePixelRatio || 1)); if (w && canvas.width !== w) { canvas.width = w; canvas.height = Math.round(w * H / W); paint(); } };
  const paint = () => { drawCode(clamp(Math.round(z), 0, count - 1)); draw(); };
  const setMoving = (m) => { if (m !== moving) { moving = m; onMove?.(m); } };

  function frame(now) {
    raf = 0; if (!host.isConnected) { watch.disconnect(); resize.disconnect(); return; }
    let dirty = false;
    if (fly) {
      const p = clamp((now - fly.t0) / fly.ms, 0, 1), e = p < 0.5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2;
      z = fly.a + (fly.b - fly.a) * e; dirty = true; quiet = now;
      if (p === 1) { z = fly.b; fly = null; rest = z; setMoving(false); onLevel?.(rest); }
    }
    if (!still && now - ticked > TICK && now - quiet < 40000) { ticked = now; fall(); drawCode(clamp(Math.round(z), 0, count - 1)); dirty = true; } // after 40 s untouched the code settles
    if (dirty || held.size) draw();
    if (seen && (fly || held.size || (!still && now - quiet < 40000))) wake();
  }
  const wake = () => { raf ||= requestAnimationFrame(frame); };
  function go(i, ms) {
    const b = clamp(i, 0, count - 1); quiet = performance.now();
    if (still) { z = rest = b; fly = null; setMoving(false); paint(); onLevel?.(b); return; }
    if (Math.abs(b - z) < 1e-3) { z = rest = b; fly = null; setMoving(false); wake(); return; }
    fly = { a: z, b, t0: performance.now(), ms: ms ?? 900 + 900 * Math.min(2, Math.abs(b - z)) }; setMoving(true); wake();
  }

  // Two fingers dive and climb back; one finger still scrolls the page. A tap goes through the door.
  const held = new Map(); let pinch = null, tap = null;
  const gap = () => { const [a, b] = [...held.values()]; return Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)); };
  canvas.addEventListener('pointerdown', (e) => {
    held.set(e.pointerId, { x: e.clientX, y: e.clientY }); quiet = performance.now();
    if (held.size === 1) tap = { x: e.clientX, y: e.clientY, t: quiet };
    if (held.size === 2) { tap = null; fly = null; pinch = { gap: gap(), z, from: rest }; setMoving(true); held.forEach((_, id) => canvas.setPointerCapture?.(id)); }
    wake();
  });
  canvas.addEventListener('pointermove', (e) => {
    if (!held.has(e.pointerId)) return;
    held.set(e.pointerId, { x: e.clientX, y: e.clientY }); quiet = performance.now();
    if (tap && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) > 10) tap = null;
    if (pinch && held.size >= 2) z = clamp(pinch.z + 2.4 * Math.log(gap() / pinch.gap) / LN, 0, count - 1);
  });
  const up = (e) => {
    if (!held.delete(e.pointerId)) return;
    if (pinch && held.size < 2) {
      const d = z - pinch.from, to = Math.abs(d) < 0.15 ? pinch.from : d > 0 ? Math.ceil(z - 0.15) : Math.floor(z + 0.15);
      pinch = null; go(to, 250 + 1100 * Math.abs(to - z));
    } else if (tap && e.type === 'pointerup' && performance.now() - tap.t < 500 && !fly) {
      const b = canvas.getBoundingClientRect(), y = (e.clientY - b.top) / b.height, x = (e.clientX - b.left) / b.width;
      if (rest < count - 1) go(rest + 1); else if (x > 0.4 && x < 0.82 && y < 0.45) onDoor?.();
    }
    tap = null;
  };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  host.addEventListener('wheel', (e) => { if (!e.ctrlKey) return; e.preventDefault(); if (!fly && Math.abs(e.deltaY) > 1) go(rest + (e.deltaY < 0 ? 1 : -1)); }, { passive: false }); // a trackpad's pinch

  canvas.addEventListener('touchmove', (e) => { if (e.touches.length > 1 && e.cancelable) e.preventDefault(); }, { passive: false }); // two fingers dive, they do not scroll

  const watch = new IntersectionObserver(([x]) => { seen = x.isIntersecting; if (seen) { quiet = performance.now(); wake(); } }); watch.observe(canvas);
  const resize = new ResizeObserver(size); resize.observe(host);
  size(); for (let n = 0; n < 40; n++) fall(); paint(); wake();
  if (z !== start) setTimeout(() => go(start), 700); else onLevel?.(rest);
  return { go };
}
