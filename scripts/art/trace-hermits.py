# Trace the three hermits from an AI-assisted sketch made from our own plate (Niyaz, 19 Dec 2026)
# into ink paths in the plate's 600x400 space, plus a silhouette that keeps sea and gold strokes off them.
# Usage: python3 scripts/art/trace-hermits.py SKETCH.png [lum-threshold 195] [thicken 1] > writes three-hermits-hermits.json
# Needs: pip install potracer shapely pillow numpy. The sketch is kept in the project files, not the repo.
import os, numpy as np, potrace, json, sys
from collections import deque
from PIL import Image, ImageDraw, ImageFilter
from shapely.geometry import box
from shapely.ops import unary_union
SRC = sys.argv[1]
X0, Y0, X1, Y1 = 640, 322, 890, 490
K = 3
S, OX, OY = 1.533, 122.3, 60.0
im = Image.open(SRC).convert('RGB').crop((X0, Y0, X1, Y1))
big = im.resize(((X1 - X0) * K, (Y1 - Y0) * K), Image.LANCZOS)
px = np.asarray(big).astype(int); R, G, B = px[..., 0], px[..., 1], px[..., 2]
lum = 0.3 * R + 0.59 * G + 0.11 * B
gold = (R - B > 40) & (R > 120)
ink = (lum < float(sys.argv[2]) if len(sys.argv)>2 else lum<150) & ~gold
ink = np.asarray(Image.fromarray((ink*255).astype("uint8")).filter(ImageFilter.MaxFilter(int(sys.argv[3]) if len(sys.argv)>3 else 1))) > 0
h, w = ink.shape
# connected components
lab = np.zeros(ink.shape, int); comps = []
n = 0
for y in range(h):
    for x in range(w):
        if ink[y, x] and not lab[y, x]:
            n += 1; q = deque([(y, x)]); lab[y, x] = n; pts = []
            while q:
                cy, cx = q.popleft(); pts.append((cy, cx))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = cy + dy, cx + dx
                        if 0 <= yy < h and 0 <= xx < w and ink[yy, xx] and not lab[yy, xx]:
                            lab[yy, xx] = n; q.append((yy, xx))
            ys = [p[0] for p in pts]; xs = [p[1] for p in pts]
            comps.append((n, len(pts), min(xs), max(xs), min(ys), max(ys)))
main = [c for c in comps if c[1] > 1500]
mx0 = min(c[2] for c in main) - 6; mx1 = max(c[3] for c in main) + 6
my0 = min(c[4] for c in main) - 12; my1 = max(c[5] for c in main) + 6
keep = np.zeros_like(ink)
for (i, sz, x0, x1, y0, y1) in comps:
    hh, ww = y1 - y0 + 1, x1 - x0 + 1
    dash = hh <= 4 * K / 1.5 and ww >= 2.2 * hh
    inside = x0 >= mx0 and x1 <= mx1 and y0 >= my0 and y1 <= my1
    if sz > 1500 or (inside and not dash and sz > 6):
        keep |= (lab == i)
# drop the loose dashes that are inside but far from any big figure: fine as is
paths = potrace.Bitmap(~keep).trace(turdsize=8, alphamax=1.0, opticurve=True, opttolerance=0.3)
def T(p): return ((X0 + p.x / K - OX) / S, (Y0 + p.y / K - OY) / S)
d = []
for c in paths:
    x, y = T(c.start_point); d.append(f'M{x:.1f} {y:.1f}')
    for seg in c.segments:
        if seg.is_corner:
            a = T(seg.c); b = T(seg.end_point); d.append(f'L{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}')
        else:
            a = T(seg.c1); b = T(seg.c2); e = T(seg.end_point); d.append(f'C{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f}')
    d.append('Z')
# silhouette for keeping sea and gold strokes off the figures: dilate, then fill holes from the border
m = Image.fromarray((keep * 255).astype('uint8')).filter(ImageFilter.MaxFilter(13))
m2 = m.copy(); ImageDraw.floodfill(m2, (0, 0), 128)
a = np.asarray(m2); sil = a != 128
cells = []
step = 3
for y in range(0, h, step):
    row = sil[y]; x = 0
    while x < w:
        if row[x]:
            x0 = x
            while x < w and row[x]: x += 1
            p0 = ((X0 + x0 / K - OX) / S, (Y0 + y / K - OY) / S); p1 = ((X0 + x / K - OX) / S, (Y0 + (y + step) / K - OY) / S)
            cells.append(box(p0[0], p0[1], p1[0], p1[1]))
        x += 1
poly = unary_union(cells).buffer(0.6).simplify(0.3)
json.dump({'d': ''.join(d), 'wkt': poly.wkt}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'three-hermits-hermits.json'), 'w'))
print(len(''.join(d)), poly.bounds, len(main))
