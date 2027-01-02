"""Drawings and model speeches for Class 11 English Core, writing-speech (CLAUDE.md §4c).
python3 scripts/art/writing-speech.py <out folder> writes the notes figures and the card drawings as .svg and prints the length of every model speech.
Gold has one meaning: what the listener carries home."""
import importlib.util, os, re, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box
GF = f'fill="{GOLD}" stroke-width="1.5"'

# part keys: G greeting, H hook, P purpose, 1 and 2 points, C call, E last line and thanks
SPEECH = {
 'read': ('TEN MINUTES A DAY', {
  'G': 'Good morning, respected Principal, teachers and dear friends. I am Kabir Rao of Class 11.',
  'H': 'How long is ten minutes? One bus stop. One queue for samosas.',
  'P': 'I want to ask you for ten minutes a day, for a book.',
  '1': 'Why so little? Because ten minutes a day makes sixty hours in a year. In sixty hours you can read about ten novels. Nobody is too busy for a bus stop.',
  '2': 'And why a book? A phone shows you a hundred lives, one second each. A book lets you stay in one. You learn how somebody else feels when nobody is looking.',
  'C': 'So choose a book today. Keep it in your bag, not on a shelf. Open it at the bus stop.',
  'E': 'Ten minutes. That is all I ask. Next year, come and tell me where your sixty hours took you. Thank you.'}),
 'bye': ('GOODBYE TO OUR LIBRARIAN', {
  'G': 'Respected Principal, teachers, dear friends, and above all, Mrs D’Souza. I am Rohan Das of Class 11.',
  'H': 'In Class 6 I returned a book eleven days late. I had a long excuse ready. She looked at the book, not at me, and asked, “Did you finish it?”',
  'P': 'Today we say goodbye to somebody who asked the right question for twenty-six years.',
  '1': 'She knew our names, and she knew our books. When I was sad, she did not give me advice. She gave me a funny story.',
  '2': 'She showed us that a library is not a silent room. It is full of people talking, very quietly, across hundreds of years.',
  'C': 'Ma’am, we wish you good health, long mornings and no due dates.',
  'E': 'And if you ever wonder what you leave behind, look round this hall. Yes, ma’am. We finished it. Thank you.'}),
 'road': ('TWO SECONDS', {
  'G': 'Good morning, everyone. I am Meera Joshi of the Road Safety Club.',
  'H': 'Please close your eyes. Count two seconds. One. Two. Now open them.',
  'P': 'On a road, those two seconds can cost a life. That is why I am here.',
  '1': 'At sixty kilometres an hour, a scooter covers more than thirty metres in two seconds. That is the length of this hall. A rider who looks at a phone for two seconds crosses it blind.',
  '2': 'We like to think that the danger is other people. Often it is our own message, our own song, our own hurry.',
  'C': 'So do three things. Put the phone in your bag before you start. Wear a helmet, and fasten it. And if the person driving you begins to text, say stop.',
  'E': 'No message is worth two seconds in the dark. Thank you.'}),
 'food': ('THE LONELIEST BIN', {
  'G': 'Good morning, respected teachers and dear friends. I am Farah Ali of Class 11.',
  'H': 'Yesterday I stood beside the canteen bin and watched. Rice went in. Rotis went in. One whole apple went in, with the sticker still on it.',
  'P': 'Today I want to speak for the food that we throw away.',
  '1': 'Two spoons of rice look like nothing. But we are six hundred. If each of us leaves thirty grams, that is eighteen kilos a day: enough for sixty plates.',
  '2': 'And it is not only rice. It is a farmer’s morning, a river’s water, a cook’s tired arms.',
  'C': 'The cure is easy. Take a little. Finish it. Then go back for more.',
  'E': 'Friends, let us make that bin the loneliest thing in the canteen. Thank you.'}),
 'joke': ('THE THIRD PERSON', {
  'G': 'Good morning, dear friends. I am Arjun Nair, your school captain.',
  'H': 'Every cruel joke needs three people: one who says it, one who is hurt, and one who laughs.',
  'P': 'I want to speak to the third person, because most days that is you or me.',
  '1': 'We say, “It was only a joke.” But a joke is funny for both. If one of them goes home and cannot sleep, it was something else.',
  '2': 'The third person has more power than we think. When nobody laughs, the show is over.',
  'C': 'So do not laugh. Do not forward it. Go and sit beside the one who was hurt. If it goes on, tell a teacher. That is not carrying tales. That is help.',
  'E': 'It takes three people to keep a cruel joke alive. It takes one to end it. Thank you.'}),
 'sleep': ('IN DEFENCE OF SLEEP', {
  'G': 'Good morning, respected teachers and dear friends. I am Zoya Khan of Class 11.',
  'H': 'How many of you slept for eight hours last night? I see four hands, and a great many yawns.',
  'P': 'I have come to defend the most unpopular thing in Class 11: sleep.',
  '1': 'Doctors say that people of our age need eight to ten hours. Many of us take six and call it hard work. But the sleeping brain is storing what we learnt by day. Without it, we pour water into a cracked pot.',
  '2': 'And what steals our sleep? Not only homework. Very often it is a small bright screen beside the pillow.',
  'C': 'So try this for one week. At ten o’clock, leave the phone in another room.',
  'E': 'Then ask me to put my question again. I want to see every hand. Thank you.'}),
 'gym': ('LIFT IT YOURSELF', {
  'G': 'Good morning, respected teachers and dear friends. I am Ishaan Gill of Class 11.',
  'H': 'Suppose a friend offers to go to the gym for you, every day, free. After a year, who is stronger?',
  'P': 'That is my question about homework done by a machine.',
  '1': 'I am not against these tools. I use them. They can explain a hard sum at midnight, when every teacher is asleep. That is a trainer.',
  '2': 'But when I copy the answer, I have sent somebody else to the gym. My page is full and my head is empty. And in the examination hall I shall sit alone.',
  'C': 'So let us keep one rule. Try first. Ask second. Then close the screen and write it again yourself.',
  'E': 'Use the trainer, friends. But lift the weight yourself. Thank you.'}),
 'fail': ('UNFOLD THE PAPER', {
  'G': 'Good morning, respected teachers and dear friends. I am Ananya Sen of Class 11.',
  'H': 'Last year I failed a maths test. Eleven out of forty. I folded the paper so small that it fitted in my fist.',
  'P': 'Today I want to unfold it, and talk about failing.',
  '1': 'A mark is a photograph. It shows where you stood at ten o’clock on one Tuesday. It does not show where you are going.',
  '2': 'When I opened that paper at last, I found nine marks lost in one chapter, and five lost in a hurry. It was not a judgement. It was a map.',
  'C': 'So when a paper hurts, do three things. Open it. Find one mistake. Ask one person to explain it.',
  'E': 'My next mark was twenty-three. It was not a great mark. But I did not fold the paper. Thank you.'}),
 'word': ('ONE WORD FROM HOME', {
  'G': 'Good morning, respected teachers and dear friends. I am Lakshmi Pillai of Class 11.',
  'H': 'My grandmother has one word for the smell of the first rain on dry ground. In English I need nine.',
  'P': 'Today is Mother Language Day, and I want to speak for the words we have at home.',
  '1': 'Some of us are shy of them. We answer our grandparents in English, and something small closes in their faces.',
  '2': 'Yet nobody has to choose. English opens the door to the world. Our own language tells us who is walking through it.',
  'C': 'So this evening, ask the oldest person at home for one word that you do not know. Write it down. Use it tomorrow.',
  'E': 'A language does not die in a museum. It dies at the dinner table. Let us keep ours alive there. Thank you.'}),
}
ORDER = 'GHP12CE'
def wc(s): return len([w for w in re.split(r'[\s]+', s) if re.search(r'\w', w)])
def count(k): return sum(wc(SPEECH[k][1][p]) for p in ORDER)
def sentences(k): return [s for s in re.split(r'(?<=[.?!])\s+', ' '.join(SPEECH[k][1][p] for p in ORDER).replace('”', '').replace('“', '')) if s]


