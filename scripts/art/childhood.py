"""Drawings for Class 11 English Core, poem-04 Childhood (CLAUDE.md §4c).
python3 scripts/art/childhood.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: childhood itself, wherever it still is."""
import importlib, math, os, random, sys
from ink import brush, f, hatch, rel
H = importlib.import_module('hornbill-about')
V = importlib.import_module('voice-of-rain')
GOLD, LINE, svg, text, path, tip, arrow, INK, U, blob, P = H.GOLD, H.LINE, H.svg, V.text, V.path, V.tip, V.arrow, V.INK, V.U, V.blob, H.P
START, END = ' text-anchor="start"', 'end'


def star(x, y, r, col=GOLD, o=1):
    p = [(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)) for i in range(10)]
    return f'<path d="{rel(p)}" fill="{col}" fill-opacity="{o}"/>'


HEADP = [(0, -50), (-26, -46), (-43, -26), (-43, 0), (-33, 20), (-29, 38), (-33, 56), (9, 56), (9, 43), (22, 43), (31, 37), (30, 29), (34, 25), (31, 20), (35, 16), (33, 10), (43, 5), (39, -4), (33, -14), (32, -32), (19, -46)]


def prof(x, y, k=1, o=.16, w=1.9):
    p = [(x + a * k, y + b * k) for a, b in HEADP]
    s = f'<path d="{blob(p, 5)}" {U} fill-opacity="{o}"/>'
    return s + brush(H.loop(p, 4), w=w, wob=.25, smooth=False)


def babe(x, y, k=1, card=True):
    """an infant's face, awake, in a blanket; the gold is in the eyes"""
    q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    s = ''
    wrap = [(-4, -56), (-38, -48), (-60, -18), (-62, 18), (-50, 50), (-20, 66), (22, 66), (52, 48), (62, 16), (58, -20), (36, -48)]
    face = [(0, -44), (-28, -38), (-45, -14), (-46, 10), (-38, 32), (-18, 46), (0, 49), (18, 46), (38, 32), (46, 10), (45, -14), (28, -38)]
    fill = lambda pts, o: f'<path d="{blob(q(pts), 6)}" {U} fill-opacity="{o}"/>'
    s += f'<path d="{blob(q(wrap), 6)}" fill="#fbf8ef"/><path d="{blob(q(wrap), 6)}" {U} fill-opacity=".32"/><g color="{INK}">' + brush(H.loop(q(wrap), 5), w=2, wob=.5, smooth=False)
    s += f'<path d="{blob(q(face), 6)}" fill="#fbf8ef"/>' + brush(H.loop(q(face), 5), w=1.6, wob=.3, smooth=False)
    for d in (-1, 1):
        ex = x + d * 19 * k; ey = y + 9 * k
        s += f'<ellipse cx="{f(ex)}" cy="{f(ey)}" rx="{f(8.6*k)}" ry="{f(9.4*k)}" fill="{GOLD}"/><circle cx="{f(ex)}" cy="{f(ey)}" r="{f(4.6*k)}"/><circle cx="{f(ex+2*k)}" cy="{f(ey-3*k)}" r="{f(1.9*k)}" fill="#fff"/>'
        s += brush(q([(d * 19 - 11, 7), (d * 19 - 5, -1), (d * 19 + 5, -1), (d * 19 + 11, 7)]), w=2.1, wob=.1)
        s += brush(q([(d * 19 - 8, -11), (d * 19, -14), (d * 19 + 8, -11)]), w=1, wob=.1)
    s += brush(q([(-4, 23), (0, 26), (4, 23)]), w=1.8, wob=.1) + brush(q([(-9, 34), (-3, 37), (4, 37), (9, 33)]), w=2.1, wob=.1)
    s += brush(q([(-2, -44), (4, -34), (13, -32), (11, -39)]), w=1.9, wob=.1) + brush(q([(-6, -44), (-7, -35), (-13, -33)]), w=1.5, wob=.1)
    for a in ([(-58, -4), (-52, 22), (-34, 46)], [(-47, 44), (-26, 57), (2, 59)], [(54, 6), (48, 30), (30, 50)], [(50, 40), (28, 60), (6, 62)]): s += brush(q(a), w=1.1, wob=.3)
    return s + '</g>'


