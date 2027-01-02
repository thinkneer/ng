"""Drawings for Class 11 English Core, grammar-sentences (CLAUDE.md §4c).
python3 scripts/art/grammar-sentences.py <out folder> writes the notes figures and the card drawings as .svg.
Gold = what must stay: the words that hold together in reordering, the meaning in transformation, the limit in too and enough."""
import importlib.util, os, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
g = importlib.util.module_from_spec(_s); _s.loader.exec_module(g)
GOLD, T, svg, R, P, box = g.GOLD, g.T, g.svg, g.R, g.P, g.box


def peak(x, y, w, h, fill=True):
    """A mountain: base centre x,y."""
    f = f' fill="{GOLD}" fill-opacity="0.5"' if fill else ''
    return P(f'M{x-w/2:g},{y:g}L{x-w*.12:g},{y-h*.78:g}L{x:g},{y-h:g}L{x+w*.16:g},{y-h*.66:g}L{x+w*.24:g},{y-h*.7:g}L{x+w/2:g},{y:g}Z', 1.5, f)
def arrow(x1, y1, x2, y2, w=1.5):
    import math
    a = math.atan2(y2-y1, x2-x1); q = [(x2-9*math.cos(a+d), y2-9*math.sin(a+d)) for d in (.45, -.45)]
    return P(f'M{x1:g},{y1:g}L{x2:g},{y2:g}M{q[0][0]:.1f},{q[0][1]:.1f}L{x2:g},{y2:g}L{q[1][0]:.1f},{q[1][1]:.1f}', w)


def two():
    b = T(8, 18, 'REORDER', z=12, b=True) + T(342, 18, 'the words stay', 'end', 12)
    for x, w, s in ((8, 62, 'height'), (78, 42, 'the'), (128, 50, 'they'), (186, 82, 'measured')): b += box(x, 30, w, s, 'gold', 13)
    b += arrow(138, 62, 138, 82)
    x = 8
    for w, s in ((50, 'They'), (82, 'measured'), (42, 'the'), (66, 'height.')): b += box(x, 88, w, s, 'gold', 13); x += w
    b += P('M8,134H342', .8, ' stroke-opacity="0.35"')
    b += T(8, 156, 'TRANSFORM', z=12, b=True) + T(342, 156, 'the meaning stays', 'end', 12)
    b += T(8, 186, 'They measured the height.', z=13) + T(8, 232, 'The height was measured.', z=13) + arrow(70, 194, 70, 214) + peak(284, 232, 96, 58)
    b += P('M186,182H226', 1.2, ' stroke-dasharray="2 3"') + P('M180,228H226', 1.2, ' stroke-dasharray="2 3"')
    return svg(350, 246, 'Above: four word tiles in a jumble, height, the, they, measured, and below them the same four tiles in order. Below a line: two different sentences, They measured the height, and The height was measured, both joined by dotted lines to one golden mountain', b)


def order():
    b = T(8, 18, 'English: the seat decides', z=12, b=True)
    for y, a, c in ((28, 'The nurse', 'the boy.'), (64, 'The boy', 'the nurse.')):
        b += box(8, y, 104, a, 'gold', 13) + box(118, y, 74, 'called', 'plain', 13) + box(198, y, 104, c, 'plain', 13)
    b += T(60, 108, 'did it', 'middle', 11.5) + T(250, 108, 'received it', 'middle', 11.5)
    b += P('M8,124H342', .8, ' stroke-opacity="0.35"') + T(8, 146, 'Hindi: the tag decides', z=12, b=True)
    for y, ws in ((156, (('नर्स', 'ने'), ('लड़के', 'को'), ('बुलाया', ''))), (194, (('लड़के', 'को'), ('नर्स', 'ने'), ('बुलाया', '')))):
        x = 8
        for a, t in ws:
            w = 100 if t else 74
            b += R(x, y, w, 28) + T(x+(34 if t else 37), y+19, a, 'middle', 14)
            if t: b += R(x+66, y+3, 30, 22, 'gold') + T(x+81, y+19, t, 'middle', 14, True)
            x += w+6
    b += T(8, 244, 'Both lines: the nurse called the boy.', z=12)
    return svg(350, 254, 'Above, two English sentences with the same words: The nurse called the boy, The boy called the nurse; the first seat is gold. Below, two Hindi sentences in different orders with the same meaning; the small words ne and ko are gold', b)


