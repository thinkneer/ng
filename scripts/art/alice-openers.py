"""Chapter openers for Alice's Adventures in Wonderland (Niyaz, 19 Dec 2026: every chapter opens on a fresh page,
and the type itself carries the chapter's idea, never one template repeated).

Each opener is our own SVG: the chapter title set as part of a small scene drawn from that chapter.
Ink = currentColor, the deck colour = class "u" (stroke) / "uf" (fill) / "ut" (soft tint), one gold accent #E0B400.
Writes content/library/alices-adventures-in-wonderland/openers/<n>.svg; openers.json lists them.
Run: python3 scripts/art/alice-openers.py"""
import json, math, os, random

OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'content', 'library', 'alices-adventures-in-wonderland', 'openers')
GOLD = '#E0B400'
W, H = 360, 480
R = random.Random(11)


def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def T(x, y, s, size, anchor='middle', cls='', rot=None, extra='', fit=None, italic=False, weight=None, ls=None):
    a = [f'x="{f(x)}"', f'y="{f(y)}"', f'font-size="{f(size)}"']
    if anchor != 'start': a.append(f'text-anchor="{anchor}"')
    if cls: a.append(f'class="{cls}"')
    if rot is not None: a.append(f'transform="rotate({f(rot)} {f(x)} {f(y)})"')
    if fit: a.append(f'textLength="{f(fit)}" lengthAdjust="spacingAndGlyphs"')
    if italic: a.append('font-style="italic"')
    if weight: a.append(f'font-weight="{weight}"')
    if ls is not None: a.append(f'letter-spacing="{f(ls)}"')
    if extra: a.append(extra)
    return f'<text {" ".join(a)}>{esc(s)}</text>'


def kicker(x, y, s, anchor='middle'):
    return T(x, y, s.upper(), 10, anchor, 'k', ls=2.2)


def svg(n, label, body):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" fill="none" stroke="currentColor" '
            f'stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</svg>\n')


def wob(pts, amp=0.8):
    """a hand-drawn polyline through pts (slight wobble, smooth quadratic joins)"""
    q = [(x + R.uniform(-amp, amp), y + R.uniform(-amp, amp)) for x, y in pts]
    d = f'M{f(q[0][0])} {f(q[0][1])}'
    for i in range(1, len(q) - 1):
        mx, my = (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2
        d += f'Q{f(q[i][0])} {f(q[i][1])} {f(mx)} {f(my)}'
    d += f'L{f(q[-1][0])} {f(q[-1][1])}'
    return d


def grass(x0, x1, y, n=14):
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + R.random() * .6) / n
        h = R.uniform(5, 11)
        out.append(f'M{f(x)} {f(y)}q{f(R.uniform(-2,2))} {f(-h/2)} {f(R.uniform(-3,3))} {f(-h)}')
    return f'<path d="{"".join(out)}" stroke-width="0.9"/>'


openers = []


def add(n, after, label, line, body):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f'{n}.svg'), 'w') as fh:
        fh.write(svg(n, label, body))
    openers.append({'after': after, 'svg': f'openers/{n}.svg', 'line': line})


# ---------- Prelude: All in the Golden Afternoon — the title rides the river with the boat ----------
b = []
b.append(f'<circle cx="270" cy="118" r="34" fill="{GOLD}" stroke="none" opacity="0.9"/>')
for i in range(5):
    y = 168 + i * 7
    b.append(f'<path d="M{236 + i*4} {y}h{f(68 - i*8)}" stroke="{GOLD}" stroke-width="1" opacity="{f(0.8 - i*0.14)}"/>')
b.append(kicker(180, 48, 'A poem before the story'))
river = 'M-10 250C70 215 130 300 200 268S320 210 372 236'
b.append(f'<path id="op0-river" d="{river}" stroke="none"/>')
for k, (dy, op) in enumerate([(14, .9), (30, .6), (46, .35)]):
    b.append(f'<path d="{wob([(-10 + j*20, 250 + dy + 10*math.sin(j*0.7 + k)) for j in range(20)], .4)}" class="u" opacity="{op}" stroke-width="0.9"/>')
b.append(f'<text font-size="29" font-style="italic"><textPath href="#op0-river" startOffset="50%" text-anchor="middle">All in the golden afternoon</textPath></text>')
# the boat with three little rowers and the teller
bx, by = 104, 330
b.append(f'<path d="M{bx-40} {by}q40 20 80 0l-6 -8h-68z" class="uf ut"/><path d="M{bx-40} {by}q40 20 80 0" class="u"/>')
for i, hx in enumerate([bx - 24, bx - 8, bx + 8]):
    b.append(f'<circle cx="{hx}" cy="{by - 16 - (i == 0) * 2}" r="3.4"/><path d="M{hx} {by-12}v4"/>')
