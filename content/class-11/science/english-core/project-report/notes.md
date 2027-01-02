# Project report: now you hold the scissors

On a January night in 1986, engineers and managers argued on the telephone. In the morning a space shuttle was to fly, and it was going to be freezing. Could the cold harm the rubber seals in its rockets? They looked at the earlier flights on which seals had been damaged. Those had happened in cool weather and in warm. So, it seemed, temperature did not decide.

```ng-figure
id: rp-seals
title: What was not on the table
svg:
<svg viewBox="0 0 350 270" role="img" aria-label="Two dot charts of shuttle flights by temperature. Above, only the seven flights with damaged seals: they seem to be spread from 12 to 24 degrees. Below, all 23 flights, with the sixteen undamaged ones in gold: these are all at 19 degrees or more. An arrow marks the launch day at about 2 degrees, far to the left" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="14" y="20" text-anchor="start" font-size="13" font-weight="700" fill="currentColor" stroke="none">Flights with damaged seals</text><path d="M26,84H338" stroke-width="1.2"/><path d="M34,84v5" stroke-width="1"/><text x="34" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">0°</text><path d="M87,84v5" stroke-width="1"/><text x="87" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">5°</text><path d="M140,84v5" stroke-width="1"/><text x="140" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">10°</text><path d="M193,84v5" stroke-width="1"/><text x="193" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">15°</text><path d="M246,84v5" stroke-width="1"/><text x="246" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">20°</text><path d="M299,84v5" stroke-width="1"/><text x="299" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">25°</text><circle cx="161.2" cy="77" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="182.4" cy="77" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="182.4" cy="66" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="214.2" cy="77" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="256.6" cy="77" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="256.6" cy="66" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="288.4" cy="77" r="4.8" fill="currentColor" stroke-width="1"/><path d="M55.2,50V81m-4,-7l4,7l4,-7" stroke-width="1.5"/><text x="49.2" y="44" text-anchor="start" font-size="11.5" fill="currentColor" stroke="none">that day</text><text x="14" y="162" text-anchor="start" font-size="13" font-weight="700" fill="currentColor" stroke="none">All the flights</text><path d="M26,226H338" stroke-width="1.2"/><path d="M34,226v5" stroke-width="1"/><text x="34" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">0°</text><path d="M87,226v5" stroke-width="1"/><text x="87" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">5°</text><path d="M140,226v5" stroke-width="1"/><text x="140" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">10°</text><path d="M193,226v5" stroke-width="1"/><text x="193" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">15°</text><path d="M246,226v5" stroke-width="1"/><text x="246" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">20°</text><path d="M299,226v5" stroke-width="1"/><text x="299" y="244" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">25°</text><circle cx="161.2" cy="219" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="182.4" cy="219" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="182.4" cy="208" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="214.2" cy="219" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="235.4" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="235.4" cy="208" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="235.4" cy="197" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="235.4" cy="186" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="246" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="256.6" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="256.6" cy="208" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="256.6" cy="197" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="256.6" cy="186" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="256.6" cy="175" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="267.2" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="277.8" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="288.4" cy="219" r="4.8" fill="currentColor" stroke-width="1"/><circle cx="288.4" cy="208" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="288.4" cy="197" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="288.4" cy="186" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="309.6" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="309.6" cy="208" r="4.8" fill="#E0B400" stroke-width="1"/><circle cx="320.2" cy="219" r="4.8" fill="#E0B400" stroke-width="1"/><path d="M55.2,192V223m-4,-7l4,7l4,-7" stroke-width="1.5"/><text x="49.2" y="186" text-anchor="start" font-size="11.5" fill="currentColor" stroke="none">that day</text><text x="338" y="262" text-anchor="end" font-size="11.5" fill="currentColor" stroke="none">°C</text></svg>
caption: Each dot is one flight, by the temperature that day. Gold: the flights that nobody brought into the talk.
part: 290, 48 | Seven flights | Cool days and warm days. It looks like chance.
part: 322, 186 | The sixteen with no damage | All of them on warmer days.
part: 78, 208 | The morning of the launch | About 2 °C, colder than any flight before.
```

Nobody had set beside them the flights on which *nothing* went wrong. Look at the second row. Below 18 degrees, every single flight had damage. *Challenger* was launched, and its seven astronauts did not come back.

Nobody needed to lie that night. Some of the engineers had even asked to wait for a warmer day. But something had been left out, and nobody said so.

A report leaves things out too. It must: you have weeks of work and 900 words. So you now hold the scissors, and with them one question to ask at every cut: **what have I left out, and does my reader know it?** In this chapter gold marks what the reader cannot see unless you say so.

