"""Drawings, numbers and the model report for Class 11 English Core, project-report (CLAUDE.md §4c).
python3 scripts/art/project-report-11.py <out folder> writes the figures as .svg and the report as report.md, and checks every sum.
Gold has one meaning: what the reader cannot see unless you say so."""
import importlib.util, os, re, sys
_d = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('pp', os.path.join(_d, 'project-plan-11.py'))
pp = importlib.util.module_from_spec(_s); _s.loader.exec_module(pp)
GOLD, T, svg, R, P = pp.GOLD, pp.T, pp.svg, pp.R, pp.P

# the (invented) main study: 40 pictures in each album, the adult who appears least in each
N = 40
ALBUM = {  # seen, then why missing: camera, kitchen or serving, away, nobody remembers; last: empty places with glue
    'A': dict(who='mother', seen=6, why=(4, 8, 6, 16), glue=9),
    'B': dict(who='grandmother', seen=11, why=(0, 14, 2, 13), glue=0),
    'C': dict(who='father', seen=9, why=(21, 0, 7, 3), glue=2),
    'D': dict(who='mother', seen=14, why=(5, 9, 6, 6), glue=5)}
for k, a in ALBUM.items(): assert a['seen']+sum(a['why']) == N, k
SEEN = sum(a['seen'] for a in ALBUM.values()); GAPS = 4*N-SEEN; WHY = [sum(a['why'][i] for a in ALBUM.values()) for i in range(4)]
assert (SEEN, GAPS, WHY, sum(a['glue'] for a in ALBUM.values())) == (40, 120, [30, 31, 21, 38], 16)
assert ALBUM['A']['seen'] == pp.PILOT['with_mother'] and ALBUM['A']['why'][0] == pp.PILOT['held_camera'] and ALBUM['A']['glue'] == pp.PILOT['taken_out']
SPOKEN = 8*15*130   # eight talks, fifteen minutes, about 130 words a minute

REPORT = [
 ('Opening', ["In our family album there are nine places with dried glue and no picture. I have turned those pages all my life and never noticed them. I was looking at the photographs.",
   "In the poem *A Photograph* a grown-up child looks at a mother in an old picture. I went to look for mine, and in forty pictures I met her six times. So I asked four families: who is missing from your album, and who decided it?"]),
 ('Method', ["In each album I counted the first forty pictures, 160 in all, and looked for the adult of the house who appears least. Then I talked for fifteen minutes with two people in each family. For every picture without that person I asked where they were, and who held the camera. Before I began, on 4 November, I had written down a guess: *the missing person held the camera.* Family A is my own. I counted it first, as a trial, and later went back to it with the same questions as for the others. I wrote up every talk on the same evening. I copied no picture, and I use no names."]),
 ('Findings', ["**Three of the four missing people are women.** In Families A and D it is the mother, in B the grandmother, in C the father. Together these four are in 40 of the 160 pictures. They are missing from 120.",
   "**My guess was right in one house.** In Family C the father held the camera for 21 of the 31 pictures that he is not in. \"People ask why I missed my own daughter's birthday,\" he said. \"I didn't. I was counting to three.\" In the other houses the guess hardly works. In all, it explains 30 of the 120 gaps, which is one in four.",
   "**Many were at work, just outside the picture.** In 31 of the gaps the person was cooking or serving. Family B showed me a picnic by a river. Six people are eating. At the left edge there is a steel ladle, and a wrist with two bangles. \"That is me,\" said the grandmother, who is 71. \"I am in more of these than you have counted.\" I had counted that picture as a gap. I have not changed the number, because there is no face. But I trust it less than I did. In Family D the mother laughed when I asked about a birthday cake. \"They called me, so I came with the knife. They took the picture when I went back for the plates.\"",
   "For another 21 pictures the person was away from home. In Family D that means a hospital, where the mother is often on night duty. For the last 38, nobody could remember. That is almost a third of the gaps, and I can say nothing about them.",
   "**The empty places are not all alike.** Apart from the pictures, I found 16 places with glue and nothing on it. Nine are in our own album. My mother took those pictures out herself, because she did not like her face in them. \"Now I would like to see that girl,\" she said, \"and I don't know where I put her.\"",
   "Family D has five. I was ready for a sad story. \"My daughter took them with her when she got her first job, in another city,\" said the mother. \"Look at the captions. Every one of them was of me.\"",
   "The other two places are in Family C. I was asked not to write about them, and so I only say that they are there."]),
 ('Meaning', ["I went to look for somebody who had been left out, and I expected to find the person who did it. I found a father behind a camera, a grandmother behind a ladle, and a mother with the album on her knees, who had decided for herself. Nobody had wanted them to be missing.",
   "An album does not show who matters in a family. Very often it shows who was free to stand still. And an empty place may mean two opposite things. My mother's nine were pictures that she could not like. The five in Family D were the ones that somebody could not leave behind."]),
 ('Limits', ["Four families are not India. I know all of them, and perhaps they were kind to me. I took the first forty pictures, so the later years are not in my count. I did not open anybody's phone, where most pictures now live. Above all, I had only memory to tell me who held the camera, and for 38 pictures even memory was silent."]),
 ('Last lines', ["Last Sunday I asked my mother to leave the kitchen and sit by the window, and I took her picture. She is laughing at me. It is not a good photograph, for my thumb is in the corner. I have left it in. Now you can see who held the camera."])]
