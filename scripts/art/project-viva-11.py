"""Drawings, numbers and the model viva for Class 11 English Core, project-viva (CLAUDE.md §4c).
python3 scripts/art/project-viva-11.py <out folder> writes the figures as .svg and the viva as viva.md.
Gold has one meaning: what stands behind an answer. All album numbers come from project-report-11.py."""
import importlib.util, math, os, re, sys
_d = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('rp', os.path.join(_d, 'project-report-11.py'))
rp = importlib.util.module_from_spec(_s); _s.loader.exec_module(rp)
GOLD, T, svg, R, P, words = rp.GOLD, rp.T, rp.svg, rp.R, rp.P, rp.words
CAM = [rp.ALBUM[k]['why'][0] for k in 'ABCD']
assert CAM == [4, 0, 21, 5] and sum(CAM) == 30 and rp.GAPS == 120 and rp.WHY[3] == 38 and rp.ALBUM['C']['glue'] == 2

# (kind of question, teacher, Meher, what stood behind the answer)
VIVA = [
 ('What?', 'Tell me about your project.', "There are nine places in our album with glue and no picture. I wanted to know who was missing from our albums, and who had decided it. So I counted forty pictures in each of four families, and asked.", 'nine patches of glue'),
 ('What?', 'And who was missing?', "In three of the four houses a woman: two mothers and a grandmother. I had guessed that the missing person held the camera. That was right in only one house, for a father.", 'a guess with a date'),
 ('How do you know?', 'How do you know that he held it?', "He told me. \"I was counting to three,\" he said. I have only his memory for it. For 38 other pictures nobody could remember, and I wrote that down too.", 'his own words'),
 ('How do you know?', 'You say that your guess explains one gap in four. Where is that from?', "Thirty gaps out of 120. It's here on my tally page: four in our house, none in Family B, 21 in C and five in D.", 'the tally page'),
 ('How do you know?', "Four families. Isn't that very few?", "Yes, it's too few to say what families usually do. But I had begun with a rule, and one house is enough to break a rule. Three of them broke it.", 'three houses'),
 ('What if?', 'What if you had counted the pictures on their phones?', "I don't know. I didn't open any phone. I would expect fewer gaps, because everybody in the house has a camera now. But that's a guess, and I'd have to count.", 'a guess, called a guess'),
 ('What?', 'Is there anything that you left out?', "Yes, two empty places in Family C. They asked me not to write about them, so I only say that they are there.", 'a promise'),
 ('So what?', 'So why does it matter?', "I thought that somebody had been pushed out of our album. Then my mother told me that she had taken those pictures out herself. Now, when I see a gap, I ask before I feel sorry for anyone.", 'an evening with Mother')]
SPOKEN = sum(words(m) for _, _, m, _ in VIVA); ASKED = sum(words(t) for _, t, _, _ in VIVA)
# the same project in three lengths
SHORT = "I asked four families who is missing from their albums, and who had decided it."
HALF = VIVA[0][2]
LONG = HALF + ' ' + VIVA[1][2] + " Many of the missing were at work, just outside the picture, and one grandmother was there only as a hand with a ladle. What surprised me most was my own mother. I thought that somebody had left her out. She had taken those pictures out herself."
LEN = [words(s) for s in (SHORT, HALF, LONG)]