:::tip You need from earlier
- **Meher's question and her trial evening:** from *Project plan*.
- **Cutting a passage down:** from *Note-making and summary*.
- **Does the number say that?** from *Case-based passage with charts*.
:::

## What the teacher holds

Five of your ten project marks are for what you write. It lives in a [[portfolio]], and each page in that file answers a question that the teacher would otherwise have to ask you.

```ng-fill
id: rp-pages
title: Which page answers it?
cols: The page | The teacher wonders
row: [[statement of purpose]] | What did you want to find out?
row: [[certificate]] | Did the school see this work?
row: [[action plan]] | Did you begin in November, or last night?
row: [[the report]] | So what did you find?
row: [[material evidence]] | How can I check it?
row: [[reflection]] | What did it do to *you*?
row: [[bibliography]] | Who helped you to know this?
```

```ng-mnemonic
id: rp-mango
title: The seven pages in order
trick: **P**lease **C**arry **A** **R**ipe **M**ango, **R**avi **B**hai!
meaning: **P**urpose, **C**ertificate, **A**ction plan, **R**eport, **M**aterial evidence, **R**eflection, **B**ibliography.
prompt: Name the seven parts of the project file in order.
```

The report, essay or script itself has **800 to 1,000 words**. CBSE names what teachers look at: the quality and accuracy of the content, clear ideas, language, something of your own, work done on time, and each member's share. Photographs are welcome *if possible*, so nobody loses marks for having none. And your school's own list beats this one.

Material [[evidence]] means the blank question sheet, your tally page, one page of rough notes, the [[transcript]] of a talk. It is the part that most students forget, and the cheapest to make: you have it already.

**In one breath:** Seven pages, each answering a question, with a report of 800 to 1,000 words in the middle.

## Put everything on the table

Before the first sentence, lay out all that you have. Our project from the last chapter goes on here. Its people are invented, to show the method; yours must be real. Meher has asked four families *who is missing from your album, and who decided it?* In each album she counted 40 pictures, and looked for the adult who appears least.

```ng-figure
id: rp-albums
title: Four albums, forty pictures each
svg:
<svg viewBox="0 0 350 220" role="img" aria-label="Four bars of forty pictures. Family A, mother: in 6, held the camera in 4, neither in 30. Family B, grandmother: in 11, held the camera in 0, neither in 29. Family C, father: in 9, held the camera in 21, neither in 10. Family D, mother: in 14, held the camera in 5, neither in 21." font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="10" y="32" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">Family A</text><text x="10" y="46" text-anchor="start" font-size="12" fill="currentColor" stroke="none">mother</text><rect x="104" y="20" width="33.6" height="26" rx="2" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><rect x="137.6" y="20" width="22.4" height="26" rx="2" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><rect x="160" y="20" width="168" height="26" rx="2" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="120.8" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">6</text><text x="148.8" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">4</text><text x="244" y="38" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">30</text><text x="10" y="74" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">Family B</text><text x="10" y="88" text-anchor="start" font-size="12" fill="currentColor" stroke="none">grandmother</text><rect x="104" y="62" width="61.6" height="26" rx="2" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><rect x="165.6" y="62" width="0" height="26" rx="2" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><rect x="165.6" y="62" width="162.4" height="26" rx="2" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="134.8" y="80" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">11</text><text x="246.8" y="80" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">29</text><text x="10" y="116" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">Family C</text><text x="10" y="130" text-anchor="start" font-size="12" fill="currentColor" stroke="none">father</text><rect x="104" y="104" width="50.4" height="26" rx="2" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><rect x="154.4" y="104" width="117.6" height="26" rx="2" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><rect x="272" y="104" width="56" height="26" rx="2" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="129.2" y="122" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">9</text><text x="213.2" y="122" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">21</text><text x="300" y="122" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">10</text><text x="10" y="158" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">Family D</text><text x="10" y="172" text-anchor="start" font-size="12" fill="currentColor" stroke="none">mother</text><rect x="104" y="146" width="78.4" height="26" rx="2" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><rect x="182.4" y="146" width="28" height="26" rx="2" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><rect x="210.4" y="146" width="117.6" height="26" rx="2" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="143.2" y="164" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">14</text><text x="196.4" y="164" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">5</text><text x="269.2" y="164" text-anchor="middle" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">21</text><rect x="10" y="194" width="16" height="16" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="32" y="207" text-anchor="start" font-size="12" fill="currentColor" stroke="none">in the picture</text><rect x="124" y="194" width="16" height="16" rx="3" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="146" y="207" text-anchor="start" font-size="12" fill="currentColor" stroke="none">held the camera</text><rect x="250" y="194" width="16" height="16" rx="3" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="272" y="207" text-anchor="start" font-size="12" fill="currentColor" stroke="none">neither</text></svg>
caption: One bar is one album. Gold: gaps that her first guess, "they held the camera", does not reach.
part: 300, 75 | Never behind the camera | Missing from 29 pictures, and Meher's guess explains none of them.
part: 252, 117 | Her guess was right here | Behind the camera in 21 of 31 gaps.
part: 320, 159 | Seen most, missing still | Even she is absent from 26 of 40.
```