def words(s): return len(re.findall(r"[A-Za-z0-9][\w'’-]*", s))
COUNT = [(k, sum(words(p) for p in ps)) for k, ps in REPORT]; TOTAL = sum(c for _, c in COUNT)
assert 800 <= TOTAL <= 1000, TOTAL

F = [(70, 1), (57, 1), (63, 1), (70, 1), (53, 1), (75, 1), (58, 1)] + [(t, 0) for t in (66, 69, 68, 67, 72, 73, 70, 78, 67, 67, 75, 70, 81, 76, 79, 76)]
assert len(F) == 23 and sum(d for _, d in F) == 7 and all(d for t, d in F if t <= 63) and sum(1 for t, d in F if t >= 66 and d) == 3
def seals():
    """space shuttle flights before 28 January 1986 by air temperature (Draper 1993, UCI); deg F to deg C"""
    X = lambda c: 34+c*10.6; b = ''
    for base, full, head in ((84, 0, 'Flights with damaged seals'), (226, 1, 'All the flights')):
        b += T(14, base-64, head, z=13, b=True) + P(f'M26,{base}H338', 1.2)
        for c in (0, 5, 10, 15, 20, 25): b += P(f'M{X(c):g},{base}v5', 1) + T(X(c), base+18, f'{c}°', 'middle', 11.5)
        n = {}
        for t, d in sorted(F, key=lambda v: (v[0], -v[1])):
            if not (d or full): continue
            c = round((t-32)*5/9); k = n[c] = n.get(c, 0)+1; x, y = X(c), base-7-(k-1)*11
            b += f'<circle cx="{x:g}" cy="{y:g}" r="4.8" ' + ('fill="currentColor"' if d else f'fill="{GOLD}"') + ' stroke-width="1"/>'
        b += P(f'M{X(2):g},{base-34}V{base-3}m-4,-7l4,7l4,-7', 1.5) + T(X(2)-6, base-40, 'that day', z=11.5)
    b += T(338, 262, '°C', 'end', 11.5)
    return svg(350, 270, 'Two dot charts of shuttle flights by temperature. Above, only the seven flights with damaged seals: they seem to be spread from 12 to 24 degrees. Below, all 23 flights, with the sixteen undamaged ones in gold: these are all at 19 degrees or more. An arrow marks the launch day at about 2 degrees, far to the left', b)


