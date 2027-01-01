"""Drawings for Class 11 English Core, hornbill-05 Silk Road (CLAUDE.md §4c).
python3 scripts/art/silk-road.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what carries the traveller on (a gift, a handful of soil, tea, medicine, a friend, the road round the mountain)."""
import importlib, math, os, random, sys
from shapely.geometry import LineString, Polygon, box
from ink import brush, catmull, f, rel
A = importlib.import_module('the-adventure')
GOLD, LINE, svg, text, tint, ln, gline, dot, ring, DASH = A.GOLD, A.LINE, A.svg, A.text, A.tint, A.ln, A.gline, A.dot, A.ring, A.DASH
alt = lambda m: 196 - (m - 4500) * .145


def smooth(pts, n=6): return catmull(pts, n)


def closed(pts, n=6, base=None):
    c = smooth(pts, n)
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in c) + (f'V{base}H{f(c[0][0])}z' if base else '')


def gmark(x, y, r=6): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{GOLD}" stroke="currentColor" stroke-width="1.2"/>'


PTS = [(0, 4700), (22, 4700), (60, 4790), (100, 5210), (124, 5400), (146, 5515), (172, 5200), (204, 4680), (246, 4600), (274, 4610), (312, 4760), (340, 4800)]


def profile():
    s = ''
    for m in (4500, 5000, 5500):
        s += ln(f'M30 {f(alt(m))}H336', .7, ' stroke-dasharray="2 5" stroke-opacity=".6"') + text(2, alt(m) + 4, f'{m//1000},{m%1000:03d}', 10.5, 'start')
    p = [(x + 0, alt(m)) for x, m in PTS]; p[0] = (34, alt(4700)); p[1] = (44, alt(4705)); p[2] = (70, alt(4800))
    c = smooth(p, 8); d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in c)
    s += tint(d + 'V206H34z', .2) + ln(d, 2)
    s += f'<path d="M132 {f(alt(5440))}L146 {f(alt(5515))}L156 {f(alt(5420))}q-6 7 -12 2q-6 6 -12 3z" fill="#fff" stroke="currentColor" stroke-width="1"/>'
    for x, m in ((44, 4705), (100, 5210), (258, 4600), (312, 4760)): s += gmark(x, alt(m))
    s += text(146, 32, 'the pass · 5,515 m', 12.5) + text(88, alt(5210) - 17, 'snow · 5,210', 11.5, 'end')
    s += text(312, alt(4760) - 24, '4,760', 11.5)
    for x, t in ((48, 'Ravu'), (204, 'salt lake'), (262, 'Hor'), (314, 'Darchen')): s += text(x, 222, t, 12)
    return svg(340, 230, 'The road as a line of heights: from Ravu up past snow at 5,210 metres to a pass at 5,515 metres, down to a salt lake and Hor, and up a little to Darchen at 4,760 metres. Gold dots mark places where somebody helps', s)


def car(x, y, k=1.0, flip=1):
    q = lambda pts: [(x + flip * a * k, y + b * k) for a, b in pts]
    b = q([(-34, -6), (-34, -20), (-28, -22), (-24, -38), (12, -38), (20, -23), (34, -20), (36, -6)])
    d = 'M' + 'L'.join(f'{f(a)} {f(c)}' for a, c in b) + 'z'
    s = f'<path d="{d}" fill="#fbf8ef"/>' + tint(d, .28) + ln(d, 1.7)
    for w in ([(-20, -34), (-23, -23), (-6, -23), (-6, -34)], [(-1, -34), (-1, -23), (13, -23), (8, -34)]):
        s += f'<path d="M' + 'L'.join(f'{f(a)} {f(c)}' for a, c in q(w)) + 'z" fill="#fff" stroke="currentColor" stroke-width="1"/>'
    for a in (-20, 21): s += f'<circle cx="{f(x+flip*a*k)}" cy="{f(y-4*k)}" r="{f(8*k)}"/><circle cx="{f(x+flip*a*k)}" cy="{f(y-4*k)}" r="{f(3*k)}" fill="#fff"/>'
    return s