A sheet like this shows what a notebook hides. The guess works in Family C and almost nowhere else. And three of the four missing people are women.

Now ask your table three things: *What is the biggest? What is the odd one out? What did I expect that isn't here?* The answers are your findings. Three or four are enough.

```ng-numerical
id: rp-share
title: How much does one album explain?
question: In a family's album the father is missing from {{g}} pictures. He held the camera for {{c}} of them. What percentage of the gaps does that explain?
var: g | 24 | 36 | 4
var: c | 6 | 21 | 3
answer: 100*c/g
unit: %
dp: 0
tol: 3
step: Divide by the gaps, not by all 40 pictures.
step: $\dfrac{ {{c}} }{ {{g}} }\times100=$ **{{100*c/g:0}} %**
```

```ng-draw
id: rp-draw-albums
title: Draw the four bars, then your own
svg: ref: notes#rp-albums
time: 8
```

**In one breath:** One page with every count on it comes first; your findings are its biggest thing, its odd one, and what is missing.

## One word in seventeen

Eight talks of fifteen minutes come to about 15,600 spoken words. The report has room for 900.

<figure class="fig" id="rp-cut">
<svg viewBox="0 0 350 214" role="img" aria-label="A large gold square for the 15,600 words that were said, and in its corner a small square for the 900 words of the report" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="12" width="190" height="190" rx="3" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><rect x="14" y="156.363" width="45.6365" height="45.6365" rx="2" fill="currentColor" fill-opacity="0.07" stroke-width="1.8"/><rect x="14" y="156.363" width="45.6365" height="45.6365" class="uf" fill="currentColor" fill-opacity="0.75"/><text x="216" y="52" text-anchor="start" font-size="13" fill="currentColor" stroke="none">all that was said:</text><text x="216" y="70" text-anchor="start" font-size="14" font-weight="700" fill="currentColor" stroke="none">15,600 words</text><text x="216" y="166" text-anchor="start" font-size="13" fill="currentColor" stroke="none">your report:</text><text x="216" y="184" text-anchor="start" font-size="14" font-weight="700" fill="currentColor" stroke="none">900 words</text><path d="M210,178H65.6365m8,-4l-8,4l8,4" stroke-width="1.3"/></svg>
<figcaption>Drawn to scale. Gold: what was said, and will never be read.</figcaption>
</figure>

That is one word in seventeen. So you are not *filling* 900 words, as it feels at midnight. You are choosing them. In 1656 Blaise Pascal excused himself at the end of a letter: he had made it longer only because he had had no time to make it shorter. Short takes longer. Write a long draft first, and plan an evening for the cutting.

Cut in three rounds. First whole stories that don't serve your question, even good ones. Then sentences that say a thing twice. Last, single words.

:::skeleton One answer, cut twice
**Her talk (46 words):** "See, that day, which day was it, the river one, all of them had sat down to eat, they were hungry, and I was giving, you know, I was giving the rice, so where will I be in the picture? I'm there only. See my hand."<br>**The draft (21 words):** At the picnic the grandmother was not in the picture, because she was serving rice to everybody when it was taken.<br>**The report (15 words):** At the left edge there is a steel ladle, and a wrist with two bangles.
:::

The last one is shortest, and it is the only one that you can *see*.

```ng-numerical
id: rp-cutdown
title: What fraction survives?
question: You have {{t}} talks of {{m}} minutes, at about 130 words a minute. Your report has 900 words. One word in how many survives?
var: t | 4 | 10 | 2
var: m | 10 | 20 | 5
let: w = t*m*130
answer: w/900
unit: words
dp: 1
tol: 3
step: Words spoken: ${{t}}\times{{m}}\times130={{w}}$
step: $\dfrac{ {{w}} }{900}=$ **one word in {{w/900:1}}**
```

```ng-video
id: rp-video-cut
title: How a writer cuts
youtube: https://www.youtube.com/watch?v=OtUyJjJ_Hik
channel: Purdue OWL
note: Then take one page of your own draft and a pencil, and take out every sixth word.
```

**In one breath:** You have seventeen times too many words, so cut stories first, then sentences, then single words.

## Do not cut what spoils your story

Meher asked where the missing person was, for each of 120 pictures.

