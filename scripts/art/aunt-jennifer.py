"""Drawings for Class 12 English Core, Aunt Jennifer's Tigers (CLAUDE.md §4c).
python3 scripts/art/aunt-jennifer.py <out folder> writes verbs, beats, images, panel, three, ring, shown, ringed, ending, bars and owner .svg.
Shared helpers come from last-lesson.py, lost-spring.py, indigo.py, pancakes.py and keeping-quiet.py."""
import importlib, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
kq = importlib.import_module('keeping-quiet')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND, BG, oval, CREAM, GREY, person, coin = ig.BOLD, ig.HAND, pc.BG, pc.oval, kq.CREAM, kq.GREY, kq.person, ig.coin

# Syllables in each line, counted by us (flut-ter-ing and i-vo-ry said in three).
SYLL = (11, 11, 10, 10, 12, 12, 10, 11, 11, 10, 10, 10)


def tiger(k=1, flip=1, col=GOLD):
    """A tiger walking to the right, feet on y = 0, about 132 wide and 66 high."""
    far = p('M-30-26C-28-16-22-12-26-4L-30 0H-19C-15-8-14-16-14-24ZM34-28C34-18 44-14 46-4L43 0H54C55-10 52-22 50-32Z', 1.5, col, .75, INK)
    tail = p('M-44-46C-60-46-64-34-61-22C-59-14-67-10-72-15', 6.6, col=INK) + p('M-44-46C-60-46-64-34-61-22C-59-14-67-10-72-15', 4, col=col)
    body = p('M-46-48C-34-56-18-52-4-50C10-49 20-56 34-57C38-62 44-66 50-66L52-72C57-73 60-70 60-66C68-65 74-60 76-54L80-50C81-46 78-43 73-43C68-39 61-38 56-38C52-32 48-30 44-28'
             'C42-18 32-14 30-4L33 0H21C18-6 22-18 20-25C6-21-10-22-22-24C-26-18-38-16-40-6L-37 0H-49C-51-10-47-18-50-26C-54-34-52-44-46-48Z', 1.8, col, 1, INK)
    s = p('M-38-51C-35-44-36-38-39-33M-28-52C-25-44-26-38-29-32M-17-51C-14-43-15-36-18-31M-6-50C-3-43-4-36-7-30M5-50C8-43 7-36 4-30M16-53C20-45 19-37 15-31M28-56C32-48 31-40 27-33', 2.7, col=INK)
    s += p('M-48-20l8 2M-49-12l8 1M22-18l9 2M21-10l8 1M41-60C43-54 42-48 39-44M48-46C52-42 56-41 60-42', 2, col=INK)
    s += disc(64, -56.5, 1.7, 0, INK, 1) + p('M73-47C70-45 67-45 65-47M80-50L75-51', 1.4, col=INK) + p('M56-62l5-1M55-57l4 0', 1.6, col=INK)
    return f'<g transform="scale({k * flip:g} {k:g})">{tail}{far}{body}{s}</g>'


def hand(k=1, ring=True, w=1.9):
    """The back of a hand, fingers up, wrist at (0, 44); the ring is on the third finger."""
    d = 'M-13 44V24C-23 16-30 6-33-4C-34-11-27-13-24-7L-17 4V-27C-17-34-8-34-8-27V-8V-37C-8-44 1-44 1-37V-8V-32C1-39 10-39 10-32V-6V-21C10-28 19-28 19-21V10C19 20 16 24 14 28V44Z'
    s = p(d, 0, BG, 1) + tint(d, .38, w)
    s += p('M-15-14h5M-6-20h5M3-26h5M12-11h5M-10 14C-4 10 4 10 10 13', 1)
    if ring:
        s += p('M-.6-18H11.6V-10H-.6Z', 1.3, GOLD, 1, INK)
    return f'<g transform="scale({k:g})">{s}</g>'