b.append(f'<circle cx="{bx+26}" cy="{by-19}" r="3.6"/><path d="M{bx+26} {by-15}v7M{bx+20} {by-26}h12"/>')
b.append(f'<path d="M{bx-10} {by-6}l-34 22M{bx+4} {by-6}l30 24" stroke-width="1"/>')
b.append(f'<path d="M30 352q40 -6 80 0t80 0t80 0t90 0" class="u" opacity=".5" stroke-width=".8"/>')
b.append(T(180, 420, 'Three little girls, one rowing afternoon,', 12, italic=True, cls='m'))
b.append(T(180, 438, 'and a story asked for, then and there.', 12, italic=True, cls='m'))
add(0, 'All in the Golden Afternoon', 'The title flows along a river under a gold sun; a small boat with three girls and the storyteller.',
    'Carroll’s poem about the July afternoon on the river when the story was first told.', '\n'.join(b))

# ---------- I: Down the Rabbit-Hole — the title tips over the edge and the last word falls down the well ----------
b = []
b.append(kicker(28, 44, 'Chapter I', 'start'))
b.append(T(28, 92, 'Down the', 44, 'start', weight=700))
b.append(T(28, 142, 'Rabbit-', 44, 'start', weight=700))
# "Hole" rolls over the lip of the hole and drops in, letter by letter
for i, (ch, x, y, r) in enumerate([('H', 200, 142, 10), ('o', 230, 160, 32), ('l', 226, 196, 58), ('e', 204, 252, 84)]):
    b.append(T(x, y, ch, 40, 'start', rot=r, italic=True, weight=700))
b.append(grass(96, 150, 226, 7) + grass(236, 300, 226, 7))
b.append('<path d="M84 226H150M236 226H312" stroke-width="1"/>')
L = [(150 + 5 * math.sin(i * .9), 226 + i * 21) for i in range(13)]
Rr = [(236 + 5 * math.sin(i * .9 + 1), 226 + i * 21) for i in range(13)]
b.append(f'<path d="{wob(L, .5)}" stroke-width="1.6"/><path d="{wob(Rr, .5)}" stroke-width="1.6"/>')
for y, side in [(268, 0), (300, 1), (346, 0), (392, 1), (430, 0)]:
    x = 154 if side == 0 else 212
    b.append(f'<path d="M{x} {y}h20" stroke-width=".9"/><rect x="{x+2}" y="{y-11}" width="6" height="11" rx="1.4" stroke-width=".8"/><rect x="{x+10}" y="{y-8}" width="6" height="8" rx="1" stroke-width=".8"/>')
# a map pinned to the wall, then things falling with her: the watch, a key, a book and the empty marmalade jar (gold)
b.append('<rect x="214" y="330" width="16" height="20" stroke-width=".8"/><path d="M217 336h10M217 341h7" stroke-width=".6"/>')
b.append('<g transform="translate(196 262) rotate(-20)"><circle r="7" stroke-width="1.1"/><path d="M0 -7v-4M0 0v-4M0 0l3 2" stroke-width=".9"/></g><path d="M196 255c4 -10 10 -14 14 -26" stroke-width=".6" stroke-dasharray="1 2"/>')
b.append('<g transform="translate(184 330) rotate(35)"><circle cx="-6" r="3.5"/><path d="M-2 0h12M7 0v4M10 0v3"/></g>')
b.append('<g transform="translate(200 372) rotate(-25)"><rect x="-7" y="-5" width="14" height="10" rx="1" stroke-width=".9"/><path d="M0 -5v10" stroke-width=".7"/></g>')
b.append(f'<g transform="rotate(-14 186 420)"><rect x="178" y="410" width="16" height="20" rx="3" fill="{GOLD}" stroke="{GOLD}"/><path d="M178 416h16" stroke="currentColor" stroke-width=".7"/><rect x="180" y="406" width="12" height="5" rx="1" stroke="{GOLD}"/></g>')
for k, line in enumerate(['Either the well', 'was very deep,', 'or she fell', 'very slowly.']):
    b.append(T(28, 300 + k * 17, line, 13, 'start', 'm', italic=True))
b.append(T(258, 300, 'ORANGE', 8, 'start', 'k') + T(258, 311, 'MARMALADE', 8, 'start', 'k') + '<path d="M256 314L200 404" stroke-width=".5" stroke-dasharray="1 3"/>')
add(1, 'Chapter I: Down the Rabbit-Hole', 'Down the Rabbit- set large; the word Hole tips over the edge into a narrow well lined with shelves, with a watch, a key, a book and a gold marmalade jar falling.',
    'A White Rabbit with a pocket-watch, a long fall, and a door too small to go through.', '\n'.join(b))

