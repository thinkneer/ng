"""Drawings for Class 12 English Core, Lost Spring (CLAUDE.md §4c).
python3 scripts/art/lost-spring.py <out folder> writes load, hut, people, beats, garbage, seemapuri, shoes, canister, wrist,
circle, dream, seasons and promise .svg. Shared helpers come from last-lesson.py."""
import importlib, math, os, sys
from shapely.geometry import Polygon
from ink import f, hatch

ll = importlib.import_module('last-lesson')
GOLD, SLATE, svg, p, tint, t, g = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g
INK = '#1d1b16'
DASH = ' stroke-dasharray="4 4"'


def disc(x, y, r, w=1.3, fill='none', op=None, col='currentColor'):
    o = f' fill-opacity="{op}"' if op is not None else ''
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{o} stroke="{col}" stroke-width="{w}"/>'


# ---- motifs, each about 100 wide and 80 high, standing on y = 80 ----

def bag():
    """A thin plastic bag, light enough to lift in the wind."""
    s = tint('M14 76C4 58 10 36 24 28L20 10Q26 4 31 12L33 25H49L51 12Q57 4 62 10L58 28C72 38 76 60 66 76Q40 84 14 76Z', .16, 1.5)
    return s + p('M28 32C24 46 22 58 26 70M52 33C56 46 58 58 54 70M40 30C39 40 41 52 40 62', .8) + p('M24 52l8-3l5 5M48 60l7-4', .8)


def can():
    """A steel milk canister with its owner's tag."""
    s = p('M20 32Q20 24 30 22V14H54V22Q64 24 64 32V76Q42 83 20 76Z', 1.8, 'currentColor', .62)
    s += p('M27 13Q42 6 57 13V18Q42 23 27 18Z', 1.5, 'currentColor', .9) + p('M22 30C4 34 2 60 20 62M62 30C80 34 82 60 64 62', 2.2)
    s += p('M20 40Q42 46 64 40M20 68Q42 74 64 68', 1)
    return s


def tag(x, y, a, b, w=52):
    s = p(f'M{x} {y}h{w}v30h-{w}l-9-15Z', 1.2, GOLD, 1) + f'<circle cx="{x}" cy="{y + 15}" r="2.4"/>'
    return s + t(x + w / 2 + 1, y + 13, a, 11, col=INK) + t(x + w / 2 + 1, y + 25, b, 11, col=INK)


def wheel():
    """Steering wheel and spanner."""
    s = disc(40, 42, 31, 5) + disc(40, 42, 8, 1.4, 'currentColor', .85)
    s += p('M11 38Q28 34 33 39M69 38Q52 34 47 39M40 50V72', 4)
    return s + g(86, 40, 1, p('M-5 38V-12C-14-17-15-30-6-36V-24L0-20L6-24V-36C15-30 14-17 5-12V38Q0 43-5 38Z', 1.3, GOLD, 1))


def tongs():
    """Tongs closing a ring of soft glass over a flame."""
    s = p('M46 74C38 66 41 58 46 50C51 58 54 66 46 74Z', 1.2, GOLD, 1) + p('M34 78H58L55 82H37Z', 1.2, 'currentColor', .8)
    s += f'<ellipse cx="46" cy="34" rx="21" ry="10" fill="none" stroke="currentColor" stroke-width="3.6" class="u"/>'
    return s + p('M66 32L104 14M66 36L106 24M106 24q6-5-2-10', 2.4)


def arm():
    """A thin wrist wearing bangles, palm open and empty."""
    s = tint('M34 82C36 66 34 56 30 48C24 44 16 34 12 27Q15 22 19 26L30 37L25 11Q29 6 32 11L38 31L38 4Q42 0 45 4L46 31L52 8Q56 5 58 10L53 34C56 40 54 46 52 52C50 60 52 70 54 82Z', .2, 1.4)
    for i, y in enumerate((58, 64, 70, 76)):
        s += f'<ellipse cx="43" cy="{y}" rx="13.500" ry="4" fill="none" stroke="{GOLD if i % 2 else "currentColor"}" stroke-width="2.4"/>'
    return s


def chain():
    """Bangles linked into a chain: a lineage nobody has broken."""
    s = ''
    for i in range(5):
        s += f'<ellipse cx="{12 + i * 21}" cy="{40 + (3 if i % 2 else -3)}" rx="15" ry="{13 if i % 2 else 11}" fill="none" stroke="{GOLD if i == 4 else "currentColor"}" stroke-width="3.4"/>'
    return s