def infant():
    s = ''
    for i in range(16):
        a = math.pi * 2 * i / 16 + .2
        s += f'<path d="M{f(120+74*math.cos(a))} {f(88+74*math.sin(a))}L{f(120+83*math.cos(a))} {f(88+83*math.sin(a))}" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round" fill="none"/>'
    return svg(240, 176, 'The face of an infant wrapped in a blanket, wide awake, with gold in the eyes', s + babe(120, 86, 1))


def body(x, y, k, attrs):
    """a plain standing figure with open empty hands, feet at (x, y), about 100 k high; one colour, no overlaps showing"""
    q = lambda pts: ' '.join(f'{f(x+a*k)} {f(y+b*k)}' for a, b in pts)
    s = f'<ellipse cx="{f(x)}" cy="{f(y-88*k)}" rx="{f(9.5*k)}" ry="{f(11.5*k)}"/>'
    s += f'<path d="M{q([(-4,-80),(4,-80),(5,-74),(15,-70),(13,-46),(15,-30),(-15,-30),(-13,-46),(-15,-70),(-5,-74)])}Z"/>'
    s += f'<path d="M{q([(-12,-31),(-1,-31),(-3,0),(-11,0)])}ZM{q([(12,-31),(1,-31),(3,0),(11,0)])}Z"/>'
    for d in (-1, 1): s += f'<path d="M{q([(d*13,-67),(d*23,-51),(d*33,-59)])}" fill="none" stroke="currentColor" stroke-width="{f(6*k)}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g {attrs}>{s}</g>'


def shadow():
    """adult small, shadow huge; a child looks up at the shadow"""
    s = f'<path d="M132 8H336V176H132Z" {U} fill-opacity=".09"/><path d="M132 8V176M6 206H338M132 176H336" {LINE} stroke-width="1.1"/>'
    s += body(246, 176, 1.6, 'opacity=".26"') + body(166, 204, .78, '')
    s += f'<path d="M108 92h46q7 0 7 7v15q0 7-7 7h-4l3 9-13-9h-32q-7 0-7-7V99q0-7 7-7z" fill="#fbf8ef"/><path d="M108 92h46q7 0 7 7v15q0 7-7 7h-4l3 9-13-9h-32q-7 0-7-7V99q0-7 7-7z" {LINE} stroke-width="1.2"/><g color="{INK}">' + text(131, 111, 'love, love', 12.5) + '</g>'
    s += f'<path d="M82 204l6-22h12l6 22z"/><path d="M100 184L128 168M101 190L130 184M100 178L122 154" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="2 4"/>'
    s += f'<g fill="{GOLD}"><circle cx="46" cy="150" r="9.5"/><path d="M38 161h16l5 24h-5l-1 19h-6l-1-16-1 16h-6l-1-19h-5z"/></g>' + path([(60, 146), (90, 112), (128, 76)], 1.3, GOLD, '1 6').replace('1 6', '2 5')
    return svg(344, 214, 'A gold child looks up at a huge shadow on the wall. The shadow belongs to an ordinary adult with empty hands, who is saying love, love', s)