<figure class="fig" id="rp-why">
<svg viewBox="0 0 350 182" role="img" aria-label="Four bars for 120 missing pictures: held the camera 30, cooking or serving 31, away from home 21, and in gold nobody remembers 38" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="10" y="20" text-anchor="start" font-size="13" font-weight="700" fill="currentColor" stroke="none">120 pictures without that person</text><text x="132" y="51" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">held the camera</text><rect x="142" y="34" width="138" height="25" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="272" y="51.5" text-anchor="end" font-size="13" font-weight="700" fill="currentColor" stroke="none">30</text><text x="132" y="87" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">cooking or serving</text><rect x="142" y="70" width="142.6" height="25" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="276.6" y="87.5" text-anchor="end" font-size="13" font-weight="700" fill="currentColor" stroke="none">31</text><text x="132" y="123" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">away from home</text><rect x="142" y="106" width="96.6" height="25" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="230.6" y="123.5" text-anchor="end" font-size="13" font-weight="700" fill="currentColor" stroke="none">21</text><text x="132" y="159" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">nobody remembers</text><rect x="142" y="142" width="174.8" height="25" rx="3" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="308.8" y="159.5" text-anchor="end" font-size="13" font-weight="700" fill="currentColor" stroke="none">38</text></svg>
<figcaption>The gold bar is the longest, and the easiest to leave out.</figcaption>
</figure>

How tempting to drop the last bar! The chart would look finished, and the kitchen would win. But watch what happens. Without the 38, "cooking or serving" is 31 out of 82, which is 38 per cent. With them it is 31 out of 120, or 26. The reader would carry home a bigger number, and never know why.

Keeping only the facts that suit you has a name, [[cherry-picking]]. You need not be a cheat to do it. You only have to be tired, and fond of your idea.

So give every awkward fact a sentence. "For 38 pictures nobody could remember, and I can say nothing about them." It costs you thirteen words, and it buys trust for all the others.

```ng-fill
id: rp-awkward
title: What is missing here?
cols: Missing | The report says
row: [[how many were asked]] | "Nine people said that the park is unsafe."
row: [[those who said no]] | "Everyone I spoke to was happy to talk."
row: [[the years before]] | "Sales fell in March, when the new shop opened."
row: [[how many joined]] | "Eleven students improved after they joined the class."
```

**In one breath:** The fact that spoils your story gets its own sentence, for a reader who finds it alone will trust nothing else.

## Cut, but tell

Some things you *should* leave out. In Family C two pictures had been taken from the album, and the family asked Meher not to write about them. That is their right, and it is what [[consent]] means: you promised it at the door.

But look at her total. She counted 16 empty places, and explains 14. A careful reader will add, and wonder. So she writes: *"I was asked not to write about them, and so I only say that they are there."*

An [[omission]] that is told is honest. The same omission in silence is a hole in the floor.

```ng-mnemonic
id: rp-kaato
title: The rule of the scissors
trick: **Kaato, par batao.**
meaning: Cut, but tell. Whatever you leave out, say that you left it out.
prompt: What do you owe the reader when you leave something out?
```

```ng-fill
id: rp-tell
title: Say it aloud
cols: The honest sentence | You left out
row: [["Two people did not wish to be quoted."]] | two talks
row: [["I have changed the names."]] | who they are
row: [["I counted only paper pictures."]] | everything on phones
row: [["One page of notes was lost."]] | a talk that you cannot prove
```

**In one breath:** Kaato, par batao: cut what you must, and tell the reader that you did.

## Headings that say something

Most reports have headings like labels on a box: *Data. Analysis. Photographs.* They tell you where you are, not what was found. Write the finding itself, as a whole sentence. Somebody who reads only the headings should go home with your answer.

```ng-fill
id: rp-heads
title: From a label to a finding
cols: The finding as a heading | The label
row: [[My guess was right in one house]] | Camera data
row: [[The empty places are not all alike]] | Missing photos
row: [[Most of us never ask who cooked]] | Food habits
row: [[The clock stopped on purpose]] | History of our clock
```

There is a hidden gift here. If you cannot turn a label into a sentence, you have not yet found anything. Go back to the table.

Under each heading, number and person belong together. The number shows that it is not only one story; the person shows that it is not only a number. *"Behind the camera for 21 of the 31"*, and then a father's voice: *"I didn't miss it. I was counting to three."*

```ng-explain
id: rp-explain-heading
prompt: A friend's heading is "Results of the survey": 17 of 20 students eat breakfast in front of a screen, 2 eat with the family, 1 doesn't eat. Write a better heading and the first sentence under it.
lines: 3
answer: Breakfast has become a meal for one. Of the twenty students whom I asked, seventeen eat it in front of a screen, and only two with their families.
```