# ---------- II: The Pool of Tears — the title stands in its own pool and is mirrored, broken by ripples ----------
b = []
b.append(kicker(28, 44, 'Chapter II', 'start'))
b.append(T(26, 112, 'The Pool', 64, 'start'))
b.append(T(26, 178, 'of Tears', 64, 'start'))
b.append('<defs><mask id="op2-ripple" maskUnits="userSpaceOnUse" x="0" y="180" width="360" height="90">' +
         ''.join(f'<path d="{wob([(0 + j*24, 184 + i*5 + 1.4*math.sin(j*1.7 + i)) for j in range(16)], .3)}" stroke="#fff" stroke-width="{f(3.6 - i*0.15)}"/>' for i in range(14)) + '</mask></defs>')
b.append('<g mask="url(#op2-ripple)" opacity=".7"><g transform="translate(0 362) scale(1 -1)">' + T(26, 178, 'of Tears', 64, 'start') + '</g></g>')
for i in range(6):
    b.append(f'<path d="{wob([(-4 + j*24, 181 + i*3 + .8*math.sin(j + i)) for j in range(17)], .25)}" class="u" stroke-width="{f(.9 - i*.1)}" opacity="{f(.9 - i*.12)}"/>')
# the gold tear falling into it, with rings
b.append(f'<path d="M318 120c-5 8-7 12-7 16a7 7 0 0 0 14 0c0-4-2-8-7-16z" fill="{GOLD}" stroke="{GOLD}"/>')
b.append(f'<ellipse cx="318" cy="184" rx="10" ry="2.4" stroke="{GOLD}"/><ellipse cx="318" cy="184" rx="20" ry="4.5" stroke="{GOLD}" stroke-width=".6" opacity=".6"/>')
# Alice and the Mouse swimming
b.append('<g transform="translate(250 282)"><circle r="6"/><path d="M-5 -3q5 -8 10 0" stroke-width="1.5"/><path d="M-14 5q14 -5 28 0" class="u" stroke-width=".9"/></g>')
b.append('<g transform="translate(306 294)"><path d="M-7 2q3 -8 10 -5q4 2 5 5z"/><circle cx="-3" cy="-5" r="2.2"/><path d="M8 2q9 -2 14 5" stroke-width=".8"/><path d="M-11 7q11 -4 24 0" class="u" stroke-width=".9"/></g>')
# her words grow, then shrink, as she does
for k, (line, sz) in enumerate([('“Curiouser', 30), ('and curiouser!”', 26), ('cried Alice;', 19), ('now I’m opening out', 15), ('like the largest telescope', 12), ('that ever was!', 10)]):
    y = [300, 332, 362, 388, 410, 428][k]
    b.append(T(28, y, line, sz, 'start', italic=k > 1, weight=600 if k < 2 else None))
b.append(T(28, 456, 'Goodbye, feet!', 8, 'start', 'm', italic=True))
add(2, 'Chapter II: The Pool of Tears', 'The title stands at a waterline and is mirrored below, broken by ripples; a gold tear falls in; Alice and the Mouse swim; her words grow and shrink.',
    'Alice grows nine feet tall, cries a pool, shrinks again, and swims in her own tears.', '\n'.join(b))

