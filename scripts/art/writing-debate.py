"""Drawings and model debates for Class 11 English Core, writing-debate (CLAUDE.md §4c).
python3 scripts/art/writing-debate.py <out folder> writes the notes figures and the card drawings as .svg and prints the length of every model debate.
Gold has one meaning: your answer to the other side."""
import importlib.util, os, re, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box
HELLO = 'Honourable judges, respected teachers, worthy opponents and dear friends. '

# part keys: G greeting, S stand, 1 and 2 reasons, O objection, A answer, C close and thanks
DEBATE = {
 'phoneF': ('FOR THE MOTION: PHONES SHOULD BE BANNED IN SCHOOLS', {
  'G': HELLO + 'I am Kavya Rao.',
  'S': 'I speak for the motion that mobile phones should be banned in schools.',
  '1': 'My first reason is attention. A lesson is one thought, forty minutes long. One buzz breaks it, and not only for the owner. The whole row looks round.',
  '2': 'My second reason is the lunch break. Where there are phones, there are heads bent over plates. Where there are none, there is noise. That noise is friendship.',
  'O': 'My opponents will say that parents must be able to reach us. That is a fair worry.',
  'A': 'But the school office has a telephone, and its battery never runs out. In an emergency a calm adult answers, not a child in the middle of a test.',
  'C': 'Let the phone wait at home for six hours. It will still be there. Our school days will not. Thank you.'}),
 'phoneA': ('AGAINST THE MOTION: PHONES SHOULD BE BANNED IN SCHOOLS', {
  'G': HELLO + 'I am Imran Sheikh.',
  'S': 'I speak against the motion. Phones in school need rules, not a ban.',
  '1': 'First, a ban teaches nothing. At eighteen we shall all carry a phone into a college or an office. Who will have shown us how to leave it alone?',
  '2': 'Secondly, a phone is also a dictionary, a map and a microscope. For a classmate who cannot see the board, its camera is a pair of eyes.',
  'O': 'My worthy opponent says that one buzz breaks a lesson. I agree.',
  'A': 'So let it not buzz. Switched off, in the bag, out only when the teacher asks: that rule stops the noise and keeps the tool.',
  'C': 'We did not ban the bicycle because children fell off it. We taught them to ride. Let us teach this too. Thank you.'}),
 'junk': ('FOR THE MOTION: NO JUNK FOOD IN SCHOOL CANTEENS', {
  'G': HELLO + 'I am Harpreet Gill.',
  'S': 'I speak for the motion that junk food should not be sold in school canteens.',
  '1': 'My first reason is the food itself. A packet of chips is mostly starch, oil and salt. It fills us for an hour and feeds us with almost nothing.',
  '2': 'My second reason is the place. We learn about a balanced diet in Room 12, and we buy the opposite beside Room 14. Which lesson do we remember?',
  'O': 'Some will say that we are old enough to choose for ourselves. I agree that we should choose.',
  'A': 'But look at the counter today. Everything on it is fried. That is no choice at all. Put chana, fruit and idlis there, and we can begin.',
  'C': 'The school guards our books and our bones. Let it guard our lunch as well. Thank you.'}),
 'home': ('AGAINST THE MOTION: HOMEWORK SHOULD BE ABOLISHED', {
  'G': HELLO + 'I am Tenzin Bhutia.',
  'S': 'I speak against the motion that homework should be abolished.',
  '1': 'First, learning needs a second visit. What was clear at eleven in the morning is misty by night. Five sums in the evening tell us whether we understood, or only nodded.',
  '2': 'Secondly, homework is the one lesson with no teacher in it. There we learn to begin, to be stuck, and to go on.',
  'O': 'My opponents will speak of tired children and three hours of copying. They are right about the copying.',
  'A': 'But that is a case against bad homework, not against homework. We do not close the kitchen because one dinner was burnt. Give less. Give what makes us think.',
  'C': 'So do not abolish it. Mend it. Thirty good minutes are worth more than three sleepy hours. Thank you.'}),
 'zoo': ('FOR THE MOTION: ZOOS SHOULD BE CLOSED', {
  'G': HELLO + 'I am Nandini Bose.',
  'S': 'I speak for the motion that zoos should be closed.',
  '1': 'First, look at the tiger. In the forest it walks for kilometres in a night. In the cage it walks eight steps, turns, and walks eight steps. That is not a tiger. It is a photograph that breathes.',
  '2': 'Secondly, what do children learn there? That a wild animal is a thing to shout at on a Sunday.',
  'O': 'My worthy opponents will remind you that zoos have saved some species from dying out. It is true, and I honour that work.',
  'A': 'But it needs breeding centres and forests. It does not need a cage, a crowd and a ticket window.',
  'C': 'So keep the science and close the show. Let us leave a forest in which a tiger can be seen. Thank you.'}),
 'space': ('AGAINST THE MOTION: SPACE RESEARCH WASTES A POOR COUNTRY’S MONEY', {
  'G': HELLO + 'I am Aditya Kulkarni.',
  'S': 'I speak against the motion.',
  '1': 'First, a satellite looks down, not up. In 2019 Cyclone Fani came towards Odisha. Satellites watched it for days, and more than a million people were moved to safety in time.',
  '2': 'Secondly, think of the cost. Out of every hundred rupees that our government spends, space takes less than one.',
  'O': 'My opponents ask how we can look at the moon while a child is hungry. It is the right question.',
  'A': 'But that child’s parents may fish or farm, and both look at the sky before they look at anything else. For them, a forecast is food.',
  'C': 'A poor country cannot afford waste. It can afford even less to be blind. Thank you.'}),
 'dress': ('FOR THE MOTION: SCHOOL UNIFORM SHOULD BE COMPULSORY', {
  'G': HELLO + 'I am Zainab Ansari.',
  'S': 'I speak for the motion that school uniform should be compulsory.',
  '1': 'First, a uniform hides the price tag. In our own clothes, every morning is a small fashion show, and somebody always loses. In a uniform nobody can tell whose family owns a car.',
  '2': 'Secondly, it saves us a decision. At six in the morning there is nothing to choose. We dress, and think about something better.',
  'O': 'The other side will say that a uniform hides who we are.',
  'A': 'It hides only what we bought. Look at any class photograph. Forty white shirts, and you still know at once who is the joker and who is the singer.',
  'C': 'Clothes are the easiest way to be different. Let us choose a harder one. Thank you.'}),
 'online': ('AGAINST THE MOTION: ONLINE CLASSES CAN REPLACE THE CLASSROOM', {
  'G': HELLO + 'I am Rhea Mathew.',
  'S': 'I speak against the motion.',
  '1': 'First, a classroom answers a question that nobody has asked. A teacher sees one lost face among thirty, and explains again. On a screen there are thirty small squares, and most are switched off.',
  '2': 'Secondly, school is not only lessons. It is the queue, the quarrel, and making peace before the bell. Nobody has learnt to share a bench by video.',
  'O': 'My opponents will say that online classes reach a village with no teacher. They do, and I am glad.',
  'A': 'But that is a reason to use them where there is nothing else. A lifeboat is a wonderful thing. Nobody wants to live in one.',
  'C': 'Let the screen help the classroom. Let it never replace it. Thank you.'}),
 'open': ('FOR THE MOTION: EXAMINATIONS SHOULD BE OPEN-BOOK', {
  'G': HELLO + 'I am Sana Qureshi.',
  'S': 'I speak for the motion that examinations should be open-book.',
  '1': 'First, real work is open-book. A doctor checks a dose. An engineer looks up a table. Nobody calls it cheating. We call it care.',
  '2': 'Secondly, it changes the question. With the book on the desk, no examiner can ask us to repeat a definition. We must be asked what we can do with it.',
  'O': 'Some will say that with the book open, nobody will study.',
  'A': 'Try it once. In three hours there is time to look up two things, not twenty. A student who has never opened the book will spend the whole examination hunting for the page.',
  'C': 'Memory is a good servant. Let us stop examining the servant, and examine the mind. Thank you.'}),
}
ORDER = 'GS12OAC'
def wc(s): return len([w for w in re.split(r'[\s]+', s) if re.search(r'\w', w)])
def count(k): return sum(wc(DEBATE[k][1][p]) for p in ORDER)