**In one breath:** Write each finding as a sentence, make that the heading, and put one number and one voice under it.

## A picture that nobody may see

Meher promised to copy no picture. So how will the reader see the picnic? Through words.

Describing a picture well means keeping apart what is *there* and what you *think*. Go from the whole to one small thing, and stop there. That small thing is where the reader's eye will stay.

:::skeleton A photograph in 34 words
**Whole:** Six people are eating on a cloth beside a river.<br>**Nearer:** They are looking at the food, not at us.<br>**One thing:** At the left edge there is a steel ladle, and a wrist with two bangles.
:::

No *beautiful*, no *happy family*, no *sad*. If the detail is right, the reader feels it without being told. Shirley Toulson does the same in *A Photograph*: a paddling scene, three girls, hair in the face.

The same lines make a good [[caption]] when you *do* have permission to show a picture. Say what we see, when it was taken, and who took it.

```ng-explain
id: rp-explain-photo
prompt: Take any photograph at home. Describe it for someone who will never see it: the whole, something nearer, and one small thing. No word may say what you feel.
lines: 4
answer: For example: Four children stand in order of height before a white scooter. The tallest is holding the smallest by the collar. The scooter's number plate has been polished; you can see the photographer's feet in it.
```

**In one breath:** Whole, nearer, one thing; say what is there and let the reader do the feeling.

## Where the scissors may not go

Inside quotation marks the words must be [[verbatim]], exactly as spoken. You may shorten what people said. You may not change what they meant. Meher asked the mother in Family D whether it troubled her to be missing so often.

<figure class="fig" id="rp-quote">
<svg viewBox="0 0 350 180" role="img" aria-label="A sentence on a strip of paper: I never minded that. Until she left. Scissors cut it in the middle, and the report keeps only: I never minded that" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="14" y="20" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">What she said</text><rect x="14" y="30" width="184" height="32" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="106" y="51" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">“I never minded that.</text><rect x="198" y="30" width="138" height="32" rx="3" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="267" y="51" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">Until she left.”</text><path d="M198,68V104" stroke-width="1.2" stroke-dasharray="3 3"/><g transform="translate(198,88)"><circle cx="-7" cy="-11" r="5" fill="none" stroke-width="1.6"/><circle cx="7" cy="-11" r="5" fill="none" stroke-width="1.6"/><path d="M-4.500,-6.500L6,16M4.500,-6.500L-6,16" stroke-width="1.8"/></g><text x="14" y="126" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">What the report says</text><rect x="14" y="136" width="184" height="32" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="106" y="157" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">“I never minded that.”</text><rect x="214" y="136" width="122" height="32" rx="3" fill="none" stroke-dasharray="4 3" stroke-width="1.2"/><text x="275" y="157" text-anchor="middle" font-size="15" font-weight="700" fill="currentColor" stroke="none">?</text></svg>
<figcaption>Every word in the second strip is hers. It still says the opposite of what she meant.</figcaption>
</figure>

That is a [[misquote]], though no word is false. Before you cut a sentence, ask: *if she read this, would she say, "Yes, that is what I meant"?*

Honest cuts show their marks. Three dots, an [[ellipsis]], stand where words went out: "All of them had sat down to eat … so where will I be in the picture?" Square brackets hold a word that *you* put in: "I never saw them [the photographs] again." If you want to change more than that, drop the quotation marks and [[paraphrase]].

```ng-fill
id: rp-fair
title: Is it a fair cut?
cols: Fair? | She said → you wrote
row: [[no]] | "It was good, for a first try" → "It was good"
row: [[yes]] | "I was, um, counting to three" → "I was counting to three"
row: [[no]] | "I cried, but from laughing" → "I cried…"
row: [[yes]] | "We went there in, I think, 1996" → She thinks that it was 1996
```

Hindi answers go into English in the same spirit: translate, say so once in the method, and keep one word as it was spoken, if nothing in English will do.

```ng-video
id: rp-video-dots
title: Three dots, used honestly
youtube: https://www.youtube.com/watch?v=ebC6sUsDsSk
channel: The Nature of Writing
note: Cut one long sentence from your notes with three dots, and read both versions aloud.
```

**In one breath:** Shorten the words, never the meaning; dots for what went out, brackets for what you put in.

## Read the whole report

Here it is, 818 words long. Read it once as a reader. Then take a pencil and underline every place where she tells you what she left out, or does not know. There are at least six.

:::skeleton Who Is Missing? Four family albums (invented people)
In our family album there are nine places with dried glue and no picture. I have turned those pages all my life and never noticed them. I was looking at the photographs.