def snow():
    r = random.Random(5)
    s = tint('M0 150H340V196H0z', .22) + ln('M0 150H92M268 150H340', 2)
    d = 'M88 150C100 132 130 126 180 126C232 126 258 134 272 150C240 158 120 158 88 150z'
    s += f'<path d="{d}" fill="#fff"/>' + ln(d, 1)
    s += ln('M88 150C100 132 130 126 180 126C232 126 258 134 272 150', 3)
    for i in range(46):
        t = r.uniform(.06, .94); x = 88 + 184 * t; y = 150 - 24 * (1 - abs(2 * t - 1) ** 3.2) - r.uniform(1, 5)
        s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r.uniform(1.6,2.8))}" fill="{GOLD}" stroke="currentColor" stroke-width=".5"/>'
    s += car(44, 150)
    s += ln('M90 92H270M90 85v14M270 85v14', 1.2) + text(180, 82, 'about 15 metres', 12.5)
    s += text(180, 145, 'snow', 12, 'middle', ' fill="#26304a"') + text(180, 180, 'dirt track', 12)
    s += ln('M238 122L252 62', .9) + text(262, 54, 'soil', 12.5) + ln('M120 127L112 46', .9) + text(112, 38, 'icy crust', 12.5)
    return svg(340, 196, 'A car in front of a patch of snow fifteen metres long. The snow has a hard icy crust, and gold grains of soil have been thrown over it', s)


def cap():
    s = ''; r = random.Random(8)
    for x, L, t, op in ((18, 30, 'low on the road', 0), (186, 15, 'at 5,515 m', 1)):
        d = f'M{x} 84h136v76h-136z'
        s += tint(d, .08) + tint(f'M{x} 124h136v36h-136z', .4) + ln(d, 2) + ln(f'M{x} 124h136', 1)
        s += text(x + 68, 146, 'petrol', 12)
        for i in range(13): s += dot(x + 12 + r.random() * 112, 94 + r.random() * 23, 1.9)
        s += ln(f'M{x+56} 84v-10h24v10', 2)
        if op:
            s += f'<path d="M{x+50} 58l34 -9l3 9l-34 9z"/>' + ln(f'M{x+50} 70q-14 -4 -18 -16M{x+47} 77q-18 -2 -28 -14M{x+88} 72q12 -6 14 -18M{x+90} 79q18 -4 24 -18', 1.5)
            s += text(x + 22, 40, 'hiss', 13)
        else: s += f'<path d="M{x+50} 64h36v10h-36z"/>'
        for g in (20, 114) if op else (20, 40, 97, 117):
            s += ln(f'M{x+g} {80-L}V80m-4 -6l4 6l4 -6', 1.8) if not op else ''
        s += text(x + 68, 182, t, 13)
    s += text(86, 26, 'the air presses hard', 12) + text(254, 20, 'the air presses less', 12)
    return svg(340, 192, 'One petrol tank twice. Low on the road the heavy air presses on the closed cap. At 5,515 metres the air presses less, and vapour rushes out of the opened cap with a hiss', s)


def arrow(x, y, a, k=7, col=GOLD):
    p = [(x + k * math.cos(a), y + k * math.sin(a)), (x + k * math.cos(a + 2.45), y + k * math.sin(a + 2.45)), (x + k * math.cos(a - 2.45), y + k * math.sin(a - 2.45))]
    return '<path d="M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in p) + f'z" fill="{col}" stroke="currentColor" stroke-width=".8"/>'


def peak(x, y, k=1.0):
    q = lambda p: 'M' + 'L'.join(f'{f(x+a*k)} {f(y+b*k)}' for a, b in p) + 'z'
    s = tint(q([(-46, 26), (-18, -18), (-8, -30), (6, -32), (20, -12), (46, 26)]), .32)
    s += f'<path d="{q([(-25,-7),(-18,-18),(-8,-30),(6,-32),(20,-12),(25,-5),(14,-2),(8,4),(0,-4),(-8,5),(-16,-3)])}" fill="#fff" stroke="currentColor" stroke-width="1"/>'
    s += ln(f'M{f(x-46*k)} {f(y+26*k)}L{f(x-18*k)} {f(y-18*k)}L{f(x-8*k)} {f(y-30*k)}L{f(x+6*k)} {f(y-32*k)}L{f(x+20*k)} {f(y-12*k)}L{f(x+46*k)} {f(y+26*k)}', 1.8)
    for a in (-30, -18, -6, 6, 18): s += ln(f'M{f(x+a*k)} {f(y+12*k)}l{f(-5*k)} {f(13*k)}', .8)
    return s