def veil():
    """The bahu's veil and the stove she keeps."""
    s = tint('M20 80C16 50 24 14 48 8C68 6 78 24 78 42C80 58 86 70 90 80Z', .3, 1.6)
    s += p('M78 38C70 36 62 40 60 48C58 60 66 72 70 80', 1.3) + p('M48 8C40 28 34 54 36 80M58 10C50 32 47 56 50 80', .8)
    return s + p('M20 80C16 50 24 14 48 8C68 6 78 24 78 42', 2.4, col=GOLD)


def shoe(hole=False):
    s = tint('M4 62C4 48 8 38 14 34C22 40 30 38 36 30C46 42 58 50 78 52C88 54 92 60 92 66H4Z', .22, 1.6)
    s += p('M2 66H94V74Q48 80 2 74Z', 1.4, 'currentColor', .75)
    for x, y in ((38, 38), (45, 44), (53, 48)):
        s += p(f'M{x} {y}l-8 7', 1.6)
    s += p('M14 34C18 48 16 56 12 64', 1)
    if hole:
        s += p('M70 53q5-5 11 1q4 4 0 8q-7 3-11-1q-3-4 0-8Z', 2, SLATE) + disc(76, 57, 11, 2, col=GOLD)
    return s


def house(k=1):
    """A half-built hut: broken wall, thatch, wobbly door."""
    s = p('M8 38V80H72V38', 1.6) + tint('M0 40L36 14L80 40Z', .4, 1.5) + p('M12 38l8-12M24 38l10-19M38 38l4-20M52 38l-2-14M64 38l-6-9', .8)
    return s + p('M30 80V52L45 50V80', 1.4) + p('M54 52h10M58 58h12M52 64h9M60 70h11', .9)


def garage(sign=True):
    s = p('M4 80V28H92V80', 1.8) + tint('M0 28H96V20H0Z', .5, 1.4) + p('M14 80V40H82V80M14 47H82M14 54H82', 1.1)
    s += tint('M24 74V67Q30 65 34 58H58Q62 65 74 67V74Z', .55, 1.3) + disc(35, 75, 5, 1.6, 'currentColor') + disc(63, 75, 5, 1.6, 'currentColor')
    if sign:
        s += p('M20 0H76V18H20Z', 1.3, GOLD, 1) + t(48, 13.5, 'garage', 12, col=INK)
    return s


def plane(col='currentColor'):
    return p('M0 0L26-4Q32-5 33-2Q32 1 26 1L18 2L8 11L4 11L10 3L2 4L-3 8L-6 8L-3 1L-7-5L-4-5Z', 1, col, .55)


def walker():
    """A small child bent under a load, walking right; feet at y = 60."""
    s = p('M14 32C10 20 20 6 34 2C42 0 46 6 43 12C38 18 34 24 34 34Z', 1.4, 'currentColor', .85)
    s += disc(52, 8, 8, 1.3, 'currentColor', .85)
    s += p('M20 32C24 42 14 48 6 58L0 60', 5) + p('M29 32C40 38 36 48 42 58L49 59', 5)
    return s + p('M38 10C46 20 40 26 30 22', 3.4)


def coil(x, y, n, col, rx=16):
    s = ''
    for i in range(n):
        s += f'<ellipse cx="{x}" cy="{y - i * 4}" rx="{rx}" ry="5" fill="none" stroke="{col}" stroke-width="2.2"/>'
    return s


# ---- note figures ----

def load():
    """What the child carries: one bundle from home, six from the circle."""
    s = p('M6 226H334', 1.6)
    rows = ('politicians', 'bureaucrats', 'keepers of law', 'policemen', 'middlemen', 'sahukars')
    y = 12
    for i, n in enumerate(rows):
        w = (92, 100, 108, 112, 116, 120)[i]
        x = 78 - w / 2 + (3 if i % 2 else -2)
        s += tint(f'M{x + 5} {y}H{x + w - 5}Q{x + w + 2} {y + 9} {x + w - 5} {y + 19}H{x + 5}Q{x - 2} {y + 9} {x + 5} {y}Z', .3, 1.2)
        s += t(x + w / 2, y + 13.6, n, 12)
        y += 20
    s += p('M14 134Q8 148 16 162Q76 170 140 162Q148 148 142 134Z', 1.6, 'currentColor', .8)
    s += f'<text x="78" y="153" font-size="12.500" text-anchor="middle" fill="var(--bg, #fff)" font-weight="700">caste and karam</text>'
    s += g(70, 166, 1, walker())
    s += p('M150 214H222M222 214l-9-4M222 214l-9 4', 1.6, extra='')
    s += g(236, 146, 1, garage())
    s += g(268, 38, 1.1, plane()) + p('M182 58Q222 50 258 40', 1, extra=DASH)
    return svg(340, 236, 'A small child bent under seven bundles walks towards a garage; the lowest bundle is caste and karam, the six above are the links of the vicious circle; a plane flies far off', s)


