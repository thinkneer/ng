"""Drawings for Class 11 English Core, grammar-gaps (CLAUDE.md §4c).
python3 scripts/art/grammar-gaps.py <out folder> writes the notes figures and the card drawings as .svg.
Gold = the thing to look at: the clue in a sentence, the event on a time line. A thick upright line = where the speaker stands."""
import os, sys
GOLD = '#E0B400'


def T(x, y, s, a='start', z=12, b=False, o=1):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" font-size="{z}"' + (' font-weight="700"' if b else '') + (f' fill-opacity="{o}"' if o != 1 else '') + f' fill="currentColor" stroke="none">{s}</text>'
def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
def R(x, y, w, h, kind='plain', r=4, sw=1.2):
    st = {'plain': 'fill="currentColor" fill-opacity="0.07"', 'gold': f'fill="{GOLD}" fill-opacity="0.5"', 'u': 'class="uf" fill="currentColor" fill-opacity="0.3"', 'open': 'fill="none"', 'gap': 'fill="none" stroke-dasharray="4 3"'}[kind]
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" {st} stroke-width="{sw}"/>'
def P(d, w=1.5, extra=''): return f'<path d="{d}" stroke-width="{w}"{extra}/>'
def dot(x, y, r=6): return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{GOLD}" stroke-width="1.2"/>'
def bar(x, y, w): return f'<rect x="{x:g}" y="{y-5:g}" width="{w:g}" height="10" rx="5" fill="{GOLD}" stroke-width="1.2"/>'
def box(x, y, w, s, kind='plain', z=12, b=False): return R(x, y, w, 26, kind) + T(x+w/2, y+17.5, s, 'middle', z, b)


def clue():
    b = box(14, 60, 46, 'She', 'gold', 13, True) + R(68, 60, 106, 26, 'gap') + T(121, 78, '?', 'middle', 14, True) + T(184, 78, 'here', z=13) + box(222, 60, 92, 'since 2019', 'gold', 13, True)
    b += P('M37,56C40,28 84,22 104,52m-9,-4l9,4l1,-10') + P('M268,56C262,14 156,12 140,52m-2,-10l2,10l9,-4')
    b += T(37, 108, 'who?', 'middle', 11.5) + T(121, 108, 'the gap', 'middle', 11.5) + T(268, 108, 'from when?', 'middle', 11.5)
    b += T(175, 138, 'one person + still true now = has lived', 'middle', 13, True)
    return svg(350, 152, 'A sentence with a gap: She, blank, here since 2019. Arrows run from She and from since 2019 to the gap. Below: one person, still true now, so has lived', b)


def step():
    b = box(10, 20, 104, 'Hand-washing', 'plain', 13) + R(122, 20, 78, 26, 'gap') + T(208, 38, 'lives', z=13) + box(244, 20, 86, 'since 1847', 'plain', 13)
    b += '<g data-step="1">' + box(10, 20, 104, 'Hand-washing', 'gold', 13) + P('M62,48V62') + T(14, 77, 'S  one thing: has, not have', z=12) + '</g>'
    b += '<g data-step="2">' + box(244, 20, 86, 'since 1847', 'gold', 13) + P('M287,48V90') + T(338, 104, 'T  starts in 1847, reaches now', 'end') + '</g>'
    b += '<g data-step="3">' + P('M30,136H320') + P('M300,122V150', 3) + bar(70, 136, 228) + T(70, 160, '1847', 'middle', 11) + T(300, 164, 'now', 'middle', 11, True) + T(14, 122, 'E  begun earlier, still true', z=12) + '</g>'
    b += '<g data-step="4">' + R(122, 20, 78, 26, 'gold') + T(161, 38, 'has saved', 'middle', 13, True) + T(14, 190, 'P  the hands do the saving: active', z=12) + '</g>'
    return svg(350, 202, 'The sentence Hand-washing, blank, lives since 1847, solved in four steps until the gap reads has saved', b)


