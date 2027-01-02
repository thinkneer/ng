"""Drawings and the three test scripts for Class 11 English Core, skills-listening (CLAUDE.md §4c).
python3 scripts/art/skills-listening.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what was really said. The sound strip is schematic (drawn by rule, not recorded)."""
import importlib.util, math, os, random, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box, dot = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box, gg.dot


def cuts():
    """one run of five beats, cut in two different ways"""
    beats = ['lay', 'd’im', 'on', 'the', 'green']; x0, w = 20, 62
    def cell(x, y, n, s, kind): return R(x+2, y, n*w-4, 30, kind, 5) + T(x+n*w/2, y+20, s, 'middle', 14, True)
    b = T(20, 18, 'what was read aloud', z=12.5) + cell(x0, 26, 1, 'laid', 'gold') + cell(x0+w, 26, 1, 'him', 'gold') + cell(x0+2*w, 26, 1, 'on', 'gold') + cell(x0+3*w, 26, 1, 'the', 'gold') + cell(x0+4*w, 26, 1, 'green', 'gold')
    xs = [x0+2+i*2 for i in range(153)]
    pts = ' '.join(f'{x},{92-14*abs(math.sin((x-x0)*math.pi/w))*(1 if k%2 else -1):.1f}' for k, x in enumerate(xs))
    b += f'<polyline points="{pts}" class="u" stroke-width="1.1"/>'
    b += P(f'M175,60V72M175,112V124', 1, ' stroke-dasharray="2 3"') + T(20, 176, 'what a child heard', z=12.5)
    b += cell(x0, 128, 2, 'Lady', 'u') + cell(x0+2*w, 128, 3, 'Mondegreen', 'u')
    return svg(350, 186, 'Five beats of sound run without a gap. Above they are cut into laid, him, on, the, green. Below the same beats are cut into Lady Mondegreen', b)


def strip():
    """stop at a station: every silence falls inside a word, none between words"""
    rnd = random.Random(7)
    parts = [('s', 24, 9), ('', 12, 0), ('to', 34, 30), ('', 12, 0), ('pa', 26, 20), ('', 12, 0), ('ta', 24, 17), ('s', 26, 9), ('', 13, 0), ('tay', 48, 32), ('shn', 44, 15)]
    words = [('stop', 0, 4), ('at', 4, 6), ('a', 6, 7), ('station', 7, 11)]
    b = ''; x = 30; edges = [x]; gaps = []; y = 88
    for s, w, h in parts:
        if h:
            n = int(w/2.4); d = ''
            for i in range(n):
                a = h*(.45+.55*math.sin(math.pi*(i+.5)/n))*(.72+.28*rnd.random()); d += f'M{x+1+i*2.4:.1f},{y-a:.1f}V{y+a:.1f}'
            b += f'<path d="{d}" class="u" stroke-width="1.5"/>'
        else: b += P(f'M{x+1},{y}h{w-2}', 1.5); gaps.append(x+w/2)
        x += w; edges.append(x)
    # the linked consonant belongs to the word before it, so a word edge lies just inside "pa" and "ta"
    E = {0: 30, 4: edges[4]+6, 6: edges[6]+6, 7: edges[7], 11: edges[11]}
    for s, i, j in words:
        b += P(f'M{E[i]+1.5},34v-7H{E[j]-1.5}v7', 1.3) + T((E[i]+E[j])/2, 20, s, 'middle', 13, True)
    for i in (4, 6, 7): b += P(f'M{E[i]},40V132', 1, ' stroke-dasharray="2 4" stroke-opacity="0.55"')
    for g in gaps: b += P(f'M{g},150V{y+7}m-4,6l4,-6l4,6', 1.3)
    b += T(175, 168, 'four silences, all of them inside words', 'middle', 13, True) + T(175, 186, 'at the word edges the sound runs on', 'middle', 12)
    return svg(350, 196, 'The sound of the words stop at a station as a strip. Four short silences fall inside the words. At the three places where a new word begins there is no silence', b)


