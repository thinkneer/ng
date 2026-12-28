"""Drawings for Class 12 English Core, On the Face of It (CLAUDE.md §4c).
python3 scripts/art/face-of-it.py <out folder> writes shut, echo, garden, people, beats, wants and sounds .svg,
and the single motifs used on cards as m_<name>.svg. Shared helpers come from enemy.py and ice-core.py."""
import importlib, os, sys

en = importlib.import_module('enemy')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = en.GOLD, en.SLATE, en.svg, en.p, en.tint, en.t, en.g, en.disc, en.DASH, en.INK
BOLD, HAND, CREAM, GREY, WOOD, person, oval, grid, lying, UF = en.BOLD, en.HAND, en.CREAM, en.GREY, en.WOOD, en.person, en.oval, en.grid, en.lying, en.UF


def boy(k=1, flip=1, pose='run', col=GOLD):
    """Derry, feet at (0, 0), about 40 high."""
    edge = INK if col == GOLD else 'currentColor'
    if pose == 'run':
        limbs = 'M0-26L-3-13M-3-13L8-7L6 0M-3-13L-8-6L-17-7M0-24L10-19L15-24M0-24L-9-20L-13-14'
    elif pose == 'kneel':
        limbs = 'M0-24L-3-9M-3-9L7-8L6 0M-3-9L-4 0L-14 0M0-21L10-14L16-9M0-21L9-11L14-5'
    else:
        limbs = 'M0-27V-13M0-13L-4 0M0-13L4 0M0-24L-7-15M0-24L7-15'
    s = p(limbs, 6, col=edge) + p(limbs, 3.6, col=col) + disc(1.5 if pose != 'stand' else 0, -33, 6, 1.5, col, 1, edge)
    return f'<g transform="scale({k * flip:g} {k:g})">{s}</g>'


def apples(pts, r=3.6):
    return ''.join(disc(x, y, r, 1.1, GOLD, 1, INK) for x, y in pts)


def tree(k=1):
    """The crab-apple tree, foot at (0, 0), about 78 high."""
    s = p('M-4 0C-1-14-2-24-5-36H6C3-24 3-14 7 0Z', 1.5, WOOD, 1, INK) + tint('M-6-30C-30-22-38-42-24-52C-28-72-4-82 6-72C26-80 38-60 28-48C36-32 14-22-6-30Z', .5, 1.7)
    return f'<g transform="scale({k:g})">{s}{apples(((-20, -42), (-10, -60), (8, -46), (22, -56), (3, -66), (20, -38)))}</g>'


def ladder(k=1, rungs=6):
    """Foot at (0, 0), straight up, 70 high."""
    s = p('M-7 0V-70M7 0V-70', 3, col=WOOD) + p(''.join(f'M-7 {-8 - i * 11}H7' for i in range(rungs)), 2.4, col=WOOD)
    return f'<g transform="scale({k:g})">{s}</g>'


def gate(open_=True, k=1):
    """Two posts 44 apart and a gate; foot of the left post at (0, 0)."""
    s = p('M-4 0V-40H4V0ZM40 0V-40H48V0Z', 1.5, SLATE, 1, GREY)
    if open_:
        s += p('M4-34L26-41V3L4-3ZM4-20L26-25M4-11L26-11M11-36V-1M18-38V1', 2.4, col=GOLD)
    else:
        s += p('M4-34H40M4-6H40' + ''.join(f'M{x}-38V0' for x in (10, 18, 26, 34)), 2.4)
    return f'<g transform="scale({k:g})">{s}</g>'


