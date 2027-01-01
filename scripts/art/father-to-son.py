"""Drawings for Class 11 English Core, poem-05 Father to Son (CLAUDE.md §4c).
python3 scripts/art/father-to-son.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the wish to reach each other."""
import importlib, math, os, sys
from ink import brush, f
H = importlib.import_module('hornbill-about')
V = importlib.import_module('voice-of-rain')
C = importlib.import_module('childhood')
GOLD, LINE, svg, text, path, arrow, INK, U, blob = H.GOLD, H.LINE, H.svg, V.text, V.path, V.arrow, V.INK, V.U, V.blob
END = 'end'; ST = 'start'

# an open hand, palm up, pointing right; the wrist is at (0, 0)
ARM = [(-70, -15), (-30, -12), (-4, -10), (10, -12), (22, -20), (34, -28), (42, -27), (40, -20), (30, -10), (34, -4), (48, -2), (66, -6), (82, -12), (89, -11), (87, -5), (72, 4), (54, 11), (36, 16), (16, 15), (-4, 11), (-30, 14), (-70, 18)]


def arm(x, y, k=1, flip=1, w=1.8, cuff=True, card=True):
    q = lambda pts: [(x + flip * a * k, y + b * k) for a, b in pts]
    s = f'<path d="{blob(q(ARM), 5)}" fill="#fbf8ef"/><path d="{blob(q(ARM), 5)}" {U} fill-opacity=".2"/><g color="{INK}">' if card else ''
    s += brush(H.loop(q(ARM[1:-1]), 5)[:-5], w=w, wob=.2, smooth=False, start=.02, end=.02)
    for a in ([(50, 3), (66, 0), (82, -7)], [(46, 8), (62, 4), (76, -1)], [(14, 2), (24, 0), (32, -5)]): s += brush(q(a), w=w * .6, wob=.1)
    s += '</g>' if card else ''
    if cuff:
        c = [(-74, -21), (-28, -18), (-24, -16), (-24, 18), (-28, 20), (-74, 24)]
        s += f'<path d="M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in q(c)) + f'Z" {"fill=" + chr(34) + "currentColor" + chr(34) if flip < 0 else U} fill-opacity="{.78 if flip > 0 else .5}"/>'
    return s


def glow(x, y, r, n=14, r2=None):
    r2 = r2 or r * 1.45
    s = f'<circle cx="{x}" cy="{y}" r="{r*.62:.1f}" fill="{GOLD}"/>'
    for i in range(n):
        a = 2 * math.pi * i / n
        s += f'<path d="M{f(x+r*math.cos(a))} {f(y+r*math.sin(a))}L{f(x+r2*math.cos(a))} {f(y+r2*math.sin(a))}" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" fill="none"/>'
    return s


def hands():
    s = glow(172, 62, 15) + arm(74, 74, .82) + arm(270, 74, .82, -1)
    return svg(344, 128, 'Two open empty hands reach towards each other, a father’s from the left and a son’s from the right. They do not touch. In the gap between them there is a gold light',
               s + text(44, 116, 'father', 13) + text(300, 116, 'son', 13) + text(172, 116, 'nothing to forgive', 12.5))