In the poem *A Photograph* a grown-up child looks at a mother in an old picture. I went to look for mine, and in forty pictures I met her six times. So I asked four families: who is missing from your album, and who decided it?

**Method.** In each album I counted the first forty pictures, 160 in all, and looked for the adult of the house who appears least. Then I talked for fifteen minutes with two people in each family. For every picture without that person I asked where they were, and who held the camera. Before I began, on 4 November, I had written down a guess: *the missing person held the camera.* Family A is my own. I counted it first, as a trial, and later went back to it with the same questions as for the others. I wrote up every talk on the same evening. I copied no picture, and I use no names.

**Three of the four missing people are women.** In Families A and D it is the mother, in B the grandmother, in C the father. Together these four are in 40 of the 160 pictures. They are missing from 120.

**My guess was right in one house.** In Family C the father held the camera for 21 of the 31 pictures that he is not in. "People ask why I missed my own daughter's birthday," he said. "I didn't. I was counting to three." In the other houses the guess hardly works. In all, it explains 30 of the 120 gaps, which is one in four.

**Many were at work, just outside the picture.** In 31 of the gaps the person was cooking or serving. Family B showed me a picnic by a river. Six people are eating. At the left edge there is a steel ladle, and a wrist with two bangles. "That is me," said the grandmother, who is 71. "I am in more of these than you have counted." I had counted that picture as a gap. I have not changed the number, because there is no face. But I trust it less than I did. In Family D the mother laughed when I asked about a birthday cake. "They called me, so I came with the knife. They took the picture when I went back for the plates."

For another 21 pictures the person was away from home. In Family D that means a hospital, where the mother is often on night duty. For the last 38, nobody could remember. That is almost a third of the gaps, and I can say nothing about them.

**The empty places are not all alike.** Apart from the pictures, I found 16 places with glue and nothing on it. Nine are in our own album. My mother took those pictures out herself, because she did not like her face in them. "Now I would like to see that girl," she said, "and I don't know where I put her."

Family D has five. I was ready for a sad story. "My daughter took them with her when she got her first job, in another city," said the mother. "Look at the captions. Every one of them was of me."

The other two places are in Family C. I was asked not to write about them, and so I only say that they are there.

I went to look for somebody who had been left out, and I expected to find the person who did it. I found a father behind a camera, a grandmother behind a ladle, and a mother with the album on her knees, who had decided for herself. Nobody had wanted them to be missing.

An album does not show who matters in a family. Very often it shows who was free to stand still. And an empty place may mean two opposite things. My mother's nine were pictures that she could not like. The five in Family D were the ones that somebody could not leave behind.

**Limits.** Four families are not India. I know all of them, and perhaps they were kind to me. I took the first forty pictures, so the later years are not in my count. I did not open anybody's phone, where most pictures now live. Above all, I had only memory to tell me who held the camera, and for 38 pictures even memory was silent.

Last Sunday I asked my mother to leave the kitchen and sit by the window, and I took her picture. She is laughing at me. It is not a good photograph, for my thumb is in the corner. I have left it in. Now you can see who held the camera.
:::

<figure class="fig" id="rp-budget">
<svg viewBox="0 0 350 190" role="img" aria-label="Words in each part of the model report: Opening 78, Method 113, Findings 405, Meaning 107, Limits 64, Last lines 51" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="84" y="24" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">Opening</text><rect x="94" y="8" width="35.88" height="23" rx="3" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="136.88" y="24" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">78</text><text x="84" y="54" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">Method</text><rect x="94" y="38" width="51.98" height="23" rx="3" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="152.98" y="54" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">113</text><text x="84" y="84" text-anchor="end" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">Findings</text><rect x="94" y="68" width="186.3" height="23" rx="3" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="287.3" y="84" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">405</text><text x="84" y="114" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">Meaning</text><rect x="94" y="98" width="49.22" height="23" rx="3" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="150.22" y="114" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">107</text><text x="84" y="144" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">Limits</text><rect x="94" y="128" width="29.44" height="23" rx="3" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><text x="130.44" y="144" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">64</text><text x="84" y="174" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">Last lines</text><rect x="94" y="158" width="23.46" height="23" rx="3" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="124.46" y="174" text-anchor="start" font-size="12.5" font-weight="700" fill="currentColor" stroke="none">51</text></svg>
<figcaption>Words in each part. Findings get half. The gold bar is short, and it holds up all the rest.</figcaption>
</figure>

Did you notice what happened to the guess? It stands in the method with its date, and the findings say plainly that it failed in three houses out of four. That is no weakness of the report. It is the reason why we believe it.