def motion():
    """the sentence pulled apart; pins sit at the foot of each dotted line"""
    b = ''
    for x, w, s in ((6, 104, 'Mobile phones'), (116, 76, 'should be'), (198, 62, 'banned'), (266, 80, 'in schools')):
        b += R(x, 14, w, 32, 'u') + T(x+w/2, 35, s, 'middle', 13.5, True) + P(f'M{x+w/2:g},48V82', 1.1, ' stroke-dasharray="1 3"')
    return svg(352, 104, 'The motion Mobile phones should be banned in schools, cut into four parts: the thing, should be, banned, in schools. A dotted line hangs from each part', b)


def cols():
    b = '<g data-step="1">' + R(40, 6, 270, 28, 'u', 14) + T(175, 25, 'Phones should be banned in schools', 'middle', 13, True) + '</g><g data-step="2">'
    b += T(88, 54, 'my side: for', 'middle', 12.5, True) + T(262, 54, 'their side: against', 'middle', 12.5, True) + P('M175,44V88', 1, ' stroke-dasharray="4 3"')
    L = ('one buzz, one lost row', 'bent heads at lunch', 'phones cost money'); Q = ('a map, a dictionary', 'parents must reach us', 'everybody has one')
    for i in range(3): b += R(6, 62+i*34, 160, 27, 'plain') + T(86, 80+i*34, L[i], 'middle', 12) + R(184, 62+i*34, 160, 27, 'plain') + T(264, 80+i*34, Q[i], 'middle', 12)
    b += '</g><g data-step="3">' + R(181, 93, 166, 33, 'open', 6, 2.8) + '</g><g data-step="4">' + P('M14,143.5h144', 2.4) + P('M181,110C170,112 175,136 175,162m-6,-8l6,8l6,-8', 1.8)
    b += R(6, 167, 210, 30, 'gold') + T(111, 186.5, 'The school office has a telephone.', 'middle', 12, True) + '</g>'
    return svg(350, 204, 'Two columns under the motion, three reasons for and three against. The strongest reason of the other side is ringed: parents must reach us. An arrow leads from it to a gold box: the school office has a telephone', b)


