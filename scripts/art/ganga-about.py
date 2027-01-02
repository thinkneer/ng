"""Drawings for Class 9 Hindi, About the book: Ganga (CLAUDE.md §4c).
python3 scripts/art/ganga-about.py <out folder> writes map, streams, diyas and one small drawing per text (t01 … t12) as .svg.
Gold has one meaning: what joins the river (a confluence, a writer's lamp, the gift of a text)."""
import math, os, sys

GOLD = '#E0B400'


def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def curve(pts):
    """Catmull-Rom through the points, as cubic Beziers."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    d = f'M{f(pts[0][0])},{f(pts[0][1])}'
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i - 1], P[i], P[i + 1], P[i + 2]
        d += (f' C{f(b[0] + (c[0] - a[0]) / 6)},{f(b[1] + (c[1] - a[1]) / 6)}'
              f' {f(c[0] - (e[0] - b[0]) / 6)},{f(c[1] - (e[1] - b[1]) / 6)} {f(c[0])},{f(c[1])}')
    return d


def path(d, w=1.6, extra=''):
    return f'<path d="{d}" stroke-width="{w}"{" " + extra if extra else ""}/>'


def text(x, y, s, size=12, anchor='middle', w=None):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{anchor}"{f" font-weight={chr(34)}{w}{chr(34)}" if w else ""}>{s}</text>'


def svg(w, h, label, body, words=''):
    t = f'<g fill="currentColor" stroke="none">{words}</g>' if words else ''
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{body}{t}</svg>')


# ---------- 1. the map ----------
def geo(lon, lat):
    return ((lon - 76.9) * 23.2 + 4, (31.3 - lat) * 25.6 + 6)


def G(*ll):
    return [geo(a, b) for a, b in ll]


GANGA = [(79.08, 30.93), (78.6, 30.15), (78.16, 29.95), (78.13, 28.78), (78.5, 28.1), (79.92, 27.05), (80.33, 26.45), (81.88, 25.43), (82.57, 25.15),
         (83.01, 25.31), (83.98, 25.57), (85.14, 25.61), (86.47, 25.37), (87.65, 25.25), (87.93, 24.81)]
HOOGHLY = [(87.93, 24.81), (88.25, 24.1), (88.37, 23.41), (88.33, 22.57), (88.15, 22.1), (88.05, 21.65)]
PADMA = [(87.93, 24.81), (88.6, 24.35), (89.7, 23.8), (90.6, 23.2), (90.75, 22.45)]
TRIB = [
    [(78.45, 31.01), (77.55, 30.3), (77.25, 28.66), (77.68, 27.5), (79.0, 26.76), (79.9, 26.1), (81.2, 25.4), (81.88, 25.43)],
    [(79.49, 30.74), (78.98, 30.28), (78.6, 30.15)],
    [(81.2, 28.7), (81.5, 27.4), (82.2, 26.8), (83.6, 26.2), (84.7, 25.72)],
    [(83.95, 27.5), (84.4, 26.5), (85.2, 25.65)],
    [(86.95, 26.7), (86.6, 25.9), (87.25, 25.4)],
    [(81.9, 22.7), (82.1, 24.2), (83.5, 24.5), (84.87, 25.68)],
]
COAST = [(86.0, 20.7), (86.9, 21.15), (87.1, 21.5), (87.8, 21.65), (88.05, 21.6), (88.7, 21.6), (89.6, 21.75), (90.4, 21.85), (90.9, 22.4), (91.3, 22.7)]


def the_map():
    b = ''
    for lon, lat, k in [(77.6, 31.0, .8), (80.2, 30.5, 1), (81.3, 29.9, 1.05), (82.6, 29.3, 1.1), (83.9, 28.8, 1.15), (85.2, 28.3, 1.1), (86.6, 28.0, 1.15), (87.9, 27.7, 1)]:
        x, y = geo(lon, lat)
        b += path(f'M{f(x - 11 * k)},{f(y + 9 * k)} L{f(x)},{f(y - 9 * k)} L{f(x + 11 * k)},{f(y + 9 * k)} M{f(x + 1.5)},{f(y - 4 * k)} l{f(4 * k)},{f(10 * k)}', 1.1, 'stroke-opacity="0.65"')
    b += path(curve(G(*COAST)), 1, 'stroke-opacity="0.6"')
    for t in TRIB:
        b += path(curve(G(*t)), 1.5, 'class="u"')
    b += path(curve(G(*PADMA)), 2, 'class="u" stroke-opacity="0.7"')
    b += path(curve(G(*GANGA)), 3.6, 'class="u"') + path(curve(G(*HOOGHLY)), 2.8, 'class="u"')
    x, y = geo(81.88, 25.43)
    b += f'<circle cx="{f(x)}" cy="{f(y)}" r="5" fill="{GOLD}" stroke="none"/>'
    for lon, lat in [(79.08, 30.93), (78.16, 29.95), (85.14, 25.61), (87.93, 24.81), (88.05, 21.65), (83.01, 25.31)]:
        x, y = geo(lon, lat)
        b += f'<circle cx="{f(x)}" cy="{f(y)}" r="3" fill="currentColor" stroke="none"/>'
    w = ''
    for lon, lat, s, a in [(77.35, 26.05, 'यमुना', 'start'), (82.0, 28.2, 'घाघरा', 'start'), (82.6, 23.4, 'सोन', 'start'), (90.0, 24.3, 'पद्मा', 'middle'), (83.1, 25.75, 'काशी', 'middle'), (90.2, 20.75, 'बंगाल की खाड़ी', 'middle'), (84.6, 29.45, 'हिमालय', 'start')]:
        x, y = geo(lon, lat)
        w += text(x, y, s, 12, a)
    return svg(356, 278, 'गंगा का मार्ग: हिमालय से मैदान होकर बंगाल की खाड़ी तक, सहायक नदियों के साथ', b, w)


# ---------- 2. two headstreams, twelve rills ----------
def at(pts, t):
    d = [0]
    for a, b in zip(pts, pts[1:]):
        d.append(d[-1] + math.dist(a, b))
    s = t * d[-1]
    for i in range(len(pts) - 1):
        if s <= d[i + 1]:
            k = (s - d[i]) / (d[i + 1] - d[i])
            a, b = pts[i], pts[i + 1]
            L = math.dist(a, b)
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), ((b[0] - a[0]) / L, (b[1] - a[1]) / L)


def streams():
    left = [(58, 46), (72, 102), (116, 158), (180, 206)]
    right = [(302, 46), (288, 102), (244, 158), (180, 206)]
    b = w = ''
    def rills(pts, nums, ts, side, sgn):
        o = t = ''
        for n, tt, s in zip(nums, ts, side):
            (x, y), (dx, dy) = at(pts, tt)
            nx, ny = (-dy * s, dx * s)
            L = 34 if s * sgn < 0 else 40
            ex, ey = x + nx * L - dx * 16, y + ny * L - dy * 16
            mx, my = x + nx * L * .5 - dx * 16, y + ny * L * .5 - dy * 16
            o += path(f'M{f(ex)},{f(ey)} Q{f(mx)},{f(my)} {f(x)},{f(y)}', 1.7, 'class="u"')
            cx, cy = ex + nx * 11, ey + ny * 11
            o += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="10.5" stroke-width="1.2"/>'
            t += text(cx, cy + 4.2, str(n), 12, w=700)
        return o, t
    for p, nums, ts, side in [(left, range(1, 8), (.02, .17, .30, .45, .58, .73, .86), (-1, 1, -1, 1, -1, 1, -1)),
                              (right, range(8, 13), (.04, .22, .40, .60, .80), (-1, 1, -1, 1, -1))]:
        o, t = rills(p, nums, ts, side, 1 if nums[0] == 1 else -1)
        b += o; w += t
        b += path(curve(p), 4.5, 'class="u"')
    b += path('M180,206 C178,226 186,246 180,266 C174,284 184,300 180,318', 11, 'class="u"')
    b += path('M162,318 C168,300 158,284 164,268 M198,318 C192,300 204,284 197,266', 1.1, 'class="u" stroke-opacity="0.6"')
    b += f'<circle cx="180" cy="206" r="8" fill="{GOLD}" stroke="none"/>'
    w += text(52, 232, 'गद्य खंड', 13, w=700) + text(52, 249, '7 पाठ') + text(308, 232, 'काव्य खंड', 13, w=700) + text(308, 249, '5 पाठ')
    w += text(216, 306, 'गंगा', 15, 'start', 700)
    return svg(366, 326, 'दो धाराएँ मिलकर एक नदी: बाईं धारा गद्य के सात पाठ, दाईं धारा काव्य के पाँच पाठ', b, w)


# ---------- 3. six lamps ----------
def diya(x, y, k=1):
    return (path(f'M{f(x - 17 * k)},{f(y)} C{f(x - 14 * k)},{f(y + 13 * k)} {f(x + 14 * k)},{f(y + 13 * k)} {f(x + 17 * k)},{f(y)} C{f(x + 8 * k)},{f(y + 4 * k)} {f(x - 8 * k)},{f(y + 4 * k)} {f(x - 17 * k)},{f(y)} Z', 1.5)
            + f'<path d="M{f(x)},{f(y + 1)} C{f(x - 8 * k)},{f(y - 7 * k)} {f(x - 1)},{f(y - 13 * k)} {f(x + 1)},{f(y - 21 * k)} C{f(x + 6 * k)},{f(y - 12 * k)} {f(x + 7 * k)},{f(y - 5 * k)} {f(x)},{f(y + 1)} Z" fill="{GOLD}" stroke="none"/>')


def ripple(x0, x1, y, w=1.6, o=1, a=5):
    n = max(1, round((x1 - x0) / 24)); s = (x1 - x0) / n
    return path(f'M{f(x0)},{f(y)} q{f(s / 2)},{-a} {f(s)},0' + f' t{f(s)},0' * (n - 1), w, f'class="u"' + (f' stroke-opacity="{o}"' if o != 1 else ''))


def steps(x, y, flip=1):
    d = ''
    for i in range(4):
        d += f'M{f(x)},{f(y - i * 9)} h{f(flip * (104 - i * 16))} v-9 '
    return path(d, 1.3)


def diyas():
    b = steps(4, 92) + steps(346, 92, -1)
    # two small shikharas above the steps, a boat between the two cities
    for x in (28, 322):
        b += path(f'M{x - 14},56 V38 C{x - 13},26 {x - 5},18 {x},6 C{x + 5},18 {x + 13},26 {x + 14},38 V56 M{x - 14},38 H{x + 14} M{x},6 V-0 M{x - 5},56 V46 a5,5 0 0 1 10,0 V56', 1.3)
    b += path('M146,92 C152,104 198,104 206,90 C190,95 162,95 146,92 Z M176,94 V64 M176,66 C188,70 192,80 190,88 H176', 1.4)
    b += ripple(6, 142, 104, 2) + ripple(212, 344, 104, 2)
    L = [(36, 138), (92, 156), (148, 138)]; R = [(202, 156), (258, 138), (314, 156)]
    for x, y in L + R:
        b += diya(x, y)
        b += path(f'M{x - 26},{y + 15} q13,5 26,0 t26,0', 1.4, 'class="u" stroke-opacity="0.8"')
    b += ripple(6, 344, 228, 1.4, .6)
    w = ''.join(text(x, y + 32, s) for (x, y), s in zip(L + R, ['सुभद्रा', 'निराला', 'माथुर', 'रैदास', 'तुलसी', 'प्रेमचंद']))
    w += text(92, 20, 'प्रयागराज', 13, w=700) + text(262, 20, 'काशी', 13, w=700)
    return svg(350, 236, 'प्रयागराज और काशी के घाटों के बीच नदी पर छह दीये, हर दीया एक रचनाकार', b, w)


# ---------- 4. one drawing per text, over the same water ----------
WATER = ripple(20, 212, 128, 2.4, a=7) + path('M44,141 q12,-6 24,0 t24,0 t24,0 t24,0 t24,0 t24,0', 1.4, 'class="u" stroke-opacity="0.6"')
g = lambda d, w=3: f'<path d="{d}" stroke="{GOLD}" stroke-width="{w}"/>'


def ox(x, y, s=1):
    X = lambda v: f(x + s * v)
    return path(f'M{X(-14)},{y} C{X(-15)},{y + 20} {X(-9)},{y + 36} {X(-8)},{y + 46} C{X(-7)},{y + 56} {X(7)},{y + 56} {X(8)},{y + 46} C{X(9)},{y + 36} {X(15)},{y + 20} {X(14)},{y} C{X(8)},{y - 6} {X(-8)},{y - 6} {X(-14)},{y} Z'
                f' M{X(-12)},{y - 2} C{X(-26)},{y - 10} {X(-28)},{y - 26} {X(-18)},{y - 34} C{X(-20)},{y - 22} {X(-14)},{y - 12} {X(-6)},{y - 5}'
                f' M{X(12)},{y - 2} C{X(26)},{y - 10} {X(28)},{y - 26} {X(18)},{y - 34} C{X(20)},{y - 22} {X(14)},{y - 12} {X(6)},{y - 5}'
                f' M{X(-14)},{y + 5} C{X(-24)},{y + 2} {X(-30)},{y + 8} {X(-32)},{y + 13} C{X(-24)},{y + 17} {X(-18)},{y + 14} {X(-13)},{y + 11}'
                f' M{X(14)},{y + 5} C{X(24)},{y + 2} {X(30)},{y + 8} {X(32)},{y + 13} C{X(24)},{y + 17} {X(18)},{y + 14} {X(13)},{y + 11}'
                f' M{X(-9)},{y + 18} l3,2 M{X(9)},{y + 18} l-3,2 M{X(-4)},{y + 46} l2,2 M{X(4)},{y + 46} l-2,2', 1.6)


TEXTS = {
    't01': ('दो बैल साथ-साथ; गले की रस्सी टूटी हुई', ox(76, 48) + ox(160, 48) + g('M84,106 C92,116 100,112 106,104 M152,106 C144,118 134,114 128,102') + g('M106,104 l5,-5 M106,104 l6,1 M128,102 l-5,-5 M128,102 l-6,2', 1.6)),
    't02': ('खूँटी पर टँगा हैट, नीचे क़लम और खाली पन्ना', g('M76,26 v12 q0,6 8,6', 4) + path('M48,62 C50,54 60,55 63,54 C64,40 70,36 82,38 C94,36 100,42 100,54 C106,55 114,56 116,62 C100,69 62,69 48,62 Z M63,54 C74,59 90,59 100,54')
            + path('M134,40 L190,34 L198,108 L142,114 Z') + path('M150,58 L180,55 M151,68 L172,66', 1.1, 'stroke-opacity="0.55"') + path('M206,46 L172,92 L168,102 L178,97 L212,51 Z M172,92 L178,97')),
    't03': ('तोते का ख़ाली पिंजरा, दरवाज़ा खुला', path('M84,104 V58 C84,24 150,24 150,58 V104 Z M78,104 H156 V110 H78 Z M117,33 V22 a5,5 0 1 1 1,0 M84,62 H150') + path('M97,104 V43 M110,104 V35 M137,104 V43', 1.1) + path('M124,104 V35', 1.1)
            + g('M150,72 L178,62 V100 L150,104 M164,67 V102') + path('M98,88 H136', 2.4) + path('M186,38 c5,-5 9,-4 11,0 c3,-5 8,-5 11,-2 M200,24 c3,-4 6,-3 8,0 c2,-4 6,-4 8,-1', 1.4)),
    't04': ('पुराना माइक और उससे उठती सुर की लहरें', path('M100,34 C100,20 140,20 140,34 V62 C140,76 100,76 100,62 Z M100,42 H140 M100,50 H140 M100,58 H140 M120,73 V108 M100,110 C106,104 134,104 140,110 Z') + path('M108,25 V71 M116,23 V73 M124,23 V73 M132,25 V71', .9)
            + g('M154,34 q8,14 0,28 M166,27 q13,21 0,42 M178,20 q18,28 0,56 M86,34 q-8,14 0,28 M74,27 q-13,21 0,42 M62,20 q-18,28 0,56', 2.4)),
    't05': ('समुद्र में खड़ी चट्टान और डूबता सूरज', f'<path d="M128,112 a32,32 0 0 1 64,0 Z" fill="{GOLD}" stroke="none"/>' + path('M36,112 L46,84 L58,76 L66,54 L80,48 L90,62 L98,66 L106,88 L116,94 L122,112 M66,54 L72,80 L62,98 M90,62 L86,88 L96,106 M46,84 L52,100')
            + path('M78,48 V36 M78,38 l-4,6 M78,38 l4,6 M78,45 l-3,6', 1.8) + '<circle cx="78" cy="31" r="3" fill="currentColor" stroke="none"/>' + path('M24,114 h100 M130,116 h66 M138,122 h48', 1.2, 'class="u"')),
    't06': ('सीधी खड़ी रीढ़ की हड्डी; एक कशेरुका सुनहरी', ''.join((f'<g stroke="{GOLD}" stroke-width="2.8">' if i == 3 else '<g stroke-width="1.5">') + f'<path d="M{f(x - r)},{y - 4} H{f(x + r)} Q{f(x + r - 3)},{y} {f(x + r)},{y + 4} H{f(x - r)} Q{f(x - r + 3)},{y} {f(x - r)},{y - 4} Z M{f(x + r)},{y} l{f(r * .8)},-4 M{f(x - r)},{y} l{f(-r * .8)},-4"/></g>' for i, (x, y, r) in enumerate([(122, 22, 8), (119, 34, 9), (117, 46, 10), (118, 58, 11), (121, 70, 12), (123, 82, 13), (121, 94, 14), (118, 106, 15)]))),
    't07': ('मतपेटी में जाता एक मत', path('M76,62 H164 L172,72 V112 H68 V72 Z M68,72 H172 M102,67 H138') + path('M104,66 V30 H136 V66', 1.6) + g('M112,45 l6,7 l11,-15', 3.4) + path('M80,84 H160 M80,92 H140', 1.1, 'stroke-opacity="0.5"')),
    't08': ('लकड़ी की कठौती में भरा पानी', path('M62,64 C66,104 84,112 120,112 C156,112 174,104 178,64') + '<ellipse cx="120" cy="64" rx="58" ry="13"/>' + path('M68,84 C90,94 150,94 172,84 M76,98 C96,106 144,106 164,98', 1.1)
            + f'<g stroke="{GOLD}"><ellipse cx="120" cy="65" rx="40" ry="7.5" stroke-width="2.2"/><ellipse cx="120" cy="65" rx="20" ry="3.6" stroke-width="2"/></g>' + f'<path d="M120,26 C112,38 112,46 120,48 C128,46 128,38 120,26 Z" fill="{GOLD}" stroke="none"/>'),
    't09': ('बीच से टूटा शिव-धनुष', path('M40,104 C32,74 52,44 104,40 l-5,6 l8,2 l-8,4 C62,54 46,76 46,104 Z M200,104 C208,74 188,44 136,40 l6,5 l-9,3 l9,4 C178,54 194,76 194,104 Z') + path('M50,70 l-8,-5 M56,61 l-7,-6 M190,70 l8,-5 M184,61 l7,-6', 1.1)
            + g('M43,104 C60,112 70,92 84,100 C92,105 98,98 104,104 M197,104 C180,112 170,92 156,100 C148,105 142,98 136,104', 2.2) + path('M120,30 V20 M110,32 l-5,-8 M130,32 l5,-8', 1.4)),
    't10': ('हिमालय का मुकुट और गले का गंगा-हार', path('M52,70 L80,36 L94,52 L120,16 L146,52 L160,36 L188,70') + path('M109,31 l6,6 l5,-5 l5,5 l6,-6 M73,45 l5,4 l8,-5 M154,44 l6,4 l7,-4', 1.1) + g('M62,76 C70,112 104,118 120,118 C136,118 170,112 178,76', 4)
            + ''.join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="currentColor" stroke="none"/>' for x, y in [(72, 82), (82, 95), (97, 103), (143, 103), (158, 95), (168, 82)]) + path('M120,104 c-8,-6 -8,-14 0,-20 c8,6 8,14 0,20 M120,104 c-12,0 -17,-5 -17,-12 c8,0 14,4 17,12 c3,-8 9,-12 17,-12 c0,7 -5,12 -17,12', 1.4)),
    't11': ('तिरछी उठी तलवार, मूठ सुनहरी', path('M78,92 C112,82 158,54 186,16 C170,62 124,92 84,100') + path('M92,92 C126,80 156,56 172,36', 1) + path('M80,96 L58,113', 6) + g('M70,80 C78,84 90,98 91,108 M90,106 C86,118 68,122 55,116', 3.6) + f'<circle cx="55" cy="115" r="4.4" fill="{GOLD}" stroke="none"/>'),
    't12': ('जेल की खिड़की, सलाख़ें, बारिश और दूर का घर', path('M66,20 H174 V110 H66 Z M74,28 H166 V102 H74 Z') + path('M92,28 V102 M110,28 V102 M130,28 V102 M148,28 V102', 2.6) + f'<path d="M113,86 V74 L120,67 L127,74 V86 Z" fill="{GOLD}" stroke="none"/>'
            + path('M82,36 l-4,12 M86,62 l-4,12 M104,40 l-4,12 M102,70 l-4,12 M122,36 l-4,12 M142,42 l-4,12 M140,68 l-4,12 M160,36 l-4,12 M161,64 l-4,12', 1.2, 'class="u"')),
}


def all_svgs():
    out = {'map': the_map(), 'streams': streams(), 'diyas': diyas()}
    for k, (label, body) in TEXTS.items():
        out[k] = svg(232, 150, label, body + WATER)
    return out


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, s in all_svgs().items():
        open(os.path.join(sys.argv[1], k + '.svg'), 'w', encoding='utf-8').write(s)
    for lon, lat, n in [(79.08, 30.93, 'गोमुख'), (78.16, 29.95, 'हरिद्वार'), (81.88, 25.43, 'प्रयाग'), (85.14, 25.61, 'पटना'), (87.93, 24.81, 'फ़रक्का'), (88.05, 21.65, 'सागर')]:
        print(n, [round(v) for v in geo(lon, lat)])