And did you find the six? No names and no copies · the picnic gap that she doubts · 38 that nobody remembers · two places that she may not explain · the later years · the phones. The thumb in the last line makes seven.

```ng-explain
id: rp-explain-report
prompt: The report says that the album "shows who was free to stand still". Which number and which voice made you ready to believe it?
lines: 3
answer: The number is 31: so often was the missing person cooking or serving. The voice is the grandmother's, "I am in more of these than you have counted", beside the ladle and the two bangles at the edge of the picnic.
```

**In one breath:** The report opens with something odd, says how it looked, gives four findings, doubts itself, and ends on one thing that we can see.

## Write the first lines last

Most of us sit down and write the title. Then the first sentence. Then we go and get some water. The opening is hard because it must introduce a thing that does not exist yet. So write in another order.

```ng-steps
id: rp-order
title: The order of writing
svg:
<svg viewBox="0 0 350 204" role="img" aria-label="The five parts in the order of reading: opening, method, findings, meaning, limits. They are written in another order: findings, method, limits, meaning, and the opening last" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="20" y="18" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">The reader goes down.</text><text x="220" y="18" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">You write:</text><rect x="20" y="30" width="160" height="27" rx="4" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="100" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">Opening</text><rect x="20" y="64" width="160" height="27" rx="4" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="100" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">Method</text><rect x="20" y="98" width="160" height="27" rx="4" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="100" y="116" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">Findings</text><rect x="20" y="132" width="160" height="27" rx="4" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="100" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">Meaning</text><rect x="20" y="166" width="160" height="27" rx="4" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="100" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">Limits</text><g data-step="1"><rect x="20" y="98" width="160" height="27" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M214,111.5H186m7,-4l-7,4l7,4" stroke-width="1.4"/><circle cx="232" cy="111.5" r="12" stroke-width="1.4" fill="none"/><text x="232" y="116.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">1</text><text x="252" y="116" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">first</text></g><g data-step="2"><rect x="20" y="64" width="160" height="27" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M214,77.5H186m7,-4l-7,4l7,4" stroke-width="1.4"/><circle cx="232" cy="77.5" r="12" stroke-width="1.4" fill="none"/><text x="232" y="82.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">2</text><text x="252" y="82" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">second</text></g><g data-step="3"><rect x="20" y="166" width="160" height="27" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M214,179.5H186m7,-4l-7,4l7,4" stroke-width="1.4"/><circle cx="232" cy="179.5" r="12" stroke-width="1.4" fill="none"/><text x="232" y="184.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">3</text><text x="252" y="184" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">third</text></g><g data-step="4"><rect x="20" y="132" width="160" height="27" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M214,145.5H186m7,-4l-7,4l7,4" stroke-width="1.4"/><circle cx="232" cy="145.5" r="12" stroke-width="1.4" fill="none"/><text x="232" y="150.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">4</text><text x="252" y="150" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">fourth</text></g><g data-step="5"><rect x="20" y="30" width="160" height="27" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M214,43.5H186m7,-4l-7,4l7,4" stroke-width="1.4"/><circle cx="232" cy="43.5" r="12" stroke-width="1.4" fill="#E0B400" fill-opacity="0.85"/><text x="232" y="48.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="currentColor" stroke="none">5</text><text x="252" y="48" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">last</text></g></svg>
step: **Findings.** You have them on the table. Write each as a sentence, with a number and a voice.
step: **Method.** What you did, in the past tense. It is the easiest page, and it warms you up.
step: **Limits.** Write them while you still remember what went wrong.
step: **Meaning.** Now look at what you have, and answer your own question.
step: **The opening.** Only now do you know what it opens. Take the oddest thing that you saw, and put it first.
```

Meher's opening is nine patches of glue. She saw them in November and wrote the sentence in December. Her last lines look back at the first: a picture that is missing, a picture that is made.

```ng-fill
id: rp-openings
title: Would you read on?
cols: Read on? | First sentence
row: [[no]] | In today's modern world, photography plays a vital role.
row: [[yes]] | Our clock has shown ten past four since before I was born.
row: [[no]] | This project is about the street vendors of our city.
row: [[yes]] | Ramesh has sold me guavas for six years, and I didn't know his name.
```

**In one breath:** Findings first and opening last, because you cannot open a door before there is a house.

## If yours is a script, a play or an answer

The scissors work in every form. Take one finding, the grandmother at the edge, and watch it change its clothes.

:::skeleton One finding, three ways
**Audio:** *(Plates, a river.)* VOICE: Six people at this picnic. Count them. Now listen. *(A ladle against a pot.)* That's the seventh.<br><br>**Play:** GRANDSON: Dadi, you're not in a single one. DADI: *(takes the album, puts a finger on the edge)* Who do you think is holding this?<br><br>**Answer to a programme:** The speaker says that albums show "who we were". I counted four, and I would say that they show who was sitting down.
:::