def hut():
    """A bangle maker's hutment cut open, and the daylight outside."""
    s = p('M6 206H334', 1.6)
    s += p('M22 74H226V206H22Z', 1.8, SLATE) + tint('M8 76L124 22L240 76Z', .4, 1.8)
    s += hatch(Polygon([(14, 75), (124, 25), (124, 75)]), 60, 5, .5)
    grey = '#a9a498'
    # elder and child at the lamps
    for x, k in ((66, 1.12), (148, .86)):
        q = p('M-20 60C-24 34-16 18-4 14C10 14 20 26 22 40L38 44L36 50L16 48L14 60Z', 0, grey, 1) + f'<circle cx="4" cy="2" r="11" fill="{grey}"/>'
        s += g(x, 206 - 60 * k, k, q)
    for x in (112, 188):
        s += p(f'M{x} 178C{x - 8} 170 {x - 5} 162 {x} 154C{x + 5} 162 {x + 8} 170 {x} 178Z', 0, GOLD, 1) + p(f'M{x - 10} 182H{x + 10}L{x + 6} 188H{x - 6}ZM{x} 188V206', 1.4, grey, 1, grey)
        s += f'<ellipse cx="{x}" cy="146" rx="9" ry="4" fill="none" stroke="#f3efe4" stroke-width="2"/>'
    s += p('M106 170L103 146M180 172L179 147', 1.6, col='#f3efe4')
    # the dust of polishing
    for i in range(34):
        s += f'<circle cx="{f(34 + (i * 23.7) % 46)}" cy="{f(88 + (i * 14.3) % 38)}" r="1.1" fill="#f3efe4"/>'
    # daylight and the yard
    s += disc(296, 44, 14, 1.6, GOLD, 1, GOLD)
    for a in range(0, 360, 45):
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        s += p(f'M{f(296 + 19 * c)} {f(44 + 19 * d)}L{f(296 + 27 * c)} {f(44 + 27 * d)}', 1.6, col=GOLD)
    s += coil(262, 200, 6, '#4d8a5a') + coil(298, 200, 8, '#3f63a8') + coil(280, 178, 5, '#c2577e') + coil(320, 200, 4, GOLD, 12)
    return svg(340, 214, 'A bangle maker’s dark hut cut open: an elder and a child bend over oil lamps, glass dust hangs in the air, no window; outside, sunlight and mounds of coloured bangles', s)


def people():
    s = ''
    cells = ((14, 14, lambda: g(-8, 14, .82, bag()) + g(60, 24, .7, can()), 'Saheb'), (126, 14, lambda: g(4, 14, .86, wheel()), 'Mukesh'),
             (234, 14, lambda: g(-4, 14, .9, tongs()), 'Savita'), (22, 138, lambda: g(8, 6, .98, arm()), 'the old woman'),
             (122, 138, lambda: g(0, 12, .9, chain()), 'grandmother'), (234, 138, lambda: g(2, 14, .86, veil()), 'the bahu'))
    for x, y, fn, name in cells:
        s += f'<g transform="translate({x} {y})">{fn()}</g>' + t(x + 46, y + 106, name, 13, extra=' font-weight="700"')
    return svg(340, 252, 'Six people by their things: bag and canister, steering wheel and spanner, tongs and a glass ring, a wrist with bangles, a chain of linked bangles, a veil', s)


def beats():
    """The report in six beats, one motif at a time."""
    items = (('garbage is gold', g(8, 12, .8, bag()) + disc(82, 60, 11, 1.4, GOLD, 1) + f'<text x="82" y="65" font-size="13" text-anchor="middle" fill="{INK}">₹</text>'),
             ('bare feet', g(6, 24, .9, shoe(True))), ('the tea stall', g(20, 14, .8, can())),
             ('Firozabad', g(12, 14, .8, tongs())), ('bangles', g(18, 8, .86, arm())), ('the circle', g(12, 12, .84, house()) + p('M46 6A42 40 0 1 1 45 6', 1.6, extra=DASH)))
    s = ''
    for i, (n, d) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 8 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{d}</g>' + t(x + 46, y + 104, f'{i + 1}. {n}', 12.5, extra=' font-weight="700"') + '</g>'
    return svg(340, 238, 'Lost Spring in six beats: garbage, a shoe with a hole, a canister, tongs and glass, a wrist with bangles, a hut in a ring', s)