def kora():
    R = [(150, 176), (104, 168), (70, 138), (66, 92), (96, 56), (148, 42), (200, 52), (232, 84), (232, 130), (204, 166), (150, 176)]
    c = smooth(R, 8); s = ''
    lake = 'M200 264C196 240 214 228 246 228C280 228 300 236 292 264C284 290 214 290 200 264z'
    s += ln('M336 250C318 242 308 236 298 232C270 206 214 190 150 178', 2, DASH)
    s += tint(lake, .35) + ln(lake, 1.5)
    s += f'<path d="M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in c) + f'" fill="none" stroke="currentColor" stroke-width="7.5"/>' + gline('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in c), 5)
    for i in (14, 36, 62): a = math.atan2(c[i + 1][1] - c[i - 1][1], c[i + 1][0] - c[i - 1][0]); s += arrow(c[i][0], c[i][1], a, 9)
    s += peak(150, 112, .95) + text(150, 154, 'Kailash', 12.5)
    for x, y in ((150, 176), (232, 88), (298, 232)): s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="#fff" stroke="currentColor" stroke-width="2"/>'
    s += text(108, 198, 'Darchen', 12.5) + text(246, 76, 'the high pass', 12, 'start') + text(306, 218, 'Hor', 12.5, 'start')
    s += text(246, 254, 'Lake', 11.5) + text(246, 268, 'Manasarovar', 11.5)
    s += ln('M22 46V16m-5 7l5 -8l5 8', 1.6) + text(22, 62, 'N', 12)
    return svg(340, 292, 'A sketch map. Mount Kailash in the middle with a gold path round it, walked clockwise from Darchen in the south, up the west side, over a high pass in the east and back. Hor and Lake Manasarovar lie to the south-east', s)


def window():
    r = random.Random(12); s = ''; fy, h = 20, 150; xs = (22, 126, 230); w = 88
    s += tint('M0 0H340V218H0z', .12)
    far = [(22, 112), (40, 102), (58, 108), (76, 96), (98, 104), (126, 92), (142, 84), (154, 62), (164, 46), (175, 45), (186, 64), (198, 84), (214, 92), (240, 102), (262, 94), (288, 106), (318, 98)]
    land = Polygon(far + [(318, 118), (22, 118)]); ridge = LineString(far)
    for i, x in enumerate(xs):
        pane = box(x, fy, x + w, fy + h); cut = land.intersection(pane); rg = ridge.intersection(pane)
        path = lambda c: 'M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in c)
        s += f'<path d="M{x} {fy}h{w}v{h}h-{w}z" fill="#fff"/>' + tint(path(list(cut.exterior.coords)[:-1]) + 'z', .3) + ln(path(rg.coords), 1.3)
        if i == 1: s += '<path d="M150 70L164 46L175 45L189 69l-7 3l-6 -6l-7 7l-7 -6l-6 5z" fill="#fff" stroke="currentColor" stroke-width="1"/>'
        s += f'<path d="M{x} 118h{w}v30h-{w}z" fill="{GOLD}" fill-opacity=".9"/>' + ln(f'M{x} 118h{w}M{x} 148h{w}', 1)
        s += ''.join(ln(f'M{a} {y}h{b}', .8) for a, y, b in ((30, 126, 40), (62, 138, 30), (140, 126, 34), (156, 134, 40), (146, 142, 26), (240, 128, 44), (262, 140, 40)) if x < a and a + b < x + w)
        cx, cy, R = ((62, 72, 20), (170, 92, 46), (284, 128, 24))[i]; n = 13; pts = []
        for a in range(n * 2):
            q = R * (1.0 if a % 2 == 0 else r.uniform(.72, .84)); t = a * math.pi / n + r.uniform(-.06, .06)
            pts.append((cx + q * math.cos(t) * .84, cy + q * math.sin(t) * 1.25))
        hd = 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in pts) + 'z'
        s += f'<path d="M{x} {fy}h{w}v{h}h-{w}z{hd}" fill="#8d8f86" fill-opacity=".8" fill-rule="evenodd"/><path d="{hd}" fill="none" stroke="#26304a" stroke-width="1.3"/>'
        s += ''.join(f'<path d="M{f(pts[a][0])} {f(pts[a][1])}l{f((pts[a][0]-cx)*.4)} {f((pts[a][1]-cy)*.4)}" fill="none" stroke="#26304a" stroke-width=".8"/>' for a in (2, 8, 14, 21))
        s += f'<path d="M{x} {fy}h{w}v{h}h-{w}z" fill="none" stroke="#26304a" stroke-width="7"/>'
    s += ln('M6 204H334', 3)
    s += '<path d="M62 203l-3 -24h22l-3 24z" fill="#fff" stroke="#26304a" stroke-width="1.4"/><path d="M62.600 201l-1.800 -14h18.400l-1.800 14z" fill="#26304a" fill-opacity=".45"/>'
    return svg(340, 216, 'Three cafe windows, all broken, their glass grey with dirt. Through the large hole in the middle one a white mountain and a gold lake show clear. A glass of tea stands on the sill', s)