# ---------- III: A Caucus-Race and a Long Tale — a race in a circle, a tale set as a tail ----------
b = []
b.append(kicker(180, 36, 'Chapter III'))
b.append('<path id="op3-ring" d="M180 64a62 46 0 1 1 -0.1 0" stroke="none"/>')
b.append('<text font-size="16"><textPath href="#op3-ring" textLength="325" lengthAdjust="spacing">A CAUCUS-RACE · ROUND AND ROUND ·</textPath></text>')
b.append(f'<ellipse cx="180" cy="110" rx="46" ry="30" stroke-dasharray="2 5" class="u"/>')
# the gold thimble, the prize, in the middle
b.append(f'<path d="M171 120l3 -20q6 -5 12 0l3 20z" fill="{GOLD}" stroke="{GOLD}"/><path d="M171 120h18" stroke="currentColor" stroke-width=".8"/>')
b.append(T(180, 202, 'and a', 15, italic=True))
# the Mouse at the head of its own tale
b.append('<g transform="translate(64 232)"><path d="M0 0q8 -14 24 -8q8 4 10 12q-18 4 -34 -4z" class="uf ut"/><path d="M0 0q8 -14 24 -8q8 4 10 12q-18 4 -34 -4z"/><circle cx="6" cy="-7" r="4"/><circle cx="5" cy="-3" r=".9" fill="currentColor"/></g>')
tail = 'M98 236C190 222 320 236 318 286S120 300 96 344S250 360 270 400S150 440 180 468'
b.append(f'<path id="op3-tail" d="{tail}" stroke="none"/>')
b.append(f'<path d="{tail}" class="u" stroke-width=".6" opacity=".35"/>')
segs = [('Long Tale', 30), (' · mine is a long', 17), (' and a sad tale', 15), (' · it is a long', 13), (' tail, certainly', 11), (' · but why do you', 9), (' call it sad?', 8)]
spans = ''.join(f'<tspan font-size="{s}"{" font-weight=\"600\"" if i == 0 else ""}>{esc(t)}</tspan>' for i, (t, s) in enumerate(segs))
b.append(f'<text><textPath href="#op3-tail" dy="-4">{spans}</textPath></text>')
add(3, 'Chapter III: A Caucus-Race and a Long Tale', 'CAUCUS-RACE runs round in a circle with a gold thimble at its centre; then the words Long Tale wind down the page as a mouse’s tail, getting smaller.',
    'A race with no start and no finish where everybody wins, and a tale that is also a tail.', '\n'.join(b))

# ---------- IV: The Rabbit Sends in a Little Bill — a giant numeral bursts the little house ----------
b = []
b.append(kicker(180, 36, 'Chapter IV'))
b.append(T(180, 70, 'The Rabbit Sends in', 20, italic=True))
# the house
b.append('<path d="M86 420V230L180 160L274 230V420Z" class="uf ut" stroke="none"/>')
b.append(f'<path d="{wob([(86,420),(86,230),(180,160),(274,230),(274,420)], .5)}" stroke-width="1.6"/><path d="M60 420H300" stroke-width="1.2"/>')
b.append('<path d="M226 196V150h20v62" stroke-width="1.3"/>')
b.append(f'<rect x="128" y="380" width="30" height="8" rx="1" fill="{GOLD}" stroke="none" opacity=".0"/>')
# the brass plate W. RABBIT
b.append(f'<rect x="150" y="296" width="60" height="14" rx="2" stroke="{GOLD}" stroke-width="1.4"/>')
b.append(T(180, 306.5, 'W. RABBIT', 8, cls='g', ls=1))
# a giant IV, too big for the house, through the roof and out of the window
b.append(T(180, 410, 'IV', 230, weight=700, cls='big', extra='opacity=".14" fill="currentColor"'))
# window with an enormous arm reaching out
b.append('<rect x="236" y="246" width="30" height="34"/><path d="M266 262c20 -6 46 -4 62 6c6 4 6 10 0 10l-16 -2" stroke-width="1.4"/><path d="M312 276l10 6M318 272l8 4" stroke-width="1"/>')
# Bill shot out of the chimney, in gold, on an arc that carries the words
b.append('<path id="op4-arc" d="M236 150C250 96 300 76 330 92" stroke="none"/>')
b.append(f'<path d="M236 150C250 96 300 76 330 92" stroke-dasharray="1 5" class="u"/>')
b.append(f'<text font-size="17" font-style="italic"><textPath href="#op4-arc" startOffset="4%">a Little Bill</textPath></text>')
b.append(f'<g transform="translate(336 96) rotate(30)"><path d="M-8 0q8 -6 16 0q-8 6 -16 0zM8 0q6 0 8 4M-8 0q-6 -2 -8 2M-3 -3l-3 -5M3 -3l3 -5M-3 3l-3 5M3 3l3 5" stroke="{GOLD}" stroke-width="1.6" fill="{GOLD}"/></g>')
b.append(T(180, 450, 'There goes Bill!', 13, italic=True, cls='m'))
add(4, 'Chapter IV: The Rabbit Sends in a Little Bill', 'A huge faint numeral IV fills the White Rabbit’s little house, an arm reaches out of the window, and Bill the lizard flies out of the chimney in gold.',
    'Alice grows too big for the White Rabbit’s house, and Bill the lizard is sent down the chimney.', '\n'.join(b))

