# Trace the Caterpillar-on-the-mushroom silhouette from Niyaz's AI-assisted sketch (19 Dec 2026) into the
# 360x480 space of Alice's Chapter V opener. Usage: python3 scripts/art/trace-caterpillar.py SKETCH.jpg
# Writes scripts/art/alice-caterpillar.json (one path). Needs: pip install potracer pillow numpy.
# The sketch itself is kept in the project files (chapter-openers/), not in the repo.
import sys, json, os, numpy as np, potrace
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('L')
S = 360 / im.size[0]
a = np.asarray(im.filter(ImageFilter.MedianFilter(3))).astype(int)
ink = a < 100
ink[:400, :] = False          # only the silhouette, not the title and smoke rings
ink[:, 420:] = False
ink[850:, 240:] = False     # the sketch's own caption
bm = potrace.Bitmap(~ink)  # potracer fills the False pixels
path = bm.trace(turdsize=40, opttolerance=0.4)
f = lambda v: f'{v * S:.1f}'.rstrip('0').rstrip('.')
d = []
for c in path:
    d.append(f'M{f(c.start_point.x)} {f(c.start_point.y)}')
    for s in c.segments:
        if s.is_corner: d.append(f'L{f(s.c.x)} {f(s.c.y)}L{f(s.end_point.x)} {f(s.end_point.y)}')
        else: d.append(f'C{f(s.c1.x)} {f(s.c1.y)} {f(s.c2.x)} {f(s.c2.y)} {f(s.end_point.x)} {f(s.end_point.y)}')
    d.append('Z')
out = os.path.join(os.path.dirname(__file__), 'alice-caterpillar.json')
json.dump({'from': 'AI-assisted sketch by the admin, 19 Dec 2026 (project files chapter-openers/)', 'd': ''.join(d)}, open(out, 'w'))
print(len(path), 'curves', len(''.join(d)), 'chars')