def packets():
    s = ''
    for i in range(5):
        x = 92 + i * 50
        if i == 0: s += f'<rect x="{x-21}" y="26" width="42" height="150" rx="6" fill="{GOLD}" fill-opacity=".55"/>'
        s += text(x, 20, f'day {i+1}', 12)
        for j in range(3):
            y = 54 + j * 50; d = f'M{x-14} {y+13}q-2 -14 9 -20l-7 -9q7 3 12 2q5 1 12 -2l-7 9q11 6 9 20q-14 6 -28 0z'
            s += f'<path d="{d}" fill="#fff"/>' + tint(d, .16) + ln(d, 1.5) + ln(f'M{x-5} {y-7}h10', 2)
            if j == 0: s += ''.join(f'<circle cx="{x+a}" cy="{y+b}" r="1.3" fill="#26304a"/>' for a, b in ((-7, 9), (-3, 6), (1, 9), (5, 7), (-4, 11), (3, 11), (8, 10), (0, 4)))
            else: s += ''.join(f'<circle cx="{x+a}" cy="{y+b}" r="3.1" fill="#26304a"/>' for a, b in ((-6, 8), (2, 5), (6, 10)))
    for j, t in enumerate(('breakfast', 'lunch', 'bedtime')): s += text(64, 60 + j * 50, t, 12, 'end')
    s += text(194, 196, '5 days × 3 = 15 screws of paper', 12.5)
    return svg(340, 204, 'Fifteen small twists of paper in three rows and five columns. The breakfast row holds powder, the other rows hold round pellets. The first day is marked in gold', s)


def table():
    s = ''
    s += tint('M70 40h200v128h-200z', .22) + ln('M70 40h200v128h-200z', 2.2) + ''.join(ln(f'M76 {y}H264', .6, ' stroke-opacity=".45"') for y in (60, 82, 104, 126, 148))
    for x, y in ((38, 104), (302, 104)):
        d = f'M{x-17} {y-22}h34v44h-34z'; s += tint(d, .3) + ln(d, 1.6) + ln(f'M{x+(-17 if x<170 else 17)} {y-26}v52', 4)
    for x, y, g in ((100, 66, False), (240, 66, True)):
        s += f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="#26304a" stroke-width="2"/><circle cx="{x}" cy="{y}" r="11" fill="{GOLD if g else "#26304a"}" fill-opacity="{1 if g else .4}"/>'
    s += '<g transform="rotate(-7 176 110)"><path d="M142 90h34v44h-34zM176 90h34v44h-34z" fill="#fff" stroke="#26304a" stroke-width="1.5"/>' + ''.join(f'<path d="M147 {y}h24M181 {y}h24" stroke="#26304a" stroke-width="1"/>' for y in range(97, 131, 6)) + '</g>'
    s += '<g transform="rotate(9 108 134)"><path d="M90 114h34v42h-34z" fill="#fff" stroke="#26304a" stroke-width="1.5"/><path d="M95 122h20M95 129h14" stroke="#26304a" stroke-width="1"/></g>' + ln('M122 158l14 -26', 2.4)
    s += text(38, 148, 'writer', 12.5) + text(302, 148, 'Norbu', 12.5)
    s += ln('M100 50V26', .9) + text(100, 20, 'his tea', 12) + ln('M240 50V26', .9) + text(240, 20, "Norbu's tea", 12)
    s += ln('M184 138V184', .9) + text(190, 196, 'the novel', 12) + ln('M104 156V184', .9) + text(96, 196, 'the notebook', 12)
    return svg(340, 206, 'A cafe table seen from above with a chair at each end. On it lie an open novel, a notebook and two glasses of tea. The second glass, Norbu\'s, is gold', s)