def wall(x0, x1, y, h=34):
    s = p(f'M{x0} {y}V{y - h}H{x1}V{y}Z', 1.6, GREY, .55)
    rows = [y - h + i * 11 for i in range(1, h // 11 + 1) if y - h + i * 11 < y - 2]
    s += p(''.join(f'M{x0} {r}H{x1}' for r in rows), 1.1)
    return s + p(''.join(f'M{x} {r}v-11' for i, r in enumerate(rows) for x in range(x0 + (10 if i % 2 else 20), x1 - 3, 20)), 1.1)


def hive(k=1):
    """A straw hive, foot at (0, 0), 34 high."""
    s = p('M-18 0C-20-22-10-34 0-34S20-22 18 0Z', 1.7, GOLD, 1, INK) + p('M-18-9H18M-16-18H16M-11-27H11', 1.3, col=INK) + p('M-4 0V-5Q0-10 4-5V0Z', 0, INK, 1)
    return f'<g transform="scale({k:g})">{s}</g>'


def note(x, y, k=1):
    return g(x, y, k, p('M0 0V-15L9-18V-3', 2) + oval(-3, 0, 3.6, 2.8, 1, 'currentColor', 1) + oval(6, -3, 3.6, 2.8, 1, 'currentColor', 1))


def bee(x, y, k=1):
    return g(x, y, k, oval(-1, -5, 3, 4.5, 1, CREAM, 1, INK) + oval(4, -5, 3, 4.5, 1, CREAM, 1, INK) + oval(0, 0, 7, 4.4, 1.2, GOLD, 1, INK) + p('M-2-4V4M2-4V4', 1.4, col=INK))


def weed(x, y, h=26, gold=False):
    top = ''.join(p(f'M{x} {y - h}l{a} {b}', 2.2, col=GOLD if gold else 'currentColor') for a, b in ((-6, -6), (0, -9), (6, -6), (-8, 1), (8, 1)))
    return p(f'M{x} {y}V{y - h}M{x} {y - 6}l-8-7M{x} {y - 10}l8-7', 2) + top


def sunflower(x, y, h=40, k=1):
    s = p(f'M0 0C-3-{h * .5:g} 2-{h * .7:g} 0-{h}M0-12Q-12-14-14-22Q-3-22 0-12M0-20Q10-22 13-30Q3-30 0-20', 2.2)
    s += ''.join(f'<g transform="translate(0 {-h}) rotate({i * 36})">{p("M0-4Q-4-10 0-14Q4-10 0-4Z", 1, GOLD, 1, INK)}</g>' for i in range(10)) + disc(0, -h, 5, 1.3, SLATE, 1, INK)
    return g(x, y, k, s)


# ---- motifs, 100 wide and 80 high ----

def m_wall():
    """Derry on top of a wall; the gate beside it stands open."""
    s = p('M0 78H100', 1.8) + wall(2, 50, 78, 38) + g(54, 78, .9, gate())
    return s + p('M27 30L25 44L12 46L10 56M25 44L36 48L38 58M27 32L16 38M27 32L38 38', 6, col=INK) + p('M27 30L25 44L12 46L10 56M25 44L36 48L38 58M27 32L16 38M27 32L38 38', 3.6, col=GOLD) + disc(29, 22, 6.4, 1.5, GOLD, 1, INK)


def m_face():
    """Half a face, and a world to look at."""
    s = p('M50 8C28 8 20 24 22 42C24 62 36 76 50 76Z', 1.8, CREAM, 1, INK) + p('M50 8C72 8 80 24 78 42C76 62 64 76 50 76Z', 1.8, GREY, .75)
    s += p('M58 22q9 5 6 12t6 12M66 18q8 8 5 16M56 48q8 2 10 9M62 60q6-2 8-8', 1.8, col=INK)
    s += p('M29 36Q36 30 43 36Q36 41 29 36Z', 1.5, '#fff', 1, INK) + disc(36, 36, 2.6, 0, INK, 1) + p('M57 37Q64 32 70 38', 1.9, col=INK) + p('M28 28Q35 23 43 27', 2.2, col=INK)
    return s + p('M50 38L45 52H50M38 62Q46 59 56 62', 1.8, col=INK)


def m_weeds():
    s = p('M2 76H98', 1.8) + weed(16, 76, 30) + weed(36, 76, 38) + weed(56, 76, 28) + sunflower(82, 76, 46, 1)
    return s + t(35, 18, '?', 20, extra=BOLD)


def m_bees():
    return p('M2 78H98', 1.6) + g(26, 78, 1.15, hive()) + bee(52, 40, 1.1) + bee(66, 60) + note(76, 34, 1.15) + note(90, 62) + note(58, 20, .9)


def m_room():
    """The frightened man in bed, and the picture on its way down."""
    s = p('M4 4H96V78H4Z', 1.8, 'currentColor', .1, extra=UF) + p('M12 60V76M86 60V76M10 64H88', 3.4, col=WOOD) + p('M28 64V54Q56 46 86 56V64Z', 1.6, 'currentColor', .5, extra=UF)
    s += oval(22, 56, 11, 6, 1.4, CREAM, 1, INK) + disc(23, 49, 6.5, 1.5, CREAM, 1, INK)
    s += '<g transform="rotate(20 28 26)">' + p('M14 14H44V36H14Z', 3.4, CREAM, 1, GOLD) + p('M18 33L26 22L32 29L36 25L41 33Z', 0, 'currentColor', .55, extra=UF) + '</g>' + p('M46 8l3-3M40 6v-1M52 14h4', 1.8)
    return s + p('M64 12H86V44H64Z', 1.6, SLATE, 1, GREY) + disc(69, 29, 2, 0, GOLD, 1) + p('M62 20H88M62 36H88', 2.6, col=GREY)


def m_ladder():
    """The ladder falls back, apples in the air."""
    s = p('M0 78H100', 1.8) + g(28, 78, .92, tree()) + f'<g transform="translate(52 75) rotate(48)">{ladder(.72)}</g>' + apples(((48, 30), (56, 46), (50, 70), (90, 74), (76, 72)))
    return s + p('M58 14Q78 12 90 24M90 24l-9-1M90 24l0-9', 2)


def m_kneel():
    """A boy kneeling beside an old man in the grass."""
    s = p('M0 78H100', 1.8) + g(68, 77, .72, lying(1, 'currentColor', .5)) + g(15, 77, 1.1, boy(1, 1, 'kneel'))
    return s + p('M46 78l-3-9M52 78l1-8M88 78l3-8M8 78l-3-8', 1.6) + apples(((36, 74.4), (97, 75)), 3.2)


def m_file():
    """A filing box of names and particulars."""
    s = p('M22 26H62V10H34L22 22Z', 1.5, CREAM, 1, INK) + p('M32 30H76V16H46L32 26Z', 1.5, CREAM, 1, INK) + p('M50 23H70M42 28H70', 1.4, col=INK)
    return s + p('M12 34H88L84 76H16Z', 1.9, WOOD, 1, INK) + p('M32 46H68V60H32Z', 1.5, CREAM, 1, INK) + p('M38 53H62', 2.4, col=INK) + p('M44 68H56', 3, col=INK)


def m_friend():
    """An old man on a bench, a boy beside him."""
    s = p('M4 78H96', 1.8) + p('M14 56H86M18 56V78M82 56V78', 4, col=WOOD)
    old = 'M36 30L36 54L52 55L53 76'
    s += p(old, 7.5) + p('M36 54L49 58V76', 4.4, col=GREY) + disc(36, 20, 7.5, 1.6, 'currentColor', .75) + p('M36 34L50 44', 4.4)
    young = 'M70 36L70 54L60 56L60 74M70 40L58 45'
    return s + p(young, 6.4, col=INK) + p(young, 3.8, col=GOLD) + disc(70, 28, 6.4, 1.5, GOLD, 1, INK)


def m_door():
    """The house door slams behind him."""
    s = p('M22 6H70V78H22Z', 1.9, 'currentColor', .35, extra=UF) + p('M28 12H64V78H28Z', 1.7, SLATE, 1, GREY) + p('M34 19H58V40H34ZM34 47H58V70H34Z', 1.3, col=GREY) + disc(59, 44, 2.6, 1, GOLD, 1, INK)
    return s + p('M78 26l12-7M80 42h14M78 58l12 7M14 26L4 19M12 42H2M14 58L4 65', 2.6) + p('M10 78H90', 2)


def m_window():
    """A window with no curtains, open to the wind."""
    s = p('M20 8H80V72H20Z', 1.8, CREAM, 1, INK) + p('M50 8V72M20 40H80', 3, col=SLATE) + p('M20 8H80V72H20Z', 4, col=SLATE) + disc(66, 24, 7, 1.2, GOLD, 1, INK)
    return s + p('M4 26q8-6 16 0t16 0M2 56q8-6 16 0t16 0t14 0', 2.2)


def m_ear():
    """An ear stopped by a finger."""
    s = p('M52 8C32 8 26 22 28 36C29 48 36 52 36 64C37 76 52 78 57 67C59 60 57 56 65 48C78 34 74 8 52 8Z', 1.9, CREAM, 1, INK) + p('M38 34C36 20 48 15 56 20C66 26 60 38 54 42', 1.9, col=INK)
    return s + p('M98 30L60 33Q50 34 50 40T60 46L98 46Z', 1.8, 'currentColor', .5, extra=UF) + p('M54 37q3-1 4 1', 1.2) + p('M16 26L6 20M14 40H2M16 54L6 60', 2.4, col=GREY)


def m_world():
    s = disc(50, 41, 32, 1.9, CREAM, 1, INK) + tint('M36 14C50 10 56 18 48 24C44 30 34 28 32 36C24 38 20 30 24 24C28 18 32 16 36 14ZM56 32C68 28 80 34 80 44C76 58 66 66 60 64C58 54 50 50 52 42C52 36 54 34 56 32ZM30 48C38 46 42 54 38 60C34 66 28 58 26 54Z', .6, 1.3)
    return s + p('M50 3V-2M86 14l4-4M14 14l-4-4M90 41h6M4 41h6', 2.4, col=GOLD)


def m_opens():
    """His own hand on the gate."""
    return p('M0 78H100', 1.8) + g(38, 76, 1.15, gate()) + g(16, 78, 1.1, boy(1, 1, 'run'))


def m_burn():
    """Acid burns once from outside; hatred burns within."""
    s = person(50, 78, 1.3, .3) + p('M50 60C40 58 39 48 45 42C45 47 48 47 49 43C49 38 47 36 50 31C57 37 61 44 60 51C59 57 55 60 50 60Z', 1.4, GOLD, 1, INK)
    s += p('M84 12H94V20L98 28V44H80V28L84 20Z', 1.6, CREAM, 1, INK) + p('M80 32H98V44H80Z', 0, GREY, .8) + p('M83 10H95', 3, col=INK)
    return s + p('M8 40l10 4M6 56h11M10 70l9-3', 1.8, col=GREY)


# ---- figures ----

def shut():
    """Five things shut, five things open; the last gate is opened by Derry."""
    s = t(84, 14, 'shut', 14, extra=BOLD) + t(262, 14, 'open', 14, extra=BOLD)
    rows = ((m_wall, 'Wall', 'climbed', lambda: p('M6 78H96', 1.8) + g(24, 76, 1.5, gate()), 'Gate', 'always open'),
            (m_ear, 'Ears', 'after one whisper', m_bees, 'Bees', 'listen: they sing'),
            (m_room, 'Room', 'killed in his bed', m_world, 'World', 'to be looked at'),
            (m_file, 'File', 'names first', m_friend, 'Friend', 'no name needed'),
            (m_door, 'Door', 'slams at home', m_opens, 'Gate', 'his own hand'))
    for i, (a, h1, b1, c, h2, b2) in enumerate(rows):
        y = 24 + i * 62
        last = i == 4
        s += p(f'M4 {y}H172V{y + 54}H4Z', 0, 'currentColor', .1, extra=UF) + p(f'M182 {y}H350V{y + 54}H182Z', 1.8 if last else 0, GOLD, .2, GOLD)
        s += g(8, y + 5, .56, a()) + t(70, y + 24, h1, 14.5, 'start', extra=BOLD) + t(70, y + 42, b1, 12, 'start')
        s += g(186, y + 5, .56, c()) + t(248, y + 24, h2, 14.5, 'start', extra=BOLD) + t(248, y + 42, b2, 12, 'start')
    return svg(354, 332, 'Two columns. Shut: the wall, the ears, the locked room, the file, the slammed door. Open: the gate, the bees, the world, a friend, and the gate again, opened by Derry', s)


def bubble(x, y, w, h, side, fill, a, b=''):
    tip = f'M{x + 8} {y}H{x + w - 8}Q{x + w} {y} {x + w} {y + 8}V{y + h - 8}Q{x + w} {y + h} {x + w - 8} {y + h}H{x + 8}Q{x} {y + h} {x} {y + h - 8}V{y + 8}Q{x} {y} {x + 8} {y}Z'
    s = p(tip, 1.6, fill, 1, INK)
    if b:
        return s + t(x + w / 2, y + h / 2 - 4, a, 13, col=INK, extra=HAND) + t(x + w / 2, y + h / 2 + 13, b, 13, col=INK, extra=HAND)
    return s + t(x + w / 2, y + h / 2 + 4.5, a, 13, col=INK, extra=HAND)


def echo():
    """Mr Lamb's words in the garden, Derry's at home."""
    s = t(84, 14, 'Mr Lamb, in the garden', 13, extra=BOLD) + t(272, 14, 'Derry, afterwards', 13, extra=BOLD)
    rows = (('What are you', 'afraid of?', 'What are you', 'afraid of?'), ('So you believe', 'everything you hear?', 'You shouldn’t believe', 'all you hear.'), ('Watching. Listening.', 'Thinking.', 'Listen and look …', 'think about.'),
            ('The world’s there', 'to be looked at.', 'And I want', 'the world.'), ('They never do', 'come back.', 'I came back.', 'I did.'))
    for i, (a, b, c, d) in enumerate(rows):
        y = 24 + i * 54
        s += bubble(4, y, 158, 44, 0, CREAM, a, b) + p(f'M168 {y + 22}H186M186 {y + 22}l-6-5M186 {y + 22}l-6 5', 2.4, col=GOLD if i < 4 else GREY, extra='' if i < 4 else DASH) + bubble(194, y, 158, 44, 1, GOLD, c, d)
    return svg(356, 294, 'Five lines of Mr Lamb’s beside five of Derry’s: afraid, believe what you hear, listen, the world, coming back', s)


def garden():
    """The garden with everything that means something."""
    s = p('M0 176H360', 2) + p('M0 176H360V196H0Z', 0, 'currentColor', .18, extra=UF)
    s += wall(4, 66, 176, 44) + g(72, 174, 1.05, gate())
    s += p('M210 176V104H300V176Z', 1.8, CREAM, 1, INK) + p('M202 106L255 70L308 106Z', 1.8, SLATE, 1, GREY)
    s += ''.join(p(f'M{x} {y}h22v20h-22Z', 1.6, GOLD, .85, INK) + p(f'M{x + 11} {y}v20M{x} {y + 10}h22', 1.3, col=INK) for x, y in ((218, 114), (270, 114), (218, 146))) + p('M262 176V146H282V176Z', 1.5, SLATE, 1, INK)
    s += g(160, 176, 1.28, tree()) + f'<g transform="translate(184 176) rotate(-14)">{ladder(1.12, 6)}</g>' + apples(((136, 173), (146, 174), (170, 173)))
    s += weed(318, 176, 24) + weed(332, 176, 32) + weed(346, 176, 26)
    return svg(360, 136, 'Mr Lamb’s garden from the side: the wall Derry climbs, the open gate, the crab-apple tree with a ladder, the house with uncurtained windows, the weeds at the far end', s, 60)


def people():
    s = p('M0 128H340', 1.8)
    s += g(8, 50, 1, m_wall()) + t(58, 150, 'Derry, 14', 14, extra=BOLD)
    s += p('M170 52L166 86M166 86L158 126', 9) + p('M166 86L180 104', 9) + p('M180 104V112', 9) + p('M180 110V127H190', 5.5, col=GOLD) + p('M173 112H187', 4, col=GOLD) + disc(172, 38, 11, 1.8, 'currentColor', .8) + p('M168 60L190 76L206 70', 5) + p('M206 60V127', 3.6, col=WOOD)
    s += t(178, 150, 'Mr Lamb', 14, extra=BOLD) + g(242, 48, 1, m_door()) + t(290, 150, 'the mother', 14, extra=BOLD)
    return svg(344, 142, 'Derry on a wall beside an open gate, Mr Lamb with a tin leg and a stick, the mother as a shut door', s, 16)


def beats():
    return grid(((m_wall, 'the wall'), (m_weeds, 'the weeds'), (m_room, 'the room'), (m_opens, 'the promise'), (m_door, 'the door'), (m_kneel, 'the fall')),
                'Six beats: a boy on a wall beside an open gate, weeds and a sunflower, a picture falling on a man in bed, a boy at the gate, a slammed door, a boy kneeling beside a fallen man', True)


def wants():
    """Every speech of Derry's in the first two scenes, and the ones in which he says what he wants."""
    # Speech numbers (of 97) with "I want(ed)" about his own wish in Scene One: the 7th and the 89th, twice in the 89th.
    s = t(4, 16, 'Scene One: 97 speeches, I want 3 times', 13, 'start', extra=BOLD)
    for i in range(97):
        x, y, hit = 4 + (i % 33) * 10.2, 24 + (i // 33) * 20, i in WANT1
        s += p(f'M{x:.1f} {y}h7.4v14h-7.4Z', 1.2 if hit else 0, GOLD if hit else 'currentColor', 1 if hit else .28, INK, '' if hit else UF)
    s += t(4, 106, 'Scene Two: 7 speeches, I want 6 times', 13, 'start', extra=BOLD)
    for i in range(7):
        hit = i in WANT2
        s += p(f'M{4 + i * 24} 114h20v26h-20Z', 1.4 if hit else 0, GOLD if hit else 'currentColor', 1 if hit else .28, INK, '' if hit else UF)
        if hit:
            s += t(14 + i * 24, 132, str(WANT2[i]), 14, col=INK, extra=BOLD)
    s += t(180, 132, 'the last: the world', 13, 'start', extra=HAND)
    return svg(344, 148, 'Derry’s speeches as bars. In Scene One 2 of 97 speeches hold the words I want, three times in all; in Scene Two 4 of 7 hold them, six times in all', s)


WANT1, WANT2 = (6, 88), {1: 1, 3: 1, 5: 1, 6: 3}


def half():
    """Half a face beside a whole world."""
    return svg(214, 82, 'Half a clear face and half a scarred one, beside a whole globe', g(2, 0, 1, m_face()) + g(110, 0, 1, m_world()))


def sounds():
    """Scene Three as a listener gets it: bars of loudness and one word for each sound."""
    items = (('apples', 12), ('creak', 20), ('crash', 44), ('thump', 26), ('silence', 0), ('gate', 16), ('his voice', 26), ('silence', 0), ('he runs', 18), ('I came back', 14), ('he weeps', 9))
    s, y0 = '', 16
    for i, (w, h) in enumerate(items):
        y = y0 + i * 21
        gold = w in ('I came back', 'gate', 'his voice', 'he runs', 'he weeps')
        s += t(92, y + 5, w, 13, 'end', extra=BOLD if w == 'silence' else '')
        if h:
            n = 34
            s += p(''.join(f'M{106 + j * 6.4:.1f} {y - a:.1f}V{y + a:.1f}' for j in range(n) for a in [max(1.2, min(9.4, h * .24 * abs((((j * 7919 + i * 37) % 17) / 17) * 1.2 + .15)))]), 2.6, col=GOLD if gold else 'currentColor')
        else:
            s += p(f'M106 {y}H318', 1.4, extra=DASH)
    return svg(336, 240, 'Scene Three as sounds, top to bottom: apples, creak, crash, thump, silence, gate, his voice, silence, he runs, I came back, he weeps', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (shut, echo, garden, people, beats, wants, half, sounds):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
    for fn, lab in ((m_wall, 'A boy sits on top of a wall; the gate beside it stands open'), (m_face, 'A face, one half clear and one half scarred'), (m_weeds, 'Three weeds, a question mark and a sunflower'),
                    (m_bees, 'A hive, two bees and notes of music'), (m_room, 'A man in bed behind a barred door; a picture is falling on him'), (m_burn, 'A figure with a flame inside, and a bottle of acid beside it'),
                    (m_ladder, 'A ladder falling back from an apple tree'), (m_kneel, 'A boy kneels beside an old man lying in the grass')):
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(svg(106, 82, lab, g(2, 0, 1, fn())))
