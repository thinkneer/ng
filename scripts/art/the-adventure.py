"""Drawings for Class 11 English Core, hornbill-04 The Adventure (CLAUDE.md §4c).
python3 scripts/art/the-adventure.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the point where the story turns (the seed, the page, the marble, the jump, the chair)."""
import importlib, math, os, random, sys
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg = H.GOLD, H.LINE, H.svg


def text(x, y, s, size=12, a='middle', o=''): return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{o}>{s}</text>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def gline(d, w=2.4, extra=''): return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def dot(x, y, r, g=False): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}"' + (f' fill="{GOLD}"' if g else '') + '/>'
def ring(x, y, r, w=1.3): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {LINE} stroke-width="{w}"/>'
DASH = ' stroke-dasharray="4 4"'


def track(pts, gap=3.4, step=9):
    """a railway track seen from above: two rails and sleepers"""
    c = catmull(pts, 24); a, b, sl = [], [], ''; run = 0
    for i, (x, y) in enumerate(c):
        x0, y0 = c[max(0, i - 1)]; x1, y1 = c[min(len(c) - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        a.append((x + nx * gap, y + ny * gap)); b.append((x - nx * gap, y - ny * gap))
        if i: run += math.hypot(x - c[i - 1][0], y - c[i - 1][1])
        if run >= step:
            run = 0; sl += f'M{f(x+nx*6.4)} {f(y+ny*6.4)}L{f(x-nx*6.4)} {f(y-ny*6.4)}'
    thin = lambda p: [q for i, q in enumerate(p) if i % 4 == 0 or i == len(p) - 1]
    return ln(sl, 1.3, ' stroke-opacity=".5"') + ln(rel(thin(a), False), 1.5) + ln(rel(thin(b), False), 1.5)


def fork():
    s = track([(4, 120), (40, 120), (76, 120), (104, 120)])
    s += track([(104, 120), (132, 112), (160, 82), (192, 62), (236, 58), (286, 58), (336, 58)])
    s += track([(104, 120), (132, 128), (160, 158), (192, 178), (236, 182), (286, 182), (336, 182)])
    s += dot(104, 120, 10, True) + ring(104, 120, 10)
    s += text(46, 104, 'one shared past') + text(100, 150, '1761', 14)
    s += text(232, 26, 'the India he visits', 13) + text(232, 222, 'the India he knows', 13)
    s += ln('M292 172C280 140 280 100 290 72M285 79l5 -8l7 6', 1.5, ' stroke-dasharray="5 4"') + ln('M316 70C326 100 326 140 318 170M312 163l6 8l7 -6', 1.5, ' stroke-dasharray="5 4"')
    s += text(304, 125, '2 days', 12)
    return svg(340, 236, 'One railway track splits in two at a gold point marked 1761. The upper track is the India he visits, the lower track is the India he knows. Dashed arrows go up and come back after two days', s)


def topview(x, y, hit):
    """a turbaned head seen from above, face up; the shot flies upwards past the right ear"""
    s = tint(f'M{x-52} {y+46}q8 -26 52 -26q44 0 52 26q-52 16 -104 0z', .16) + ln(f'M{x-52} {y+46}q8 -26 52 -26q44 0 52 26', 1.4)
    for g in (-1, 1): s += f'<ellipse cx="{x+g*31}" cy="{y+2}" rx="5" ry="9" class="uf" fill="currentColor" fill-opacity=".3"/><ellipse cx="{x+g*31}" cy="{y+2}" rx="5" ry="9" {LINE} stroke-width="1.3"/>'
    s += ln(f'M{x-5} {y-30}q5 -10 10 0', 1.5)
    s += f'<ellipse cx="{x}" cy="{y}" rx="29" ry="31" fill="#fbf8ef"/><ellipse cx="{x}" cy="{y}" rx="29" ry="31" class="uf" fill="currentColor" fill-opacity=".22"/>'
    p = [(x + (29 - t * 1.05) * math.cos(t * .62), y + (31 - t * 1.12) * math.sin(t * .62)) for t in range(0, 27)]
    s += f'<g color="#26304a">' + brush(p, w=2, wob=.3, start=.05, end=.3) + ln(f'M{x-29} {y}a29 31 0 1 0 58 0a29 31 0 1 0 -58 0', 1.6) + '</g>'
    return s


def seed():
    s = ''
    for x, hit, t in ((82, False, 'one seed away: he lives'), (256, True, 'no seed: he falls')):
        y = 84; s += topview(x, y, hit)
        px = x + 54 if not hit else x + 20
        if hit:
            s += ln(f'M{px} 158V92', 1.6, DASH) + dot(px, 88, 6.5)
        else:
            s += ln(f'M{px} 158V26', 1.6, DASH) + ln(f'M{px-5} 30l5 -8l5 8', 1.6) + dot(px, 66, 6.5)
            s += f'<ellipse cx="{x+42}" cy="{y+2}" rx="4.2" ry="6.6" fill="{GOLD}" stroke="currentColor" stroke-width="1"/>'
            s += ln(f'M{x+42} {y-6}V{y-56}', .8) + text(x + 38, y - 62, 'til', 13)
        s += text(x + 2, 180, t, 12.5)
    return svg(340, 190, 'Two heads in turbans seen from above. On the left a shot flies past the ear with a gold sesame seed fitting in the gap. On the right the shot ends in the head', s)


def volumes():
    s = '<g data-step="1">' + ln('M6 156H334', 2.6)
    for i, t in enumerate(('to Ashoka', 'to Samudragupta', 'to Ghori', 'to Aurangzeb')):
        x = 10 + i * 48; d = f'M{x} 20h42v135h-42z'
        s += tint(d, .14 + .07 * i) + ln(d, 1.6) + ln(f'M{x} 34h42M{x} 142h42', 1) + text(x + 21, 31, str(i + 1), 11)
        s += f'<text transform="translate({x+25} 88) rotate(-90)" font-size="12" text-anchor="middle">{t}</text>'
        s += ln(f'M{x+14} 172l5 6l10 -13', 2)
    s += text(106, 198, 'history as he knows it', 12) + '</g>'
    s += '<g data-step="2">' + tint('M210 60h122v95h-122z', .1) + ln('M210 60h122v95h-122z', 1.8) + text(271, 50, 'volume 5', 12)
    s += ln(''.join(f'M{x} 66v83' for x in range(216, 330, 6) if not 264 < x < 278), .7, ' stroke-opacity=".5"')
    s += ln('M214 174h42m-7 -5l7 5l-7 5M328 174h-42m7 -5l-7 5l7 5', 1.8) + text(271, 198, 'read from both ends', 12) + '</g>'
    s += '<g data-step="3">' + gline('M271 62v91', 8) + gline('M271 160v16', 2) + '</g>'
    return svg(340, 206, 'Four books on a shelf, each ticked as agreeing with known history; a fifth book read inwards from both ends until the two arrows meet at one gold page', s)


def sheet(x, torn):
    r = random.Random(3); y0, y1, w = 16, 158, 128
    if torn:
        e = [(x + w - i * w / 12, y1 + r.uniform(-7, 6)) for i in range(13)]
        d = f'M{x} {y0}H{x+w}V{f(e[0][1])}' + ''.join(f'L{f(a)} {f(b)}' for a, b in e[1:]) + 'z'
    else: d = f'M{x} {y0}H{x+w}V{y1}H{x}z'
    s = tint(d, .1) + ln(d, 1.5)
    for i, L in enumerate((104, 98, 106, 92, 100)):
        s += brush([(x + 12, 36 + i * 15), (x + 12 + L * .5, 35.4 + i * 15), (x + 12 + L, 36 + i * 15)], w=2.6, wob=.4, start=.05, end=.1)
    return s


def pages():
    s = ''
    for x, torn, a, b in ((22, True, 'God was merciful', 'missed'), (190, False, 'God was displeased', 'hit')):
        s += sheet(x, torn) + f'<rect x="{x+8}" y="106" width="112" height="32" rx="4" fill="{GOLD}" fill-opacity=".55"/>'
        s += text(x + 64, 120, a, 11.5) + text(x + 64, 133, b, 12, 'middle', ' font-weight="700"')
        s += text(x + 64, 180, 'the torn page' if torn else 'his own copy', 13)
    s += ln('M156 66h28M156 72h28', 1.6)
    return svg(340, 190, 'Two pages side by side. The first five lines are the same. In the gold line the torn page says that the shot missed and his own copy says that it hit', s)


def hill():
    land = [(0, 62), (20, 92), (48, 136), (80, 150), (112, 132), (142, 84), (170, 58), (198, 84), (228, 132), (260, 150), (292, 136), (320, 92), (340, 62)]
    c = catmull(land, 6)
    s = tint(rel(c + [(340, 190), (0, 190)]), .2) + brush(land, w=3, wob=.2, start=.03, end=.03, n=6)
    s += dot(170, 45, 11, True) + ring(170, 45, 11, 1.5)
    for g in (-1, 1):
        s += ln(f'M{170+g*17} 52C{170+g*36} 66 {170+g*46} 92 {170+g*56} 112m{-g*9} -5l{g*9} 6l{g*2} -11', 1.5, ' stroke-dasharray="6 0"')
        s += ring(170 + g * 90, 137, 11, 1.3)
    s += text(80, 176, 'rout', 14) + text(260, 176, 'victory', 14) + text(170, 22, 'one small push', 12)
    return svg(340, 190, 'A gold marble balanced on a ridge between two valleys marked rout and victory; arrows show that a small push sends it into one or the other', s)


def jump():
    s = ln('M170 16V190', .9, ' stroke-dasharray="2 5"') + text(80, 18, 'an electron', 13) + text(256, 18, 'the professor', 13)
    for x, a, b in ((20, 'state 1', 'state 2'), (196, 'the other India', 'our India')):
        s += ln(f'M{x} 66H{x+124}M{x} 150H{x+124}', 3) + text(x + 2, 56, a, 12, 'start') + text(x + 2, 170, b, 12, 'start')
        m = x + 84
        s += gline(f'M{m} 140V78m-6 9l6 -10l6 10', 2.8) + gline(f'M{m+22} 76V138m-6 -9l6 10l6 -10', 2.8)
    s += dot(50, 150, 7, True) + ring(50, 150, 7) + ln('M12 112q6 -9 12 0t12 0t12 0t12 0m-6 -6l7 6l-7 5', 1.5)
    s += dot(226, 128, 5) + brush([(226, 132), (226.5, 142), (226, 150)], w=8, wob=0, start=.1, end=.1)
    return svg(340, 190, 'Left: an electron on the lower of two levels, with a wavy pulse coming in and gold arrows up and down. Right: a man on the lower of two lines, our India, with the same gold arrows to the other India and back', s)


def chair():
    r = random.Random(8); s = ''
    s += ''.join(tint(f'M{i*34} 0h34v22q-17 18 -34 0z', .3 if i % 2 else .14) for i in range(10)) + ln('M0 22' + 'q17 18 34 0' * 10, 1.4)
    for x in (22, 318): s += brush([(x, 30), (x + .6, 90), (x, 152)], w=4, wob=.2, start=.02, end=.02)
    s += tint('M44 128H296V156H44Z', .24) + brush([(40, 128), (170, 127), (300, 128)], w=3, wob=.3, start=.03, end=.03) + ln('M44 130V156H296V130', 1.2)
    # the chair: high back, arms, gold seat
    s += f'<path d="M150 62q18 -16 36 0v30h-36z" fill="{GOLD}" fill-opacity=".5"/><path d="M146 92h44v11h-44z" fill="{GOLD}"/>'
    for p in ([(150, 104), (150, 62), (168, 51), (186, 62), (186, 104)],): s += brush(p, w=3, wob=.2, start=.05, end=.05)
    s += ln('M146 92h44v11h-44zM158 62v28M168 56v34M178 62v28', 1.2)
    for a, b in ((149, 146), (187, 190)): s += brush([(a, 103), (b, 127)], w=3.4, wob=.1, start=.03, end=.1)
    for a, g in ((146, -1), (190, 1)): s += brush([(a, 92), (a + g * 2, 80), (a + g * -6, 78)], w=2.6, wob=.1, start=.05, end=.1)
    # the table with a cloth and a glass; the mike
    s += tint('M206 94H270L274 127H202Z', .16) + ln('M206 94H270L274 127H202ZM216 95l-3 32M232 95l-1 32M248 95l1 32M262 95l3 32', 1.1) + ln('M232 93l1 -11h9l1 11', 1.2)
    s += ln('M98 127V62M86 127h24M98 62l10 -8', 2) + '<ellipse cx="111" cy="51" rx="6" ry="4.4" transform="rotate(-38 111 51)"/>'
    # tomatoes and eggs in the air, aimed at the chair
    for x, y, a in ((60, 84, 1), (76, 54, 1), (124, 112, 1), (236, 58, -1), (286, 74, -1), (214, 76, -1)):
        s += f'<circle cx="{x}" cy="{y}" r="4.6" class="uf" fill="currentColor" fill-opacity=".6"/>' + ring(x, y, 4.6, 1) + ln(f'M{x-a*10} {y+6}q{a*-6} 5 {a*-9} 11M{x-a*8} {y+11}q{a*-4} 5 {a*-5} 9', .9)
    # the crowd from behind
    for row, y, n in ((0, 178, 11), (1, 196, 10)):
        for i in range(n):
            x = (20 if row else 18) + i * (33 if row else 30) + r.uniform(-2, 2); q = y + r.uniform(-2, 2)
            s += f'<path d="M{f(x-15)} {q+22:.1f}q2 -14 15 -14q13 0 15 14z" fill-opacity="{.5 if row else .32}"/><ellipse cx="{f(x)}" cy="{f(q)}" rx="7" ry="8.4" fill-opacity="{.8 if row else .5}"/>'
    return svg(340, 220, 'An open-air meeting under a cloth roof. On the platform stand a microphone, a table and an empty gold chair; tomatoes and eggs fly towards it from the crowd in front', s)


STOPS = [(18, 'Pune'), (70, 'Lonavala'), (118, 'Karjat'), (164, 'Kalyan'), (228, 'Sarhad'), (276, 'Dadar'), (322, 'V.T.')]


def route():
    s = tint('M228 20H340V150H228Z', .16) + track([(8, 92), (110, 92), (220, 92), (334, 92)], step=8)
    s += ln('M228 20V78M228 106V150', 2.4, ' stroke-dasharray="7 5"')
    s += '<path d="M186 104V90a13 13 0 0 1 26 0V104Z"/>' + ln('M176 104l12 -26l9 -10l9 6l13 30', 1.4)
    for i, (x, t) in enumerate(STOPS): s += dot(x, 92, 6) + (text(222, 138, t, 12, 'end') if t == 'Sarhad' else text(x + (4 if i == 0 else 0), 70 if i % 2 == 0 else 124, t, 12))
    s += text(110, 34, 'free India', 13) + text(286, 34, 'British Raj', 13)
    return svg(340, 156, 'A railway line from Pune through Lonavala, Karjat, Kalyan and a tunnel to Sarhad, where a dashed border line begins the British Raj; then Dadar and Victoria Terminus', s)


# ---------- cards ----------
def c_sefta():
    s = ''
    for i, (a, b) in enumerate((('S', 'Sarhad: the border'), ('E', 'East India House'), ('F', 'Forbes: no such son'), ('T', 'Town Hall: the library'), ('A', 'Azad Maidan: the chair'))):
        y = 24 + i * 27
        s += f'<rect x="14" y="{y-16}" width="22" height="22" rx="5" ' + (f'fill="{GOLD}" fill-opacity=".8"' if i == 3 else 'class="uf" fill="currentColor" fill-opacity=".22"') + '/>' + text(25, y, a, 15) + text(46, y - 1, b, 14, 'start')
    return svg(240, 144, 'S, E, F, T, A: the five places he goes to, in order; the library is gold', s)


def c_two():
    s = text(62, 20, 'we know', 13) + text(180, 20, 'he visits', 13) + ln('M120 8V150', 1)
    for i, (a, b) in enumerate((('rout', 'victory'), ('Company rules', 'Company held'), ('Raj to 1947', 'lease to 2001'), ('republic', 'parliament'))):
        y = 46 + i * 29
        s += tint(f'M6 {y-15}h108v22h-108z', .12) + tint(f'M126 {y-15}h108v22h-108z', .3) + text(60, y, a, 13) + text(180, y, b, 13)
    s += dot(120, 42, 6, True) + ring(120, 42, 6)
    return svg(240, 156, 'Two columns: in the India we know, rout, Company rule, the Raj until 1947 and a republic; in the India he visits, victory, the Company held back, a lease until 2001 and a parliament', s)


def c_cat():
    s = ln('M20 62H66', 3) + ln('M66 62C86 62 90 34 112 34H124M66 62C86 62 90 90 112 90H124', 3) + dot(66, 62, 7, True) + ring(66, 62, 7)
    s += text(66, 122, 'CATastrophe', 14) + text(66, 138, 'splits the road', 12) + ln('M134 14V142', .9)
    for y in (34, 90): s += ln(f'M146 {y}H230', 3) + dot(188, y, 6) + ring(188, y, 11, 1)
    s += text(188, 122, 'quantum', 14) + text(188, 138, 'keeps both', 12)
    return svg(240, 146, 'Left: one road splits in two at a gold point, catastrophe. Right: two roads, both solid, quantum', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(fork=fork(), seed=seed(), volumes=volumes(), pages=pages(), hill=hill(), jump=jump(), chair=chair(), route=route(), sefta=c_sefta(), two=c_two(), cat=c_cat()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