# ---- card pictures ----

def garbage():
    s = tint('M24 164C40 132 70 126 88 108C104 94 134 94 152 110C172 126 204 134 218 164Z', .3, 1.8)
    s += p('M70 146l16-9l9 12l-15 9ZM150 134h18v14h-18ZM104 128l6-16h8l6 16v18h-20ZM180 156q8-12 18 0ZM46 156l12-8M132 154l14 6', 1.2, 'currentColor', .14)
    s += p('M84 100Q70 84 62 76', 1.2, extra=DASH) + p('M150 100Q166 84 176 76', 1.2, extra=DASH)
    # bread and roof
    s += p('M22 40L52 20L82 40M29 38V66H75V38', 2) + f'<ellipse cx="52" cy="58" rx="16" ry="5" class="uf" fill="currentColor" fill-opacity=".45" stroke="currentColor" stroke-width="1.200"/>' + p('M46 50q-4-4 0-8M56 50q-4-4 0-8', 1)
    s += disc(186, 46, 20, 1.8, GOLD, 1) + f'<text x="186" y="53" font-size="20" text-anchor="middle" fill="{INK}">₹</text>'
    for a in range(20, 380, 45):
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        s += p(f'M{f(186 + 25 * c)} {f(46 + 25 * d)}L{f(186 + 32 * c)} {f(46 + 32 * d)}', 1.5, col=GOLD)
    s += t(52, 90, 'elders', 13, 'end') + t(236, 94, 'children', 13, 'end')
    return svg(240, 172, 'One heap of garbage seen two ways: bread and a roof for the elders, a shining rupee for the children', s)


def seemapuri():
    s = p('M8 104H120', 1.4)
    for x, y, w in ((10, 44, 18), (30, 24, 20), (52, 52, 16), (70, 34, 22), (94, 58, 20)):
        s += tint(f'M{x} {y}h{w}V104h-{w}Z', .16, 1.1)
        for yy in range(y + 8, 98, 10):
            s += p(f'M{x + 5} {yy}h3M{x + w - 8} {yy}h3', 1.6)
    s += p('M8 160H232', 1.6)
    s += p('M112 160V112L216 106V160', 1.8, 'currentColor', .06) + tint('M102 114C130 96 192 90 228 102L224 110C190 104 134 108 106 122Z', .55, 1.6)
    s += p('M148 160V124L172 122V160', 1.4) + p('M118 124l10-2M190 118l12 1M186 134l16 1M120 140l14-1M190 150l12 1', 1)
    s += disc(150, 96, 8, 2.6) + p('M184 92l12-3l3 7l-13 3Z', 1.3, 'currentColor', .7)
    s += p('M44 160V138Q52 132 60 138V160ZM66 160V142Q73 137 80 142V160Z', 1.4, 'currentColor', .3) + p('M46 138q6-10 12 0M68 142q5-9 10 0', 1.3)
    s += p('M126 74H150M126 74l6-4M126 74l6 4M150 74l-6-4M150 74l-6 4', 1.6, col=GOLD) + t(160, 70, 'near on the map,', 12, 'start') + t(160, 84, 'far in life', 12, 'start')
    return svg(258, 168, 'City towers close behind a mud hut with a tarpaulin roof held down by a tyre; water stands in cans', s)


def foot(x, y, a):
    return f'<g transform="translate({x} {y}) rotate({a})" fill-opacity=".5"><ellipse cx="0" cy="0" rx="9" ry="5"/><circle cx="12" cy="-4" r="2.200"/><circle cx="14" cy="0" r="1.900"/><circle cx="13" cy="4" r="1.600"/></g>'


def shoes():
    s = ''.join(foot(x, y, a) for x, y, a in ((18, 142, -14), (38, 156, -14), (56, 130, -14), (78, 144, -14)))
    s += g(112, 26, 1.06, shoe(), 1) + g(106, 76, 1.18, shoe(True))
    return svg(240, 156, 'Bare footprints lead to a discarded pair of tennis shoes, one with a hole', s, 22)