def head(x, y, gold=False):
    return f'<circle cx="{x}" cy="{y}" r="15" ' + (GF if gold else 'fill="currentColor" fill-opacity="0.1"') + '/>' + P(f'M{x-21},{y+40}q0,-20 21,-20q21,0 21,20')

def ear():
    """a page can be read again; a voice goes past once"""
    b = T(10, 18, 'a reader', z=13, b=True) + T(10, 124, 'a listener', z=13, b=True)
    for i in range(5):
        x = 78 + i*40
        b += R(x, 32, 32, 30, 'plain', 3) + T(x+16, 52, str(i+1), 'middle', 13)
        op = (.18, .28, .4, .6, 1)[i]
        b += f'<g opacity="{op}">' + R(x, 138, 32, 30, 'gap', 3) + T(x+16, 158, str(i+1), 'middle', 13) + '</g>'
    b += P('M250,68q-50,28 -108,4m9,8l-10,-9l13,-3', 1.5) + T(196, 101, 'goes back to read it again', 'middle', 12)
    b += head(36, 46) + head(36, 152) + P('M288,47h16m-5,-4l5,4l-5,4', 1.3) + P('M288,153h16m-5,-4l5,4l-5,4', 1.3)
    b += R(308, 32, 36, 30, 'gold', 3) + T(326, 52, 'all', 'middle', 12) + R(308, 138, 36, 30, 'gold', 3) + T(326, 158, 'one', 'middle', 12)
    b += T(196, 190, 'each line has gone when the next one comes', 'middle', 12)
    return svg(354, 200, 'A reader meets five lines and can go back to any of them, so all can be kept. A listener hears five lines once each; they fade, and one thing is carried home', b)