def stress():
    W = ['I', 'never', 'said', 'she', 'took', 'my', 'pen']; L = [10, 42, 34, 30, 36, 24, 30]
    b = ''
    for r, (k, m) in enumerate(((0, 'somebody else said so'), (2, 'but I may have hinted it'), (3, 'somebody else took it'), (6, 'she took something else'))):
        y = 34+r*62; x = 20
        for i, w in enumerate(W):
            ww = L[i]*1.14+ (14 if i == k else 4)
            if i == k: b += R(x-2, y-20, ww, 28, 'gold', 5) + T(x-2+ww/2, y, w, 'middle', 16, True)
            else: b += T(x-2+ww/2, y, w, 'middle', 13)
            x += ww+3
        b += P(f'M28,{y+14}v8h12m-5,-4l5,4l-5,4', 1.2) + T(48, y+26, m, z=12.5)
    return svg(350, 262, 'The sentence I never said she took my pen, four times. Each time another word is loud and the meaning below changes', b)


def ears(card=False):
    b = ''
    def wave(x, d, op, dash=''): return ''.join(f'<path d="M{x+d*i*15},{96-10-i*6}q{d*(10+i*3)},{10+i*6} 0,{20+i*12}" stroke-width="1.8" stroke-opacity="{op}"{dash}/>' for i in range(4))
    cx = 175
    b += f'<path d="M{cx-44},100C{cx-44},44 {cx+44},44 {cx+44},100C{cx+44},148 {cx-44},148 {cx-44},100z" fill="currentColor" fill-opacity="0.06"/>' + P(f'M{cx-9},52Q{cx},36 {cx+9},52')
    b += P(f'M{cx-44},84q-14,4 -12,16q2,12 12,12') + P(f'M{cx+44},84q14,4 12,16q-2,12 -12,12')
    b += ''.join(f'<path d="M{104-i*16},{88-i*6}q{-9-i*2},{12+i*6} 0,{24+i*12}" class="u" stroke-width="2.2"/>' for i in range(4))
    b += ''.join(f'<path d="M{246+i*16},{88-i*6}q{9+i*2},{12+i*6} 0,{24+i*12}" stroke-width="1.6" stroke-opacity="0.5" stroke-dasharray="3 4"/>' for i in range(4))
    b += P(f'M{cx-36},100H{cx-4}', 3) + f'<circle cx="{cx+4}" cy="100" r="13" fill="{GOLD}" stroke-width="1.3"/>' + P(f'M{cx+38},100h-10m0,-8v16', 2)
    b += T(72, 26, 'this ear: repeat it', 'middle', 13, True) + T(280, 26, 'the other ear', 'middle', 13, True)
    b += T(72, 176, 'every word comes in', 'middle', 12) + T(280, 176, 'only its sound comes in', 'middle', 12)
    return svg(350, 188, 'A head seen from above with a different voice at each ear. The voice at one ear passes through to the centre. The voice at the other ear stops at a bar', b)