# ---------- V: Advice from a Caterpillar — smoke rings rise from the hookah and hold the title and the question ----------
# The Caterpillar-on-the-mushroom silhouette is traced from the admin's AI-assisted sketch (scripts/art/trace-caterpillar.py).
SIL = json.load(open(os.path.join(os.path.dirname(__file__), 'alice-caterpillar.json')))['d']
b = []
for cx, cy, r, op in [(124, 96, 38, .55), (196, 72, 52, .4), (150, 150, 28, .5), (136, 196, 18, .6), (124, 234, 11, .7)]:
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{f(r*.92)}" stroke-width=".7" opacity="{op}"/>')
b.append('<path d="M104 258c-8 -14 6 -18 0 -30s8 -16 2 -28" stroke-width=".6" opacity=".6"/>')
b.append(kicker(172, 66, 'Chapter V', 'start'))
b.append(T(172, 100, 'Advice from a', 25, 'start', weight=700))
b.append(T(172, 132, 'Caterpillar', 29, 'start', weight=700))
b.append(f'<path d="{SIL}" fill="currentColor" stroke="none"/>')
b.append('<circle cx="262" cy="238" r="74" stroke-width=".8"/><circle cx="266" cy="234" r="79" stroke-width=".5" opacity=".5"/>')
b.append(T(262, 214, 'Who are', 20, italic=True) + T(262, 250, 'YOU?', 34, weight=700, cls='g'))
b.append(T(262, 276, 'it asked, very slowly', 10, cls='m', italic=True))
b.append(T(242, 384, 'One side will make you', 11, 'start', 'm', italic=True) + T(242, 398, 'grow taller, and', 11, 'start', 'm', italic=True) + T(242, 412, 'the other side will', 11, 'start', 'm', italic=True) + T(242, 426, 'make you grow shorter.', 11, 'start', 'm', italic=True))
add(5, 'Chapter V: Advice from a Caterpillar', 'A black silhouette of the Caterpillar smoking a hookah on a mushroom; smoke rings rise around the title, and a big ring asks Who are YOU? with YOU in gold.',
    'A blue Caterpillar asks Alice who she is, and a mushroom with two sides.', '\n'.join(b))

# ---------- VI: Pig and Pepper — a grin without a cat; the title sneezes ----------
b = []
b.append(kicker(180, 40, 'Chapter VI'))
b.append(T(180, 104, 'Pig', 54, weight=600) + T(180, 136, 'and', 18, italic=True))
for i, ch in enumerate('Pepper'):
    b.append(T(102 + i * 31, 182 + 5 * math.sin(i * 2.1), ch, 40, rot=R.uniform(-14, 14)))
for _ in range(40):
    x, y = R.uniform(60, 300), R.uniform(150, 210)
    b.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(R.uniform(.5, 1.4))}" fill="currentColor" stroke="none" opacity=".7"/>')
# the Cheshire Cat, fading from the tail up, leaving the grin (gold)
cat = [('M84 404c-30 -10 -30 -44 -6 -50', .12), ('M100 410c6 -40 30 -60 80 -62c50 2 74 22 80 62', .2),
       ('M120 350c-6 -24 4 -44 22 -54M240 350c6 -24 -4 -44 -22 -54', .3), ('M128 300l-10 -36l30 18M232 300l10 -36l-30 18', .42),
       ('M148 296q32 -16 64 0', .5)]
for d, op in cat:
    b.append(f'<path d="{d}" opacity="{op}" stroke-dasharray="3 4"/>')
b.append(f'<path d="M136 322q44 40 88 0q-44 22 -88 0z" fill="{GOLD}" stroke="{GOLD}" stroke-width="1.2"/>')
b.append(''.join(f'<path d="M{150 + i*12} {328 + (abs(i-2.5) < 2) * 4}v5" stroke="currentColor" stroke-width=".8"/>' for i in range(6)))
b.append(T(180, 446, 'a grin without a cat', 13, italic=True, cls='m'))
add(6, 'Chapter VI: Pig and Pepper', 'PIG large, and PEPPER sneezed across the page among pepper specks; below, a cat fades away until only its gold grin is left.',
    'A Duchess, a kitchen full of pepper, a baby that turns into a pig, and the Cheshire Cat.', '\n'.join(b))

# ---------- VII: A Mad Tea-Party — the title is laid along a long table; it is always six o’clock ----------
b = []
b.append(kicker(180, 36, 'Chapter VII'))
# the clock stuck at six (gold hands)
b.append(f'<circle cx="180" cy="98" r="40" stroke-width="1.4"/><circle cx="180" cy="98" r="34" stroke-width=".6"/>')
for k in range(12):
    a = k * math.pi / 6
    b.append(f'<path d="M{f(180 + 30*math.sin(a))} {f(98 - 30*math.cos(a))}L{f(180 + 34*math.sin(a))} {f(98 - 34*math.cos(a))}" stroke-width="1"/>')