def wall(x, y, h):
    s = f'<path d="M{x} {y}h12v{h}h-12z" {U} fill-opacity=".34"/><path d="M{x} {y}h12v{h}h-12z" {LINE} stroke-width="1.1"/>'
    for i in range(1, int(h // 9) + 1):
        yy = y + i * 9
        if yy < y + h: s += f'<path d="M{x} {yy}h12" {LINE} stroke-width=".8"/>'
        s += f'<path d="M{x+(4 if i % 2 else 8)} {yy-9}v{min(9, h-(i-1)*9)}" {LINE} stroke-width=".8"/>'
    return s


def reach():
    """four stanzas, four reaches: a hand with gold at the fingers, and what stops it"""
    rows = (('memory', 'that small child', 'has grown up'), ('design', 'what he loves', 'I cannot share'), ('pardon', 'only if he', 'comes back'), ('empty hand', '', ''))
    out = []
    for i, (a, b, c) in enumerate(rows):
        y = 14 + i * 62
        s = (f'<path d="M8 {y-8}H336" {LINE} stroke-width=".7" stroke-dasharray="2 4"/>' if i else '')
        s += text(12, y + 32, str(i + 1), 17, ST) + arm(66, y + 32, .48, 1, 1.4) + text(70, y + 8, a, 13)
        s += f'<path d="M113 {y+27}h22" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 7" fill="none"/>'
        if i < 3: s += wall(146, y + 2, 45) + text(176, y + 22, b, 13, ST) + text(176, y + 39, c, 13, ST)
        else: s += f'<path d="M141 {y+27}h46" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 7" fill="none"/>' + arm(246, y + 32, .48, -1, 1.4) + text(242, y + 8, 'empty hand', 13) + text(160, y + 48, 'no wall, but no touch', 12.5)
        out.append(f'<g data-step="{i+1}">{s}</g>')
    return svg(344, 256, 'Four rows. Each time a hand reaches out with gold at the fingers. One, memory: a wall, because the small child has grown up. Two, design: a wall, because the father cannot share what the son loves. Three, pardon: a wall, because it is offered only if he comes back. Four: two empty hands face each other with no wall between, and still do not touch', ''.join(out))


def person(x, y, k, o=1):
    q = lambda a, b: f'{f(x+a*k)} {f(y+b*k)}'
    return f'<g opacity="{o}" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><ellipse cx="{f(x)}" cy="{f(y-88*k)}" rx="{f(10*k)}" ry="{f(12*k)}"/><path d="M{q(-5,-77)}L{q(5,-77)} {q(7,-73)} {q(18,-68)} {q(20,-30)} {q(13,-30)} {q(12,-56)} {q(13,0)} {q(2,0)} {q(0,-34)} {q(-2,0)} {q(-13,0)} {q(-12,-56)} {q(-13,-30)} {q(-20,-30)} {q(-18,-68)} {q(-7,-73)}Z"/></g>'


def house():
    s = f'<path d="M40 84H304V204H40Z" {U} fill-opacity=".1"/><path d="M24 86L172 18L320 86" {LINE} stroke-width="3"/><path d="M40 82V204H304V82" {LINE} stroke-width="2"/><path d="M8 205H336" {LINE} stroke-width="1.4"/>'
    s += f'<path d="M167 84h10v34h-10z" fill-opacity=".55"/><path d="M167 118h10v84h-10z" fill="#fbf8ef"/><path d="M167 118h10v84h-10z" {LINE} stroke-width="1.3"/>'
    s += f'<circle cx="162" cy="164" r="3.4"/><circle cx="182" cy="164" r="3.4"/><path d="M128 202.5H216" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" fill="none"/>'
    s += person(92, 203, .84) + person(252, 203, .8, .62)
    for x in (54, 262): s += f'<path d="M{x} 100h28v26h-28zM{x+14} 100v26M{x} 113h28" {LINE} stroke-width="1.1"/>'
    return svg(344, 214, 'A house cut open. A father stands in the left room and a son in the right room, with a wall and a closed door between them. A line of gold light shows under the door', s)


def seed():
    s = f'<path d="M6 120H338V186H6Z" {U} fill-opacity=".16"/><path d="M6 120H338" {LINE} stroke-width="1.6"/>'
    for x in (158, 172, 186): s += f'<path d="M{x-3.5} 62l3.5-6 3.5 6V132h-7z" fill="#fbf8ef"/><path d="M{x-3.5} 62l3.5-6 3.5 6V132h-7z" {LINE} stroke-width="1.2"/>'
    s += f'<path d="M150 78H194M150 104H194" {LINE} stroke-width="2"/>'
    s += arm(52, 62, .5, 1, 1.4) + path([(100, 58), (140, 24), (196, 20), (252, 92)], 1.5, GOLD, '2 6')
    s += V.sprout(262, 120, 2.1) + f'<path d="M262 120q-3 10-10 16M262 120q2 12 10 18M262 120v22" {LINE} stroke-width="1.2"/>'
    s += f'<ellipse cx="84" cy="142" rx="8" ry="5.5" fill-opacity=".55"/><path d="M96 54L88 134" {LINE} stroke-width="1.1" stroke-dasharray="2 5"/>'
    s += text(84, 166, 'killed?', 13.5) + text(262, 166, 'sown on his land?', 13.5) + text(40, 108, 'mine', 13.5) + text(312, 108, 'his', 13.5)
    return svg(344, 190, 'A hand drops seeds near a fence. One lies dead under the ground on the side marked mine. The other has flown over the fence and grown into a gold seedling on the side marked his', s)


def face(x, y, k, flip, o, w=2):
    p = [(x + flip * a * k, y + b * k) for a, b in C.HEADP]
    return f'<path d="{blob(p, 5)}" {U} fill-opacity="{o}"/>' + brush(H.loop(p, 4), w=w, wob=.2, smooth=False)


def design():
    s = ''.join(f'<path d="M{x} 8V152" {LINE} stroke-width=".4" stroke-opacity=".5"/>' for x in range(12, 340, 20)) + ''.join(f'<path d="M12 {y}H332" {LINE} stroke-width=".4" stroke-opacity=".5"/>' for y in range(12, 160, 20))
    s += face(84, 76, 1.16, 1, .2) + face(260, 76, 1.16, -1, .08)
    for a, b in ((58, 48), (84, 42), (68, 70), (94, 66)): s += f'<rect x="{a}" y="{b}" width="13" height="13" rx="2"/>'
    for a, b in ((284, 52), (258, 48), (276, 76), (250, 74)): s += f'<circle cx="{a}" cy="{b}" r="7.5"/>'
    s += f'<path d="M140 80H204" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 8" fill="none"/>'
    return svg(344, 184, 'Two heads with the same outline face each other on squared paper, like a plan and its copy. The father’s is filled with squares and the son’s with circles', s + text(84, 174, 'what I love', 13.5) + text(260, 174, 'what he loves', 13.5))


def hut(x, y, k=1, col=None):
    a = f'fill="{col}"' if col else ''
    return f'<path d="M{f(x-20*k)} {f(y-22*k)}L{f(x)} {f(y-40*k)}L{f(x+20*k)} {f(y-22*k)}H{f(x+15*k)}V{f(y)}H{f(x-15*k)}V{f(y-22*k)}Z" {a}/><path d="M{f(x-5*k)} {f(y)}v{f(-13*k)}h{f(10*k)}v{f(13*k)}z" fill="#fbf8ef"/>'


def globe(x, y, r, w=1.5):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" {U} fill-opacity=".14"/><circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="{w}"/>'
    s += f'<ellipse cx="{x}" cy="{y}" rx="{f(r*.45)}" ry="{r}" {LINE} stroke-width="{w*.6:.1f}"/><path d="M{x-r} {y}H{x+r}M{f(x-r*.87)} {f(y-r*.5)}H{f(x+r*.87)}M{f(x-r*.87)} {f(y+r*.5)}H{f(x+r*.87)}" {LINE} stroke-width="{w*.6:.1f}"/>'
    return s


def roads():
    s = hut(60, 108, 1.15) + text(60, 128, 'his father’s house', 12.5)
    s += arrow([(84, 74), (150, 36), (226, 34), (236, 60), (190, 72), (96, 92)], 2.6, GOLD, '', 12)
    s += arrow([(88, 100), (170, 112), (230, 130), (266, 138)], 2.2, None, '', 11)
    s += globe(300, 142, 28) + text(170, 14, 'away, and back again', 12.5) + text(182, 146, 'away, and on', 12.5) + text(300, 188, 'his own world', 12.5)
    return svg(344, 196, 'Two roads leave a small house. A gold road goes out, turns and comes back: the father’s wish. A dark road goes on to a globe: the son’s own world', s)


def zoom():
    s = globe(60, 70, 44) + f'<circle cx="52" cy="52" r="4.5" fill="{INK}"/><circle cx="52" cy="52" r="7.5" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
    land = [(132, 48), (152, 30), (184, 28), (208, 44), (212, 74), (196, 102), (166, 112), (140, 96), (130, 72)]
    s += f'<path d="{blob(land, 6)}" {U} fill-opacity=".18"/><path d="{blob(land, 6)}" {LINE} stroke-width="1.5"/><circle cx="168" cy="66" r="4"/><circle cx="175" cy="66" r="4" fill-opacity=".6"/><circle cx="171.5" cy="66" r="11" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
    s += f'<path d="M232 52L284 16L336 52M240 48V112H328V48M284 48V112" {LINE} stroke-width="1.7"/><circle cx="258" cy="86" r="9"/><circle cx="310" cy="86" r="9" fill-opacity=".6"/>'
    for x, a, b in ((60, 'the same globe', 'one dot'), (171, 'the same land', 'side by side'), (284, 'the same house', 'far apart')): s += text(x, 138, a, 12.5) + text(x, 156, b, 12.5)
    return svg(344, 164, 'Three views, closer and closer. On the globe father and son are one dot. On the land they are two dots side by side. In the house there is a wall between them', s)


def loop():
    pts = ((172, 30, 'grief'), (276, 92, 'anger'), (172, 154, 'silence'), (68, 92, 'distance'))
    s = ''
    for a, b in (((208, 36), (262, 68)), ((268, 114), (214, 146)), ((130, 148), (82, 114)), ((80, 68), (134, 36))): s += arrow([a, b], 1.7, None, '', 9)
    for x, y, t in pts: s += f'<rect x="{x-37}" y="{y-16}" width="74" height="32" rx="16" {U} fill-opacity=".22"/><rect x="{x-37}" y="{y-16}" width="74" height="32" rx="16" {LINE} stroke-width="1.2"/>' + text(x, y + 5, t, 14)
    return svg(344, 176, 'A ring of four: grief leads to anger, anger to silence, silence to distance, and distance back to grief. A gold light waits in the middle', s + glow(172, 92, 13, 12))


LAST = (('child', 'a'), ('now', 'b'), ('know', 'b'), ('build', 'a'), ('how', 'b'), ('killed', 'a')), (('where', 'a'), ('mine', 'b'), ('sign', 'b'), ('air', 'a'), ('design', 'b'), ('share', 'a')), (('have', 'a'), ('to', 'b'), ('knew', 'b'), ('move', 'a'), ('too', 'b'), ('love', 'a')), (('live', 'a'), ('land', 'b'), ('understand', 'b'), ('grief', 'a'), ('hand', 'b'), ('forgive', 'a'))
NOTE = (('a: near', 'b: near'), ('a: full', 'b: full'), ('a: near', 'b: full'), ('a: near', 'b: full'))


def rhymes(lens):
    s = ''; y = 16
    for g, st in enumerate(LAST):
        y0 = y
        for i, (w, r) in enumerate(st):
            n = lens[g * 6 + i]
            s += f'<rect x="12" y="{y-9}" width="{f(n*3.2)}" height="10" rx="3" ' + (f'{U} fill-opacity=".62"' if r == 'a' else f'{LINE} stroke-width="1.2"') + '/>' + text(152, y, w, 12.5, ST) + text(238, y, r, 13)
            y += 15.5
        for j, t in enumerate(NOTE[g]): s += text(256, y0 + 28 + j * 18, t, 12.5, ST)
        y += 10
    return svg(344, y - 8, 'The twenty-four lines as bars with the last word of each. In every stanza the order of the two sounds is a b b a b a. In stanza two both sounds are full rhymes, and elsewhere some rhymes are only near', s)


# ---------- cards ----------
def mdph():
    return V.rows((('M', 'Memory', 'how he was'), ('D', 'Design', 'seed, land'), ('P', 'Prodigal', 'come back'), ('H', 'Hand', 'empty')), 138, 'M D P H: memory, design, prodigal, hand, one for each stanza', 112)


def mapears():
    return V.rows((('M', 'Metaphor', 'seed, land'), ('A', 'Allusion', 'prodigal'), ('P', 'Paradox', 'close, yet far'), ('E', 'Enjambment', 'lines run on'), ('A', 'Alliteration', 's, s · m, m'), ('R', 'Rhetorical', 'have I …?'), ('S', 'Simile', 'strangers')), 144, 'M A P E A R S: metaphor, allusion, paradox, enjambment, alliteration, rhetorical question, simile, each with an example', 180, 12.5)


def who():
    s = face(58, 52, .74, 1, .2, 1.6) + face(182, 52, .74, -1, .08, 1.6) + text(58, 52, '?', 26) + text(182, 52, '?', 26)
    return svg(240, 136, 'Two heads face to face, each with a question mark inside. The father does not understand the child. The son does not understand himself', s + text(58, 114, 'line 1: father', 12.5) + text(182, 114, 'line 21: son', 12.5) + text(58, 130, 'this child', 12.5) + text(182, 130, 'myself', 12.5))


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    LENS = [int(v) for v in sys.argv[2].split(',')]
    for fn in (reach, hands, house, seed, design, roads, zoom, loop, mdph, mapears, who):
        d = fn(); open(f'{out}/{fn.__name__}.svg', 'w').write(d); print(fn.__name__, len(d))
    open(f'{out}/rhymes.svg', 'w').write(rhymes(LENS))
