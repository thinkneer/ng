// Small pictures to touch (app/views/guide-play.js): one round friend made of light, and one thing that happens at each touch.
// Nothing moves by itself for long, nothing flashes, and after a few turns the friend goes to sleep: the toy has an end.
//   toy(canvas, kind, { hue, onTouch(part), onAsleep }) → { touch, stop }   part = which part of the words to say
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (t) => 1 - (1 - clamp(t)) ** 3;
const spring = (t) => { t = clamp(t); return 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2; };
const GOLD = '#FFD36B', INK = '#3A2A10', TURNS = 8, W = 360;
export const TOYS = ['bubbles', 'box', 'go', 'peek', 'balloon', 'train', 'night'];

function friend(c, x, y, r, { asleep = false, joy = 0, squash = 0 } = {}) {
  const glow = c.createRadialGradient(x, y, r * 0.6, x, y, r * 1.6);
  glow.addColorStop(0, 'rgba(255,211,107,.38)'); glow.addColorStop(1, 'rgba(255,211,107,0)');
  c.fillStyle = glow; c.beginPath(); c.arc(x, y, r * 1.6, 0, 7); c.fill();
  c.save(); c.translate(x, y); c.scale(1 + squash, 1 - squash);
  c.fillStyle = GOLD; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill();
  c.strokeStyle = c.fillStyle = INK; c.lineWidth = r * 0.09; c.lineCap = 'round';
  for (const s of [-1, 1]) {
    c.beginPath();
    if (asleep) { c.arc(s * r * 0.34, -r * 0.1, r * 0.13, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke(); } else { c.arc(s * r * 0.34, -r * 0.1, r * 0.1, 0, 7); c.fill(); }
  }
  c.beginPath(); c.arc(0, r * 0.12, r * (0.24 + 0.12 * joy), 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
  c.restore();
}
const round = (c, x, y, w, h, r) => { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };

// Each toy: draw(c, H, now, s) with s = its own state, and touch(s, x, y, H, now) → { say?: part, turn?: true } or nothing.
const KINDS = {
  bubbles: {
    start: () => ({ all: [], blow: -9e9 }),
    touch(s, x, y, H, now) {
      const at = (b) => ({ x: b.x + Math.sin((now - b.t) / 700 + b.w) * 10, y: b.y - (now - b.t) * b.v });
      const hit = s.all.find((b) => !b.pop && Math.hypot(at(b).x - x, at(b).y - y) < b.r + 14);
      if (hit) { Object.assign(hit, { pop: now, px: at(hit).x, py: at(hit).y }); return {}; }
      if (now - s.blow < 900) return null;
      s.blow = now;
      for (let i = 0; i < 6; i++) s.all.push({ x: W / 2 + (i - 2.5) * 48, y: H - 110, r: 17 + ((i * 7) % 5) * 4, v: 0.045 + ((i * 3) % 4) * 0.012, w: i, t: now + i * 110 });
      return { say: 0, turn: true };
    },
    draw(c, H, now, s, o) {
      s.all = s.all.filter((b) => (b.pop ? now - b.pop < 350 : b.y - (now - b.t) * b.v > -50));
      for (const b of s.all) {
        if (now < b.t) continue;
        const k = b.pop ? (now - b.pop) / 350 : 0, x = b.pop ? b.px : b.x + Math.sin((now - b.t) / 700 + b.w) * 10, y = b.pop ? b.py : b.y - (now - b.t) * b.v, r = b.r * ease((now - b.t) / 400);
        c.strokeStyle = `rgba(255,255,255,${0.85 * (1 - k)})`; c.lineWidth = 2;
        if (b.pop) { for (let i = 0; i < 8; i++) { const a = i * 0.785, d = r * (1 + k * 0.7); c.beginPath(); c.moveTo(x + Math.cos(a) * d, y + Math.sin(a) * d); c.lineTo(x + Math.cos(a) * (d + 7), y + Math.sin(a) * (d + 7)); c.stroke(); } continue; }
        c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.stroke();
        c.beginPath(); c.arc(x, y, r * 0.68, 3.5, 4.4); c.stroke();
      }
      const puff = clamp(1 - (now - s.blow) / 500);
      friend(c, W / 2, H - 62, 38, { ...o, squash: puff * 0.12 });
    },
    busy: (s) => s.all.length > 0,
  },
  box: {
    start: () => ({ t: -9e9 }),
    touch(s, x, y, H, now) { if (now - s.t < 3000) return null; s.t = now; return { say: 0, turn: true }; },
    draw(c, H, now, s, o) {
      const d = now - s.t, up = d < 2300 ? spring(d / 600) : 1 - ease((d - 2300) / 600), top = H * 0.6, bw = 170, x = W / 2 - bw / 2;
      c.save(); c.beginPath(); c.rect(0, 0, W, top + 4); c.clip(); if (up > 0.02) friend(c, W / 2, top + 50 - up * 120, 42, { ...o, joy: 1 }); c.restore();
      c.fillStyle = o.solid; round(c, x, top, bw, H * 0.26, 12); c.fill();
      c.fillStyle = 'rgba(255,255,255,.28)'; c.fillRect(W / 2 - 9, top, 18, H * 0.26);
      c.save(); c.translate(x - 8, top); c.rotate(-clamp(up) * 1.9); c.fillStyle = o.light; round(c, 0, -22, bw + 16, 24, 8); c.fill(); c.restore();
    },
    busy: (s, now) => now - s.t < 3000,
  },
  go: {
    start: () => ({ n: 0, t: -9e9, fly: -9e9 }),
    touch(s, x, y, H, now) {
      if (now - s.fly < 2600 || now - s.t < 500) return null;
      if (now - s.fly < 9e8 && s.n === 3) s.n = 0;
      s.n++; s.t = now;
      if (s.n === 3) { s.fly = now; return { say: 2, turn: true }; }
      return { say: s.n - 1 };
    },
    draw(c, H, now, s, o) {
      const d = now - s.fly, n = d > 2600 && s.n === 3 ? 0 : s.n;
      for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(44, H - 70 - i * 48, 15, 0, 7); c.fillStyle = i < n ? GOLD : 'rgba(255,255,255,.16)'; c.fill(); }
      const k = clamp(d / 2400), y = H - 62 - Math.sin(k * Math.PI) * (H - 130), low = n && n < 3 ? 0.07 * n : 0;
      if (k > 0 && k < 0.5) { c.strokeStyle = 'rgba(255,211,107,.5)'; c.lineWidth = 5; for (const q of [-16, 0, 16]) { c.beginPath(); c.moveTo(W / 2 + q, y + 48); c.lineTo(W / 2 + q, Math.min(H - 20, y + 48 + 90 * (1 - k * 2))); c.stroke(); } }
      friend(c, W / 2, y + low * 60, 40, { ...o, squash: low, joy: k > 0 && k < 1 ? 1 : 0 });
    },
    busy: (s, now) => now - s.fly < 2600,
  },
  peek: {
    start: () => ({ t: -9e9 }),
    touch(s, x, y, H, now) { if (now - s.t < 2800) return null; s.t = now; return { say: 0, turn: true }; },
    draw(c, H, now, s, o) {
      const d = now - s.t, open = d < 2000 ? ease(d / 500) : 1 - ease((d - 2000) / 700), y = H * 0.55;
      friend(c, W / 2, y - open * 6, 54, { ...o, joy: open });
      for (const m of [-1, 1]) {
        c.save(); c.translate(W / 2 + m * (34 + open * 108), y + 8); c.fillStyle = o.light;
        for (const [a, b, r] of [[-34, 8, 34], [0, -14, 44], [34, 8, 34], [0, 18, 38]]) { c.beginPath(); c.arc(a, b, r, 0, 7); c.fill(); }
        c.restore();
      }
    },
    busy: (s, now) => now - s.t < 2800,
  },
  balloon: {
    start: () => ({ n: 0, t: -9e9, fly: -9e9 }),
    touch(s, x, y, H, now) {
      if (now - s.fly < 4200 || now - s.t < 350) return null;
      if (s.n === 4) s.n = 0;
      s.n++; s.t = now;
      if (s.n === 4) { s.fly = now + 300; return { say: 0, turn: true }; }
      return { say: 0 };
    },
    draw(c, H, now, s, o) {
      const f = now - s.fly, back = f > 4200 && s.n === 4, n = back ? 0 : s.n, r = 20 + 13 * (n - 1 + spring((now - s.t) / 400)) * (n ? 1 : 0);
      const up = f > 0 && f < 4200 ? Math.sin(clamp(f / 4200) * Math.PI) * (H * 0.42) : 0, sway = up ? Math.sin(f / 500) * 10 : 0, fy = H - 56 - up, by = fy - 62 - r;
      c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 2; c.beginPath(); c.moveTo(W / 2 + sway, by + r); c.quadraticCurveTo(W / 2 + 12, by + r + 20, W / 2 + sway * 0.4, fy - 30); c.stroke();
      c.fillStyle = o.light; c.beginPath(); c.ellipse(W / 2 + sway, by, r * 0.9, r, 0, 0, 7); c.fill();
      c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(W / 2 + sway - r * 0.35, by - r * 0.4, r * 0.14, r * 0.24, 0.5, 0, 7); c.fill();
      friend(c, W / 2 + sway * 0.4, fy, 34, { ...o, joy: up ? 1 : 0 });
    },
    busy: (s, now) => now - s.fly < 4200,
  },
  train: {
    start: () => ({ on: false, x: 0, v: 0, t: 0, last: 0 }),
    touch(s, x, y, H, now) { if (now - s.t < 500) return null; s.t = now; s.on = !s.on; return s.on ? { say: 0 } : { say: 1, turn: true }; },
    draw(c, H, now, s, o) {
      const dt = Math.min(50, now - s.last || 16); s.last = now;
      s.v += ((s.on ? 0.13 : 0) - s.v) * Math.min(1, dt / 220); s.x += s.v * dt;
      const g = H - 54;
      c.fillStyle = 'rgba(255,255,255,.09)'; for (let i = -1; i < 4; i++) { const hx = i * 170 - ((s.x * 0.35) % 170); c.beginPath(); c.arc(hx + 85, g + 40, 110, Math.PI, 0); c.fill(); }
      c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(0, g, W, 3); for (let i = -1; i < 11; i++) c.fillRect(i * 40 - (s.x % 40), g + 6, 20, 4);
      friend(c, W / 2 + 22, g - 92, 34, { ...o, joy: s.on ? 1 : 0 });
      c.fillStyle = o.solid; round(c, W / 2 - 85, g - 74, 170, 54, 12); c.fill(); c.fillStyle = o.light; round(c, W / 2 - 85, g - 118, 54, 60, 10); c.fill();
      for (const q of [-52, 0, 52]) { c.save(); c.translate(W / 2 + q, g - 18); c.rotate(s.x / 18); c.fillStyle = '#10141F'; c.beginPath(); c.arc(0, 0, 18, 0, 7); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 3; c.beginPath(); c.moveTo(-12, 0); c.lineTo(12, 0); c.moveTo(0, -12); c.lineTo(0, 12); c.stroke(); c.restore(); }
    },
    busy: (s) => s.on || s.v > 0.002,
  },
  night: { // the end of the day: the friend asleep, one star for each game played
    start: (o) => ({ n: o.stars || 0, t: performance.now() }), touch: () => null,
    draw(c, H, now, s, o) {
      for (let i = 0; i < s.n; i++) { const k = ease((now - s.t - i * 450) / 700), a = (i + 1) / (s.n + 1), x = 40 + a * (W - 80), y = H * 0.36 - Math.sin(a * Math.PI) * H * 0.2, r = 11 * k; c.fillStyle = GOLD; c.beginPath(); for (let j = 0; j < 10; j++) { const q = r * (j % 2 ? 0.45 : 1), b = j * 0.628 - 1.571; c.lineTo(x + Math.cos(b) * q, y + Math.sin(b) * q); } c.fill(); }
      friend(c, W / 2, H * 0.66, 48, { asleep: true });
    },
    busy: (s, now) => now - s.t < 3500,
  },
};

/** A quiet clock for an activity: the friend crosses the sky and goes down behind the hill. → { stop } */
export function sunset(canvas, { hue = 220, ms, onEnd }) {
  const c = canvas.getContext('2d'), t0 = Date.now();
  let timer = 0;
  const draw = () => {
    if (!canvas.isConnected) return clearInterval(timer);
    const k = clamp((Date.now() - t0) / ms), r = canvas.getBoundingClientRect(), d = Math.min(3, devicePixelRatio || 1);
    canvas.width = Math.round(r.width * d); canvas.height = Math.round(r.height * d);
    const q = canvas.width / W, H = canvas.height / q, x = 40 + k * (W - 80), y = H * 0.36 + (2 * k - 0.6) ** 2 * H * 0.45;
    c.setTransform(q, 0, 0, q, 0, 0); friend(c, x, y, 17, { asleep: k >= 1 });
    c.fillStyle = `hsl(${hue} 40% 30%)`; c.beginPath(); c.ellipse(W * 0.75, H + 34, W * 0.7, 62, 0, 0, 7); c.fill();
    if (k >= 1) { clearInterval(timer); onEnd?.(); }
  };
  timer = setInterval(draw, 200); draw();
  return { stop: () => clearInterval(timer) };
}

export function toy(canvas, kind, { hue = 220, stars = 0, onTouch, onAsleep } = {}) {
  const k = KINDS[kind], c = canvas.getContext('2d'), s = k.start({ stars }), look = { solid: `hsl(${hue} 62% 58%)`, light: `hsl(${hue} 78% 78%)` };
  let turns = 0, asleep = false, stopped = false, drawn = 0;
  const size = () => { const r = canvas.getBoundingClientRect(), d = Math.min(3, devicePixelRatio || 1); const w = Math.round(r.width * d), h = Math.round(r.height * d); if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; } return h / (w / W || 1); };
  const frame = (now) => {
    if (stopped || !canvas.isConnected) return;
    if (canvas.offsetWidth) {
      const H = size(), q = canvas.width / W, bob = asleep || calm() ? 0 : Math.sin(now / 900) * 2;
      c.setTransform(q, 0, 0, q, 0, bob * q); c.clearRect(-9, -9, W + 18, H + 18);
      k.draw(c, H, now, s, { ...look, asleep });
      if (turns >= TURNS && !asleep && !k.busy(s, now)) { asleep = true; drawn = 0; onAsleep?.(); }
    }
    if (asleep && drawn++ > 2) return; // at rest: nothing left to draw
    requestAnimationFrame(frame);
  };
  const touch = (x, y) => {
    if (asleep || turns >= TURNS) return;
    const H = canvas.height / (canvas.width / W || 1), r = k.touch(s, x, y, H, performance.now());
    if (!r) return;
    if (r.turn) turns++;
    if (r.say != null) onTouch?.(r.say);
  };
  canvas.addEventListener('pointerdown', (e) => { e.preventDefault(); const b = canvas.getBoundingClientRect(), q = b.width / W; touch((e.clientX - b.left) / q, (e.clientY - b.top) / q); });
  canvas.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); touch(-99, -99); } });
  requestAnimationFrame(frame);
  return { stop: () => { stopped = true; } };
}