def atlas():
    s = f'<path d="M18 10H326V204H18Z" fill="#fbf8ef"/><path d="M18 10H326V204H18Z" {U} fill-opacity=".06"/><path d="M18 10H326V204H18Z" {LINE} stroke-width="1.6"/><g color="{INK}">'
    s += text(36, 34, 'INDEX · H', 13, 'start') + text(308, 34, 'where', 12, END) + f'<path d="M32 42H312" {LINE} stroke-width="1.2"/>'
    for i, (a, b) in enumerate((('Havana', 'Cuba'), ('Hawaii', 'Pacific Ocean'), ('Heaven', ''), ('Hell', ''), ('Helsinki', 'Finland'), ('Himalaya', 'Asia'))):
        y = 64 + i * 25
        if not b: s += f'<rect x="28" y="{y-16}" width="288" height="23" rx="5" fill="{GOLD}" fill-opacity=".55"/>'
        s += text(36, y, a, 15, 'start') + text(308, y, b or 'no page', 14, END)
        s += f'<path d="M112 {y-3}H{210 if b == "Pacific Ocean" else 240}" fill="none" stroke="currentColor" stroke-width="1.3" stroke-dasharray="1 7" stroke-linecap="round"/>'
    return svg(344, 214, 'The H page of an atlas index. Havana, Hawaii, Helsinki and Himalaya have a place. Heaven and Hell, marked in gold, have no page', s + '</g>')


def mind():
    s = f'<path d="M172 8V190" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>'
    for x, t in ((84, 'before'), (256, 'after')): s += prof(x, 78, 1.08) + text(x, 186, t, 13.5)
    sq = lambda x, y, o=.75: f'<rect x="{f(x-5)}" y="{f(y-5)}" width="10" height="10" rx="2" {U} fill-opacity="{o}"/>'
    for x in (0, 172):
        for y, yy in ((44, 52), (74, 72), (104, 92)): s += sq(x + 12, y) + path([(x + 21, y), (x + 40, yy)], 1.2, None, '2 4')
    for p in ((66, 56), (84, 72), (70, 88), (94, 50)): s += sq(*p)
    for p in ((228, 52), (224, 78), (246, 94)): s += sq(*p, .4)
    s += sq(150, 66) + arrow([(122, 66), (140, 66)], 1.3, None, '', 7)
    c = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}"/>'
    s += path([(228, 52), (254, 62)], 1, None) + path([(224, 78), (254, 62)], 1, None) + path([(246, 94), (254, 62)], 1, None) + c(257, 62, 11)
    s += arrow([(296, 62), (310, 62)], 1.8, None, '', 8) + c(326, 62, 8)
    return svg(344, 196, 'Two heads. Before: square thoughts come in from other people and a square thought goes out. After: square thoughts still come in, but inside they join into a round thought, and the round thought goes out', s)


def fade():
    s = ''
    for i in range(18):
        x = 10 + i * 18; o = max(0, 1 - i / 17)
        s += f'<rect x="{x}" y="34" width="18.4" height="46" {U} fill-opacity=".16"/><rect x="{x}" y="34" width="18.4" height="46" fill="{GOLD}" fill-opacity="{o:.2f}"/>'
    s += f'<path d="M10 34H334V80H10Z" {LINE} stroke-width="1.2"/>'
    s += text(10, 98, 'an infant', 12.5, 'start') + text(334, 98, 'grown up', 12.5, END)
    for i, t in ((11, '?'), (13, '?'), (15, '?')): s += text(19 + i * 18, 26, t, 17) + f'<path d="M{19+i*18} 30v8" {LINE} stroke-width="1.2"/>'
    s += text(19 + 10 * 18, 98, 'eleven', 12.5)
    for i, x in ((4, 56), (5, 100)): s += f'<rect x="{x}" y="116" width="44" height="34" {U} fill-opacity=".16"/><rect x="{x}" y="116" width="44" height="34" fill="{GOLD}" fill-opacity="{1-i/17:.2f}"/>'
    s += f'<path d="M56 116H144V150H56Z" {LINE} stroke-width="1.1"/><path d="M82 80L56 116M118 80L144 116" {LINE} stroke-width=".9" stroke-dasharray="2 4"/>'
    s += text(156, 130, 'two neighbours:', 12.5, 'start') + text(156, 146, 'can you see the change?', 12.5, 'start')
    return svg(344, 158, 'A strip of eighteen blocks fades slowly from gold, an infant, to grey, grown up. Three question marks stand over blocks near eleven and after. Two neighbouring blocks, enlarged, look almost the same', s)