def lost():
    xs = [46, 110, 174, 238, 302]
    b = P('M16,60H334m-8,-5l8,5l-8,5', 1.6) + T(16, 24, 'the voice goes on', z=12.5) + ''.join(f'<circle cx="{x}" cy="60" r="11" fill="{GOLD}" stroke-width="1.2"/>' + T(x, 64.5, str(i+1), 'middle', 12.5, True) for i, x in enumerate(xs))
    def row(y, marks):
        r = ''
        for x, m in zip(xs, marks):
            r += P(f'M{x-20},{y+10}h40', 1.4)
            if m == 'v': r += f'<path d="M{x-8},{y-4}l6,8l12,-15" class="u" stroke-width="2.8"/>'
            if m == '?': r += T(x, y+4, '?', 'middle', 16, True)
            if m == '-': r += P(f'M{x-9},{y-1}h18', 2.8)
            if m == 'x': r += P(f'M{x-6},{y-8}l12,12m0,-12l-12,12', 2)
        return r
    b += '<g data-step="1">' + T(16, 96, 'five facts, five blanks', z=12.5) + row(118, '     ') + '</g>'
    b += '<g data-step="2">' + T(16, 164, 'she stops to think about 2', z=12.5) + row(190, 'v?xx ') + '</g>'
    b += '<g data-step="3">' + T(16, 236, 'he leaves a dash and moves on', z=12.5) + row(262, 'v-vvv') + '</g>'
    b += '<g data-step="4">' + '<rect x="92" y="244" width="36" height="26" rx="4" fill="#E0B400" stroke-width="1.2"/>' + T(110, 262, '2', 'middle', 13, True) + T(16, 300, 'the second playing, or good sense, fills it', z=12.5) + '</g>'
    return svg(350, 312, 'Five facts on a moving line. One listener stops at the second and loses the third and fourth. Another leaves a dash at the second, catches the rest and fills the dash later', b)


def page():
    b = R(14, 12, 322, 268, 'open', 5, 1.4) + P('M14,232H336', 1.2)
    for x, y, s, bo in ((28, 40, 'OWL hunts by EAR', True), (28, 74, '1  proof', True), (52, 96, 'no light → still caught mouse', False), (52, 118, 'paper ball → caught too, ∴ not smell', False), (28, 152, '2  how', True), (52, 174, 'one ear higher → up / down', False), (52, 196, 'near ear first → left / right', False), (28, 220, '3  us: turn head', True)):
        b += T(x, y, s, z=13 if bo else 12.5, b=bo)
    b += R(22, 240, 306, 32, 'gold', 4) + T(34, 261, 'Two uneven ears give the owl an address.', z=12.5)
    return svg(350, 292, 'A page of notes on the owl talk: three numbered points, short notes with arrows set to the right, and one gist line at the foot', b)


def owl():
    cx = 175
    b = f'<path d="M{cx},40C{cx-20},14 {cx-82},20 {cx-84},82C{cx-84},136 {cx-34},166 {cx},182C{cx+34},166 {cx+84},136 {cx+84},82C{cx+82},20 {cx+20},14 {cx},40z" fill="currentColor" fill-opacity="0.05" stroke-width="2"/>'
    b += ''.join(f'<path d="M{cx+s*(20+i*13)},{48-i*3+ i*i*1.2:.0f}Q{cx+s*(46+i*9)},{92} {cx+s*(14+i*11)},{150-i*9}" stroke-width="0.8" stroke-opacity="0.4"/>' for s in (-1, 1) for i in range(4))
    for s in (-1, 1): b += f'<ellipse cx="{cx+s*32}" cy="88" rx="11" ry="13" fill="currentColor" fill-opacity="0.85" stroke="none" transform="rotate({-s*16} {cx+s*32} 88)"/>' + f'<circle cx="{cx+s*32-3}" cy="83" r="2.6" fill="#fff" stroke="none"/>'
    b += f'<path d="M{cx},92C{cx-9},104 {cx-8},124 {cx},136C{cx+8},124 {cx+9},104 {cx},92z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.3"/>'
    b += P('M44,88H306', 1, ' stroke-dasharray="3 4" stroke-opacity="0.6"') + T(20, 92, 'eyes', z=12)
    for x, y in ((cx+66, 74), (cx-66, 104)): b += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="11" fill="{GOLD}" stroke-width="1.4"/>'
    b += P('M247,70L282,50', 1.1) + T(286, 46, 'left ear', z=12.5, b=True) + P('M103,109L72,132', 1.1) + T(66, 146, 'right ear', 'middle', 12.5, True)
    return svg(350, 192, 'The heart-shaped face of a barn owl. Behind the feathers its left ear lies a little above the line of the eyes and its right ear a little below', b)