NAMES = (('G', 'Greeting', 'judges, teachers, opponents, friends'), ('S', 'Stand', 'I speak for the motion …'), ('1', 'Reason 1', 'attention: one buzz, one lost row'), ('2', 'Reason 2', 'lunch: noise is friendship'), ('O', 'Objection', 'parents must be able to reach us'), ('A', 'Answer', 'the school office has a telephone'), ('C', 'Close, thanks', 'let the phone wait at home'))
MID = []
def parts():
    y, b = 8, ''
    for k, n, s in NAMES:
        w = wc(DEBATE['phoneF'][1][k]); h = max(43, w*1.75)
        b += R(8, y, 286, h-4, 'gold' if k == 'A' else ('u' if k in '12' else ('gap' if k == 'O' else 'plain')), 3) + T(18, y+h/2-3, n, z=13, b=True) + T(18, y+h/2+12, s, z=11.5) + T(286, y+h/2+3, str(w), 'end', 14, True)
        b += P(f'M296,{y+h/2-2:g}H330', 1, ' stroke-dasharray="1 3"'); MID.append(round(y+h/2-2)); y += h
    b += T(286, y+14, f'{count("phoneF")} words', 'end', 13, True)
    return svg(358, round(y+22), 'The parts of a debate as blocks: greeting, stand, reason one, reason two, objection, answer, close and thanks. The answer is gold', b)


def pillars():
    b = R(10, 20, 180, 34, 'u') + T(100, 41.5, 'A ban helps us to listen.', 'middle', 12.5, True)
    for x, a, c in ((20, 'because', 'one buzz'), (110, 'for example', 'yesterday')): b += R(x, 54, 70, 72, 'plain', 2) + T(x+35, 84, a, 'middle', 11.5, True) + T(x+35, 102, c, 'middle', 11.5)
    b += P('M4,127H200', 1.8) + T(100, 148, 'a reason', 'middle', 13, True)
    b += '<g transform="rotate(14 290 90)">' + R(222, 76, 126, 30, 'u') + T(285, 95.5, 'Phones are bad.', 'middle', 12.5, True) + '</g>' + P('M222,127H350', 1.8) + T(286, 148, 'an opinion', 'middle', 13, True)
    return svg(354, 158, 'On the left a claim rests like a beam on two pillars, because and for example. On the right a claim with no pillars is falling', b)