def albums():
    s = 5.6; b = ''; x0 = 104
    for i, (k, a) in enumerate(ALBUM.items()):
        y = 20+i*42; b += T(10, y+12, f'Family {k}', z=12.5, b=True) + T(10, y+26, a['who'], z=12)
        b += R(x0, y, a['seen']*s, 26, 'u', 2) + R(x0+a['seen']*s, y, a['why'][0]*s, 26, 'plain', 2) + R(x0+(a['seen']+a['why'][0])*s, y, (N-a['seen']-a['why'][0])*s, 26, 'gold', 2)
        b += T(x0+a['seen']*s/2, y+18, a['seen'], 'middle', 12.5, True)
        if a['why'][0]: b += T(x0+(a['seen']+a['why'][0]/2)*s, y+18, a['why'][0], 'middle', 12.5, True)
        b += T(x0+(a['seen']+a['why'][0]+(N-a['seen']-a['why'][0])/2)*s, y+18, N-a['seen']-a['why'][0], 'middle', 12.5, True)
    for x, k, t in ((10, 'u', 'in the picture'), (124, 'plain', 'held the camera'), (250, 'gold', 'neither')): b += R(x, 194, 16, 16, k, 3) + T(x+22, 207, t)
    return svg(350, 220, 'Four bars of forty pictures. '+' '.join(f'Family {k}, {a["who"]}: in {a["seen"]}, held the camera in {a["why"][0]}, neither in {N-a["seen"]-a["why"][0]}.' for k, a in ALBUM.items()), b)


def cut():
    import math
    w = 190; v = w*math.sqrt(900/SPOKEN)
    b = R(14, 12, w, w, 'gold', 3) + R(14, 12+w-v, v, v, 'plain', 2, 1.8) + f'<rect x="14" y="{12+w-v:g}" width="{v:g}" height="{v:g}" class="uf" fill="currentColor" fill-opacity="0.75"/>'
    b += T(216, 52, 'all that was said:', z=13) + T(216, 70, f'{SPOKEN:,} words', z=14, b=True) + T(216, 166, 'your report:', z=13) + T(216, 184, '900 words', z=14, b=True) + P(f'M210,178H{14+v+6:g}m8,-4l-8,4l8,4', 1.3)
    return svg(350, 214, 'A large gold square for the 15,600 words that were said, and in its corner a small square for the 900 words of the report', b)


def why():
    s = 4.6; b = T(10, 20, '120 pictures without that person', z=13, b=True)
    for i, (t, v) in enumerate(zip(('held the camera', 'cooking or serving', 'away from home', 'nobody remembers'), WHY)):
        y = 34+i*36; b += T(132, y+17, t, 'end', 12.5) + R(142, y, v*s, 25, 'gold' if i == 3 else 'u', 3) + T(142+v*s-8, y+17.5, v, 'end', 13, True)
    return svg(350, 182, f'Four bars for 120 missing pictures: held the camera {WHY[0]}, cooking or serving {WHY[1]}, away from home {WHY[2]}, and in gold nobody remembers {WHY[3]}', b)


def scissors(x, y): return f'<g transform="translate({x},{y})"><circle cx="-7" cy="-11" r="5" fill="none" stroke-width="1.6"/><circle cx="7" cy="-11" r="5" fill="none" stroke-width="1.6"/>' + P('M-4.500,-6.500L6,16M4.500,-6.500L-6,16', 1.8) + '</g>'
def quote():
    b = T(14, 20, 'What she said', z=12.5) + R(14, 30, 184, 32, 'u', 3) + T(106, 51, '“I never minded that.', 'middle', 13.5, True) + R(198, 30, 138, 32, 'gold', 3) + T(267, 51, 'Until she left.”', 'middle', 13.5, True)
    b += P('M198,68V104', 1.2, ' stroke-dasharray="3 3"') + scissors(198, 88)
    b += T(14, 126, 'What the report says', z=12.5) + R(14, 136, 184, 32, 'u', 3) + T(106, 157, '“I never minded that.”', 'middle', 13.5, True) + R(214, 136, 122, 32, 'gap', 3) + T(275, 157, '?', 'middle', 15, True)
    return svg(350, 180, 'A sentence on a strip of paper: I never minded that. Until she left. Scissors cut it in the middle, and the report keeps only: I never minded that', b)