NAMES = (('G', 'Greeting', 'who is here, who I am'), ('H', 'Hook', 'How long is ten minutes?'), ('P', 'Purpose', '… ten minutes a day, for a book'), ('1', 'Point 1', 'why so little? 60 hours a year'), ('2', 'Point 2', 'why a book? you stay in one life'), ('C', 'Call', 'choose, carry, open'), ('E', 'Last line, thanks', 'Ten minutes. That is all I ask.'))
def parts():
    y, b = 8, ''
    for k, n, s in NAMES:
        w = wc(SPEECH['read'][1][k]); h = max(43, w*1.75); gold = k in 'PE'
        b += R(8, y, 286, h-4, 'gold' if gold else ('u' if k in '12' else 'plain'), 3) + T(18, y+h/2-3, n, z=13, b=True) + T(18, y+h/2+12, s, z=11.5) + T(286, y+h/2+3, str(w), 'end', 14, True)
        b += P(f'M296,{y+h/2-2:g}H330', 1, ' stroke-dasharray="1 3"')
        MID.append(round(y+h/2-2)); y += h
    b += T(286, y+14, f'{count("read")} words', 'end', 13, True)
    return svg(358, round(y+22), 'The parts of a speech as blocks, taller when they have more words: greeting, hook, purpose, point one, point two, call, last line and thanks. The purpose and the last line are gold', b)
MID = []