def dog():
    tent = 'M34 46L66 22L98 46L90 54H42z'
    s = '<g data-step="1">' + ln('M0 150C70 142 120 146 168 140', 1.2, ' stroke-opacity=".5"') + ln('M0 168C70 160 120 164 168 158', 1.2, ' stroke-opacity=".5"')
    s += tint(tent, .55) + ln(tent, 1.8) + ln('M66 22V54', 1.2) + text(66, 72, "nomads' tent", 12) + dot(118, 56, 6) + text(128, 50, 'dog', 12.5, 'start')
    s += car(36, 160, .62) + '</g>'
    s += '<g data-step="2">' + ln('M122 64L164 128m-9 -5l10 8l1 -12', 2.4) + text(152, 88, 'straight at us', 12, 'start') + dot(168, 136, 6) + '</g>'
    s += '<g data-step="3">' + ln('M76 156C120 156 140 184 176 182C214 180 230 160 334 152', 1.8, DASH) + ln('M178 144C214 148 232 144 290 136', 2.2, ' stroke-dasharray="9 5"') + dot(296, 135, 6)
    s += ln('M182 118H294M182 112v12M294 112v12', 1.1) + text(238, 110, 'about 100 m', 12.5) + text(112, 200, 'brake and swerve', 12) + '</g>'
    return svg(340, 208, 'Plan seen from above. A dog beside a tent runs straight into the path of a car, the car swerves, and the dog chases it for about a hundred metres and stops', s)


def tethys():
    s = ''
    def block(d, o): return tint(d, o) + ln(d, 1.5)
    # 1 wide sea
    s += '<g data-step="1">' + block('M4 34H92L112 62H4z', .45) + block('M336 34H236L216 62H336z', .25) + tint('M94 38H234L216 62H112z', .12) + ln('M94 38q8 -4 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t12 0', 1.3)
    s += text(46, 54, 'India', 12.5) + text(284, 54, 'Asia', 12.5) + text(164, 56, 'Tethys Ocean', 12) + ln('M30 24h34m-7 -5l7 5l-7 5', 1.8) + '</g>'
    s += '<g data-step="2">' + block('M40 112H150L164 140H40z', .45) + block('M336 112H198L180 140H336z', .25) + tint('M152 116H196L180 140H164z', .12) + ln('M152 116q5 -3 11 0t11 0t11 0t11 0', 1.3)
    s += text(94, 132, 'India', 12.5) + text(272, 132, 'Asia', 12.5) + ln('M66 102h34m-7 -5l7 5l-7 5', 1.8) + ln('M174 112V98', .9) + text(174, 94, 'the sea closes', 12) + '</g>'
    m = 'M40 212H118L136 196L146 206L160 176L170 190L182 168L196 194L210 198H336V236H40z'
    s += '<g data-step="3">' + block(m, .35) + '<path d="M153 190L160 176L167 186l-5 3zM174 181L182 168L189 181l-7 3z" fill="#fff" stroke="currentColor" stroke-width="1"/>'
    s += f'<path d="M252 198q20 9 44 0z" fill="#fff" stroke="currentColor" stroke-width="1.5"/>' + ln('M262 196v-4m8 4v-6m8 6v-4m8 4v-3', 1.4)
    s += text(274, 180, 'salt lake', 12) + text(104, 182, 'Himalayas', 12) + text(286, 222, 'Tibet', 12.5) + text(84, 229, 'India', 12.5) + '</g>'
    return svg(340, 242, 'Three stages. India and Asia with a wide ocean between them; India moves north and the sea closes; the land crumples into the Himalayas and a high plateau with salt lakes on it', s)