def canister():
    s = p('M120 152V34M96 158H144L138 150H102Z', 3) + p('M42 30L198 62', 3.4) + disc(120, 46, 4.5, 1.4, GOLD, 1)
    s += p('M42 30V42M198 62V74', 1.5)
    s += g(8, 38, .84, bag()) + g(160, 68, .92, can()) + tag(176, 96, 'the', 'owner', 40)
    s += t(42, 124, 'his own', 13)
    return svg(240, 168, 'On a balance a plastic bag marked his own rises, and a steel canister tagged the owner sinks', s)


def wrist():
    s = g(14, 8, 1.9, arm())
    s += f'<ellipse cx="180" cy="112" rx="46" ry="16" class="uf" fill="currentColor" fill-opacity=".18" stroke="currentColor" stroke-width="1.800"/><ellipse cx="180" cy="110" rx="30" ry="9" fill="none" stroke="currentColor" stroke-width="1.100"/>'
    s += t(180, 148, 'an empty plate', 13)
    return svg(240, 170, 'A thin wrist with bright bangles beside an empty plate', s)


def circle():
    cx, cy, rx, ry = 150, 104, 92, 72
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="currentColor" stroke-width="2" class="u"/>'
    names = ('sahukars', 'middlemen', 'policemen', 'keepers of law', 'bureaucrats', 'politicians')
    for i, n in enumerate(names):
        a = math.radians(-90 + i * 60)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        w = len(n) * 6.7 + 16
        s += p(f'M{f(x - w / 2)} {f(y - 10)}h{f(w)}v20h{f(-w)}Z', 1.2, 'var(--bg, #fff)', 1) + tint(f'M{f(x - w / 2)} {f(y - 10)}h{f(w)}v20h{f(-w)}Z', .3, 1.2)
        s += t(x, y + 4.2, n, 12)
    s += g(108, 58, 1, house())
    return svg(300, 208, 'A half-built hut ringed by sahukars, middlemen, policemen, keepers of law, bureaucrats and politicians', s)


def dream():
    s = p('M6 160H234', 1.6) + g(8, 80, .98, house()) + g(140, 82, .96, garage())
    s += p('M92 152h6M104 150h6M116 152h6M128 150h6', 2.6, col=GOLD)
    s += g(178, 26, .8, plane()) + p('M60 66Q110 40 168 28', 1, extra=DASH)
    s += t(60, 26, 'few airplanes', 12) + t(110, 138, 'on foot', 12)
    return svg(244, 168, 'A hut, a walked road and a garage close by; a plane far off in the corner of the sky', s)


def tree(x, crown):
    s = p(f'M{x} 128C{x - 1} 112 {x + 1} 100 {x} 84M{x} 104L{x - 11} 86M{x} 98L{x + 11} 80M{x} 88L{x - 6} 70M{x} 88L{x + 5} 68', 2)
    return s + crown


def seasons():
    s = ''
    for i, n in enumerate(('winter', 'spring', 'summer', 'autumn')):
        x = 6 + i * 62
        s += p(f'M{x} 40h56v96h-56Z', 1.6 if i != 1 else 2.2, col=GOLD if i == 1 else 'currentColor', extra=DASH if i == 1 else '') + t(x + 28, 154, n, 13, extra=' font-weight="700"' if i == 1 else '')
    s += tree(34, '')
    s += tree(158, tint('M138 92C132 74 142 58 158 58C176 58 184 76 178 90C174 102 144 104 138 92Z', .5, 1.2))
    fall = ''.join(tint(f'M{x} {y}q5-5 9 0q-4 5-9 0Z', .6, .8) for x, y in ((204, 72), (222, 66), (210, 90), (226, 104), (202, 118), (214, 126)))
    s += tree(220, fall) + t(96, 96, '?', 30, col=GOLD)
    return svg(254, 132, 'Four seasons in four frames; the frame for spring is empty', s, 30)


def promise():
    s = p('M8 156H232', 1.6)
    s += p('M66 156V84H200V156M56 86L133 50L210 86M120 156V122H146V156M82 98h20v18h-20ZM164 98h20v18h-20Z', 1.6, extra=DASH)
    s += p('M22 96H74V126H22Z', 1.4, GOLD, 1) + p('M30 126V156M66 126V156', 2.2) + t(48, 109, 'school', 12, col=INK) + t(48, 121, 'ready?', 12, col=INK)
    s += p('M24 156', 0) + ll.head(104, 128, 6.4, op=.7)
    return svg(240, 124, 'A school drawn only in dotted lines, a board asking whether it is ready, and a boy waiting', s, 42)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (load, hut, people, beats, garbage, seemapuri, shoes, canister, wrist, circle, dream, seasons, promise):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