def straw():
    def man(x, s, d=''): return f'<circle cx="{x}" cy="62" r="15" {s}{d}/>'
    solid = 'fill="currentColor" fill-opacity="0.14"'
    b = man(70, solid) + P('M44,126q0,-40 26,-40q26,0 26,40z', 1.6, ' fill="currentColor" fill-opacity="0.14"')
    b += R(4, 6, 148, 28, 'plain') + T(78, 24.5, 'Fewer tests, better ones.', 'middle', 11.5) + T(70, 146, 'what they said', 'middle', 12.5, True)
    b += man(272, 'fill="none" stroke-dasharray="3 3"') + P('M272,78V128M238,92H306', 2.6)
    for x in (238, 306): b += P(f'M{x},92l{-9 if x < 272 else 9},-6m{9 if x < 272 else -9},6l{-11 if x < 272 else 11},0m{11 if x < 272 else -11},0l{-8 if x < 272 else 8},7', 1.2)
    b += P('M272,48l-9,-9m9,9l0,-12m0,12l9,-9', 1.2) + P('M262,128l10,-12l10,12', 1.2)
    b += R(206, 6, 138, 28, 'gap') + T(275, 24.5, 'No tests at all!', 'middle', 11.5) + T(272, 146, 'what you answer', 'middle', 12.5, True)
    b += P('M168,104H226m-10,-7l10,7l-10,7', 2.2) + T(188, 92, 'your blow', 'middle', 11.5)
    return svg(350, 156, 'On the left a real person who says: fewer tests, better ones. On the right a scarecrow of straw that says: no tests at all. The arrow of your answer flies at the scarecrow and never touches the person', b)


def answers():
    b = ''
    for i, (h, s) in enumerate((('Not so', 'the fact is wrong'), ('Outweighed', 'true, but smaller'), ('Turned', 'true, and it helps us'))):
        x = 4+i*117; b += R(x, 4, 110, 146, 'open', 6) + T(x+55, 24, h, 'middle', 13.5, True) + T(x+55, 142, s, 'middle', 10.5)
    b += P('M14,76H50', 2.2) + P('M62,76H72', 1.4, ' stroke-dasharray="2 4"') + f'<path d="M52,58l8,36" stroke-width="5" style="stroke:{GOLD}"/>' + R(80, 52, 24, 48, 'plain', 3) + T(36, 112, 'their point', 'middle', 10.5)
    b += P('M176,48V112M160,112H192', 2) + P('M142,58L210,74', 2.2) + P('M142,58v10M210,74v10', 1.1) + R(130, 68, 24, 14, 'plain', 2) + R(192, 84, 36, 24, 'gold', 2) + T(142, 96, 'theirs', 'middle', 10.5) + T(210, 122, 'ours', 'middle', 10.5)
    b += P('M252,64H306', 2.2) + f'<path d="M306,64C336,64 336,98 306,98H258m10,-8l-10,8l10,8" stroke-width="3" style="stroke:{GOLD}"/>' + T(276, 54, 'their point', 'middle', 10.5) + T(292, 120, 'back again', 'middle', 10.5)
    return svg(356, 156, 'Three ways to answer. Not so: the arrow of their point is cut before it lands. Outweighed: a balance on which our side is heavier. Turned: their arrow is bent round and flies back', b)


def doubled():
    b = ''
    for k, (ox, n, s) in enumerate(((20, 1, 'last year: 1 in 100'), (200, 2, 'this year: 2 in 100'))):
        for r in range(10):
            for c in range(10):
                on = (r, c) in ((4, 4), (4, 5))[:n]
                b += f'<circle cx="{ox+c*14}" cy="{14+r*12}" r="4.2" ' + ('class="uf" fill="currentColor"' if on else 'fill="currentColor" fill-opacity="0.1"') + ' stroke-width="0.9"/>'
        b += T(ox+63, 146, s, 'middle', 12.5, True)
    return svg(346, 154, 'Two squares of a hundred dots. In the first one dot is filled, in the second two dots are filled', b)


def clash():
    b = T(70, 16, 'for a ban', 'middle', 13, True) + T(286, 16, 'against a ban', 'middle', 13, True)
    rows = (('one buzz, one lost row', 'switch it off, in the bag', 1), ('the office telephone', 'parents must reach us', 1), ('bent heads at lunch', '', 0), ('', 'a ban teaches nothing', 0))
    for i, (l, r, g) in enumerate(rows):
        y = 26+i*38
        if l: b += R(4, y, 138, 28, 'gold' if (g and i == 1) else 'plain') + T(73, y+18.5, l, 'middle', 11.5)
        if r: b += R(214, y, 142, 28, 'gold' if (g and i == 0) else 'plain') + T(285, y+18.5, r, 'middle', 11.5)
        if g: b += P(f'M146,{y+14}H210m-8,-5l8,5l-8,5m-48,-10l-8,5l8,5', 1.8)
        else: b += P(f'M{146 if l else 210},{y+14}h{52 if l else -52}', 1.3, ' stroke-dasharray="3 4"') + T(206 if l else 150, y+19, '?', 'middle', 15, True)
    return svg(360, 180, 'The two debates side by side. One buzz meets switch it off; parents must reach us meets the office telephone; the two answers are gold. Bent heads at lunch and a ban teaches nothing meet nothing, and a question mark stands there', b)