# ---------- cards ----------
def c_places():
    s = ''
    for i, (a, t) in enumerate((('R', 'avu'), ('P', 'ass'), ('S', 'alt lake'), ('H', 'or'), ('D', 'archen'))):
        y = 26 + i * 28; g = i == 4
        s += (f'<circle cx="40" cy="{y-5}" r="12" fill="{GOLD}"/>' if g else '') + ring(40, y - 5, 12) + text(40, y, a, 15, 'middle', ' font-weight="700"' + (' fill="#26304a"' if g else ''))
        if i < 4: s += ln(f'M40 {y+8}v6', 1.5)
        s += text(64, y, a + t, 14, 'start')
    s += text(232, 26, 'a coat', 11.5, 'end') + text(232, 54, '5,515 m', 11.5, 'end') + text(232, 82, 'noodles', 11.5, 'end') + text(232, 110, 'tea', 11.5, 'end') + text(232, 138, 'Norbu', 11.5, 'end')
    return svg(240, 152, 'Five stops in order: Ravu, the pass, the salt lake, Hor and Darchen', s)


def c_people():
    s = ''
    for i, (a, b) in enumerate((('Lhamo', 'gives'), ('Daniel', 'interprets'), ('Tsetan', 'drives'), ('Norbu', 'joins'))):
        y = 30 + i * 32
        s += gmark(22, y - 5, 7) + text(42, y, a, 15, 'start', ' font-weight="700"') + ln(f'M104 {y-5}h26m-6 -4l6 4l-6 4', 1.5) + text(140, y, b, 15, 'start')
    return svg(240, 146, 'Lhamo gives, Daniel interprets, Tsetan drives, Norbu joins', s)


def c_words():
    s = ''
    c = [(40 + 24 * math.sin(t), 42 - 24 * math.cos(t)) for t in [i * .2 for i in range(3, 30)]]
    s += gline('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in c), 4) + arrow(*c[-1], math.atan2(c[-1][1] - c[-2][1], c[-1][0] - c[-2][0]), 8) + tint('M28 52L40 30L52 52z', .6)
    s += tint('M90 58L120 24L150 58z', .55) + ln('M90 58L120 24L150 58zM120 24V58', 1.7)
    s += ln('M182 60C178 42 190 34 198 40C198 26 216 26 216 38C228 32 234 46 226 52C236 56 230 62 222 60z', 1.7) + ln('M186 66h40M194 72h26', 1.3)
    for x, a, b in ((40, 'kora', 'the circuit'), (120, 'drokba', 'the nomad'), (206, 'kyang', 'the wild ass')): s += text(x, 98, a, 15, 'middle', ' font-weight="700"') + text(x, 116, b, 11.5)
    s += text(120, 138, 'three Tibetan words', 12)
    return svg(240, 146, 'Three words: kora with a ring round a peak, drokba with a tent, kyang with a cloud of dust', s)


def c_two():
    s = ln('M120 8V150', 1) + text(60, 22, 'expected', 13, 'middle', ' font-weight="700"') + text(180, 22, 'found', 13, 'middle', ' font-weight="700"') + ln('M8 30H232', 1.2)
    for i, (a, b) in enumerate((('holy lake', 'rubbish at Hor'), ('pilgrims', 'an empty town'), ('a white coat', 'a woolly hat'), ('devout friends', 'Norbu'))):
        y = 52 + i * 27; g = i == 3
        if g: s += f'<rect x="128" y="{y-16}" width="104" height="23" rx="5" fill="{GOLD}"/>'
        s += text(60, y, a, 12.5) + text(180, y, b, 12.5, 'middle', ' fill="#26304a" font-weight="700"' if g else '')
    return svg(240, 152, 'Two columns, expected and found: holy lake and rubbish at Hor; pilgrims and an empty town; a white coat and a woolly hat; devout friends and Norbu', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, fn in dict(profile=profile, snow=snow, cap=cap, kora=kora, window=window, packets=packets, table=table, dog=dog, tethys=tethys, c_places=c_places, c_people=c_people, c_words=c_words, c_two=c_two).items():
        d = fn(); open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