def plan():
    jot = [('good for English', 0), ('10 min × 365 = 60 h', 1), ('famous people read', 0), ('phone: many lives, 1 s', 1), ('history of printing', 0), ('bad for the eyes?', 0)]
    b = '<g data-step="1">' + R(112, 8, 126, 30, 'u', 15) + T(175, 28, 'Reading', 'middle', 15, True) + '</g><g data-step="2">'
    pos = [(8 + (i % 2)*172, 56 + (i//2)*36) for i in range(6)]
    for (s, k), (x, y) in zip(jot, pos): b += R(x, y, 162, 28, 'plain') + T(x+81, y+18.5, s, 'middle', 12)
    b += '</g><g data-step="3">'
    for (s, k), (x, y) in zip(jot, pos):
        b += P(f'M{x+8},{y+14}h146', 2.4) if not k else R(x-2, y-2, 166, 32, 'open', 6, 2.6)
    b += '</g><g data-step="4">' + P('M175,166v12m-5,-5l5,5l5,-5', 1.6) + R(20, 184, 310, 32, 'gold') + T(175, 205, 'Give a book ten minutes a day.', 'middle', 14, True) + '</g>'
    return svg(350, 224, 'From a topic to one sentence. The topic Reading, six jotted ideas, four of them crossed out and two kept, and then one sentence: give a book ten minutes a day', b)


def curve():
    b = P('M34,12V140H338', 1.5) + T(186, 160, 'order in which the words were heard', 'middle', 12) + T(40, 20, 'remembered', z=12)
    import math
    f = lambda t: 118 - (66*math.exp(-t*9) + 88*math.exp(-(1-t)*9))
    pts = [(44+i*2.9, f(i/100)) for i in range(101)]
    for a, c in ((0, 21), (80, 101)):
        q = pts[a:c]; b += f'<path d="M{q[0][0]:.1f},139' + ''.join(f'L{x:.1f},{y:.1f}' for x, y in q) + f'L{q[-1][0]:.1f},139z" fill="{GOLD}" fill-opacity="0.5" stroke="none"/>'
    b += '<path d="M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '" stroke-width="2.4"/>'
    b += T(76, 131, 'first', 'middle', 12.5, True) + T(310, 131, 'last', 'middle', 12.5, True) + T(188, 108, 'the middle', 'middle', 12)
    return svg(350, 168, 'A curve that is high at the beginning, low and flat in the middle and highest at the end: the first and the last words of a list are remembered best', b)


def beats():
    """one bar for each sentence of the reading speech, as tall as its words"""
    L = [wc(s) for s in sentences('read')]; n = len(L); w = 322/n; b = P('M14,106H340', 1.4)
    for i, v in enumerate(L):
        b += f'<rect x="{16+i*w:.1f}" y="{106-v*6.6:.1f}" width="{w-4:.1f}" height="{v*6.6:.1f}" rx="1.5" ' + (f'fill="{GOLD}"' if v <= 4 else 'fill="currentColor" fill-opacity="0.16"') + ' stroke-width="1.1"/>' + T(16+i*w+(w-4)/2, 120, str(v), 'middle', 10.5)
    return svg(350, 128, 'The sentences of the reading speech as bars, with their number of words: ' + ', '.join(map(str, L)) + '. The short ones are gold', b)


def stories():
    b = T(10, 18, 'remembered ten minutes later, out of 100 listeners', z=12.5, b=True)
    for y, v, s, k in ((38, 63, 'a story from the talk', 'gold'), (92, 5, 'any single number', 'u')): b += T(10, y, s, z=12.5) + R(10, y+8, v*4.2, 24, k, 2) + T(18+v*4.2, y+26, str(v), z=14, b=True)
    return svg(330, 130, 'Two bars. Of every hundred listeners 63 remembered a story and 5 remembered any single number', b)


def hall():
    b = ''
    for r in range(5):
        for c in range(20):
            g = c % 5 == 2
            b += f'<circle cx="{16+c*16.6:.1f}" cy="{16+r*17}" r="6" ' + (GF if g else 'fill="currentColor" fill-opacity="0.12" stroke-width="1"') + '/>'
    return svg(348, 100, 'A hall of a hundred seats in five rows. One seat in every five is gold', b)


def people():
    b = ''
    for i, s in enumerate(('of', 'by', 'for')):
        x, y = 12+i*112, 84-i*28
        b += R(x, y, 104, 40, 'plain', 4) + T(x+12, y+25, s, z=15, b=True) + R(x+40, y+7, 60, 26, 'gold', 3) + T(x+70, y+24.5, 'the people', 'middle', 11)
    return svg(350, 134, 'Three rising steps: of the people, by the people, for the people. The words the people are gold on each', P('M8,128H342', 1.2) + b)


def c_hosts():
    b = ''
    for i, (a, c) in enumerate((('Good', 'Greeting'), ('Hosts', 'Hook'), ('Pour', 'Purpose'), ('People', 'Points'), ('Cold', 'Call'), ('Tea', 'Thanks'))): b += T(16, 28+i*22, a, z=14, b=True) + P(f'M84,{23+i*22}h22m-5,-4l5,4l-5,4', 1.2) + T(118, 28+i*22, c, z=13.5)
    return svg(240, 152, 'Good hosts pour people cold tea stands for greeting, hook, purpose, points, call, thanks', R(4, 6, 232, 142, 'open', 2, 1.8) + b)
def c_snaq():
    b = R(6, 8, 24, 100, 'gold', 4)
    for i, (a, c, d) in enumerate((('S', 'story', 'eleven days late'), ('N', 'number', '18 kilos a day'), ('A', 'act', 'close your eyes'), ('Q', 'question', 'how long is …?'))): b += T(18, 28+i*24, a, 'middle', 16, True) + T(36, 27+i*24, c, z=13) + T(234, 27+i*24, d, 'end', 12)
    return svg(240, 116, 'SNAQ: story, number, act, question, each with an example', b)
def c_three():
    b = ''
    for i, (a, d) in enumerate((('What?', 'what happens'), ('So what?', 'why it touches us'), ('Now what?', 'one thing to do'))): b += R(6, 8+i*38, 92, 30, 'gold' if i == 2 else 'plain') + T(52, 28+i*38, a, 'middle', 13.5, True) + T(108, 28+i*38, d, z=13)
    return svg(240, 124, 'Three questions: what, so what, now what, with their meaning', b)
def c_sign():
    b = P('M30,8V132', 3)
    for i, s in enumerate(('But why does it matter?', 'So what can we do?', 'Let me end where I began.')): b += f'<path d="M30,{14+i*40}H210l18,14l-18,14H30z" ' + (GF if i == 2 else 'fill="currentColor" fill-opacity="0.08"') + '/>' + T(40, 32.5+i*40, s, z=12.5)
    return svg(240, 138, 'A signpost with three arms: but why does it matter, so what can we do, let me end where I began', b)
def c_we():
    b = T(60, 20, 'from above', 'middle', 13, True) + T(180, 20, 'beside you', 'middle', 13, True)
    for i, (a, c) in enumerate((('You people waste', 'We waste'), ('One must sleep', 'Let us sleep'), ('You should stop', 'Try it with me'))): b += R(4, 30+i*32, 110, 26, 'gap') + T(59, 47.5+i*32, a, 'middle', 12) + box(126, 30+i*32, 110, c, 'gold', 12.5)
    return svg(240, 130, 'On the left three scolding lines, on the right the same ideas with we, us and me', b)
def c_time():
    b = R(14, 40, 53, 34, 'u', 2) + R(67, 40, 132, 34, 'gold', 2) + R(199, 40, 27, 34, 'plain', 2)
    for x, n, s in ((40, '3', 'plan'), (133, '8', 'write'), (212, '1', 'hear it')): b += T(x, 62, n, 'middle', 15, True) + T(x, 94, s, 'middle', 12)
    return svg(240, 108, 'Twelve minutes as a bar: three to plan, eight to write, one to hear it', b + T(120, 26, 'twelve minutes', 'middle', 12.5, True))
def c_circle():
    b = P('M53,48C70,14 170,14 187,46m-9,-5l9,5l3,-10', 2) + P('M187,106C170,138 70,138 53,108m-3,10l3,-10l9,4', 2, f' style="stroke:{GOLD}"')
    b += R(14, 52, 78, 30, 'plain') + T(53, 71, 'bus stop', 'middle', 13) + R(148, 52, 78, 30, 'gold') + T(187, 71, 'bus stop', 'middle', 13) + T(53, 100, 'first lines', 'middle', 12) + T(187, 100, 'last lines', 'middle', 12)
    return svg(240, 138, 'The bus stop of the first lines comes back in the last lines, drawn as a circle', b)


ALL = {'ear': ear, 'parts': parts, 'plan': plan, 'curve': curve, 'beats': beats, 'stories': stories, 'hall': hall, 'people': people, 'c-hosts': c_hosts, 'c-snaq': c_snaq, 'c-three': c_three, 'c-sign': c_sign, 'c-we': c_we, 'c-time': c_time, 'c-circle': c_circle}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in ALL.items(): open(f'{out}/{n}.svg', 'w').write(f())
    for k in SPEECH: print(k, count(k), '' if 120 <= count(k) <= 150 else 'OUT OF RANGE')
    print('pins y', MID, 'sentences', [wc(s) for s in sentences('read')])