b.append(f'<path d="M180 98V72M180 98V122" stroke="{GOLD}" stroke-width="2.4"/><circle cx="180" cy="98" r="2.5" fill="{GOLD}" stroke="none"/>')
b.append(T(180, 158, 'always six o’clock', 11, italic=True, cls='m'))
# the long table in perspective
b.append('<path d="M150 200H210L330 440H30Z" class="uf ut" stroke="none"/><path d="M150 200H210L330 440H30Z" stroke-width="1.4"/>')
# letters as place settings: A MAD TEA-PARTY, near = large
letters = 'A MAD TEA-PARTY'
rows = [l for l in letters if l != ' ']
n = len(rows)
for i, ch in enumerate(rows):
    t = i / (n - 1)
    y = 214 + (1 - t) ** 1.25 * 0 + t * 0  # placeholder
for i, ch in enumerate(rows):
    t = (i + .5) / n          # far (top) to near (bottom)
    y = 210 + 222 * t ** 1.35
    half = 30 + 120 * (y - 200) / 240
    side = -1 if i % 2 == 0 else 1
    x = 180 + side * half * .62
    s = 8 + 26 * (y - 200) / 240
    b.append(f'<ellipse cx="{f(x)}" cy="{f(y + s*.18)}" rx="{f(s*.62)}" ry="{f(s*.16)}" stroke-width=".7" opacity=".6"/>')
    b.append(T(x, y, ch, s, weight=600 if ch not in '-' else None))
b.append(T(180, 470, '“No room! No room!”', 13, italic=True, cls='m'))
add(7, 'Chapter VII: A Mad Tea-Party', 'A clock with gold hands stuck at six; the letters of A MAD TEA-PARTY sit at places down both sides of a long table drawn in perspective.',
    'The Hatter, the March Hare and the Dormouse, at a tea that never ends because it is always six o’clock.', '\n'.join(b))

# ---------- VIII: The Queen’s Croquet-Ground — the page is a playing card ----------
b = []
b.append('<rect x="22" y="14" width="316" height="452" rx="18" stroke-width="1.6"/><rect x="34" y="26" width="292" height="428" rx="12" stroke-width=".6"/>')
heart = lambda x, y, s, extra='': f'<path d="M{f(x)} {f(y + s*.35)}c{f(-s*.5)} {f(-s*.45)} {f(-s*.1)} {f(-s*.9)} {f(0)} {f(-s*.45)}c{f(s*.1)} {f(-s*.45)} {f(s*.5)} {f(0)} 0 {f(s*.45)}z" {extra}/>'
b.append(T(46, 52, 'VIII', 15, 'start', weight=600) + heart(56, 70, 14, 'class="uf" stroke="none"'))
b.append(f'<g transform="rotate(180 180 240)">' + T(46, 52, 'VIII', 15, 'start', weight=600) + heart(56, 70, 14, 'class="uf" stroke="none"') + '</g>')
# the crown in gold
b.append(f'<path d="M158 112l-6 -26l16 14l12 -22l12 22l16 -14l-6 26z" stroke="{GOLD}" fill="{GOLD}" fill-opacity=".25" stroke-width="1.5"/>')
b.append(T(180, 150, 'The Queen’s', 30, italic=True))
b.append(T(180, 188, 'Croquet-Ground', 34, weight=600, fit=250))
# a soldier bent into a hoop, a flamingo mallet, a hedgehog ball
b.append('<rect x="132" y="258" width="44" height="58" rx="3" class="uf ut" stroke="none"/><path d="M132 340V262q22 -28 44 0V340" stroke-width="1.4"/>')
b.append(heart(154, 280, 9, 'class="uf" stroke="none"') + '<path d="M128 340h8M172 340h8"/>')
b.append('<path d="M232 230c-10 0 -12 14 -4 16c8 2 6 18 -2 26l-30 64" class="u" stroke-width="1.6"/><circle cx="234" cy="226" r="3"/><path d="M237 226l6 3" stroke-width="1.4"/>')
b.append(f'<g transform="translate(198 348)"><path d="M-12 0q12 -16 24 0z"/>{"".join(f"<path d=\"M{f(-10 + i*4)} {f(-3 - (i%2)*2)}l{f(-2 + i*.5)} -5\" stroke-width=\".8\"/>" for i in range(6))}</g>')
b.append(T(180, 404, '“Off with her head!”', 14, italic=True, cls='m'))
add(8, 'Chapter VIII: The Queen’s Croquet-Ground', 'The whole page is a playing card, VIII of hearts: a gold crown over the title, a card-soldier bent into a hoop, a flamingo for a mallet and a hedgehog for a ball.',
    'Croquet with flamingos and hedgehogs, gardeners painting roses red, and a Queen who wants every head off.', '\n'.join(b))