In a script, sounds and movements do the work of description, so write them in brackets, in the present tense. In an answer to a programme, first say fairly what the speaker said, then where you agree, then where your own counting says something else. Each form has the same 800 to 1,000 words, and each still needs a page that says where the facts came from.

```ng-explain
id: rp-explain-script
prompt: Turn this finding into two lines of a play: "The father held the camera at his daughter's birthday, and she believed that he had not come."
lines: 4
answer: DAUGHTER: (turning a page) You missed my sixth birthday. FATHER: (counts softly) One, two… Who do you think said "three"?
```

**In one breath:** Report, play, podcast or answer: one true finding, in the clothes of its form.

## Every name must open a door

In 2023 two New York lawyers handed a judge a paper full of earlier court cases. The judge could not find some of them. Nobody could: an AI chatbot had made them up, with names, dates and quotations. One lawyer had even asked it whether the cases were real, and it had said yes. They and their firm were fined 5,000 dollars.

Such a tool writes what a source *would look like*. So there is one rule for your [[bibliography]]: **write down only what you have opened yourself.** Behind every [[citation]] there must be a door that the reader can open too.

:::skeleton Four doors
Toulson, Shirley. "A Photograph." *Hornbill*. New Delhi: NCERT.

Surname, First name. "Title of the page." Name of website. Read on 12 December 2026.

*Name of the programme*, episode title. Name of channel or podcast, year.

Eight interviews by the writer, with Families A to D, 15 to 29 November 2026.
:::

A sentence taken from someone else needs quotation marks and a name. An idea taken from someone else needs a name. Without them it is [[plagiarism]], and five changed words don't help. If your teacher allows a tool for spelling or for translation, say in one line what it did.

```ng-fill
id: rp-doors
title: May it go in the list?
cols: In the list? | What it is
row: [[yes, as an interview]] | what your grandfather told you
row: [[no: open it first]] | a book that a website mentions
row: [[no: find the page itself]] | "Google"
row: [[yes, with the date you read it]] | an article on a newspaper's website
```

**In one breath:** List only what you opened yourself, so that the reader can walk through the same door.

## What did it do to you?

The [[reflection]] is half a page, and usually the dullest: "I learnt teamwork and time management." Anybody could sign that.

Write a *before* and an *after*, and between them the moment that changed it.

:::skeleton From Meher's reflection (64 words)
"Before this project I thought that a gap was nothing. When a page was empty I turned it. Then the mother in Family D said, 'Every one of them was of me', and I had already prepared a sad face. I had written her story for her before she opened her mouth. Since then, I count to five after an answer before I speak."
:::

```ng-explain
id: rp-explain-reflect
prompt: Begin your own reflection: "Before this project I thought…", the moment, and one thing that you now do differently.
lines: 4
answer: For example: Before this project I thought that the guard slept all night. At two o'clock he showed me a notebook: every car number, every hour, for three years. Now when I pass the gate I say his name.
```

In a group, each member writes one. The teacher looks at each member's share, so say what *you* did: "I did the two talks in Family B and drew the chart."

**In one breath:** Before, the moment, after; something that nobody else could have signed.

## The stranger's evening

One evening before the file goes in, give the report to somebody who knows nothing about it. Don't explain. Ask for three things: *What did I find? Where did you stop? What would you still like to know?*

The third answer shows what you left out without noticing. Nobody had told Meher that "the first forty pictures" means that the later years are missing. Her cousin asked, "And after that?", and one more limit went in.

Then read it aloud, slowly, once. Your ear catches what your eye forgives: a word twice, a sentence with no end.

```ng-fill
id: rp-last
title: Ten small repairs
cols: Better | In the draft
row: [[I asked eight people.]] | A survey was conducted.
row: [[six of the eight]] | 75 per cent (of eight people)
row: [[Nobody could remember.]] | The data was inconclusive.
row: [[In these four families…]] | Indian families always…
row: [[She said that she had cooked.]] | She said me that she has cooked.
row: [[The mother has kept it.]] | The mother has kept it since ten years ago.
row: [[It made me stop.]] | It was very very interesting.
row: [[Family B, a grandmother, 71]] | her name and her lane
row: [[Limits: three lines]] | no limits page
row: [[page numbers]] | loose sheets
```

Put a date on the last page, take one photograph of the whole file, and sleep. Next comes the viva, where you will be asked the best question of all: *and what did you leave out?* You have the answer ready.

**In one breath:** A stranger shows you what is missing, your ear shows you what is clumsy, and then you let it go.