def tmap():
    cols = [('PAST', 126), ('NOW', 206), ('FUTURE', 286)]
    rows = [('simple', 'seen whole', (('washed',), ('washes',), ('will wash',))), ('continuous', 'in the middle', (('was', 'washing'), ('is', 'washing'), ('will be', 'washing'))),
            ('perfect', 'done before', (('had', 'washed'), ('has', 'washed'), ('will have', 'washed'))), ('perf. cont.', 'lasting up to', (('had been', 'washing'), ('has been', 'washing'), ('will have', 'been washing')))]
    b = ''
    for s, x in cols:
        b += T(x, 16, s, 'middle', 11.5, True) + P(f'M{x-12},30Q{x},20 {x+12},30Q{x},40 {x-12},30z', 1.3) + f'<circle cx="{x}" cy="30" r="3.6" fill="currentColor" stroke="none"/>'
    for i, (n, d, ws) in enumerate(rows):
        y = 66 + i*68
        b += T(6, y, n, z=12, b=True) + T(6, y+14, d, z=10.5)
        if i: b += P(f'M6,{y-24}H330', .8, ' stroke-opacity="0.3"')
        for (s, x), w in zip(cols, ws):
            b += P(f'M{x-34},{y}H{x+34}', 1.2, ' stroke-opacity="0.6"') + P(f'M{x},{y-13}V{y+13}', 3)
            if i == 0: b += dot(x, y)
            if i == 1: b += bar(x-22, y, 44)
            if i == 2: b += P(f'M{x-22},{y}H{x-2}', 2.4) + dot(x-22, y)
            if i == 3: b += bar(x-32, y, 31)
            for k, t in enumerate(w): b += T(x, y+26+k*12.5, t, 'middle', 11)
        b += P(f'M322,{y}H334', 1, ' stroke-dasharray="1 3"')
    return svg(350, 318, 'A grid of twelve small time lines: three places to stand, past, now and future, and four ways to look: simple as a dot, continuous as a bar around the line, perfect as a dot before the line, perfect continuous as a bar that ends at the line', b)


def openbox():
    b = P('M20,62H330', 1.2) + P('M20,142H330', 1.2) + P('M286,22V160', 3) + T(286, 176, 'now', 'middle', 12, True)
    b += R(50, 46, 120, 32, 'u') + dot(110, 62) + T(110, 38, 'yesterday: shut', 'middle') + T(110, 96, 'I saw him.', 'middle', 13, True)
    b += R(150, 126, 136, 32, 'u') + dot(200, 142) + T(210, 118, 'this week: open', 'middle') + T(200, 176, 'I have seen him.', 'middle', 13, True)
    return svg(350, 186, 'Two time lines that end at now. Above, a closed box called yesterday lies apart from now and holds one event. Below, a box called this week reaches now and holds one event', b)


def past():
    b = ''
    for i, (c, s) in enumerate((('cut across', 'I was washing when the bell rang.'), ('one before', 'I had washed before the bell rang.'), ('a chain', 'I washed, I ate, I left.'))):
        y = 34 + i*72
        b += T(8, y+4, c, z=12, b=True) + P(f'M88,{y}H336', 1.2)
        if i == 0: b += bar(130, y, 150) + P(f'M214,{y-15}V{y+15}', 3)
        if i == 1: b += dot(150, y) + P(f'M232,{y-15}V{y+15}', 3) + P(f'M224,{y-9}C206,{y-22} 178,{y-22} 160,{y-9}m9,-1l-9,1l2,-9')
        if i == 2: b += dot(140, y) + dot(204, y) + dot(268, y)
        b += T(212, y+34, s, 'middle', 12)
    return svg(350, 218, 'Three past time lines: a long bar cut by an upright line, a dot with an arrow pointing back to it from an upright line, and three dots in a row', b)


def slots():
    b = R(8, 12, 246, 38, 'open', 6) + box(14, 18, 88, 'Nobody knew', 'plain') + box(108, 18, 140, 'why the mothers died', 'gold') + T(12, 68, 'NOUN clause: knew what?', z=11.5)
    b += box(8, 96, 74, 'A friend', 'plain') + box(88, 96, 150, 'whose finger was cut', 'gold') + box(244, 96, 44, 'died', 'plain') + P('M130,94C118,80 66,80 50,92m2,-10l-2,10l10,0') + T(12, 140, 'ADJECTIVE clause: which friend?', z=11.5)
    b += box(8, 168, 146, 'Doctors must wash', 'plain') + box(172, 168, 130, 'before they enter', 'gold') + P('M190,166C176,150 142,150 122,164m3,-10l-3,10l10,1') + T(12, 212, 'ADVERB clause: wash when?', z=11.5)
    for y in (31, 109, 181): b += P(f'M{258 if y==31 else 290 if y==109 else 304},{y}H320', 1, ' stroke-dasharray="1 3"')
    return svg(350, 222, 'Three sentences in boxes. Gold clauses: why the mothers died, inside the sentence frame; whose finger was cut, with an arrow to friend; before they enter, with an arrow to wash', b)