def c_samosa():
    b = ''
    for i, (a, c) in enumerate((('Good', 'Greeting'), ('Samosas', 'Stand'), ('Rarely', 'Reasons'), ('Outlive', 'Objection'), ('A', 'Answer'), ('Class', 'Close'))):
        y = 24+i*22
        b += (R(110, y-14, 104, 20, 'gold', 3) if i == 4 else '') + T(14, y, a, z=14, b=True) + P(f'M84,{y-5}h20m-5,-4l5,4l-5,4', 1.2) + T(118, y, c, z=13.5)
    return svg(240, 148, 'Good samosas rarely outlive a class stands for greeting, stand, reasons, objection, answer, close', R(4, 4, 232, 140, 'open', 2, 1.8) + b)
def c_fall():
    b = ''
    for i, (a, c) in enumerate((('the crowd', 'Everybody does it.'), ('the slide', 'If one, then ruin.'), ('two doors', 'Only this, or that.'), ('one case', 'I know a man who …'), ('the person', 'Look who is talking!'))): b += R(4, 6+i*28, 84, 23, 'plain', 3) + T(46, 22+i*28, a, 'middle', 12.5, True) + T(98, 22+i*28, c, z=12.5)
    return svg(240, 148, 'Five weak arguments: the crowd, the slide, two doors, one case, the person, each with an example', b)
def c_three():
    b = ''
    for i, (a, c) in enumerate((('vada', 'to find the truth'), ('jalpa', 'to win by any trick'), ('vitanda', 'only to pull down'))): b += R(6, 8+i*38, 84, 30, 'gold' if i == 0 else 'plain') + T(48, 28+i*38, a, 'middle', 14, True) + T(100, 28+i*38, c, z=13)
    return svg(240, 124, 'Three kinds of debate in the Nyaya Sutra: vada to find the truth, jalpa to win, vitanda only to pull down', b)
def c_words():
    b = ''
    for i, (a, c) in enumerate((('speak', 'for / against the motion'), ('agree', 'with a person, to a plan'), ('object', 'to a rule'), ('prefer', 'this to that'), ('discuss', 'a topic (no “about”)'))): b += T(8, 24+i*25, a, z=13.5, b=True) + T(68, 24+i*25, c, z=13) + P(f'M8,{31+i*25}H232', .7, ' stroke-opacity="0.35"')
    return svg(240, 140, 'Words and their partners: speak for or against, agree with a person and to a plan, object to, prefer this to that, discuss a topic', b)
def c_time():
    b = R(14, 40, 71, 34, 'u', 2) + R(85, 40, 123, 34, 'plain', 2) + R(208, 40, 18, 34, 'gold', 2)
    for x, n, s in ((49, '4', 'plan'), (146, '7', 'write'), (217, '1', 'check')): b += T(x, 62, n, 'middle', 15, True) + T(x, 94, s, 'middle', 12)
    return svg(240, 108, 'Twelve minutes as a bar: four to plan, seven to write, one to check the answer', b + T(120, 26, 'twelve minutes', 'middle', 12.5, True))
def c_note():
    b = P('M30,10H180l30,24V126H30z', 1.8) + P('M180,10v24h30', 1.4) + T(44, 34, 'Against me:', z=13.5, b=True)
    for i, s in enumerate(('a fact that does not fit', 'write it down at once', 'the memory drops it')): b += T(44, 58+i*20, s, z=12.5)
    return svg(240, 134, 'A note headed Against me: a fact that does not fit, write it down at once, the memory drops it', b + f'<path d="M44,106H150" stroke-width="4" style="stroke:{GOLD}"/>')


ALL = {'motion': motion, 'cols': cols, 'parts': parts, 'pillars': pillars, 'straw': straw, 'answers': answers, 'doubled': doubled, 'clash': clash, 'c-samosa': c_samosa, 'c-fall': c_fall, 'c-three': c_three, 'c-words': c_words, 'c-time': c_time, 'c-note': c_note}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in ALL.items(): open(f'{out}/{n}.svg', 'w').write(f())
    for k in DEBATE: print(k, count(k), [wc(DEBATE[k][1][p]) for p in ORDER], '' if 120 <= count(k) <= 150 else 'OUT OF RANGE')
    print('pins y', MID)
