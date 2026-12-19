"""Pen-and-ink toolkit for story plates (CLAUDE.md §4c, Picture brief): tapered brush strokes with a slight
hand wobble, leaf-shaped dashes and hatching clipped with shapely (pip install shapely).
Run a plate script with an output path, e.g. python3 scripts/art/three-hermits.py /tmp/plate.svg,
then paste the SVG into the work's <figure class="ink">. Fixed seeds: the same script gives the same drawing."""
import math, random
from shapely.geometry import LineString, Polygon, MultiLineString, GeometryCollection
from shapely.ops import unary_union

R = random.Random(7)
GOLD = '#E0B400'

def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s

def rel(pts, close=True):
    q = [(round(x, 1), round(y, 1)) for x, y in pts]
    out = f'M{f(q[0][0])} {f(q[0][1])}l'
    parts = []
    for (a, b), (c, d) in zip(q, q[1:]):
        dx, dy = round(c - a, 1), round(d - b, 1)
        parts.append(f(dx) + ('' if dy < 0 else ' ') + f(dy))
    s = ''.join((p if p.startswith('-') or i == 0 else ' ' + p) for i, p in enumerate(parts))
    return out + s + ('z' if close else '')

def catmull(pts, n=8):
    if len(pts) < 3:
        out = []
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        for i in range(n + 1): t = i / n; out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
        return out
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1])
    return out

def wobble(pts, amt):
    if amt <= 0: return pts
    ph = R.random() * 6.28; fr = R.uniform(0.6, 1.4)
    out = []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / max(1, n - 1)
        out.append((x + amt * math.sin(ph + t * 7 * fr), y + amt * math.cos(ph * 1.3 + t * 6 * fr)))
    return out

def brush(pts, w=1.6, start=0.25, end=0.25, wob=0.35, smooth=True, colour=None, n=4):
    """A tapered ink stroke along pts, filled shape."""
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        pts = [(x0 + (x1 - x0) * i / 7, y0 + (y1 - y0) * i / 7) for i in range(8)]; smooth = False
    c = catmull(pts, n) if smooth else pts
    c = wobble(c, wob)
    m = len(c)
    L, Rr = [], []
    for i in range(m):
        x, y = c[i]
        a = c[max(0, i - 1)]; b = c[min(m - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        t = i / (m - 1)
        prof = min(1, t / start if start else 1, (1 - t) / end if end else 1)
        prof = 0.18 + 0.82 * math.sin(prof * math.pi / 2)
        hw = w * prof / 2 * (1 + 0.12 * math.sin(i * 0.9))
        L.append((x + nx * hw, y + ny * hw)); Rr.append((x - nx * hw, y - ny * hw))
    poly = L + Rr[::-1]
    d = rel(poly)
    fill = f' fill="{colour}"' if colour else ''
    return f'<path{fill} d="{d}"/>'

def line(pts, w=0.7, colour=None, wob=0.2, smooth=False):
    c = catmull(pts, 6) if smooth else pts
    c = wobble(c, wob)
    d = 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in c)
    col = f' stroke="{colour}"' if colour else ''
    return f'<path stroke-width="{w}"{col} d="{d}"/>'

def _lines(g):
    if g.is_empty: return []
    if isinstance(g, LineString): return [list(g.coords)]
    if hasattr(g, 'geoms'):
        out = []
        for h in g.geoms: out += _lines(h)
        return out
    return []

def hatch(poly, angle=45, gap=3.0, w=0.6, colour=None, jitter=0.6, minlen=2, exclude=None):
    """Parallel hatch lines clipped to a shapely polygon; returns one path element."""
    if exclude is not None: poly = poly.difference(exclude)
    minx, miny, maxx, maxy = poly.bounds
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    rad = math.hypot(maxx - minx, maxy - miny) / 2 + 2
    a = math.radians(angle); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
    segs = []
    k = -rad
    while k <= rad:
        off = k + R.uniform(-jitter, jitter) * 0.4
        p0 = (cx + vx * off - ux * rad, cy + vy * off - uy * rad)
        p1 = (cx + vx * off + ux * rad, cy + vy * off + uy * rad)
        for s in _lines(poly.intersection(LineString([p0, p1]))):
            (x0, y0), (x1, y1) = s[0], s[-1]
            if math.hypot(x1 - x0, y1 - y0) < minlen: continue
            # pen lifts a touch short of the edge, unevenly
            t0 = R.uniform(0, 0.06); t1 = R.uniform(0, 0.06)
            segs.append((x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x1 - (x1 - x0) * t1, y1 - (y1 - y0) * t1))
        k += gap
    d = ''.join(f'M{f(a_)} {f(b_)}L{f(c_)} {f(d_)}' for a_, b_, c_, d_ in segs)
    col = f' stroke="{colour}"' if colour else ''
    return f'<path stroke-width="{w}"{col} d="{d}"/>' if d else ''

def poly(pts, n=6):
    return Polygon(catmull(pts, n))

def merge(body):
    """Join all plain filled paths (no attributes besides d) into one element."""
    plain = [b[9:-3] for b in body if b.startswith('<path d="') and b.endswith('"/>')]
    rest = [b for b in body if not (b.startswith('<path d="') and b.endswith('"/>'))]
    return rest + ['<path d="' + ''.join(plain) + '"/>']

def svg(w, h, label, body):
    body = merge(body)
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none" '
            f'stroke-linecap="round" stroke-linejoin="round">' + ''.join(body).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')

def dash_d(x0, y0, x1, y1, w):
    """A small leaf-shaped dash: thin ends, full width in the middle (subpath only)."""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    a = (x0 + dx * 0.3, y0 + dy * 0.3); b = (x0 + dx * 0.7, y0 + dy * 0.7)
    pts = [(x0, y0), (a[0] + nx * 0.9, a[1] + ny * 0.9), (b[0] + nx, b[1] + ny), (x1, y1), (b[0] - nx, b[1] - ny), (a[0] - nx * 0.9, a[1] - ny * 0.9)]
    return rel(pts)