# ---------- IX: The Mock Turtle’s Story — a copybook of the sea-school lessons ----------
b = []
b.append(kicker(180, 36, 'Chapter IX'))
b.append(T(180, 80, 'The Mock Turtle’s', 26, italic=True) + T(180, 118, 'Story', 40, weight=600))
for i in range(9):
    b.append(f'<path d="M48 {158 + i*24}H312" class="u" stroke-width=".5" opacity=".55"/>')
b.append('<path d="M66 148V376" class="u" stroke-width=".7" opacity=".6"/>')
b.append(T(76, 176, 'Lessons at the school in the sea:', 11, 'start', 'm', italic=True))
pairs = [('Reading', 'Reeling'), ('Writing', 'Writhing'), ('Addition', 'Ambition'), ('Subtraction', 'Distraction'),
         ('Multiplication', 'Uglification'), ('Division', 'Derision'), ('Drawing', 'Drawling')]
for i, (a, m) in enumerate(pairs):
    y = 200 + i * 24
    b.append(T(76, y, a, 12, 'start', 'm', extra='opacity=".55"'))
    b.append(f'<path d="M74 {y-4}h{f(len(a)*6.6)}" stroke-width=".9"/>')
    b.append(T(196, y, m, 15, 'start', italic=True, weight=600 if i < 2 else None))
# waves and the Mock Turtle's gold tear
for k in range(3):
    y = 410 + k * 14
    b.append(f'<path d="M20 {y}' + ''.join(f'q12 -9 24 0' for _ in range(14)) + f'" class="u" stroke-width="1" opacity="{f(.8 - k*.25)}"/>')
b.append(f'<path d="M300 380c-4 7 -6 11 -6 14a6 6 0 0 0 12 0c0 -3 -2 -7 -6 -14z" fill="{GOLD}" stroke="{GOLD}"/>')
add(9, 'Chapter IX: The Mock Turtle’s Story', 'A ruled copybook: Reading, Writing, Addition and the rest are struck out and replaced by Reeling, Writhing, Ambition, Distraction, Uglification, Derision; waves below and one gold tear.',
    'The Duchess turns sweet, and the sobbing Mock Turtle tells of his school in the sea.', '\n'.join(b))

# ---------- X: The Lobster Quadrille — the letters dance in two lines ----------
b = []
b.append(kicker(180, 36, 'Chapter X'))
b.append(T(180, 78, 'The', 20, italic=True))
row1, row2 = 'LOBSTER', 'QUADRILLE'
for i, ch in enumerate(row1):
    x = 60 + i * 40
    b.append(T(x, 136 + (8 if i % 2 else 0), ch, 34, weight=600, rot=-6 if i % 2 else 6))
for i, ch in enumerate(row2):
    x = 40 + i * 35
    b.append(T(x, 262 - (8 if i % 2 else 0), ch, 31, weight=600, rot=6 if i % 2 else -6))
# the figures of the dance: advance twice, set to partners
for i in range(7):
    x = 60 + i * 40
    b.append(f'<path d="M{x} {152}q{f(10 if i%2 else -10)} 36 0 {72}" class="u" stroke-dasharray="2 4" stroke-width=".9"/><path d="M{x-3} 219l3 5l3 -5" class="u" stroke-width=".9"/>')
b.append(T(180, 200, 'advance twice · set to partners', 10, cls='m', italic=True))
# the lobsters flung out to sea
b.append('<path id="op10-throw" d="M40 330C120 270 250 270 330 360" stroke="none"/>')
b.append('<path d="M40 330C120 270 250 270 330 360" stroke-dasharray="1 5" class="u"/>')
b.append('<text font-size="13" font-style="italic"><textPath href="#op10-throw" startOffset="10%">“Throw the lobsters as far out to sea as you can!”</textPath></text>')
b.append(f'<g transform="translate(330 366) rotate(60)"><path d="M0 -10q6 4 0 20q-6 -16 0 -20zM0 10l-5 6h10z M-2 -8l-6 -10M2 -8l6 -10" fill="{GOLD}" stroke="{GOLD}" stroke-width="1.3"/></g>')
for k in range(3):
    y = 400 + k * 16
    b.append(f'<path d="M10 {y}' + ''.join('q15 -10 30 0' for _ in range(12)) + f'" class="u" opacity="{f(.8 - k*.25)}"/>')
b.append(T(180, 470, 'Will you, won’t you, will you join the dance?', 11.5, italic=True, cls='m'))
add(10, 'Chapter X: The Lobster Quadrille', 'The letters of LOBSTER and QUADRILLE face each other in two dancing lines with dotted dance steps between them; a gold lobster is flung far out over the waves.',
    'The Gryphon and the Mock Turtle dance the Lobster Quadrille and sing on the sea-shore.', '\n'.join(b))