def glue():
    tiles = ((8, 74, 'measured'), (88, 48, 'from'), (142, 50, 'peak'), (198, 38, 'the'), (242, 100, 'the surveyors'))
    b = ''.join(box(x, 10, w, s, 'plain', 13) for x, w, s in tiles) + box(8, 42, 76, 'far away', 'plain', 13)
    b += T(8, 92, 'who?', z=11) + T(118, 92, 'verb', z=11) + T(204, 92, 'what?', z=11) + T(8, 144, 'where?', z=11)
    b += R(8, 98, 104, 26, 'gap') + R(118, 98, 80, 26, 'gap') + R(204, 98, 84, 26, 'gap') + R(8, 150, 118, 26, 'gap')
    b += '<g data-step="1">' + box(8, 10, 74, 'measured', 'gold', 13) + box(118, 98, 80, 'measured', 'gold', 13) + '</g>'
    b += '<g data-step="2">' + box(242, 10, 100, 'the surveyors', 'gold', 13) + box(8, 98, 104, 'The surveyors', 'gold', 13) + '</g>'
    b += '<g data-step="3">' + P('M167,38C172,54 208,54 216,38', 1.6) + P('M112,38C108,56 104,56 88,56', 1.6) + box(204, 98, 84, 'the peak', 'gold', 13) + '</g>'
    b += '<g data-step="4">' + box(8, 150, 118, 'from far away.', 'gold', 13) + T(140, 168, 'capital, full stop', z=12) + '</g>'
    return svg(350, 184, 'Six pieces in a jumble, measured, from, peak, the, the surveyors, far away, and four empty seats. Step by step the seats fill: The surveyors, measured, the peak, from far away', b)


def frame():
    b = ''
    for i, (n, s, k) in enumerate((('who or what?', 'The surveyors', 'plain'), ('verb', 'measured', 'gold'), ('whom or what?', 'the peak', 'plain'), ('how?', 'patiently', 'plain'), ('where?', 'from the plains', 'plain'), ('when?', 'in 1849.', 'plain'))):
        y = 12 + i*36
        b += T(8, y+18, str(i+1), z=13, b=True) + T(26, y+18, n, z=12) + box(122, y, 138, s, k, 13, k == 'gold')
        if i: b += P(f'M191,{y-10}V{y}', 1.2)
        b += P(f'M262,{y+13}H300', 1, ' stroke-dasharray="1 3"')
    return svg(350, 226, 'Six seats from top to bottom: 1 who or what, The surveyors; 2 verb, measured, in gold; 3 whom or what, the peak; 4 how, patiently; 5 where, from the plains; 6 when, in 1849', b)


def swap():
    b = T(8, 16, 'active', z=12, b=True) + box(8, 24, 82, 'Sikdar', 'plain', 13) + box(112, 24, 94, 'calculated', 'gold', 13, True) + box(228, 24, 112, 'the height.', 'plain', 13)
    b += arrow(60, 54, 250, 112) + arrow(270, 54, 76, 112) + P('M156,54V72M156,100V112', 1.5)
    b += T(8, 166, 'passive', z=12, b=True) + box(8, 118, 104, 'The height', 'plain', 13) + box(118, 118, 120, 'was calculated', 'gold', 13, True) + box(244, 118, 98, 'by Sikdar.', 'plain', 13)
    b += T(178, 166, 'was = past, like calculated', 'middle', 11.5)
    return svg(350, 176, 'Active: Sikdar calculated the height. Passive: The height was calculated by Sikdar. Two arrows cross between the doer and the receiver; the verb stays in the middle', b)


def report():
    b = R(6, 8, 338, 74, 'plain', 10) + P('M40,82L34,100L58,82', 1.2) + T(18, 28, 'he says it', z=11.5, b=True)
    b += box(14, 40, 30, 'I', 'gold', 13) + box(50, 40, 88, 'have found', 'gold', 13) + T(144, 58, 'the highest peak', z=12.5) + box(256, 40, 78, 'today.', 'gold', 13)
    b += arrow(29, 104, 90, 142) + arrow(94, 84, 150, 142) + arrow(295, 84, 295, 190)
    b += T(200, 120, 'you tell it', z=11.5, b=True)
    b += T(8, 166, 'He said that', z=12.5) + box(82, 148, 32, 'he', 'gold', 13) + box(120, 148, 82, 'had found', 'gold', 13) + T(8, 214, 'the highest peak', z=12.5) + box(252, 196, 86, 'that day.', 'gold', 13)
    return svg(350, 232, 'A speech bubble: I have found the highest peak today. Arrows lead to the report: He said that he had found the highest peak that day. I becomes he, have found becomes had found, today becomes that day', b)


def peaks():
    b = ''; base = 168
    for x, h, n, k in ((62, 8849, 'Everest', True), (176, 8611, 'K2', False), (288, 8586, 'Kangchenjunga', False)):
        H = (h-8000)*.15
        b += peak(x, base, 100, H, k) + T(x, base-H-8, f'{h:,} m', 'middle', 12, True) + T(x, base+18, n, 'middle', 12)
    b += P(f'M6,{base}H344', 1.2) + T(175, 206, 'Drawn from 8,000 m up, to scale.', 'middle', 11)
    return svg(350, 214, 'Three peaks to scale above 8,000 metres: Everest 8,849 m in gold, K2 8,611 m, Kangchenjunga 8,586 m', b)