def icons(kind, x, y):
    if kind == 0: return star(x - 10, y, 9) + star(x + 9, y - 8, 7) + star(x + 11, y + 9, 5)
    if kind == 1: return f'<g fill="{GOLD}"><circle cx="{x}" cy="{y-10}" r="6.5"/><path d="M{x-9} {y+15}v-13q0-5 5-5h8q5 0 5 5v13z"/></g>' + f'<path d="M{x-15} {y-20}l-6-4M{x} {y-22}v-7M{x+15} {y-20}l6-4" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    return ''.join(f'<path d="M{x-14+d} {y-10}q7 10 0 20" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>' for d in (0, 10, 20))


def trade():
    """what goes (gold, leaving upward) and what comes, stanza by stanza; then the infant"""
    out = []; data = (('the story world', 'reason'), ('trust in', 'clear eyes'), ('borrowed', 'a mind'))
    sub = (('', ''), ('all adults', ''), ('thoughts', 'of my own'))
    for i in range(3):
        x = 45 + i * 85
        s = (f'<path d="M{x-43} 10V186" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' if i else '')
        s += icons(i, x, 40) + text(x, 76 if sub[i][0] else 84, data[i][0] if i else 'the world', 12.5) + text(x, 91, sub[i][0] or ('' if i else ''), 12.5)
        if i == 0: s = s.replace(text(x, 84, 'the world', 12.5), text(x, 76, 'the world', 12.5) + text(x, 91, 'of stories', 12.5)).replace(text(x, 91, '', 12.5), '')
        s += arrow([(x, 100), (x, 118)], 1.5, None, '', 7)
        s += f'<rect x="{x-38}" y="122" width="76" height="42" rx="6" {U} fill-opacity=".26"/>'
        s += text(x, 148, data[i][1], 13) if not sub[i][1] else text(x, 140, data[i][1], 13) + text(x, 156, sub[i][1], 13)
        s += text(x, 184, f'stanza {i+1}', 12)
        out.append(s)
    x = 302
    out.append(f'<path d="M258 10V186" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' + babe(x, 70, .58) + text(x, 130, 'still there,', 12.5) + text(x, 146, 'hidden', 12.5) + text(x, 184, 'stanza 4', 12))
    return svg(344, 192, 'Four columns. Stanza one: gold stars, the world of stories, give way to reason. Stanza two: a shining gold adult, trust in all adults, gives way to clear eyes. Stanza three: gold echoes, borrowed thoughts, give way to a mind of my own. Stanza four: an infant’s face with gold eyes, where childhood is still hidden',
               ''.join(f'<g data-step="{i+1}">{s}</g>' for i, s in enumerate(out)))


ENDS = (('go', 0), ('eleven', 'a'), ('Heaven', 'a'), ('Geography', 'b'), ('be', 'b'), ('day', 0)), (('go', 0), ('not', ''), ('be', 'b'), ('love', ''), ('lovingly', 'b'), ('day', 0)), (('go', 0), ('mine', ''), ('choose', ''), ('people', ''), ('alone', ''), ('day', 0)), (('go', 'c'), ('place', 'd'), ('face', 'd'), ('know', 'c'))
LEN = (24, 39, 51, 34, 24, 17), (24, 41, 22, 38, 27, 17), (24, 44, 27, 61, 27, 17), (25, 32, 32, 16)


def rhymes():
    s = ''; y = 16
    for g, (st, ln) in enumerate(zip(ENDS, LEN)):
        y0 = y
        for i, ((w, r), n) in enumerate(zip(st, ln)):
            ref = i == 0 or (i == 5)
            s += f'<rect x="12" y="{y-9}" width="{f(n*2.5)}" height="10" rx="3" ' + (f'fill="{GOLD}"' if ref else f'{U} fill-opacity=".38"') + '/>' + text(176, y, w, 12.5, 'start')
            y += 15.5
        ys = lambda i: y0 + i * 15.5 - 4
        pr = ((1, 2), (3, 4)) if g == 0 else ((2, 4),) if g == 1 else () if g == 2 else ((0, 3), (1, 2))
        for a, b in pr:
            dx = 26 if (g, a) == (3, 0) else 12
            s += f'<path d="M246 {f(ys(a))}h{dx}V{f(ys(b))}h-{dx}" {LINE} stroke-width="1.5"/>'
        y += 9
        s += text(284, (y0 + y - 9 - 15.5) / 2, ('two pairs', 'one pair', 'no rhyme', 'all rhyme')[g], 12.5, 'start')
    return svg(350, y - 6, 'The twenty-two lines as bars of their length with the last word of each. The lines that come back are gold. Brackets join rhymes: two pairs in stanza one, one pair in stanza two, none in stanza three, and in the last stanza every line rhymes', s)