def who():
    b = ''; X = (74, 162, 250); 
    for x, s in zip(X, ('does it', 'receives it', 'owns it')): b += T(x+42, 20, s, 'middle', 12)
    for y, n, ws in ((30, 'person', ('who', 'whom', 'whose')), (72, 'thing', ('which', 'which', 'whose'))):
        b += T(10, y+22, n, z=12)
        for x, w in zip(X, ws): b += R(x, y, 84, 34, 'gold' if w == 'whose' else 'plain') + T(x+42, y+22, w, 'middle', 14, True)
    for x, s, w in ((74, 'place', 'where'), (162, 'time', 'when'), (250, 'reason', 'why')): b += R(x, 130, 84, 34, 'plain') + T(x+42, 152, w, 'middle', 14, True) + T(x+42, 180, s, 'middle', 12)
    return svg(350, 190, 'A table of joining words. Person: who does it, whom receives it, whose owns it. Thing: which, which, whose. Below: where for a place, when for a time, why for a reason', b)


def ifs():
    b = ''
    for i, (t, l, k) in enumerate((('not real, past', ('If it had rained,', 'we would have', 'stayed in.'), 'had + V3'), ('not real, now', ('If it rained,', 'we would', 'stay in.'), 'past'), ('real chance', ('If it rains,', 'we will', 'stay in.'), 'present'))):
        x = 8 + i*114; y = 92 - i*32
        b += R(x, y, 106, 68, 'plain') + ''.join(T(x+53, y+20+j*18, s, 'middle', 11.5) for j, s in enumerate(l)) + T(x+53, y-8, t, 'middle', 11.5, True) + R(x+14, y+74, 78, 22, 'gold') + T(x+53, y+89, k, 'middle', 11.5, True)
    b += P('M318,206H30m10,-6l-10,6l10,6') + T(175, 224, 'each step away from real: one step back in tense', 'middle', 11.5)
    return svg(350, 234, 'Three boxes as stairs going down to the left: a real chance uses the present, not real now uses the past, not real in the past uses had and the third form', b)


def c_since():
    b = P('M16,76H224', 1.2) + P('M206,56V96', 3) + T(206, 112, 'now', 'middle', 12, True) + bar(40, 76, 164) + P('M40,76V30') + P('M40,30h24l-6,7l6,7h-24', 1.3, f' fill="{GOLD}"') + T(74, 42, 'since 2019', z=13, b=True) + P('M40,92v8H204v-8', 1.3) + T(116, 118, 'for 8 years', 'middle', 13, True)
    return svg(240, 128, 'A gold bar on a time line. A flag at its start says since 2019; a bracket under its whole length says for 8 years', b)
def c_when():
    b = P('M14,60H226', 1.2) + P('M34,42V78', 3) + T(34, 96, 'now', 'middle', 11.5, True) + dot(112, 60) + dot(188, 60) + T(112, 40, 'she comes', 'middle', 12.5, True) + T(188, 84, 'I will tell her', 'middle', 12) + R(74, 104, 92, 24, 'gold') + T(120, 120, 'one will', 'middle', 12.5, True)
    return svg(240, 136, 'A time line with now on the left and two later events: she comes, in the present form, and I will tell her. Below: one will', b)
def c_what():
    b = box(8, 14, 110, 'I know', 'plain') + box(124, 14, 108, 'what he wants', 'gold') + T(178, 58, 'what = the thing that', 'middle', 11) + box(8, 76, 110, 'I know', 'plain') + box(124, 76, 108, 'that he is ill', 'gold') + T(178, 120, 'that = only a hook', 'middle', 11)
    return svg(240, 130, 'Two sentences: I know what he wants, where what means the thing that; and I know that he is ill, where that is only a hook', b)
def c_though():
    b = box(14, 16, 96, 'Although', 'gold', 13, True) + T(120, 34, 'it was late,', z=13) + box(14, 66, 46, 'but', 'gap', 13) + P('M16,68L58,90M58,68L16,90', 2) + T(70, 84, 'she went on.', z=13) + T(120, 118, 'two clauses, one joining word', 'middle', 11.5)
    return svg(240, 128, 'Although it was late, she went on. The word but is crossed out', b)
def c_word():
    b = ''
    for i, (a, c) in enumerate((('I wondered where', 'she was'), ('She asked if', 'I was ill'), ('Tell me what', 'it means'))): b += T(10, 32+i*36, a, z=12.5) + box(140, 14+i*36, 90, c, 'gold', 12.5, True)
    return svg(240, 124, 'Three sentences with a question inside: where she was, if I was ill, what it means. The subject comes before the verb each time', b)


FIGS = {'clue': clue, 'step': step, 'map': tmap, 'open': openbox, 'past': past, 'slots': slots, 'who': who, 'ifs': ifs, 'c-since': c_since, 'c-when': c_when, 'c-what': c_what, 'c-though': c_though, 'c-word': c_word}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in FIGS.items(): open(f'{out}/{n}.svg', 'w').write(f())