# card drawings
def c_mend():
    b = R(14, 22, 212, 32, 'plain', 5) + T(60, 43, 'legi', 'end', 15, True) + f'<path d="M66,38l6,-10l5,14l6,-16l5,18l5,-10" stroke-width="2"/>' + T(100, 43, 'latures', z=15, b=True)
    b += P('M79,58V74m-5,-5l5,5l5,-5', 1.4) + R(14, 78, 212, 32, 'gold', 5) + T(120, 99, 'legislatures', 'middle', 15, True)
    return svg(240, 120, 'A cough covers one sound of the word legislatures. Below, the listener hears the word whole', b)
def c_turn():
    b = ''
    for i, (a, s) in enumerate((('T', 'turn: but, however'), ('U', 'update: sorry, I mean'), ('R', 'repeat: said twice'), ('N', 'number or name'))):
        y = 10+i*29; b += R(14, y, 30, 24, 'gold', 4) + T(29, y+17.5, a, 'middle', 15, True) + T(56, y+17, s, z=13.5)
    return svg(240, 130, 'TURN: turn, update, repeat, number or name', b)
def c_half():
    b = ''
    for i, (s, f) in enumerate((('said', 1), ('after the talk', .5), ('two months on', .25))):
        y = 14+i*36; b += T(14, y+4, s, z=12.5) + R(14, y+9, 212, 13, 'open', 3, 1) + R(14, y+9, 212*f, 13, 'gold', 3, 1)
    return svg(240, 116, 'Three bars: all that was said, half of it after the talk, a quarter two months later', b)


FIGS = dict(cuts=cuts, strip=strip, stress=stress, ears=ears, lost=lost, page=page, owl=owl, c_mend=c_mend, c_turn=c_turn, c_half=c_half)
SCRIPTS = {
 1: "This is Radio Sangam, and here is the news at seven. The old bridge at Kesar Ghat will close to cars and buses from Monday for repairs. People on foot may still use it. The work was to take six weeks, but the engineer now says eight, because the floods have weakened the third pillar, not the second as we said yesterday. Buses to the hospital will go by the railway station, so please leave home twenty minutes early. In sport, the district girls have won the kabaddi final by thirty-one points to thirty. It was their fourth final, and their first win. And now the weather. Tomorrow will be dry but windy, and the wind will be strongest after sunset. That is the news.",
 2: "How do you catch a mouse that you cannot see? A barn owl can tell you. It hunts at night, and its eyes are very good. But scientists put one in a room with no light at all, and dry leaves on the floor, and it still caught its mouse. Perhaps it could smell the mouse? So they pulled a ball of paper through the leaves instead. The owl caught the paper. That settled it. The owl was listening. Now comes the clever part. Its ears are not level. One is a little higher than the other, so a sound from above is louder in one ear, and a sound from below is louder in the other. And a sound from the side reaches the near ear first. Put the two together, and the owl has an address. We do a little of this ourselves. That is why, when somebody calls you in a crowd, you turn your head before you answer.",
 3: [('Anu', 'Sir, will the library open on Sundays?'), ('Mr Sen', 'I should like nothing better.'), ('Anu', 'So that is a yes?'), ('Mr Sen', 'It is a wish. A yes needs a second person at the desk, and there is only one of me.'), ('Anu', 'What if students helped?'), ('Mr Sen', 'Last year they did. We had eleven on the first Sunday and four on the second. On the third I had a very quiet morning.'), ('Anu', 'And if we signed up in pairs, for one Sunday each?'), ('Mr Sen', 'Hm. That is new. Bring me sixteen names, then, for eight Sundays.'), ('Anu', 'By when?'), ('Mr Sen', 'Friday would show that you mean it.'), ('Anu', 'You shall have them on Thursday.'), ('Mr Sen', 'Then I had better look for a second chair.')],
}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in FIGS.items(): open(f'{out}/{k}.svg', 'w').write(f())
    print({k: len((v if isinstance(v, str) else ' '.join(t for _, t in v)).split()) for k, v in SCRIPTS.items()})