def budget():
    k = {'Opening': 0, 'Method': 0, 'Findings': 1, 'Meaning': 0, 'Limits': 2, 'Last lines': 0}; s = .46; b = ''
    for i, (n, c) in enumerate(COUNT):
        y = 8+i*30; b += T(84, y+16, n, 'end', 12.5, n == 'Findings') + R(94, y, c*s, 23, ('plain', 'u', 'gold')[k[n]], 3) + T(94+c*s+7, y+16, c, z=12.5, b=True)
    return svg(350, 190, 'Words in each part of the model report: '+', '.join(f'{n} {c}' for n, c in COUNT), b)


def order():
    """reading order on the left, writing order lit step by step"""
    parts = ['Opening', 'Method', 'Findings', 'Meaning', 'Limits']; b = T(20, 18, 'The reader goes down.', z=12.5) + T(220, 18, 'You write:', z=12.5)
    w = {1: 'Findings', 2: 'Method', 3: 'Limits', 4: 'Meaning', 5: 'Opening'}
    for i, p in enumerate(parts): b += R(20, 30+i*34, 160, 27, 'plain', 4) + T(100, 48+i*34, p, 'middle', 13, True)
    for k, p in w.items():
        y = 30+parts.index(p)*34
        b += f'<g data-step="{k}">' + R(20, y, 160, 27, 'u', 4) + P(f'M214,{y+13.5}H186m7,-4l-7,4l7,4', 1.4) + f'<circle cx="232" cy="{y+13.5}" r="12" stroke-width="1.4" ' + (f'fill="{GOLD}" fill-opacity="0.85"' if k == 5 else 'fill="none"') + '/>' + T(232, y+18.5, k, 'middle', 13.5, True) + T(252, y+18, ('first', 'second', 'third', 'fourth', 'last')[k-1], z=12.5) + '</g>'
    return svg(350, 204, 'The five parts in the order of reading: opening, method, findings, meaning, limits. They are written in another order: findings, method, limits, meaning, and the opening last', b)


def door():
    b = ''
    for x, k in ((20, 1), (130, 0)):
        b += f'<path d="M{x},112V18H{x+62}V112" stroke-width="1.8"/>' + (f'<path d="M{x},18L{x+34},30V122L{x},112z" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.5"/><path d="M{x+34},30H{x+62}V112H{x+34}z" fill="{GOLD}" fill-opacity="0.35" stroke="none"/>' if k else R(x, 18, 62, 94, 'gap', 0) + T(x+31, 72, '?', 'middle', 24, True))
    b += P('M8,112H232', 1.2) + T(51, 138, 'I opened it', 'middle', 12.5, True) + T(161, 138, 'a tool wrote it', 'middle', 12.5, True)
    return svg(240, 148, 'Two doors. One stands open: a source that I have read. The other is only a dashed outline: a source that a tool invented', b)
def c_cut():
    b = R(20, 14, 200, 30, 'gold', 4) + T(120, 34, 'cut', 'middle', 14, True) + P('M120,48V62m-4,-5l4,5l4,-5', 1.4) + R(20, 66, 200, 44, 'u', 4) + T(120, 84, '“Two places I was asked', 'middle', 12.5, True) + T(120, 100, 'not to write about.”', 'middle', 12.5, True)
    return svg(240, 122, 'Something is cut, in gold, and below it stands the sentence that tells the reader so: two places I was asked not to write about', b)


FIGS = dict(seals=seals, albums=albums, cut=cut, why=why, quote=quote, budget=budget, order=order, door=door, c_cut=c_cut)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in FIGS.items(): open(f'{out}/{k}.svg', 'w').write(f())
    md = '\n\n'.join('\n\n'.join((f'**{n}.** ' if i == 0 and n in ('Method', 'Limits') else '')+p for i, p in enumerate(ps)) for n, ps in REPORT)
    open(f'{out}/report.md', 'w').write(md)
    print(TOTAL, COUNT, 'why', WHY, 'ratio', round(SPOKEN/900, 1))