def hans():
    b = ''
    for x0, n, ok, a, c in ((14, 42, 41, 'The questioner knew', '41 of 42 right'), (188, 49, 4, 'Nobody near him knew', '4 of 49 right')):
        b += T(x0, 20, a, z=13, b=True)
        for i in range(n):
            x, y = x0+10+(i % 7)*20, 42+(i//7)*20
            b += f'<circle cx="{x}" cy="{y}" r="6.5" ' + ('class="uf" fill="currentColor" fill-opacity="0.75"' if i < ok else 'fill="none" stroke-opacity="0.55"') + ' stroke-width="1.2"/>'
        b += T(x0, 192, c, z=13)
    return svg(350, 202, 'Two blocks of dots, one dot for each test. When the questioner knew the number, 41 of 42 answers were right. When nobody near the horse knew it, only 4 of 49 were right', b)


def bike(x, y, wrong):
    """wheels 52 apart each side; x = bottom bracket, y = ground"""
    r = 27; rear, front = (x-40, y-r), (x+44, y-r); bb = (x, y-r+2); seat = (x-14, y-76); head = (x+30, y-74)
    b = ''.join(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r}" stroke-width="2"/><circle cx="{cx:g}" cy="{cy:g}" r="3" fill="currentColor" stroke="none"/>' for cx, cy in (rear, front))
    L = lambda p, q, w=2.2: P(f'M{p[0]:g},{p[1]:g}L{q[0]:g},{q[1]:g}', w)
    s2, h2 = (seat[0]+3, seat[1]+10), (head[0]+3, head[1]+12)
    b += L(h2, front) + P(f'M{head[0]-1:g},{head[1]-4:g}L{head[0]+3:g},{head[1]+12:g}', 2.2) + P(f'M{head[0]-1:g},{head[1]-4:g}h12q5,0 4,6', 2) + P(f'M{seat[0]-10:g},{seat[1]-1:g}h19', 3.6) + P(f'M{seat[0]:g},{seat[1]:g}L{s2[0]:g},{s2[1]:g}', 2.2)
    if wrong:
        b += L(s2, h2) + L(s2, rear) + P(f'M{rear[0]:g},{rear[1]:g}H{front[0]:g}', 2.2)
        b += f'<path d="M{rear[0]:g},{rear[1]-8:g}H{front[0]:g}a8,8 0 0 1 0,16H{rear[0]:g}a8,8 0 0 1 0,-16z" stroke="{GOLD}" stroke-width="3.4"/>'
    else:
        b += L(s2, bb) + L(s2, h2) + L(h2, bb) + L(s2, rear, 1.6) + L(rear, bb, 1.6)
        b += f'<path d="M{rear[0]:g},{rear[1]-5:g}L{bb[0]:g},{bb[1]-9:g}a9,9 0 0 1 0,18L{rear[0]:g},{rear[1]+5:g}a5,5 0 0 1 0,-10z" stroke="{GOLD}" stroke-width="3.4"/>'
    b += P(f'M{bb[0]-8:g},{bb[1]-13:g}L{bb[0]+8:g},{bb[1]+13:g}M{bb[0]-13:g},{bb[1]-13:g}h10M{bb[0]+3:g},{bb[1]+13:g}h10', 2)
    return b
def bikes():
    b = T(88, 20, 'from memory', 'middle', 13, True) + T(262, 20, 'in the street', 'middle', 13, True) + bike(86, 130, True) + bike(260, 130, False) + P('M12,131H164M186,131H338', 1, ' stroke-opacity="0.5"')
    b += T(88, 154, 'can it turn a corner?', 'middle', 12.5) + T(262, 154, 'the chain stays behind', 'middle', 12.5)
    return svg(350, 166, 'Two bicycles. Left, as many people draw it from memory: the chain, in gold, runs round both wheels and a bar joins the wheels, so the front wheel could not turn. Right, a real one: the chain runs only from the pedals to the back wheel, and the front wheel is free', b)


STAIRS = [('Sentence', '“It explains one gap in four.”', 'on the page'), ('Number', '30 of 120 gaps', 'how many?'), ('Page', '4 + 0 + 21 + 5', 'where is it written?'), ('Evening', '“I was counting to three.”', 'who said so?')]
def stairs():
    b = ''
    for i, (n, t, _) in enumerate(STAIRS):
        y = 10+i*52; x = 84
        b += T(72, y+25, n, 'end', 13, True) + R(x, y, 252, 38, 'plain' if i == 0 else 'gold' if i == 3 else 'u', 4) + T(x+126, y+24, t, 'middle', 13.5, i in (0, 3))
        if i < 3: b += P(f'M{x+22},{y+38}v14m-4,-5l4,5l4,-5', 1.5)
    return svg(350, 212, 'Four steps going down. The sentence: it explains one gap in four. The number: 30 of 120 gaps. The page: 4 plus 0 plus 21 plus 5. The evening, in gold: I was counting to three', b)


def lengths():
    b = ''; s = 1.72
    for i, (n, w) in enumerate(zip(('One breath', 'Twenty seconds', 'Your minute'), LEN)):
        y = 30+i*56; sec = round(w/130*60)
        b += T(12, y-8, f'{n}: {w} words', z=13, b=True) + R(12, y, LEN[0]*s, 24, 'gold', 3) + (R(12+LEN[0]*s, y, (w-LEN[0])*s, 24, 'u', 3) if i else '') + T(12+w*s+8, y+17, f'{sec} s', z=12.5)
    return svg(350, 176, f'Three bars drawn to scale, {LEN[0]}, {LEN[1]} and {LEN[2]} words. Each longer answer begins with the same gold piece, the question of the project', b)


def one():
    b = T(12, 20, '“The missing one always held the camera.”', z=13, b=True)
    for i, (k, ok) in enumerate(zip('ABCD', (0, 0, 1, 0))):
        x = 12+i*82; b += R(x, 32, 72, 44, 'u' if ok else 'gold', 4) + T(x+20, 60, k, 'middle', 15, True)
        b += P(f'M{x+42},{54}l7,8l13,-17', 2.4) if ok else P(f'M{x+44},46l16,16m0,-16l-16,16', 2.4)
    b += T(12, 96, 'One cross is enough: the rule is broken.', z=12.5)
    b += T(12, 134, '“Most families are like these.”', z=13, b=True)
    for i in range(36):
        x, y = 19+(i % 18)*18.6, 154+(i//18)*20
        b += f'<circle cx="{x:g}" cy="{y}" r="6" ' + (f'class="uf" fill="currentColor" fill-opacity="0.75"' if i in (3, 9, 22, 31) else 'fill="none" stroke-dasharray="2.5 2.5" stroke-opacity="0.7"') + ' stroke-width="1.2"/>'
    b += T(12, 202, 'Four dots are not enough: nobody asked the rest.', z=12.5)
    return svg(350, 212, 'Above, the claim that the missing person always held the camera, tested in four families: a tick in C, and gold crosses in A, B and D. One cross breaks it. Below, the claim that most families are like these: four filled dots among many empty ones', b)


def wait():
    X = lambda s: 24+s*58; b = P(f'M{X(0)},70H{X(5.3)}', 1.4)
    for i in range(6): b += P(f'M{X(i)},66v8', 1.2) + T(X(i), 90, f'{i} s' if i else 'asked', 'middle', 12)
    b += R(X(0), 42, 58, 18, 'u', 3) + T(X(1)+8, 56, 'most teachers wait this long', z=12.5) + R(X(0), 14, 174, 18, 'gold', 3) + T(X(3)+8, 28, 'answers grow', z=12.5, b=True)
    return svg(350, 100, 'A time line from the question. Most teachers wait about one second. In gold, three seconds: with so much time, answers grow longer', b)


def test():
    """Roediger and Karpicke 2006, experiment 2: SSSS against STTT"""
    b = ''; base = 150; s = 1.35
    for x0, t, a, c in ((30, 'after five minutes', 83, 71), (196, 'after one week', 40, 61)):
        b += R(x0, base-a*s, 50, a*s, 'u', 2) + R(x0+60, base-c*s, 50, c*s, 'gold', 2) + T(x0+25, base-a*s+17, a, 'middle', 13.5, True) + T(x0+85, base-c*s+17, c, 'middle', 13.5, True) + T(x0+55, base+19, t, 'middle', 13)
    b += P(f'M16,{base}H334', 1.4) + R(30, 186, 15, 15, 'u', 3) + T(51, 198, 'read it again') + R(196, 186, 15, 15, 'gold', 3) + T(217, 198, 'closed it and wrote')
    return svg(350, 210, 'Percentage of a text remembered. After five minutes: those who read it again 83, those who closed it and wrote from memory 71. After one week: 40 and 61', b)


def vmap():
    b = T(12, 18, 'The question', z=12.5, b=True) + T(338, 18, 'behind the answer', 'end', 12.5, True)
    for i, (k, _, _, g) in enumerate(VIVA):
        y = 28+i*30; b += T(18, y+17, i+1, 'middle', 12.5, True) + R(32, y, 116, 24, 'plain', 4) + T(90, y+16.5, k, 'middle', 12.5) + P(f'M152,{y+12}H170m-5,-3.5l5,3.5l-5,3.5', 1.3) + R(176, y, 162, 24, 'gold', 4) + T(257, y+16.5, g, 'middle', 12.5)
    return svg(350, 272, 'The eight questions of the model viva, and in gold what stood behind each answer: '+', '.join(g for *_, g in VIVA), b)


def c_four():
    b = ''
    for i, (h, e) in enumerate((('Kya?', 'what'), ('Kaise pata?', 'how do you know'), ('Toh kya?', 'so what'), ('Agar…?', 'what if'))):
        y = 8+i*36; b += R(14, y, 212, 29, 'gold' if i == 1 else 'u', 4) + T(24, y+19.5, h, z=14, b=True) + T(216, y+19, e, 'end', 12)
    return svg(240, 156, 'Four kinds of question: kya, what; kaise pata, how do you know; toh kya, so what; agar, what if', b)


FIGS = dict(hans=hans, bikes=bikes, stairs=stairs, lengths=lengths, one=one, wait=wait, test=test, vmap=vmap, c_four=c_four)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in FIGS.items(): open(f'{out}/{k}.svg', 'w').write(f())
    open(f'{out}/viva.md', 'w').write('<br><br>'.join(f'**{i+1} Teacher:** {t}<br>**Meher:** {m}' for i, (_, t, m, _) in enumerate(VIVA)))
    open(f'{out}/long.md', 'w').write(LONG)
    print('lengths', LEN, 'Meher speaks', SPOKEN, 'teacher', ASKED, 'minutes', round((SPOKEN+ASKED)/130, 1))