def tree(k=1):
    """Feet at (0, 0), about 78 high, in leaf."""
    s = p('M-3 0C-1-14-2-26-4-36H5C3-26 3-14 6 0Z', 1.4, SLATE, 1, GREY)
    return f'<g transform="scale({k:g})">{s}{tint("M-4-32C-28-26-36-46-22-56C-24-74 0-84 8-72C28-76 36-58 26-48C32-34 14-26-4-32Z", .5, 1.6)}</g>'


def leaves(x0, x1, y, n=9):
    s, dx = '', (x1 - x0) / n
    for i in range(n):
        x = x0 + dx * (i + .5)
        s += tint(f'M{f(x)} {y}C{f(x - 9)} {y - 6} {f(x - 9)} {y - 16} {f(x - 5)} {y - 22}C{f(x - 1)} {y - 15} {f(x + 1)} {y - 8} {f(x)} {y}Z', .55, 0)
        s += tint(f'M{f(x)} {y}C{f(x + 2)} {y - 10} {f(x + 6)} {y - 14} {f(x + 11)} {y - 15}C{f(x + 10)} {y - 8} {f(x + 6)} {y - 2} {f(x)} {y}Z', .4, 0)
    return s


def frame(x, y, w, h, b=6):
    """An embroidery panel in its wooden frame."""
    return p(f'M{x} {y}H{x + w}V{y + h}H{x}Z', 0, 'currentColor', .16, extra=' class="uf"') + p(f'M{x} {y}H{x + w}V{y + h}H{x}Z', b, col=SLATE) + p(f'M{x - b / 2} {y - b / 2}H{x + w + b / 2}V{y + h + b / 2}H{x - b / 2}Z', 1.1, col=GREY)


def needle(x1, y1, x2, y2, w=3.6):
    return p(f'M{x1} {y1}L{x2} {y2}', w + 2, col=INK) + p(f'M{x1} {y1}L{x2} {y2}', w, col=CREAM)


# ---- motifs, 100 wide and 80 high ----

def m_tiger():
    return p('M2 74H98', 1.6) + g(48, 74, .68, tiger())


def m_men():
    return p('M2 78H98', 1.6) + g(80, 78, .84, tree()) + person(68, 78, .44, .85) + person(92, 78, .44, .85) + g(30, 78, .43, tiger())


def m_needle():
    s = g(38, 40, .92, hand(ring=False)) + needle(56, 66, 92, 22)
    return s + p('M92 22C100 34 84 44 92 54S88 72 78 74', 2, col=GOLD) + p('M4 26l6 3M2 38h7M4 50l6-3', 1.8)


def m_ring():
    return p('M50 76C28 76 14 62 14 44S28 12 50 12S86 26 86 44S72 76 50 76ZM50 66C66 66 76 56 76 44S66 22 50 22S24 32 24 44S34 66 50 66Z', 1.8, GOLD, 1, INK, ' fill-rule="evenodd"') + p('M20 36C24 24 34 18 44 17', 2, col=CREAM)


def m_still():
    """Two hands laid one on the other, the ring still on."""
    s = f'<g transform="translate(40 44) rotate(82)">{hand(.95, False)}</g>'
    return p('M2 74H98', 1.6) + s + f'<g transform="translate(58 50) rotate(-82)">{hand(.95)}</g>'


def m_panel():
    return frame(8, 12, 84, 60, 5) + leaves(12, 88, 68, 7) + g(48, 64, .5, tiger())


# ---- figures ----