# ---------- cards ----------
def rih():
    return V.rows((('R', 'Rationalism', '1 · Geography'), ('H', 'Hypocrisy', '2 · love, love'), ('I', 'Individuality', '3 · my own')), 138, 'R H I: rationalism in stanza one, hypocrisy in stanza two, individuality in stanza three', 86)


def parrot():
    return V.rows((('P', 'Personification', 'It went'), ('A', 'Anaphora', 'Was it … Was it'), ('R', 'Refrain', 'When did my …'), ('R', 'Rhetorical', 'nobody answers'), ('O', 'Opposites', 'preach, act'), ('T', 'Turn', 'When → Where')), 144, 'P A R R O T: personification, anaphora, refrain, rhetorical questions, opposites, turn, each with an example', 156, 12.5)


def turn():
    s = f'<circle cx="60" cy="48" r="30" {U} fill-opacity=".16"/><circle cx="60" cy="48" r="30" {LINE} stroke-width="1.8"/>' + brush([(60, 48), (60, 28)], w=3, wob=0, start=.02, end=.02) + brush([(60, 48), (74, 56)], w=3, wob=0, start=.02, end=.02)
    s += ''.join(f'<circle cx="{f(60+25*math.cos(a*math.pi/2))}" cy="{f(48+25*math.sin(a*math.pi/2))}" r="1.6"/>' for a in range(4))
    s += arrow([(104, 48), (136, 48)], 2.4, None, '', 10)
    s += f'<path d="M180 82C166 62 158 52 158 40A22 22 0 0 1 202 40C202 52 194 62 180 82Z" fill="{GOLD}"/><circle cx="180" cy="40" r="8" fill="#fbf8ef"/>'
    for x, a, b in ((60, 'When', 'stanzas 1 to 3'), (180, 'Where', 'stanza 4')): s += text(x, 104, a, 16) + text(x, 121, b, 12)
    return svg(240, 128, 'A clock labelled When, stanzas one to three, then an arrow to a gold map pin labelled Where, stanza four', s)


def marks():
    s = ''
    for x, c, a, b in ((62, '?', 'line 1', 'I ask'), (178, '!', 'line 6', 'a guess, exclaimed')): s += text(x, 66, c, 62, w=' font-weight="700"') + text(x, 92, a, 13) + text(x, 109, b, 12.5)
    return svg(240, 118, 'A question mark for the first line of each stanza and an exclamation mark for its last line', s + f'<path d="M120 20V100" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>')


def words():
    s = ''
    for i, (t, n) in enumerate((('talked', 1), ('preached', 1), ('acted', 0))):
        y = 30 + i * 28; s += text(84, y, t, 14, END)
        s += (f'<rect x="96" y="{y-15}" width="80" height="20" rx="5" {U} fill-opacity=".34"/>' + text(136, y, 'love', 13)) if n else f'<rect x="96" y="{y-15}" width="80" height="20" rx="5" {LINE} stroke-width="1.3" stroke-dasharray="3 4"/>' + text(188, y, 'empty', 12.5, 'start')
    return svg(240, 106, 'Three rows. Talked: love. Preached: love. Acted: an empty box', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for fn in (trade, atlas, shadow, mind, infant, fade, rhymes, rih, parrot, turn, marks, words):
        d = fn(); open(f'{out}/{fn.__name__}.svg', 'w').write(d); print(fn.__name__, len(d))