# ---------- XI: Who Stole the Tarts? — the title is a question mark; the dot is the plate ----------
b = []
b.append(kicker(180, 36, 'Chapter XI'))
q = 'M108 140C108 60 268 56 268 136C268 196 184 196 184 262V300'
b.append(f'<path d="{q}" stroke-width="26" opacity=".08"/>')
b.append(f'<path id="op11-q" d="{q}" stroke="none"/>')
b.append(f'<text font-size="27" font-weight="600"><textPath href="#op11-q" startOffset="2%">Who Stole the Tarts</textPath></text>')
# the dot of the question mark: a plate of tarts, one missing (gold ring)
b.append('<ellipse cx="184" cy="352" rx="44" ry="16" stroke-width="1.4"/><ellipse cx="184" cy="350" rx="34" ry="11" stroke-width=".6"/>')
for x, y in [(166, 346), (184, 342), (202, 348)]:
    b.append(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4.5" class="uf"/><ellipse cx="{x}" cy="{y}" rx="9" ry="4.5"/>')
b.append(f'<ellipse cx="186" cy="356" rx="9" ry="4.5" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="2 2"/>')
# twelve jurors, each with a slate, in the jury-box
b.append('<path d="M40 404H320V446H40Z" stroke-width="1.2"/>')
for i in range(12):
    x = 52 + i * 23
    b.append(f'<circle cx="{x}" cy="{396 - (i%3)}" r="5" stroke-width=".9"/><rect x="{x-6}" y="410" width="12" height="9" rx="1" stroke-width=".8"/>')
b.append(T(180, 470, 'twelve jurors, each with a slate', 11, italic=True, cls='m'))
add(11, 'Chapter XI: Who Stole the Tarts?', 'The title curls into a big question mark whose dot is a plate of tarts with one tart missing, ringed in gold; twelve jurors with slates sit below.',
    'The Knave of Hearts on trial, a jury of animals writing on slates, and the Hatter as a nervous witness.', '\n'.join(b))

# ---------- XII: Alice’s Evidence — the letters fly up as a pack of cards and fall as leaves ----------
b = []
b.append(kicker(180, 466, 'Chapter XII'))
word = 'ALICE’S EVIDENCE'
k = 0
for i, ch in enumerate(word):
    if ch == ' ':
        continue
    t = k / 14
    x = 36 + 290 * t + R.uniform(-6, 6)
    y = 330 - 250 * t ** 1.3 + R.uniform(-8, 8) - (24 if k >= 7 else 0) * 0
    rot = R.uniform(-12, 12) + 70 * t * (1 if k % 2 else -1)
    s = 1.05 - t * .3
    b.append(f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({f(s)})"><rect x="-13" y="-18" width="26" height="36" rx="3" class="ut uf" stroke="none"/><rect x="-13" y="-18" width="26" height="36" rx="3" stroke-width="1"/>'
             + T(0, 8, ch, 20, weight=600) + '</g>')
    k += 1
for x, y, r in [(60, 120, 20), (300, 330, -25), (140, 70, 50)]:
    b.append(f'<g transform="translate({x} {y}) rotate({r})" opacity=".45"><rect x="-10" y="-14" width="20" height="28" rx="2.5" stroke-width=".8"/></g>')
# leaves falling: the cards turn back into leaves as she wakes; one leaf in gold
for i, (x, y, r) in enumerate([(70, 410, -30), (118, 438, 20), (248, 420, 60), (296, 400, -10), (190, 432, 40)]):
    col = f'fill="{GOLD}" stroke="{GOLD}"' if i == 2 else 'class="uf ut"'
    b.append(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 -12q10 6 0 24q-10 -18 0 -24z" {col}/><path d="M0 -10v20" stroke-width=".6"/></g>')
b.append(T(180, 380, '“You’re nothing but a pack of cards!”', 13, italic=True, cls='m'))
add(12, 'Chapter XII: Alice’s Evidence', 'The letters of ALICE’S EVIDENCE fly up the page in a whirl of playing cards; at the foot they fall as leaves, one of them gold.',
    'Alice grows at the trial, the cards fly at her, and she wakes on the bank with leaves on her face.', '\n'.join(b))

with open(os.path.join(OUT, '..', 'openers.json'), 'w') as fh:
    json.dump({'about': 'Chapter openers (our own drawings): scripts/art/alice-openers.py', 'openers': openers}, fh, ensure_ascii=False, indent=2)
    fh.write('\n')
print(len(openers), 'openers written')