def limit():
    b = P('M220,8V176', 3.4, f' style="stroke:{GOLD}"') + T(228, 20, 'the limit:', z=11.5, b=True) + T(228, 35, 'what he can lift', z=11.5)
    b += T(8, 62, 'This box', z=12) + R(74, 46, 218, 24, 'u') + T(8, 90, 'is too heavy to lift.', z=13, b=True) + T(8, 107, 'is so heavy that he cannot lift it.', z=12)
    b += T(8, 140, 'That box', z=12) + R(74, 124, 112, 24, 'u') + T(8, 168, 'is light enough to lift.', z=13, b=True)
    return svg(350, 182, 'A thick gold line marks the limit of what he can lift. The first bar runs past it: too heavy to lift, so heavy that he cannot lift it. The second bar stops short of it: light enough to lift', b)


def jump():
    b = ''
    for i, (a, s, h, t, o) in enumerate((('No sooner', 'he', 'had', 'sat down than …', 'He had …'), ('Never', 'she', 'has', 'been so proud.', 'She has …'), ('Not only', 'they', 'did', 'come, but also …', 'They came …'))):
        y = 44 + i*66
        b += box(8, y, 76, a, 'plain', 13) + box(90, y, 44, h, 'gold', 13, True) + box(140, y, 44, s, 'plain', 13) + T(192, y+18, t, z=13)
        b += P(f'M206,{y-2}C196,{y-24} 128,{y-26} 114,{y-4}m9,-4l-9,4l-1,-10', 1.5) + T(216, y-8, o, z=11.5)
    return svg(350, 212, 'Three sentences: No sooner had he sat down than; Never has she been so proud; Not only did they come, but also. In each the helping verb, in gold, jumps in front of its subject', b)


def c_pairs():
    b = ''
    for i, (a, c, n) in enumerate((('the', 'nurse', 'article + noun'), ('on', 'Monday', 'preposition + time'), ('has', 'gone', 'helper + verb'))):
        y = 10 + i*40
        b += box(8, y, 46, a, 'gold', 13) + box(54, y, 70, c, 'gold', 13) + T(134, y+18, n, z=11)
    return svg(240, 126, 'Pairs in gold: the nurse, on Monday, has gone', b)
def c_only():
    b = box(8, 12, 46, 'Only', 'gold', 13, True) + T(60, 30, 'she told me.', z=13) + T(14, 52, 'nobody else told me', z=11.5)
    b += T(8, 86, 'She told', z=13) + box(64, 68, 46, 'only', 'gold', 13, True) + T(116, 86, 'me.', z=13) + T(14, 108, 'she told nobody else', z=11.5)
    return svg(240, 118, 'Only she told me: nobody else told me. She told only me: she told nobody else', b)
def c_adj():
    b = ''
    for i, (a, n) in enumerate((('lovely', 'opinion'), ('small', 'size'), ('old', 'age'), ('round', 'shape'), ('brown', 'colour'), ('wooden', 'material'))):
        x, y = 8+(i % 3)*76, 8+(i//3)*46
        b += box(x, y, 72, a, 'plain', 12.5) + T(x+36, y+38, n, 'middle', 10.5)
    b += box(84, 102, 72, 'box', 'gold', 13, True)
    return svg(240, 134, 'Six adjectives in order: lovely, small, old, round, brown, wooden, then the noun box in gold', b)
def c_unless():
    b = box(8, 12, 30, 'If', 'plain', 13) + T(44, 30, 'you do', z=13) + box(90, 12, 42, 'not', 'gold', 13, True) + T(140, 30, 'rest, …', z=13)
    b += arrow(110, 44, 50, 66) + box(8, 72, 72, 'Unless', 'gold', 13, True) + T(88, 90, 'you rest, …', z=13) + T(8, 118, 'the not is already inside', z=11.5)
    return svg(240, 126, 'If you do not rest becomes Unless you rest; the word not has moved into unless', b)
def c_one():
    b = ''
    for i in range(5): b += peak(28+i*46, 62, 40, 46 if i in (1, 3) else 34, i == 1)
    b += T(120, 86, 'one of the highest', 'middle', 13) + box(66, 94, 108, 'peaks', 'gold', 13, True)
    return svg(240, 128, 'A row of five mountains, one of them gold: one of the highest peaks, plural', b)


FIGS = {'two': two, 'order': order, 'glue': glue, 'frame': frame, 'swap': swap, 'report': report, 'peaks': peaks, 'limit': limit, 'jump': jump,
        'c-pairs': c_pairs, 'c-only': c_only, 'c-adj': c_adj, 'c-unless': c_unless, 'c-one': c_one}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in FIGS.items(): open(f'{out}/{n}.svg', 'w').write(f())