def grid(items, label, steps, k=.94, dx=109, x0=14, h=236, size=12):
    s = ''
    for i, (fn, n) in enumerate(items):
        x, y = x0 + (i % 3) * dx, 10 + (i // 3) * 118
        c = g(x, y, k, fn()) + t(x + 50 * k, y + 80 * k + 18, f'{i + 1}. {n}' if steps else n, size, extra=BOLD)
        s += f'<g data-step="{i + 1}">{c}</g>' if steps else c
    return svg(340, h, label, s, 4)


def beats():
    return grid(((m_tiger, 'they prance'), (m_men, 'no fear'), (m_needle, 'the needle'), (m_ring, 'the band'), (m_still, 'still ringed'), (m_panel, 'they go on')),
                'Six moments: a tiger prancing, a tiger walking past men beneath a tree, a hand with a needle, a wedding band, two still hands with the ring on, the tiger in its panel', True)


def images():
    return grid(((m_tiger, 'the tigers'), (m_panel, 'the panel'), (m_men, 'the men'), (m_needle, 'ivory needle'), (m_ring, 'wedding band'), (m_still, 'her hands')),
                'Six images: the tiger, the embroidered panel, the men beneath the tree, the ivory needle, the wedding band, the ringed hands', False)


def panel():
    """The scene she stitches."""
    s = frame(10, 12, 320, 164, 9) + leaves(18, 322, 168, 15)
    s += g(262, 156, 1.45, tree()) + person(236, 158, .72, .9) + person(292, 158, .72, .9)
    s += g(74, 82, .74, tiger()) + g(112, 158, 1.02, tiger())
    return svg(340, 182, 'An embroidered panel: two golden tigers walk through a green world, past two men standing beneath a tree', s, 4)


def three():
    """Three tigers of English poetry."""
    s, w = '', 106
    for i, (a, b) in enumerate((('Blake', 'burning'), ('Norris', 'locked up'), ('Rich', 'stitched'))):
        x = 6 + i * 111
        if i == 0:
            s += p(f'M{x} 10h{w}v84h-{w}Z', 1.6, SLATE, 1, GREY) + ''.join(p(f'M{x + a_} 94V{b_}', 3, col=GREY) for a_, b_ in ((10, 16), (28, 22), (80, 14), (97, 24)))
            s += p(f'M{x + 53} 14C{x + 75} 30 {x + 101} 36 {x + 97} 62C{x + 95} 84 {x + 75} 92 {x + 53} 92C{x + 27} 92 {x + 9} 82 {x + 9} 60C{x + 9} 40 {x + 35} 34 {x + 53} 14Z', 0, GOLD, .3) + g(x + 51, 84, .66, tiger())
        elif i == 1:
            s += p(f'M{x} 10h{w}v84h-{w}Z', 1.6, 'currentColor', .1) + g(x + 51, 88, .66, tiger()) + ''.join(p(f'M{x + 9 + 14.6 * j:.1f} 10V94', 3.4) for j in range(7))
        else:
            s += frame(x + 2, 12, w - 4, 80, 5) + leaves(x + 6, x + w - 6, 88, 8) + g(x + 51, 84, .66, tiger())
        s += t(x + w / 2, 114, a, 14, extra=BOLD) + t(x + w / 2, 131, b, 14, extra=HAND)
    return svg(340, 132, 'Three tigers: Blake’s burns in the night forest, Norris’s is locked behind bars, Rich’s is stitched into a panel', s, 6)


def verbs():
    """Who does what: only one verb is hers, and it is the thread that makes the tigers."""
    s = frame(14, 14, 312, 92, 7) + leaves(20, 320, 101, 15) + g(152, 97, .9, tiger())
    for x, y, w in ((52, 42, 'prance'), (46, 76, 'pace'), (269, 42, 'do not fear'), (284, 76, 'go on')):
        W = len(w) * 7 + 12
        s += p(f'M{x - W / 2:g} {y - 13}h{W}v18h-{W}Z', 1.2, CREAM, 1, INK) + t(x, y + .5, w, 13, col=INK, extra=BOLD)
    s += p('M214 250C270 236 292 206 258 186C222 168 176 196 170 158C168 144 186 128 170 106', 4, col=INK) + p('M214 250C270 236 292 206 258 186C222 168 176 196 170 158C168 144 186 128 170 106', 2.4, col=GOLD)
    s += needle(176, 290, 214, 250, 4)
    s += g(150, 268, 1.35, hand())
    s += t(186, 160, 'she made', 16, 'start', extra=BOLD)
    for x, y, a, b in ((62, 176, 'her fingers', 'struggle'), (62, 244, 'the band', 'sits heavily'), (62, 312, 'her hands', 'will lie'), (282, 286, 'ordeals', 'master her')):
        s += t(x, y, a, 13.5, extra=BOLD) + t(x, y + 17, b, 14, extra=HAND)
    s += p('M106 184L126 212M104 248L148 250M106 306L128 306M240 292L186 312', 1.2, col=GREY, extra=DASH)
    return svg(340, 338, 'Above, the tigers in their panel with four verbs of their own: prance, do not fear, pace, go on. Below, a ringed hand: her fingers struggle, the band sits heavily, her hands will lie, ordeals master her. One golden thread, marked she made, runs from her needle up to the tigers', s, 4)


def ring():
    """What a ring weighs on the scales, and in the poem."""
    s = t(82, 18, 'on the scales', 14, extra=HAND) + t(258, 18, 'in the poem', 14, extra=HAND) + p('M170 10V172', 1, col=GREY)
    s += p('M82 156V44M52 158H112', 3.4) + p('M32 50H132', 3.4) + disc(82, 46, 4, 1.4, 'currentColor', 1)
    for x in (32, 132):
        s += p(f'M{x} 50L{x - 20} 104M{x} 50L{x + 20} 104', 1.3) + tint(f'M{x - 25} 104H{x + 25}Q{x} 122 {x - 25} 104Z', .5, 1.6)
    s += disc(32, 94, 9, 4.6, col=INK) + disc(32, 94, 9, 2.8, col=GOLD) + disc(132, 95, 9, 1.4, CREAM, 1, INK) + t(132, 99.5, '₹1', 11, col=INK, extra=BOLD)
    s += t(82, 178, 'about 3 grams', 13.5, extra=BOLD)
    s += f'<g transform="translate(252 134) rotate(101)">{hand(1.12, False)}</g>'
    s += g(208, 34, 1.0, m_ring()) + p('M196 48v26M191 68l5 7l5-7M320 48v26M315 68l5 7l5-7', 2, col=GREY) + t(258, 178, 'a massive weight', 13.5, extra=BOLD)
    return svg(340, 182, 'Left: on a balance a wedding ring is matched by a one-rupee coin, about three grams. Right: a ring as big as a wheel presses a hand down', s, 2)


def shown():
    """How much of each person the poem lets us see."""
    s = ''
    d = 'M-34 150V96C-34 74-26 66-10 64V56C-22 50-26 38-24 26C-20 4 20 4 24 26C26 38 22 50 10 56V64C26 66 34 74 34 96V150'
    for x, n in ((84, 'Aunt Jennifer'), (256, 'Uncle')):
        s += g(x, 10, 1, p(d, 1.8, 'currentColor', .05, GREY, DASH)) + t(x, 192, n, 14.5, extra=BOLD)
    s += f'<g transform="translate(62 128) rotate(38)">{hand(.72)}</g><g transform="translate(110 128) scale(-1 1) rotate(38)">{hand(.72, False)}</g>'
    s += disc(256, 122, 13, 7, col=INK) + disc(256, 122, 13, 4.8, col=GOLD)
    s += t(84, 210, 'only her hands', 14, extra=HAND) + t(256, 210, 'only his ring', 14, extra=HAND)
    return svg(340, 214, 'Two people in dotted outline. Of Aunt Jennifer the poem shows only the hands; of Uncle, only the ring', s, 2)


def ringed():
    s = ''
    for i, (a, b) in enumerate((('wearing it', 'the ring stays on'), ('ringed round', 'shut in by ordeals'), ('marked', 'the print remains'))):
        x = 57 + i * 113
        if i == 0:
            s += g(x, 56, .98, hand())
        elif i == 1:
            s += oval(x, 88, 40, 11, 2.4, 'currentColor', .1) + person(x, 88, 1.05, .6)
            s += ''.join(p(f'M{f(x + dx)} {f(88 + dy)}v-{h}', 3) for dx, dy, h in ((-40, 0, 50), (-28, -8, 50), (28, -8, 50), (40, 0, 50), (-30, 7, 50), (30, 7, 50), (-13, 10, 50), (13, 10, 50)))
            s += oval(x, 40, 40, 11, 3.6, col=GOLD)
        else:
            s += tint(f'M{x - 15} 102V28C{x - 15} 4 {x + 15} 4 {x + 15} 28V102Z', .3, 1.9) + p(f'M{x - 6} 18C{x - 4} 12 {x + 4} 12 {x + 6} 18V26H{x - 6}Z', 1.2, CREAM, 1, INK)
            s += p(f'M{x - 15} 62Q{x} 69 {x + 15} 62V74Q{x} 81 {x - 15} 74Z', 0, 'currentColor', .55) + p(f'M{x - 15} 62Q{x} 69 {x + 15} 62M{x - 15} 74Q{x} 81 {x + 15} 74', 1.5)
        s += t(x, 124, f'{i + 1}. {a}', 13, extra=BOLD) + t(x, 141, b, 12.5, extra=HAND)
    return svg(340, 144, 'Three meanings of ringed: the ring still on the finger, a figure shut inside a ring of bars, the mark a ring leaves on a finger', s, 4)


def ending():
    """One stanza, two endings."""
    s = p('M170 8V150', 1, col=GREY)
    s += p('M8 124H160', 1.6) + g(84, 78, 1.35, f'<g transform="translate(-50 -44)">{m_still()[len(p("M2 74H98", 1.6)):]}</g>')
    s += frame(188, 26, 140, 94, 6) + leaves(193, 323, 115, 9) + g(256, 110, .84, tiger())
    s += t(84, 146, 'still ringed', 14, extra=BOLD) + t(258, 146, 'proud and unafraid', 14, extra=BOLD)
    return svg(340, 150, 'One stanza, two endings: on the left two still hands with the ring on; on the right the tigers prancing on in their panel', s, 4)


def bars():
    """Syllables in the twelve lines, as we count them."""
    s, y = '', 18
    names = ('the tigers', 'her hands', 'what lasts')
    for i, n in enumerate(SYLL):
        if i % 4 == 0:
            y += 10
            s += t(6, y + 28, names[i // 4], 13, 'start', extra=BOLD)
        hot = i in (4, 5)
        s += ''.join(p(f'M{102 + j * 17.4:.1f} {y}h14.6v13h-14.6Z', 1, GOLD if hot else 'currentColor', 1 if hot else .42, INK if hot else 'currentColor', '' if hot else ' class="uf"') for j in range(n))
        s += t(324, y + 11, n, 13, 'middle', extra=BOLD if hot else '')
        y += 18
    s += p(f'M273.6 8V{y + 2}', 1.4, extra=DASH) + t(268, 16, 'ten', 13, 'end', extra=HAND)
    return svg(340, y + 6, 'Twelve bars, one for each line, divided into syllables. The longest, twelve each, are the two needle lines; the last three lines have ten each', s, 2)


def owner():
    """Whose is it? The law before and after."""
    s = p('M170 8V146', 1, col=GREY)
    for x, y0, who, op in ((84, 'before 1870', 'his', .85), (256, 'after 1870', 'hers', .35)):
        s += t(x, 20, y0, 14, extra=HAND) + frame(x - 46, 34, 92, 62, 5) + leaves(x - 42, x + 42, 92, 7) + g(x - 3, 88, .54, tiger())
        s += p(f'M{x + 20} 96L{x + 26} 108', 1.4) + p(f'M{x + 8} 108H{x + 52}V130H{x + 8}L{x + 1} 119Z', 1.4, CREAM, 1, INK) + t(x + 31, 124, who, 14, col=INK, extra=BOLD)
    return svg(340, 142, 'The same embroidered panel with an owner’s tag. Before 1870 the tag says his; after 1870 it says hers', s, 4)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (verbs, beats, images, panel, three, ring, shown, ringed, ending, bars, owner):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
